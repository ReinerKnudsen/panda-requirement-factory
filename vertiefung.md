# Vom Gesamtbild zu prüfbaren Anforderungen

## Festgelegtes Prinzip

Wir arbeiten schichtweise vom Groben zum Detail. Vor einer Vertiefung muss erkennbar sein, zu welchem Ziel, fachlichen Zusammenhang und betrachteten Umfang sie gehört. Der Assistent macht sichtbar, auf welcher Ebene er gerade arbeitet und welche Grundlagen dafür bereits geklärt beziehungsweise noch offen sind. Grundlage ist die Nutzervorgabe vom 10. Dezember 2026, dokumentiert in [DEC-014](decisions/DEC-014-vom-groben-zum-detail.md).

Die folgenden sechs Ebenen und ihre Prüfpunkte sind ein Vorschlag zur Ausgestaltung. Sie sind keine zusätzlich bestätigten Freigabestufen. Die Ebenen beschreiben die Tiefe der fachlichen Klärung; die Hierarchie Epic, Feature, PBI und Task bleibt daneben bestehen. Ein fachliches Detail ist nicht automatisch eine technische Implementierungsentscheidung.

## Vorgeschlagene Ebenen und Orientierungspunkte

Für die frühen Ebenen liegt mit dem [fachlichen Mindestbild](fachliches-gesamtbild.md) ein konkreter Vorschlag zu Inhalten, Visualisierungen und gemeinsamer Prüfung vor. Er konkretisiert den Gesamtüberblick und den Einstieg in einen ausgewählten Ablauf; die gemeinsame Festlegung steht noch aus.

| Ebene | Was wird verständlich? | Prüffrage vor weiterer Vertiefung |
| --- | --- | --- |
| 1 Ziel und Systemkontext | Problem, erwarteter Nutzen, Stakeholder, Product Owner, Systemgrenze und betrachteter Gesamtumfang. | Können wir erklären, wozu das System für wen gebraucht wird und wo seine Verantwortung endet? |
| 2 Fachliches Gesamtbild | Wesentliche Fähigkeiten, Rollen, Kernbegriffe und Objekttypen mit Beziehungen, grobe Abläufe und externe Übergaben. Erste Epic-/Feature-Landkarte; offene Bereiche ausdrücklich kenntlich. | Können wir die wesentlichen Zusammenhänge zeigen und den vorgesehenen Ausschnitt darin verorten? |
| 3 Abgegrenzter End-to-End-Ablauf | Auslöser, Ausgangslage, beteiligte Rollen, wesentliche Schritte und Übergaben, nützliches Endergebnis, Umfang und Voraussetzungen. | Ist für den ausgewählten Ablauf ein zusammenhängender Nutzenpfad mit geklärtem Anfang und Ende erkennbar? |
| 4 Features und PBI-Ergebnisse | Fähigkeiten und abnehmbare Teilergebnisse, ihre Grenzen, Zuordnung zum Ablauf und konkrete Vorleistungen. | Ergeben die geplanten Ergebnisse gemeinsam den vereinbarten Ablauf, und sind Lücken oder Überschneidungen sichtbar? |
| 5 Akzeptanzkriterien und Testfälle | Detaillierte Fachregeln, Varianten, Fehler- und Grenzfälle, beobachtbare Sollzustände und fachliche Prüffälle. | Präzisieren die Kriterien den vereinbarten Umfang konsistent, ohne neue Pflichten unbelegt einzuführen? |
| 6 Gesamtabdeckung und Übergabe | Abgleich mit Ziel, Umfang, Quellen, Modellen und Ablauf; PBI-Reife, Abhängigkeiten und erfüllte Startbedingungen. | Ist der vereinbarte Umfang zum benannten Stand nachvollziehbar abgedeckt und für die Implementierung hinreichend bestimmt? |

