# Folgen neuer Varianten auf Fallregeln, Defaults und Ergebnisse prüfen

## Methodischer Bezug und Status

Methodische Rückmeldung FB-019 vom 11. Dezember 2026. Hier werden ausschließlich verallgemeinerbare Erkenntnisse bewertet. Konkrete Varianten, Regeln, Befunde und Entscheidungen verbleiben beim Ursprung.

Einordnung: Das Playbook sieht Auswirkungsprüfungen geänderter Grundlagen bereits vor. [FB-007](FB-007-bewertung.md#neue-optionen-gegen-bestehende-regeln-prüfen) konkretisiert Wechselwirkungen neuer Optionen mit Auslösern, Zuständen und Ergebnisverpflichtungen. Der neue Hinweis ergänzt den Blick auf bestehende Fallunterscheidungen und Defaultwerte sowie auf die Trennung zwingender Folgen von noch zu bestätigendem Verhalten. Das ist zunächst ein Anwendungshinweis und Präzisierungsvorschlag, keine neue allgemeine Pflichtvorlage.

## Methodische Bewertung

Eine neue Variante kann den Geltungsbereich einer bislang verständlichen Regel verändern. Deshalb genügt es nicht, nur ihre Definition hinzuzufügen. Bisherige Fallregeln, Standardwerte und zugesagte Ergebnisse müssen im betroffenen Zusammenhang weiterhin zusammenpassen.

| Perspektive | Kurze Folgenprüfung |
| --- | --- |
| Fallregeln und Geltungsbereich | Welche bisherigen Aussagen gelten allgemein, welche nur für bestimmte Varianten? Sind die relevanten Fälle weiterhin eindeutig unterscheidbar? |
| Defaultwerte | Für welche Varianten und Ausgangslagen gilt der bisherige Standardwert? Ist seine Übertragung auf die neue Variante begründet oder noch offen? |
| Interaktion und Ergebniszustände | Welche fachlichen Handlungen, Übergänge und Ergebnisse werden durch die Variante berührt? Bleiben ihre Bedingungen verständlich und widerspruchsfrei? |
| Beschreibungen und Kriterien | Wo müssen Begriffe, Regeln, PBI-Beschreibungen, AK oder Prüffälle im betroffenen Umfang abgeglichen werden? |

Die Prüfung bleibt auf der aktuellen Abstraktionsebene und folgt den relevanten Beziehungen. Sie verlangt weder sämtliche denkbaren Kombinationen noch eine neue formale Prüfstufe oder wiederholte Nutzerbestätigung bereits geklärter Aussagen.

## Ableitung und neuer Vorschlag bleiben getrennt

Eine logisch notwendige Eingrenzung wird mit ihren tragenden Aussagen als Ableitung nachvollziehbar gemacht. Der Assistent fragt sie nicht künstlich als neue fachliche Richtungsentscheidung ab. Lässt die vorhandene Grundlage dagegen mehrere fachlich verschiedene Ausgestaltungen zu, darf er einen plausiblen Vorschlag nicht als zwingende Folge ausgeben.

Wird für den Entwurf ein solcher offener Weg vorläufig zugrunde gelegt, erhält er gemäß [Annahmenregel](../../playbook.md#annahmen-eindeutig-referenzieren) eine stabile AN-ID mit Geltungsbereich und Auswirkungen. Die entscheidungsrelevante Frage wird gezielt gestellt. Erst nach Bestätigung wird die betreffende Aussage im bestätigten Umfang als Fakt geführt; ihr bisheriger AN-Eintrag bleibt nachvollziehbar. Eine Bestätigung der Variante allein bestätigt nicht automatisch alle daraus vorgeschlagenen Verhaltensregeln.

Eine neue Variante erzeugt außerdem nicht automatisch einen neuen Objekttyp, eine weitere Hierarchiestufe oder ein eigenes PBI. Solche Änderungen brauchen eine eigenständige Begründung aus fachlicher Bedeutung, Ergebnis und Abnahmegegenstand. Vorhandene Konzepte werden auf passende Wiederverwendung geprüft.

## Umgang mit dem Reviewbericht und Aussagegrenzen

Der Erstbericht bleibt unverändert. Nutzerklärungen, nachvollziehbare Ableitungen und beauftragte Korrekturen werden getrennt geführt. Ein späterer Reviewer-Lauf wird nicht unterstellt und würde gemäß [Junior-Reviewverfahren](../../junior-review.md) erneut ohne Memory und frühere Befunde beginnen.

Berichtet wird eine dokumentarische Zusammenführung von Definition, Interaktion und Ergebniszuständen. Anwendungsausführung, erneuter unabhängiger Review, Ready-Entscheidung und allgemeine Wirksamkeit sind damit nicht nachgewiesen. Die mögliche Ergänzung des allgemeinen Profils wird zusammen mit den bereits vorhandenen Hinweisen betrachtet; eine weitere parallele Regelablage wäre nicht hilfreich.

Visualisierungsprüfung: Die Tabelle reicht für diese allgemeine Folgenprüfung. Bei konkreten überlagerten Fallregeln kann die bereits vorgeschlagene Entscheidungstabelle aus FB-007 genutzt werden. Ein zusätzliches allgemeines Diagramm ist nicht erforderlich.
