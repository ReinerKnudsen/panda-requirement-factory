# Decision Records für das Requirements Engineering Playbook

Decision Records bewahren, welche wesentliche Entscheidung unter welchen Umständen getroffen wurde und warum sie sinnvoll erschien. Wir führen sie für fachliche, methodische, organisatorische und architektonische Entscheidungen. Ein Architecture Decision Record oder ADR ist die architektonische Spezialisierung dieses Formats.

Hier liegen Entscheidungen zur Methode. Produktentscheidungen und ihre Ergebnisse bleiben ausschließlich im Produktarbeitsbereich; hier wird nur ihre methodische Bedeutung ausgewertet. Bestehende IDs werden beibehalten: `DEC` für allgemeine Entscheidungen dieses Repositorys und `ADR` für Architekturentscheidungen. Der Begriff Decision Record verlangt kein zusätzliches ID-System.

## Verzeichnis der ausgearbeiteten Records

| ID | Entscheidung | Entscheidungsstatus | Dokumentationsstand |
| --- | --- | --- | --- |
| [DEC-001](DEC-001-repository-als-fuehrende-ablage.md) | Repository zunächst als führende Ablage | Angenommen | Ursprüngliche Begründung über Q-010 nachzufragen |
| [DEC-003](DEC-003-fachmodelle-fortschreiben.md) | Domänenmodell und fachliches Objektmodell gemeinsam fortschreiben | Angenommen, durch DEC-004 präzisiert | Bekannte Begründung und Folgen erfasst |
| [DEC-007](DEC-007-product-owner-benennen.md) | Jedes Vorhaben hat einen Product Owner | Angenommen | Anlass, Antwort und Folgen erfasst |
| [DEC-009](DEC-009-decision-records-fuehren.md) | Wesentliche Entscheidungen als Decision Records führen | Angenommen | Mit dem aktuellen Nutzerauftrag erfasst |
| [DEC-010](DEC-010-pbi-qualitaet-und-abhaengigkeiten.md) | Fachliche AK-Maßstäbe, PBI-Beschreibung und sichtbare Abhängigkeiten führen | Bestätigte Vorgaben angenommen | Ausgestaltung des Zuschnitts bleibt Arbeitsentwurf |
| [DEC-011](DEC-011-sollzustaende-und-testfaelle.md) | Sollzustand, Testbarkeit, möglichst Testfälle und positive Ergebnisbeschreibung für AK | Nutzervorgaben angenommen | Zusätzliche Präzisierungen zur Abstimmung gekennzeichnet |
| [DEC-012](DEC-012-methodik-und-produkt-trennen.md) | Allgemeine Methodik und Produktergebnisse strikt getrennt führen | Angenommen | Nutzerkorrektur und Vorgehenshinweise eingearbeitet |
| [DEC-013](DEC-013-gesamtschau-nach-antworten.md) | Abschaltbare Gesamtschau nach beantworteten Fragen | Nutzervorgabe angenommen | Standard ein und Darstellungsablauf durch den Assistenten ausgestaltet |
| [DEC-014](DEC-014-vom-groben-zum-detail.md) | Schichtweise vertiefen und Lücken auf derselben Abstraktionsebene bearbeiten | Grundprinzip und Ebenentreue angenommen | Konkrete Ebenen und Orientierungspunkte vorgeschlagen |
| [DEC-015](DEC-015-loesungswege-hinterfragen.md) | Lösungswege hinterfragen und im kreativen Dialog eigene Entwürfe und Alternativen einbringen | Nutzervorgaben angenommen | Begründungsprüfung um aktive Mitgestaltung präzisiert; Gesprächsbeiträge durch den Assistenten ausgestaltet |
| [DEC-016](DEC-016-fachliches-mindestbild.md) | Fachliches Mindestbild mit drei visuellen Sichten und gemeinsamer Prüfung | Vorgeschlagen | Konkrete Ausgestaltung für Q-013 zur gemeinsamen Festlegung |
| [DEC-017](DEC-017-produktunabhaengiges-playbook.md) | Playbook vollständig ohne Bezüge auf konkrete Anwendungsvorhaben führen | Angenommen | Inhalt, Ablagepfade, lokale Skills und Lesefassung werden produktunabhängig geführt |

