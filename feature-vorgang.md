# Feature im GitLab-Issue definieren

Stand: 15. Dezember 2026. **Vorgangsdefinition zur Erprobung.** Festgelegt sind GitLab als interner Arbeitsraum, zunächst ein Issue pro Feature und der Vorrang der fachlichen Umfangsklärung. Die [Requirement Factory](requirement-factory.md) beschreibt die beteiligten Rollen. Einrichtung und Aktivierung der Labels erfolgen projektbezogen; die [Label-Automatisierung](label-automatisierung.md) ergänzt den beauftragten automatischen Erststart.

## Zweck und Arbeitsobjekt

RE und Analyst definieren gemeinsam, welche fachliche Fähigkeit ein Feature umfasst, wem sie nützt, wo ihre Grenzen liegen und welches Ergebnis sie zusagt. Ein früher Entwurf darf lückenhaft sein. Präzision entsteht durch Dialog und Prüfung am Gesamtbild; technische Detailplanung und vollständige PBI-AK werden für diesen Schritt nicht verlangt.

Ein Feature wird durch genau ein Issue geführt. Die Issue-Beschreibung hält den aktuellen fachlichen Stand, Kommentare und Threads tragen den Dialog. Gemeinsame Begriffe, Objektmodelle und übergreifende Regeln bleiben an ihren führenden Fundstellen im Repository und werden verlinkt. Keine zweite unabhängig gepflegte Featurebeschreibung anlegen.

Die Methode bleibt produktunabhängig. Konkrete Feature-Issues und Fachmodelle entstehen ausschließlich im jeweiligen Produktarbeitsbereich, nicht im Methodenrepository.

## 1. Issue anlegen

Der RE wählt die [Vorlage Feature](.gitlab/issue_templates/Feature.md), vergibt einen Titel und schildert die Idee sowie den gewünschten Nutzen in wenigen Sätzen. Vorhandene Quellen können verlinkt werden. Sind Ziel oder Nutzen selbst noch unklar, hilft der Analyst bereits bei dieser Klärung.

Die Eingabevorlage enthält nur diesen kurzen Einstieg. Die spätere Umfangsprüfung ist Arbeitsauftrag des Analysten, kein vom Menschen vorab auszufüllender Fragebogen. Der Analyst entwickelt den Entwurf schrittweise aus dem vorhandenen Material und dem Dialog, ergänzt nur hilfreiche Abschnitte und hält entscheidungsrelevante Unklarheiten sichtbar. Er erzeugt zum Start keine leeren Tabellen und keine Liste sämtlicher theoretisch noch ausfüllbarer Felder. Bereits bekannte Inhalte werden selbstständig übernommen; der RE bestätigt oder korrigiert die fachliche Verdichtung.

Der zuständige RE, die Product-Owner-Zuständigkeit und der Arbeitsauftrag werden früh geklärt. Mehrere REs dürfen am selben Issue mitarbeiten. Beiträge und Entscheidungen müssen ihren tatsächlichen Verfassern zuordenbar sein; der PO entscheidet nicht auflösbare fachliche Konflikte und Prioritätsfragen.

## 2. Dialog führen und Entwurf fortschreiben

1. Der Analyst liest Beschreibung, relevante Kommentare und verlinkte Grundlagen. Er beginnt auf der benannten Ebene mit einem zusammenhängenden Entwurf, nicht mit einem erschöpfenden Fragenkatalog.
2. Er erkennt Lücken und Widersprüche, prüft tragende Lösungsannahmen und bringt konkrete Alternativen mit Gründen und Folgen ein. Fragen und Vorschläge bleiben auf der aktuellen Abstraktionsebene.
3. Ein konkretes Klärungsthema erhält einen eigenen Thread. Questions erhalten bei Nachverfolgungsbedarf eine ID nach der Konvention des Arbeitsbereichs. Der Analyst erwähnt die Person, deren Antwort benötigt wird; Antwortende beziehen sich auf die Frage beziehungsweise ID.
4. Bei einer gebündelten GitLab-Fragerunde wartet der Analyst auf den ausdrücklichen Fortsetzungsauftrag des RE. Danach arbeitet er die bis dahin vorliegenden Antworten in die Beschreibung und betroffene Modelle ein. Er nutzt vorhandene Antworten zuerst und markiert verbleibende Punkte. Ein Thread wird erst nach Übernahme seines Ergebnisses als erledigt behandelt; seine Erledigung ist keine Freigabe des Features.
5. Er zeigt standardmäßig eine zusammenhängende Gesamtschau mit weiterhin geltendem Kern, Änderungen, offenen Punkten und möglichen Widersprüchen. Die bestehende Option `Gesamtschau: ein/aus` gilt auch hier. Die Beschreibung wird unabhängig davon gepflegt.

