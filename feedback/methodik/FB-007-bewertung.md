# Bewertung von Fähigkeit Nutzungspflicht und Lieferumfang

## Methodischer Bezug und Status

Methodische Erkenntnis aus der Erprobung, Referenz FB-007: Systemfähigkeit, Nutzungspflicht und Lieferumfang getrennt betrachten.

Hier stehen ausschließlich verallgemeinerbare Bewertung und Vorgehenshinweise. Produktbefunde und ihr Fortschritt werden im Produktarbeitsbereich geführt. Die vorgeschlagenen Präzisierungen sind keine zusätzlich bestätigten Playbook-Regeln; siehe [Rückkopplung](README.md).

## Methodische Bewertung

Der Befund ist verallgemeinerbar. Eine verbindlich bereitzustellende Systemfähigkeit und die Verpflichtung eines Nutzers, diese Fähigkeit in einem bestimmten Vorgang einzusetzen, sind unterschiedliche Aussagen. Ebenso entscheidet eine grundsätzlich vorhandene oder gewünschte Fähigkeit noch nicht, in welchem Lieferumfang sie enthalten ist.

Die modal formulierte Quelle wird deshalb nach ihrem Gegenstand und ihren Bedingungen ausgelegt. Das bloße Ersetzen von „kann“ durch „optional“ oder von „muss können“ durch eine Pflichtfeldregel wäre keine ausreichende Anforderungsanalyse.

## Lebenszyklus und neue Funktionsziele prüfen

In welcher Lebenszyklusphase muss eine Bedingung erfüllt sein? Ändert ein neu benanntes Funktionsziel den bisher vereinbarten Abschluss? Eine für spätere Verwendung notwendige Eigenschaft muss nicht schon beim ersten Anlegen vorhanden sein. Wesentliche Umfangsänderungen werden mit ihren tatsächlichen Gründen als Decision Record im Produktarbeitsbereich dokumentiert und in den betroffenen Unterlagen eingearbeitet.

## Vorgeschlagene getrennte Prüffragen

| Perspektive | Zu klärende Aussage |
| --- | --- |
| Systemfähigkeit | Welches Verhalten muss das System für welche Rolle und unter welchen Bedingungen ermöglichen? |
| Fachliche Nutzungspflicht | Welche Eingabe oder Handlung ist in welchem Vorgang beziehungsweise vor welchem Übergang erforderlich? Ist ihre Optionalität bestätigt oder noch offen? |
| Lieferumfang | Gehört diese Fähigkeit zum betrachteten Pilot, MVP oder PBI-Umfang, ist sie begründet zurückgestellt oder ist die Zuordnung noch offen? |

Eine Angabe zur typischen Nutzung wird zusätzlich als Beobachtung oder fachlicher Kontext mit Quelle festgehalten. Sie kann Priorisierung und Prüfszenarien informieren. Die Entscheidung über den Lieferumfang bleibt beim Product Owner im vereinbarten Rahmen.

## Zusammenhang der Perspektiven

Visualisierungsprüfung: Die Übersicht zeigt drei Fragen an dieselbe Aussage, ohne aus einer Antwort die beiden anderen abzuleiten. Sie beschreibt die voneinander unabhängigen Klärungsfragen.

```mermaid
flowchart TD
  A["Aussage zu einer Fähigkeit"] -->|Systemverhalten| F["Was muss möglich sein?"]
  A -->|fachliche Vorbedingung| N["Was muss in welcher Phase getan werden?"]
  A -->|Lieferentscheidung| L["Welcher Lieferumfang und Nutzenabschluss?"]
```

## Auswirkungen auf Modelle und Akzeptanzkriterien

Im Domänenmodell stehen Systemfähigkeit und fachliche Bedingungen mit ihrer jeweiligen Verbindlichkeit. Das Objektmodell referenziert relevante Eigenschaften und Regeln. Eine Pflicht, die erst vor einer Beantragung gilt, wird nicht ohne Prüfung zur Pflicht bereits beim ersten Anlegen oder in jedem Zustand des Objekts.

Für eine im Lieferumfang enthaltene Fähigkeit werden beobachtbare Kriterien ihrer Nutzung formuliert. Ist Nichtnutzung fachlich erlaubt und für den Vorgang relevant, wird auch dieser Fall berücksichtigt. Eine Zurückweisung wegen fehlender Eingaben erhält erst dann ein Kriterium, wenn die betreffende Pflicht geklärt ist. Umgekehrt wird eine noch ungeklärte Pflicht nicht als Freiwilligkeit behandelt.

Die Abdeckungsmatrix verknüpft bestätigte Verpflichtungen und ihren Umfang mit Kriterien. Eine für später vorgesehene Fähigkeit wird nicht versehentlich als im Pilot erfüllt gezählt. Offene Umfangs- oder Pflichtfragen bleiben mit ihrer konkreten Blockierungswirkung verlinkt; sie müssen nur dort geklärt sein, wo das übergebene PBI sie voraussetzt.

## Einordnung für das Playbook

Die Trennung präzisiert die Schritte zur Verhaltenskonkretisierung, zum PBI-Zuschnitt und zur Abnahmeprüfung. Sie ergänzt die bisherigen Befunde zur Interpretation von Quellen und zur Vermeidung ungeklärter Umfangserweiterung. Dafür ist kein weiterer Backlog-Typ oder spezialisierter Agent erforderlich.

