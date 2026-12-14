# Fachprojekt für das erste Feature starten

Diese Anleitung setzt das bestätigte Modell der [Requirement Factory](requirement-factory.md) um: Methode zentral versionieren, Fachwissen im Fachprojekt führen, Analystenläufe projektgebunden ausführen. Für den ersten Versuch genügt eine manuell gestartete Analysten-Session.

## Einrichtung mit einem Auftrag

In einer Fachprojekt-Session mit verfügbarem Skill genügt:

> Initialisiere die Factory.

Der [Skill initialize-factory](.agents/skills/initialize-factory/SKILL.md) ermittelt das aktuelle GitLab-Projekt und den Methodenstand, übernimmt Vorlage und Projektanbindung, ergänzt den lokalen AGENTS-Einstieg und legt fehlende RE-Labels an. Er erstellt einen Einrichtungs-MR und aktiviert ihn selbst, soweit die Projektregeln und Berechtigungen den Merge zulassen. Der Auftrag umfasst diese Einrichtung; weitere Einzelbestätigungen für die bereits beauftragten Schritte sind nicht erforderlich.

Die Session verwendet vorhandene Angaben und kennzeichnet unbekannte Zuständigkeiten als offen. Vorhandene Konfiguration, eigene Regeln und Labelmetadaten bleiben erhalten. Ein erneuter Aufruf prüft und ergänzt die Einrichtung, statt Duplikate oder einen zweiten fachlichen Datenbestand anzulegen. Neue Worker oder ein erstes Feature-Issue werden dabei nicht gestartet beziehungsweise angelegt.

Ein wirklich fehlender Zugang, ein mehrdeutiges Ziel oder eine erforderliche Projektfreigabe kann einen menschlichen Schritt nötig machen. Der Assistent schließt alle unabhängigen Vorarbeiten ab und benennt die konkrete Restaufgabe. Er erzeugt keine Zugangsdaten und ändert weder Mitglieder noch Schutzregeln. „Aktiv initialisiert“ wird erst nach Rückprüfung der Dateien auf dem Default-Branch und der vier Labels gemeldet; ein offener MR bedeutet nur „vorbereitet“. Die tatsächliche RE-Zugriffsgrenze wird separat ausgewiesen.

Damit auch eine neue Session ohne Projektvorwissen den Satz erkennt, muss der Skill einmalig auf dem jeweiligen Arbeitsplatz bereitgestellt sein. Der Skill kann unter `~/.codex/skills/initialize-factory/` installiert werden; dort kann `references/local-factory.json` einen Methodencheckout und eine vollständige Quellcommit-ID referenzieren. Diese lokale Bereitstellung enthält kein Produktwissen. Die projektlokale `factory.md` hat bei späteren Aufrufen Vorrang; ein Methodenupdate wird nicht stillschweigend ausgeführt. Bereits laufende Sessions können den Skill über seinen Pfad ausdrücklich lesen.

```mermaid
flowchart LR
  A["Initialisiere die Factory"] --> B["Ziel und vorhandenen Stand prüfen"]
  B --> C["Fehlende Dateien und Labels ergänzen"]
  C --> D["Begrenzten Einrichtungs-MR aktivieren"]
  D --> E["Default-Branch und Labels rückprüfen"]
  E --> F["Technisch initialisiert; offene Fachangaben sichtbar"]
```

Visualisierungsprüfung: Die Übersicht trennt den technischen Einrichtungsauftrag von der danach ausdrücklich gestarteten Featureanalyse. Bei blockierten Projektregeln bleibt die Aktivierung als konkrete Restaufgabe sichtbar.

## Bestehende Anbindung aktualisieren

Für einen gewünschten Versionswechsel lautet der eigene Auftrag:

> Aktualisiere die Factory.