Annahmen erhalten arbeitsbereichsweit stabile AN-IDs mit sichtbarem Status, Inhalt, Geltungsbereich und Auswirkungen. Nummern vor Vergabe prüfen; nicht in jedem Feature neu bei AN-01 beginnen. Nach Bestätigung wird die Aussage im bestätigten Umfang als Fakt geführt, der AN-Eintrag mit Übernahmeverweis erhalten. Quellenbelege, Ableitungen und Vorschläge bleiben unterscheidbar. Potenzielle Decision Records aktiv vorschlagen und vor neuer Anlage nach den bestehenden Regeln fragen.

Themen einer späteren Abstraktionsebene werden mit Bezug und Anlass zur Wiedervorlage festgehalten. Sie treiben den aktuellen Dialog nicht in vorzeitige technische Detailfragen. Der Analyst prüft vorhandene Konzepte auf Wiederverwendung und gemeinsame Fähigkeiten auf benötigte Ausprägungen je Ablauf.

### Fragerunden mit ausdrücklicher Fortsetzung

Der Nutzer möchte mehrere Fragen beantworten können und selbst bestimmen, wann die nächste Verarbeitung beginnt. Eine Runde darf mit unvollständigen Antworten fortgesetzt werden. Deshalb trennen wir Antwortsammlung und Fortsetzungsauftrag; der genaue technische Trigger ist noch nicht eingerichtet.

Der Analyst stellt eine überschaubare Gruppe zusammenhängender, einzeln referenzierbarer Fragen auf derselben Betrachtungsebene. Der RE antwortet im eigenen Tempo. Ein Antwortkommentar, die vermeintlich letzte Antwort oder ein erledigter Thread startet nicht von allein die nächste Runde. Das Feature bleibt in `RE-Analyse`.

Vorgeschlagener expliziter Auftrag im Issue:

> Factory: weiter

Optional ergänzt der RE etwa, welche Fragen bewusst offenbleiben. Auch ohne diesen Zusatz bleiben nicht beantwortete Fragen offen. Der Analyst verarbeitet nach dem Auftrag die vorliegenden Antworten, benennt den berücksichtigten Stand, aktualisiert Entwurf und Modelle und zeigt gemäß Arbeitsoption eine gemeinsame Gesamtschau. Anschließend stellt er bei Bedarf die nächste fokussierte Fragerunde. Später eingehende Antworten werden bei der nächsten Fortsetzung berücksichtigt.

„Weiter“ bestätigt keine fehlenden Antworten, verwirft keine Questions und beauftragt weder Requirements Designer noch Umsetzung. Unabhängige Ausarbeitung geht voran; nur tatsächlich von einer fehlenden Antwort abhängige Teile bleiben zurückgestellt. Vorschläge oder begründete Annahmen bleiben deutlich gekennzeichnet und erhalten bei Übernahme in den Entwurf die vorgesehenen AN-IDs.

```mermaid
flowchart LR
  A["Analyst: fokussierte Fragerunde"] --> B["REs: Antworten sammeln"]
  B --> C["RE: ausdrücklich weiter"]
  C --> D["Analyst: Antworten verarbeiten und Gesamtschau"]
  D -->|Bei weiterem Klärungsbedarf| A
```

Visualisierungsprüfung: Die Darstellung trennt die Sammlung menschlicher Antworten vom Start der Verarbeitung. Der Fortsetzungsauftrag kann künftig technisch automatisch ausgeführt werden, ohne auf jeden Einzelkommentar zu reagieren. `Factory: weiter` ist ein Vorschlag für die Bediensprache, kein bereits unterstützter GitLab-Befehl. Bis zur Einrichtung wird die Analysten-Session mit dem Issue-Verweis ausdrücklich zur Verarbeitung beauftragt.

### Vorschlag: Questions in GitLab führen

