# Weiteren RE für die Requirement Factory onboarden

Diese Anleitung beschreibt die Einrichtung eines zusätzlichen Arbeitsplatzes und einer eigenen Analysten-Session. Sie enthält keine Produktstände. Die Beispiele verwenden Platzhalter für die tatsächlichen Projektangaben. Die Anwendung wird vor dem Onboarding im Januar 2027 gegen den dann freigegebenen Softwarestand geprüft.

## 1. Vor dem Termin vorbereiten – Projektverantwortlicher

- Eigenen persönlichen GitLab- und zulässigen Codex-Zugang für den neuen RE bereitstellen lassen. Zugriff auf das bestehende Fachprojekt, die benötigten Fachunterlagen und das Methodenrepository prüfen.
- Im Fachprojekt den vorgesehenen Factory-Stand übernehmen und `factory.md` aktuell halten. Die kleine Feature-Vorlage muss auf dem Default-Branch verfügbar sein. Keine private Chat-Historie als Voraussetzung verwenden.
- Vier Angaben für die Übergabe im Fachprojekt bereithalten: Projekt-URL, Factory-URL, benannter PO und ein geeignetes vorhandenes Feature-Issue für den gemeinsamen Durchlauf.
- Den technischen Analystenzugang über einen zugelassenen sicheren Weg bereitstellen. Persönliche Tokens werden nicht geteilt. Für den bestehenden gemeinsamen Projektbot kann dessen technischer Zugang an einen berechtigten Arbeitsplatz provisioniert werden; falls die internen Vorgaben getrennte technische Zugänge verlangen, dort einen eigenen Projektbot vorsehen.
- Festhalten: Der bisherige Verantwortliche führt Factory-Updates zunächst weiter aus. Der neue RE benötigt für die tägliche Arbeit nur den Analysten-Skill, keine automatische Befugnis zum Ändern der Factory-Anbindung.

## 2. Betriebssystem vorbereiten – passenden Abschnitt wählen