Domänenmodell und fachliches Objektmodell werden bereits ab Beginn geführt. Auf frühen Ebenen genügen die für das Gesamtverständnis relevanten Begriffe, Objekttypen und Beziehungen; Attribute, Kardinalitäten und Lebenszyklen werden bedarfsgerecht vertieft. Ungeklärtes bleibt sichtbar, statt durch erfundene Details ersetzt zu werden.

Ein förmlicher Use-Case-Katalog ist dafür weiterhin ein Vorschlag. Das fachliche Gesamtbild kann zunächst durch eine einfache Ablauf- und Fähigkeitsübersicht entstehen. Die genaue Zuordnung von Epics und Features folgt deren Bedeutung und wird nicht mechanisch aus einer Ebenennummer abgeleitet.

```mermaid
flowchart TD
  A["1 Ziel und Systemkontext"] -->|gibt Richtung und Grenze| B["2 Fachliches Gesamtbild"]
  B -->|verortet den Ausschnitt| C["3 End-to-End-Ablauf"]
  C -->|begründet Teilergebnisse| D["4 Features und PBI-Ergebnisse"]
  D -->|wird prüfbar durch| E["5 Kriterien und Testfälle"]
  E -->|gemeinsam abgleichen| F["6 Gesamtabdeckung und Übergabe"]
  F -.->|Lücken oder Widersprüche zurückführen| B
  E -.->|neues Funktionsziel zurückführen| C
```

Visualisierungsprüfung: Die Übersicht zeigt die zunehmende Tiefe und typische Rückkopplungen. Sie bildet den Vorschlag ab und steht hier als bearbeitbarer Mermaid-Quelltext.

## Vertiefung bewusst steuern

