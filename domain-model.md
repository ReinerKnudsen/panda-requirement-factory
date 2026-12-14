# Begriffsmodell für Agentic Requirements Engineering

Dieses Modell beschreibt die Arbeitsobjekte des Playbooks. Die jeweilige Produktdomäne wird im zugehörigen Produktarbeitsbereich modelliert. Die Azure-Begriffe bilden das Grundgerüst; die zusätzlichen Beziehungen und Qualitätsregeln sind ein Methodenentwurf.

## Product Owner als verbindliche Rolle

Jedes Vorhaben hat einen benannten Product Owner. Er ist der Ansprechpartner für offene fachliche Konflikt- und Prioritätsentscheidungen, die sich nicht aus bestätigten Grundlagen auflösen lassen. Die fachliche Mitwirkung weiterer Stakeholder erfolgt über den Product Owner. Welche Person diese Rolle im konkreten Vorhaben übernimmt, wird festgehalten.

## Hierarchie der Entwicklungsarbeit

| Begriff | Bedeutung | Abgrenzung im Playbook |
| --- | --- | --- |
| Epic | Große Initiative oder Zielsetzung, die mehrere Features bündelt. | Benennt angestrebte Wirkung und Umfang. |
| Feature | Zusammenhängende Fähigkeit mit erkennbarem Nutzen, die mehrere PBIs umfassen kann. | Beschreibt die Fähigkeit einschließlich ihrer Grenzen. |
| Product Backlog Item oder PBI | Planbare Einheit von Produktarbeit; im Azure-Scrum-Prozess unterhalb eines Features. | Beschreibt ein abnehmbares Ergebnis und seine Akzeptanzkriterien; soll innerhalb eines Sprints umsetzbar sein. |
| Task | Konkreter Arbeitsschritt zur Umsetzung eines PBI. | Beschreibt die Durchführung; die Produktabnahme bleibt am PBI verankert. |

