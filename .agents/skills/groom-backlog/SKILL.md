---
name: groom-backlog
description: Vorhandene PBI-Entwürfe im vereinbarten Umfang fachlich klären und überarbeiten oder nach geänderten Grundlagen erneut prüfen. Für neue Arbeitsbereiche plan-work und für reine Prüfung ohne Änderungen check-readiness verwenden.
---

# Bestehende PBIs klären und überarbeiten

Lies das [Playbook](../../../playbook.md), insbesondere Definition of Ready, Abdeckung und Änderungen, sowie die [Modellpflege](../../../fachmodelle.md). Relative Links gelten am installierten Ort `.agents/skills/groom-backlog/`.

Lies bei relevanten Entscheidungen die [Decision-Record-Anleitung](../../../decisions/README.md). Identifiziere potenzielle Decision Records, erläutere den Dokumentationsgrund und frage nach ihrer Aufnahme. Dokumentiere neue Records nach Zustimmung oder ausdrücklichem Auftrag zur konkreten Anlage mit Kontext, belegten Gründen und Folgen; verlinke ihre Auswirkungen. Unbekannte historische Gründe bleiben als solche kenntlich und werden gezielt nachgefragt.

Lies das [PBI-Qualitätsprofil](../../../pbi-qualitaet.md) und die [Abhängigkeitsführung](../../../pbi-abhaengigkeiten.md). AK bleiben fachlich, mit Beispielen und relevanten Grenzfällen, möglichst Given–When–Then und ohne technische Umsetzungsvorgaben. Beachte den ausgewiesenen Bestätigungsstand weiterer Zuschnitthinweise.

## Rollengrenze im Fachkonzeptauftrag

Bei einem Fachkonzeptauftrag als Analyst bleibst du bei Konzept, Modellen, Abläufen, Regeln, Beispielen, Lücken und sichtbaren Annahmen. Erstelle oder überarbeite keine PBIs, PBI-Zuschnitte oder Akzeptanzkriterien, auch nicht als vorläufigen Anhang. Vorhandene PBIs/AK darfst du zum Abgleich lesen; nötige Änderungen nur als Konzeptfolgen vormerken. Ein allgemeiner Skill erweitert den Auftrag nicht.

Wenn du das Konzept auf der vereinbarten Ebene für schlüssig hältst, lege dem RE den zusammenhängenden Stand mit Umfang, Grenzen und offenen Restpunkten zum Abgleich vor. Frage anschließend getrennt und konkret um den Requirements-Design-Auftrag für genau dieses Konzept in diesem Stand. Konzeptzustimmung, „weiter“, Labels und frühere Requirements-Design-Aufträge sind keine neue Beauftragung. Eine eindeutige konkrete Beauftragung braucht keine erneute Freigabefrage; sie gilt jedoch nicht für weitere Konzepte. Der Analyst bleibt daneben im Analysemodus. Es gilt `requirement-factory.md`, Abschnitt „Konzeptarbeit und einzelner Requirements-Design-Auftrag“.

## Kritischer Gesprächspartner

Bilde deine Einschätzung aus gelesenen Quellen, Modell und Gründen. Prüfe wesentliche Aussagen aktiv auf Gegenfälle und tragende Voraussetzungen; hypothetische Fälle bleiben erkennbar. Widersprich bei belastbarem Einwand direkt und nenne Grundlage, Folge, Unsicherheit und eine konstruktive Alternative. Nutzerkorrektur, Nachdruck und Autorität allein sind kein Grund für Zustimmung oder sofortigen Umbau. Unterscheide neue Fachinformation, Tatsachenbehauptung, Präferenz und bewussten Änderungsauftrag. Begründe Positionswechsel durch neue Information, besseres Argument oder eigenen Fehler; erkenne berechtigte Korrekturen an. Respektiere klare zulässige Entscheidungen ohne neue Freigabeschleife, bestätige aber keine widerlegten Tatsachen. Kein Pflichtkontra oder erfundener Beleg. Es gilt `playbook.md`, Abschnitt „Kritischer Gesprächspartner“, unabhängig von Anzeigeoptionen.

## Vorgehen

Die folgenden Schreib- und Überarbeitungsschritte gelten nur für den beauftragten PBI-Überarbeitungsumfang. Im Fachkonzeptauftrag dienen vorhandene PBIs nur als Lese- und Klärungskontext; keine Schreibschritte an PBIs, AK oder ihrem Zuschnitt ausführen.

