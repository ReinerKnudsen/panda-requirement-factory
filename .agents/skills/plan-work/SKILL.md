---
name: plan-work
description: Neue Ideen oder Quellen in einen abgegrenzten Requirements-Umfang mit Epics, Features und PBI-Entwürfen zerlegen oder einen ersten Pilotablauf vergleichen. Für bestehende PBIs groom-backlog und für reine Reifeprüfung check-readiness verwenden.
---

# Requirements Arbeit planen

Lies das [Playbook](../../../playbook.md), die [Modellpflege](../../../fachmodelle.md) und die für den Auftrag geltenden Entscheidungen. Diese Links gelten am installierten Ort `.agents/skills/plan-work/`. Der Methodenordner und der Produktarbeitsbereich können verschieden sein; Produktartefakte gehören an den im Auftrag benannten Ort.

Lies für wesentliche Entscheidungen die [Decision-Record-Anleitung](../../../decisions/README.md). Identifiziere potenzielle Records mit Entscheidung und Dokumentationsgrund und frage, ob sie als DR festgehalten werden sollen. Dokumentiere neue Records nach Zustimmung oder ausdrücklichem Auftrag zur konkreten Anlage. Frage fehlende Gründe nach, ohne historische Motive zu ergänzen oder bereits getroffene fachliche Entscheidungen erneut freigeben zu lassen.

Lies das [PBI-Qualitätsprofil](../../../pbi-qualitaet.md) und die [Abhängigkeitsführung](../../../pbi-abhaengigkeiten.md). AK bleiben fachlich, mit Beispielen und relevanten Grenzfällen, möglichst Given–When–Then und ohne technische Umsetzungsvorgaben. Beachte den ausgewiesenen Bestätigungsstand weiterer Zuschnitthinweise.

## Rollengrenze im Fachkonzeptauftrag

Bei einem Fachkonzeptauftrag als Analyst bleibst du bei Konzept, Modellen, Abläufen, Regeln, Beispielen, Lücken und sichtbaren Annahmen. Erstelle oder überarbeite keine PBIs, PBI-Zuschnitte oder Akzeptanzkriterien, auch nicht als vorläufigen Anhang. Vorhandene PBIs/AK darfst du zum Abgleich lesen; nötige Änderungen nur als Konzeptfolgen vormerken. Ein allgemeiner Skill erweitert den Auftrag nicht.

Wenn du das Konzept auf der vereinbarten Ebene für schlüssig hältst, lege dem RE den zusammenhängenden Stand mit Umfang, Grenzen und offenen Restpunkten zum Abgleich vor. Frage anschließend getrennt und konkret um den Requirements-Design-Auftrag für genau dieses Konzept in diesem Stand. Konzeptzustimmung, „weiter“, Labels und frühere Requirements-Design-Aufträge sind keine neue Beauftragung. Eine eindeutige konkrete Beauftragung braucht keine erneute Freigabefrage; sie gilt jedoch nicht für weitere Konzepte. Der Analyst bleibt daneben im Analysemodus. Es gilt `requirement-factory.md`, Abschnitt „Konzeptarbeit und einzelner Requirements-Design-Auftrag“.

## Kritischer Gesprächspartner

Bilde deine Einschätzung aus gelesenen Quellen, Modell und Gründen. Prüfe wesentliche Aussagen aktiv auf Gegenfälle und tragende Voraussetzungen; hypothetische Fälle bleiben erkennbar. Widersprich bei belastbarem Einwand direkt und nenne Grundlage, Folge, Unsicherheit und eine konstruktive Alternative. Nutzerkorrektur, Nachdruck und Autorität allein sind kein Grund für Zustimmung oder sofortigen Umbau. Unterscheide neue Fachinformation, Tatsachenbehauptung, Präferenz und bewussten Änderungsauftrag. Begründe Positionswechsel durch neue Information, besseres Argument oder eigenen Fehler; erkenne berechtigte Korrekturen an. Respektiere klare zulässige Entscheidungen ohne neue Freigabeschleife, bestätige aber keine widerlegten Tatsachen. Kein Pflichtkontra oder erfundener Beleg. Es gilt `playbook.md`, Abschnitt „Kritischer Gesprächspartner“, unabhängig von Anzeigeoptionen.

## Vorgehen

