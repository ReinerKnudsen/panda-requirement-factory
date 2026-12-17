# Bewertung mehrdeutiger Aufgaben und Rollen an der Systemgrenze

## Methodischer Bezug und Status

Methodische Erkenntnis aus der Erprobung, Referenz FB-004: Mehrdeutige Begriffe, Systemgrenzen und die Verbindlichkeit von Darstellungen prüfen.

Hier stehen ausschließlich verallgemeinerbare Bewertung und Vorgehenshinweise. Produktbefunde und ihr Fortschritt werden im Produktarbeitsbereich geführt. Die vorgeschlagenen Präzisierungen sind keine zusätzlich bestätigten Playbook-Regeln; siehe [Rückkopplung](README.md).

## Methodische Bewertung

Der Befund ergänzt [FB-002](FB-002-bewertung.md) um die Mehrdeutigkeit von Tätigkeits- und Rollenbezeichnungen. Gleicher Wortlaut kann unterschiedliche fachliche Bedeutungen haben. Bevor Aussagen als gleich, widersprüchlich oder überholt behandelt werden, müssen Tätigkeit, Gegenstand, Ein- und Ausgabe sowie Systembezug geklärt sein.

Gleiche Berufsbezeichnungen begründen keine gleichen Aufgaben oder Rechte. Eine Person kann mehrere fachliche Rollen haben; deren Kontext und Berechtigungen müssen geklärt sein.

## Vorgeschlagene Prüffragen

Bei einer mehrdeutigen Tätigkeit werden folgende Angaben gemeinsam betrachtet:

| Angabe | Prüffrage |
| --- | --- |
| Gegenstand und Bedeutung | Was wird tatsächlich bearbeitet, und was meint das Tätigkeitswort in diesem Zusammenhang? |
| Eingabe und Ergebnis | Welche Informationen werden verwendet, welches Ergebnis entsteht und wofür wird es benötigt? |
| Rolle und Kontext | Wer übernimmt welche fachliche Aufgabe in welchem organisatorischen Zusammenhang? |
| Systembezug | Was geschieht in der Anwendung, was außerhalb und welche Übergaben verbinden beides? |
| Verbindliche Systempflicht | Welche Unterstützung, Bereitstellung, Prüfung oder Zugangsregel muss das System ausdrücklich erfüllen? |

Mehrere Bedeutungen können mit getrennten IDs und qualifizierten Namen geführt werden. Die ursprüngliche Quellenbezeichnung bleibt als Herkunft beziehungsweise Alias erhalten. Eine künstliche Vereinheitlichung auf eine Bedeutung würde den fachlichen Unterschied verdecken.

## Externe Aufgaben im End-to-End-Kontext

Externe Vor- und Anschlussaufgaben bleiben im fachlichen Kontext sichtbar, soweit sie Auslöser, Eingaben, Ergebnisse oder Übergaben erklären. Daraus entstehen nur die tatsächlich vereinbarten Systemverpflichtungen als PBIs und Akzeptanzkriterien. Die externe Tätigkeit selbst wird nicht stillschweigend in den Implementierungsumfang aufgenommen.

Ein Ausschluss externer Beurteilung lässt beispielsweise die Frage offen, welche Ergebnisinformationen das System für diese Beurteilung bereitstellen und wem es Zugang gewähren muss. Die Abdeckungsprüfung unterscheidet daher externe Kontextaufgabe, enthaltene Systempflicht und noch offene Umfangsfrage. Ein externer Schritt gilt weder als fehlendes System-PBI noch als durch die Anwendung implementiert.

Eine schlanke Zusammenfassung von Geschäftsvorfällen könnte diese Grenze sichtbar machen. Der Fall liefert einen weiteren Erprobungsgrund für den bereits vorgeschlagenen Katalog, bestätigt dessen allgemeine Einführung aber noch nicht.

## Einordnung für das Playbook