Die Hierarchie entspricht dem [Azure-Boards-Modell für Epics und Features](https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/define-features-epics?view=azure-devops). Die Zuordnung von PBIs, Akzeptanzkriterien und Tasks orientiert sich am [Azure-Scrum-Prozess](https://learn.microsoft.com/en-us/azure/devops/boards/work-items/guidance/scrum-process-workflow?view=azure-devops).

Im Playbook erhält ein PBI genau ein primäres Feature und ein Task genau ein primäres PBI. Weitere Zusammenhänge werden verlinkt. Fachliche Abhängigkeiten bilden einen eigenen Graphen; die Elternbeziehung bedeutet weder Reihenfolge noch Abhängigkeit. Ein PBI kann auch technische Befähigung liefern, wenn deren Nutzen und Abnahme konkret benannt sind. Eine User-Story-Formulierung ist dafür keine Pflicht.

## Ergänzende Arbeitsobjekte

| Begriff | Inhalt und Funktion |
| --- | --- |
| Quelle | Dokument, Gesprächsaussage, Beobachtung oder bestehendes Systemverhalten mit Herkunft, Fundstelle und Gültigkeit. Liefert Evidenz, wird aber erst durch Einordnung zur Anforderungsgrundlage. |
| Domänenmodell | Gemeinsames Verständnis von Fachbegriffen, Rollen, Regeln, Systemkontext und fachlichen Zusammenhängen. Wird ab Beginn gemeinsam mit dem fachlichen Objektmodell fortgeschrieben. |
| Fachliches Objektmodell | Strukturansicht mit fachlichen Objekttypen, Identität, Attributen, Beziehungen, Kardinalitäten und Lebenszyklen. Vertieft das Domänenmodell und legt zunächst keine technische Umsetzung fest. |
| Geschäftsvorfall und Use Case | Als ergänzender Katalog vorgeschlagen: Geschäftsvorfälle beschreiben fachliche Vorgänge bis zu einem Ergebnis; Use Cases beschreiben darin Systeminteraktionen externer Akteure für einen Nutzen. Die Systemgrenze unterscheidet die Sichten. |
| Anforderung oder Regel | Identifizierbare Aussage über benötigtes Verhalten, Qualität oder eine Randbedingung. Kann in einem Feature oder PBI stehen oder bei mehrfacher Verwendung zentral referenziert werden. |
| Akzeptanzkriterium | Testbare, positiv beschriebene fachliche Sollbedingung für die Abnahme eines PBI: Unter benannten Bedingungen muss der erwartete Zustand beziehungsweise Ausgang vorliegen. Mit Beispielen, relevanten Grenzfällen und möglichst fachlichen Testfällen. Wenn geeignet Given–When–Then; ohne technische Umsetzungsvorgaben. |
| PBI-Abhängigkeit | Gerichtete Beziehung von einem liefernden zu einem benötigenden PBI, mit benannter Vorleistung, Zeitpunkt des Bedarfs, Erfüllungsbedingung und geprüftem Stand. Erhält eine DEP-ID und bildet keine weitere Backlog-Ebene. |
| Question | Explizite Unklarheit mit Betroffenen, zuständiger Person, Auswirkung und dokumentierter Auflösung. Kann mehrere Arbeitsobjekte blockieren. |
| Annahme | Aussage, deren Bestätigung noch aussteht, mit stabiler AN-ID, Geltungsbereich und Folgen. Nach Bestätigung wird die Aussage als Fakt geführt; der bisherige AN-Eintrag bleibt als Herkunftsverweis erhalten. Siehe [Annahmen eindeutig referenzieren](playbook.md#annahmen-eindeutig-referenzieren). |
| Decision Record | Dauerhafte Dokumentation einer wesentlichen fachlichen, methodischen, organisatorischen oder architektonischen Entscheidung mit Kontext, Gründen, betrachteten Alternativen, Folgen und Herkunft. Bestehende DEC-IDs können dafür verwendet werden. |
| ADR | Architecture Decision Record: die architektonische Spezialisierung eines Decision Records. Bestehende ADR-IDs bleiben erhalten; ein ADR kann mehrere Features oder PBIs betreffen. |
| Abdeckungseintrag | Verbindung zwischen einer Anforderung beziehungsweise einem Szenario und den erfüllenden PBIs samt Akzeptanzkriterien. Macht Lücken und Überschneidungen sichtbar. |
| Baseline | Benannter, geprüfter Stand aus Umfang, Quellenständen, Anforderungen, PBIs und Entscheidungen für eine Übergabe. |

Quellen, Regeln, Decision Records und Abdeckungseinträge ergänzen die Nachvollziehbarkeit. Sie bilden keine zusätzlichen Backlog-Ebenen. Questions erfassen Unklarheiten; wesentliche daraus entstehende Entscheidungen erhalten einen verlinkten Decision Record. Kleine Tatsachenklärungen können mit Quelle bei Question oder Anforderung bleiben. ADR bleibt Architekturentscheidungen vorbehalten, während der allgemeinere Decision Record auch andere Entscheidungsarten abdeckt. Anleitung, Vorlage und erste Records stehen im [Entscheidungsverzeichnis](decisions/README.md).

Domänenmodell und Objektmodell sind zusammengehörige Sichten. Ihre Mindestinhalte, laufende Pflege und ein Vorschlag für den Katalog von Geschäftsvorfällen stehen in der [Anleitung zur Modellpflege](fachmodelle.md). Jede Fachregel hat eine führende Ablage und wird aus den anderen Sichten referenziert.

Das [Qualitätsprofil](pbi-qualitaet.md) konkretisiert Kriterien und PBI-Beschreibung. Die [Abhängigkeitsführung](pbi-abhaengigkeiten.md) beschreibt Vorleistungen und ihre Sichtbarkeit. Hierarchie, Priorisierung und tatsächliche Abhängigkeit bleiben unterschiedliche Beziehungen.

```mermaid
flowchart TD
  E[Epic] -->|bündelt| F[Feature]
  F -->|bündelt| P[PBI]
  P -->|wird umgesetzt durch| T[Task]
  P -->|wird abgenommen anhand von| A[Akzeptanzkriterien]
  S[Quellen und Fachmodelle] -->|begründen| R[Anforderungen und Regeln]
  R -->|werden abgedeckt durch| P
  Q[Questions] -.->|klären oder blockieren| R
  D["Decision Records einschließlich ADRs"] -.->|begründen Vorgaben für| P
```

## Skill und Agent

Ein **Skill** ist eine wiederverwendbare Anleitung für eine abgegrenzte Tätigkeit. Er beschreibt Auslöser, benötigte Eingaben, Arbeitsschritte, Ausgaben und Qualitätskriterien; ergänzende Vorlagen oder Skripte sind möglich. Beispiel: „Prüfe ein PBI gegen die Definition of Ready und liefere belegte Befunde.“ Das entspricht dem [Codex-Konzept für Skills](https://developers.openai.com/codex/skills/).

Ein **Agent** ist eine ausführende KI-Instanz. Er erhält einen Auftrag, verarbeitet Kontext, nutzt erlaubte Werkzeuge und liefert ein Ergebnis. Eine **Agentenrolle** legt wiederkehrende Verantwortlichkeiten und Grenzen fest; eine **Agentendefinition** beschreibt diese Rolle wiederverwendbar. Ein **Subagent** bearbeitet einen delegierten Teilauftrag in einem eigenen Agenten-Thread. Siehe [Codex Subagents](https://developers.openai.com/codex/subagents/).

Ein Agent kann mehrere Skills verwenden. Derselbe Skill kann von unterschiedlichen Agents verwendet werden. Die Rolle „Junior Engineer“ könnte beispielsweise den Skill „PBI auf Umsetzungsreife prüfen“ ausführen. Für einen unabhängigen Review erhält sie das PBI und dessen explizite Referenzen, ohne das vorbereitende Gespräch als stillschweigenden Kontext vorauszusetzen.

Eine Rollenbeschreibung allein erzeugt keine weitere Agenteninstanz. Zum Erproben der Methode können Mensch und ein Agent zunächst mehrere Tätigkeiten nacheinander übernehmen; ein separater Review wird als eigener Schritt kenntlich gemacht.