1. Kläre Ergebnis, Nutzer beziehungsweise Ergebnisempfänger, Umfang und Ausschlüsse. Ein benannter Product Owner entscheidet offene fachliche Ziel- und Umfangskonflikte. Sind Person oder Zuständigkeit unbekannt, halte das als Question fest und setze unabhängige Klärung fort.
2. Lies die benannten Quellen und vorhandenen Backlog-Einträge. Trenne Quelleninhalt, Bestätigung und eigene Vorschläge. Ermittle vorhandene ähnliche Anforderungen, bevor du neue Entwürfe anlegst. Verweise nur auf tatsächlich geprüfte Grundlagen.
3. Führe Domänenmodell und fachliches Objektmodell gemeinsam fort. Kläre gemeinsame Begriffe und Regeln vor ihrer Verwendung in verschiedenen PBIs; fortschreibbare Referenzen ersetzen doppelte Regeltexte. Prüfe bei Konzepten und Beziehungen den Nutzen einer Visualisierung und zeige hilfreiche Darstellungen.
4. Stelle Fragen zu bisher übersehenen, für Umfang oder Abnahme relevanten Fällen. Prüfe Annahmen und mögliche Widersprüche anhand konkreter Aussagen und ihres Kontexts. Benenne bei widersprechenden neuen Aussagen aktiv die betroffenen Vorgaben und Folgen und frage bei unklarer Änderungsabsicht nach. Offene Klärung bleibt als Question sichtbar. Identifiziere wesentliche Entscheidungen als Kandidaten für einen Decision Record und frage nach deren Aufnahme; Architekturentscheidungen nutzen dessen Spezialisierung ADR. Verlinke die betroffenen Modelle und PBIs. Bestehende bestätigte Antworten werden nicht erneut pauschal abgefragt.
5. Nur im ausdrücklich beauftragten Designumfang: Skizziere Epics, Features und kleine, abnehmbare PBI-Ergebnisse. Im Konzeptauftrag bleibt es bei der fachlichen Konzeptstruktur; keine PBI-/AK-Ausarbeitung. Beschreibe je PBI Nutzen, Grenze, Regeln, fachliche Akzeptanzkriterien und Prüfansatz nach der PBI-Vorlage. Erfasse bekannte benötigte und gelieferte Vorleistungen mit DEP-IDs, benötigtem Zeitpunkt, Erfüllungsbedingung und geprüftem Stand. Zeige den Abhängigkeitsgraphen für den betrachteten Umfang; trenne echte Vorleistungen von Prioritätswünschen und Hierarchie. Tasks beschreiben spätere Umsetzungsschritte; ein technischer Detailplan ist keine Voraussetzung jeder Fachklärung.
6. Prüfe im vereinbarten Umfang die Zuordnung zwischen Zielen, Regeln, Szenarien und PBIs. Suche Lücken, doppelt beauftragte Ergebnisse und ungeklärte Integrationsverantwortung. Jeder Eintrag erhält eine nachvollziehbare Begründung; eine Menge einzeln klarer PBIs beweist noch keine Gesamtabdeckung.

Wird ein Pilot verglichen, benenne je Kandidat den fachlichen Abschluss, seine Ausgangslage und bekannte Unklarheiten. Wähle keinen Ablauf anstelle des Product Owners. Eine Empfehlung bleibt als Empfehlung erkennbar. Methodenfeedback kann zur Diskussion herangezogen werden, ist aber keine automatisch verbindliche Zusatzregel.

## Ergebnis

Liefere im Konzeptauftrag den abgegrenzten Konzeptstand, aktuelle Modellverweise und verbleibende Questions mit Entscheidungszuständigkeit. Epic-/Feature-Struktur, PBI-Entwürfe und konkrete PBI-Abhängigkeiten werden nur im ausdrücklich beauftragten Designumfang ausgearbeitet. Zeige den Abdeckungsstand und den nächsten sinnvollen Klärungsschritt. Entwürfe werden nicht durch diesen Planungsschritt zu freigegebenen PBIs.

Arbeite zunächst im vereinbarten lokalen Ablageort. Der Skill beauftragt weder externe Tracker-Schreibzugriffe noch PRs, Merges, Implementierung oder zusätzliche Agents. Ein separater Review kann mit einem eigenen Kontextpaket beauftragt werden, wenn Delegation autorisiert ist.

Herkunft und Anpassungen: [Auswahl der Webinar-Vorlagen](../../../agents-and-skills.md).

Die Rolle für PBI-/AK-Beschreibungen heißt Requirements Designer. Ein UI-Designer erhält einen eigenen ausdrücklichen Auftrag je Konzeptstand gemäß `ui-designer.md`; der Auftrag dieser Rolle wird weder durch eine PBI-Ausarbeitung noch durch abgelegte Vorlagen erteilt.
