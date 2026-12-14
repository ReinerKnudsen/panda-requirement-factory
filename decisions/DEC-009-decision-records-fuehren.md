# DEC-009 Wesentliche Entscheidungen als Decision Records führen

- Typ: methodisch.
- Status: angenommen.
- Geltungsbereich: Entwicklung und Anwendung dieses Playbooks.
- Entscheidungsdatum und Erfassung: 9. Dezember 2026.
- Entscheidende Person: Nutzer dieser Session.
- Quelle: aktueller Nutzerauftrag, Decision Records ins Playbook aufzunehmen, an passender Stelle anzuwenden und bei Bedarf danach zu fragen.

## Kontext und Entscheidung

Der Nutzer weist darauf hin, dass Entscheidungen zu selten dokumentiert werden und ihre Gründe später fehlen. Wesentliche Entscheidungen werden deshalb mit Kontext, Begründung, relevanten Alternativen, Folgen und Herkunft festgehalten. Dies gilt für fachliche, methodische, organisatorische und architektonische Entscheidungen. ADR bleibt die architektonische Spezialisierung.

Der Assistent prüft selbstständig, wann ein Record sinnvoll ist, schlägt geeignete Kandidaten vor und fragt nach ihrer Aufnahme. Er dokumentiert die beauftragten Records und fragt bei fehlenden wesentlichen Gründen gezielt nach. Vorschläge und noch offene Entscheidungen werden als solche kenntlich gemacht.

Präzisierung durch Nutzerkommentar vom 10. Dezember 2026: Der Assistent identifiziert potenzielle Records aktiv und fragt, ob die konkrete Entscheidung als DR festgehalten werden soll. Neue Records werden nach Zustimmung oder ausdrücklichem Auftrag zur konkreten Anlage erstellt. Eine konkret beauftragte Fortschreibung einer bestehenden Entscheidung wird direkt umgesetzt. Die Dokumentation wird mit Kontext, Gründen und Folgen geführt; die Aufnahmefrage stellt keine bereits getroffene fachliche Entscheidung erneut zur Wahl.

## Begründung und Alternativen

Maßgeblich ist der vom Nutzer benannte Verlust der späteren Nachvollziehbarkeit: Warum wurde etwas so und nicht anders gemacht? Eine gesonderte Alternativenabwägung wurde für diese Arbeitsvorgabe nicht durchgeführt.

## Konsequenzen

Die [Anleitung und das Register](README.md) sowie die [Vorlage](template.md) ergänzen das Playbook. Questions, Modelle, PBIs und Reviewgrundlagen referenzieren relevante Records. Bestehende IDs bleiben erhalten. Der Assistent erfindet keine rückwirkenden Gründe. Historische Begründungslücken bleiben sichtbar, ohne eine bereits bestätigte Entscheidung automatisch wieder zu öffnen.

Eine neue Entscheidung erhält bei Bedarf einen Nachfolger-Record, statt die frühere Begründung zu überschreiben. Das Format schafft keine neue Freigabepflicht für routinemäßige oder schon autorisierte Arbeit.

## Offene Punkte

Die ersten rückwirkend erfassten Records sind mit ihren tatsächlichen Begründungsständen gekennzeichnet. Die ursprüngliche Begründung für DEC-001 ist noch über Q-010 zu klären.
