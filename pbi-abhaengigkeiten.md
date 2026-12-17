# Abhängigkeiten zwischen PBIs erfassen und sichtbar machen

Eine Abhängigkeit beschreibt eine benannte Vorleistung, die ein anderes PBI zu einem bestimmten Zeitpunkt benötigt. Wir führen sie explizit mit stabilen IDs und zeigen sie in einer aktuellen Übersicht. Die grundsätzliche Vorgabe ist bestätigt; die folgenden Felder und Darstellungsregeln sind die Arbeitskonvention für ihre Anwendung.

## Bedeutung und Richtung

`A → B` bedeutet: **B benötigt eine konkret benannte Vorleistung aus A.** Der Pfeil führt vom liefernden PBI zum benötigenden PBI. Beide Endpunkte werden mit ihren stabilen PBI-IDs angegeben. Ein gemeinsames Feature, ein gemeinsames Objekt oder eine höhere Priorität von A begründet für sich keine Abhängigkeit.

Eine reine Reihenfolgeempfehlung wird gesondert bezeichnet. Sie wird nicht als harter Blocker gewertet. Eine vermutete Abhängigkeit erhält einen Klärungspunkt, statt stillschweigend als bestätigt oder als nicht vorhanden zu gelten.

## Angaben je Beziehung

Die [Vorlage für eine Beziehung](templates/pbi-abhaengigkeit.md) erfasst:

| Angabe | Bedeutung |
| --- | --- |
| DEP-ID | Stabile ID der Beziehung. |
| Lieferndes und benötigendes PBI | Vorläufer und Nachfolger mit ihren jeweiligen IDs. |
| Art und Grund | Beispielsweise fachliches Ergebnis, Daten, vereinbarte Schnittstelle oder technische Vorleistung. Der konkrete Bedarf wird beschrieben. |
| Benötigte Vorleistung | Was genau muss das andere PBI liefern? Ein pauschaler Verweis auf seinen Titel reicht nicht. |
| Benötigt für | Umsetzungsstart, Integration, Abnahme oder Auslieferung des Nachfolgers. Mehrere Zeitpunkte werden nur bei gleicher Bedingung zusammengefasst. |
| Erfüllungsbedingung und Nachweis | Woran wird erkannt, dass die Vorleistung im erforderlichen Umfang bereitsteht? Welche Referenz oder Prüfung belegt das? |
| Einordnung und Erfüllungsstand | Bestätigte oder noch vermutete Beziehung; davon getrennt offen, erfüllt oder noch nicht prüfbar. |
| Herkunft und Stand | Quelle beziehungsweise Entscheidung, prüfende oder klärende Zuständigkeit und letzter tatsächlich geprüfter Stand. |

Entfällt eine Beziehung oder wird sie durch eine andere ersetzt, bleiben Anlass und Verweis nachvollziehbar. Der neue Stand wird nicht allein durch Umzeichnen eines Pfeils hergestellt.

## Fachlich klar und trotzdem blockiert

Ein PBI kann vollständig beschrieben sein, obwohl eine Vorleistung noch nicht verfügbar ist. Umsetzungsreife und Startbarkeit bleiben getrennte Aussagen. Zusätzlich wird deutlich, ob Integration, Abnahme oder Auslieferung noch auf andere Ergebnisse warten.

Der Status Done eines Vorgängers ist ein Hinweis, aber nicht pauschal der Erfüllungsnachweis jeder Kante. Umgekehrt kann eine bereits bereitstehende und belegte Teilvorleistung genügen, obwohl das gesamte Vorgänger-PBI noch nicht abgeschlossen ist. Maßgeblich ist die dokumentierte Bedingung der konkreten Beziehung.

Ein vereinbarter Schnittstellenvertrag kann parallele Arbeit ermöglichen. Ein provisorischer Ersatz oder Mock wird als solcher kenntlich gemacht und belegt noch keine erfolgreiche Integration oder End-to-End-Abnahme.

## Übersicht und grafische Darstellung

Im Produktarbeitsbereich wird ein führendes Abhängigkeitsverzeichnis geführt, etwa `pbi-abhaengigkeiten.md`. Bei größerem Umfang kann es strukturierte Daten mit daraus erzeugten Ansichten enthalten. Die PBI-Beschreibungen verweisen auf die einschlägigen DEP-IDs. Übersichten zu eingehenden und ausgehenden Beziehungen werden daraus abgeleitet und nicht unabhängig voneinander gepflegt.