Benötigt werden Git, Python **3.10 oder neuer** und eine freigegebene lokale Codex-Arbeitsumgebung. `glab` wird für die persönliche Projektanmeldung und administrative GitLab-Aufgaben verwendet. Der neue Analysten-Helfer selbst benötigt nur Python-Standardbibliothek und Git, keine Python-Zusatzpakete. Installation über die freigegebene Softwareverteilung beziehungsweise die offiziellen Anleitungen: [Codex](https://learn.chatgpt.com/docs/quickstart), [GitLab CLI](https://docs.gitlab.com/cli/). Die dort genannten Plattformpakete sind vor dem Termin erneut zu prüfen.

### macOS

1. Git, Python und `glab` über die freigegebene Installation bereitstellen. Eine vorhandene Installation verwenden.
2. Terminal öffnen und prüfen:
   ```bash
   git --version
   python3 --version
   glab --version
   ```
3. Die freigegebene Codex-Oberfläche öffnen und mit dem eigenen Konto anmelden. Eine lokale Session muss später auf beide Checkouts und das Netzwerk zugreifen dürfen.
4. Für alle folgenden Beispiele `python3` verwenden. Bei einer systemseitigen Zugriffsrückfrage nur die benötigten Projekt-/Netzwerkzugriffe erlauben; keine Schutzfunktionen pauschal deaktivieren.

### Windows

1. Git for Windows, Python ab 3.10 und `glab` über die freigegebene Installation bereitstellen. Bei Python den Aufruf aus dem Terminal ermöglichen.
2. Ein neues PowerShell-Fenster öffnen und prüfen:
   ```powershell
   git --version
   py -3 --version
   glab --version
   ```
3. Die freigegebene lokale Codex-Oberfläche beziehungsweise CLI mit dem eigenen Konto verwenden. Python, Git und die Checkouts müssen aus derselben Arbeitsumgebung erreichbar sein. Bei WSL ausschließlich dem Linux-Abschnitt folgen; Windows- und WSL-Homeverzeichnisse nicht vermischen.
4. In den gemeinsamen Beispielen `python3` durch `py -3` ersetzen. Die Skillinstallation ermittelt das eigene Homeverzeichnis; es wird kein macOS-Pfad übernommen.

### Linux / WSL

1. Git, Python ab 3.10 und `glab` über freigegebene Distributionspakete beziehungsweise die offizielle GitLab-Anleitung installieren.
2. Terminal öffnen und prüfen:
   ```bash
   git --version
   python3 --version
   glab --version
   ```
3. Eine für diesen Rechner freigegebene lokale Codex-Oberfläche oder CLI mit dem eigenen Konto starten. Unter WSL Python, Git, Skills und Projektdateien konsistent innerhalb derselben Linux-Umgebung verwenden.
4. Für die folgenden Beispiele `python3` verwenden. Unternehmenszertifikate gegebenenfalls regulär bereitstellen; TLS-Prüfungen nicht abschalten.

## 3. Persönliche GitLab-Anmeldung und Checkouts

Mit dem **persönlichen** Zugang anmelden, nicht mit dem Analysten-Token:

```bash
glab auth login --hostname "<GITLAB-HOST>" --git-protocol https --setup-git-credential-helper
```

Danach Factory und Fachprojekt per HTTPS klonen:

```bash
git clone "<FACTORY-HTTPS-URL>" requirement-factory
git clone "<FACHPROJEKT-HTTPS-URL>" fachprojekt
```

Bereits vorhandene Checkouts verwenden und ihren Stand prüfen, statt sie zu ersetzen. Der neue RE liest Issues im Browser weiterhin unter seinem persönlichen Konto. Eine fehlende Projektberechtigung wird am Konto behoben, nicht durch Teilen eines persönlichen Tokens.

## 4. Analysten-Skill auf diesem Arbeitsplatz installieren

Im Factory-Checkout auf dem freigegebenen Werkzeugstand:

```bash
cd requirement-factory
python3 scripts/install_factory_skills.py --factory-ref HEAD
```

Unter Windows entsprechend:

```powershell
cd requirement-factory
py -3 scripts/install_factory_skills.py --factory-ref HEAD
```

Standardmäßig wird ausschließlich `use-analyst` unter `~/.codex/skills/` eingerichtet. Mit `--for claude` landen die Skills unter `~/.claude/skills/`, mit `--for both` an beiden Orten. Für die Einrichtung eines neuen Fachrepos im Chat (`/initialize-factory`): `python3 scripts/install_factory_skills.py --for claude --with-maintenance`. Der Installer verwendet nur versionierte Skill-Dateien, merkt sich den lokalen Methodenort und erhält eigene Anpassungen bei Wiederholung. Eine neue Session öffnen oder den Skill ausdrücklich über seinen Pfad laden. Die im Fachprojekt gebundene Methodenversion bleibt maßgeblich; der lokale Werkzeugstand überschreibt sie nicht.

`--with-maintenance` installiert zusätzlich Initialisierung und Update. Das ist nur für die dafür zuständige Person vorgesehen; verfügbare Skills ersetzen keine GitLab-Berechtigungen. Ein älterer absoluter Pfad in `factory.md` ist kein Anlass, die gemeinsame Datei auf den neuen Rechner umzuschreiben. Die eigene Skillbereitstellung liefert den lokalen Checkoutpfad.

## 5. Lokale `.env.analyst` bereitstellen

Zuerst in den tatsächlichen Fachprojekt-Checkout wechseln. Bei den oben neu angelegten Verzeichnissen führt vom Factory-Checkout aus `cd ../fachprojekt` dorthin. Den vollständigen Pfad mit `git rev-parse --show-toplevel` prüfen und in Codex genau diesen Ordner öffnen. Mehrere lokale Klone desselben Projekts dürfen nicht mit unterschiedlichen Zugangsdateien verwechselt werden.

Dort eine lokale Datei **exakt namens `.env.analyst`** mit genau diesem Schlüssel bereitstellen. Unter Windows die Dateinamenerweiterungen anzeigen und eine versehentliche Endung `.txt` vermeiden:

```dotenv
GITLAB_ANALYST_TOKEN=<technischer Token aus sicherer Übergabe>
```

Die Eingabe erfolgt in einem lokalen Editor, ohne den Wert in Chat, Terminalbefehl oder Issue einzufügen. Zuerst sicherstellen, dass `.gitignore` den Eintrag `.env.analyst` enthält. Der Wert wird nicht versioniert. Die Analysten-Session prüft dies vor der Benutzung erneut und verweigert bereits versionierte Zugangsdateien.

Unter macOS und Linux Dateirechte begrenzen:

```bash
chmod 600 .env.analyst
git check-ignore .env.analyst
```

Unter Windows in den Dateieigenschaften **Sicherheit** den Zugriff auf das eigene Konto und die notwendigen administrativen Systemkonten begrenzen. Falls eine automatische ACL-Anpassung eingesetzt wird, muss sie die effektiven Gruppenrechte berücksichtigen. Keine pauschalen Deny-Regeln setzen. Den Git-Ausschluss auch hier prüfen:

```powershell
git check-ignore .env.analyst
```

Die Datei enthält keine Shellbefehle und wird nicht mit `source` ausgeführt. Die Botzugriffe nutzen den Wert nur im HTTPS-Header an das benannte GitLab; persönliche `glab`-Zugangsdaten bleiben unverändert.

## 6. Eigene Analysten-Session verbinden

In Codex den **Fachprojekt-Checkout** als Arbeitsbereich öffnen und sagen:

> Nutze $use-analyst. Lies factory.md und prüfe den Analystenzugang über die lokale .env.analyst für dieses Fachprojekt. Zeige nur Botname, Benutzer-ID und Prüfergebnis; gib keinen Tokenwert aus. Beginne noch keine fachliche Bearbeitung.

Die Session verwendet den installierten Helfer. Erwartet werden ein Projektbot dieses Fachprojekts und bestätigter Lesezugriff. Eine erfolgreiche Prüfung ist noch kein Nachweis eines veröffentlichten Kommentars. Bei Fehlern gibt es keinen automatischen Rückfall auf die persönliche Identität.

## 7. Einen echten gemeinsamen Durchlauf machen

1. Beide REs öffnen dasselbe geeignete Feature-Issue und abonnieren es. Klären, welche Analysten-Session dieses Issue gerade schreibend bearbeitet.
2. Der neue RE beauftragt in seiner Session:
   > Bearbeite mit $use-analyst das Feature <ISSUE-URL> gemäß factory.md. Pflege den aktuellen Entwurf und stelle eine fokussierte Fragerunde im Issue.
3. Prüfen, dass der tatsächliche Verfasser des ersten **beauftragten** Analystenkommentars der Projektbot ist. Menschliche Antworten erscheinen unter den persönlichen Konten. Kein zusätzlicher Testkommentar ist nötig.
4. Einige Fragen im Issue beantworten. Vor einer Fortsetzung muss kein Label auf `RE-Eingang` zurückgesetzt werden.
5. In derselben Codex-Session ausdrücklich beauftragen:
   > Verarbeite mit $use-analyst die vorhandenen Antworten in <ISSUE-URL> und führe die Fragerunde fort. Noch nicht beantwortete Fragen bleiben offen.
6. Prüfen: Antworten übernommen, gemeinsamer Entwurf aktualisiert, Gesamtschau gemäß Arbeitsoption, offene Fragen sichtbar. Ein Kommentar „Factory: weiter“ im Issue löst aktuell noch keinen eigenständigen Lauf aus.

## 8. Onboarding abschließen

Der Arbeitsplatz ist einsatzbereit, wenn persönliche Zugriffe, lokale Skillinstallation, ignorierte Zugangsdatei, Botprüfung und ein echter gemeinsamer Frage-/Antwortrundlauf funktioniert haben. Nur Softwareinstallation oder ein erfolgreiches `check` genügen nicht für diese Aussage.

Bei Übergabe eines Features liest die neue Session den aktuellen GitLab- und Modellstand. Private Chatverläufe oder das Gedächtnis der bisherigen Session sind keine Voraussetzung. Die vorläufige Zuständigkeit für Factory-Updates bleibt bestehen. Automatischer Workerbetrieb, zusätzliche Rollen und Implementierung sind nicht Teil dieses Onboardings.

Visualisierungsprüfung: Die nummerierte Anleitung und die betriebssystemspezifischen Abschnitte machen Zuständigkeiten und Reihenfolge sichtbar. Die Beziehung zwischen Factory, Projekt und Session ist bereits in [requirement-factory.md](requirement-factory.md) dargestellt; eine weitere Grafik würde sie duplizieren.

Die lokalen Hilfsprogramme wurden mit synthetischen Testprojekten geprüft. Die OS-spezifischen Installations- und Rechteprüfungen sind auf den tatsächlichen Arbeitsplatz anzuwenden; insbesondere wird kein getesteter Windows-/Linux-Produktivbetrieb behauptet.
