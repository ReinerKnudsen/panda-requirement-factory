# Auswahl und Anpassung der Webinar Agents und Skills

Die bereitgestellten Vorlagen unter [agents and skills](<agents and skills/>) wurden am 9. Dezember 2026 geprüft: sechs Skills, eine Agentendefinition und die mitgelieferten Skripte und Plugin-Dateien. Für die aktuelle Requirements-Arbeit sind drei Skills und der Junior-Engineer-Reviewer lokal übernommen und angepasst. Die Originaldateien bleiben unverändert.

## Übernommene Definitionen

| Vorlage | Lokale Fassung | Nutzen im Playbook |
| --- | --- | --- |
| plan-work | [Skill](.agents/skills/plan-work/SKILL.md) | Ideen und Quellen in abgegrenzte Arbeit mit Epics, Features, PBIs und Abhängigkeiten überführen. |
| groom-backlog | [Skill](.agents/skills/groom-backlog/SKILL.md) | Bestehende PBIs klären, Antworten in betroffene Unterlagen einarbeiten und erneut prüfen. |
| check-readiness | [Skill](.agents/skills/check-readiness/SKILL.md) | Nur lesend prüfen; Umsetzungsreife, Startblocker und unvollständige Prüfgrundlagen getrennt berichten. |
| junior-engineer | [Codex-Agentendefinition](.codex/agents/junior-engineer.toml) | PBIs und AK mit einem Feature als Kontext prüfen; keine weiteren Fachinformationen, kein Memory und keine Dateiänderungen. |

