#!/usr/bin/env bash
#
# Markdown -> PDF -> reMarkable Cloud.
#
#   ./to-remarkable.sh --all                      # Standardfall: alle sieben Dokumente
#   ./to-remarkable.sh LERNTAGEBUCH.md PATTERNS.md
#   ./to-remarkable.sh --dry-run PATTERNS.md      # PDF bauen, nicht hochladen
#   ./to-remarkable.sh --folder /Lernen doc.md    # anderer Cloud-Ordner
#   ./to-remarkable.sh --recreate doc.md          # Dokument neu anlegen (LOESCHT Notizen)
#   ./to-remarkable.sh --as Models m/README.md    # anderer Name auf dem Tablet
#   ./to-remarkable.sh --layer-docs               # alle Layer-Dokumente (ticket/docs/layers)
#   ./to-remarkable.sh --keep-pdf Learning/PDF doc.md  # PDF zusaetzlich dort ablegen
#   ./to-remarkable.sh --no-icloud doc.md         # keine Kopie in iCloud Drive
#   ./to-remarkable.sh --icloud Lernen doc.md     # Kopie in iCloud Drive/Lernen
#
# iCloud-Spiegel: Gibt es in iCloud Drive einen Ordner mit demselben Namen wie
# der Cloud-Ordner (--folder /Django -> iCloud Drive/Django), landet jedes PDF
# dort zusaetzlich. Gibt es ihn nicht, passiert nichts. Kein Spiegel bei --dry-run.
#
# --as/--layer-docs benennen nur das PDF auf dem Tablet. Die Dateien im Repo
# bleiben unangetastet -- README.md heisst dort weiter README.md.
#
# Pipeline: marked (md->html) -> Chrome headless (html->pdf) -> rmapi put --content-only
#
# Handschriftliche Notizen bleiben erhalten: --content-only tauscht nur die PDF-Datei
# im bestehenden Dokument aus (rmapi ruft ReplaceDocumentFile, Dokument-ID bleibt).
# --force dagegen loescht das Dokument und legt es neu an -- alle Notizen weg.
# Deshalb ist --content-only hier der Default.

set -euo pipefail

# Mit REMARKABLE_FOLDER=/Name im Environment dauerhaft aenderbar (Codex-Kopie).
CLOUD_FOLDER="${REMARKABLE_FOLDER:-/Cloud}"
DRY_RUN=0
RECREATE=0
# Ordner, in dem die PDFs zusaetzlich dauerhaft abgelegt werden (leer = nicht).
KEEP_DIR=""
# iCloud Drive. Spiegel-Ordner: --icloud NAME, sonst automatisch der Name des
# Cloud-Ordners (wenn der Ordner dort existiert). --no-icloud schaltet ab.
ICLOUD_ROOT="${ICLOUD_ROOT:-$HOME/Library/Mobile Documents/com~apple~CloudDocs}"
ICLOUD_NAME=""
ICLOUD_OFF=0
FLOW=1
# "auto" = pro Datei anhand der Abschnittslaenge entscheiden (siehe Schleife).
# --flow / --no-flow setzen es auf einen festen Wert.
FLOW_MODE="on"
# Die Chronik-Dokumente im Repo-Root. Teil von --all.
CORE_DOCS=(LERNTAGEBUCH.md PATTERNS.md)
# Wo --layer-docs die Layer-Dokumente sucht.
# Seit 27.08.2026 liegen sie als ticket/docs/layers/*.md -- schon richtig
# benannt (Models.md, Schemas.md, ...), daher keine Umbenennung noetig.
# Die alten reqs/src/bamboo/*/README.md gelten weiter fuer das reqs-Projekt:
#   LAYER_DOCS_ROOT=reqs/src/bamboo LAYER_DOCS_GLOB='*/README.md' ... --layer-docs
LAYER_DOCS_ROOT="${LAYER_DOCS_ROOT:-ticket/docs/layers}"
LAYER_DOCS_GLOB="${LAYER_DOCS_GLOB:-*.md}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CSS="$SCRIPT_DIR/print.css"
# Chromium-basierter Browser fuer --print-to-pdf.
# Reihenfolge = Vorrang. Mit CHROME=... im Environment ueberschreibbar.
#
# NICHT in der Liste:
#   Firefox/Safari -- koennen kein --print-to-pdf.
#   Vivaldi        -- startet headless, beendet sich aber nicht (getestet 23.08.2026,
#                     haengt unbegrenzt). Vermutlich halten die Vivaldi-eigenen
#                     Dienste den Prozess offen.
CHROME_CANDIDATES=(
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
  "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser"
  "/Applications/Chromium.app/Contents/MacOS/Chromium"
  "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"
  "$HOME/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
  "$HOME/Applications/Brave Browser.app/Contents/MacOS/Brave Browser"
)