Das [Kurzregister in memory.md](../memory.md) verweist auf ausgearbeitete Records. Weitere bestehende Entscheidungen werden bei konkretem Bedarf vertieft. Bereits ausführlich dokumentierte Abwägungen, etwa zur Auswahl der Webinar-Skills, bleiben an ihrer führenden Stelle verlinkt; sie werden nicht ohne Nutzen dupliziert.

## Wann ein Record entsteht

Der Assistent prüft beim Treffen oder Erkennen einer wesentlichen Entscheidung, ob deren Kontext und Begründung dauerhaft erhalten werden müssen. Ein Record ist insbesondere angebracht bei:

- Auswahl oder Änderung von Produktumfang, Pilot, MVP oder Prioritäten mit relevanten Alternativen oder Folgewirkungen.
- Fachregeln, Modellgrenzen und Qualitätsmaßstäben, deren Begründung für mehrere Anforderungen wichtig ist.
- Auflösung fachlicher Widersprüche oder bewusst eingegangenen Zielkonflikten.
- Architektur, Werkzeugwahl und Arbeitsregeln mit wesentlichen Auswirkungen oder Bindungen.

Eine einfache Tatsachenklärung kann mit Quelle bei Question oder Anforderung dokumentiert werden. Eine bloße redaktionelle Korrektur braucht keinen eigenen Record. Ein fehlender Record erzeugt keine neue Genehmigungspflicht für bereits autorisierte Arbeit.

Der Assistent macht geeignete Kandidaten aktiv kenntlich. Er nennt Entscheidung und Dokumentationsgrund und fragt, ob sie als DR festgehalten werden soll. Nach Zustimmung wird der Record angelegt. Eine bereits ausdrücklich beauftragte Anlage eines konkreten Records oder Fortschreibung einer konkreten Entscheidung wird direkt umgesetzt. Die Aufnahmefrage betrifft die dauerhafte Dokumentation und eröffnet keine bereits getroffene fachliche Entscheidung erneut. Bis zur Antwort bleibt der Kandidat erkennbar offen; andere autorisierte Arbeit kann weitergehen.

## Inhalt eines Decision Records

Nutze die [Vorlage](template.md) so knapp, wie es die Entscheidung erlaubt. Erkennbar sein müssen ID, Typ, Status, Geltungsbereich, Entscheidung und Erfassungszeitpunkt, entscheidende Person beziehungsweise zuständige Rolle, Anlass, maßgebliche Gründe, Konsequenzen und Quellen. Betrachtete Alternativen mit Ablehnungsgründen werden festgehalten, soweit sie tatsächlich diskutiert oder geprüft wurden. Annahmen, Unsicherheiten und noch ausstehende Bestätigung bleiben sichtbar.

Wenn eine Alternative nicht untersucht oder ein Grund nicht genannt wurde, wird diese Lücke benannt. Der Assistent ergänzt keine erfundenen Motive oder nachträglich scheinbar durchgeführten Vergleiche. Eine ausdrücklich delegierte Entscheidung des Assistenten wird mit Auftrag und Delegationsrahmen gekennzeichnet; ein Vorschlag wird dadurch nicht zur menschlichen Entscheidung.

## Fragen und Zuständigkeit

Bei einer bedeutsamen offenen Wahl stellt der Assistent eine konkrete Frage mit den relevanten Auswirkungen. Er klärt bei Bedarf: Was ist ausschlaggebend? Welche Alternative wurde erwogen? Welche Folgen nehmen wir in Kauf? Bereits bekannte Antworten werden nicht erneut abgefragt.

Bei rückwirkender Erfassung fragt der Assistent neutral nach einer fehlenden Begründung. Ein späterer Begründungsnachtrag erhält sein eigenes Datum und seine Herkunft; er wird nicht als damals dokumentierter Grund ausgegeben. Entscheidungsdatum und Erfassungsdatum bleiben unterscheidbar. Nicht bekannte Daten werden als unbekannt erfasst.

