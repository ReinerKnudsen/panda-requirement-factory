Die gemeinsame RE-Arbeit beginnt künftig mit einem GitLab-Issue pro Feature. Der Analyst klärt mit den REs zunächst den fachlichen Umfang und Inhalt; die Issue-Beschreibung hält den aktuellen Stand, Kommentare tragen den Dialog.

Enthalten sind:

- eine direkt nutzbare Vorlage unter `.gitlab/issue_templates/Feature.md`, mit leichtem Einstieg über Anlass und Ziel;
- `feature-vorgang.md` mit Dialogführung, vier vorgeschlagenen Phasenlabels, Umfangsprüfung, referenzierter Bestätigung und klarer Grenze zur späteren Designer-Beauftragung;
- die konsolidierte Requirement Factory mit Analyst, Designer und Integrator sowie direkten formalen Rückwegen und fachlicher Klärung über den Analysten;
- aktualisierte Navigation und Arbeitsregeln. Die DevOps-Auftragssteuerung wird nicht übernommen; DevOps bleibt späteres Veröffentlichungsziel.

PBIs als GitLab-Tasks sind eine spätere Option. Es werden keine Produkt-Issues, Labels, Berechtigungen oder Worker eingerichtet. Damit das Template in einem anderen Arbeitsprojekt verfügbar wird, muss es auch dort im Default-Branch liegen. Datierten PDF-Ausgaben wird keine Aktualität für diesen neuen Vorgang zugeschrieben; sie wurden hier nicht neu erzeugt.

Separater erster Commit: FB-021 als methodischer Präzisierungsvorschlag zur Zuordnung gemeinsamer Fähigkeiten zu ihren Ausprägungen je Geschäftsvorfall. Keine neue verbindliche Methodenregel daraus abgeleitet.

Validierung: neun Markdown-Dateien mit Pandoc eingelesen, 117 lokale Verweise geprüft, eindeutige Question-IDs und geschlossene Codeblöcke geprüft, keine ausführenden Template-Quick-Actions, Git-Whitespace-Prüfung bestanden. Die Nutzung im GitLab-Formular und der gemeinsame RE-Durchlauf bleiben nach dem Merge zu erproben.