Für die betrachteten PBIs werden Tabellenübersicht und gerichteter Graph gemeinsam gezeigt. Die Tabelle enthält mindestens Beziehung, Vorläufer, Nachfolger, benötigte Vorleistung, Zeitpunkt und Erfüllungsstand. Im Graphen stehen stabile PBI-IDs und verständliche Kurztitel; Kanten sind mit DEP-ID und Bedarf beziehungsweise Zeitpunkt beschriftet. Bei größeren Netzen werden Teilansichten mit kenntlich gemachten Anschlüssen außerhalb des Ausschnitts verwendet.

Rein illustratives Beispiel; die Titel sind keine ausgearbeiteten PBIs und begründen keinen beschlossenen Zuschnitt:

| Beziehung | Vorläufer → Nachfolger | Benötigte Vorleistung | Zeitpunkt | Erfüllung |
| --- | --- | --- | --- | --- |
| EX-DEP-01 | EX-PBI-01 → EX-PBI-03 | Ergebnis X steht entsprechend der verlinkten Vereinbarung bereit | Integration | Offen |
| EX-DEP-02 | EX-PBI-02 → EX-PBI-03 | Ergebnis Y ist anhand der vereinbarten Prüfung nachgewiesen | Abnahme | Offen |

```mermaid
flowchart TD
  A["EX-PBI-01: liefert Ergebnis X"] -->|EX-DEP-01: für Integration, offen| C["EX-PBI-03: nutzt X und Y"]
  B["EX-PBI-02: liefert Ergebnis Y"] -->|EX-DEP-02: für Abnahme, offen| C
```

Die Kanten dieses Beispiels sind keine behaupteten Startblocker. Ob EX-PBI-03 schon bearbeitet werden kann, wird an seinen tatsächlichen Startvoraussetzungen geprüft. Eine außerhalb der Übersicht liegende Abhängigkeit kann nicht aus dem Fehlen eines Pfeils ausgeschlossen werden.

Vermutete Beziehungen sowie reine Reihenfolgeempfehlungen werden mit entsprechender Beschriftung von bestätigten Abhängigkeiten unterschieden; ihre Art darf nicht nur durch Farbe erkennbar sein. Externe Vorleistungen, Questions und Decision Records können als klar bezeichnete Kontextknoten erscheinen. Sie werden nicht zu erfundenen PBIs umbenannt.

## Netz prüfen und fortschreiben

Bei neuem PBI-Zuschnitt, geänderten Kriterien, neuen Erkenntnissen und vor der Übergabe wird geprüft:

1. Sind bekannte eingehende und ausgehende Beziehungen mit Grund und Erfüllungsbedingung erfasst? Bedeutet eine leere Liste geprüft keine bekannten Abhängigkeiten oder lediglich noch nicht geprüft?
2. Ist der Zeitpunkt richtig eingeordnet, oder wurde eine spätere Integrationsabhängigkeit irrtümlich zum Startblocker?
3. Stimmen PBI-Verweise, Verzeichnis, Graph und geprüfte Statusangaben überein? Welche weiteren PBIs sind von einer Änderung der Vorleistung betroffen?
4. Sind direkte und nur transitive Beziehungen unterscheidbar? Aus `A → B → C` muss nicht zusätzlich eine direkte Kante `A → C` entstehen, sofern C keine eigene Vorleistung aus A benötigt.
5. Zeigen Zyklen eine echte Blockade, einen unpassenden Zuschnitt oder nur gegenseitigen Integrationsbedarf? Ein Zyklus tatsächlicher Startvoraussetzungen benötigt eine tragfähige Auflösung. Mögliche Änderungen werden fachlich beziehungsweise architektonisch geklärt und nicht allein durch Löschen von Kanten gelöst.
6. Verdecken zahlreiche Abhängigkeiten eine geteilte Regel, eine gemeinsame Integrationsaufgabe oder einen unnötig technischen Zuschnitt? Umgekehrt werden sachlich notwendige Beziehungen nicht für ein scheinbar unabhängiges Backlog verborgen.

Nach relevanten Änderungen und bei der Backlog-Übergabe wird die aktualisierte Darstellung gezeigt. Die nächste bearbeitbare Arbeit wird aus den geprüften Vorleistungen und der Priorisierung bestimmt. Der Graph allein priorisiert nicht und ersetzt weder fachliche Abnahme noch die Gesamtabdeckungsprüfung.
