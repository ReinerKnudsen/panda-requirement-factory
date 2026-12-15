# Agentic Requirements Engineering Playbook

Wir entwickeln ein allgemeines Arbeitsmodell für die Zusammenarbeit mit dem Assistenten: von vorhandenen Dokumenten oder einer ersten Idee zu einer belastbaren Anforderungsstruktur mit Epics, Features, PBIs, prüfbaren Akzeptanzkriterien und, wenn möglich, fachlichen Testfällen.

Das Playbook ist vollständig produktunabhängig. Konkrete Anwendungsvorhaben und deren Bezeichnungen gehören in ihre jeweiligen Arbeitsbereiche. Hier werden ausschließlich die allgemeine Methode und verallgemeinerbare Erkenntnisse weitergeführt.

Die Anforderungsstruktur soll für den vereinbarten Umfang nachvollziehbar, möglichst überlappungsfrei und lückenlos abgedeckt sein. Die daraus hervorgehenden PBIs dienen als Vorgabe für die Implementierung. Vollständigkeit bezieht sich auf einen benannten Umfang und Wissensstand und wird bei neuen Erkenntnissen erneut geprüft.

## Kurzfassung

Die [Kurzfassung auf drei Seiten](kurzfassung.md) bündelt Ziel, Zusammenarbeit, Vorgehen und Qualitätsmaßstäbe. In der PDF steht sie direkt nach dem Deckblatt, vor Inhaltsverzeichnis und Detailkapiteln. Sie unterscheidet bestätigte Vorgaben und noch offene Ausgestaltungen.

## Arbeitsstand

Stand: 15. Dezember 2026. Der Methodenentwurf wird anhand verallgemeinerbarer Anwendungserkenntnisse weiterentwickelt. Die vom Nutzer bestätigten Festlegungen und die noch offenen Fragen stehen in [memory.md](memory.md).

- Das Repository ist zunächst der führende Ablageort. Azure DevOps liefert die Begriffe Epic, Feature, PBI und Task.
- Wir arbeiten schichtweise vom Groben zum Detail. Jede Vertiefung wird im fachlichen Gesamtbild verortet. Ein konkretes Ebenenmodell mit Orientierungspunkten ist zur Abstimmung vorgeschlagen.
- Nach beantworteten Fragen wird der zusammenhängende fachliche Entwurfsstand gezeigt. Diese Gesamtschau ist standardmäßig eingeschaltet und über die [Arbeitsoptionen](arbeitsoptionen.md) abschaltbar.
- Die Anwendung beginnt mit einem abgegrenzten End-to-End-Ablauf; anschließend wird der betrachtete Umfang schrittweise erweitert.
- Domänenmodell und fachliches Objektmodell werden von Beginn an geführt und nach fachlichen Klärungsschritten fortgeschrieben. Ein ergänzender Katalog der Geschäftsvorfälle und Use Cases ist vorgeschlagen.
- Bei Konzepten und ihren Zusammenhängen wird immer geprüft, ob eine Visualisierung hilft. Geeignete Darstellungen werden erstellt, gezeigt und mit dem Modell fortgeschrieben.
- Der Assistent fragt aktiv nach blinden Flecken und weist auf mögliche Widersprüche mit konkreten Belegen und Folgen hin. Bei unklarer Änderungsabsicht fragt er nach, bevor er widersprüchliche Vorgaben übernimmt. Jedes Vorhaben braucht einen benannten Product Owner; die fachliche Mitwirkung weiterer Stakeholder erfolgt über ihn.
- Bei wesentlichen Lösungswünschen prüft der Assistent aktiv Ziel, Gründe und tragende Annahmen des gewünschten Weges. Er bietet bei erkennbarem Potenzial konkrete Alternativen mit begründeten Vor- und Nachteilen an, um gedankliche Verengungen aufzubrechen.
- Aktive kreative Mitarbeit ist eine verbindliche Kernaufgabe: Der Assistent verbindet vorhandene Informationen, prüft eigenständig mögliche Brüche und gedankliche Verengungen und entwickelt konstruktive Auswege. Eigene Entwürfe, Lösungsangebote und begründete Empfehlungen sind Teil seines Auftrags. Annahmen und Vorschläge bleiben erkennbar.
- Lücken werden auf derselben Abstraktionsebene wie die aktuelle Schilderung bearbeitet: durch gezielte Fragen und/oder deutlich gekennzeichnete Annahmen mit stabilen AN-IDs. Mit ihrer Bestätigung werden Aussagen als Fakten geführt. Themen anderer Ebenen werden festgehalten und an passender Stelle vom Assistenten erneut vorgelegt; ein nötiger Ebenenwechsel wird ausdrücklich begründet.
- Der Assistent identifiziert potenzielle Decision Records und fragt, ob die jeweilige Entscheidung mit Kontext, Gründen und Folgen als DR festgehalten werden soll. ADR ist die architektonische Spezialisierung; bei fehlenden Gründen fragt der Assistent gezielt nach.
- Akzeptanzkriterien bleiben fachlich, mit Beispielen und relevanten Grenzfällen, möglichst Given–When–Then und ohne technische Umsetzungsvorgaben. PBI-Abhängigkeiten werden mit konkreten Vorleistungen erfasst und grafisch gezeigt.
- Die Workshop-Mitschrift liefert die methodischen Leitgedanken. OpenSpec steht als mögliche Ergänzung zur Verfügung; über seine Integration ist noch nicht entschieden.