Vor weiterer Detaillierung eines wesentlichen Lösungswegs prüft der Assistent dessen Ziel, Gründe und tragende Annahmen und schlägt bei erkennbarem Nutzen auch andere Wege vor. So wird ein bislang ungeprüfter Ansatz nicht allein durch zunehmende Detailtiefe verfestigt. Die [aktive Prüfung der Lösungswahl](playbook.md#wesentliche-lösungswege-hinterfragen-und-alternativen-anbieten) gilt auf jeder Ebene; ihre Tiefe richtet sich nach der Bedeutung der Entscheidung.

Vor einer Detailfrage benennt der Assistent ihren Bezug zum übergeordneten Ziel oder Ablauf und prüft, ob die Antwort jetzt benötigt wird. Fehlt tragender Kontext, wird zuerst auf der passenden übergeordneten Ebene geklärt. Nicht dringliche Details werden mit Bezug, Auswirkung und Anlass zur Wiedervorlage als Questions festgehalten. Der Assistent legt sie erneut vor, sobald die passende Ebene oder der betroffene Arbeitsschritt erreicht wird. Ein unsicheres Gesamtbild wird nicht durch viele beantwortete Detailfragen als geklärt ausgegeben.

Innerhalb der aktuellen Betrachtung werden Lücken auf derselben Abstraktionsebene bearbeitet. Der Assistent kann sie durch ausdrücklich gekennzeichnete Annahmen vorläufig ergänzen und/oder gezielt erfragen. Eine fachliche Frage nach manueller oder automatischer Übergabe bleibt bei der Ablaufgestaltung; die konkrete Bedienoberfläche ist eine andere Perspektive. Die [Dialogregel](playbook.md#lücken-auf-derselben-abstraktionsebene-bearbeiten) verlangt, Themen anderer Ebenen festzuhalten und an passender Stelle wieder vorzulegen oder einen erforderlichen Wechsel mit seinem Grund sichtbar zu machen.

Eine frühe Detailuntersuchung kann zur Klärung eines Risikos oder als anschauliches Beispiel sinnvoll sein. Sie erhält einen erkennbaren Klärungszweck; anschließend wird ihre Auswirkung auf das Gesamtbild eingeordnet. Ein früher Prototyp oder PBI-Entwurf ersetzt diese Einordnung nicht.

Neue Erkenntnisse können die Rückkehr auf eine gröbere Ebene erfordern, etwa wenn sich Nutzenabschluss oder Systemgrenze ändern. Das Gesamtbild wird dann nachvollziehbar fortgeschrieben. Ein Detail darf den Umfang nicht stillschweigend erweitern.

Die schichtweise Arbeit verlangt weder ein vollständig ausgearbeitetes Gesamtsystem vor jeder Pilotklärung noch eine vollständige Bearbeitung aller Epics vor dem ersten PBI. Benötigt wird ein ausreichender fachlicher Zusammenhang für den nächsten konkreten Schritt. Neue Freigaben pro Ebene werden nicht eingeführt; die Entscheidungszuständigkeit des Product Owners bleibt bestehen.

## Alternative zur Darstellung mit sechs Ebenen

Auch der vorgeschlagene Aufbau dieses Playbooks wird auf seinen Zweck geprüft: Die Ebenen sollen Orientierung geben und verfrühte Detailarbeit verhindern. Dafür kann eine einfachere Gliederung in drei Hauptabschnitte genügen:

| Hauptabschnitt | Enthaltene Prüfperspektiven |
| --- | --- |
| Gesamtbild | Ziel und Systemkontext sowie fachliches Gesamtbild. |
| Nutzenpfad | Abgegrenzter End-to-End-Ablauf sowie Features und PBI-Ergebnisse. |
| Umsetzungsreife | Kriterien und Testfälle sowie Gesamtabdeckung und Übergabe. |

Der Vorteil wäre eine kürzere, leichter erinnerbare Orientierung. Die sechs Perspektiven könnten darin als Prüfpunkte erhalten bleiben. Der Nachteil ist die gröbere Anzeige der aktuellen Klärungstiefe; deshalb muss der gerade betrachtete Gegenstand zusätzlich benannt werden. Die drei Abschnitte erzeugen ebenso wenig einen Wirksamkeits- oder Vollständigkeitsnachweis wie die sechs Ebenen.

Empfehlung des Assistenten zur Abstimmung: zunächst die drei Hauptabschnitte als Übersicht erproben und die sechs Perspektiven als erläuternde Prüfpunkte verwenden. Dies ist ein konkreter Alternativvorschlag im Sinne von DEC-015, keine bereits getroffene Änderung der Ebenenstruktur. Die Wahl bleibt Teil der offenen Methodenfrage Q-013 in memory.md.

Visualisierungsprüfung: Die Tabelle zeigt die vorgeschlagene Zusammenfassung; das vorhandene Diagramm erläutert weiterhin die sechs feineren Perspektiven. Ein zusätzliches Diagramm würde dieselbe Zuordnung wiederholen.

## Übergreifende Anforderungen und Architektur

Qualitätsziele, Berechtigungen, externe Verpflichtungen und Architekturgrenzen werden früh in derjenigen Tiefe erfasst, in der sie Nutzen, Machbarkeit oder Systemgrenze beeinflussen. Sie werden bei der fachlichen Vertiefung konkretisiert. Technische Entscheidungen werden mit ihrer Zuständigkeit separat behandelt und gegebenenfalls als ADR dokumentiert. Technische Umsetzungsvorgaben gehören weiterhin nicht in fachliche Akzeptanzkriterien.

## Bezug zur Gesamtschau

Die [Gesamtschau](arbeitsoptionen.md) nennt die aktuelle Betrachtungsebene, ihren Umfang und den Bezug zum Gesamtbild. Sie unterscheidet, welche übergeordneten Grundlagen bekannt, noch offen oder durch neue Erkenntnisse zu überprüfen sind. Auf der gewählten Ebene zeigt sie den zusammenhängenden Stand. Eine eingeschaltete Gesamtschau allein beweist weder einen geklärten Gesamtzusammenhang noch vollständige Abdeckung.

Auch bei ausgeschalteter automatischer Gesamtschau gilt das Prinzip der bewussten Vertiefung weiter. Produktebenen und ihr Fortschritt werden ausschließlich im Produktarbeitsbereich dokumentiert.
