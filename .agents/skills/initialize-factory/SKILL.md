---
name: initialize-factory
description: Richtet die Requirement Factory im aktuellen Fachprojekt ein. Bei „Initialisiere die Factory“ oder entsprechendem Einrichtungsauftrag verwenden; übernimmt Projektanbindung und Feature-Vorlage, ergänzt RE-Labels und aktiviert die Einrichtung über einen Merge Request. Startet keine fachliche Analyse oder weiteren Worker.
---

# Factory im Fachprojekt initialisieren

Der ausdrückliche Initialisierungsauftrag autorisiert die nachfolgende Einrichtung im eindeutig bestimmten aktuellen Fachprojekt: Dateien ergänzen, fehlende vorgesehene Projektlabels anlegen, einen begrenzten Einrichtungsbranch committen und pushen sowie dessen MR erstellen und regelkonform mergen. Eine separate Bestätigung jedes dieser Schritte ist nicht nötig. Projektregeln und technische Berechtigungen bleiben wirksam. Keine Projektanlage, Mitglieder-/Rechteänderung, Zugangserzeugung, Feature-Issues, weiteren Worker oder Umsetzung daraus ableiten.

Für einen ausdrücklich gewünschten Versionswechsel verwende den zusammen bereitgestellten [Skill update-factory](../update-factory/SKILL.md). Eine vorhandene Versionsbindung wird durch erneute Initialisierung nicht geändert.

## Ziel und Factory-Version bestimmen

1. Lies lokale Arbeitsregeln, Git-Status, Remotes und eine vorhandene `factory.md`. Ermittle die Requirement-Quelle (GitLab-Projekt, GitHub-Repository oder Linear-Team) und den Default-Branch über den authentifizierten Zugang. Linear-Team und Git-Repository sind getrennt; frage nach dem Team, wenn es nicht eindeutig ist. Stimmen Checkout und Ziel nicht überein oder bleiben mehrere Ziele plausibel, frage gezielt nach dem Ziel. Kein fremdes Projekt aus früheren Sitzungen als Standard nehmen.
2. Nutze eine vorhandene Factory-Anbindung und deren Commit. Für die Erstinstallation kann `references/local-factory.json` neben diesem Skill den Methodencheckout und einen vollständigen freigegebenen Quellcommit benennen (Schlüssel `factory_root` und `factory_ref`). Fehlt diese lokale Bereitstellung, suche den vom Nutzer benannten Methodencheckout; frage nur, wenn er nicht bestimmbar oder lesbar ist. Eine Instanz ohne diesen Skill kennt den Sprachbefehl nicht automatisch.
3. Prüfe den konkreten Factory-Commit und lies daraus `requirement-factory.md`, `feature-vorgang.md` sowie `factory-start.md`. Lies Dateien der gebundenen Version über `git show <commit>:<pfad>` oder einen Checkout genau dieses Stands. Keine Änderungen am zentralen Methodencheckout vornehmen und bestehende Bindungen nicht ungefragt aktualisieren.
4. Prüfe Zielzugriff und erkennbare RE-Sichtbarkeit anhand vorhandener Projektregeln und Mitgliedschaften. Führe strukturelle Einrichtung ohne Produktinhalte aus; eine nicht nachweisbare RE-Grenze bleibt ausdrücklich offen und sperrt die fachliche Nutzung, nicht automatisch jede vorbereitende Datei. Ändere keine Zugriffsrechte eigenständig.

## Dateien und Labels einrichten

- Ermittle REs, PO und führende Fachdateien aus dem aktuellen Projekt. Übernimm nur belegte Angaben. Unbekannte Werte werden als „Offen“ eingetragen; sie verhindern die technische Vorbereitung nicht. Keine Produktannahmen oder Anforderungen erfinden.
- Bereite einen sauberen Einrichtungsbranch vom aktuellen Default-Branch vor. Nutze bei unabhängigen lokalen Änderungen eine isolierte Arbeitskopie und erhalte die vorhandenen Änderungen. Wiederverwende einen passenden offenen Einrichtungs-MR, statt bei Wiederholung neue zu erzeugen.
- Nutze `scripts/initialize_project.py` dieses Skills mit explizitem `--project-root`, `--project-url` (URL der Requirement-Quelle), `--factory-root`, `--factory-ref` und bei Bedarf `--source`, `--engine` (`claude` oder `codex`; ohne Angabe `codex`) und `--context-json`. Frage nach der gewünschten Engine, wenn sie nicht genannt ist. Zuerst ohne `--apply` planen, danach anwenden. Das Skript liest Vorlagen aus dem gebundenen Git-Commit. Es ergänzt `factory.md`, die Issue-Vorlage, einen abgegrenzten Einstieg in `AGENTS.md` und bei entsprechender gebundener Version das UI-Arbeitsgerüst aus `templates/ui-design/`. Der Standardpfad ist `ui-design/`, ein in `factory.md` angegebener relativer Projektpfad wird beachtet. Vorhandene Materialien und angepasste README-Dateien bleiben erhalten. Die Ablage startet keinen UI-Designer. Zusätzlich schreibt es `factory-source.json` (Quelle und Name der Tokenvariable, nie ein Token), `.env.analyst.example` und den Eintrag `.env.analyst` in `.gitignore`, bei GitHub außerdem `.github/ISSUE_TEMPLATE/feature.md` und den Workflow `.github/workflows/re-analyst.yml` (Analystenstart per GitHub Actions; nötige Secrets und Freigaben in `label-automatisierung.md`); siehe `requirement-quellen.md`. Abweichende bestehende Inhalte werden erhalten; bei lokalem Konflikt die Unterschiede prüfen und im Einrichtungsauftrag integrieren, soweit ohne neue Entscheidung möglich. Keine fremden Regeln überschreiben.
- Lege die Phasenlabels in der Quelle an: in Linear als Teamlabels in der Gruppe `RE-Phase`, in GitHub als Repository-Labels, in GitLab wie folgt. Ermittle über den vorhandenen GitLab-Connector oder die CLI alle wirksamen Projektlabels einschließlich geerbter Labels und Pagination. Lege nur fehlende Namen an; Farben, Beschreibungen und IDs vorhandener Labels bleiben erhalten:

