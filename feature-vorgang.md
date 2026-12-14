# Feature im GitLab-Issue definieren

Stand: 14. Dezember 2026. **Vorgangsdefinition zur Erprobung.** Festgelegt sind GitLab als interner Arbeitsraum, zunächst ein Issue pro Feature und der Vorrang der fachlichen Umfangsklärung. Die folgenden Labels und Bedienkonventionen sind dafür ausgearbeitet; sie sind noch nicht im Projekt eingerichtet. Die [Requirement Factory](requirement-factory.md) beschreibt die beteiligten Rollen.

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
4. Nach einer Antwort arbeitet der Analyst den geklärten Stand in die Beschreibung und betroffene Modelle ein. Er nutzt vorhandene Antworten zuerst und markiert verbleibende Punkte. Ein Thread wird erst nach Übernahme seines Ergebnisses als erledigt behandelt; seine Erledigung ist keine Freigabe des Features.
5. Er zeigt standardmäßig eine zusammenhängende Gesamtschau mit weiterhin geltendem Kern, Änderungen, offenen Punkten und möglichen Widersprüchen. Die bestehende Option `Gesamtschau: ein/aus` gilt auch hier. Die Beschreibung wird unabhängig davon gepflegt.

Annahmen erhalten arbeitsbereichsweit stabile AN-IDs mit sichtbarem Status, Inhalt, Geltungsbereich und Auswirkungen. Nummern vor Vergabe prüfen; nicht in jedem Feature neu bei AN-01 beginnen. Nach Bestätigung wird die Aussage im bestätigten Umfang als Fakt geführt, der AN-Eintrag mit Übernahmeverweis erhalten. Quellenbelege, Ableitungen und Vorschläge bleiben unterscheidbar. Potenzielle Decision Records aktiv vorschlagen und vor neuer Anlage nach den bestehenden Regeln fragen.

Themen einer späteren Abstraktionsebene werden mit Bezug und Anlass zur Wiedervorlage festgehalten. Sie treiben den aktuellen Dialog nicht in vorzeitige technische Detailfragen. Der Analyst prüft vorhandene Konzepte auf Wiederverwendung und gemeinsame Fähigkeiten auf benötigte Ausprägungen je Ablauf.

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

Der RE bestätigt ausdrücklich den beschriebenen Umfang; erforderliche fachliche Entscheidungen bleiben beim PO. Der Analyst hält Verfasser, Datum und den konkreten Stand fest. Für eine reproduzierbare Bestätigung wird eine Fassung der Beschreibung im Bestätigungskommentar oder einer versionierten Datei gesichert und verlinkt; Datum oder Label allein sind kein Inhaltsnachweis.

**Umfang bestätigt** bedeutet: Die fachliche Grenze des Features ist für den benannten Stand gemeinsam verstanden. Es bedeutet weder vollständige PBI-Beschreibung noch Implementierungsreife, Designer-Beauftragung oder Junior-Start.

Das Issue bleibt bei der Umfangsbestätigung offen, solange es den weiterführenden Featureauftrag trägt. Schließen wird nicht als Umsetzung oder Abnahme interpretiert. Ein zurückgezogener oder doppelter Auftrag kann mit Begründung und gegebenenfalls Zielverweis geschlossen werden; eine Wiederaufnahme berücksichtigt den vorhandenen Verlauf.

Eine spätere umfangsrelevante Änderung wird mit ihren Auswirkungen sichtbar gemacht und erneut zur Bestätigung vorgelegt. Unbetroffene Festlegungen bleiben erhalten. Redaktionelle Korrekturen erfordern keine erneute Umfangsentscheidung.

## Labels und Zuständigkeit

Normale Projektlabels genügen; lizenzabhängige Labelgruppen werden nicht vorausgesetzt. Für die Phase gilt genau ein Label, das vorherige wird beim Wechsel entfernt. Ein passendes Issue-Board kann diese Phasen als Spalten darstellen. Die Einrichtung erfolgt separat; das Template führt keine Quick Actions aus.

| Label | Bedeutung | Wer setzt den Übergang? |
| --- | --- | --- |
| `RE-Eingang` | Featureidee aufgenommen | RE bei Anlage |
| `RE-Analyse` | Analyst und RE klären den fachlichen Umfang | RE mit Analyseauftrag; Analyst nach begründeter Rückgabe in die Klärung |
| `RE-Umfang-zur-Sichtung` | Zusammenhängender Entwurf zur Umfangsprüfung vorgelegt | Analyst |
| `RE-Umfang-bestaetigt` | RE hat den referenzierten Umfang bestätigt | RE; Analyst dokumentiert die Bestätigung |

