---
name: update-factory
description: Aktualisiert die bestehende Requirement-Factory-Anbindung im aktuellen Fachprojekt. Bei „Aktualisiere die Factory“ verwenden; vergleicht gebundene und neue Methodenversion, führt die Feature-Vorlage mit lokalen Anpassungen zusammen und aktiviert die Änderung über einen Merge Request. Bestehende Feature-Issues bleiben unverändert.
---

# Factory im Fachprojekt aktualisieren

Der ausdrückliche Aktualisierungsauftrag umfasst den begrenzten Updatebranch, Commit, Push, MR und regelkonformen Merge im eindeutig bestimmten Fachprojekt. Er beauftragt weder die Änderung bestehender Issues oder Produktmodelle noch weitere Worker, Implementierung, Projektanlage oder Rechteänderungen. Verwende den zusammen bereitgestellten [Initialisierungsskill](../initialize-factory/SKILL.md) für dessen gemeinsame Zugriffs-, Label- und Aktivierungsregeln; führe nicht einfach eine Erstinitialisierung gegen eine neue Version aus.

## Ausgangs- und Zielstand

1. Lies lokale Arbeitsregeln, Git-Status, Remotes und `factory.md`. Prüfe, dass das GitLab-Ziel tatsächlich zum Fachprojekt gehört und der gelesene Konfigurationsstand aktuell ist. Fehlt die Anbindung, melde dies und biete „Initialisiere die Factory“ an.
2. Ermittle den vorhandenen Factory-Checkout aus `factory.md` beziehungsweise der lokalen Bereitstellung des Initialisierungsskills. Der gebundene Commit ist der bisherige Stand. Übernimm einen ausdrücklich genannten Zielcommit; sonst fetch den Factory-Default-Branch und verwende dessen vollständige Commit-ID. Die lokale Bereitstellungsreferenz ist kein Ersatz für die Ermittlung des aktuellen veröffentlichten Zielstands. Den Methodencheckout nicht auf einen anderen Branch umschalten.
3. Lies die Änderungen zwischen bisherigem und Zielcommit, insbesondere Factory-Vorgang, Vorlage und Rollen. Benenne relevante methodische Änderungen im MR. Ein Versionswechsel wirkt auf künftige Analystenläufe; bestehende fachliche Aussagen und Bestätigungen werden dadurch nicht stillschweigend neu bewertet oder geändert. Fehlende beziehungsweise widersprüchliche Migrationsgrundlagen konkret melden.

## Lokales Update

Bereite einen sauberen Updatebranch vom aktuellen Fachprojekt-Default-Branch vor; nutze bei unabhängigen lokalen Änderungen eine isolierte Arbeitskopie. Wiederverwende einen passenden offenen Update-MR.

Nutze `../initialize-factory/scripts/update_project.py` relativ zu diesem Skill mit `--project-root`, `--project-url`, `--factory-root` und vollständigem Zielcommit als `--factory-ref`. Zuerst planen, dann mit `--apply` anwenden. Das Hilfsskript vergleicht bisherige Factory-Vorlage, aktuelle Projektvorlage und neue Factory-Vorlage:

- Unveränderte übernommene Teile werden aktualisiert; nicht kollidierende Projektanpassungen werden zusammengeführt.
- Bei überschneidenden Änderungen wird nichts teilweise geschrieben und kein Konfliktmarker in die Projektdatei übernommen. Löse den konkreten Konflikt im Auftrag, wenn die Absicht aus vorhandenen Regeln eindeutig ist; frage nur bei echter offener Entscheidung.
- Ein bereits verwendetes `Feature-Factory.md` wird an seinem Ort aktualisiert. Keine zweite Vorlage anlegen, um die eigentliche Aktualisierung zu umgehen. Ist der aktive Dateiname nicht eindeutig, zuerst klären.
- `factory.md` erhält den neuen gebundenen Commit und den tatsächlich verwendeten Vorlagenpfad. Personen, Fundstellen, Arbeitsoptionen und andere Projekteinstellungen bleiben erhalten. Ein referenzierter lokaler Versionszugang wird auf die neue Commit-ID fortgeschrieben. Ein fremder Factory-Ursprung, ein nicht erklärbarer Rücksprung oder zwischenzeitliche Änderungen werden nicht überschrieben.

Der Helfer unterstützt den Commit-/Vorlagenwechsel innerhalb der bestehenden Anbindung. Enthält der Zielstand `templates/ui-design/`, ergänzt er den UI-Arbeitsverzeichniseintrag bei Bedarf und legt nur fehlende Gerüstdateien an. Bestehende Pfade, Materialien und angepasste README-Dateien bleiben erhalten; keine Produktinhalte kopieren oder umschreiben. Melde den tatsächlichen Vorlagen- und Ergebnisort. Die Rollen heißen Requirements Designer und UI-Designer; beide benötigen eigene ausdrückliche Aufträge je Konzeptstand. Die neue Rolle startet nicht durch das Update. Änderungen am Schema von `factory.md` oder weitere neue verwaltete Dateien müssen anhand des Zielstands bewusst im zulässigen Einrichtungsumfang eingeordnet werden; der Helfer beweist keine vollständige Migration unbekannter künftiger Formate.

## Aktivieren und prüfen

Ergänze nur tatsächlich fehlende vorgesehene RE-Labels nach der Zieldefinition; bestehende Labelmetadaten bleiben erhalten. Erstelle beziehungsweise aktualisiere den Update-MR ausschließlich mit den geprüften Anbindungsdateien. Ein pauschaler Aktualisierungsauftrag erlaubt keine Umschreibung von Produktdateien oder fremden AGENTS-Regeln.

Merge den begrenzten MR, wenn sämtliche Änderungen zum Auftrag gehören und Projektregeln, Pflichtprüfungen und Freigaben dies zulassen. Nichts umgehen. Ohne Änderungen keinen neuen Commit oder MR erzeugen. Prüfe danach Versionsbindung, tatsächliche Vorlage und Labels auf dem Default-Branch erneut. Melde alten und neuen Commit, Änderungen, MR und verbleibende Hindernisse. Ein offener MR ist „Update vorbereitet“, erst die erfolgreiche Rückprüfung bedeutet „aktualisiert“.

Vorhandene Issues behalten ihre Beschreibungen und Kommentare. Die neue Vorlage gilt bei künftiger Auswahl im Issue-Formular. Eine Bereinigung bestehender Issues ist ein gesonderter Auftrag.
