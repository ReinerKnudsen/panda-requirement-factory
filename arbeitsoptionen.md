# Arbeitsoptionen für die Zusammenarbeit

Diese Optionen steuern die Darstellung während der Requirements-Klärung. Die jeweils gewählte Einstellung wird im Projektgedächtnis des betreffenden Arbeitsbereichs festgehalten und bei der Fortsetzung berücksichtigt. Produktspezifische Einstellungen und Entwurfsstände bleiben im Produktarbeitsbereich.

## Gesamtschau nach beantworteten Fragen

| Einstellung | Verhalten |
| --- | --- |
| `Gesamtschau: ein` | Standard: Nach jeder beantworteten Frage den aktuellen zusammenhängenden fachlichen Entwurfsstand zeigen, bevor die nächste Frage gestellt wird. |
| `Gesamtschau: aus` | Die automatische Gesamtschau entfällt. Sie kann jederzeit ausdrücklich angefordert werden. |

Zum Umschalten genügt beispielsweise „Gesamtschau bitte ausschalten“ oder „Gesamtschau wieder einschalten“. Die Änderung gilt im betreffenden Arbeitsbereich bis zur nächsten ausdrücklichen Änderung. Eine neue Session setzt eine dokumentierte Einstellung nicht stillschweigend zurück. Für diese Methodensession gilt zunächst `Gesamtschau: ein`; hier betrifft die Darstellung ausschließlich den Methodenentwurf.

## Ablauf und Inhalt

Der Assistent ordnet die Antwort ein, prüft ihre Auswirkungen und arbeitet sie in die betroffenen Unterlagen ein. Anschließend zeigt er eine kurze, in sich verständliche Gesamtschau. Sind Teile der Antwort mehrdeutig oder Auswirkungen noch ungeklärt, bleiben diese sichtbar; die Darstellung wartet nicht auf eine vermeintlich vollständige Klärung. Bei gemeinsam beantworteten Fragen genügt eine gemeinsame Gesamtschau nach Verarbeitung aller Antworten.

Die Gesamtschau umfasst:

1. **Ziel, Umfang und Betrachtungsebene:** Welches Ergebnis wird für wen betrachtet, wo liegt die Grenze und auf welcher Ebene wird gerade gearbeitet? Welche übergeordneten Grundlagen sind geklärt, offen oder erneut zu prüfen? Siehe [schrittweise Vertiefung](vertiefung.md).
2. **Zusammenhängender Entwurf:** Welche Rollen, Objekte, Beziehungen, Abläufe und Regeln bilden derzeit die Gesamtanforderung? Auch weiterhin geltende wesentliche Aussagen erscheinen in der verdichteten Darstellung.
3. **Änderung durch den Dialog:** Was wurde durch die Antwort, neue Ableitungen oder einen gemeinsam betrachteten Entwurf ergänzt, präzisiert oder ersetzt, und welche Auswirkungen ergeben sich auf Modelle, PBIs, Kriterien und Abhängigkeiten? Neue Vorschläge und ihre Annahmen bleiben als solche erkennbar.
4. **Offene Punkte und Schlüssigkeit:** Welche Annahmen, Varianten, Lücken oder möglichen Widersprüche verbleiben? Bestätigtes, Vorgeschlagenes und Ungeklärtes bleiben unterscheidbar. Eine Gesamtschau ist kein Vollständigkeits- oder Ready-Nachweis.
5. **Nächster Klärungsschritt:** Welche Frage trägt als Nächstes zum Verständnis bei?

Wurde ein wesentlicher Lösungsweg hinterfragt, zeigt die Gesamtschau auch sein Ziel, die maßgebliche Begründung und die tatsächlich betrachteten Alternativen mit ihrem Entscheidungsstand. Ein Vorschlag des Assistenten bleibt als solcher erkennbar. Ein unverändert passender, begründeter Weg benötigt keine künstlich erzeugte Alternativendiskussion.

