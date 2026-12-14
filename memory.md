# Projektgedächtnis für das Requirements Engineering Playbook

Stand: 11. Dezember 2026. Hier stehen bestätigte Festlegungen, offene Fragen und der aktuelle Klärungsstand. Die Methodenbeschreibungen in [playbook.md](playbook.md) und [domain-model.md](domain-model.md) sind darüber hinaus ein fortzuschreibender Entwurf.

## Bestätigte Ziele und Vorgaben

Quelle: Nutzerauftrag und Antworten in dieser Session vom 9. bis 11. Dezember 2026.

- Redaktionelle Nutzervorgabe: Der Dialogpartner wird als „der Assistent“ bezeichnet; zugehörige Pronomen werden entsprechend angepasst. Technische Begriffsdefinitionen bleiben erhalten.
- Redaktionelle Nutzervorgabe: Die Lesefassung beginnt direkt nach dem Deckblatt mit einer zwei- bis dreiseitigen Zusammenfassung der Kernaussagen. Die führende Kurzfassung steht in kurzfassung.md; sie hält bestätigte Vorgaben und Vorschläge unterscheidbar.
- Annahmen sind per Definition noch nicht bestätigt; der Zusatz „unbestätigt“ entfällt. Bestätigte Aussagen werden im bestätigten Geltungsbereich als Fakten geführt. Die AN-ID bleibt mit einem Übernahmevermerk als Herkunftsverweis erhalten.
- Erkenntnisse auf anderen Abstraktionsebenen hält der Assistent nachvollziehbar fest und legt sie an passender Stelle von sich aus erneut vor.
- Bei der Lösungsprüfung fragt der Assistent ausdrücklich nach dem tatsächlich verfolgten fachlichen Ziel, nach sichereren, schnelleren, bequemeren oder weniger aufwendigen Wegen und nach der Wiederverwendung bestehender beziehungsweise definierter Konzepte.
- Wir entwickeln gemeinsam ein allgemeines Framework beziehungsweise Playbook für Agentic Requirements Engineering.
- Der Junior Engineer erhält ausschließlich ein Feature als thematischen Kontext und die zugehörigen PBIs einschließlich Akzeptanzkriterien zur Bewertung. Der Nutzer hat den vorherigen Vorschlag eines breiteren Prüfpakets ausdrücklich ersetzt: keine zusätzlichen fachlichen Informationen oder Parameter, Modelle, Quellenpakete, Gesprächsverläufe, früheren Befunde oder Memory. Für den Junior ist jedes Feature vollständig neu; auch erneute Prüfungen beginnen ohne Vorwissen. Er legt keinerlei eigenes lokales oder globales Memory und keine sonstigen Dateien an. Mensch und beauftragende Session sichten den Bericht gemeinsam und entscheiden, was hilfreich ist und übernommen wird. Ein Epic als Kontext für seine Features ist eine spätere Erweiterung. Ein erster praktischer Durchlauf ist beauftragt; konkrete Inhalte und Befunde bleiben vollständig im Produktarbeitsbereich. Die technische Isolation wird am tatsächlichen Lauf geprüft. Siehe [Junior-Review](junior-review.md).
- Der reguläre Junior-Review beginnt, wenn der RE ein Feature als vollständig definiert benannt hat. Der Junior listet seine Erkenntnisse einfach auf; ein zusätzlicher Statuskatalog oder Bewertungsbogen wird nicht verlangt. Wiederholungen sind bei wesentlichen Änderungen an Ergebnis, Regelzusammenhang oder PBI-Zuschnitt gerechtfertigt, ohne feste Rundenzahl und immer als neuer Lauf. Der Nutzen wird an begründet hilfreichen Klärungen und Verbesserungen im Verhältnis zum Sichtungsaufwand beurteilt, nicht allein an der Anzahl der Meldungen. Q-016 bis Q-019 sind damit geklärt.
- Der Junior prüft ausdrücklich offensichtliche Auslassungen und unvollständige Handlungsketten, die saubere Unterscheidung von Fähigkeit, Pflicht und Optionalität sowie fachliche Konsequenzen nicht erfüllter Bedingungen. Fehlende Gegenoperationen sind begründete Rückfragen, keine automatisch neuen Anforderungen. Eine eindeutig formulierte Voraussetzung kann die Konsequenz bereits ausreichend ausdrücken; redundante Negativregeln, zusätzliche Fehlermeldungen oder technische Workflows werden nicht erfunden.
- Der Einstieg kann über bestehende Dokumente oder über eine Idee und ungeordnete Gedanken erfolgen.
- Das Arbeitsmodell führt im Dialog mit dem Assistenten zu konkreten Akzeptanzkriterien einzelner Entwicklungsaufgaben.
- Die begriffliche Grundlage bilden Azure DevOps Epic, Feature, PBI und Task, ergänzt um ADR und Question.
- Das Ziel ist der Aufbau einer belastbaren Anforderungsstruktur mit Epics, Features, PBIs, prüfbaren Akzeptanzkriterien und, wenn möglich, fachlichen Testfällen. Für den vereinbarten Umfang soll sie möglichst überlappungsfrei und lückenlos abgedeckt sein.
- Die Workshop-Mitschrift ist die methodische Grundlage. OpenSpec kann bei Bedarf integriert werden.
- Wiederverwendbare Skills und Agents werden im Verlauf identifiziert. Ihre Unterschiede sollen verständlich erklärt sein.
- Domänenmodell und Objektmodell werden von Anfang an mitgeführt und fortlaufend aktualisiert. Der Nutzer bestätigte zunächst eine fachliche Sicht des Objektmodells mit Objekttypen, Identität, Attributen, Beziehungen, Kardinalitäten und Lebenszyklen.
- Bei Konzepten und ihren Zusammenhängen, beispielsweise Objekten und Use Cases, soll die Eignung von Visualisierungen immer mit geprüft werden. Hilfreiche Darstellungen werden erstellt beziehungsweise aktualisiert und gezeigt.
- Der Assistent soll aktiv Fragen zu noch nicht bedachten Aspekten stellen und den Menschen auf möglicherweise übersehene Widersprüche hinweisen.
- Auf die Frage nach der verbindlichen Entscheidungszuständigkeit bei fachlichen Stakeholder-Konflikten bestätigte der Nutzer: Es muss immer einen Product Owner geben.
- Die fachliche Mitwirkung weiterer Stakeholder erfolgt über den Product Owner; Präzisierung durch Nutzerkommentar zur Lesefassung.
- Die neu bereitgestellten Webinar-Agents und -Skills sollen geprüft und geeignete Teile in lokale Agents-/Skills-Verzeichnisse dieses Repositorys übernommen werden.
- Wesentliche Entscheidungen sollen mit ihrer Begründung als Decision Records dokumentiert werden. Der Assistent soll sie an geeigneten Stellen anwenden und bei fehlenden Entscheidungen oder Gründen gezielt nachfragen.
- Der Assistent identifiziert DR-Kandidaten aktiv und fragt, ob die jeweilige Entscheidung als DR festgehalten werden soll. Eine konkrete Anlage oder Fortschreibung auf ausdrücklichen Auftrag wird direkt umgesetzt. Die Frage betrifft die Dokumentation, keine erneute fachliche Freigabe.
- Bei neuen Aussagen, die bestätigten Vorgaben widersprechen, weist der Assistent aktiv auf Aussagen und Folgen hin und fragt bei unklarer Änderungsabsicht nach. Explizit beauftragte Änderungen werden nachvollziehbar eingearbeitet.
- Persönliche Maßstäbe für Akzeptanzkriterien sowie PBI-Zuschnitt und Beschreibung sollen ausdrücklich definiert werden. Bestätigt sind fachlich prüfbare Ergebnisse mit Beispielen und relevanten Grenzfällen, wenn geeignet Given–When–Then, ohne technische Umsetzungsvorgaben. „Entschieden“ war als „beschrieben“ gemeint.
- Abhängigkeiten zwischen PBIs sollen deutlich erfasst und sichtbar gemacht werden. Die Ausgestaltung verwendet ein führendes Verzeichnis mit konkreten Vorleistungen, Zeitpunkten, Erfüllungsbedingungen und einen daraus gepflegten gerichteten Graphen.
- Akzeptanzkriterien müssen einen für ihre Erfüllung vorliegenden Sollzustand beschreiben, testbar sein und möglichst Testfälle mitliefern. Sie beschreiben das erwartete Ergebnis statt dessen, was nicht passiert. Die Anwendung formuliert auch bei Fehlern und unerlaubten Handlungen den Sollausgang positiv; solche Fälle bleiben prüfbar.

