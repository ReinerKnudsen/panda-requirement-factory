# Fachliches Gesamtbild vor der Vertiefung

Status: konkreter Vorschlag zur gemeinsamen Festlegung, Stand 10. Dezember 2026. Die schrittweise Vertiefung, beide Fachmodelle und die Visualisierungsprüfung sind bereits festgelegt. Die hier vorgeschlagenen Mindestinhalte, drei Sichten und Prüffragen konkretisieren diese Vorgaben; siehe [DEC-016](decisions/DEC-016-fachliches-mindestbild.md).

## Zweck und Tiefe

Der Requirements Engineer soll gemeinsam mit dem Product Owner erklären können, wer mit dem System welches Ergebnis erreicht, welche fachlichen Gegenstände dabei zusammenhängen und wo die Verantwortung des Systems endet. Das Gesamtbild gibt Orientierung für die Auswahl und Vertiefung eines fachlichen Ausschnitts.

Es umfasst den betrachteten Gesamtumfang zunächst grob. Ein ausgewählter Ablauf wird anschließend genauer abgegrenzt. Unbekannte oder bewusst zurückgestellte Bereiche bleiben sichtbar. Das Gesamtbild ist weder ein vollständiger Lösungsentwurf noch eine Aussage über die Umsetzungsreife von PBIs.

Der Assistent beginnt aus vorhandenem Kontext mit einer groben, zusammenhängenden Skizze und entwickelt sie im kreativen Dialog weiter. Er benennt dabei seine Ableitungen, Annahmen und Vorschläge und zeigt, welche Lücken oder unklaren Beziehungen er erkennt. Die Mindestinformationen geben Orientierung für diese gemeinsame Prüfung; sie sind kein vorab vollständig auszufüllender Interviewbogen. Der Vorschlagsstatus der konkreten Mindestinhalte bleibt bestehen.

## Vorgeschlagene Mindestinformationen

| Bestandteil | Was vorliegen soll | Angemessene Tiefe |
| --- | --- | --- |
| Ziel und Nutzen | Problem beziehungsweise gewünschte Veränderung, begünstigte Rollen, erwartetes fachliches Ergebnis und woran der Nutzen erkennbar wird. | Fachlich beobachtbare Wirkung; noch keine vollständigen Akzeptanzkriterien. |
| Systemauftrag und Umfang | Verantwortung des Systems, enthaltene und ausgeschlossene Aufgaben, externe Systeme und manuelle Tätigkeiten. Bei Neudefinitionen den betrachteten Zielstand von Bestandsaussagen unterscheiden. | Fachliche Grenze und wichtige Übergaben; noch keine technische Komponentenarchitektur. |
| Rollen und Verantwortung | Wesentliche handelnde und empfangende Rollen, ihre Aufgaben und direkte Systemnutzung; benannter Product Owner und fachliche Ansprechpartner. | Verantwortlichkeiten und grundlegender Zugriffsbedarf; noch keine vollständige Rechtematrix. |
| Fachliche Fähigkeiten | Welche wesentlichen Ergebnisse das System ermöglichen soll, für wen und mit Bezug zu welchem Ziel. | Grobe Fähigkeitslandkarte, gegebenenfalls erste Epics und Features. Namen allein genügen ohne Bedeutung und Nutzen nicht. |
| Kernbegriffe und Objekte | Gemeinsame Begriffe, zentrale fachliche Objekttypen, ihre Bedeutung und Identität, wesentliche Beziehungen sowie relevante grobe Zustände. | Beziehungen und Unterschiede erklären; Detailattribute und Kardinalitäten nur, soweit sie das Gesamtverständnis tragen. |
| Zentrale Geschäftsvorfälle | Auslöser, beteiligte Rollen, benötigte Eingaben, wesentliche Schritte und Übergaben, fachliches Endergebnis und dessen Empfänger. | Grobe Übersicht der wesentlichen Nutzenpfade. Noch kein ausformulierter Katalog aller Use Cases oder Ausnahmefälle. |
| Tragende Regeln und Randbedingungen | Bedingungen, die Verantwortung, Nutzenpfad oder Machbarkeit prägen; relevante Qualitätsziele, Zugriffsgrundsätze, externe Verpflichtungen und Voraussetzungen. | Nur die für Orientierung und Auswahl benötigte Tiefe. Unbekannte Grenzen werden kenntlich gemacht; keine Standardwerte erfinden. |
| Erkenntnis- und Entscheidungsstand | Herkunft, maßgebliche Entscheidungen und Gründe, wichtige Lösungsannahmen, Alternativen, offene Fragen und erkennbare Konflikte mit ihrer Auswirkung. | Bestätigtes, Vorschläge und Ungeklärtes sowie der Geltungsbereich der Aussagen bleiben unterscheidbar. Beispielgestaltung wird als solche gekennzeichnet. |

