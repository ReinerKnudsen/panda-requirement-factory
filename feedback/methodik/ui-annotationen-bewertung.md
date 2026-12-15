# UI-Annotationen als begrenzte Änderungsaufträge

Einordnung: Methodische Rückmeldung zur komponentenbezogenen Diskussion interaktiver UI-Entwürfe. Zunächst als Vorschlag bewertet, anschließend durch ausdrücklichen Nutzerauftrag verbindlich übernommen: Jede interaktive UI-Vorschau ermöglicht Komponentenannotationen; der UI-Designer bearbeitet sie sofort innerhalb des beauftragten Konzepts und der festgelegten Zuständigkeiten. Produktinhalte, konkrete Implementierungen und Laufstände werden nicht übernommen.

## Methodische Bedeutung

Eine Annotation direkt an einer Komponente kann den Bezug zwischen Rückmeldung und Entwurf deutlicher machen als ein freistehender Kommentar. Dafür müssen Komponente und betrachtete Entwurfsfassung nachvollziehbar sein. Ein Komponentenbezug allein benennt bei einem zwischenzeitlich geänderten Entwurf noch keinen eindeutigen Änderungsgegenstand.

Die bestehende Regel in [UI-Designer](../../ui-designer.md) schließt einen bewusst vereinbarten Annotationsmodus nicht aus: Ein ausdrücklicher konkreter Änderungsauftrag kann über die Oberfläche erteilt werden. Eine bloße Rückmeldung oder Frage ist deshalb aber nicht automatisch ein Umbauauftrag. Die Bedeutung der Abgabe muss für den RE verständlich sein. Der Nutzer legt die sofortige Bearbeitung verbindlich fest. Insbesondere ersetzt sofortige Bearbeitung nicht das kritische Prüfen der gewünschten Änderung.

## Übernommene Regel und Ausgestaltung

- Jede interaktive UI-Vorschau bietet Annotationen direkt an Komponenten. Die Abgabe beauftragt die sofortige Bearbeitung innerhalb des bestehenden Konzeptauftrags, ohne weitere Start-/Fortsetzungsbestätigung. Bei laufender Arbeit wird die Annotation unmittelbar angenommen und sichtbar zur geordneten Bearbeitung vorgemerkt. Keine Dauererlaubnis für weitere Konzepte.
- Bei einer Annotation Komponente, Entwurfsfassung und konkreten Änderungswunsch erhalten. Vor Bearbeitung prüfen, ob der Bezug noch passt; überholte Rückmeldungen nicht blind auf den neuen Stand anwenden.
- Mehrere Änderungsaufträge innerhalb derselben Schreibzuständigkeit nacheinander bearbeiten und ihren Bezug zum Ergebnis sichtbar halten. Doppelte Übermittlung darf nicht ungeprüft doppelte Änderungen auslösen. Die Regel legt keine bestimmte Warteschlange oder technische Laufumgebung fest.
- Reine Gestaltungsänderungen innerhalb des bestehenden Auftrags bearbeiten. Fragen beantworten und bei belastbaren Einwänden widersprechen; neue fachliche Regeln, Umfangsänderungen und Konzeptwechsel an Analyst/RE zurückgeben. PBI-/AK-Arbeit bleibt beim dafür beauftragten Requirements Designer.
- Eingang, Bearbeitung, nötige Rückfrage und Ergebnis nachvollziehbar zeigen. Ein technisch abgeschlossener Auftrag bedeutet weder menschliche Zustimmung zum Entwurf noch fachliche Freigabe.

Die Methode beschreibt das gewünschte Rückmeldeverhalten, ohne daraus allgemein zusätzliche unabhängige Agentenläufe, eine bestimmte Speicherung oder weitere Phasenlabels vorzuschreiben. Die bestehenden Rollengrenzen gelten auch bei einer automatisierten Auslösung weiter.

## Aussagegrenzen und Erprobung

Tests von Bedienung, Speicherung oder mit simuliertem Modellprozess belegen nur den jeweils geprüften technischen Ablauf. Sie belegen weder eine tatsächlich ausgeführte UI-Überarbeitung noch deren Qualität oder kritisches Gesprächsverhalten. Für eine methodische Bewertung sind später konkrete reale Annotationsrunden darauf zu prüfen, ob Bezug, Auftrag und Grenzen verstanden wurden und das Ergebnis nachvollziehbar zurückkommt. Die allgemeine Pflicht stammt aus dem ausdrücklichen Nutzerauftrag; ihre Wirksamkeit ist damit noch nicht empirisch nachgewiesen.

Entschieden sind die allgemeine Pflicht zu Komponentenannotationen und deren sofortige Bearbeitung. Die frühere Frage nach einem optionalen Sammelmodus ist für diesen Rückmeldeweg geschlossen. Konkret bereitzustellen und zu prüfen bleiben die verständliche Bedienung, die tatsächliche Auslösung, eindeutige Entwurfsbezüge und die Qualität realer Bearbeitungsrunden. Führende Regel: [Playbook](../../playbook.md#verbindliche-annotationen-in-interaktiven-ui-vorschauen).

Visualisierungsprüfung: Der vorhandene Rollengraph im Playbook reicht für Zuständigkeiten und Rückwege. Ein weiterer allgemeiner Graph würde hier wenig ergänzen; die komponentenbezogene Darstellung ist Gegenstand der verbindlich geforderten Vorschaufunktion.