if [[ -z "${CHROME:-}" ]]; then
  for candidate in "${CHROME_CANDIDATES[@]}"; do
    if [[ -x "$candidate" ]]; then
      CHROME="$candidate"
      break
    fi
  done
fi

die() { printf '\033[31mFehler:\033[0m %s\n' "$1" >&2; exit 1; }
info() { printf '\033[36m→\033[0m %s\n' "$1"; }
ok()   { printf '\033[32m✓\033[0m %s\n' "$1"; }

# ---------- Argumente ----------
# FILES und NAMES laufen parallel: NAMES[i] ist der Wunschname fuer FILES[i]
# (leer = Dateiname verwenden).
FILES=()
NAMES=()
NEXT_NAME=""

# Titel aus dem Ordnernamen: reqs/src/bamboo/models/README.md -> Models
title_from_dir() {
  local dir; dir="$(basename "$(dirname "$1")")"
  printf '%s' "$(tr '[:lower:]' '[:upper:]' <<<"${dir:0:1}")${dir:1}"
}

add_file() {
  FILES+=("$1")
  NAMES+=("$NEXT_NAME")
  NEXT_NAME=""
}

# Die erklaerenden READMEs der Layer-Ordner, benannt nach ihrem Ordner.
# Bewusst ein fester Pfad statt 'find . -name README.md': sonst kaemen
# .venv, .pytest_cache und die Projekt-READMEs mit.
# Setzt LAYER_DOCS_FOUND auf die Anzahl gefundener Dateien.
#
# ACHTUNG: nicht als $(add_layer_docs) aufrufen! Eine Kommandosubstitution
# startet eine Subshell -- die Funktion befuellt FILES dann dort und die
# Subshell verwirft es beim Beenden. Genau das hat --all am 24.08.2026 still
# fuenf Dokumente gekostet. Deshalb Rueckgabe ueber eine globale Variable.
LAYER_DOCS_FOUND=0
add_layer_docs() {
  local doc base
  LAYER_DOCS_FOUND=0
  for doc in "$LAYER_DOCS_ROOT"/$LAYER_DOCS_GLOB; do
    [[ -s "$doc" ]] || continue          # -s: leere Dateien ueberspringen
    base="$(basename "$doc")"
    # Bei einem Ordner voller Layer-Dateien ist die README nur ein
    # Inhaltsverzeichnis -- auf dem Tablet ueberfluessig.
    if [[ "$base" == "README.md" && "$LAYER_DOCS_GLOB" == "*.md" ]]; then
      continue
    fi
    # models/README.md -> "Models" (fuenf Dokumente namens "README" waeren auf
    # dem Tablet nicht unterscheidbar). Alles andere heisst schon richtig.
    if [[ "$base" == "README.md" ]]; then
      NEXT_NAME="$(title_from_dir "$doc")"
    else
      NEXT_NAME="${base%.md}"
    fi
    add_file "$doc"
    LAYER_DOCS_FOUND=$((LAYER_DOCS_FOUND + 1))
  done
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run)  DRY_RUN=1; shift ;;
    --recreate) RECREATE=1; shift ;;
    --folder)   CLOUD_FOLDER="${2:-}"; [[ -n "$CLOUD_FOLDER" ]] || die "--folder braucht einen Wert"; shift 2 ;;
    --icloud)   ICLOUD_NAME="${2:-}"; [[ -n "$ICLOUD_NAME" ]] || die "--icloud braucht einen Ordnernamen"; shift 2 ;;
    --no-icloud) ICLOUD_OFF=1; shift ;;
    --keep-pdf) KEEP_DIR="${2:-}"; [[ -n "$KEEP_DIR" ]] || die "--keep-pdf braucht einen Ordner"; shift 2 ;;
    --as)       NEXT_NAME="${2:-}"; [[ -n "$NEXT_NAME" ]] || die "--as braucht einen Wert"; shift 2 ;;
    --flow)     FLOW_MODE="on";  FLOW=1; shift ;;
    --no-flow)  FLOW_MODE="off"; FLOW=0; shift ;;
    --layer-docs)
      # Kein FLOW=1 noetig -- die Automatik erkennt kurze READMEs selbst.
      add_layer_docs
      [[ $LAYER_DOCS_FOUND -gt 0 ]] || die "Keine Layer-Dokumente unter $LAYER_DOCS_ROOT/$LAYER_DOCS_GLOB gefunden.
       Anderer Ort? LAYER_DOCS_ROOT=pfad/zu/docs $0 --layer-docs"
      shift ;;
    --all)
      # Der Standardfall: Chronik-Dokumente + alle Layer-READMEs.
      # Fehlt eines der Kern-Dokumente, ist das fast immer das falsche
      # Arbeitsverzeichnis -- lieber abbrechen als stillschweigend zu wenig
      # hochladen.
      for doc in "${CORE_DOCS[@]}"; do
        [[ -s "$doc" ]] || die "$doc nicht gefunden. --all aus dem Repo-Root aufrufen
       (aktuell: $PWD)"
        add_file "$doc"
      done
      add_layer_docs
      [[ $LAYER_DOCS_FOUND -gt 0 ]] || die "Keine Layer-Dokumente unter $LAYER_DOCS_ROOT/$LAYER_DOCS_GLOB gefunden.
       Anderer Ort? LAYER_DOCS_ROOT=pfad/zu/docs $0 --all"
      shift ;;
    -h|--help)  sed -n '2,22p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    -*)         die "Unbekannte Option: $1" ;;
    *)          add_file "$1"; shift ;;
  esac