Die Skills liegen unter `.agents/skills/`; die für Codex angepasste Agentendefinition unter `.codex/agents/`. Dies entspricht den dokumentierten Ablageorten für [Skills](https://developers.openai.com/codex/skills/) und [projektbezogene Custom Agents](https://learn.chatgpt.com/docs/agent-configuration/subagents#custom-agents). Die Claude-Vorlage wurde in das Codex-TOML-Format übertragen. Modell und Reasoning-Einstellung werden nicht fest vorgegeben. Die Rolle formuliert einen lesenden Auftrag; die tatsächlichen Ausführungsberechtigungen stammen aus der jeweiligen Sitzung.

Beispielaufträge sind „Nutze $plan-work für diesen neuen Umfang“, „Überarbeite diese PBIs mit $groom-backlog“ und „Prüfe dieses PBI mit $check-readiness“. Für den Junior Engineer werden ausschließlich ein Feature als Kontext sowie dessen PBIs und AK als fachliche Inhalte übergeben. Zusätzliche Fachinformationen oder Parameter und Memory sind ausgeschlossen. Jeder Lauf beginnt neu. Mensch und beauftragende Session entscheiden gemeinsam über den Nutzen der Befunde; siehe [Einsatz und Auftragsvorlage](junior-review.md). Eine Definition oder ein Skill-Aufruf belegt noch keinen durchgeführten unabhängigen Review.

## Entwurfsrollen der Factory

Der bisherige Designer heißt **Requirements Designer** und beschreibt die Anforderungen in PBIs und AK. Der zusätzliche [UI-Designer](ui-designer.md) gestaltet vollständige Bedienabläufe, Ansichten und Zustände. Beide sind getrennte, je Konzept ausdrücklich beauftragte Rollen. Die Definitionen in `requirement-factory.md` und der UI-Auftragsvorlage sind der Arbeitsrahmen; daraus entstehen keine automatisch laufenden Agenten. Für den UI-Designer wird im Fachrepository `ui-design/` mit Vorlagen- und Entwurfsbereich eingerichtet. Er erhält die zum Auftrag gehörenden vorhandenen Entwürfe und Fachgrundlagen; die streng begrenzte Kontextregel des Junior Engineers bleibt ausschließlich dessen Review vorbehalten.

## Eigener Initialisierungsskill

Zusätzlich zu den übernommenen Webinar-Vorlagen ist [initialize-factory](.agents/skills/initialize-factory/SKILL.md) für den Auftrag „Initialisiere die Factory“ ausgearbeitet. Er richtet im ausdrücklich bestimmten Fachprojekt die Vorlagen, kleine Projektanbindung und fehlenden RE-Labels ein und aktiviert sie über einen begrenzten Einrichtungs-MR, soweit die Projektregeln dies zulassen. Er startet keine fachliche Analyse oder weiteren Worker und verändert keine Mitglieder oder Schutzregeln. Das lokale Hilfsskript ist ohne Netzwerkzugriff mit temporären Git-Repositories geprüft; die tatsächliche GitLab-Einrichtung im Fachprojekt bleibt ein eigener Anwendungslauf.

Für die Erkennung in neuen Fachprojekt-Sessions wird der Skill einmalig auf dem Arbeitsplatz bereitgestellt. Er referenziert die Factory-Version und übernimmt kein fachliches Projektgedächtnis. Die [Startanleitung](factory-start.md) beschreibt Vorbedingungen und Ergebnisstatus.

## Eigener Aktualisierungsskill

[update-factory](.agents/skills/update-factory/SKILL.md) ergänzt die Erstinitialisierung um den ausdrücklichen Auftrag „Aktualisiere die Factory“. Er bindet das Fachprojekt an den gewählten neuen Methodencommit, führt bestehende Feature-Vorlagen per Dreiwegevergleich mit lokalen Anpassungen zusammen und aktiviert den begrenzten Update-MR gemäß Projektregeln. Vorhandene Issues, fachliche Bestände und Labelmetadaten bleiben erhalten. Ein bereits aktueller Stand erzeugt keine erneute Änderung. Beide Factory-Skills werden gemeinsam bereitgestellt und nutzen den lokalen Dateihelfer im Initialisierungsskill. Die bestehenden Planungs-, Grooming- und Reviewrollen bleiben davon getrennt.

## Ergänzende lokal installierte Skills

PDF-Erstellung und reMarkable-Export nutzen zusätzlich Skills, die zunächst nur lokal vorlagen. Weitergebbare Kopien ihrer Anweisungen liegen unter [skills-share](skills-share/README.md). Der PDF-Skill stammt aus dem OpenAI Codex PDF-Paket; der reMarkable-Skill wurde für projektunabhängige Weitergabe von persönlichen Namen bereinigt und enthält die erforderlichen lokalen CSS- und Shell-Dateien. Diese Ablage installiert keine Laufzeitwerkzeuge und enthält keine rmapi-Anmeldung.

Die persönliche `engineer-requirements`-Skill ist ein älterer Entwurf und passt nicht vollständig zu den aktuellen Rollengrenzen und Anforderungen des Playbooks; sie wird daher nicht mitgeliefert. OpenSpec bleibt eine optionale, noch nicht integrierte Methode; die lokale Vorlagensammlung wird nicht als aktive Skilldefinition ausgegeben.

## Analystenzugang und Arbeitsplatzbereitstellung

[use-analyst](.agents/skills/use-analyst/SKILL.md) verbindet die beauftragte Featureanalyse mit einem lokalen Projektbotzugang aus `.env.analyst`. Der Helfer akzeptiert nur einen geprüften Projektbot für das Zielprojekt, verwendet die HTTPS-API direkt und verändert keine persönliche GitLab-Anmeldung. Der [Installer](scripts/install_factory_skills.py) stellt standardmäßig nur diesen Skill auf einem weiteren Arbeitsplatz bereit; Initialisierung und Update werden mit `--with-maintenance` ausdrücklich ergänzt. Die [Onboarding-Anleitung](onboarding-re.md) trennt Softwareeinrichtung, lokale Geheimnisbereitstellung, Verbindungsprüfung und den ersten echten RE-Durchlauf.

## Zusammenspiel der übernommenen Definitionen

Die Verbindungen zeigen Arbeitsübergaben. Der reguläre Junior-Review beginnt, wenn der RE ein Feature als vollständig definiert benannt hat, und wird von einer Prüfung gegen die Definition of Ready unterschieden. Der Junior liefert eine einfache Erkenntnisliste. Erst deren gemeinsame Besprechung führt zu beauftragten Änderungen; ein zusätzlicher Bewertungsbogen ist nicht erforderlich.

```mermaid
flowchart TD
  P["plan-work: neue Arbeit planen"] -->|liefert Entwürfe für| G["groom-backlog: Anforderungen überarbeiten"]
  G -->|lässt prüfen| C["check-readiness: nur prüfen"]
  C -->|liefert Befunde an| G
  G -->|Feature mit PBIs und AK| J["junior-engineer: neuer Review ohne Memory"]
  J -->|Befundbericht| M["Mensch und beauftragende Session"]
  M -->|gemeinsam beauftragte Klärungen| G
```

Visualisierungsprüfung: Die Übersicht verdeutlicht die verschiedenen Tätigkeiten und die Nutzung eines Skills durch eine Agentenrolle. Sie wird bei einer Änderung ihrer Verantwortlichkeiten fortgeschrieben.

## Bewusst angepasste Vorgaben

Die Webinar-Vorlagen beschreiben ein konkretes Beispielprojekt. Die lokalen Fassungen übertragen die Arbeitsweisen auf eine allgemeine Requirements-Methode.

- **Ablage und Werkzeuge:** Die lokalen Fassungen verwenden lokale Arbeitsunterlagen und Azure-Begriffe. Die Skills berechtigen nicht zu externen Schreibzugriffen.
- **Gemeinsame Grundlagen:** Geteilte Begriffe, Regeln und Entscheidungen werden explizit referenziert und gemeinsam fortgeschrieben. Ein vorab zu mergender technischer Vertrag mit unveränderlichen Namen wäre für unseren frühen Fachklärungsprozess zu starr.
- **Abnahme und Tests:** Fachliche Ergebnisse, Akzeptanzkriterien und Prüfansätze stehen im Mittelpunkt. Ein bestimmter Playwright-/Vitest-Test, vorhandener Code oder ein PR-Zuschnitt sind keine pauschalen Eintrittsbedingungen. PBI-Größe richtet sich nach dem Playbook.
- **Befunde:** Fehlender Verweis, fehlende Information und echte Entscheidung werden unterschieden. Ein nicht mitgelieferter Kontextteil beweist keine fehlende Anforderung. Umsetzungsreife und Startbarkeit bleiben getrennt.
- **Fragen und Widersprüche:** Die neuen Nutzervorgaben sind in Planung, Überarbeitung und Review enthalten. Bei widersprechenden Aussagen werden die betroffenen Vorgaben und Folgen aktiv benannt; eine unklare Änderungsabsicht wird erfragt. Reale fachliche Konflikte gehen an den benannten Product Owner. Fachliche Fragen betreffen Verhalten, Nutzen und Abnahme; innerhalb bestätigter Anforderungen und Randbedingungen wählen die Implementierenden den technischen Weg selbst.
- **Reviews:** Es gibt weder eine behauptete Garantie für Implementierung in einem Versuch noch eine starre 14-Tage-Grenze oder feste Zahl von Reviewrunden. Neue relevante Erkenntnisse und Änderungen bestimmen den Prüfbedarf. Ein unabhängiger Review wird nur als solcher bezeichnet, wenn er tatsächlich erfolgt ist.
- **Autonomie:** Keine automatische Delegation, keine neue Freigabeschleife für jede Textkorrektur und kein Modellwechsel. Bestätigte Entscheidungen und bereits erteilte Autorisierung werden berücksichtigt. Die endgültige Produktbestätigung erfolgt im mit dem Product Owner vereinbarten Rahmen.
- **Unsere Arbeitsgrundlagen:** Domänenmodell, Objektmodell und Visualisierungsprüfung werden mitgeführt. Noch offene Vorschläge aus Methodenfeedback oder zum Use-Case-Katalog werden nicht durch die Übernahme der Skills automatisch verbindlich.
- **Decision Records:** Die lokalen Fassungen nutzen die [Record-Anleitung](decisions/README.md). Planung und Grooming identifizieren Kandidaten, fragen nach deren Aufnahme und dokumentieren beauftragte Records mit belegten Gründen; die lesenden Prüfer bewerten diese Nachweise. Fehlende historische Motive werden nicht erfunden und eine Dokumentationslücke nicht automatisch als ungetroffene Entscheidung behandelt.
- **PBI-Qualität und Abhängigkeiten:** Das [Qualitätsprofil](pbi-qualitaet.md) konkretisiert fachliche Kriterien mit Beispielen, relevanten Grenzen und möglichst GWT, ohne technische Umsetzungsvorgaben. Die [Abhängigkeitsführung](pbi-abhaengigkeiten.md) ergänzt DEP-Verweise, Vorleistungen, Zeitpunkt und Erfüllungsnachweis sowie einen aktuellen Graphen. Planung und Grooming pflegen diese Angaben; Readiness-Prüfung und Reviewer prüfen sie nur. Weitergehende Zuschnitthinweise behalten ihren ausgewiesenen Entwurfsstatus.

## Vorerst zurückgestellte Vorlagen

| Vorlage | Bewertung und möglicher späterer Einsatz |
| --- | --- |
| obsidian-vault | Nützliche Ablage- und Verweispflege für einen tatsächlich gewählten Obsidian-Vault. Derzeit ist das Repository führend; ein Vault ist nicht vereinbart. Feste Vault-Namen, Bases und CLI-Aufrufe werden deshalb nicht übernommen. |
| create-screenshot-gallery | Für späteres Prototyp- oder Implementierungsfeedback interessant. Die Vorlage setzt eine laufende Anwendung, konkrete lokale Server-, Authentifizierungs- und Seed-Konventionen voraus. Screenshots ersetzen keine Konzept- oder Objektvisualisierung. |
| record-video-walkthrough | Für spätere ausführbare Abläufe interessant. Die Vorlage setzt bestehende Tests, eine konkrete Playwright-Konfiguration und eine laufende Umgebung voraus. Für die aktuelle Anforderungsklärung besteht dieser Bedarf noch nicht. |

Die Hilfsskripte, das Obsidian-Plugin und dessen Installationsskript wurden gelesen, aber nicht ausgeführt oder installiert. Das Installationsskript würde einen Vault und dessen Plugin-Zustand ändern; der Indexgenerator erstellt beziehungsweise überschreibt Vault-Indizes. Diese Aktionen sind nicht Teil der lokalen Übernahme. Die Originale bleiben für eine spätere gezielte Anpassung verfügbar.

## Quellenstand der übernommenen Vorlagen

Die Pfade beziehen sich auf das bereitgestellte Verzeichnis `agents and skills`. SHA-256 bezeichnet die unveränderte Eingabedatei, nicht die angepasste lokale Fassung.

| Quelle | SHA-256 |
| --- | --- |
| .agents/skills/plan-work/SKILL.md | `756a5fd7af9793222429c54ed27330b2b7e47905ba29b117eb88aa1d20e1cc8b` |
| .agents/skills/groom-backlog/SKILL.md | `20bdb16f772ef0c8c7112a8dc899f0668eac0de673c775e10ee5bf5a6f618f4d` |
| .agents/skills/check-readiness/SKILL.md | `6071f7efd6f64853a914dbfaf605a488cffe604f6340679367b3736e5dce0044` |
| .claude/agents/junior-engineer.md | `adc4afbf862121a99fa9a983c6cc5cef76048a4203ebf23ebd528c3eb4f6a296` |

## Validierung und Erprobung

Die drei lokalen Skills haben den offiziellen `quick_validate.py` des Skill-Creators bestanden. Die Agentendefinition wurde als TOML eingelesen und auf die dokumentierten Pflichtfelder geprüft. Die Erweiterung vom 11. Dezember 2026 schaltet unterstützte Memory-, Shell-, App-, Plugin- und Berechtigungsanfragefunktionen ab; sie überschreibt weder Modell noch Sandbox des Aufrufers. Strukturprüfung und lokale Funktionsschalter sind kein Nachweis der Isolation eines tatsächlichen Reviewer-Laufs. Die bereitgestellten Originaldateien wurden bei der Übernahme anhand ihrer SHA-256-Prüfsummen geprüft und im Rahmen der Anpassung nicht verändert.

Diese Strukturprüfung ersetzt keine fachliche Erprobung. Für den Junior Engineer liegt ein anhand der Rohereignisse geprüfter einzelner Textreview ohne zusätzliche Fachinformationen, Memory oder Werkzeugversuche vor; Prozess und Eingabe wurden gesondert abgegrenzt. Seine fachliche Nützlichkeit ist noch gemeinsam zu beurteilen. Daraus folgt kein Wirksamkeitsnachweis für sämtliche Skills oder eine vollständige technische Isolation des Hosts; siehe [FB-017](feedback/methodik/FB-017-bewertung.md). Unterschiede zwischen bloßer Neubewertung, unabhängigem Reviewer-Lauf und nachgewiesenen Ausführungsgrenzen bleiben sichtbar.