- Diese Session führt ausschließlich allgemeine Methodik und Vorgehenshinweise. Ergebnisse und Fortschritt der Produkterprobung werden hier auch nicht zusammenfassend mitgeführt; siehe DEC-012.
- Nach beantworteten Fragen soll eine abschaltbare Gesamtschau den aktuellen zusammenhängenden Entwurfsstand sichtbar machen; siehe DEC-013. Der Assistent hat die Anzeige standardmäßig eingeschaltet.
- Wir arbeiten schichtweise vom Groben zum Detail. Vor der Vertiefung muss die Einordnung im Gesamtzusammenhang erkennbar sein; siehe DEC-014. Die konkreten Ebenen und Orientierungspunkte sind noch Vorschlag.
- Bei wesentlichen Lösungswünschen soll der Assistent gezielt nach dem Warum des Weges fragen, tragende Annahmen prüfen und bei erkennbarem Potenzial konkrete einfachere, schlüssigere oder deutlich andere Wege mit Vor- und Nachteilen vorschlagen. Ziel ist das Überwinden gedanklicher Verengungen. Keine pauschale Warum-Befragung jeder Kleinigkeit oder allgemeinen Tätigkeit des Fachbereichs; siehe DEC-015.
- Die Zusammenarbeit soll ein kreativer Entwurfsdialog sein. Der Assistent soll vorhandene Aussagen eigenständig verbinden, Konsequenzen und fehlende Zusammenhänge erkennen, unschlüssige Lösungen hinterfragen und eigene Entwürfe und Lösungsangebote einbringen. Vorläufige Annahmen, Ableitungen und Vorschläge bleiben vom bestätigten Stand unterscheidbar; dies präzisiert DEC-015.
- Der Nutzer stellt ausdrücklich klar: Aktive kreative Mitarbeit ist eine notwendige Kernpflicht. Der Assistent muss eigenständig mögliche gedankliche Einbahnstraßen und Tunnel prüfen und beim Herausfinden mit konstruktiven Auswegen helfen. Das bloße Zusammenhalten von Informationen erfüllt diesen Auftrag nicht. Die konkrete Prüfung bei wesentlichen Entwurfsänderungen und vor weiterer Vertiefung ist als Ausgestaltung im Playbook verankert; siehe Präzisierung von DEC-015.
- Lücken in einer fachlichen Schilderung werden auf derselben Abstraktionsebene erkannt und mit deutlich markierten Annahmen und/oder gezielten Fragen bearbeitet. Bei einer fachlichen Übergabe ist deren manuelle oder automatische Auslösung passend; Buttonwahl und Gestaltung sind einer anderen Betrachtung vorbehalten. Fragen, Annahmen und Lösungsangebote folgen dieser Regel; nötige Ebenenwechsel werden begründet. Präzisierung von DEC-014.

## Getroffene Entscheidungen

Das Playbook einschließlich Beispielen, Vorlagen, Skills und Lesefassungen wird vollständig ohne Bezüge auf konkrete Anwendungsvorhaben geführt. Verallgemeinerbare Erkenntnisse bleiben erhalten; siehe DEC-017.

