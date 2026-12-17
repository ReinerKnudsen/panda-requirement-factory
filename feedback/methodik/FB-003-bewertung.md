# Bewertung der frühen Quellensicherung

## Methodischer Bezug und Status

Methodische Erkenntnis aus der Erprobung, Referenz FB-003: Quellen früh sichern und den tatsächlich gelieferten Inhalt prüfen.

Hier stehen ausschließlich verallgemeinerbare Bewertung und Vorgehenshinweise. Produktbefunde und ihr Fortschritt werden im Produktarbeitsbereich geführt. Die vorgeschlagenen Präzisierungen sind keine zusätzlich bestätigten Playbook-Regeln; siehe [Rückkopplung](README.md).

## Methodische Bewertung

Der Befund ist auf veränderliche Quellen und externe Abrufe allgemein übertragbar. Das Playbook verlangt nachvollziehbare Quellenstände und reproduzierbare Übergaben. Dafür muss die tatsächlich verwendete Ausgabe bereits bei der Erschließung dauerhaft erhalten werden. Ein Verweis auf einen flüchtigen Tool-Rückgabewert reicht nicht, wenn dessen Inhalt später nicht mehr verfügbar ist.

Die Bestätigung einer Arbeitsgrundlage und die Vollständigkeit ihrer Sicherung sind unterschiedliche Sachverhalte. Der bestätigte Bestand kann für den Requirements-Einstieg geeignet sein, obwohl nicht alle ursprünglichen Metadaten verfügbar sind. Ob fehlende Revisionen oder Relationen einen späteren Arbeitsschritt blockieren, hängt von dessen konkretem Bedarf ab.

## Vorgeschlagene Sicherungsregel

Beim Erschließen einer veränderlichen Quelle wird die tatsächlich verwendete Abrufausgabe dauerhaft gesichert, bevor aus ihr weitere Arbeitsunterlagen entstehen. Zur Sicherung gehören:

| Angabe | Zweck |
| --- | --- |
| Herkunft | Quelle, System, Projekt beziehungsweise andere zur Wiedererkennung benötigte Angaben. |
| Zeitpunkt und Stand | Tatsächlicher Abrufzeitpunkt, vorhandener fachlicher Stichtag beziehungsweise `as-of` und gegebenenfalls Zeitpunkt der späteren Ableitung. Unbekannte Angaben bleiben als unbekannt gekennzeichnet. |
| Auswahl | Abfrage beziehungsweise Suchbedingungen, ein- und ausgeschlossene Zustände, Bereiche und sonstige Filter. |
| Umfang | Angefragte und erhaltene Felder, verfügbare Revisionen und Relationen sowie Hinweise auf Seiten, Kürzungen oder noch unvollständige Abrufe. |
| Dauerhafte Fundstelle | Eindeutiger Ablageort, Quellen-ID und gegebenenfalls Prüfsumme zur Wiedererkennung des gespeicherten Dateistands. |
| Ableitungen | Verweise von lesbaren oder normalisierten Darstellungen auf die gesicherte Ausgabe samt relevanten Umformungen. |

Die Sicherung bewahrt die erhaltene Ausgabe im ausgewiesenen Umfang. Sie verlangt keinen pauschalen Abruf sämtlicher verfügbarer Felder und auch keinen vollständigen Export des externen Systems. Eine Prüfsumme erkennt eine gespeicherte Datei wieder; sie ersetzt weder die Datei noch den Nachweis ihrer Herkunft oder fachlichen Gültigkeit.

Rohsicherung und lesbare Ableitung werden unterscheidbar geführt. Fehlt die ursprüngliche Ausgabe bereits, werden der tatsächlich noch verfügbare Ausgangsstand, der Rettungsweg und die verlorenen Informationen dokumentiert. Das Ergebnis wird entsprechend als abgeleitete Sicherung bezeichnet.