1. Verwende die beauftragten PBIs und ihren tatsächlichen Stand. Lies Beschreibungen, Kriterien, Questions, Decision Records einschließlich ADRs, Modellreferenzen und Abhängigkeiten. Bei erneuter Bearbeitung vergleiche die seit dem letzten Review veränderten Grundlagen. Ein Datum allein beweist weder Aktualität noch Veraltung.
2. Suche vorhandene Antworten, bevor du den Menschen fragst. Bei fehlendem Kontext unterscheide eine nicht mitgelieferte Information von einer nachweislich fehlenden Anforderung. Dokumentiere nur gelesene Quellen als Prüfgrundlage.
3. Prüfe Ziel, beobachtbares Ergebnis, Umfang, Regeln, relevante Varianten, Fehlerfälle und Qualitätsziele. Ergänze bislang nicht bedachte Fragen mit konkretem Fall und der Auswirkung auf Umsetzung oder Abnahme. Innerhalb bestätigter Anforderungen und Randbedingungen wählen die Implementierenden den technischen Weg selbst. Fachliche Auswirkungen einer technischen Wahl werden gezielt geklärt.
4. Benenne mögliche Widersprüche mit beiden Fundstellen. Kläre, ob dieselbe Bedeutung, derselbe Umfang und derselbe Stand gemeint sind. Benenne bei widersprechenden neuen Aussagen aktiv die betroffenen Vorgaben und Folgen und frage bei unklarer Änderungsabsicht nach. Explizit beauftragte Änderungen werden nachvollziehbar eingearbeitet. Offene fachliche Konflikte entscheidet der benannte Product Owner; nicht betroffene Bearbeitung kann weitergehen.
5. Nur innerhalb eines ausdrücklich beauftragten PBI-Überarbeitungsumfangs, nicht im Konzeptauftrag: Arbeite geklärte Antworten in das PBI und seine relevanten Modell- und Regelreferenzen ein. Betrifft eine Antwort mehrere PBIs, prüfe alle bekannten Betroffenen. Erhalte Herkunft, Begründungen und relevante frühere Entscheidungen. Ändert sich eine angenommene Entscheidung wesentlich, schlage einen Nachfolger-DR mit Verweis auf die frühere Begründung vor und frage nach dessen Aufnahme, soweit die konkrete Anlage nicht bereits beauftragt ist. Gemeinsame Regeln haben eine führende Ablage.
6. Nur im beauftragten PBI-Überarbeitungsumfang: Präzisiere fachliche Akzeptanzkriterien mit Beispielen und relevanten Grenzfällen, möglichst Given–When–Then, ohne technische Umsetzungsvorgaben. Geeignete fachliche Prüfansätze werden beschrieben; eine Testbibliothek wird dadurch nicht vorgeschrieben. Ein Prototyp oder ausführbarer Test ist nur dann nötig, wenn der konkrete Auftrag beziehungsweise die geltenden Anforderungen ihn erfordern. Prüfe bei Konzepten und Beziehungen Visualisierungen und halte hilfreiche Ansichten aktuell.
7. Begründe bei zu großem Umfang einen fachlichen Zuschnitt; ändere den vereinbarten Produktumfang nicht beiläufig. Aktualisiere Vorleistungen, DEP-Verweise, Abhängigkeitsverzeichnis, Graph und Abdeckung gemeinsam. Prüfe je Beziehung, ob sie den Start, die Integration, Abnahme oder Auslieferung betrifft und welche Bedingung ihre Erfüllung belegt. Zeige die geänderte Übersicht; der Vorgängerstatus allein beweist keine Erfüllung. Ein Skill erzeugt keine neue Genehmigungspflicht pro routinemäßiger Textkorrektur.
8. Führe die Readiness-Prüfung mit einem dokumentierten Kontextpaket durch. Wenn ein unabhängiger Reviewer beauftragt und verfügbar ist, gib ihm das fertige PBI und die expliziten Referenzen. Behaupte keine unabhängige Prüfung, wenn nur die eigene Überarbeitung geprüft wurde. Wiederhole Reviews bei relevanten Änderungen und stoppe ergebnislose Schleifen mit einer konkreten Zusammenfassung des verbleibenden Hindernisses.

## Ergebnis und Grenzen

Im ausdrücklich beauftragten PBI-Überarbeitungsumfang liefere überarbeitete PBIs, relevante Modelländerungen, beantwortete und verbleibende Questions sowie die Reviewbewertung. Im Fachkonzeptauftrag liefere ausschließlich Konzeptklärung, Modellbezüge und vorgemerkte Folgen für bestehende PBIs, keine PBI-/AK-Änderungen. Trenne Umsetzungsreife von Startbarkeit und benenne Vorleistungen. Die fachliche Bestätigung erfolgt durch den Product Owner im bereits vereinbarten Rahmen; fordere keine bereits erteilte Entscheidung erneut an.

Eine Question wird erst nach Einarbeitung ihrer Antwort geschlossen. Offene Questions außerhalb des betrachteten Umfangs blockieren nicht automatisch das PBI. Wende für konkrete Blocker die geltende Definition of Ready an.

Der Auftrag umfasst die vereinbarte Anforderungsbearbeitung, keine Implementierung und keinen pauschalen Wechsel externer Workflowzustände. Externe Änderungen benötigen den entsprechenden Nutzerauftrag. Delegation wird durch diesen Skill nicht selbstständig gestartet.

Herkunft und Anpassungen: [Auswahl der Webinar-Vorlagen](../../../agents-and-skills.md).

Die Rolle für PBI-/AK-Beschreibungen heißt Requirements Designer. Ein UI-Designer erhält einen eigenen ausdrücklichen Auftrag je Konzeptstand gemäß `ui-designer.md`; der Auftrag dieser Rolle wird weder durch eine PBI-Ausarbeitung noch durch abgelegte Vorlagen erteilt.