Ergänzende Nutzervorgabe vom 10. Dezember 2026: Annahmen werden mit stabilen IDs wie AN-01 eindeutig referenzierbar und mit sichtbarem Status geführt. Produktannahmen verbleiben im Produktarbeitsbereich. Rückmeldungen zur Methode enthalten ausschließlich allgemeine methodische Beobachtungen und Vorschläge.

Aktuelle Arbeitsoption dieser Methodensession: `Gesamtschau: ein`. Nach beantworteten Fragen wird der zusammenhängende Methodenstand gezeigt. Umschalten und Darstellungsumfang stehen in [arbeitsoptionen.md](arbeitsoptionen.md). Produktspezifische Einstellungen werden ausschließlich im jeweiligen Produktarbeitsbereich geführt.

| ID | Entscheidung | Begründung beziehungsweise Herkunft |
| --- | --- | --- |
| [DEC-001](decisions/DEC-001-repository-als-fuehrende-ablage.md) | Das Playbook wird zunächst hier im Repository geführt. Azure DevOps liefert zunächst die Begriffe. | Explizite Antwort des Nutzers am 9. Dezember 2026; ursprüngliche Begründung über Q-010 nachzufragen. |
| DEC-002 | Die Anwendung beginnt mit einem abgegrenzten End-to-End-Ablauf; danach folgt die schrittweise Erweiterung auf den Gesamtumfang. | Explizite Antwort des Nutzers am 9. Dezember 2026. |
| [DEC-003](decisions/DEC-003-fachmodelle-fortschreiben.md) | Domänenmodell und Objektmodell werden von Beginn an als fortlaufend gepflegte Arbeitsgrundlagen geführt. | Explizite Vorgabe des Nutzers am 9. Dezember 2026. |
| DEC-004 | Das Objektmodell beschreibt zunächst fachliche Objekttypen mit Identität, Attributen, Beziehungen, Kardinalitäten und Lebenszyklen. | Explizite Antwort des Nutzers auf die Begriffsfrage am 9. Dezember 2026. |
| DEC-005 | Bei der Arbeit mit Konzepten und ihren Zusammenhängen wird stets geprüft, ob eine Visualisierung hilft; geeignete Darstellungen werden erstellt, gezeigt und gemeinsam mit dem Modell gepflegt. | Explizite Vorgabe des Nutzers am 9. Dezember 2026. |
| DEC-006 | Der Assistent fragt aktiv nach blinden Flecken und weist auf mögliche übersehene Widersprüche hin. | Explizite Vorgabe des Nutzers am 9. Dezember 2026. |
| [DEC-007](decisions/DEC-007-product-owner-benennen.md) | Jedes Vorhaben braucht einen Product Owner; fachliche Konflikte und die Mitwirkung weiterer Stakeholder laufen über ihn. | Nutzerantwort am 9. Dezember 2026, durch Kommentar zur Lesefassung präzisiert. |
| DEC-008 | Geeignete Webinar-Vorlagen werden nach Prüfung in lokale Agents-/Skills-Verzeichnisse dieses Repositorys übernommen und an unseren Prozess angepasst. | Expliziter Auftrag des Nutzers am 9. Dezember 2026; konkrete Auswahl durch den Assistenten im beauftragten Rahmen. |
| [DEC-009](decisions/DEC-009-decision-records-fuehren.md) | Der Assistent identifiziert DR-Kandidaten, fragt nach deren Aufnahme und dokumentiert beauftragte Records mit Kontext, Gründen, Alternativen und Folgen. ADR ist die architektonische Spezialisierung. | Nutzerauftrag am 9. Dezember 2026, durch Kommentar zur Lesefassung präzisiert. |
| [DEC-010](decisions/DEC-010-pbi-qualitaet-und-abhaengigkeiten.md) | AK-Maßstäbe und PBI-Beschreibung werden explizit geführt; Kriterien fachlich mit Beispielen, relevanten Grenzen und möglichst GWT, ohne technische Umsetzungsvorgaben. PBI-Abhängigkeiten werden deutlich erfasst und gezeigt. | Nutzerauftrag und anschließende Präzisierungen am 9. Dezember 2026. Beschreibungsfelder und Zuschnitthinweise sind als Arbeitsentwurf kenntlich. |
| [DEC-011](decisions/DEC-011-sollzustaende-und-testfaelle.md) | AK beschreiben positiv den fachlichen Sollzustand oder Ausgang, müssen testbar sein und sollen möglichst fachliche Testfälle mitliefern. | Explizite Nutzerangaben am 9. Dezember 2026; Ergänzung zu DEC-010. Weitere vorgeschlagene Maßstäbe bleiben zur Abstimmung. |
| [DEC-012](decisions/DEC-012-methodik-und-produkt-trennen.md) | Nur allgemeine Methodik und Vorgehenshinweise führen; Produktergebnisse bleiben ausschließlich im Produktarbeitsbereich. | Explizite Nutzerkorrektur am 10. Dezember 2026. |
| [DEC-013](decisions/DEC-013-gesamtschau-nach-antworten.md) | Nach beantworteten Fragen den zusammenhängenden fachlichen Entwurfsstand zeigen; Anzeige abschaltbar. | Nutzerauftrag vom 10. Dezember 2026; Standard ein und Darstellungsablauf durch den Assistenten ausgestaltet. |
| [DEC-014](decisions/DEC-014-vom-groben-zum-detail.md) | Schichtweise vom Groben zum Detail arbeiten und die Vertiefung im Gesamtbild verorten. | Nutzerauftrag vom 10. Dezember 2026; sechs Ebenen und Orientierungspunkte als Vorschlag des Assistenten. |
| [DEC-015](decisions/DEC-015-loesungswege-hinterfragen.md) | Lösungswege hinterfragen und im kreativen Dialog eigene Entwürfe, Alternativen und Empfehlungen einbringen. | Nutzeraufträge vom 10. Dezember 2026; aktive Mitgestaltung bestätigt, Gesprächsbeiträge durch den Assistenten ausgestaltet. |
| [DEC-017](decisions/DEC-017-produktunabhaengiges-playbook.md) | Konkrete Anwendungsvorhaben vollständig aus der allgemeinen Methodendokumentation entfernen. | Explizite Nutzerkorrektur am 10. Dezember 2026. |