Die Prüffragen gehören zur bestehenden Begriffs- und Rollenklärung und können bei späterer Einarbeitung mit FB-002 zusammengeführt werden. Dafür ist kein weiterer Agent oder eigener Skill nötig. Am Domänenmodell werden Bedeutungen, Aufgaben und Grenzen geklärt; das Objektmodell referenziert die jeweils gemeinten Gegenstände. Berechtigungen werden nach fachlicher Rolle, Kontext und betroffenem Gegenstand geklärt, ohne bereits eine technische Vergabelösung festzulegen.

Als Prüffälle eignen sich ein identisches Tätigkeitswort mit verschiedenen Ergebnissen, eine externe Anschlussaufgabe mit interner Bereitstellungspflicht und eine Berufsbezeichnung mit mehreren fachlichen Rollen. Ein Review sollte jeweils prüfen, ob Bedeutungen oder Rechte unbelegt gleichgesetzt wurden.

## Text und Bildbeispiele auf Verbindlichkeit prüfen

Text, Bild, Prototyp und Beispiel werden je Aussage auf Verbindlichkeit und Geltungsbereich geprüft. Eine sichtbare Beispieleigenschaft wird dadurch allein keine Pflicht. Ein einzelnes Beispiel schränkt einen bestätigten Wertebereich nicht ein; eine fehlende Darstellung hebt eine anderweitig bestätigte Vorgabe nicht auf. Ungeklärte Begriffe und Wertebereiche bleiben Questions.

Das ist kein pauschaler Vorrang von Text vor Bild. Ein freigegebener Prototyp oder eine ausdrücklich als verbindlich erklärte visuelle Regel kann Anforderungen tragen. Es wird geprüft, welche Aussage im betrachteten Umfang tatsächlich bestätigt ist. Ein echter, noch nicht aufgelöster Konflikt wird mit den betroffenen Aussagen dem Product Owner vorgelegt; ein einzelnes Bildbeispiel innerhalb eines textlich erlaubten Bereichs ist für sich noch kein Konflikt.

```mermaid
flowchart TD
  S["Text und visuelle Quellen"] -->|je Aussage prüfen| P["Aussage einordnen"]
  P -->|Reichweite| G["Geltungsbereich und Bedingungen"]
  P -->|Evidenz und Entscheidung| B["Beleg und Bestätigungsstatus"]
  G -->|begrenzt| V["Zulässige Verwendung mit Quellenbezug"]
  B -->|begründet| V
  P -->|Unklarheiten| Q["Question und gegebenenfalls Entscheidung"]
```

Visualisierungsprüfung: Die Übersicht zeigt den vorgeschlagenen Prüfschritt für beide Quellenarten. Die Grafik steht als bearbeitbarer Mermaid-Quelltext in dieser Bewertung.

Präzisierung durch [FB-010](FB-010-bewertung.md): Bestätigt und beispielhaft sind keine Gegensätze. Ein Beispiel kann ausdrücklich für seinen begrenzten Zweck bestätigt sein. Das Diagramm führt deshalb Bestätigungsstatus und Geltungsbereich getrennt zusammen; eine Bestätigung begründet keine pauschale allgemeine Verpflichtung.

## Aussagegrenzen von Entwürfen

Eine Hierarchie und vorhandene Kriterien belegen weder Umsetzungsreife noch Gesamtabdeckung. Ein betrachteter Normalfall ersetzt keine Prüfung relevanter Varianten und Grenzen. Eine Methodenbewertung ersetzt kein PBI-Review.

## Vorgehenshinweis für die Erprobung

Mehrdeutige Begriffe, Systemgrenzen und die Verbindlichkeit von Darstellungen prüfen. Nutze die beschriebenen Prüfungen im jeweils relevanten Klärungsschritt. Melde zurück, ob sie eine bestehende Regel verständlicher anwendbar machen, eine echte Methodenlücke schließen oder unnötigen Aufwand erzeugen. Berichte den angewandten Methodenstand und die methodische Wirkung; Produktantworten und Produktfortschritt bleiben im Produktarbeitsbereich.