Der [Skill update-factory](.agents/skills/update-factory/SKILL.md) liest die bestehende Projektbindung und ermittelt den aktuellen veröffentlichten Factory-Default-Branch, sofern kein bestimmter Zielcommit genannt ist. Er vergleicht den alten und neuen Methodenstand sowie die tatsächlich verwendete Projektvorlage, übernimmt eindeutige Änderungen und erhält lokale Ergänzungen. Eine bisher verwendete `Feature-Factory.md` wird an ihrem Ort aktualisiert. Der tatsächliche Vorlagenpfad und der neue vollständige Factory-Commit werden in `factory.md` festgehalten; Personen, Fachfundstellen und Arbeitsoptionen bleiben erhalten.

Die Änderung wird über einen begrenzten Update-MR aktiviert und anschließend auf dem Projekt-Default-Branch geprüft. Ein bereits aktueller Stand erzeugt keinen weiteren Commit oder MR. Bei überlappenden Anpassungen bleibt der Konflikt konkret zu klären; es werden keine Teiländerungen oder Konfliktmarker in die Projektdateien geschrieben. Vorhandene Feature-Issues und Produktmodelle bleiben unverändert. Die geänderte Methodenversion gilt für künftige Analystenläufe; bestehende fachliche Bestätigungen werden dadurch nicht neu erteilt oder entzogen.

„Initialisiere“ ergänzt eine Einrichtung innerhalb ihrer Bindung. „Aktualisiere“ beauftragt ausdrücklich den Versionswechsel. Beide Skills werden auf dem Arbeitsplatz zusammen bereitgestellt, weil sie den lokalen Dateihelfer gemeinsam nutzen. Ein automatisches Update allein durch eine neue Factory-Veröffentlichung findet nicht statt.

## Was die Session im Fachprojekt einrichtet