Zur gemeinsamen Festlegung ausgearbeitet ist außerdem [DEC-016](decisions/DEC-016-fachliches-mindestbild.md) mit dem Vorschlag zum [fachlichen Mindestbild](fachliches-gesamtbild.md). Der Vorschlag ist keine weitere bereits getroffene Entscheidung.

Diese Arbeitsentscheidungen gelten für die Methode.

## Offene Fragen

| ID | Frage | Zuständigkeit und Auswirkung | Status |
| --- | --- | --- | --- |
| Q-001 | Repository oder Azure DevOps als zunächst führende Ablage? | Mensch; bestimmte die Dokumentablage. Antwort in DEC-001 und Arbeitsunterlagen eingearbeitet. | Geschlossen |
| Q-002 | Begrenzter Pilot oder zunächst der Gesamtumfang? | Mensch; bestimmte den ersten Durchlauf. Antwort in DEC-002 und Arbeitsunterlagen eingearbeitet. | Geschlossen |
| Q-004 | Welche Teile des Methodenentwurfs bewähren sich beziehungsweise benötigen eine andere Form? | Mensch und Playbook-Session; wird durch den Pilot überprüft. | Offen |
| Q-005 | Soll OpenSpec eingesetzt werden und welche Inhalte werden dann dort führend gepflegt? | Mensch und Playbook-Session; blockiert nur die konkrete OpenSpec-Anbindung. | Offen |
| Q-006 | Welche Sicht ist mit dem Objektmodell gemeint? | Mensch; durch DEC-004 geklärt und in der Modellierungsanleitung eingearbeitet. | Geschlossen |
| Q-007 | Soll ein schlanker Katalog von Geschäftsvorfällen und Use Cases ergänzend geführt werden? | Mensch und Playbook-Session; konkreter Vorschlag mit Ziel, Auslöser, Rollen, Schritten, Übergaben, Ergebnis und Modell-/PBI-Verweisen. Aufnahme auf Nutzerwunsch zur Entscheidung gestellt; Antwort steht aus. | Offen; gestellt |
| Q-008 | Wer entscheidet verbindlich bei widersprüchlichen Anforderungen fachlich zuständiger Stakeholder? | Mensch; durch DEC-007 als Rolle geklärt und in Playbook und Arbeitsregeln eingearbeitet. Die konkrete Person wird je Vorhaben benannt. | Geschlossen hinsichtlich der Rolle |
| Q-009 | Ist Linear für den beabsichtigten Einsatz intern zulässig? | Nutzer präzisiert am 14. Dezember 2026: Linear ist nicht zugelassen; Azure DevOps ist nutzbar. Die konkrete Auftragssteuerung bleibt Q-020. | Hinsichtlich des aktuellen Einsatzes geschlossen |
| Q-010 | Was war bei der ursprünglichen Wahl des Repositorys als führender Ablage ausschlaggebend? | Nutzer; neutrale Nachfrage für den rückwirkenden Record DEC-001. Die Entscheidung bleibt angenommen, ihre ursprüngliche Begründung ist bisher nicht dokumentiert. | Offen; gestellt |
| Q-011 | Welcher Detailgrad soll für Akzeptanzkriterien gelten? | Nutzer bestätigte fachlich prüfbare Ergebnisse mit Beispielen und relevanten Grenzen, nach Möglichkeit GWT und keine technischen Vorgaben. In DEC-010 und Qualitätsprofil eingearbeitet. | Geschlossen |
| Q-012 | Was war mit „PBI sollten entschieden sein“ gemeint? | Nutzer korrigierte zu „beschrieben“. Der Auftrag definiert keine zusätzliche PBI-Entscheidungsstufe; Beschreibung und Zuschnitt werden im Qualitätsprofil geführt. | Geschlossen |
| Q-013 | Welches fachliche Gesamtbild und welche Mindestinhalte brauchen wir vor der nächsten Vertiefung? | Nutzer und Methodensession; konkreter Vorschlag in fachliches-gesamtbild.md mit acht Informationsbereichen, drei visuellen Sichten und gemeinsamer Plausibilitätsprüfung. Separat offen bleibt die Gliederung in drei Hauptabschnitte oder sechs feinere Ebenen in vertiefung.md. | Vorschlag ausgearbeitet; gemeinsame Festlegung offen |
| Q-014 | Soll die präzisierte Zieldefinition als eigener Decision Record festgehalten werden? | Nutzerantwort: Nein, die Beschreibung im Playbook genügt. Die Zieldefinition ist eingearbeitet; ein eigener DR wird nicht angelegt. | Geschlossen |
| Q-015 | Soll der Reviewer-Einsatz ohne eigenes Memory und getrennt von der Wissenspflege als eigener Decision Record dokumentiert werden? | Die Einsatzregel und Vorlage sind konkret beschrieben; die Aufnahmefrage betrifft ausschließlich die zusätzliche DR-Dokumentation. | Offen; gestellt |
| Q-016 | An welcher Stelle eines Klärungsdurchlaufs soll der Junior regulär eingesetzt werden? | Nutzerfestlegung: wenn der RE ein Feature als vollständig definiert benannt hat. In Junior-Verfahren und Playbook eingearbeitet. | Geschlossen |
| Q-017 | Wie knapp soll die gemeinsame Bewertung der einzelnen Junior-Befunde dokumentiert werden? | Nutzerfestlegung: Der Junior listet seine Erkenntnisse einfach auf. Die gemeinsame Sichtung bleibt im Dialog; kein zusätzlicher Statuskatalog oder Bewertungsbogen vereinbart. | Geschlossen |
| Q-018 | Welche Änderungen rechtfertigen einen weiteren Junior-Review? | Nutzer bestätigt: wesentliche Änderungen an Ergebnis, Regelzusammenhang oder Zuschnitt; keine feste Rundenzahl und jeder weitere Lauf neu ohne Vorwissen. | Geschlossen |
| Q-019 | Woran beurteilen wir den Nutzen weiterer Junior-Anwendungen gegenüber dem Sichtungsaufwand? | Nutzer bestätigt: begründet hilfreiche Klärungen und Verbesserungen im Verhältnis zum Sichtungsaufwand; Anzahl der Meldungen allein genügt nicht. | Geschlossen |
| Q-020 | Wie sollen spezialisierte Worker innerhalb der Requirement Factory zusammenarbeiten? | Festgelegt: interner GitLab-Dialog, zunächst ein Issue pro Feature und dessen fachliche Umfangsklärung; Integrator mit direkten formalen Rückwegen und Fachklärung über Analyst/RE. DevOps-Auftragssteuerung entfernt. Feature-Template und Vorgangsdefinition zur Erprobung ausgearbeitet. Spätere PBI-Tasks, Automatisierung, Korrekturrundenbefugnis und Veröffentlichung bleiben auszugestalten. | Grundrichtung festgelegt; weitere Ausgestaltung offen |