Ein Labelwechsel dokumentiert den Auftrag beziehungsweise Zustand. Er startet ohne separate technische Anbindung keinen Worker. Im ersten Versuch wird der Analyst ausdrücklich in einer Session beauftragt und erhält den Issue-Verweis. Zugriffe und Rückschreiben erfolgen nur im autorisierten Umfang. Es wird nicht behauptet, dass bereits ein Bot oder eine Kommentarautomatik läuft.

```mermaid
flowchart TD
  E["RE: Feature-Issue anlegen"] --> A["RE und Analyst: Umfang entwickeln"]
  A --> S["Analyst: Gesamtentwurf zur Sichtung"]
  S -->|Klärungsbedarf| A
  S --> B["RE: Umfang am konkreten Stand bestätigen"]
  B -->|Umfang ändert sich| A
  B -.-> D["Später: Designer ausdrücklich beauftragen"]
```

Visualisierungsprüfung: Der Ablauf zeigt den aktuellen Gegenstand und die Grenze zur späteren PBI-Ausarbeitung. Er beschreibt keine PBI-Abhängigkeiten.

## Zusammenarbeit und Benachrichtigung

REs abonnieren die bearbeiteten Issues. Gezielte Erwähnungen dienen konkreten Fragen oder Sichtungsaufträgen. Der Analyst hält Rückfragen im Issue; wichtige Entscheidungen werden nicht nur in einer persönlichen E-Mail oder einem privaten Chat abgelegt. GitLab-Zustellung hängt von Abonnement, persönlichen Einstellungen und dem Mailbetrieb der Instanz ab; im ersten Versuch mit beiden RE-Zugängen prüfen. Siehe [GitLab-Benachrichtigungen](https://docs.gitlab.com/user/profile/notifications/).

Die tatsächlichen Projekt- und geerbten Gruppenrechte müssen den RE-Dialog schützen. Labels und der Vertraulichkeitsmarker allein bilden keine RE-Gruppengrenze. Auch verlinkte Modelle und Worker-Ausgaben bleiben im passenden Zugriffskreis. Die Vorlage konfiguriert keine Berechtigungen.

## Später: PBIs und Veröffentlichung

Erst nach ausdrücklichem Auftrag arbeitet der Designer PBIs und AK aus. Ein möglicher späterer GitLab-Task kann ein **PBI als Werkzeugobjekt** abbilden. Er wäre damit begrifflich kein Implementierungs-Task des Azure-Modells. Diese Zuordnung bleibt offen; jetzt werden weder Child Items noch PBI-Templates angelegt. GitLab unterstützt Tasks unter Issues; die konkrete Oberfläche hängt vom installierten Stand ab. Siehe [GitLab Tasks](https://docs.gitlab.com/user/tasks/).

Der Integrator meldet formale oder aus bestätigten Regeln lösbare Befunde direkt an den Designer; fachlichen Entscheidungsbedarf an den Analysten und gegebenenfalls den RE. Der bestehende [Junior-Review](junior-review.md) startet erst bei einem durch den RE vollständig definiert benannten Feature mit PBIs und AK; sein begrenzter Input und sein fehlendes Memory bleiben unverändert.

Nur freigegebene Ergebnisse werden später nach DevOps veröffentlicht. Interne Kommentare werden nicht mitkopiert. Veröffentlichung und Übernahme späterer Änderungen benötigen einen eigenen nachvollziehbaren Auftrag; eine Synchronisation ist nicht eingerichtet.

## Installation und erste Erprobung

1. In der Fachprojekt-Session „Initialisiere die Factory“ beauftragen. Der verfügbare [Initialisierungsskill](.agents/skills/initialize-factory/SKILL.md) übernimmt Vorlage, `factory.md`, AGENTS-Einstieg und die vier Labels sowie den Einrichtungs-MR. Wiederholte Aufrufe ergänzen nur Fehlendes. Details und Zugriffsgrenzen stehen in der [Projektstartanleitung](factory-start.md).
2. Die Session prüft die tatsächliche Aktivierung auf dem Default-Branch; GitLab liest Beschreibungsvorlagen von dort. Siehe [GitLab-Beschreibungsvorlagen](https://docs.gitlab.com/user/project/description_templates/). Pflichtfreigaben, fehlende Rechte oder unklare RE-Sichtbarkeit werden konkret gemeldet und nicht umgangen.
3. Danach ein Feature-Issue mit der Vorlage öffnen, beide RE-Zugänge und Benachrichtigungen prüfen und den Analysten zur Umfangsklärung beauftragen. Erfolg ist ein verständlicher, abgegrenzter Featureumfang; keine Zahl von Kommentaren oder automatisch erzeugten PBIs.

Die Rollen- und Ablageentscheidung ist ein Kandidat für einen Decision Record. Ein neuer Record wird erst nach Zustimmung angelegt. Das vorliegende Verfahren dokumentiert den beauftragten Arbeitsentwurf.