Fachliche Konflikt- und Prioritätsentscheidungen liegen beim benannten Product Owner. Für Architektur oder organisationsinterne Toolfreigaben wird die passende Zuständigkeit geklärt. Ein Record dokumentiert eine Entscheidung und deren Autorität; er erteilt keine fehlende Berechtigung und ersetzt keine tatsächlich noch ausstehende Entscheidung.

Steht eine neue Aussage zu einer bestätigten Vorgabe im Widerspruch, benennt der Assistent aktiv die Aussagen und Folgen und fragt bei unklarer Absicht nach der gewünschten Änderung. Eine ausdrücklich beauftragte Änderung wird nachvollziehbar fortgeschrieben. Ob die Änderung einen neuen oder einen Nachfolger-DR erhalten soll, wird als Dokumentationsfrage geklärt.

## Status und spätere Änderungen

Wir unterscheiden `vorgeschlagen`, `angenommen`, `verworfen` und `ersetzt`. Der Entscheidungsstatus wird von der Vollständigkeit seiner Dokumentation getrennt. Eine bereits bestätigte Entscheidung wird wegen einer fehlenden historischen Begründung nicht erneut zur offenen Entscheidung erklärt. Die Dokumentationslücke bleibt als Question mit ihrer tatsächlichen Auswirkung sichtbar.

Eine angenommene Entscheidung wird bei einer neuen fachlichen Richtung nicht stillschweigend umgeschrieben. Ein neuer Record begründet die neue Entscheidung und verweist auf den Vorgänger; der Vorgänger erhält den Status ersetzt und einen Nachfolgerverweis. Reine Erläuterungen oder belegte Begründungsnachträge können mit Herkunft ergänzt werden. Relevante neue Erkenntnisse, geänderte Rahmenbedingungen oder Widersprüche können eine erneute Entscheidung auslösen; es gibt dafür keine pauschale zeitliche Wiedervorlage.

## Bezug zu Questions und Implementierungsvorgaben

Eine Question beschreibt die offene Klärung. Ein Decision Record hält eine daraus entstandene wesentliche Entscheidung samt Gründen fest. Modelle, Regeln, Features und PBIs referenzieren den Record. Die Entscheidung allein schließt die Question noch nicht: Ihre Auswirkungen müssen in den betroffenen Unterlagen eingearbeitet sein.

```mermaid
flowchart TD
  Q["Question, Kontext und getroffene Entscheidung"] -->|Assistent erkennt| C["DR-Kandidat"]
  C -->|Aufnahmefrage| B["Zustimmung zur Dokumentation"]
  B -->|anlegen| D["Decision Record"]
  X["Konkreter Anlageauftrag"] -->|direkt umsetzen| D
  A["ADR"] -.->|Spezialfall Architektur| D
  D -->|begründet Vorgaben für| P["Modelle, Regeln und PBIs"]
  D -->|bei neuer Entscheidung und beauftragter Dokumentation| N["Nachfolgenden Record"]
```

Visualisierungsprüfung: Die Übersicht trennt das Erkennen eines DR-Kandidaten von der Zustimmung zur Dokumentation und zeigt den direkten Weg bei konkretem Anlageauftrag. Ein abgelehnter Dokumentationsvorschlag führt zu keinem neuen Record. ADR bleibt die architektonische Spezialisierung; Modelle und PBIs referenzieren die dokumentierten Entscheidungen.

Vor einer Ready-Bewertung wird geprüft, ob die relevanten Entscheidungen nachvollziehbar und mit den Kriterien konsistent sind und ob neue Entscheidungen ältere ersetzen. Die konkrete Blockierungswirkung einer offenen Entscheidung oder fehlenden Begründung wird anhand des betroffenen PBI beurteilt. Der Record ersetzt weder Akzeptanzkriterien noch Abdeckungsprüfung.