Der Nutzer möchte offene fachliche Fragen im gemeinsamen GitLab-Arbeitsraum sehen. Die folgende Aufteilung ist ein Vorschlag zur gemeinsamen Festlegung; sie richtet noch keine zusätzlichen Issues oder Labels ein.

| Klärung | Vorgeschlagener Ort |
| --- | --- |
| Frage zum betrachteten Feature | Referenzierbarer Kommentar-Thread und offener Punkt im Feature-Issue, auch bei längerer Klärung oder anderen Zuständigen. |
| Frage zu einem später beschriebenen PBI | Im jeweiligen PBI-Arbeits-Issue, soweit dieses bereits geführt wird; andernfalls im zugehörigen Featurekontext. |
| Übergreifende Projektfrage | Eigenes normales Issue mit Label `RE-Frage` und Verweisen auf die betroffenen Arbeitsobjekte. |
| Bestätigte fachliche Folge | In den aktuellen Featureentwurf und betroffene Modelle, Regeln beziehungsweise spätere PBIs übernehmen; auf die beantwortete Question verweisen. |

Der Vorschlag ist nach [FB-025](feedback/methodik/FB-025-bewertung.md) auf die fachliche Ebene ausgerichtet: Eine längere Wartezeit oder andere Zuständigkeit allein löst keine Detailfrage aus ihrem Gesprächszusammenhang. Diese engere Ausgestaltung bleibt zur gemeinsamen Festlegung vorgeschlagen.

Die Beschreibung einer nachverfolgten Frage benennt knapp eine entscheidbare Unklarheit, ihren Anlass und die betroffenen Features beziehungsweise Auswirkungen. Der Analyst erarbeitet den Inhalt aus dem vorhandenen Kontext; der RE erhält kein zusätzliches umfangreiches Formular. Zuständigkeit wird sichtbar zugeordnet. Vor Anlage nach bestehenden Fragen suchen, damit derselbe Klärungsbedarf nicht mehrfach verfolgt wird.

GitLab führt bei dieser Variante Frage, Dialog, Antwort und Bearbeitungsstatus. Ein vorhandenes Markdown-Register kann als verlinkter Index oder ausdrücklich datierte Ableitung weiterbestehen; Antworten und Status werden nicht unabhängig an zwei Stellen gepflegt. Vorhandene Q-IDs bleiben bei einer Übernahme referenzierbar. Der Umzug eines bestehenden Registers benötigt einen ausdrücklichen Auftrag; neue Ablageregeln überschreiben keinen Produktbestand automatisch.

Eine Antwort allein schließt die Question noch nicht: Zuerst Antwort und Geltungsbereich festhalten, ihre Auswirkungen prüfen und den geklärten Stand an den betroffenen führenden Stellen einarbeiten. Danach den Thread als erledigt behandeln beziehungsweise das Frage-Issue mit Ergebnisverweis schließen. Wesentliche Entscheidungen werden weiterhin als DR-Kandidaten vorgeschlagen. Offene Questions blockieren nur tatsächlich abhängige Arbeit.

Wird ein irrtümlich getrenntes Frage-Issue in seinen richtigen Feature-/PBI-Kontext zurückgeführt, kann es mit Weiterführungsverweis geschlossen werden. Die Frage bleibt dort offen; das Schließen wegen Rückführung bedeutet keine fachliche Beantwortung.

`RE-Frage` wäre ein Typ-Label für Frage-Issues und keine weitere Featurephase. Die normale Open-/Closed-Führung genügt zunächst; zusätzliche Statuskataloge sind nicht vorgeschlagen. Ein Frage-Issue erhält nicht automatisch einen neuen Feature-Analyseauftrag. Das Label ist nicht Teil des Phasenkatalogs; eine Aufnahme in Einrichtung und späteres Routing setzt die Übernahme dieses Vorschlags voraus.

Die Tabelle stellt Ort und Beziehung der Klärungen ausreichend dar; eine zusätzliche Grafik bringt für diese einfache Zuordnung keinen weiteren Nutzen.

## 3. Featureumfang zur Sichtung vorlegen

Der Analyst schlägt die Sichtung vor, wenn der konkrete Umfang nachvollziehbar beschrieben ist. Die folgende Checkliste ist eine Arbeitsstütze für diesen Vorgang, keine neue allgemeine Definition of Ready und kein bereits abgestimmtes Ersatzmodell zum [fachlichen Gesamtbild](fachliches-gesamtbild.md).