Geeignete Prüffälle sind eine verbindlich unterstützte, aber nicht verpflichtend verwendete Funktion, eine zustandsabhängige Pflicht, eine noch ungeklärte Pflicht und eine selten genutzte Fähigkeit mit offener Zuordnung zum ersten Lieferumfang. Ein Review prüft, ob Kriterien zusätzliche Pflichten oder Ausschlüsse ohne Beleg eingeführt haben.

## Vorgehenshinweis für die Erprobung

Systemfähigkeit, Nutzungspflicht und Lieferumfang getrennt betrachten. Nutze die beschriebenen Prüfungen im jeweils relevanten Klärungsschritt. Melde zurück, ob sie eine bestehende Regel verständlicher anwendbar machen, eine echte Methodenlücke schließen oder unnötigen Aufwand erzeugen. Berichte den angewandten Methodenstand und die methodische Wirkung; Produktantworten und Produktfortschritt bleiben im Produktarbeitsbereich.

## Zusätzlicher Prüfkandidat: Auslöser und Ergebniszustände

Eine Pflichtbedingung kann für einen bestimmten Übergangsauslöser gelten. Prüfe je relevantem Auslöser, Zustand und vorhandener Eingabe den erwarteten fachlichen Ausgang, statt die Pflicht ungeprüft als globale Übergangssperre zu behandeln. Eine Kombinationstabelle kann Wechselwirkungen sichtbar machen; offene Kombinationen bleiben Fragen.

Konfigurationswerte und mögliche Ergebniszustände sind getrennt zu klären. Der Wertebereich einer Konfiguration legt nicht automatisch alle zulässigen Ergebniszustände fest. Dieser Hinweis ist ein Methodenvorschlag aus weiterem Feedback und noch keine zusätzlich bestätigte allgemeine Vorgabe.

## Neue Optionen gegen bestehende Regeln prüfen

Die bestehenden Vorgaben zu Varianten, Konsistenz und Abdeckung tragen diese Prüfung bereits grundsätzlich. Der ergänzende Hinweis konkretisiert ihre Anwendung: Jede neue Option oder Abschlussbedingung wird gezielt darauf geprüft, welche bestehenden Auslöser, Zustandsübergänge und Ergebnisverpflichtungen sie berührt. Einzeln verständliche Regeln belegen noch kein eindeutig beschriebenes Verhalten ihrer Kombination.

Für relevante Überschneidungen eignet sich eine kleine Entscheidungstabelle im Produktarbeitsbereich:

| Neue Option beziehungsweise Abschlussbedingung | Bestehende Regel und betroffener Auslöser oder Zustand | Erwarteter gemeinsamer Ausgang | Beleg oder offene Question | Betroffene Kriterien |
| --- | --- | --- | --- | --- |

Dabei wird insbesondere geklärt, ob eine Option nur eine bestimmte Interaktion oder auch automatische Übergänge betrifft und welche Ergebnisinformationen bei einem Abschluss weiterhin erforderlich sind. Fehlende Vorrangregeln werden nicht erfunden. Ungeklärte Kombinationen werden als Questions mit ihrer konkreten Auswirkung behandelt. Unterschiedliche Geltungsbereiche können einen scheinbaren Konflikt auflösen.

Die Prüfung folgt den fachlich relevanten Wechselwirkungen; sie verlangt keine vollständige Kombination aller Konfigurationen. Berührt eine Kombination mehrere PBIs, werden deren Kriterien und gegebenenfalls tatsächliche Vorleistungen gemeinsam geprüft. Die betroffenen Kombinationen gehen mit ihrem bestätigten oder offenen Status in die aktuelle Gesamtschau ein. Ein offener Ausgang verhindert die Behauptung vollständiger Kriterien für das betroffene Verhalten, ohne unabhängige Klärung pauschal zu blockieren.

Visualisierungsprüfung: Die vorgeschlagene Entscheidungstabelle macht überlagernde Bedingungen und gemeinsame Ausgänge unmittelbar vergleichbar. Ein weiteres Beziehungsdiagramm ist hierfür nicht erforderlich.

Status: Vorgehenshinweis zur Erprobung innerhalb bestehender Konsistenz- und Variantenprüfung; keine zusätzlich bestätigte allgemeine Pflichtvorlage und keine Produktentscheidung.

## Weiterer Vorschlag zur Fragegestaltung

Eine Question sollte möglichst eine eigenständig beantwortbare Klärung enthalten. Neu entdeckte, noch nicht gestellte Randfragen werden getrennt vorgemerkt. Enthält eine Frage bereits mehrere Teilaspekte, wird eine Antwort nur den tatsächlich beantworteten Anteilen zugeordnet; der Rest bleibt erkennbar offen oder erhält eine verknüpfte eigene Question. Eine Antwort auf die Hauptfrage schließt beiläufig ergänzte Teilfragen nicht automatisch.

Status: weiterer Methodenvorschlag zur Prüfung; seine konkrete Ausgestaltung folgt nach der Klärung des Vorgehens vom Gesamtbild zum Detail. Eine zusätzliche Detaillierung des Produktfalls erfolgt hier nicht.