Die Angaben werden in den bereits vorgesehenen Unterlagen geführt und für das Gesamtbild verlinkt. Eine zusätzliche Kopie aller Inhalte ist nicht erforderlich. Domänenmodell und Objektmodell bleiben beide Arbeitsgrundlagen; die frühe Objektlandkarte ist eine verdichtete Sicht darauf.

## Drei vorgeschlagene visuelle Mindestsichten

| Sicht | Was sie zeigen soll | Welche Lücke sie aufdecken kann |
| --- | --- | --- |
| Systemkontext mit Fähigkeitsübersicht | Systemgrenze, wesentliche Rollen, externe Systeme beziehungsweise manuelle Beteiligte, zentrale Fähigkeiten und benannte Ein-/Ausgaben oder Übergaben. Rollen werden den relevanten Fähigkeiten zugeordnet. | Unklare Verantwortung, vergessene Beteiligte, Fähigkeiten ohne Nutzenbezug oder unbeachtete externe Abhängigkeiten. |
| Fachliche Objektlandkarte | Zentrale Objekttypen mit benannten Beziehungen, internen beziehungsweise externen Bezügen und wichtigen Unterschieden. Bekannte entscheidende Kardinalitäten oder Lebenszyklusbedingungen ergänzen; ungeklärte markieren. | Unterschiedlich verwendete Begriffe, vermischte Objekte, fehlende Beziehungen oder unbegründete Annahmen über Identität und Zustände. |
| Grobe Ablaufübersicht | Wesentliche Geschäftsvorfälle vom Auslöser bis zum nützlichen Ergebnis, Rollen und Verantwortungswechsel, Systemgrenzen und die dabei betroffenen Kernobjekte. | Abgebrochene Nutzenpfade, fehlende Eingaben, Ergebnisse ohne Empfänger oder unbeachtete Vor- und Anschlussaufgaben. |

Das sind drei fachliche Sichten, keine vorgeschriebene Zahl von Dateien oder Zeichenblättern. Bei kleiner Domäne können sie übersichtlich kombiniert werden. Bei größerer Domäne werden Gesamtübersicht und verlinkte Teilansichten genutzt; eine einzelne dichte Grafik soll nicht alles gleichzeitig erklären. Pfeile haben benannte Bedeutungen, und gleiche Begriffe meinen in allen Sichten dasselbe.