| Prüfaspekt | Was der Entwurf erkennen lässt |
| --- | --- |
| Ziel und Nutzen | Für wen soll welche fachliche Fähigkeit welches Ergebnis ermöglichen? |
| Umfang | Was gehört dazu, was liegt außerhalb, was ist bewusst zurückgestellt? |
| Zusammenhang | Bezug zum Gesamtziel, Systemgrenzen, Nachbarfähigkeiten und relevante Vorleistungen. |
| Ablauf | Auslöser, Ausgangslage, Rollen, Übergaben und fachlicher Abschluss; umfangsrelevante Varianten und Ausnahmen. |
| Modelle und Darstellung | Betroffene Begriffe, Objekte und Zustände sind mit den führenden Modellen vereinbar. Hilfreiche Visualisierungen sind aktuell. |
| Regeln und Qualität | Tragende fachliche Bedingungen und umfangsrelevante Qualitätsanforderungen sind erkennbar. |
| Offene Grundlagen | Annahmen, Fragen und Konflikte sind sichtbar; ihr Einfluss auf Umfang und Ergebnis ist bewertet. |

Eine Frage, die Zugehörigkeit, Ergebnis oder tragende Bedingungen des Features verändern kann, verhindert eine vorbehaltlose Umfangsbestätigung. Unabhängige Klärung geht weiter. Bewusst spätere Details dürfen offenbleiben, wenn ihr Einfluss auf die bestätigte Grenze nachvollziehbar eingegrenzt ist. Falls das nicht gelingt, ist der Umfang weiter zu klären oder zu verkleinern.

## 4. Umfang bestätigen