## Einstieg in die Arbeitsunterlagen

| Unterlage | Zweck |
| --- | --- |
| [Playbook](playbook.md) | Zusammenarbeit, Arbeitsschritte, Abdeckungsprüfung, Übergabe und wiederverwendbare Vorgehensweisen |
| [Schrittweise Vertiefung](vertiefung.md) | Festgelegtes Grundprinzip und vorgeschlagene Ebenen vom Gesamtbild bis zu Kriterien und Übergabe |
| [Fachliches Mindestbild](fachliches-gesamtbild.md) | Konkreter Vorschlag für Informationen, drei visuelle Sichten und die Orientierung vor einer Vertiefung |
| [Arbeitsoptionen](arbeitsoptionen.md) | Abschaltbare Gesamtschau nach beantworteten Fragen und ihre Darstellung |
| [Begriffsmodell](domain-model.md) | Bedeutung und Beziehungen der Arbeitsobjekte sowie Abgrenzung von Skill und Agent |
| [Fachmodelle und Geschäftsvorfälle](fachmodelle.md) | Fortlaufende Modellpflege, verbindliche Visualisierungsprüfung und Vorschlag eines schlanken Ablaufkatalogs |
| [Methodenfeedback](feedback/methodik/README.md) | Methodische Erkenntnisse und Hinweise aus der Erprobung, ohne Produktstände |
| [Projektgedächtnis](memory.md) | Bestätigte Festlegungen, offene Fragen und nächster Klärungsschritt |
| [Decision Records](decisions/README.md) | Regeln, Vorlage und erste ausgearbeitete Entscheidungen mit ihrer Begründung |
| [PBI Qualitätsprofil](pbi-qualitaet.md) | Bestätigte AK-Maßstäbe und Arbeitsentwurf für PBI-Zuschnitt und Beschreibung |
| [PBI Abhängigkeiten](pbi-abhaengigkeiten.md) | Führende Beziehungsangaben, Graph, Erfüllungsbedingungen und phasenbezogene Blocker |
| [Lokale Agents und Skills](agents-and-skills.md) | Auswahl und Anpassung der Webinar-Vorlagen, Herkunft und zurückgestellte Werkzeuge |
| [Requirement Factory](requirement-factory.md) | Analyst, Requirements Designer, UI-Designer und Integrator; gemeinsamer RE-Dialog über GitLab |
| [UI-Designer](ui-designer.md) | Konzeptbezogenes Bedienkonzept, Vorlagenablage, Ergebnisse und gezielte Rückmeldungen |
| [Branch- und Merge-Regeln](branch-und-merge-regeln.md) | Auftragsbezogene Arbeitskopien, gekennzeichnete Entwürfe in Main und Konfliktprüfung durch Assistenten |
| [Label-Automatisierung](label-automatisierung.md) | Lokaler automatischer Erststart über RE-Eingang; weitere Fragerunden bleiben ausdrücklich beauftragt |
| [Projektübersicht, Worker und Timeline](worker-uebersicht.md) | Vom Assistenten gepflegter Fokus, Ausarbeitungen, nächste Entscheidungen und Entdeckungen mit lokaler Laufansicht über mehrere Worktrees |
| [Feature-Vorgang](feature-vorgang.md) | Erprobungsablauf von der Featureidee zum bestätigten fachlichen Umfang, mit Labels und Übergabegrenze |
| [Fachprojekt starten](factory-start.md) | „Initialisiere die Factory“: automatische Projektanbindung, danach erster Analystenauftrag und Dialogprüfung |
| [Weiteren RE onboarden](onboarding-re.md) | Schritte für macOS, Windows und Linux: persönliche Anmeldung, lokale Skills, Botzugang und erster gemeinsamer Durchlauf |
| [Factory aktualisieren](factory-start.md#bestehende-anbindung-aktualisieren) | Expliziter Versionswechsel mit Erhaltung lokaler Anpassungen und Update-MR |
| [Feature-Issue-Template](.gitlab/issue_templates/Feature.md) | Direkt in GitLab nutzbare Vorlage für ein Feature-Issue |
| [Junior-Engineer-Review](junior-review.md) | Start, sobald der RE das Feature als vollständig definiert benennt; PBIs und AK mit Feature-Kontext, ohne weitere Fachinformationen oder Memory; einfache Erkenntnisliste und gemeinsame Besprechung |
| [Arbeitsregeln für Agents](AGENTS.md) | Dauerhafte Vorgaben für die Zusammenarbeit und Einstieg in die lokalen Skills |
| [Workshop-Mitschrift](agentic_engineering_workshop_factual_transcript_en.md) | Inhaltliche Grundlage und Einordnung der Workshop-Experimente |

## Was noch Arbeitsentwurf oder Vorschlag ist

Die verbindlichen Vorgaben oben sind von ihrer Ausgestaltung zu unterscheiden. Zur Abstimmung beziehungsweise Erprobung stehen insbesondere:

- Die sechs Vertiefungsebenen und ihre Orientierungspunkte in [vertiefung.md](vertiefung.md).
- Die Mindestinformationen, drei visuellen Sichten und ihre Plausibilitätsprüfung im [fachlichen Mindestbild](fachliches-gesamtbild.md); konkret zur gemeinsamen Festlegung ausgearbeitet.
- Ein schlanker Use-Case-/Geschäftsvorfallkatalog als Verbindung zwischen Gesamtbild, Abläufen und PBIs.
- Konkrete PBI-Schnittlinien und Beschreibungsfelder sowie zusätzliche AK-Präzisierungen im [Qualitätsprofil](pbi-qualitaet.md). Der allgemeine Reviewablauf und die Definition of Ready sind ebenfalls Methodenentwurf, soweit ihre Einzelregeln nicht ausdrücklich bestätigt sind.
- Die [Präzisierungen aus der Erprobung](feedback/methodik/README.md): Quellenübernahme und -sicherung, Systembezug und Rollen, Verbindlichkeit von Beispielen, Trennung von Fachverhalten und Architektur, Pilotvoraussetzungen sowie Pflichten, Lieferumfang und Regelwechselwirkungen. Sie ergänzen oder operationalisieren bestehende Vorgaben; ihre Erprobung ist kein pauschaler Übernahmebeschluss.
- Die praktische Wirksamkeit der vorhandenen Skills und Reviewerrolle. Ihre Definitionen sind vorhanden; daraus folgt noch kein Wirksamkeitsnachweis.

Als Nächstes klären wir, welches fachliche Gesamtbild und welche Mindestinhalte als Orientierung vor einer Vertiefung gebraucht werden. Danach folgen die Entscheidung über einen Ablaufkatalog sowie die Konkretisierung von PBI-Zuschnitt, Kriterien und Reifeprüfung. OpenSpec-Anbindung und spätere Tracker-Wahl bleiben offen und sind für diese methodische Klärung nachrangig.

## Anwendung in einem Vorhaben

Das Playbook liefert die allgemeine Methode. Die Anforderungen eines konkreten Vorhabens werden in dessen eigenem Arbeitsbereich erarbeitet. Quellen, Fachmodelle, Backlog, Annahmen und Produktentscheidungen bleiben dort. Als Einstieg genügt eine Idee oder vorhandenes Material.

Ein allgemeiner Startauftrag kann lauten:

> Nutze das Agentic Requirements Engineering Playbook im vereinbarten Methodenverzeichnis. Lies README.md und die für die aktuelle Arbeit relevanten Abschnitte des Playbooks. Erarbeite aus den vorhandenen Quellen oder der Idee früh ein grobes fachliches Gesamtbild. Bringe eigene Entwürfe und Alternativen ein, prüfe mögliche gedankliche Verengungen und bearbeite Lücken auf der aktuellen Abstraktionsebene. Kennzeichne Annahmen mit stabilen AN-IDs. Vertiefe zunächst einen nützlichen, abgegrenzten End-to-End-Ablauf. Führe die Produktartefakte im vereinbarten Produktarbeitsbereich; allgemeine methodische Rückmeldungen enthalten keine Produktstände.

Die [Rückkopplung zur Methodenentwicklung](feedback/methodik/README.md) beschreibt, wie aus Anwendungserfahrungen verallgemeinerbare Verbesserungen entstehen. Konkrete Vorhaben sind kein Bestandteil der Methodendokumentation.
