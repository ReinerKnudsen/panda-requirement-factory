# Bewertung der Voraussetzungen einer Pilotempfehlung

## Methodischer Bezug und Status

Methodische Erkenntnis aus der Erprobung, Referenz FB-006: Nutzenabschluss, Voraussetzungen, Vorbereitungsaufwand und Feedbackzugang vor Empfehlungen prüfen.

Hier stehen ausschließlich verallgemeinerbare Bewertung und Vorgehenshinweise. Produktbefunde und ihr Fortschritt werden im Produktarbeitsbereich geführt. Die vorgeschlagenen Präzisierungen sind keine zusätzlich bestätigten Playbook-Regeln; siehe [Rückkopplung](README.md).

## Methodische Bewertung

Der Befund zeigt eine allgemeine Lücke im Kandidatenvergleich: Ein Ablauf kann vom Nutzen her geeignet und in seiner Beschreibung schmal erscheinen, aber erhebliche Vorarbeiten voraussetzen. Vorhandene Anforderungsdokumente belegen dabei keine vorhandenen fachlichen Ausgangsobjekte oder Beispieldaten.

## Zwei Arten von Vorbereitung unterscheiden

Ein Requirements-Pilot benötigt eine nachvollziehbare fachliche Ausgangslage und hinreichend konkrete Beispiele, um Regeln, Varianten und Akzeptanzkriterien zu klären. Er benötigt nicht pauschal einen lauffähigen Datenbestand. Ein fachlich abgestimmtes Referenzbeispiel kann zunächst genügen; seine Annahmen bleiben sichtbar und dürfen nicht als bestätigte Produkteigenschaften ausgegeben werden.

Ein späterer ausführbarer Durchlauf kann zusätzliche technische Daten, Konfiguration, umgesetzte Vorleistungen oder Umgebungen benötigen. Dieser Herstellungsaufwand wird gesondert sichtbar gemacht. Er wird weder als Voraussetzung jeder Fachklärung behandelt noch im Umfang des Piloten versteckt. Eine Datenherstellung folgt erst aus einem entsprechenden Auftrag.

## Vorgeschlagene Prüfung vor der Empfehlung

| Prüfpunkt je Kandidat | Benötigte Aussage |
| --- | --- |
| Fachliches Ende | Welches Ergebnis wird erreicht, für wen ist es nützlich und ist dieser Nutzenabschluss bestätigt? |
| Feedbackzugang | Welche fachnahen Ansprechpartner können das Ergebnis beurteilen, wie sind sie erreichbar und woran wird der Nutzen für sie sichtbar? |
| Ausgangslage | Welche Objekte, Regeln, Unterlagen und Beispiele werden vorausgesetzt? Welche sind tatsächlich vorhanden, fehlen oder sind noch ungeklärt? |
| Vorbereitung der Fachklärung | Welche Beispiele oder Begriffs- und Regelentscheidungen müssen für den Requirements-Pilot noch erarbeitet werden? |
| Vorbereitung der Ausführung | Welche zusätzlichen Daten und technischen Vorleistungen wären für einen später lauffähigen Durchlauf erforderlich? |
| Umfang und Auftrag | Welche Vorbereitung liegt innerhalb des Kandidaten, welche außerhalb und was würde den Umfang wesentlich erweitern? |
| Empfehlung unter Unsicherheit | Auf welche bestätigten Grundlagen stützt sich die Empfehlung, und unter welchen noch offenen Voraussetzungen gilt sie? |

Der Vergleich kann qualitative Aufwandsaussagen mit Begründung verwenden. Fehlendes Wissen wird nicht durch erfundene Zeitwerte oder eine scheinbar exakte Bewertung ersetzt. Tragende unbestätigte Voraussetzungen führen zu einer ausdrücklich bedingten Empfehlung oder zunächst zu einer gezielten Klärung.

Ein kleinerer fachlich abgeschlossener Teilprozess kann als Kandidat geprüft werden. Der Mensch bestätigt, ob dessen Endergebnis als sinnvoller Pilotabschluss taugt. Eine technische oder organisatorische Zwischenstation wird nicht allein wegen geringeren Aufwands zum nützlichen End-to-End-Ergebnis erklärt.

Feedbacknähe ist ein zusätzlicher Auswahlgrund, kein alleiniger Nachweis für Repräsentativität oder Vollständigkeit. Es bleibt zu prüfen, ob wichtige andere Rollen und unverzichtbare Übergaben berücksichtigt sind. Für den Requirements-Pilot kann Feedback zunächst die Verständlichkeit der Abläufe, Modelle und Kriterien betreffen; die Beobachtung einer laufenden Anwendung ist ein späterer Nachweis. Die Produktentscheidung wird dadurch nicht von der Erreichbarkeit einzelner Ansprechpartner abgeleitet.

## Zusammenhang der Prüfpunkte

Visualisierungsprüfung: Die Übersicht zeigt die vorgeschlagenen Auswahlkriterien einschließlich Feedbackzugang und trennt die beiden Vorbereitungsarten.

```mermaid
flowchart TD
  E["Pilotempfehlung"] -->|begründet durch| N["Bestätigter Nutzenabschluss"]
  E -->|berücksichtigt| V["Benötigte Voraussetzungen"]
  E -->|berücksichtigt| R["Feedbackzugang und sichtbarer Nutzen"]
  V -->|für die Fachklärung| F["Fachlich abgestimmte Beispiele"]
  V -->|für die spätere Ausführung| T["Lauffähige Daten und Vorleistungen"]
  F -->|darauf prüfen| A["Verfügbarkeit und Vorbereitungsaufwand"]
  T -->|darauf prüfen| A
```

## Einordnung für das Playbook

Die Prüfung ergänzt Schritt 4 und den Start eines Piloten. Sie sollte erfolgen, bevor ein Kandidat empfohlen wird. Später wird sie bei geänderter Ausgangslage erneut betrachtet. Die Startbedingungen einzelner PBIs ersetzen diesen frühen Vergleich nicht, weil der Vorbereitungsumfang schon die Wahl des fachlichen Ausschnitts beeinflussen kann.

Zur Erprobung eignen sich ein Kandidat mit unbestätigten Ausgangsobjekten, ein fachlich bereits erklärbarer Ablauf ohne ausführbare Testdaten und ein kleinerer Teilprozess mit noch unbestätigtem Nutzenabschluss. Ein Review prüft jeweils, ob die Empfehlung ihre Voraussetzungen und zusätzlichen Aufwände sichtbar macht.

## Vorgehenshinweis für die Erprobung

Nutzenabschluss, Voraussetzungen, Vorbereitungsaufwand und Feedbackzugang vor Empfehlungen prüfen. Nutze die beschriebenen Prüfungen im jeweils relevanten Klärungsschritt. Melde zurück, ob sie eine bestehende Regel verständlicher anwendbar machen, eine echte Methodenlücke schließen oder unnötigen Aufwand erzeugen. Berichte den angewandten Methodenstand und die methodische Wirkung; Produktantworten und Produktfortschritt bleiben im Produktarbeitsbereich.