## Bestätigte Grenze der Factory

Der Nutzer bestätigt am 14. Dezember 2026: Die Factory definiert zentral die wiederverwendbare Methode; das Fachprojekt führt Fachwissen und Produktartefakte; konkrete Workerläufe bleiben projektgebunden. Ein gemeinsames fachliches Gedächtnis verschiedener Projekte ist nicht vorgesehen. Das Fachprojekt referenziert Methodenversion und führende Fachgrundlagen, ohne sämtliche Rollen zu duplizieren. Ein eigenständiger Factory-Dienst ist nicht eingerichtet und für den manuellen Start nicht vorausgesetzt. Die konkrete technische Laufumgebung bleibt offen.

[factory-start.md](factory-start.md) und die [Projektanbindungsvorlage](templates/factory-projekt.md) konkretisieren die minimale Einrichtung und einen ausdrücklichen ersten Analystenauftrag. Eine neu eingehende Antwort startet im manuellen Modus keinen weiteren Lauf; die Analysten-Session wird gezielt wiederaufgenommen. Der Startauftrag begrenzt die Schreibrechte und startet weder weitere Worker noch Implementierung. Konkrete Produktartefakte und Zugriffe werden durch die zuständige Fachprojekt-Session eingerichtet. Die Frage nach einem zusätzlichen Decision Record für diese bestätigte Trennung wurde gestellt; eine Antwort steht noch aus, daher kein Record angelegt.

## Automatische Initialisierung der Fachprojekt-Anbindung

Der Nutzer beauftragt am 14. Dezember 2026 ausdrücklich, die Einrichtung durch die Fachprojekt-Session mit „Initialisiere die Factory“ auszuführen. Dafür entsteht der Skill [initialize-factory](.agents/skills/initialize-factory/SKILL.md): Projekt und Factory-Version bestimmen, Projektvorlage und Feature-Template übernehmen, AGENTS-Einstieg ergänzen und fehlende RE-Labels anlegen. Unbekannte Zuständigkeiten bleiben offen, bestehende Inhalte und Labelmetadaten werden erhalten. Der ausdrückliche Auftrag umfasst den begrenzten Einrichtungsbranch, Push und MR einschließlich regelkonformer Aktivierung; Schutzregeln oder Pflichtfreigaben werden nicht umgangen. Bei fehlendem Zugang oder echtem Konflikt ist die konkrete verbleibende Aufgabe zu melden, statt bereits autorisierte Schritte erneut bestätigen zu lassen.

Der Skill wird einmalig auf dem Arbeitsplatz verfügbar gemacht, damit der Sprachauftrag auch ohne Projektvorwissen routbar ist. Diese Bereitstellung speichert nur den allgemeinen Methodenort und eine Version, kein Produktwissen. Die Initialisierung selbst wird in dieser Methodensession nicht gegen ein Fachprojekt ausgeführt. Erste Featureanalyse und automatische Reaktion auf neue Kommentare bleiben getrennte Aufträge.

## Eigener Aktualisierungsauftrag

Der Nutzer bestätigt am 14. Dezember 2026 den getrennten Ablauf „Aktualisiere die Factory“. Der Skill [update-factory](.agents/skills/update-factory/SKILL.md) konkretisiert den ausdrücklichen Versionswechsel einer bestehenden Fachprojekt-Anbindung. Der bisher gebundene und der ausgewählte Zielcommit werden verglichen. Lokale Vorlagenanpassungen werden erhalten beziehungsweise bei nicht überlappenden Änderungen zusammengeführt. Echte Konflikte, uneindeutige Vorlagennamen und nicht erklärte Rücksprünge werden vor dem Schreiben sichtbar gemacht. `factory.md` hält Zielcommit und aktive Vorlage fest, vorhandene fachliche Fundstellen und Zuständigkeiten bleiben erhalten.

Der Auftrag umfasst den begrenzten Update-MR und dessen Aktivierung im bestehenden Berechtigungsrahmen. Bereits vorhandene Issues werden nicht umgeschrieben. Ein erneuter Aufruf im aktuellen Stand erzeugt keine weitere Dateiänderung. Erstinitialisierung bleibt ergänzend und führt keinen stillschweigenden Versionswechsel durch. Ein tatsächlicher Update-Lauf gegen ein Fachprojekt ist in dieser Methodensession nicht beauftragt; lokale Tests verwenden ausschließlich temporäre synthetische Repositories.

## Kurzer Einstieg statt Analyseformular

Nutzerkorrektur zur Feature-Vorlage: Die bisherige Vorlage war für den Einstieg zu umfangreich. Der Eingang wird auf Idee und Nutzen in wenigen Sätzen verkürzt. Die strukturierte Analyse, Umfangsabgrenzung und Modellpflege sind Aufgabe des Analysten im kreativen Dialog. Auch unklare Ziele dürfen gemeinsam entwickelt werden. Die spätere Prüfstruktur bleibt im Vorgang; sie wird nicht als vorab auszufüllender Fragebogen oder als leere Abschnittssammlung ins neue Issue übertragen. Bereits angelegte Issues oder im Fachprojekt installierte Vorlagen werden durch eine Änderung im Methodenrepository nicht automatisch überschrieben.

