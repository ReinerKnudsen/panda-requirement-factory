# Requirement Factory

Stand: 15. Dezember 2026. „Requirement Factory“ ist die vom Nutzer gewählte Bezeichnung für den Assistenten. Die interne Zusammenarbeit erfolgt über GitLab-Issues. **Wir beginnen mit genau einem Issue pro Feature und definieren zuerst dessen fachlichen Umfang und Inhalt.** Die konkrete Automatisierung und spätere PBI-Abbildung sind noch nicht eingerichtet.

## Einstieg

- [Feature-Issue-Template](.gitlab/issue_templates/Feature.md): Einstieg und fortgeschriebener fachlicher Entwurf.
- [Vorgangsdefinition](feature-vorgang.md): Dialog, Umfangsprüfung, Bestätigung, Labels und spätere Übergabe.
- [Fachprojekt starten](factory-start.md): automatische Einrichtung mit „Initialisiere die Factory“, Projektanbindung und erster Analystenauftrag.
- [Factory aktualisieren](factory-start.md#bestehende-anbindung-aktualisieren): eigener Auftrag für Versionswechsel und Vorlagenmigration.
- [Linear als Feature-Quelle](linear-anbindung.md): eigene Projekte können Features und Diskussion statt in GitLab in Linear führen.

DevOps erhält später ausschließlich freigegebene Ergebnisse. Eine DevOps-Auftragssteuerung oder Webhook-Lösung ist kein Bestandteil dieses Arbeitsmodells.

## Factory, Fachprojekt und Ausführung auseinanderhalten

**Aktueller Stand:** Dieses Repository enthält die allgemeine Methode, Rollenbeschreibungen, Skills, Vorlage und Vorgangsdefinition. Es ist noch kein eigenständiger laufender Factory-Dienst. Ein Issue beauftragt ohne technischen Startweg keinen Worker. Die Einrichtung der Projektanbindung wird dagegen durch den verfügbaren `initialize-factory`-Skill mit einem ausdrücklichen Auftrag automatisiert. Bestätigt ist die Trennung von Factory-Definition, Fachprojekt und projektgebundener Ausführung. Die konkrete technische Laufumgebung bleibt offen.

**Bestätigter Zuschnitt:** Die Factory definiert projektunabhängig, wie gearbeitet wird. Das Fachprojekt führt, woran gearbeitet wird: Feature-Issues, Fachwissen, Modelle, Fragen, Annahmen und Produktentscheidungen. Ein konkreter Analystenlauf verbindet die benannte Methodenversion mit dem ausdrücklich beauftragten Projektkontext. Die Rolle ist wiederverwendbar, ihr fachlicher Arbeitskontext bleibt projektgebunden.

| Ebene | Inhalt |
| --- | --- |
| Factory-Definition | Allgemeine Rollen, Vorgehensregeln, Vorlagen und Skills, zentral versioniert. |
| Fachprojekt | Eigene Issues, führende Fachunterlagen, Zuständigkeiten und erlaubte Arbeitsaufträge; Verweis auf die verwendete Factory-Version. |
| Laufumgebung | Startet einen konkreten Worker mit Rolle, Projekt, Auftrag, Eingabestand und begrenzten Zugriffsrechten. Zunächst ausdrücklich manuell, später gegebenenfalls automatisiert. |

Das Fachprojekt benötigt nur die verwendete Vorlage und einen kleinen Einstieg mit Methodenversion, führenden Fundstellen und Zuständigkeiten. Es muss weder sämtliche Rollendefinitionen duplizieren noch die technische Verteilung der Worker selbst implementieren. Labels und Übergaberegeln bleiben für die REs sichtbar. Der konkrete Analyst arbeitet im Issue und greift im erlaubten Umfang auf Projektgrundlagen zu; das Projekt kommuniziert nicht mit einem gemeinsamen fachlichen Gedächtnis aller Projekte.

```mermaid
flowchart LR
  F["Factory: Methode und Rollendefinition"] -->|Versionierter Arbeitsrahmen| R["Projektgebundener Analystenlauf"]
  P["Fachprojekt: Feature-Issue und Fachmodelle"] -->|Auftrag und erlaubter Kontext| R
  R -->|Dialog und Entwurf| P
```

Visualisierungsprüfung: Die Darstellung trennt die Herkunft der Arbeitsregeln von der Herkunft des Fachwissens. Sie legt keinen zentralen Server fest.

Ein eigenständiger gemeinsamer Factory-Dienst wäre eine mögliche spätere Laufumgebung, keine Voraussetzung dieses Zuschnitts. Bei mehreren Projekten bleiben Aufträge, Zugriffe und fachliche Arbeitsstände getrennt. Das Methodenrepository übernimmt nur verallgemeinerbare Methodenrückmeldungen. Für den Junior gilt weiterhin die strengere Regel: ausschließlich das erlaubte Feature-/PBI-/AK-Paket, kein weiteres Projektwissen oder Memory.

## Rollen und Zusammenarbeit

| Rolle | Verantwortung | Rückgabe und Grenze |
| --- | --- | --- |
| Analyst | Mit REs Ziele und Fachkonzepte entwickeln, Lücken und Widersprüche erkennen, Lösungswege hinterfragen und Alternativen anbieten; Modelle und Konzept fortschreiben. | Im Konzeptauftrag keine PBIs oder AK erstellen beziehungsweise überarbeiten. Nach Konzeptabgleich gezielt um einen abgegrenzten Requirements-Design-Auftrag bitten. Fachliche Konflikte und Prioritäten gehen an den benannten PO. |
| Requirements Designer | Für den ausdrücklich beauftragten Konzeptstand fachlich geschnittene PBIs, prüfbare AK, möglichst Testfälle und konkrete Abhängigkeiten entwickeln. | Änderungsentwurf innerhalb dieses Auftrags. Keine Dauererlaubnis für weitere Konzepte oder spätere Erweiterungen. Neue Verpflichtungen bleiben Vorschläge; ungeklärte Fachlichkeit geht an den Analysten zurück. |
| UI-Designer | Für einen ausdrücklich beauftragten Konzeptstand eine schlüssige Nutzerführung mit Informationsstruktur, Ansichten, Interaktionen und Zuständen entwickeln; vorhandene UI-Ideen kritisch nutzen. | Eigener Entwurf in `ui-design/`, keine stillschweigenden Fachentscheidungen, PBI-/AK-Änderungen oder Produktimplementierung. Gestaltungsfragen selbst lösen, Beschreibungsunklarheiten an den Requirements Designer, fachliche Entscheidungen an Analyst/RE. |
| Integrator | Konzept, PBIs, AK und UI gegen gemeinsame Grundlagen und den aktuellen Stand prüfen. | Formale und aus bestätigten Regeln eindeutig lösbare Befunde direkt an die zuständige Entwurfsrolle; fachliche Lücken oder Konflikte an den Analysten, gegebenenfalls mit RE. Keine automatische fachliche Freigabe. |

Die führende Gesprächssession übernimmt im empfohlenen Zuschnitt Analystenrolle und Koordination. Ein zusätzlicher Koordinator ist für die Erprobung nicht nötig. Aktive kreative Mitarbeit, Ebenentreue und sichtbare Annahmen gelten für alle Rollen. Spezialisierung entbindet niemanden vom Mitdenken.

Ein gemischter Befund wird bei Bedarf geteilt, damit unabhängige Korrekturen weiterlaufen können. Entscheidend ist der fachliche Entscheidungsbedarf: Auch eine kurze Änderung von „kann“ zu „muss“ kann eine neue Pflicht erzeugen und gehört dann in die Fachklärung.

```mermaid
flowchart TD
  H["RE / zuständiger PO"] <--> A["Analyst: Fachkonzept und Modelle"]
  A --> K["Konzeptstand mit RE abgleichen"]
  K -.->|RE beauftragt Requirements Design für diesen Stand| D["Requirements Designer: PBIs und AK"]
  K -.->|RE beauftragt UI-Design für diesen Stand| U["UI-Designer: Bedienkonzept und Prototyp"]
  U -->|Beschreibungsunklarheit| D
  U -->|Fachliche Entscheidung| A
  D --> I["Integrator: Konzept, Anforderungen und UI abgleichen"]
  U --> I
  I -->|PBI-/AK-Korrektur im Auftrag| D
  I -->|UI-Korrektur im Auftrag| U
  I -->|Fachliche Klärung| A
```

Visualisierungsprüfung: Beide Entwurfsrollen haben eigene Aufträge je Konzeptstand. Die Pfeile für Rückmeldungen erweitern keine Aufträge und starten keine Worker. Ein früher UI-Entwurf kann ohne fertig ausgearbeitete PBIs beauftragt werden.

## UI-Design als eigener Konzeptauftrag

Bestätigte Ergänzung vom 15. Dezember 2026: Die bisherige Rolle Designer heißt **Requirements Designer**. Der **UI-Designer** gestaltet das zusammenhängende Bedienkonzept für einen fachlichen Ablauf; PBI-Grenzen bestimmen nicht automatisch Ansichten oder Navigation. UI-Arbeit kann früh auf einem abgeglichenen Fachkonzept aufsetzen. Sie setzt keine vollständige PBI-Ausarbeitung voraus und ersetzt diese nicht.

Ein Requirements-Design-Auftrag beauftragt kein UI-Design und umgekehrt. Der RE beauftragt die jeweilige Rolle ausdrücklich für genau ein Konzept in einem referenzierbaren Stand mit benanntem Ergebnis und Schreibbereich. Konzeptbestätigung, Labels, abgelegte Vorlagen, Rückmeldungen oder frühere Aufträge erteilen keine Dauerfreigabe. Der Analyst kann parallel weitere Konzepte klären. Der bestehende Auftragsnachweis gilt entsprechend für beide Rollen.

Der UI-Designer erhält im Fachrepository das eigene Arbeitsverzeichnis `ui-design/`. Der Nutzer legt vorhandene Ideen, Screenshots, Vorlagen und Konzepte unter `ui-design/vorlagen/` ab; der UI-Designer sichtet sie im ausdrücklich beauftragten Umfang selbst. Ergebnisse werden getrennt und pro Konzept unter `ui-design/entwuerfe/<konzeptreferenz>/` geführt. Vorlagen bleiben erhalten, ihre Verbindlichkeit wird geprüft. Ein Dateieingang startet keinen Worker.

Jede interaktive UI-Vorschau ermöglicht Annotationen direkt an Komponenten mit Bezug auf die betrachtete Entwurfsfassung. Ihre Abgabe beauftragt die sofortige Bearbeitung durch den UI-Designer innerhalb dieses Konzeptauftrags; keine weitere Start- oder Fortsetzungsbestätigung. Bei laufender Bearbeitung werden zusätzliche Annotationen unmittelbar angenommen und sichtbar nacheinander bearbeitet. Fragen, Einwände und Änderungen erhalten eine passende begründete Reaktion. Neue Fachregeln, anderer Umfang und PBI-/AK-Arbeit behalten ihre bestehenden Zuständigkeiten. Eingang, Rückfragen und Ergebnis sind nachvollziehbar sichtbar. Dies ist keine automatische Beauftragung anderer Rollen oder Konzepte. Siehe [verbindlicher Annotationsweg](ui-designer.md#verbindliche-annotationen-in-interaktiven-ui-vorschauen).

[UI-Designer: Arbeitsauftrag, Rückmeldungen und Ablage](ui-designer.md) konkretisiert die Rolle. Die [Auftragsvorlage](templates/ui-design-auftrag.md) ist eine Formulierungshilfe, kein Pflichtformular für den RE. Die Initialisierung beziehungsweise ein ausdrücklich beauftragtes Update richtet die Ablage aus den versionierten Vorlagen ein; vorhandene Projektinhalte werden erhalten. Die Definition und die Ablage allein starten keinen UI-Designer.

<a id="konzeptarbeit-und-einzelner-designerauftrag"></a>

## Konzeptarbeit und einzelner Requirements-Design-Auftrag

Bestätigte Präzisierung vom 15. Dezember 2026: Bei einem Fachkonzeptauftrag bleibt der Analyst im Analysemodus. Er entwickelt mit dem RE das fachliche Zielbild, Begriffe, Objekte, Regeln, Abläufe, Varianten, Systemgrenzen, Annahmen und offene Fragen. Konkrete fachliche Regeln und Beispiele dürfen präzise und prüfbar sein; sie werden im Konzept geführt. Der Analyst erstellt oder überarbeitet dabei keine PBIs, PBI-Zuschnitte oder Akzeptanzkriterien, auch nicht als vorläufigen Anhang oder unter anderer Bezeichnung. Er übernimmt die Requirements-Design-Arbeit nicht selbst. Vorhandene PBIs und AK darf er zum Kontext- und Widerspruchsabgleich lesen; nötige Änderungen merkt er als Konzeptfolgen vor.

Hält der Analyst das Konzept auf der vereinbarten Ebene für schlüssig, legt er dem RE den zusammenhängenden Stand mit Umfang, Grenzen und relevanten offenen Restpunkten zum Abgleich vor. Der Abgleich und die Beauftragung des Requirements Designers sind getrennte Entscheidungen. Eine Konzeptbestätigung, ein allgemeines „weiter“, ein Phasenlabel oder ein früherer Requirements-Design-Auftrag erteilt keine neue Designbeauftragung. Mehrere Entscheidungsfragen werden nicht so gebündelt, dass ein einzelnes „ja“ nachträglich als Zustimmung zu beidem ausgelegt wird.

Nach dem Konzeptabgleich fragt der Analyst konkret, beispielsweise:

> Darf ich den Requirements Designer beauftragen, genau das Fachkonzept im gerade abgeglichenen Stand <Referenz> innerhalb des benannten Umfangs in PBIs und Akzeptanzkriterien zu überführen?

Der Assistent formuliert die Frage mit der tatsächlichen Konzeptreferenz und Grenze. Eine darauf bezogene eindeutige Zustimmung beauftragt diesen einen Auftrag. Liegt bereits ein ausdrücklicher konkreter Requirements-Design-Auftrag vor, wird dessen Freigabe nicht erneut erfragt. Eine bloße Rückgabe zur weiteren Analyse bleibt Analysearbeit.

Der Auftragsnachweis hält knapp fest, welches Konzept in welchem reproduzierbaren Stand ausgearbeitet werden soll, welchen Ergebnisumfang der Requirements Designer liefern darf und wo der ausdrückliche Auftrag belegt ist. Vorhandene Issue-Kommentare, Abschnitte oder versionierte Konzeptdateien genügen; kein zusätzlicher Pflichtfragebogen, keine neue allgemeine ID-Kategorie und keine pauschale Umstellung der Ablage. Ein Feature kann mehrere Konzepte enthalten: Die Beauftragung eines Konzepts umfasst nicht automatisch das gesamte Feature oder dessen weitere Konzepte.

Der Analyst kann währenddessen weitere Konzepte mit dem RE klären. Diese Arbeit bleibt Analyse; eine frühere Zustimmung öffnet keinen globalen Designmodus. Ein neuer Konzeptstand oder zusätzlicher Umfang wird nicht stillschweigend in den laufenden Requirements-Design-Auftrag übernommen. Relevante Änderungen am beauftragten Konzept werden gegen dessen Stand geprüft und mit dem RE im konkreten Auftrag geklärt; ein anderer Auftrag benötigt eine eigene Beauftragung. Rückfragen und Pausen innerhalb desselben unveränderten Auftrags sind keine neuen Konzepte und rechtfertigen keine routinemäßig wiederholte Freigabefrage.

Skills konkretisieren den Auftrag; sie erweitern ihn nicht. Auch ein allgemein auf PBI-Erstellung ausgerichteter Skill darf im Konzeptauftrag die Rollengrenze nicht überschreiten. Vorhandene unbestellte Entwürfe werden durch diese Regel weder nachträglich bestätigt noch automatisch gelöscht. Ihre weitere Behandlung wird im jeweiligen Arbeitsbereich nachvollziehbar geklärt.

```mermaid
flowchart TD
  A["Analyst und RE: Fachkonzept entwickeln"] --> B["Zusammenhängenden Konzeptstand abgleichen"]
  B --> C["Analyst: Requirements-Design-Auftrag für genau diesen Stand erfragen"]
  C -->|Noch kein Auftrag| A
  C -->|RE beauftragt konkret| D["Requirements Designer: PBIs und AK innerhalb dieses Auftrags"]
  D -.-> P["Analyst und RE: weiteres Konzept im Analysemodus"]
  P --> B
```

Visualisierungsprüfung: Der Ablauf trennt Konzeptabgleich und Designauftrag. Die parallele Weiterarbeit am nächsten Konzept ist keine Wiederverwendung einer früheren Erlaubnis zum Requirements Design.

## Führender Stand und Übergaben

Im Feature-Issue hält die Beschreibung den aktuellen Entwurf; Kommentare und Threads halten den Dialog. Die Eingangsvorlage fragt nur nach Idee und Nutzen. Umfang, Abläufe, Regeln und Modellbezüge erarbeitet und pflegt der Analyst schrittweise; er überträgt diese Analysearbeit nicht als auszufüllendes Formular an die REs. Übergreifende Modelle und Regeln werden an ihren führenden Fundstellen im Repository verlinkt. Die konkrete Zuordnung weiterer PBI-Artefakte wird erst bei deren Einführung festgelegt. Eine Umstellung bestehender Produktablagen wird nicht stillschweigend vorgenommen.

Eine spätere Workerübergabe benennt Ziel, Umfang, Betrachtungsebene, beauftragte Rolle, den konkreten Eingabestand und relevante Fundstellen. Dazu gehören bestätigte Grundlagen, sichtbare AN-IDs, Questions und das erwartete Ergebnis. Ein knapper Index ersetzt keine benötigten Inhalte. Fehlende Grundlagen begrenzen die Aussagekraft einer Prüfung.

Der Integrator prüft auch übergreifende Grundlagen: Ein Vergleich nur mit alten PBIs könnte eine in beiden Ständen fehlende Anforderung übersehen. Vor Übernahme von Änderungen wird der aktuelle Stand abgeglichen; zwischenzeitliche Festlegungen werden nicht überschrieben. Gemeinsame Modelle werden koordiniert fortgeschrieben. Parallelisierung unabhängiger Features bleibt eine spätere Erprobung, kein Startauftrag.

## Vorschlag: Projektanalyst und Requirements Designer parallel einsetzen

Der Nutzer möchte mit dem Projektanalysten weiterarbeiten können, während ein Requirements Designer einen beauftragten Umfang ausarbeitet. Dies ist ein gewünschtes Arbeitsziel; die folgende Aufteilung ist zur Ausgestaltung vorgeschlagen, kein bereits laufender paralleler Betrieb.

Der Projektanalyst bleibt fachlicher Gesprächspartner über die einzelne Requirements-Design-Übergabe hinaus. Ein Requirements Designer erhält einen ausdrücklich beauftragten, benannten Stand eines Features mit den relevanten Modell-, Regel- und Entscheidungsgrundlagen. Dieser Stand bleibt für den Lauf nachvollziehbar. Der Analyst kann andere Features weiterentwickeln oder neue Erkenntnisse zum selben Feature aufnehmen.

| Situation | Vorgeschlagener Umgang |
| --- | --- |
| Analyse eines anderen unabhängigen Features | Parallel weiterarbeiten; gemeinsame Begriffe und Regeln weiterhin koordiniert pflegen. |
| Neue Erkenntnis zum gerade ausgearbeiteten Feature | Als Änderung gegenüber der Requirements-Design-Grundlage sichtbar machen und Auswirkung prüfen. Neue Erkenntnisse sind nicht stillschweigend Teil des laufenden Auftrags. |
| Neue Erkenntnis ändert eine tragende Grundlage | Betroffenen Requirements-Design-Umfang gezielt anpassen oder zurückstellen; unabhängige Teile können weiterbearbeitet werden. |
| Requirements Designer liefert seinen Entwurf | Integrator prüft sowohl die beauftragte Grundlage als auch relevante Änderungen des aktuellen Projektstands vor einer Übernahme. |

Der Analyst pflegt den aktuellen Featureentwurf. Der Requirements Designer arbeitet zunächst in einer getrennten Entwurfsablage beziehungsweise einem eigenen Änderungsbranch und überschreibt die gemeinsame Featurebeschreibung nicht. Sein Auftrag benennt erlaubte Dateien und Ergebnisort. Bei einer Dateibearbeitung schützen getrennte Arbeitskopien die parallele Arbeit; eine Branchbenennung allein verhindert keine gemeinsamen Dateizugriffe.

Die vorgeschlagene Regel einer aktiven schreibenden Analysten-Session je Feature-Issue bleibt damit vereinbar: Sie sperrt nicht das gesamte Projekt und verhindert keinen getrennten Designlauf. Kommentare und Rückfragen können zusammengeführt werden, während die führenden Artefakte eindeutige Schreibzuständigkeiten behalten.

```mermaid
flowchart TD
  H["REs"] <--> A["Projektanalyst: laufender Dialog"]
  A -->|Ausdrücklich beauftragter Featurestand| D["Requirements Designer: getrennter Entwurf"]
  A -->|Weitere Features und neue Erkenntnisse| P["Aktueller Projektstand"]
  D --> I["Integrator"]
  P -->|Relevante Änderungen seit Übergabe| I
  I -->|Befunde / abgestimmte Übernahme| A
```

Visualisierungsprüfung: Die Darstellung zeigt gleichzeitig laufende Tätigkeiten und den Abgleich bei der Rückführung. Der aktuelle Projektstand wird durch eine Requirements-Design-Übergabe nicht eingefroren.

Fachlicher Featurestand und Ausführungszustand eines Requirements-Design-Auftrags sind zu unterscheiden. Die beauftragte [Workerübersicht mit Timeline](worker-uebersicht.md) zeigt registrierte Aufträge, Rückfragen und Ergebnisse über mehrere lokale Worktrees. Die bisherigen vier Analyse-/Umfangslabels werden dadurch nicht geändert. Ein laufender Auftrag wird durch die ausführende Session oder den Prozessstarter gemeldet; ein Label allein belegt keine Aktivität. Die erste lokale Umsetzung ist vorhanden, die Übernahme in Fachprojekte bleibt ein ausdrücklicher Einrichtungsschritt.

Im manuellen Betrieb können getrennte projektgebundene Sessions die Rollen übernehmen. Requirements-Design-Start, Zugangsbereitstellung, Arbeitskopien und Ergebnisübergabe müssen dafür konkret eingerichtet werden. Ein dauerhaft laufender Requirements Designer oder automatische Verteilung auf Worker wird nicht behauptet. Die ausdrückliche Beauftragung des Requirements Designers und die bestehende menschliche Entscheidungszuständigkeit bleiben erhalten.

## Gemeinsame Projektübersicht

Für die parallele Git-Arbeit gelten die [Branch- und Merge-Regeln](branch-und-merge-regeln.md). Die beauftragte [Label-Automatisierung](label-automatisierung.md) ergänzt einen lokalen Erststart des Analysten; sie ersetzt weder die menschliche Fortsetzungsentscheidung noch fachliche Bestätigungen. Die technische Bereitstellung ist von der tatsächlichen Aktivierung im Fachprojekt zu unterscheiden.

Die [bestehende Übersicht](worker-uebersicht.md#fachliche-projektübersicht) verbindet den aktuellen Fokus, laufende Ausarbeitungen, nächste menschliche Entscheidungen und neue Entdeckungen mit der Worker-Timeline. Die Pflege übernimmt der Assistent aus den führenden Projektunterlagen. Neue Entdeckungen werden kurz mit Quelle gesichert; ihre Einordnung erzeugt keinen automatischen Themenwechsel oder weiteren Workerauftrag. Teilweise geklärte Sachverhalte behalten ihren offenen Restbedarf. Der RE soll den Überblick lesen und Entscheidungen treffen können, ohne einen zusätzlichen Datenbestand selbst zu pflegen.

## Getrennter Erstlesetest


Der [Junior Engineer](junior-review.md) ergänzt die kontextreiche Integratorprüfung. Er erhält ausschließlich ein Feature und dessen PBIs einschließlich AK, keine Modelle, weiteren Fachinformationen, Gesprächshistorie, früheren Befunde oder Memory. Jeder Lauf beginnt neu, ohne Werkzeugaufrufe und eigene Ablage. Seine einfache Erkenntnisliste wird gemeinsam gesichtet. Die frühe Umfangsbestätigung allein löst diesen Review nicht aus.

## Gemeinsamer Arbeitsraum

Der interne RE-Dialog bleibt Entwicklern und Kunden unzugänglich. Vor Verwendung eines bestehenden GitLab-Projekts werden effektive und geerbte Zugriffe einschließlich Repository und Worker-Ausgaben geprüft. Labels steuern Arbeit, keine Berechtigungen. Auch vertrauliche Issues sind für entsprechende Entwicklerrollen lesbar; siehe [GitLab: vertrauliche Issues](https://docs.gitlab.com/user/project/issues/confidential_issues/). Ein neues Projekt wird für dieses Vorgehen nicht vorausgesetzt.

Issue-Abonnements und gezielte Erwähnungen ermöglichen die Benachrichtigung der REs. Ein Label oder Kommentar startet ohne technische Anbindung keinen Worker. Für den ersten Versuch erfolgt ein ausdrücklicher manueller Start mit Issue-Verweis; laufende Rückschreibzugriffe benötigen den passenden Auftrag. Es wurde weder ein Bot eingerichtet noch ein Worker gestartet. Zustellung, Startweg und Zugriffe werden bei der Erprobung beobachtet.

## Aktueller Umfang und offene Ausgestaltung

Festgelegt sind der Start mit einem Feature-Issue, der gemeinsame GitLab-Dialog, die Umfangsklärung vor PBI-Detailarbeit, Integrator und Befundwege sowie die getrennte ausdrückliche Beauftragung von Requirements Designer und UI-Designer je Konzeptstand durch den RE. Die Vorgangsdefinition konkretisiert dies zur Erprobung.

Offen bleiben insbesondere die spätere Abbildung von PBIs als GitLab-Tasks, die Auslösebefugnis für weitere Korrekturrunden, ein automatisierter Workerbetrieb und die konkrete Veröffentlichung nach DevOps. Das fachliche [Gesamtbild](fachliches-gesamtbild.md) und seine noch offenen Ausgestaltungsfragen werden durch zusätzliche Rollen nicht ersetzt.
