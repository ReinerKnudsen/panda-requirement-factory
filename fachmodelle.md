# Fachmodelle und Geschäftsvorfälle fortlaufend pflegen

Domänenmodell und fachliches Objektmodell werden in jedem Requirements-Vorhaben von Beginn an angelegt und nach fachlichen Klärungsschritten fortgeschrieben. Beide dürfen zunächst lückenhaft sein. Offene Bedeutungen, Eigenschaften und Beziehungen bleiben sichtbar und werden durch Questions geklärt.

Die gemeinsame Pflege beider Modelle und die zunächst fachliche Ausrichtung des Objektmodells sind bestätigte Arbeitsvorgaben. Der ergänzende Katalog von Geschäftsvorfällen und Use Cases ist ein Vorschlag zur Erprobung.

Welche verdichteten Inhalte und Sichten für eine frühe Beurteilung des Gesamtzusammenhangs ausreichen sollen, konkretisiert der Vorschlag zum [fachlichen Mindestbild](fachliches-gesamtbild.md). Seine drei Sichten ersetzen die beiden Fachmodelle nicht und sind noch keine zusätzlich bestätigte Pflichtvorlage.

## Aufgaben der Modelle

| Sicht | Leitfrage | Inhalt und Nutzen |
| --- | --- | --- |
| Domänenmodell | Was bedeutet die Fachwelt, und welche Regeln gelten? | Begriffe, Abgrenzungen, Rollen und Verantwortlichkeiten, Fachregeln, Systemkontext und fachliche Zusammenhänge. Schafft gemeinsame Bedeutung. |
| Fachliches Objektmodell | Welche fachlichen Objekttypen gibt es, und wie sind sie strukturiert? | Identität, relevante Attribute, Beziehungen, Kardinalitäten, Zustände, Lebenszyklen und Invarianten. Präzisiert die Struktur und macht ungeklärte Eigenschaften sichtbar. |
| Katalog von Geschäftsvorfällen und Use Cases als Vorschlag | Wer erreicht unter welchen Umständen welches Ergebnis? | Auslöser, Beteiligte, Ergebnis, betroffene Objekte, Regeln und Systeminteraktionen. Verbindet die Modelle mit Verhalten und späteren PBIs. |