## Gemeinsame Nutzung und Schutz des RE-Dialogs

Aktuelle Festlegung vom 14. Dezember 2026: Die gemeinsame RE-Arbeit beginnt in GitLab mit genau einem Issue pro Feature. Zuerst werden der exakte fachliche Umfang und Inhalt beschrieben. Die Issue-Beschreibung hält den aktuellen Entwurf; Kommentare und Threads tragen den Dialog. Entwickler und Kunden erhalten keinen Zugriff auf die internen Entwurfsdiskussionen. Die effektiven Projekt- und geerbten Rechte müssen vor der Nutzung geprüft werden; Labels und vertrauliche Issues ersetzen keine RE-Gruppengrenze.

Die DevOps-Auftragssteuerung einschließlich der zuvor untersuchten Webhooks ist auf Nutzerauftrag aus dem Arbeitsmodell entfernt. DevOps bleibt lediglich ein späteres Ziel für freigegebene Ergebnisse und liefert weiterhin die Begriffe des Playbooks. Der [Feature-Vorgang](feature-vorgang.md) und das [GitLab-Issue-Template](.gitlab/issue_templates/Feature.md) konkretisieren die Erprobung; Labels und Workerautomatik sind nicht eingerichtet. Die Übernahme vorhandener Produktanforderungen in Issues wird nicht stillschweigend ausgeführt.

Die Bestätigung eines konkreten Featureumfangs und die spätere ausdrückliche Designer-Beauftragung sind getrennt. Labels und Checkliste sind Vorschläge zur Anwendung im Erprobungsvorgang, keine neue allgemeine Ready-Definition. PBIs könnten später über GitLab-Tasks abgebildet werden; diese Werkzeugzuordnung ist noch offen und verändert die Begriffe PBI und Implementierungs-Task nicht. Die konkrete Veröffentlichung nach DevOps und ein automatisierter Workerbetrieb bleiben außerhalb des ersten Schritts.

## Quellen und Widersprüche

Am 14. Dezember 2026 nennt der Nutzer den Assistenten „Requirement Factory“ und beauftragt eine Aufteilung der Arbeit. [requirement-factory.md](requirement-factory.md) beschreibt Analyst, Requirements Designer und Integrator. Bestätigt sind der Name Integrator und die getrennten Befundwege: formale oder aus bestätigten Regeln lösbare Befunde direkt zum Designer, fachlicher Entscheidungsbedarf zum Analysten, gegebenenfalls mit RE. Die Designer-Beauftragung erfolgt ausdrücklich durch den RE. Der kontextreiche Integrator ersetzt den Junior ohne Vorwissen nicht. Q-020 führt die verbleibende Ausgestaltung; die offenen Grundlagen zum fachlichen Gesamtbild bleiben bestehen.

- Die [Workshop-Mitschrift](agentic_engineering_workshop_factual_transcript_en.md) ist eine verdichtete sachliche Zusammenfassung, kein wortgetreues Transkript. Sie unterscheidet gezeigte Ansätze und experimentelle Zielbilder.
- Das lokale OpenSpec-Gerüst verwendet `spec-driven`. Bei der Bestandsaufnahme gab es keine Changes und keine ausgearbeiteten Specs.
- Bei der Bestandsaufnahme war der Arbeitsordner noch kein Git-Repository. Versionierbare Dateien allein liefern deshalb aktuell keine Git-Historie.
- Zwischen den bestätigten Methodenvorgaben ist bisher kein Widerspruch bekannt. Produktfachliche Klärung und Entscheidungen erfolgen im jeweiligen Produktarbeitsbereich; hier werden ausschließlich verallgemeinerbare methodische Erkenntnisse und Vorgehenshinweise geführt.

## Methodenfeedback aus der Erprobung

[FB-021](feedback/methodik/FB-021-bewertung.md) präzisiert als Vorschlag die vorhandene Abdeckungsprüfung: Gemeinsame Fähigkeiten ersetzen nicht die Beschreibung benötigter Ausprägungen je Geschäftsvorfall. Führende gemeinsame Regeln und konkrete Ausprägungen sollen nachvollziehbar zugeordnet sein; fehlende Angaben bleiben offen. Daraus folgen weder technische Komponenten noch automatisch getrennte PBIs. Die zusätzliche Prüffrage ist noch nicht als allgemeine Pflicht übernommen; eine Erprobung im Integrator-Auftrag ist vorgeschlagen.

Das [Methodenfeedback-Verzeichnis](feedback/methodik/README.md) enthält verallgemeinerbare Erkenntnisse und Hinweise zu Quellenübernahme und -sicherung, Begriffen und Rollen, Systemgrenzen, Fachverhalten und Architektur, Pilotvoraussetzungen sowie Fähigkeit, Nutzungspflicht und Lieferumfang. Eine weitere Prüfung betrifft Auslöser von Übergängen und die Trennung von Konfigurationswerten und Ergebniszuständen.

Die Bewertungen sind Methodenvorschläge, soweit ihre Übernahme nicht ausdrücklich dokumentiert ist. Die Anwendung bestehender Regeln wird von echten Methodenlücken getrennt beurteilt. Produktstände und Produktantworten wurden gemäß DEC-012 aus den hiesigen Arbeitsunterlagen entfernt und werden hier künftig nicht fortgeschrieben. Es wurde kein Produktarbeitsbereich verändert.

[FB-015](feedback/methodik/FB-015-bewertung.md) schlägt die Unterscheidung stabiler fachlicher IDs von veränderbaren Anzeigenummern vor; die geltenden ID-Regeln einschließlich stabiler AN-IDs sind dadurch nicht geändert. [FB-016](feedback/methodik/FB-016-bewertung.md) bestätigt als Anwendungsbeobachtung die bereits erlaubte Arbeit an bewusst groben Entwürfen. Eine deutlichere Erläuterung im Beschreibungsprofil bleibt Vorschlag; weder ein neuer PBI-Typ noch ein Nachweis der Umsetzungsreife wird daraus abgeleitet.