Für die vorausgehende Konzeptarbeit gilt die [Rollengrenze zwischen Analyst und Requirements Designer](requirement-factory.md#konzeptarbeit-und-einzelner-designerauftrag): Konzept und Modelle mit dem RE abgleichen, keine PBI-/AK-Ausarbeitung durch den Analysten. Nach dem Abgleich gezielt um den Requirements-Design-Auftrag für genau den benannten Konzeptstand bitten. Eine Beauftragung gilt weder für sämtliche Konzepte im Feature noch für spätere Konzepte. Bei mehreren Konzepten im selben Feature ersetzen dessen Phasenlabels nicht die einzelnen Auftragsbezüge; parallele Arbeit bleibt über Konzeptreferenzen und konkrete Läufe nachvollziehbar.

Der RE bestätigt ausdrücklich den beschriebenen Umfang; erforderliche fachliche Entscheidungen bleiben beim PO. Der Analyst hält Verfasser, Datum und den konkreten Stand fest. Für eine reproduzierbare Bestätigung wird eine Fassung der Beschreibung im Bestätigungskommentar oder einer versionierten Datei gesichert und verlinkt; Datum oder Label allein sind kein Inhaltsnachweis.

**Umfang bestätigt** bedeutet: Die fachliche Grenze des Features ist für den benannten Stand gemeinsam verstanden. Es bedeutet weder vollständige PBI-Beschreibung noch Implementierungsreife, Beauftragung des Requirements Designers oder Junior-Start.

Das Issue bleibt bei der Umfangsbestätigung offen, solange es den weiterführenden Featureauftrag trägt. Schließen wird nicht als Umsetzung oder Abnahme interpretiert. Ein zurückgezogener oder doppelter Auftrag kann mit Begründung und gegebenenfalls Zielverweis geschlossen werden; eine Wiederaufnahme berücksichtigt den vorhandenen Verlauf.

Eine spätere umfangsrelevante Änderung wird mit ihren Auswirkungen sichtbar gemacht und erneut zur Bestätigung vorgelegt. Unbetroffene Festlegungen bleiben erhalten. Redaktionelle Korrekturen erfordern keine erneute Umfangsentscheidung.

### UI-Design gesondert beauftragen

Für einen abgeglichenen Konzeptstand kann der RE einen eigenen UI-Design-Auftrag erteilen, auch vor der vollständigen PBI-Ausarbeitung. Der Requirements-Design-Auftrag umfasst ihn nicht. Eingaben liegen in `ui-design/vorlagen/`, Ergebnisse getrennt je Konzept in `ui-design/entwuerfe/`. Es gelten [Rollen, Auftragsgrenzen und Rückmeldungen](ui-designer.md). Der Analyst kann weitere Konzepte klären. UI-Rückmeldungen ändern keine Fachvorgaben automatisch und starten keine weiteren Worker. Die vorhandenen Phasenlabels bleiben erhalten; ein paralleler UI-Auftrag wird mit eigener Rolle in der Timeline geführt und überschreibt die führende Issuephase nicht unkoordiniert.

## Labels und Zuständigkeit

Normale Projektlabels genügen; lizenzabhängige Labelgruppen werden nicht vorausgesetzt. Für die Phase gilt genau ein Label, das vorherige wird beim Wechsel entfernt. Ein passendes Issue-Board kann diese Phasen als Spalten darstellen. Die Einrichtung erfolgt separat; das Template führt keine Quick Actions aus.

| Label | Bedeutung | Wer setzt den Übergang? |
| --- | --- | --- |
| `RE-Eingang` | Featureidee aufgenommen | RE bei Anlage |
| `RE-Analyse` | Analyst und RE klären den fachlichen Umfang | Analyst beim tatsächlichen Beginn eines beauftragten Laufs oder nach begründeter Rückgabe in die Klärung |
| `RE-Umfang-zur-Sichtung` | Zusammenhängender Entwurf zur Umfangsprüfung vorgelegt | Analyst |
| `RE-Umfang-bestaetigt` | RE hat den referenzierten Umfang bestätigt | RE; Analyst dokumentiert die Bestätigung |
| `RE-Design` | Feature nach ausdrücklichem Auftrag an den Requirements Designer übergeben | Führende Session bei tatsächlicher Übergabe; Umfangsbestätigung allein genügt nicht |
| `RE-QS` | Integrator führt die Konsistenzprüfung durch | Führende Session bei Beginn der beauftragten Prüfung |

RE-QS bezeichnet ausdrücklich die Prüfung durch den Integrator, keine allgemeine Koordination und keine bestandene QS oder Freigabe. Die Issuephase beschreibt die führende Bearbeitungsverantwortung. Parallele Unteraufträge verändern sie nicht unkoordiniert; deren Aktivität bleibt in der Timeline sichtbar. Eine Rückgabe zur Korrektur wechselt bei entsprechender Übergabe zurück zu RE-Design, fachlicher Klärungsbedarf bei beauftragter Wiederaufnahme zu RE-Analyse. Ein Befund allein startet weder einen weiteren Worker noch eine Fragerunde.

Die zuständige Session setzt beim Wechsel genau eines dieser sechs Phasenlabels und entfernt die anderen RE-Phasenlabels. Andere fachliche oder organisatorische Labels bleiben erhalten. Der Bothelfer unterstützt dafür `phase <iid> <Phase> --expected-updated-at <gelesener-stand>`. Vorher aktuellen Issue-Stand lesen; der Clientvergleich ist keine atomare GitLab-Sperre. Historische Umfangsbestätigungen bleiben mit ihrem konkreten Stand dokumentiert, auch wenn das aktive Label später RE-Design oder RE-QS lautet.

Ein Labelwechsel dokumentiert den Auftrag beziehungsweise Zustand. Bei aktivierter [Label-Automatisierung](label-automatisierung.md) startet ein nach Aktivierung neu menschlich gesetztes RE-Eingang einmalig den initialen Analystenauftrag. Weitere Labelwechsel pflegt der Analyst nach belegtem Stand. Ohne aktivierten Dispatcher wird weiterhin ausdrücklich in einer Session beauftragt. Antworten und spätere Fragerunden starten dadurch nicht automatisch; der RE-Fortsetzungsauftrag bleibt erforderlich. Ausnahme ist der GitHub-Actions-Weg: Dort startet eine menschliche Antwort mit Fragen-ID die nächste Runde (siehe Label-Automatisierung). Zugriffe und Rückschreiben erfolgen nur im autorisierten Umfang.

```mermaid
flowchart TD
  E["RE: Feature-Issue anlegen"] --> A["RE und Analyst: Umfang entwickeln"]
  A --> S["Analyst: Gesamtentwurf zur Sichtung"]
  S -->|Klärungsbedarf| A
  S --> B["RE: Umfang am konkreten Stand bestätigen"]
  B -->|Umfang ändert sich| A
  B -.->|Requirements Designer ausdrücklich beauftragen| D["Requirements Designer: RE-Design"]
  D -.->|Prüfung beauftragt und begonnen| Q["Integrator: RE-QS"]
  Q -->|Koordinierte Rückgabe zur Korrektur| D
  Q -->|Fachliche Klärung beauftragt| A
```

Visualisierungsprüfung: Der Ablauf zeigt die Phasenübergänge und die ausdrücklich beauftragten Übergaben zur Ausarbeitung und Konsistenzprüfung. Rückgaben verändern die führende Bearbeitungsphase; sie sind keine PBI-Abhängigkeiten oder automatische Workerstarts.

## Zusammenarbeit und Benachrichtigung

REs abonnieren die bearbeiteten Issues. Gezielte Erwähnungen dienen konkreten Fragen oder Sichtungsaufträgen. Der Analyst hält Rückfragen im Issue; wichtige Entscheidungen werden nicht nur in einer persönlichen E-Mail oder einem privaten Chat abgelegt. GitLab-Zustellung hängt von Abonnement, persönlichen Einstellungen und dem Mailbetrieb der Instanz ab; im ersten Versuch mit beiden RE-Zugängen prüfen. Siehe [GitLab-Benachrichtigungen](https://docs.gitlab.com/user/profile/notifications/).

Die tatsächlichen Projekt- und geerbten Gruppenrechte müssen den RE-Dialog schützen. Labels und der Vertraulichkeitsmarker allein bilden keine RE-Gruppengrenze. Auch verlinkte Modelle und Worker-Ausgaben bleiben im passenden Zugriffskreis. Die Vorlage konfiguriert keine Berechtigungen.

## Später: PBIs und Veröffentlichung

Erst nach ausdrücklichem Auftrag arbeitet der Requirements Designer PBIs und AK aus. Ein möglicher späterer GitLab-Task kann ein **PBI als Werkzeugobjekt** abbilden. Er wäre damit begrifflich kein Implementierungs-Task des Azure-Modells. Diese Zuordnung bleibt offen; jetzt werden weder Child Items noch PBI-Templates angelegt. GitLab unterstützt Tasks unter Issues; die konkrete Oberfläche hängt vom installierten Stand ab. Siehe [GitLab Tasks](https://docs.gitlab.com/user/tasks/).

Der Integrator meldet formale oder aus bestätigten Regeln lösbare Befunde direkt an den Requirements Designer; fachlichen Entscheidungsbedarf an den Analysten und gegebenenfalls den RE. Der bestehende [Junior-Review](junior-review.md) startet erst bei einem durch den RE vollständig definiert benannten Feature mit PBIs und AK; sein begrenzter Input und sein fehlendes Memory bleiben unverändert.

Nur freigegebene Ergebnisse werden später nach DevOps veröffentlicht. Interne Kommentare werden nicht mitkopiert. Veröffentlichung und Übernahme späterer Änderungen benötigen einen eigenen nachvollziehbaren Auftrag; eine Synchronisation ist nicht eingerichtet.

## Installation und erste Erprobung

1. In der Fachprojekt-Session „Initialisiere die Factory“ beauftragen. Der verfügbare [Initialisierungsskill](.agents/skills/initialize-factory/SKILL.md) übernimmt Vorlage, `factory.md`, AGENTS-Einstieg und die sechs Phasenlabels sowie den Einrichtungs-MR. Wiederholte Aufrufe ergänzen nur Fehlendes. Details und Zugriffsgrenzen stehen in der [Projektstartanleitung](factory-start.md).
2. Die Session prüft die tatsächliche Aktivierung auf dem Default-Branch; GitLab liest Beschreibungsvorlagen von dort. Siehe [GitLab-Beschreibungsvorlagen](https://docs.gitlab.com/user/project/description_templates/). Pflichtfreigaben, fehlende Rechte oder unklare RE-Sichtbarkeit werden konkret gemeldet und nicht umgangen.
3. Danach ein Feature-Issue mit der Vorlage öffnen, beide RE-Zugänge und Benachrichtigungen prüfen und den Analysten zur Umfangsklärung beauftragen. Erfolg ist ein verständlicher, abgegrenzter Featureumfang; keine Zahl von Kommentaren oder automatisch erzeugten PBIs.

Die Rollen- und Ablageentscheidung ist ein Kandidat für einen Decision Record. Ein neuer Record wird erst nach Zustimmung angelegt. Das vorliegende Verfahren dokumentiert den beauftragten Arbeitsentwurf.
