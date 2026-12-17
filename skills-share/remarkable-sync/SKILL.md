---
name: remarkable-sync
description: Konvertiert Markdown-Dateien nach PDF und laedt sie ueber die reMarkable Cloud aufs Tablet. Verwenden, wenn den RE sagt "schick das aufs reMarkable", "aufs Tablet", "als PDF aufs reMarkable", "zum Lesen aufs reMarkable" oder $remarkable-sync aufruft.
metadata:
  short-description: Markdown als PDF aufs reMarkable schicken
---

# reMarkable-Sync (Codex)

Markdown → PDF → reMarkable Cloud → Tablet. Nur auf Zuruf, nie automatisch.

Das Skript liegt neben dieser Datei:

```bash
skills-share/remarkable-sync/to-remarkable.sh DATEI.md [DATEI2.md ...]
```

Immer mit diesem **absoluten** Pfad aufrufen, aus dem Ordner, in dem die
Markdown-Dateien liegen (Dateipfade sind relativ zum Arbeitsverzeichnis).

## Welche Dateien?

- Nennt den RE Dateien, nimm genau die.
- Nennt er keine, **frag nach**. `--all` ist fuer ein bestimmtes Lernprojekt
  gebaut (erwartet `LERNTAGEBUCH.md`, `PATTERNS.md` und `ticket/docs/layers/`)
  und bricht anderswo mit einer Meldung ab.

## Zielordner in der Cloud

Default ist `/Cloud`. Anderer Ordner mit `--folder /Arbeit`, oder dauerhaft
ueber die Umgebungsvariable `REMARKABLE_FOLDER=/Arbeit`. Fehlt der Ordner in der
Cloud, legt das Skript ihn an.

## Optionen

| Flag | Wirkung |
|---|---|
| `--dry-run` | PDF im aktuellen Ordner ablegen, nicht hochladen. Erster Test, Layout pruefen. |
| `--folder /Name` | Anderer Cloud-Ordner. |
| `--as Name` | Name auf dem Tablet fuer die *naechste* genannte Datei. |
| `--keep-pdf ordner` | PDFs zusaetzlich dauerhaft dort ablegen. |
| `--no-icloud` | Keine Kopie in iCloud Drive (siehe unten). |
| `--flow` / `--no-flow` | Seitenumbruch je `##`-Abschnitt aus/an. Standard ist fließender Text. |
| `--recreate` | Dokument loeschen und neu anlegen. **Loescht handschriftliche Notizen.** Nur wenn den RE es ausdruecklich verlangt. |

Nach dem Lauf kurz melden, was hochgeladen wurde und dass das Tablet beim
naechsten WLAN-Sync zieht. Nicht die ganze Ausgabe wiederholen.

## Codex-Sandbox: Netzwerk

Der Upload (`rmapi`) braucht **Internet**, und rmapi schreibt beim Erneuern des
Tokens in `~/Library/Application Support/rmapi/`. Die Standard-Sandbox von Codex
erlaubt beides nicht.

- Ist kein dauerhafter Zugriff konfiguriert: den Aufruf **mit Freigabe-Anfrage**
  ausfuehren (Eskalation aus der Sandbox), damit den RE ihn bestaetigen kann.
- `--dry-run` braucht kein Netz und laeuft in der Sandbox.
- Meldet das Skript "die Cloud antwortet nicht", ist das in der Sandbox fast
  immer das fehlende Netz, nicht ein abgelaufenes Token. Erst ausserhalb der
  Sandbox wiederholen, bevor du den RE zum Neu-Anmelden schickst.

Dauerhafte Freigabe (traegt den RE selbst in `~/.codex/config.toml` ein):

```toml
[sandbox_workspace_write]
network_access = true
writable_roots = ["/Users/BENUTZERNAME/Library/Application Support/rmapi"]
```

## Notizen bleiben erhalten

Default ist `rmapi put --content-only`: tauscht nur die PDF-Datei im bestehenden
Dokument, die Dokument-ID bleibt. Handschriftliche Notizen haengen an der ID und
ueberleben. `--recreate` (rmapi `--force`) legt neu an — neue ID, Notizen weg.