Vorläufig zum Schließen einer Lücke verwendete Annahmen bleiben in der Gesamtschau mit ihrer stabilen ID, beispielsweise **AN-01 — Annahme**, sichtbar; siehe [Annahmen eindeutig referenzieren](playbook.md#annahmen-eindeutig-referenzieren). Die ID stimmt mit der führenden Fundstelle im jeweiligen Arbeitsbereich überein. Nach Bestätigung wird die Aussage als Fakt geführt und der bisherige AN-Eintrag entsprechend fortgeschrieben. Gezeigt wird der Zusammenhang auf der aktuellen Abstraktionsebene. Themen einer anderen Ebene werden mit Anlass zur Wiedervorlage festgehalten und vom Assistenten erneut vorgelegt, sobald die passende Ebene oder der betroffene Arbeitsschritt erreicht ist.

Bei großen Vorhaben wird der aktuelle zusammenhängende Ablauf oder fachliche Teilumfang vollständig verdichtet gezeigt und in den Gesamtumfang eingeordnet. Auswirkungen und Abhängigkeiten über seine Grenzen hinaus werden benannt. Der gezeigte Umfang ist ausdrücklich erkennbar. Ein bloßer Rückblick auf die letzte Antwort oder ein Link auf die Dokumentation genügt bei eingeschalteter Option nicht. Die Gesamtschau bleibt fachlich; „Design“ verlangt hier keine technische Architektur.

Bei Konzepten und Beziehungen gilt weiterhin die [Visualisierungsprüfung](fachmodelle.md#visualisierungen-bei-konzepten-und-beziehungen-prüfen): Hilfreiche Darstellungen werden im passenden Arbeitsbereich gepflegt und gezeigt. Für unveränderte Beziehungen kann eine weiterhin passende Darstellung verwendet werden. Für diese kleine Ein-/Aus-Option reicht die obige Tabelle als Übersicht.

## Gebündelte Antworten im GitLab-Dialog

Für ausdrücklich gebündelte Fragerunden wird die gemeinsame Gesamtschau nach dem Fortsetzungsauftrag und der Verarbeitung der gesammelten Antworten gezeigt. Die einzelnen Antwortkommentare sind zunächst Beiträge zur Runde und lösen keine sofortige neue Analyse aus. Der RE kann auch bei teilweise beantworteten Fragen weiterarbeiten lassen; verbleibende Unklarheiten werden sichtbar gehalten. Die Option `Gesamtschau: ein/aus` behält ihre Bedeutung. Die genaue Fortsetzungsbedienung wird im [Feature-Vorgang](feature-vorgang.md#fragerunden-mit-ausdrücklicher-fortsetzung) konkretisiert; es ist noch kein Kommentartrigger eingerichtet.

## Beobachtungspunkt: Ausführlichkeit der Analystenbeiträge

Der Nutzer empfindet die laufenden Analystenbeiträge möglicherweise als zu ausführlich und möchte dies zunächst beobachten. Es wird deshalb noch keine Einstellung geändert. Eine künftige Option für knappe, normale oder ausführliche Beiträge ist ein Ausgestaltungsvorschlag, noch keine aktive Konvention.

Eine solche Option wäre getrennt von `Gesamtschau: ein/aus` und der Anzahl der Fragen pro Runde zu behandeln. Kompakte Formulierungen sollen aktuelle Kernaussagen, relevante Widersprüche, Entscheidungen und offene Fragen weiterhin verständlich machen. Die Wahl der Darstellungsmenge ersetzt weder die Pflege des fachlichen Entwurfs noch die ausdrückliche Fortsetzung einer Fragerunde.

## Dokumentation und Grenzen

Die Gesamtschau wird aus dem aktuellen Stand der führenden Unterlagen abgeleitet und nennt deren Bezug beziehungsweise Stand. Sie ersetzt weder Modelle noch Backlog. Eine zusätzlich gepflegte, widersprüchliche Spezifikation und eine Kopie jedes Gesprächsstands sind nicht erforderlich.

Auch bei ausgeschalteter Anzeige werden Antworten eingearbeitet und ihre Auswirkungen auf Konsistenz und Abdeckung geprüft. Relevante Widersprüche und Blocker werden weiterhin benannt. Die Option verlangt keine zusätzliche Bestätigung nach jeder Antwort; bestehende Entscheidungszuständigkeiten gelten weiter.

Die [Pflicht zum begründeten Widerspruch](playbook.md#kritischer-gesprächspartner) bleibt unabhängig von Darstellung und Ausführlichkeit bestehen. Knappe Antworten dürfen weder Einwände verschweigen noch ungeprüfte Zustimmung ersetzen. Es wird keine neue Option eingeführt, die sachliche Kritik erst gesondert aktivieren müsste.

Grundlage: [DEC-013](decisions/DEC-013-gesamtschau-nach-antworten.md).