[FB-017](feedback/methodik/FB-017-bewertung.md) unterscheidet konfigurierten Auftrag, tatsächlich eingeblendetes Material, Werkzeugangebot, Ausführbarkeit und beobachtete Zugriffe. Ein sichtbarer Werkzeugname beweist keine Nutzung; ein Schalter allein beweist keine Isolation. Die Startanleitung vermeidet eine zusätzliche Forderung nach einer vollständig leeren Werkzeugliste. Der tatsächliche Textreview bleibt ohne Memory, weitere Fachinformationen, Werkzeugaufrufe oder eigene Dateiablage.

Die technische Einzelerprobung dieses Textreviewverfahrens wurde anhand der tatsächlichen Eingabe und Rohereignisse bestätigt: neuer flüchtiger Thread in eigenem Prozess, ein Turn, erlaubter Text unverändert, kein Memory und keine Werkzeugversuche; Prozess danach beendet. Dies ist ein methodischer Ausführungsnachweis für den beobachteten Lauf, kein Produktstand und kein Nachweis fachlich hilfreicher Befunde. Inhalte, Bericht und gemeinsame fachliche Bewertung werden hier nicht geführt; die Grenzen bezüglich Werkzeugdeklarationen, Berechtigungsmetadaten und fehlendem OS-/Provider-Audit bleiben in FB-017 dokumentiert.

[FB-018](feedback/methodik/FB-018-bewertung.md) konkretisiert den vorhandenen Vorschlag zur Trennung von Fähigkeit und Nutzungspflicht: unterstützte Operation, erforderlichen Objektzustand und fachlichen Durchsetzungszeitpunkt getrennt klären. Der Hinweis bleibt Methodenvorschlag. Die gemeinsame Befundsichtung bewahrt den Erstbericht und führt Klärungen sowie beauftragte Änderungen getrennt; bestätigte Konventionen bleiben auf ihren tatsächlichen Geltungsbereich begrenzt. Daraus folgt kein allgemeiner Wirksamkeits- oder Reife-Nachweis.

[FB-019](feedback/methodik/FB-019-bewertung.md) ergänzt die bestehende Varianten- und Auswirkungsprüfung um Fallregeln, Defaultwerte und Ergebniszustände. Logisch notwendige Folgen werden als Ableitung von noch zu bestätigenden Verhaltensvorschlägen getrennt; in den Entwurf eingebrachte Annahmen bleiben mit stabiler AN-ID nachvollziehbar. Neue Varianten begründen nicht automatisch weitere Objektstufen oder PBIs. Die Präzisierung bleibt Vorschlag; Anwendungsausführung, erneute unabhängige Prüfung und Ready werden daraus nicht abgeleitet.

