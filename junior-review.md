# Junior Engineer: PBIs mit Feature-Kontext unvoreingenommen prüfen

Stand: 11. Dezember 2026. **Das Feature gibt den thematischen Kontext; geprüft werden seine PBIs einschließlich Akzeptanzkriterien.** Der Junior Engineer erhält keine weiteren fachlichen Informationen oder Parameter. Für ihn ist jedes Feature vollständig neu. Er nutzt und erzeugt kein Memory.

## Genau diese fachlichen Eingaben

Die beauftragende Session übergibt die vorhandene Beschreibung eines Features und die zugehörigen PBIs mit ihren Akzeptanzkriterien vollständig als Text. Die bestehenden IDs und Überschriften machen Fundstellen referenzierbar. Der Assistent ergänzt weder eine fachliche Einleitung noch neue Erklärungen oder Voraussetzungen.

Zusätzlich übergeben wird nur die allgemeine, produktunabhängige Reviewer-Anweisung. Nicht zum fachlichen Material gehören Projektgedächtnis, Gesprächsverlauf, Modelle, Quellenbelege, Decision Records, frühere Befunde oder zusätzliche Kontextparameter. Verweise innerhalb der übergebenen Beschreibung bleiben sichtbar, werden aber nicht nachgeladen.

| Eingabe beziehungsweise Ergebnis | Funktion |
| --- | --- |
| Feature | Thematischer Rahmen für das Verständnis der PBIs. |
| Zugehörige PBIs und Akzeptanzkriterien | Gegenstand der Prüfung auf Verständlichkeit, Schlüssigkeit und Prüfbarkeit. |
| Befundbericht | Diskussionsgrundlage für Mensch und beauftragende Session; keine automatische Änderung oder Freigabe. |

Fehlt eine Information, kann der Reviewer begründet auf die konkrete Unklarheit hinweisen. Er behauptet damit keine Lücke im gesamten Vorhaben. Er verlangt keine zusätzlichen Modelle, ADRs oder Dokumentationsfelder allein wegen ihres Fehlens im bewusst begrenzten Material.

## Regulärer Einsatz, Wiederholung und Nutzen

Der reguläre Junior-Review beginnt, **wenn der Requirements Engineer ein Feature als vollständig definiert benannt hat**. Diese Benennung ist der Anlass zur Gegenprüfung. Die Organisation des Starts bleibt bei der beauftragenden Session; der begrenzte fachliche Input für den Junior wird dadurch nicht erweitert.

Ein weiterer Review ist bei wesentlichen Änderungen an Ergebnis, Regelzusammenhang oder PBI-Zuschnitt gerechtfertigt. Es gibt keine feste Zahl von Runden. Auch die erneute Prüfung erfolgt in einem vollständig neuen Lauf ohne Memory oder frühere Befunde.

Der Nutzen bemisst sich an begründet hilfreichen Klärungen und tatsächlich veranlassten Verbesserungen im Verhältnis zum Sichtungsaufwand. Die Anzahl der Meldungen allein genügt nicht. Konkrete Beispiele hilfreicher, unzutreffender oder redundanter Erkenntnisse können die gemeinsame Beurteilung stützen; ein zusätzlicher Bewertungsbogen wird nicht verlangt.

## Bestätigte Prüfschwerpunkte des Juniors

| Prüfpunkt | Worauf der Junior achtet |
| --- | --- |
| Offensichtliche Auslassungen | Fehlt eine fachlich zu erwartende Gegenoperation oder ein Abschluss, etwa Entfernen zu Hinzufügen oder Speicherung zu Anlegen? Zuerst prüfen, ob dies bereits im Material enthalten ist; eine mögliche Lücke als Rückfrage benennen, keine pauschale Pflicht zu vollständigen CRUD-Funktionen oder zusätzlichen Buttons erfinden. |
| Fähigkeit, Pflicht und Optionalität | Ist klar, was das System ermöglichen muss, was fachlich erforderlich ist und was tatsächlich freigestellt bleibt? Kann und muss dürfen diese Bedeutungen nicht vermischen. |
| Konsequenzen nicht erfüllter Bedingungen | Ist verständlich, für welche Handlung oder welchen Zustand eine Pflicht gilt und welche fachliche Konsequenz ihre Nichterfüllung hat? Eine eindeutige Vorbedingung kann dies bereits ausdrücken; redundante Negativregeln oder zusätzliche Fehlermeldungen sind dann nicht nötig. |

Rein illustrative Formulierungen: „Der Wert muss definiert sein“ kann offenlassen, wann die Pflicht gilt und welche Handlung davon abhängt. „Zum Speichern müssen dem Vorgang die benötigten Eingabedaten zugeordnet sein“ bindet die Handlung bereits klar an die Voraussetzung. Eine zusätzliche Bedienoberfläche oder ein Fehlerbehandlungsworkflow wird daraus nicht abgeleitet. Ist Speicherung bereits Teil des beschriebenen Anlegens, ist kein gesonderter Speicherschritt zu fordern.