| Schritt | Konkretes Ergebnis |
| --- | --- |
| 1. Arbeitsraum auswählen | Bestehendes internes GitLab-Projekt mit geeigneten effektiven RE-Zugriffen. Entwickler und Kunden können die internen Issues und zugehörigen Unterlagen nicht lesen. |
| 2. Factory-Version festhalten | Zugänglicher Checkout oder anderer geprüfter Lesezugang zu einer vollständigen Commit-ID des Methodenrepositorys. Nicht nur auf das veränderliche `main` verweisen. |
| 3. Kleinen Einstieg übernehmen | [Projektvorlage](templates/factory-projekt.md) im Fachprojekt als `factory.md` ausfüllen. Vorhandene Fachmodelle und Register referenzieren; keine parallelen Fachbestände erzeugen. |
| 4. Issue-Vorlage übernehmen | [Feature.md](.gitlab/issue_templates/Feature.md) im Fachprojekt ebenfalls unter `.gitlab/issue_templates/Feature.md` auf den Default-Branch bringen. Die Vorgangsdefinition aus der festgehaltenen Factory-Version lesen. |
| 5. Arbeitsphasen einrichten | Die vier Labels aus dem [Feature-Vorgang](feature-vorgang.md#labels-und-zuständigkeit) anlegen; optional ein Board. Keine technischen Trigger voraussetzen. |
| 6. Analystenzugang prüfen | Tatsächliche Session kann Factory und Projektgrundlagen lesen und im ausdrücklich beauftragten Umfang das Issue pflegen. Verfasseridentität ist klar. |
| 7. Erstes Feature-Issue anlegen | Titel, Anlass, Ziel und zuständigen RE eintragen, `RE-Eingang` setzen, REs abonnieren das Issue. Der Rest darf zunächst offen sein. |

Die vier Labels sind `RE-Eingang`, `RE-Analyse`, `RE-Umfang-zur-Sichtung` und `RE-Umfang-bestaetigt`. Ihre Bedienung folgt dem Feature-Vorgang. Ein neues Projekt, eine eigene Workerstruktur im Fachprojekt oder ein automatischer Ereignisempfänger sind für diesen Start nicht vorausgesetzt.

Die Initialisierung ergänzt in der projektlokalen `AGENTS.md` einen abgegrenzten Einstieg, ohne bestehende Regeln zu ersetzen:

> Für Requirements-Arbeit lies `factory.md`. Verwende die dort festgehaltene Factory-Version und ihre Vorgangsdefinition. Fachliche Arbeitsstände bleiben in diesem Projekt. Der konkrete Auftrag bestimmt das Issue und die erlaubten Änderungen.

## Analysten-Session beauftragen

Die Session wird im Fachprojekt gestartet. Die Platzhalter des folgenden Auftrags werden vor Verwendung ersetzt:

> Arbeite als Analyst der Requirement Factory für dieses Fachprojekt. Lies `factory.md`, prüfe den angegebenen Factory-Commit und lies dort README.md, requirement-factory.md, feature-vorgang.md sowie die relevanten Abschnitte von playbook.md und fachmodelle.md. Lies danach Feature-Issue <ISSUE-URL> und seine vorhandenen Kommentare sowie die benannten fachlichen Grundlagen.
>
> Auftrag ist die gemeinsame Definition des fachlichen Umfangs dieses Features. Du darfst dazu die Beschreibung und Kommentare dieses Issues sowie seine RE-Phasenlabels pflegen. Benenne deine Beiträge als Analyst und nutze die tatsächlich autorisierte GitLab-Identität. Weitere Projektdateien liest du zunächst; erforderliche Modelländerungen arbeitest du als konkreten Vorschlag aus, soweit kein zusätzlicher Pflegeauftrag vorliegt. Vorhandene Festlegungen nicht stillschweigend überschreiben.
>
> Entwickle früh einen zusammenhängenden fachlichen Entwurf. Decke Lücken und mögliche Widersprüche auf, prüfe die Lösungsrichtung und biete konkrete Alternativen mit Gründen und Folgen an. Nutze Fragen zur fokussierten Weiterentwicklung. Annahmen erhalten projektweit eindeutige AN-IDs. Zeige die Gesamtschau gemäß `factory.md` und halte den aktuellen Stand in der Issue-Beschreibung.
>
> Beginne mit einer kurzen Einordnung des vorhandenen Gesamtbilds, einem ersten fachlichen Entwurf und der wichtigsten noch offenen Klärung. Starte keine weiteren Worker und keine Implementierung. Melde fehlende Zugriffe konkret, statt Datenzugang oder erfolgte Veröffentlichung zu behaupten. Ich beauftrage diesen ersten Lauf jetzt ausdrücklich; eine dauerhafte Überwachung neuer Kommentare ist damit nicht beauftragt.

Die allgemeine Rollenanweisung kommt aus der Factory, Issue und Fachwissen aus dem Projekt. Eine zusätzliche Agentendatei im Fachprojekt ist für diesen manuellen Start nicht erforderlich. Ein Prompt allein verschafft keinen fehlenden GitLab-Zugriff.

## Den ersten Austausch prüfen

1. Der Analyst liest das Issue, kennzeichnet seine Beiträge und veröffentlicht einen ersten Entwurf samt gezielter Frage.
2. Ein RE antwortet im Issue; das Abonnement beziehungsweise die Erwähnung wird mit dem anderen RE-Zugang geprüft.
3. Die Analysten-Session wird ausdrücklich wiederaufgenommen: „Lies die neuen Kommentare in <ISSUE-URL> seit deiner letzten Bearbeitung und führe den bestehenden Analyseauftrag fort.“
4. Der Analyst verarbeitet die Antwort, aktualisiert den aktuellen Entwurf, berücksichtigt zwischenzeitliche Änderungen und zeigt die Gesamtschau. Rückfragen bleiben im Issue.

Damit ist der manuelle Arbeitsweg vom RE zum Analysten und zurück geprüft. Eine automatische Reaktion auf Kommentare, eine gemeinsame dauerhaft laufende Chat-Instanz oder spätere Workerübergaben sind dadurch nicht eingerichtet.

## Was als Nächstes offen bleibt

Automatisierter Start und Ausführung, eigener technischer Analystenbenutzer, weitere Workerrollen und Veröffentlichung werden erst nach diesem ersten Durchlauf konkretisiert. Zugriffe und Inhalte des tatsächlichen Fachprojekts werden von dessen zuständiger Session eingerichtet; das Methodenrepository hält nur diese allgemeine Anleitung.