Das Objektmodell ist eine vertiefte Strukturansicht des fachlichen Verständnisses. Die Sichten dürfen sich inhaltlich berühren; dieselbe Regel wird an einer führenden Stelle beschrieben und andernorts referenziert. Auch das [IREB-Glossar zum Domänenmodell](https://cpre.ireb.org/en/downloads-and-resources/glossary?first-letter=D&tag=cpre-glossary) schließt Geschäftsobjekte und ihre Beziehungen in die Domänenmodellierung ein. Unsere Aufteilung dient der Arbeitsteilung und Lesbarkeit.

Technische Klassen, Datenbanktabellen, APIs und Speicherformate können später daraus abgeleitet werden. Das fachliche Objektmodell legt diese Umsetzung noch nicht fest. Ein Typmodell kann durch konkrete Objektbeispiele ergänzt werden; diese ersetzen die allgemeinen Regeln nicht.

## Ablage und gemeinsamer Stand

Im Produktarbeitsbereich werden `domain-model.md` und `object-model.md` angelegt. Bei Nutzung des Katalogs kommt `use-cases.md` hinzu. Andere etablierte Dateinamen sind möglich, wenn ein Index die führenden Ablageorte eindeutig verlinkt. Große Modelle können nach fachlichen Teilbereichen aufgeteilt werden.

Das vorhandene [domain-model.md dieses Repositorys](domain-model.md) erklärt die Arbeitsobjekte des Playbooks. Die jeweiligen Produktmodelle gehören in den zugehörigen Produktarbeitsbereich. Die Anleitung hier beschreibt ihre Pflege.

Alle Einträge haben stabile IDs, Herkunft beziehungsweise Entscheidungsbelege und einen erkennbaren Bestätigungsstand. Diagramme und erläuternder Text beschreiben denselben Stand. Eine Skizze macht einen Vorschlag nicht automatisch zur bestätigten Fachlichkeit.

Wesentliche Entscheidungen über Begriffe, Regeln, Modellgrenzen oder Abläufe werden mit ihrer Begründung als [Decision Records](decisions/README.md) geführt. Die betroffenen Modellelemente referenzieren den Record. Kleine Tatsachenklärungen bleiben mit Quelle im Modell beziehungsweise bei der Question. Bei einer neuen Entscheidung werden die Auswirkungen auf Modelle und Visualisierungen geprüft; die ursprünglichen Gründe bleiben über den Vorgänger erhalten.

## Visualisierungen bei Konzepten und Beziehungen prüfen

Bei jedem Klärungsschritt und Review, der Konzepte oder deren Zusammenhänge betrifft, wird geprüft, ob eine Visualisierung das Verständnis, die Diskussion oder die Prüfung verbessert. Das gilt insbesondere für Domänen- und Objektmodelle, Rollen, Systemgrenzen, Use Cases und Geschäftsvorfälle sowie für architektonische Zusammenhänge und PBI-Abhängigkeiten. Die Prüfung gehört zur Arbeit; eine zusätzliche Aufforderung des Menschen ist dafür nicht nötig.

Bei erkennbarem Nutzen wird eine passende Darstellung erstellt oder eine vorhandene aktualisiert und im Gespräch beziehungsweise in der Arbeitsunterlage gezeigt. Eine unverändert passende Darstellung kann weiterverwendet werden. Wenn ein Diagramm keinen zusätzlichen Nutzen bringt, genügt eine kurze Begründung. So bleibt die Prüfung verbindlich, ohne für jede einzelne Aussage ein Diagramm zu erzeugen.

| Fragestellung | Geeignete Darstellung |
| --- | --- |
| Welche Begriffe und Konzepte hängen fachlich zusammen? | Begriffslandkarte mit benannten Beziehungen. |
| Welche Objekttypen, Beziehungen und Kardinalitäten gibt es? | Fachliches Struktur- oder Klassendiagramm; konkrete Objektbeispiele bei Bedarf ergänzen. |
| Welche Akteure nutzen welche Fähigkeiten innerhalb welcher Systemgrenze? | Use-Case- oder Systemkontextdiagramm passend zur Frage. |
| Wie verläuft ein Geschäftsvorfall mit Übergaben zwischen Rollen und Systemen? | Ablaufdiagramm mit gekennzeichneten Verantwortlichkeiten; bei relevanter Interaktionsreihenfolge ein Sequenzdiagramm. |
| Welche Zustände und zulässigen Übergänge hat ein Objekt? | Zustandsdiagramm mit Auslösern und Bedingungen. |
| Welche Arbeit benötigt welche Vorleistung? | Gerichteter PBI-Abhängigkeitsgraph mit benannten Vorleistungen, Zeitpunkt und führendem Verzeichnis. |
| Welche Verpflichtung wird durch welche Arbeit abgedeckt? | Abdeckungsmatrix mit konkreten PBI- und Kriterienverweisen. |

Die Auswahl richtet sich nach der zu klärenden Frage. Kleine statische Zusammenhänge lassen sich mit beschrifteten Knoten und Kanten darstellen; für versionierte Textunterlagen eignet sich beispielsweise Mermaid. Interaktive Darstellungen werden eingesetzt, wenn Auswahl, Filterung oder das Durchspielen von Varianten zusätzlichen Erkenntnisgewinn bietet. Eine bestimmte Notation oder ein bestimmtes Werkzeug ist keine fachliche Vorgabe.

Für bekannte PBI-Abhängigkeiten gilt zusätzlich die [explizite Abhängigkeitsführung](pbi-abhaengigkeiten.md). Ihre Übersicht wird nach relevanten Änderungen und vor der Übergabe gezeigt. Abdeckungsmatrix und Abhängigkeitsgraph beantworten verschiedene Fragen und ersetzen einander nicht.

Für jede Darstellung wird geprüft:

- Begriffe, IDs und Beziehungen stimmen mit dem aktuellen Modellstand überein; Kanten und Pfeilrichtungen haben eine erkennbare Bedeutung.
- Systemgrenzen und interne beziehungsweise externe Beteiligte sind dort sichtbar, wo sie für die Aussage relevant sind.
- Vorschläge, bestätigte Aussagen und offene Punkte sind unterscheidbar. Ungeklärte Kardinalitäten oder Übergänge werden als offen markiert.
- Die Darstellung konzentriert sich auf eine verständliche Frage. Bei zu hoher Dichte werden fachliche Teilsichten gebildet und auf die Gesamtübersicht verlinkt.
- Wesentliche Unterschiede sind auch durch Beschriftung oder Form erkennbar. Ein erklärender Text beziehungsweise die zugehörigen strukturierten Angaben bleiben zugänglich.
- Modelländerungen werden in den betroffenen Visualisierungen nachvollzogen. Veraltete Ansichten werden aktualisiert oder ausdrücklich als historischer Stand gekennzeichnet.

Im Ergebnis eines relevanten Klärungsschritts wird die Visualisierungsprüfung kurz festgehalten: Darstellung ergänzt, aktualisiert, vorhandene Darstellung weiterhin passend oder derzeit kein Zusatznutzen mit Begründung. Visualisierung und Text werden als zusammengehörige Sichten geführt; pro Aussage bleibt die führende Ablage erkennbar. Ein Diagramm begründet weder eine neue fachliche Vorgabe noch die Einführung des weiterhin vorgeschlagenen Use-Case-Katalogs.

## Mindestinhalt des Domänenmodells

- Ziel, betrachteter Umfang und fachlicher Systemkontext.
- Fachbegriffe mit Definition, Synonymen und wichtigen Abgrenzungen.
- Rollen mit fachlicher Verantwortung; direkte Systemnutzung und benötigte Rechte werden gesondert geklärt.
- Fachregeln und Zusammenhänge mit Verweisen auf betroffene Begriffe und Objekte.
- Questions, Widersprüche und bestätigte Entscheidungen mit ihren Quellen.

Als methodische Prüffragen schlagen wir vor: Welche Beziehung hat ein Begriff zum Systemumfang? Ist er fachliche Grundlage, im System repräsentierter oder bearbeiteter Gegenstand oder ein externes Ergebnis? Welche Systemunterstützung ist tatsächlich bestätigt? Diese Einordnungen können sich ergänzen. Ein relevantes Konzept kann außerhalb des Systems liegen; seine Aufnahme ins Modell beauftragt noch keine Verwaltungsfunktion. Siehe [Bewertung von FB-002](feedback/methodik/FB-002-bewertung.md).

## Mindestinhalt des fachlichen Objektmodells

| Bestandteil | Zu klärende Angaben |
| --- | --- |
| Objekttyp | Stabile ID, Name, Verweis auf den Fachbegriff, fachliche Bedeutung und Systembezug. Externe Referenzobjekte sind gekennzeichnet. |
| Identität | Woran wird ein fachliches Objekt wiedererkannt? Was macht zwei Objekte gleich oder verschieden? Technische Schlüssel müssen noch nicht festgelegt sein. |
| Attribute | Fachliche Bedeutung, relevante Wertebereiche, Einheiten, Pflichtbedingungen und Herkunft. Nur bereits benötigte Eigenschaften aufnehmen. |
| Beziehungen | Beteiligte Typen, fachliche Bedeutung und Rollen der Beziehung, Kardinalitäten einschließlich Bedingungen sowie offene Fragen. |
| Lebenszyklus | Relevante Zustände und zulässige Übergänge mit Auslösern, Voraussetzungen, Verantwortlichkeiten und Auswirkungen. |
| Invarianten | Bedingungen, die stets oder in benannten Zuständen gelten müssen; Verweise auf die führenden Fachregeln. |

Nicht jeder Fachbegriff wird zu einem Objekttyp. Ein Objekttyp muss auch keine eigene Oberfläche oder dauerhafte Speicherung erhalten. Aussagen über Identität, Kardinalität oder Lebenszyklus werden fachlich geklärt; unbekannte Werte werden als offen markiert. Verfügbarkeit im Altmodell allein bestätigt keine Übernahme in den neuen Umfang.

## Vorschlag für einen schlanken Katalog der Geschäftsvorfälle

Im Playbook verwenden wir **Geschäftsvorfall** für einen Typ fachlicher Vorgänge vom Auslöser bis zu einem fachlichen Ergebnis. Er kann mehrere Rollen, Systeme und manuelle Tätigkeiten umfassen. Ein **Use Case** beschreibt die Interaktionen externer Akteure mit dem betrachteten System für einen Nutzen; diese Bedeutung folgt dem [IREB-Glossar zu Use Cases](https://cpre.ireb.org/en/downloads-and-resources/glossary?first-letter=U&tag=cpre-glossary). Ein **Szenario** konkretisiert einen möglichen Ablauf, etwa den Normalfall oder einen Fehlerfall.

Geschäftsvorfälle und Use Cases können in einem gemeinsamen Katalog stehen, wenn Art und Systemgrenze erkennbar sind. Ein Geschäftsvorfall kann mehrere Use Cases umfassen. Der Katalog beginnt als Übersicht; für die Auswahl des Piloten genügen je Kandidat ID, Ziel, Auslöser, Beteiligte, Ergebnis und offene Fragen. Ein Diagramm allein ersetzt diese Angaben nicht.

Für den ausgewählten Ablauf werden Vorbedingungen, wesentliche Schritte, Nachbedingungen sowie relevante Varianten, Fehler, Abbrüche und Übergaben ergänzt. Er verweist auf beteiligte Objekttypen und Zustandsänderungen, Fachregeln, Quellen und Questions. Mit wachsendem Backlog kommen die zugeordneten Features, PBIs und Akzeptanzkriterien hinzu.

Die Zuordnung zwischen Use Cases und PBIs ist nicht zwingend eins zu eins. Ein Use Case kann durch mehrere PBIs erfüllt werden; ein PBI kann mehrere Use Cases unterstützen. Objektlebenszyklen, fachliche Regeln und übergreifende Qualitätsanforderungen bleiben eigene Prüfperspektiven, auch wenn sie in der Ablaufübersicht wenig sichtbar sind.

## Pflege nach jedem fachlichen Klärungsschritt

1. Neue oder geänderte Begriffe, Regeln, Rollen und Systemgrenzen im Domänenmodell einordnen.
2. Auswirkungen auf Objekttypen, Attribute, Beziehungen und Lebenszyklen prüfen und das Objektmodell aktualisieren.
3. Bei Nutzung des Katalogs betroffene Geschäftsvorfälle, Use Cases und Szenarien abgleichen. Neue Abläufe können umgekehrt bisher fehlende Objekte und Regeln aufdecken.
4. Bei Konzepten und ihren Beziehungen die Visualisierungsprüfung durchführen und vorhandene Darstellungen mit dem neuen Modellstand abgleichen.
5. Auswirkungen auf Features, PBIs, Akzeptanzkriterien, Questions, Decision Records einschließlich ADRs und Abdeckungsmatrix verfolgen. Wesentliche neue Entscheidungen mit ihren Gründen dokumentieren. Widersprüche und noch ungeklärte Auswirkungen sichtbar lassen.
6. Den erreichten Stand und wesentliche Änderungen kurz im Produktgedächtnis festhalten. Sind die Modelle nicht betroffen, genügt dieser Befund ohne künstliche Ergänzungen.
7. Nach beantworteten Fragen gemäß den [Arbeitsoptionen](arbeitsoptionen.md) den zusammenhängenden aktuellen Entwurfsstand zeigen. Weiterhin geltende Kernaussagen, Änderungen und offene Punkte gemeinsam sichtbar machen; eine reine Änderungsliste genügt nicht. Bei ausgeschalteter Gesamtschau entfällt nur diese automatische Anzeige.

Für die Abdeckungsprüfung liefern beide Modelle zusätzliche Suchrichtungen: Sind relevante Fachregeln erfüllt? Sind benötigte Lebenszyklusabschnitte, Beziehungsbedingungen, Rechte und Übergaben beschrieben und durch Kriterien abgedeckt? Daraus entstehen nur fachlich begründete Anforderungen. Eine vollständige Menge von Anlegen-, Lesen-, Ändern- und Löschen-Funktionen wird nicht pauschal für jeden Objekttyp verlangt.

## Prüfung vor der Übergabe

Die für die übergebenen PBIs relevanten Teile beider Modelle müssen aktuell, zugänglich und mit deren Kriterien konsistent sein. Die Visualisierungsprüfung ist erfolgt; verwendete Darstellungen sind lesbar und entsprechen dem übergebenen Modellstand. Ein PBI verweist auf betroffene Modellelemente; bei fehlendem Bezug wird dies begründet. Wenn der Katalog erprobt wird, werden auch seine Abläufe über PBI-Grenzen hinweg geprüft. Blockierende Modellfragen verhindern die entsprechende Ready-Bewertung; offene Fragen zu späteren, abgegrenzten Umfängen verhindern nicht die Übergabe eines geklärten Teilumfangs.