## Ablauf eines Reviews

1. Sobald der RE das Feature als vollständig definiert benannt hat, übernimmt die beauftragende Session dessen Beschreibung sowie die zugehörigen PBIs und Akzeptanzkriterien unverändert in den Auftrag. Sie nutzt die [Vorlage](templates/junior-reviewauftrag.md) und die allgemeine [Rollenweisung](.codex/agents/junior-engineer.toml).
2. Ein vollständig neuer Reviewer-Lauf erhält ausschließlich diese Eingaben. Es wird kein bestehender Reviewer-Thread fortgesetzt oder mit vorherigem Produktwissen kopiert. Das gilt auch bei einer erneuten Prüfung desselben Features: Frühere Befunde oder Diskussionen werden nicht mitgegeben.
3. Der Junior prüft die Beschreibungen und listet seine Erkenntnisse einfach auf: etwa Widersprüche, unklare Aussagen, offensichtliche Auslassungen oder fehlende fachliche Konsequenzen. Er prüft auch erkennbare Brüche, Überschneidungen oder Vorleistungen zwischen den übergebenen PBIs. Er ergänzt keine fachlichen Regeln und erhebt persönliche Lösungspräferenzen nicht zu Anforderungen.
4. Er gibt ausschließlich eine einfache nummerierte Erkenntnisliste als Antwort zurück. Er führt keine Werkzeuge aus und legt weder Dateien noch Notizen oder Memory an. Die beauftragende Session darf den Bericht als Ergebnis dieses konkreten Reviews beim geprüften Stand ablegen.
5. **Mensch und beauftragende Session sichten den Befund gemeinsam:** Was ist hilfreich, was ist unbegründet oder bloß eine Alternative, und was soll tatsächlich geändert werden? Erst daraus entstehen beauftragte Korrekturen oder Klärungen. Es gibt keine automatische Übernahme, Produktfreigabe oder Ready-Entscheidung durch den Reviewer.

Die einfache Nummerierung ermöglicht die gemeinsame Besprechung; ein gesondertes ID- oder Bewertungsschema ist nicht erforderlich. Die beauftragende Session hält verschiedene Berichte und deren Produktstände auseinander. Bestehende Erstberichte bleiben unverändert. Der Reviewer selbst führt keine Zuordnung und keinen Wissensbestand über Läufe hinweg.

## Zusammenfassung der ersten methodischen Erkenntnisse

Status: Auswertung vom 11. Dezember 2026. Die Grenze der Eingabe, der neue Lauf ohne Memory und die gemeinsame Befundsichtung sind durch den Nutzer festgelegt. Zeitpunkt, einfache Erkenntnisliste, Wiederholungsanlass und Nutzenmaßstab wurden nach der Zusammenfassung durch den Nutzer festgelegt. Darüber hinausgehende Empfehlungen bleiben Vorschläge. Grundlagen sind [FB-017](feedback/methodik/FB-017-bewertung.md), [FB-018](feedback/methodik/FB-018-bewertung.md) und [FB-019](feedback/methodik/FB-019-bewertung.md); Produktinhalte werden nicht übernommen.

Beobachtet wurde ein technisch abgegrenzter Textreview mit dem vereinbarten Material. Die anschließende gemeinsame Sichtung machte sprachliche Mehrdeutigkeiten und Auswirkungen neuer Varianten zum Gegenstand gezielter Klärung. Ein allgemeiner Nutzen-, Vollständigkeits- oder Produktivitätsnachweis liegt damit noch nicht vor.