done

[[ ${#FILES[@]} -gt 0 ]] || die "Keine Datei angegeben. Beispiel: $0 LERNTAGEBUCH.md"

# ---------- Werkzeuge pruefen ----------
command -v marked >/dev/null 2>&1 || die "marked fehlt. Installieren: npm install -g marked"
[[ -n "${CHROME:-}" && -x "$CHROME" ]] || die "Kein Chromium-basierter Browser gefunden (Chrome, Vivaldi, Brave, Edge, Chromium). Firefox kann kein --print-to-pdf. Alternativ: CHROME=/pfad/zum/browser $0 ..."
[[ -f "$CSS" ]] || die "print.css fehlt neben dem Skript ($CSS)"

if [[ $DRY_RUN -eq 0 ]]; then
  command -v rmapi >/dev/null 2>&1 || die "rmapi fehlt. Installieren: $SCRIPT_DIR/install.sh --install-rmapi (oder siehe SKILL.md)"

  # Ohne Token fragt rmapi endlos nach dem Einmal-Code. Deshalb zuerst pruefen,
  # ob ueberhaupt eine Config existiert -- und den Testaufruf mit </dev/null
  # fahren, damit er im Zweifel abbricht statt zu haengen.
  # Ablageort je nach Plattform/Version unterschiedlich. macOS nutzt
  # ~/Library/Application Support, nicht ~/.config.
  RMAPI_CONF=""
  for c in "${RMAPI_CONFIG:-}" \
           "$HOME/Library/Application Support/rmapi/rmapi.conf" \
           "$HOME/.config/rmapi/rmapi.conf" \
           "$HOME/.rmapi"; do
    [[ -n "$c" && -s "$c" ]] && { RMAPI_CONF="$c"; break; }
  done

  [[ -n "$RMAPI_CONF" ]] || die "rmapi ist noch nicht angemeldet (keine Config gefunden).
       1. Code holen: https://my.remarkable.com/device/browser/connect  (8 Zeichen)
       2. 'rmapi' im Terminal starten und den Code eingeben."

  if ! rmapi ls / </dev/null >/dev/null 2>&1; then
    die "rmapi ist angemeldet, aber die Cloud antwortet nicht.
       Unter Codex meist: Sandbox ohne Netzwerk -> Befehl mit Freigabe ausserhalb der Sandbox wiederholen.
       Sonst: offline, Firmen-Proxy, oder Token abgelaufen.
       Bei abgelaufenem Token: neu anmelden via https://my.remarkable.com/device/browser/connect"
  fi
fi

# ---------- Cloud-Ordner sicherstellen ----------
if [[ $DRY_RUN -eq 0 && "$CLOUD_FOLDER" != "/" ]]; then
  if ! rmapi ls "$CLOUD_FOLDER" >/dev/null 2>&1; then
    info "Lege Cloud-Ordner $CLOUD_FOLDER an"
    rmapi mkdir "$CLOUD_FOLDER" >/dev/null || die "Konnte $CLOUD_FOLDER nicht anlegen"
  fi
fi

[[ -z "$KEEP_DIR" ]] || mkdir -p "$KEEP_DIR" || die "Konnte $KEEP_DIR nicht anlegen"

# iCloud-Spiegel bestimmen. Explizit (--icloud) muss der Ordner existieren,
# automatisch (Name des Cloud-Ordners) wird still uebersprungen, wenn er fehlt.
ICLOUD_DIR=""
if [[ $ICLOUD_OFF -eq 0 && $DRY_RUN -eq 0 ]]; then
  if [[ -n "$ICLOUD_NAME" ]]; then
    ICLOUD_DIR="$ICLOUD_ROOT/${ICLOUD_NAME#/}"
    [[ -d "$ICLOUD_DIR" ]] || die "iCloud-Ordner fehlt: $ICLOUD_DIR"
  else
    AUTO_NAME="$(basename "$CLOUD_FOLDER")"
    if [[ -n "$AUTO_NAME" && "$AUTO_NAME" != "/" && -d "$ICLOUD_ROOT/$AUTO_NAME" ]]; then
      ICLOUD_DIR="$ICLOUD_ROOT/$AUTO_NAME"
    fi
  fi
fi

WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

STAMP="$(date '+%d.%m.%Y %H:%M')"
FAILED=0

for IDX in "${!FILES[@]}"; do
  MD="${FILES[$IDX]}"
  [[ -f "$MD" ]] || { printf '\033[33m!\033[0m Uebersprungen (nicht gefunden): %s\n' "$MD"; FAILED=1; continue; }

  # Zielname: explizit via --as, sonst der Dateiname.
  # Wichtig fuer READMEs -- fuenf Dokumente namens "README" waeren auf dem
  # Tablet nicht unterscheidbar.
  BASE="${NAMES[$IDX]:-}"
  [[ -n "$BASE" ]] || { BASE="$(basename "$MD")"; BASE="${BASE%.*}"; }

  # ----- Seitenumbruch je Abschnitt: automatisch entscheiden -----
  # Lange Abschnitte (Tagebucheintrag, Pattern) fuellen eine Seite -- Umbruch
  # ist dort eine Gliederung. Kurze Abschnitte (Layer-README) wuerden bei
  # erzwungenem Umbruch halbleere Seiten erzeugen.
  # Gemessen 24.08.2026: Chronik 60-93 Zeilen/Abschnitt, READMEs 23-30.
  # Schwelle 45 liegt im Graben dazwischen.
  #
  # h2 aus dem gerenderten HTML zaehlen, nicht aus der Quelle: '# foo' in einem
  # Python-Codeblock sieht in der Quelle wie eine Ueberschrift aus, ist aber keine.
  if [[ $FLOW_MODE == "auto" ]]; then
    H2_COUNT="$(marked -i "$MD" | grep -c '<h2' || true)"
    LINE_COUNT="$(wc -l < "$MD" | tr -d ' ')"
    if [[ $H2_COUNT -gt 1 ]] && (( LINE_COUNT / H2_COUNT < 45 )); then
      FLOW=1
    else
      FLOW=0
    fi
  fi
  HTML="$WORK/$BASE.html"
  PDF="$WORK/$BASE.pdf"

  info "$BASE — Markdown wird konvertiert"

  # marked liefert nur einen HTML-Rumpf. Wir bauen ein vollstaendiges Dokument
  # mit eingebettetem CSS, damit Chrome ohne file://-Rechte auskommt.
  {
    printf '<!doctype html><html lang="de"><head><meta charset="utf-8">'
    printf '<title>%s</title><style>\n' "$BASE"
    cat "$CSS"
    printf '\n.rm-footer{margin-top:22pt;padding-top:6pt;border-top:0.5pt solid #999;'
    printf 'font-size:8pt;color:#555;font-family:Helvetica,sans-serif;}\n'
    if [[ $FLOW -eq 1 ]]; then
      printf '</style></head><body class="flow">\n'
    else
      printf '</style></head><body>\n'
    fi
    marked -i "$MD"
    printf '\n<p class="rm-footer">%s &middot; Stand %s</p>\n' "$BASE" "$STAMP"
    printf '</body></html>\n'
  } > "$HTML"

  # Timeout, damit ein haengender Browser nicht unbegrenzt blockiert.
  # 90s ist grosszuegig -- ein normaler Lauf braucht wenige Sekunden.
  "$CHROME" \
    --headless \
    --disable-gpu \
    --no-sandbox \
    --no-pdf-header-footer \
    --print-to-pdf="$PDF" \
    "$HTML" >/dev/null 2>&1 &
  CHROME_PID=$!

  WAITED=0
  while kill -0 "$CHROME_PID" 2>/dev/null && [[ $WAITED -lt 90 ]]; do
    sleep 1
    WAITED=$((WAITED + 1))
  done

  if kill -0 "$CHROME_PID" 2>/dev/null; then
    kill -9 "$CHROME_PID" 2>/dev/null
    printf '\033[31m✗\033[0m Browser haengt (>90s), abgebrochen: %s\n' "$BASE"
    printf '    Browser: %s\n' "$CHROME" >&2
    printf '    Anderen Browser erzwingen: CHROME=/pfad/zum/browser %s\n' "$0" >&2
    FAILED=1
    continue
  fi

  [[ -s "$PDF" ]] || { printf '\033[31m✗\033[0m PDF-Erzeugung fehlgeschlagen: %s\n' "$BASE"; FAILED=1; continue; }

  SIZE="$(du -h "$PDF" | cut -f1 | tr -d ' ')"

  if [[ -n "$KEEP_DIR" ]]; then
    cp "$PDF" "$KEEP_DIR/$BASE.pdf"
    ok "$BASE.pdf abgelegt in $KEEP_DIR"
  fi

  if [[ $DRY_RUN -eq 1 ]]; then
    cp "$PDF" "./$BASE.pdf"
    ok "$BASE.pdf erzeugt ($SIZE) — dry-run, kein Upload"
    continue
  fi

  if [[ -n "$ICLOUD_DIR" ]]; then
    if cp "$PDF" "$ICLOUD_DIR/$BASE.pdf"; then
      ok "$BASE.pdf liegt in iCloud Drive/${ICLOUD_DIR#"$ICLOUD_ROOT"/}"
    else
      printf '\033[31m✗\033[0m iCloud-Kopie fehlgeschlagen: %s\n' "$BASE"
      FAILED=1
    fi
  fi

  if [[ $RECREATE -eq 1 ]]; then
    info "$BASE.pdf ($SIZE) — Upload nach $CLOUD_FOLDER (--recreate: Notizen gehen verloren)"
    PUT_MODE="--force"
  else
    info "$BASE.pdf ($SIZE) — Upload nach $CLOUD_FOLDER (Notizen bleiben erhalten)"
    PUT_MODE="--content-only"
  fi

  # stderr aufheben statt wegwerfen -- bei Fehlern will man den Grund sehen.
  ERR_LOG="$WORK/$BASE.err"
  if rmapi put $PUT_MODE "$PDF" "$CLOUD_FOLDER" >"$ERR_LOG" 2>&1; then
    ok "$BASE.pdf liegt in $CLOUD_FOLDER"
  else
    printf '\033[31m✗\033[0m Upload fehlgeschlagen: %s\n' "$BASE"
    sed 's/^/    /' "$ERR_LOG" | head -5 >&2
    FAILED=1
  fi
done

if [[ $FAILED -eq 0 && $DRY_RUN -eq 0 ]]; then
  printf '\n\033[32mFertig.\033[0m Das Tablet holt die Dateien beim naechsten WLAN-Sync.\n'
fi

exit $FAILED