Die [Zusammenfassung des ersten Junior-Durchlaufs](junior-review.md#zusammenfassung-der-ersten-methodischen-erkenntnisse) bündelt bestätigte Einsatzgrenzen, beobachtete Wirkungen und Empfehlungen. Q-016 bis Q-019 zu Zeitpunkt, einfacher Erkenntnisliste, Wiederholung und Nutzenbeurteilung wurden anschließend ausdrücklich geklärt und eingearbeitet. Die zusätzlichen Junior-Prüfschwerpunkte zu Auslassungen, Modalität und Konsequenzen sind ebenfalls festgelegt. Darüber hinausgehende Empfehlungen, etwa die umfassendere Integration sämtlicher Hinweise aus FB-018/019, bleiben in ihrem ausgewiesenen Vorschlagsstatus.

## Fortlaufende Modellpflege

Die bestätigten Vorgaben DEC-003 und DEC-004 sind in Playbook, Begriffsmodell und [Modellierungsanleitung](fachmodelle.md) eingearbeitet. DEC-005 ergänzt die verbindliche Visualisierungsprüfung in Modellpflege, PBI-Review und Übergabe. Das kurze Prüfergebnis verweist auf eine neue, aktualisierte oder weiterhin passende Darstellung beziehungsweise begründet fehlenden Zusatznutzen. Konkrete Produktmodelle entstehen ausschließlich im jeweiligen Produktarbeitsbereich. Nach fachlichen Klärungsschritten werden Auswirkungen auf beide Modelle, Backlog und Abdeckung geprüft. Der Katalog der Geschäftsvorfälle bleibt eine offene Ergänzung gemäß Q-007.

## Decision Records

DEC-009 ist in Playbook, Begriffsmodell, Arbeitsregeln und Modellpflege verankert. Im [Entscheidungsverzeichnis](decisions/README.md) liegen die Anleitung, eine Vorlage und erste ausgearbeitete Records zu DEC-001, DEC-003, DEC-007 und DEC-009. Bestehende IDs bleiben erhalten; ADR bleibt die architektonische Spezialisierung. Die lokale Skill- und Reviewer-Anwendung wird entsprechend fortgeschrieben.

Rückwirkende Records unterscheiden bekannte Gründe, fehlende historische Begründung und spätere Erkenntnisse. Die damals gewählte Repository-Ablage ist nicht automatisch durch die erst später geäußerten Linear-Bedenken begründet. Q-010 fragt den tatsächlichen damaligen Grund nach. Fehlende Dokumentation wird nicht als neue Unentschiedenheit ausgegeben.

## PBI Qualität und Abhängigkeiten

[Das Qualitätsprofil](pbi-qualitaet.md) und die [Abhängigkeitsführung](pbi-abhaengigkeiten.md) sind mit Playbook und Arbeitsregeln verknüpft. Es gibt Vorlagen für PBIs und DEP-Beziehungen. Die graphischen Beispiele sind ausdrücklich illustrativ und beschließen keine Produkt-PBIs. Bekannte Beziehungen werden nach Vorleistung und Bedarf für Umsetzungsstart, Integration, Abnahme oder Auslieferung erfasst; Erfüllung wird nicht allein aus dem Vorgängerstatus abgeleitet. Weitergehende Zuschnittspräferenzen werden anhand realer Beispiele gemeinsam konkretisiert.

Planung und Grooming pflegen Profil- und DEP-Verweise; die Readiness-Prüfung bewertet sie nur. Der Junior prüft ausschließlich die tatsächlich übergebenen Feature-, PBI- und AK-Inhalte und fordert kein zusätzliches Referenzpaket. Sein Bericht wird gemeinsam auf hilfreiche Befunde gesichtet. Die aktualisierten Skills bestehen den Skill-Validator, die Agentendefinition ist weiterhin gültiges TOML. Die praktische Wirksamkeit wird anhand methodischer Rückmeldungen bewertet; ein Produktprüfstand wird hier nicht geführt.

DEC-011 präzisiert die kanonischen AK-Maßstäbe, die von den bestehenden Skills referenziert werden. Ein konkretes GWT-Szenario kann bereits als fachlicher Testfall dienen; ausführbarer Testcode wird nicht pauschal verlangt. Eindeutigkeit und Messbarkeit, klare Geltungsbedingungen, ein einzeln prüfbarer Gegenstand sowie Passung und gemeinsame PBI-Abdeckung sind als zusätzliche Präzisierungen zur Abstimmung aufgeführt, nicht als neu bestätigte Nutzerentscheidungen.

## Nächster Klärungsschritt

Zuerst den konkreten Vorschlag zum [fachlichen Mindestbild](fachliches-gesamtbild.md) für Q-013 gemeinsam festlegen: Mindestinformationen, drei visuelle Sichten, gemeinsame Plausibilitätsprüfung und Umgang mit offenen Grundlagen. Ein Vorschlag liegt vor, eine pauschale Bestätigung wird nicht unterstellt. Danach den Nutzen eines förmlichen Use-Case-Katalogs und anschließend PBI-Zuschnitt, AK-Präzisierungen sowie Reifeprüfung konkretisieren. Die Darstellung in drei Hauptabschnitten oder sechs Ebenen bleibt zur Abstimmung. Methodische Vorschläge aus der Erprobung dabei auf Überschneidungen, Nutzen und Aufwand prüfen. OpenSpec-Anbindung und Tracker-Wahl bleiben nachrangige offene Themen. Produktfragen und Produktfortschritt werden hier nicht geführt.

## Übernommene Webinar Vorlagen

Sechs Skills, eine Agentendefinition und deren Hilfsdateien aus `agents and skills` sind geprüft. Lokal übernommen und an unser Repository-Modell angepasst sind `plan-work`, `groom-backlog`, `check-readiness` unter `.agents/skills/` sowie `junior-engineer` unter `.codex/agents/`. Herkunft, Abweichungen und zurückgestellte Vorlagen stehen in [agents-and-skills.md](agents-and-skills.md). Obsidian-, Screenshot- und Video-Werkzeuge sind derzeit nicht übernommen; die Originale wurden nicht verändert oder ausgeführt.

DEC-006 und DEC-007 sind in Playbook, AGENTS.md und den lokalen Definitionen berücksichtigt. Die Skills sind erste nutzbare Fassungen; die fachliche Erprobung steht aus. Die lokalen Definitionen übernehmen die verallgemeinerbaren Arbeitsweisen aus den Webinar-Vorlagen.

Validierung: Alle drei Skills bestehen den offiziellen Skill-Creator-Validator. Die Agentendefinition ist gültiges TOML mit den dokumentierten Pflichtfeldern. Lokale Datei- und Abschnittsverweise sind geprüft; alle 13 Originaldateien sind anhand ihrer Prüfsummen unverändert. Eine Visualisierung erklärt das Zusammenspiel in agents-and-skills.md. Es wurde für die Übernahme kein zusätzlicher Agentenlauf gestartet und keine fremde App konfiguriert.

## Offene Toolpräferenz Linear

Aktueller Stand vom 14. Dezember 2026: Der Nutzer bezeichnet Linear als nicht zugelassen und Azure DevOps als nutzbar. Linear wird daher für die geplante Auftragssteuerung nicht vorgeschlagen.

Historischer Klärungsstand vom 9. Dezember 2026: Der Nutzer würde Linear gerne nutzen, vermutete jedoch einen Konflikt mit Vorgaben zu Daten oder Hosting. Diese Kategorie ist durch seine Antwort geklärt; die konkrete Richtlinie ist noch unbekannt. Zu diesem damaligen Zeitpunkt war dies eine Präferenz mit ungeklärter Einschränkung; die spätere Nutzeraussage oben präzisiert den aktuellen Einsatzrahmen. DEC-001 zur zunächst führenden Repository-Ablage bleibt bestehen. Die lokalen Skills halten die Methode von der Tracker-Wahl unabhängig.

Für eine interne Prüfung stellt der Anbieter [Sicherheitsinformationen](https://linear.app/security) und ein [Data Processing Agreement](https://linear.app/dpa) bereit. Diese Unterlagen belegen keine organisationsinterne Zulässigkeit. Die zuständige Freigabestelle und der erlaubte Datenumfang sind über Q-009 zu klären; aus der Product-Owner-Rolle allein wird diese Befugnis nicht abgeleitet.

Anbieterprüfung am 9. Dezember 2026: Die Sicherheitsseite nennt wählbare Datenspeicherung in EU oder USA beim Anlegen eines Workspaces. Das DPA nennt auch Unterauftragnehmer mit US- beziehungsweise globalen Standorten. Daraus wird keine pauschale Zusage ausschließlicher EU-Verarbeitung und auch keine konkrete Aussage über alle Datenflüsse eines bestimmten Workspaces abgeleitet. Benötigt wird der relevante Wortlaut beziehungsweise eine freigegebene Zusammenfassung der internen Daten- und Hostingvorgaben.