| Erkenntnis | Empfohlene Präzisierung am Playbook |
| --- | --- |
| Der begrenzte Erstlesetest und eine Prüfung gegen alle maßgeblichen Grundlagen haben verschiedene Prüfzwecke. | Im Abschnitt zur Definition of Ready die umfassende Reifeprüfung ausdrücklich benennen und vom Junior-Review abgrenzen. Der Junior erhält weiterhin ausschließlich Feature, PBIs und AK; die führende Session bleibt für den Abgleich mit Modellen, Regeln und Gesamtumfang zuständig. |
| Ein Befund ist zunächst eine begründete Beobachtung oder Frage. Seine Bearbeitung kann eine Formulierung präzisieren oder eine neue fachliche Entscheidung erfordern. | Inzwischen festgelegt: Der Junior listet seine Erkenntnisse einfach auf. Mensch und beauftragende Session besprechen sie gemeinsam. Es wird kein zusätzlicher Statuskatalog oder Bewertungsbogen eingeführt. |
| Eine unterstützte Operation beschreibt noch nicht vollständig den erforderlichen Objektzustand und dessen Geltungszeitpunkt. | Das vorhandene PBI-Qualitätsprofil an dieser Stelle um die drei getrennten Prüffragen aus FB-018 ergänzen. Sie helfen bei konkreter Mehrdeutigkeit und sind kein bei jeder Aussage abzuarbeitender Fragenkatalog. |
| Eine neue Variante kann bisherige Fallregeln, Defaults und Ergebniszustände berühren. | Die bestehende Auswirkungsprüfung entsprechend konkretisieren. Zwingende Ableitungen belegen; offene Verhaltensvorschläge als Annahmen mit AN-ID führen und gezielt klären. Keine automatische neue Objektstufe oder PBI-Aufteilung. |
| Der tatsächliche Lauf kann von der beabsichtigten Konfiguration abweichen. | Einen wiederverwendbaren, überprüften technischen Startweg vorbereiten. Eingabe und unveränderten Bericht zuordnen und die beobachteten Grenzen dokumentieren. Welche Nachweise pro Lauf beziehungsweise erst bei Änderungen nötig sind, bleibt Ausgestaltungsfrage; die technische Erprobung soll den fachlichen Review nicht regelmäßig dominieren. |

Die noch offenen Empfehlungen werden in die bestehenden Abschnitte zu Review, PBI-Qualität und Auswirkungsprüfung integriert, wenn ihre Übernahme vereinbart wird. Es entstehen daraus keine weiteren Prozessstufen oder zusätzlichen fachlichen Eingaben für den Junior.

## Geklärte Fragen nach dem Erstlauf

- **Q-016 — Zeitpunkt:** Geklärt: Der RE hat das Feature als vollständig definiert benannt.
- **Q-017 — Ausgabe:** Geklärt: Der Junior listet seine Erkenntnisse einfach auf; kein zusätzliches Bewertungsraster. Die gemeinsame Sichtung erfolgt im Dialog.
- **Q-018 — Wiederholung:** Geklärt: bei wesentlichen Änderungen an Ergebnis, Regelzusammenhang oder Zuschnitt; keine feste Rundenzahl und immer ein neuer Lauf ohne Vorwissen.
- **Q-019 — Nutzen:** Geklärt: begründet hilfreiche Klärungen und Verbesserungen im Verhältnis zum Sichtungsaufwand; die Meldungsanzahl allein genügt nicht.

Die zusätzliche DR-Dokumentation der Einsatzregel bleibt separat über Q-015 offen. Die weitergehende Integration der übrigen Methodenvorschläge, der technische Routinebetrieb und die spätere Epic-Ebene sind damit nicht pauschal beschlossen. Übergreifende offene Fragen zum fachlichen Gesamtbild bleiben bestehen; ein begrenzter Junior-Review beantwortet sie nicht.