| Name | Farbe neuer Labels | Beschreibung |
| --- | --- | --- |
| `RE-Eingang` | `#6B7280` | Featureidee aufgenommen |
| `RE-Analyse` | `#1D4ED8` | Fachlichen Featureumfang gemeinsam klären |
| `RE-Umfang-zur-Sichtung` | `#D97706` | Umfangsentwurf zur RE-Sichtung vorgelegt |
| `RE-Umfang-bestaetigt` | `#15803D` | RE hat den referenzierten Featureumfang bestätigt |
| `RE-Design` | `#7C3AED` | Feature nach ausdrücklichem Auftrag an Requirements Designer übergeben |
| `RE-QS` | `#0891B2` | Konsistenzprüfung durch Integrator |

CLI-Fallback: `glab api --hostname <host> 'projects/<id>/labels?per_page=100&page=<n>'`. Zum Anlegen `POST projects/<id>/labels` mit `name`, `color`, `description` als strukturiertem JSON-Input; keine ungeschützt interpolierten Shellwerte oder Tokens. Bei einer konkurrierenden Anlage einmal neu lesen und den exakten Namen bestätigen. Bei fehlender Berechtigung oder anderem dauerhaften Fehler keinen spekulativen Wiederholungszyklus starten. Bereits erledigte Schritte für den nächsten Lauf benennen. Siehe [Labels API](https://docs.gitlab.com/api/labels/).

## Aktivieren und Ergebnis prüfen

1. Prüfe Änderungen und versioniere ausschließlich `factory.md`, `factory-source.json`, `.env.analyst.example`, `.gitignore`, den vorgesehenen AGENTS-Einstieg, die übernommene Issue-Vorlage und die tatsächlich ergänzten UI-Gerüstdateien. `.env.analyst` selbst nie. Bei abweichendem bestehendem `Feature.md` nutzt das Hilfsskript `Feature-Factory.md`; den tatsächlichen Vorlagennamen melden. Keine anderen Produktdateien committen.
2. Erstelle beziehungsweise aktualisiere den Einrichtungs-MR. Beschreibe die tatsächlich geänderten Dateien und separat angelegten Labels. Erzeuge keine unnötigen Commits oder MRs, wenn die Einrichtung bereits unverändert aktiv ist.
3. Merge ausschließlich den geprüften Einrichtungs-MR, wenn sein gesamter Diff zum Auftrag gehört und Projektregeln, Pflichtprüfungen und erforderliche Freigaben dies zulassen. Keine Reviews, Branchschutz- oder CI-Regeln umgehen. Bei Konflikten oder blockiertem Merge alle möglichen Vorarbeiten abschließen und den konkreten Rest melden.
4. Lies anschließend den Default-Branch und die Labels erneut. Erst vorhandene Dateien auf dem Default-Branch und die sechs bestätigten Phasenlabelnamen bedeuten „technisch initialisiert“. Ein offener MR allein bedeutet „vorbereitet, Aktivierung ausstehend“. Die tatsächliche RE-Zugriffsgrenze und noch unbekannte Zuständigkeiten separat ausweisen.

Melde knapp Projekt, gebundene Factory-Version, aktive Vorlage, angelegte beziehungsweise vorhandene Labels, MR und verbleibende echte Hindernisse. Keine vollständige Mitgliedsliste oder Geheimnisse ausgeben. Die erste Featureanalyse wird gesondert beauftragt. Ein Kommentar oder Labelwechsel startet dadurch weiterhin keinen Analysten automatisch.
