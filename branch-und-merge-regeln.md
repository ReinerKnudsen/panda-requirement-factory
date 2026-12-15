# Parallel arbeiten und gemeinsam zusammenführen

Bestätigte Arbeitsregeln vom 15. Dezember 2026. Main darf klar gekennzeichnete Entwürfe enthalten. Main bezeichnet den gemeinsamen versionierten Stand, keine pauschale fachliche Freigabe. Die Git-Arbeit und Konfliktprüfung übernehmen die Assistenten.

## Arbeitsauftrag, Branch und Worktree

Jeder abgegrenzte schreibende Auftrag erhält einen eigenen Branch und eine getrennte Arbeitskopie. Branches werden nach Auftrag statt dauerhaft nach Person geführt; Standardpräfix ist `codex/`. Eine Session ist für die Schreibarbeit im Auftrag zuständig. Auftrag, verantwortlicher RE, Ausgangscommit, erlaubte Schreibbereiche und Ergebnisort bleiben nachvollziehbar. Die Übersicht und der MR verweisen aufeinander, soweit diese Angaben verfügbar sind.

Vor Beginn prüft der Assistent Git-Status, Remotes, aktuellen Main und vorhandene Arbeitsaufträge. Er erhält fremde oder unabhängige Änderungen und arbeitet gegebenenfalls in einer zusätzlichen isolierten Arbeitskopie. Ein Branchwechsel im gemeinsam beschriebenen Arbeitsverzeichnis ersetzt keinen eigenen Worktree.

## Entwürfe in Main

Ein Entwurf nennt seinen Status direkt am Inhalt, den betrachteten Umfang, offene Fragen und gegebenenfalls stabile AN-IDs. Bestätigte Anteile und offene Ausgestaltung bleiben unterscheidbar. Ein Merge bestätigt weder fachlichen Umfang noch Implementierungsreife und startet keinen Requirements Designer, Junior oder Implementierungsauftrag. Eine spätere Änderung prüft den dann aktuellen Main erneut.

## Zusammenführung durch den Assistenten

1. Vor dem MR zusammengehörige Änderungen gezielt prüfen und committen. Keine pauschale Aufnahme fremder Dateien, Geheimnisse oder Laufdaten.
2. Vor dem Merge den aktuellen Main abrufen und gegen Ausgangsstand sowie Entwurf abgleichen. Bereits gemeinsame Commits nicht durch unnötiges Umschreiben veröffentlichter Historie ersetzen. Kein Force-Push, Reset oder Verwerfen fremder Änderungen als routinemäßige Konfliktlösung.
3. Sowohl Git-Konflikte als auch fachliche Überschneidungen prüfen: Begriffe, Zustände, Rollen, Regeln, Geltungsbereiche, Questions, Annahmen, Abdeckung und Abhängigkeiten. Ein konfliktfreier Git-Merge belegt keine fachliche Konsistenz. Relevante inzwischen geänderte Issue-Inhalte ebenfalls berücksichtigen.
4. Formale und aus bestätigten Vorgaben eindeutig lösbare Konflikte selbst auflösen; bereits getroffene Entscheidungen erhalten. Der Integrator gibt solche Befunde direkt an den Requirements Designer. Bei echter fachlicher Mehrdeutigkeit die betroffenen Aussagen, Quellen, Folgen und einen Lösungsvorschlag dem Analysten mit RE vorlegen. Nicht auflösbare fachliche Konflikte und Prioritätsentscheidungen gehen an den PO. Nur betroffene Teile zurückstellen.
5. Den aufgelösten Gesamtstand mit angemessenen Prüfungen validieren. Im MR Entwurfsstatus, relevante Querschnittsänderungen, Konfliktlösung und verbleibende Grenzen benennen. CI-, Review-, Berechtigungs- und Schutzregeln einhalten. Konkrete Merge-Aufträge selbst ausführen; aus diesen Arbeitsregeln keine pauschale Freigabe jedes neuen MRs ableiten.
6. Nach dem Merge den tatsächlichen Main und relevante führende Fundstellen rückprüfen. Arbeitsauftrag und Übersicht fortschreiben. Neue Aufträge beginnen vom aktuellen gemeinsamen Stand. Branches und Worktrees nur aufgabenbezogen und ohne Verlust noch benötigter Arbeit aufräumen.

## Gemeinsame Issues und Modelle

GitLab-Issue-Beschreibungen und Kommentare sind unabhängig von Git-Branches. Pro Feature-Issue koordiniert ein zuständiger RE die führende Beschreibung; die Assistenten stimmen die schreibende Session ab. Beiträge anderer REs bleiben möglich. Vor Änderungen Beschreibung und relevante Antworten erneut lesen und den Stand prüfen; der bestehende Clientvergleich ist keine atomare Serversperre.

Gemeinsame Modelle und Regeln werden als Querschnittsänderungen kenntlich gemacht. Bei parallelen Arbeiten an demselben Gegenstand Ergebnisse und Schreibbereiche vorher abgrenzen. Für den Einstieg ist parallele Arbeit an unterschiedlichen Features empfohlen; dies ist keine allgemeine Sperre gemeinsamer Featurearbeit.

```mermaid
flowchart LR
  M["Aktueller Main, auch gekennzeichnete Entwürfe"] --> A["Auftrag A: eigener Branch und Worktree"]
  M --> B["Auftrag B: eigener Branch und Worktree"]
  A --> P["Assistent / Integrator: aktueller Stand und Konflikte"]
  B --> P
  P -->|Eindeutig lösbar und geprüft| R["MR gemäß Projektregeln"]
  P -->|Fachliche Entscheidung nötig| H["Analyst, RE und gegebenenfalls PO"]
  H --> P
  R --> M
```

Visualisierungsprüfung: Der Ablauf zeigt getrennte Schreibarbeit und einen gemeinsamen fachlichen Abgleich. Der MR ist kein fachlicher Freigabestatus.
