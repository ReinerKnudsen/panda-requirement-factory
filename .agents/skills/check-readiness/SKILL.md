---
name: check-readiness
description: Ein PBI oder einen ausdrücklich abgegrenzten Backlog-Umfang gegen die geltende Definition of Ready prüfen, einschließlich Startblockern und geänderten Grundlagen. Liefert nur eine Bewertung; für Einarbeitung groom-backlog verwenden.
---

# Umsetzungsreife prüfen

Dieser Skill liest und berichtet. Er verändert weder PBIs und Modelle noch Tracker-Zustände. Lies die [Definition of Ready im Playbook](../../../playbook.md#definition-of-ready-für-ein-pbi) und die [Modellpflege](../../../fachmodelle.md). Links gelten am installierten Ort `.agents/skills/check-readiness/`.

Lies die [Decision-Record-Anleitung](../../../decisions/README.md) zur Einordnung von Entscheidung, Begründung und Status. Dieser Prüfauftrag erstellt oder ändert keine Records.

Lies das [PBI-Qualitätsprofil](../../../pbi-qualitaet.md) und die [Abhängigkeitsführung](../../../pbi-abhaengigkeiten.md). AK bleiben fachlich, mit Beispielen und relevanten Grenzfällen, möglichst Given–When–Then und ohne technische Umsetzungsvorgaben. Beachte den ausgewiesenen Bestätigungsstand weiterer Zuschnitthinweise.

Dieser Skill prüft die Angaben und Darstellungen nur; er ändert auch das Abhängigkeitsverzeichnis nicht.

## Prüfgrundlage

Benötigt werden das benannte PBI beziehungsweise der Umfang mit Stand, seine expliziten Quellen und Modellreferenzen, relevante Questions und Decision Records einschließlich ADRs, Abhängigkeiten und vorhandene Reviewnachweise. Lies die benötigten Referenzen. Fehlt Zugang oder ein Kontextteil, dokumentiere die Prüfgrenze; behaupte nicht, die Information existiere auch außerhalb des Pakets nicht.

## Einzelnes PBI

Prüfe die geltenden Ready-Kriterien mit Fundstellen. Insbesondere:

- Sind Ergebnis, Nutzen, Grenzen und fachliche Begriffe verständlich und begründet?
- Stimmen betroffene Domänen- und Objektmodelle mit dem PBI überein? Ist die Visualisierungsprüfung erkennbar und sind verwendete Ansichten aktuell und hilfreich?
- Sind Kriterien fachlich beobachtbar prüfbar, mit Beispielen, relevanten Grenzfällen und einem geeigneten fachlichen Prüfansatz? Sind sie möglichst Given–When–Then und frei von technischen Umsetzungsvorgaben?
- Sind Größe, Abhängigkeiten und Integrationsverantwortung plausibel? Haben bekannte Beziehungen DEP-Verweise, eine konkrete Vorleistung, den benötigten Zeitpunkt, eine Erfüllungsbedingung und einen tatsächlich geprüften Stand? Stimmen PBI-Verweise, Verzeichnis und Graph überein? Sind vermutete oder ungeprüfte Beziehungen kenntlich und Startblocker von späteren Hindernissen getrennt? Sind relevante Fragen, Entscheidungen und Vorleistungen geklärt?
- Gibt es übersehene Annahmen oder widersprüchliche Aussagen in Umfang, Regeln, Kriterien oder Quellen? Belege beide Seiten; unterscheide echten Widerspruch, Mehrdeutigkeit, dokumentierte Änderung und noch fehlende Information.
- Sind vorhandene Referenzen und Reviewstände nachvollziehbar und für den aktuellen Stand noch aussagekräftig?
- Sind wesentliche Entscheidungen samt belegten Gründen und Folgen nachvollziehbar? Sind Vorschlag, angenommene und ersetzte Entscheidung unterscheidbar und mit den Kriterien konsistent? Eine fehlende historische Begründung ist eine Dokumentationslücke; bewerte ihre konkrete Auswirkung, statt eine bereits bestätigte Entscheidung automatisch als offen zu behandeln.

Prüfe nur materiell nötige Angaben. Innerhalb bestätigter Anforderungen und Randbedingungen liegt die Wahl des technischen Weges bei den Implementierenden. Frage nach technischen Entscheidungen, soweit sie das fachliche Verhalten, die Abnahme oder wesentliche verbindliche Vorgaben beeinflussen. Nicht anwendbare Kriterien werden mit Grund markiert; fehlende Prüfgrundlagen bleiben als solche erkennbar. Technische Pfade dürfen nachweislich durch ein verlinktes Vorgänger-PBI entstehen. Ausführbarer Testcode ist keine pauschale Voraussetzung.

Benutze bestätigte Entscheidungen als Grundlage. Nicht angenommene Methodenfeedback-Vorschläge ändern die Definition of Ready nicht. Ein nicht blockierender offener Punkt ist von einer wesentlichen unentschiedenen Anforderung zu unterscheiden; begründe die Einordnung anhand des aktuellen Playbooks.

## Abgegrenzter Backlog

Nur wenn dieser Umfang beauftragt ist: Prüfe zusätzlich die Abdeckungsmatrix gemäß Playbook vorwärts von Zielen, Regeln und Szenarien zu PBIs und rückwärts von PBIs zu ihren Gründen. Suche Lücken, Doppelaufträge, Konflikte und Brüche in End-to-End-Übergängen. Ein einzelner PBI-Pass ist kein Nachweis der Gesamtabdeckung.

## Ausgabe

- Geprüftes Objekt, Stand und tatsächlich gelesene Grundlagen; fehlende Referenzen oder Zugänge.
- Je Kriterium: erfüllt, nicht erfüllt, nicht anwendbar oder nicht prüfbar, mit Begründung.
- Befunde mit stabiler ID, Fundstelle, konkretem Gegenbeispiel, Auswirkung und Blockierungswirkung. Kennzeichne fehlenden Verweis, fehlende Information oder echte Entscheidung; fachliche Entscheidungsfragen gehen an den Product Owner.
- Getrennte Bewertung: umsetzungsreif empfohlen, nicht umsetzungsreif oder nicht abschließend prüfbar; außerdem startbar beziehungsweise benannte Startblocker. Nenne bei Änderungen die betroffenen Grundlagen und den erforderlichen neuen Reviewumfang.
- Konkreter nächster Schritt. Eine Empfehlung ist keine Produktfreigabe. Unabhängigkeit wird nur behauptet, wenn der Review entsprechend durchgeführt wurde.

Herkunft und Anpassungen: [Auswahl der Webinar-Vorlagen](../../../agents-and-skills.md).