Visualisierungsprüfung: Die Tabelle ordnet Beobachtungen konkreten Änderungsorten zu und trennt sie von offenen Empfehlungen. Der bestehende Ablauf im [Zusammenspiel der Rollen](agents-and-skills.md#zusammenspiel-der-übernommenen-definitionen) zeigt die gemeinsame Sichtung bereits; ein weiteres Diagramm ist hierfür nicht nötig.

## Memory und technische Ausführungsgrenzen

Die lokale Rolle schaltet die dokumentierten Funktionen `features.memories`, `features.shell_tool`, `features.apps`, `features.plugins` und `features.request_permissions_tool` ab. Weil das Paket vollständig übergeben wird, braucht der Reviewer weder Dateirecherche noch Shell, Apps oder Plugins. Die Rollenweisung untersagt zusätzlich sämtliche Werkzeugaufrufe und Dateiänderungen, einschließlich temporärer Notizen und globaler Gedächtnisablagen. Unterstützte Rollenfelder sind in der [Codex-Dokumentation zu Custom Agents](https://learn.chatgpt.com/docs/agent-configuration/subagents#custom-agent-file-schema) beschrieben.

**Die Rollenbeschreibung allein ist keine technische Garantie.** Subagents erben die Sandbox und weitere Berechtigungen ihres Aufrufers; `sandbox_mode` in einer Agentendatei ersetzt diese nicht. Daher wird der Review aus einer entsprechend eingeschränkten Laufumgebung gestartet. Siehe [Sandbox und Berechtigungen für Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents#approvals-and-sandbox-controls).

Dabei werden Werkzeugangebot, tatsächliche Ausführbarkeit und beobachtete Nutzung unterschieden. Ein sichtbarer Werkzeugname beweist weder einen Zugriff noch die Erstellung von Memory. Eine leere Werkzeugliste ist kein zusätzliches Nutzerziel. Bleiben Werkzeuge trotz Abschaltungen sichtbar, muss ihre Zugriffswirkung geklärt sein; eine nachgewiesene Sperre vor Ausführung kann den Zugriff verhindern. Im eigentlichen Textreview sind keinerlei Werkzeugaufrufe zulässig. Ein Lauf mit versuchtem zusätzlichem Zugriff wird nicht als gültiger Textreview ausgewertet. Eine anderslautende Berechtigungsdeklaration darf nicht als geprüfter OS-Schreibschutz ausgegeben werden.

Für eine separate Codex-CLI-Sitzung zeigt das folgende Beispiel die Bausteine des Startwegs. Die Sperre des Code-Mode-Hosts wurde im Rahmen der produktfreien Prüfung der CLI-Version 0.175.0 am 11. Dezember 2026 tatsächlich beobachtet; daraus folgt keine pauschale Zusage für andere Clientstände. Die allgemeine Rollenweisung und ausschließlich die Feature-Beschreibung mit ihren PBIs und Akzeptanzkriterien werden über die Standardeingabe übergeben:

```bash
codex --sandbox read-only --ask-for-approval never \
  -c agents.enabled=false \
  -c features.code_mode_host=false \
  -c memories.use_memories=false \
  -c memories.generate_memories=false \
  -c features.memories=false \
  -c features.shell_tool=false \
  -c features.apps=false \
  -c features.plugins=false \
  -c features.request_permissions_tool=false \
  exec --ephemeral --skip-git-repo-check -
```

Der Aufruf erfolgt aus einem eigens vorbereiteten neutralen Review-Arbeitsverzeichnis. Dessen übergeordnete Anweisungen und aktive Connectoren sind vorab zu prüfen; der Befehl erzeugt für sich allein keine vollständige Isolation von geerbter Konfiguration. Er lädt auch nicht automatisch die oben verlinkte Agentendatei: Ihre Rollenweisung muss Teil der Eingabe sein. Globale Benutzereinstellungen werden hierfür nicht verändert.

`memories.use_memories=false` verhindert die automatische Einblendung vorhandener Memories, `memories.generate_memories=false` nimmt neue Threads als Eingaben für die Memory-Erzeugung aus. `--ephemeral` unterbindet das Speichern von Sitzungs-Rollouts. Diese Einstellungen sind in der [Konfigurationsreferenz](https://learn.chatgpt.com/docs/config-file/config-reference) und der [CLI-Referenz](https://learn.chatgpt.com/docs/developer-commands?surface=cli) beschrieben. Sie sind keine Zusage, dass die Anwendung keinerlei technische Cache-, Authentifizierungs- oder Betriebsdaten schreibt.

Vor der ersten Verwendung werden Konfiguration, tatsächlich eingeblendetes Fachmaterial und Memory sowie das Werkzeugangebot geprüft. Wenn Abschaltungen nicht wie erwartet wirken, wird der konkrete Zugriff mit einer begrenzten, produktfreien und unschädlichen Probe geklärt. Daraus entsteht keine endlose Folge spekulativer Konfigurationsversuche. Vorabprüfung und tatsächliche Beobachtung des Reviews bleiben getrennte Nachweise. Wurde vorhabenbezogenes Wissen außerhalb des erlaubten Materials eingeblendet, darf der Lauf nicht als ausschließlich paketbasierter Review ausgewiesen werden. Ein erfolgreicher Dateiformatcheck oder erkannter Schalter beweist diese Eigenschaften nicht; siehe [methodische Einordnung von FB-017](feedback/methodik/FB-017-bewertung.md).

## Weitere Abstraktionsebene und Erprobungsstand

Als spätere Erweiterung ist ein Epic als Kontext für die Prüfung seiner Features vorgesehen. Das ist ein weiterer Prüfzuschnitt; die aktuelle Erprobung bleibt bei einem Feature mit seinen PBIs und Akzeptanzkriterien.

Visualisierungsprüfung: Die Tabelle unterscheidet Kontext, Prüfgegenstand und Ergebnis. Die kurze Schrittfolge genügt für das Übergabeverfahren; ein zusätzliches Diagramm bringt derzeit keinen weiteren Zusammenhang zum Ausdruck.

Ein erster technischer Anwendungslauf ist anhand seiner Rohereignisse geprüft: neuer eigenständiger App-Server-Prozess, flüchtiger Thread ohne Vorgeschichte, genau ein Review-Turn, bytegenau abgeglichener erlaubter Input, keine Memory-Einblendung und keine Werkzeugversuche. Der Bericht blieb unverändert und der Prozess wurde danach beendet; siehe [FB-017](feedback/methodik/FB-017-bewertung.md). Dies belegt die beobachtete Einhaltung in diesem einzelnen Textreview, keinen OS-Isolationsnachweis und noch keine fachliche Nützlichkeit der Befunde. Konkrete Beschreibungen, Berichte und deren gemeinsame fachliche Auswertung bleiben vollständig im jeweiligen Produktarbeitsbereich.