Ein zusätzliches Zustandsdiagramm ist früh sinnvoll, wenn erlaubte Übergänge das Verständnis bestimmen. Eine Rollenmatrix, ein Sequenzdiagramm oder eine weitere Sicht wird ergänzt, wenn damit eine konkrete entscheidungsrelevante Unklarheit sichtbar wird. Die allgemeine [Visualisierungsprüfung](fachmodelle.md#visualisierungen-bei-konzepten-und-beziehungen-prüfen) bleibt maßgeblich; ein Diagramm ohne erklärenden Zweck erhöht den Reifegrad nicht.

```mermaid
flowchart TD
  Z["Ziel, Nutzen und Umfang"] -->|geben Richtung und Grenze| K["Systemkontext und Fähigkeiten"]
  K -->|fachliche Gegenstände| O["Objektlandkarte"]
  K -->|Nutzenpfade und Beteiligte| A["Grobe Ablaufübersicht"]
  O -->|Objekte und Beziehungen abgleichen| P["Gemeinsame Plausibilitätsprüfung"]
  A -->|Ergebnisse und Übergaben abgleichen| P
  P -->|ausreichender Zusammenhang| V["Ausgewählten Ablauf vertiefen"]
  P -.->|fehlende Grundlagen zurückführen| Z
```

Die Grafik zeigt die Beziehung der Mindestsichten und ihrer gemeinsamen Prüfung. Sie stellt keine Produktdomäne dar und bleibt hier als bearbeitbarer Mermaid-Quelltext erhalten.

## Gemeinsame Plausibilitätsprüfung

Das Team geht die wesentlichen Geschäftsvorfälle anhand der drei Sichten durch und prüft:

1. Für wen entsteht welches Ergebnis, und wie trägt es zum Ziel bei?
2. Sind die wesentlichen Schritte, Verantwortlichkeiten und Übergaben verständlich? Jede zentrale Fähigkeit lässt sich einem Nutzenpfad oder einer begründeten übergreifenden Verpflichtung zuordnen.
3. Werden in den Abläufen dieselben Begriffe, Objekte und Beziehungen verwendet wie im Modell? Externe Tätigkeiten und Gegenstände bleiben erkennbar.
4. Sind tragende Annahmen und die Gründe wesentlicher Lösungswege sichtbar? Eine verbindliche Randbedingung wird von einer Präferenz oder einem bisher gewählten Weg unterschieden; sinnvolle Alternativen werden betrachtet.
5. Ist erkennbar, welche Bereiche grob verstanden, ausgeschlossen, zurückgestellt oder noch ungeklärt sind? Widersprüche und Lücken werden mit ihren Auswirkungen benannt.

Die Prüfung dient der gemeinsamen Orientierung und erzeugt keine zusätzliche formale Freigabe. Ein hübsches Diagramm oder eine Anzahl geschlossener Fragen ersetzt die Prüfung nicht. Aus dem frühen Überblick wird noch kein Nachweis vollständiger Produktabdeckung abgeleitet.

## Voraussetzung für die Vertiefung eines ausgewählten Ablaufs

Zusätzlich zum groben Gesamtbild müssen für den zu vertiefenden Ausschnitt erkennbar sein:

- Sein Zielbeitrag und seine Einordnung in das Gesamtbild.
- Auslöser, Ausgangslage, wesentliche Rollen und Schritte sowie nützliches Endergebnis und Empfänger.
- Enthaltener Umfang, Ausschlüsse und die wichtigsten Übergaben nach außen.
- Benötigte fachliche Ausgangsobjekte, Beispiele und Vorleistungen mit ihrem tatsächlichen Verfügbarkeits- oder Klärungsstand. Fachlich abgestimmte Beispiele und später ausführbare Daten bleiben unterscheidbar.
- Die für diesen Ausschnitt maßgeblichen Regeln und Randbedingungen sowie offene Fragen mit ihrer Auswirkung auf die nächste Arbeit.

Danach wird im bestehenden Produktgedächtnis kurz festgehalten: betrachteter Umfang und Stand, verlinkte Sichten, nächste Vertiefung, offene tragende Punkte und die begründete Einschätzung dazu. Geeignete Einschätzungen sind:

| Einschätzung | Nächster Schritt |
| --- | --- |
| Zusammenhang für die benannte Vertiefung ausreichend | Den ausgewählten Ausschnitt fachlich detaillieren; nicht betroffene offene Bereiche bleiben sichtbar. |
| Tragende Grundlage ungeklärt | Zuerst diese Grundlage klären, wenn ihre Antwort etwa Systemgrenze, Nutzenabschluss, Hauptrollen oder den Zuschnitt wesentlich ändern könnte. Unabhängige Arbeit kann weitergehen. |
| Begrenzte Erkundung erforderlich | Eine gezielte Untersuchung mit benannter Frage und Annahmen durchführen und ihr Ergebnis anschließend ins Gesamtbild zurückführen. Noch keine verbindliche Detailvorgabe ableiten. |

Die Einstufung ist eine begründete Orientierung für den nächsten Schritt, kein zusätzlicher Workflowstatus für PBIs. Sie wird erneut betrachtet, wenn neue Erkenntnisse das Gesamtbild berühren. Fachliche Richtungsentscheidungen bleiben beim zuständigen Product Owner.

## Abgrenzung und noch offene Entscheidung

Ein vollständiger Use-Case-Katalog, alle Attribute und Ausnahmefälle, technische Umsetzung, ein fertiger Taskbaum oder ein vollständig ausgearbeitetes Backlog sind für dieses frühe Gesamtbild nicht erforderlich. Übergreifende Risiken oder Bedingungen werden dennoch früh erfasst, sobald sie den eingeschlagenen Weg beeinflussen.

Die vorgeschlagenen Inhalte geben eine überprüfbare Antwort auf Methodenfrage Q-013. Sie sind zur gemeinsamen Festlegung ausgearbeitet. Die Wahl zwischen drei Hauptabschnitten und sechs feineren Ebenen sowie die Einführung eines förmlichen Ablaufkatalogs bleiben eigenständige offene Ausgestaltungen.