Ein älterer Export mit gleicher Anzahl oder eine erneute Abfrage kann den verlorenen Stand nicht ohne Nachweis ersetzen. Eine Ergänzung durch einen neuen Abruf erhält einen eigenen Stand und wird mit dem bisherigen Material nachvollziehbar verbunden. Die bisherige Arbeitsgrundlage wird dabei nicht stillschweigend überschrieben.

## Einordnung und Prüffälle

Die Ergänzung gehört in Schritt 2 zur Quellenerschließung. Die Übergabeprüfung verweist auf die dort gesicherten Stände und ihre Grenzen. Zusammen mit [FB-001](FB-001-bewertung.md) werden damit drei Dinge unterscheidbar: belegter Quelleninhalt, Bestätigung für den betrachteten Umfang und tatsächlich erhaltener Sicherungsumfang.

Zur Erprobung eignen sich folgende Fälle:

- Ein Abruf liefert mehrere Seiten. Die Sicherung zeigt, welche Seiten vorliegen und ob die Auswahl vollständig erfasst wurde.
- Ein normalisierter Bericht ist noch vorhanden, die ursprüngliche Antwort fehlt. Der Bericht wird als Rettungsquelle referenziert; fehlende Felder bleiben ausdrücklich unbelegt.
- Zwei Exporte haben dieselbe Anzahl von Einträgen. Daraus wird keine Inhaltsgleichheit abgeleitet.
- Ein späterer Schritt benötigt eine bisher nicht gesicherte Relation. Die Ergänzung wird als neue belegte Information beschafft und ihre zeitliche Zuordnung geprüft.

## Ergänzender Vorschlag zur Prüfung des Feldumfangs

Ein technisch erfolgreicher Abruf belegt noch nicht, dass die benötigten Inhalte geliefert wurden. Als Ergänzung ist folgende Bedarfsprüfung vorgeschlagen:

1. Vor der Weiterverarbeitung benennen, welche Inhalte der konkrete Auftrag benötigt, beispielsweise Beschreibung und Akzeptanzkriterien oder zusätzlich Revisionen und Beziehungen.
2. Den tatsächlich gelieferten Inhalt gegen diesen Bedarf prüfen. Anzahl und IDs allein reichen nicht. Ein fachlich leeres Feld wird von einem nicht gelieferten oder unbekannten Feld unterschieden, soweit die Schnittstelle diese Unterscheidung ermöglicht.
3. Fehlende Inhalte gezielt ergänzen oder die Begrenzung samt Auswirkung dokumentieren. Ein Batch- oder Detailverfahren ist dafür kein allgemeiner Standard; entscheidend ist der belegte Inhalt.
4. Bei mehreren Teilabrufen einen gemeinsamen Quellenstand verwenden, soweit die Quelle das unterstützt. Andernfalls mögliche Standunterschiede offenlegen und auf Relevanz prüfen.

Die dauerhafte Sicherung erfolgt unmittelbar nach jeder Antwort. Die Bedarfsprüfung entscheidet anschließend, ob der gesicherte Umfang ausreicht oder Ergänzungen nötig sind. Unzureichende Antworten werden dadurch nicht aus dem Herkunftsnachweis entfernt. Ein erfolgreicher Toolaufruf, eine erfolgreiche Sicherung und eine für den Auftrag ausreichende Quelle bleiben unterscheidbare Bewertungen.

Zusätzlicher Prüffall: Ein Tool liefert die erwartete Anzahl von IDs, aber keine Beschreibungen oder Kriterien. Der Abruf gilt als gesichert, jedoch für die inhaltliche Anforderungsanalyse noch nicht als ausreichend.

## Vorgehenshinweis für die Erprobung

Quellen früh sichern und den tatsächlich gelieferten Inhalt prüfen. Nutze die beschriebenen Prüfungen im jeweils relevanten Klärungsschritt. Melde zurück, ob sie eine bestehende Regel verständlicher anwendbar machen, eine echte Methodenlücke schließen oder unnötigen Aufwand erzeugen. Berichte den angewandten Methodenstand und die methodische Wirkung; Produktantworten und Produktfortschritt bleiben im Produktarbeitsbereich.