Die `rmapi`-Hilfe beschreibt beide Flags identisch ("recreates document"). Das
stimmt nicht; nachgemessen am 21.08.2026, die ID bleibt bei `--content-only` gleich.

Grenze: Verschiebt sich das Layout stark (Text mitten im Dokument eingefuegt),
stehen alte Notizen danach an der inhaltlich falschen Stelle.

## Einmaliges Setup

Macht das mitgelieferte `install.sh`. Die **Anmeldung** muss den RE selbst in
einem echten Terminal machen:

1. Code holen: <https://my.remarkable.com/device/browser/connect> (8 Zeichen, kurzlebig)
2. `rmapi` starten, Code eingeben. Erfolgssignal: Prompt erscheint, `ls` zeigt
   die Cloud-Ordner, `exit`.

**Nie selbst `rmapi` ohne Argumente starten** (oder mit `< /dev/null`): ohne
echtes Terminal fragt es in einer Endlosschleife nach dem Code.

## Fehlerbilder

| Symptom | Ursache & Loesung |
|---|---|
| `rmapi fehlt` | `install.sh --install-rmapi` |
| `rmapi ist nicht angemeldet` | Setup-Anmeldung (den RE, eigenes Terminal). |
| `Cloud antwortet nicht` | In Codex meist: Sandbox ohne Netz. Mit Freigabe wiederholen. Sonst Token abgelaufen → neu anmelden. Firmen-Proxy kann ebenfalls blockieren. |
| `marked fehlt` | `npm install -g marked` |
| Kein Browser gefunden | Chrome, Brave, Edge oder Chromium noetig (Firefox/Safari koennen kein `--print-to-pdf`). Anderer Pfad: `CHROME=/pfad ./to-remarkable.sh …` |
| Browser haengt (>90s) | Headless-Chrome in der Sandbox blockiert. Mit Freigabe ausserhalb der Sandbox wiederholen. |
| Upload OK, nichts auf dem Tablet | Tablet synct nur im WLAN. |

## Layout

Verbindliche Nutzerpräferenz seit 15.12.2026 für künftige reMarkable-Exporte, sofern nicht ausdrücklich anders beauftragt: kompaktes 3:4-Hochformat (444,96 × 592,08 pt, rund 157 × 209 mm), serifenlose Schrift (DejaVu Sans) 10,5 pt / 14 pt Zeilenabstand, schwarze Schrift auf weißem Grund, klare schwarze Abschnittslinien und dezente hellgraue Tabellenköpfe. Ränder um 10–11 mm, Tabellen um 9 pt, Code um 8,8 pt. Keine Farbcodierung als alleiniger Informationsträger.

`print.css` setzt dieses Profil um und enthält die verwendeten Schriftdateien eingebettet. Fließende Unterabschnitte sind jetzt Standard (`FLOW_MODE=on`); `--no-flow` erlaubt weiterhin ausdrücklich gewünschte Abschnittsseiten. Keine großen automatischen Notizlücken. `pre` bleibt vor unnötigem Zerreißen geschützt; lange Tabellen dürfen über Seiten laufen. Bei langen Gesamtfassungen Lesekompass, Lesezeichen und vollständige Anhänge erhalten.

Für PDFs dieses Repositories gilt außerdem das Layoutprofil `exports/remarkable-layout.json`; der lokale Playbook-Renderer liegt unter `scripts/export_playbook_pdf.py`. Ein bereits fertig erzeugtes PDF wird direkt mit `rmapi put --content-only` übertragen; nicht erneut als Markdown interpretieren. Zielordner und Dateiauswahl folgen weiterhin dem jeweiligen Auftrag.

Vor Übergabe PDF-Seiten rendern und visuell prüfen. Bei stark verändertem Layout eine neue datierte Ausgabe anlegen, damit ältere handschriftliche Annotationen in ihrer bisherigen Fassung erhalten bleiben. Nie `--recreate` ohne ausdrücklichen Auftrag.

## iCloud-Spiegel

Gibt es in iCloud Drive einen Ordner mit demselben Namen wie der Cloud-Ordner,
landet das PDF dort zusaetzlich. Auf einem Firmenrechner ohne iCloud passiert
einfach nichts. Abschalten mit `--no-icloud`.
