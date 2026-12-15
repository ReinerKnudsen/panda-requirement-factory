# Fachprojekt für das erste Feature starten

Diese Anleitung setzt das bestätigte Modell der [Requirement Factory](requirement-factory.md) um: Methode zentral versionieren, Fachwissen im Fachprojekt führen, Analystenläufe projektgebunden ausführen. Für den ersten Versuch genügt eine manuell gestartete Analysten-Session.

## Einrichtung mit einem Auftrag

In einer Fachprojekt-Session mit verfügbarem Skill genügt:

> Initialisiere die Factory.

Der [Skill initialize-factory](.agents/skills/initialize-factory/SKILL.md) ermittelt das aktuelle GitLab-Projekt und den Methodenstand, übernimmt Vorlage und Projektanbindung, ergänzt den lokalen AGENTS-Einstieg und legt fehlende RE-Labels an. Er erstellt einen Einrichtungs-MR und aktiviert ihn selbst, soweit die Projektregeln und Berechtigungen den Merge zulassen. Der Auftrag umfasst diese Einrichtung; weitere Einzelbestätigungen für die bereits beauftragten Schritte sind nicht erforderlich.

Die Session verwendet vorhandene Angaben und kennzeichnet unbekannte Zuständigkeiten als offen. Vorhandene Konfiguration, eigene Regeln und Labelmetadaten bleiben erhalten. Ein erneuter Aufruf prüft und ergänzt die Einrichtung, statt Duplikate oder einen zweiten fachlichen Datenbestand anzulegen. Neue Worker oder ein erstes Feature-Issue werden dabei nicht gestartet beziehungsweise angelegt.

Ein wirklich fehlender Zugang, ein mehrdeutiges Ziel oder eine erforderliche Projektfreigabe kann einen menschlichen Schritt nötig machen. Der Assistent schließt alle unabhängigen Vorarbeiten ab und benennt die konkrete Restaufgabe. Er erzeugt keine Zugangsdaten und ändert weder Mitglieder noch Schutzregeln. „Aktiv initialisiert“ wird erst nach Rückprüfung der Dateien auf dem Default-Branch und der sechs Phasenlabels gemeldet; ein offener MR bedeutet nur „vorbereitet“. Die tatsächliche RE-Zugriffsgrenze wird separat ausgewiesen.

Damit auch eine neue Session ohne Projektvorwissen den Satz erkennt, muss der Skill einmalig auf dem jeweiligen Arbeitsplatz bereitgestellt sein. Der Skill kann unter `~/.codex/skills/initialize-factory/` installiert werden; dort kann `references/local-factory.json` einen Methodencheckout und eine vollständige Quellcommit-ID referenzieren. Diese lokale Bereitstellung enthält kein Produktwissen. Die projektlokale `factory.md` hat bei späteren Aufrufen Vorrang; ein Methodenupdate wird nicht stillschweigend ausgeführt. Bereits laufende Sessions können den Skill über seinen Pfad ausdrücklich lesen.

```mermaid
flowchart LR
  A["Initialisiere die Factory"] --> B["Ziel und vorhandenen Stand prüfen"]
  B --> C["Fehlende Dateien und Labels ergänzen"]
  C --> D["Begrenzten Einrichtungs-MR aktivieren"]
  D --> E["Default-Branch und Labels rückprüfen"]
  E --> F["Technisch initialisiert; offene Fachangaben sichtbar"]
```

Visualisierungsprüfung: Die Übersicht trennt den technischen Einrichtungsauftrag von der danach ausdrücklich gestarteten Featureanalyse. Bei blockierten Projektregeln bleibt die Aktivierung als konkrete Restaufgabe sichtbar.

## Bestehende Anbindung aktualisieren

Für einen gewünschten Versionswechsel lautet der eigene Auftrag:

> Aktualisiere die Factory.

Der [Skill update-factory](.agents/skills/update-factory/SKILL.md) liest die bestehende Projektbindung und ermittelt den aktuellen veröffentlichten Factory-Default-Branch, sofern kein bestimmter Zielcommit genannt ist. Er vergleicht den alten und neuen Methodenstand sowie die tatsächlich verwendete Projektvorlage, übernimmt eindeutige Änderungen und erhält lokale Ergänzungen. Eine bisher verwendete `Feature-Factory.md` wird an ihrem Ort aktualisiert. Der tatsächliche Vorlagenpfad und der neue vollständige Factory-Commit werden in `factory.md` festgehalten; Personen, Fachfundstellen und Arbeitsoptionen bleiben erhalten.

Die Änderung wird über einen begrenzten Update-MR aktiviert und anschließend auf dem Projekt-Default-Branch geprüft. Ein bereits aktueller Stand erzeugt keinen weiteren Commit oder MR. Bei überlappenden Anpassungen bleibt der Konflikt konkret zu klären; es werden keine Teiländerungen oder Konfliktmarker in die Projektdateien geschrieben. Vorhandene Feature-Issues und Produktmodelle bleiben unverändert. Die geänderte Methodenversion gilt für künftige Analystenläufe; bestehende fachliche Bestätigungen werden dadurch nicht neu erteilt oder entzogen.

„Initialisiere“ ergänzt eine Einrichtung innerhalb ihrer Bindung. „Aktualisiere“ beauftragt ausdrücklich den Versionswechsel. Beide Skills werden auf dem Arbeitsplatz zusammen bereitgestellt, weil sie den lokalen Dateihelfer gemeinsam nutzen. Ein automatisches Update allein durch eine neue Factory-Veröffentlichung findet nicht statt.

## Vorläufige Zuständigkeit für Aktualisierungen

Der Nutzer akzeptiert für den ersten Betrieb, dass Aktualisierungen der Factory-Anbindung zunächst über seinen Arbeitsplatz und die dort bereitgestellten Skills erfolgen. Eine Bereitstellung auf weiteren Arbeitsplätzen ist vorerst nicht erforderlich. Dies beschränkt nicht die vorgesehene gemeinsame fachliche Arbeit der berechtigten REs an den Issues. Tatsächliche GitLab-Rechte bleiben unabhängig von der Skill-Verfügbarkeit maßgeblich.

## Was die Session im Fachprojekt einrichtet

| Schritt | Konkretes Ergebnis |
| --- | --- |
| 1. Arbeitsraum auswählen | Bestehendes internes GitLab-Projekt mit geeigneten effektiven RE-Zugriffen. Entwickler und Kunden können die internen Issues und zugehörigen Unterlagen nicht lesen. |
| 2. Factory-Version festhalten | Zugänglicher Checkout oder anderer geprüfter Lesezugang zu einer vollständigen Commit-ID des Methodenrepositorys. Nicht nur auf das veränderliche `main` verweisen. |
| 3. Kleinen Einstieg übernehmen | [Projektvorlage](templates/factory-projekt.md) im Fachprojekt als `factory.md` ausfüllen. Vorhandene Fachmodelle und Register referenzieren; keine parallelen Fachbestände erzeugen. |
| 4. Issue-Vorlage übernehmen | [Feature.md](.gitlab/issue_templates/Feature.md) im Fachprojekt ebenfalls unter `.gitlab/issue_templates/Feature.md` auf den Default-Branch bringen. Die Vorgangsdefinition aus der festgehaltenen Factory-Version lesen. |
| 5. Arbeitsphasen einrichten | Die vier Labels aus dem [Feature-Vorgang](feature-vorgang.md#labels-und-zuständigkeit) anlegen; optional ein Board. Keine technischen Trigger voraussetzen. |
| 6. Analystenzugang prüfen | Tatsächliche Session kann Factory und Projektgrundlagen lesen und im ausdrücklich beauftragten Umfang das Issue pflegen. Verfasseridentität ist klar. |
| 7. Erstes Feature-Issue anlegen | Titel, Anlass, Ziel und zuständigen RE eintragen, `RE-Eingang` setzen, REs abonnieren das Issue. Der Rest darf zunächst offen sein. |

Die vier Labels sind `RE-Eingang`, `RE-Analyse`, `RE-Umfang-zur-Sichtung` und `RE-Umfang-bestaetigt`. Ihre Bedienung folgt dem Feature-Vorgang. Ein neues Projekt, eine eigene Workerstruktur im Fachprojekt oder ein automatischer Ereignisempfänger sind für diesen Start nicht vorausgesetzt.

Die Initialisierung ergänzt in der projektlokalen `AGENTS.md` einen abgegrenzten Einstieg, ohne bestehende Regeln zu ersetzen:

> Für Requirements-Arbeit lies `factory.md`. Verwende die dort festgehaltene Factory-Version und ihre Vorgangsdefinition. Fachliche Arbeitsstände bleiben in diesem Projekt. Der konkrete Auftrag bestimmt das Issue und die erlaubten Änderungen.

## Analysten-Session beauftragen

Die Session wird im Fachprojekt gestartet. Die Platzhalter des folgenden Auftrags werden vor Verwendung ersetzt:

> Arbeite als Analyst der Requirement Factory für dieses Fachprojekt. Lies `factory.md`, prüfe den angegebenen Factory-Commit und lies dort README.md, requirement-factory.md, feature-vorgang.md sowie die relevanten Abschnitte von playbook.md und fachmodelle.md. Lies danach Feature-Issue <ISSUE-URL> und seine vorhandenen Kommentare sowie die benannten fachlichen Grundlagen.
>
> Auftrag ist die gemeinsame Definition des fachlichen Umfangs dieses Features. Du darfst dazu die Beschreibung und Kommentare dieses Issues sowie seine RE-Phasenlabels pflegen. Benenne deine Beiträge als Analyst und nutze die tatsächlich autorisierte GitLab-Identität. Weitere Projektdateien liest du zunächst; erforderliche Modelländerungen arbeitest du als konkreten Vorschlag aus, soweit kein zusätzlicher Pflegeauftrag vorliegt. Vorhandene Festlegungen nicht stillschweigend überschreiben.
>
> Entwickle früh einen zusammenhängenden fachlichen Entwurf. Decke Lücken und mögliche Widersprüche auf, prüfe die Lösungsrichtung und biete konkrete Alternativen mit Gründen und Folgen an. Nutze Fragen zur fokussierten Weiterentwicklung. Annahmen erhalten projektweit eindeutige AN-IDs. Zeige die Gesamtschau gemäß `factory.md` und halte den aktuellen Stand in der Issue-Beschreibung.
>
> Beginne mit einer kurzen Einordnung des vorhandenen Gesamtbilds, einem ersten fachlichen Entwurf und der wichtigsten noch offenen Klärung. Starte keine weiteren Worker und keine Implementierung. Melde fehlende Zugriffe konkret, statt Datenzugang oder erfolgte Veröffentlichung zu behaupten. Ich beauftrage diesen ersten Lauf jetzt ausdrücklich; eine dauerhafte Überwachung neuer Kommentare ist damit nicht beauftragt.

Die allgemeine Rollenanweisung kommt aus der Factory, Issue und Fachwissen aus dem Projekt. Eine zusätzliche Agentendatei im Fachprojekt ist für diesen manuellen Start nicht erforderlich. Ein Prompt allein verschafft keinen fehlenden GitLab-Zugriff.

## Eigene GitLab-Identität des Analysten

Der Nutzer möchte Analystenbeiträge anhand ihres tatsächlichen GitLab-Verfassers von menschlichen Beiträgen unterscheiden können. Eine eigene projektbezogene technische Identität wird deshalb als gewünschte Ausgestaltung geführt; sie ist noch nicht eingerichtet.

Empfehlung für den ersten Betrieb: ein Projektzugriffstoken mit Namen `RE-Analyst`. GitLab erzeugt dabei einen Bot, dessen Anzeigename vom Tokennamen stammt und dem seine Beiträge zugeordnet werden. Die Anlage benötigt Maintainer-/Owner-Rechte und muss im Projekt zulässig sein. Siehe [GitLab: Projektbots](https://docs.gitlab.com/user/project/settings/project_access_tokens/#bot-users-for-projects).

### Einmalige Schritte durch den Projektverantwortlichen

1. Im **Fachprojekt**, nicht im persönlichen Profil oder Methodenprojekt, **Settings → Access tokens → Add new token** öffnen.
2. Falls bereits ein eigener Analysten-Projektzugang vorhanden und sicher verfügbar ist, diesen prüfen und wiederverwenden. Sonst Name `RE-Analyst`, Ablaufdatum nach Projektvorgabe, zunächst Rolle **Developer** und Scope **api** für den Issue-Dialog wählen. Tatsächlich erforderliche Projektberechtigungen im konkreten Zugang prüfen.
3. Token erzeugen und den einmal angezeigten Wert im vorgesehenen Passwortspeicher sichern. Der Bot wird mit der Anlage erzeugt. Ein neues Token je Feature oder Session ist nicht nötig.
4. Die Analysten-Anbindung anschließend gesondert einrichten: den Projektzugang nur für die beauftragten Analystenaufrufe verwenden, die persönliche Standardanmeldung erhalten und die tatsächliche Botidentität vor dem ersten Beitrag prüfen. Tokenanlage allein schaltet eine vorhandene Session nicht um; dafür wird der unten beschriebene Analystenzugang verwendet.

Das Bot-Token nicht als Ersatz der persönlichen Anmeldung per gewöhnlichem `glab auth login` für denselben Host hinterlegen. Keinen Tokenwert in einen Chat, ein Issue oder eine Projektdatei schreiben. Die vorhandenen Initialisierungs-/Updateskills erzeugen diesen Zugang nicht automatisch.

### Lokale Botanbindung über `.env.analyst`

Für den ersten Betrieb ist eine lokale ignorierte `.env.analyst` mit `GITLAB_ANALYST_TOKEN` vorgesehen. Ein Passwortmanager ist keine Laufzeitvoraussetzung. Der [Skill use-analyst](.agents/skills/use-analyst/SKILL.md) liest die Datei über seinen Helfer programmgesteuert und verwendet den Wert nur für die projektbezogene HTTPS-API. Er ändert weder die persönliche `glab`-Anmeldung noch die Prozessumgebung anderer Aufrufe. Ohne gültigen Projektbotzugang wird nicht unter menschlicher Identität weitergeschrieben.

In der Fachprojekt-Session lautet der Auftrag:

> Nutze $use-analyst und verbinde den Analysten für dieses Fachprojekt über .env.analyst. Prüfe Git-Ausschluss und Dateirechte, lies keinen Tokenwert in den Dialog aus und bestätige Botidentität sowie Lesezugriff. Verwende den Bot für die ausdrücklich beauftragten Analystenbeiträge.

Der Helfer unterstützt Identitätsprüfung, Lesen von Issues und Kommentaren, beauftragte Kommentare, Beschreibungspflege mit Standvergleich und additive Labelwechsel. Er speichert keine Tokens und folgt keinen HTTP-Weiterleitungen. Ein erfolgreiches `check` belegt noch keinen Schreibzugriff; dieser zeigt sich erst an einem tatsächlich beauftragten Beitrag. Die Zugangsdatei wird nicht versioniert oder als Shellskript ausgeführt.

Für zusätzliche Arbeitsplätze steht die [Onboarding-Anleitung](onboarding-re.md) mit getrennten Abschnitten für macOS, Windows und Linux bereit. Der Installer `scripts/install_factory_skills.py` stellt standardmäßig nur den Analysten-Skill und einen lokalen Methodenpfad bereit; `--with-maintenance` bleibt dem dafür zuständigen Arbeitsplatz vorbehalten.

Menschliche REs verwenden weiterhin ihre eigenen Konten; die Analysten-Session nutzt bei Projektbeiträgen gezielt den technischen Zugang. Dieser wird getrennt von der persönlichen Standardanmeldung verwaltet, damit die Projektbindung nicht den Zugang zu anderen Repositories ersetzt. Geheimnisse stehen weder in `factory.md` noch in Issues. Dort werden nur Identität und der zulässige Zugriffsweg referenziert. Für reine Issuepflege werden passende begrenzte Rechte vorgesehen; administrative Einrichtung und Updates bleiben ein gesonderter Auftrag.

Die Identität ist kein eigener Worker und startet keinen Lauf. Bestehende Kommentare werden dadurch nicht rückwirkend dem Bot zugeordnet. Bei späterer Automatisierung können eigene Beiträge anhand der tatsächlichen Verfasseridentität von menschlichen Antworten unterschieden werden. Ein bekannter Botname ersetzt keine Prüfung des autorisierten Fortsetzungsauftrags.

## Analysten-Session für einen weiteren RE

Die manuelle Fortsetzung erfolgt aktuell in der jeweiligen Codex-Session. Für einen weiteren RE wird deshalb eine eigene projektgebundene Analysten-Session mit demselben Startauftrag aus dieser Anleitung vorbereitet. Sie liest dieselbe `factory.md`, denselben Methodencommit und den aktuellen gemeinsamen Issue-/Modellstand. Sie benötigt eigene zulässige Zugänge zu GitLab und den Fachgrundlagen; persönliche Tokens und private Chatverläufe werden nicht geteilt. Die Bereitstellung dieser Session wird vor der gemeinsamen Nutzung geprüft. Die bisherige Zuständigkeit des Nutzers für Factory-Updates bleibt davon unberührt; für die Analystenarbeit ist kein eigener Updateauftrag nötig.

Vorgeschlagene manuelle Übergabekonvention: Pro Feature-Issue ist jeweils eine schreibende Analysten-Session aktiv. Bei einer Übernahme wird im Issue kurz kenntlich gemacht, wer den Auftrag jetzt bearbeitet. Die neue Session liest den aktuellen Entwurf, Questions, Annahmen und die seit der letzten Verarbeitung eingegangenen Kommentare, bevor sie weiterarbeitet. Verschiedene REs können Antworten beitragen; parallele Überschreibungen der Beschreibung sollen vermieden werden. Ein technischer Sperr- oder Übergabemechanismus ist damit noch nicht eingerichtet.

## Den ersten Austausch prüfen

1. Der Analyst liest das Issue, kennzeichnet seine Beiträge und veröffentlicht einen ersten Entwurf samt gezielter Frage.
2. Ein RE antwortet im Issue; das Abonnement beziehungsweise die Erwähnung wird mit dem anderen RE-Zugang geprüft.
3. Die Analysten-Session wird ausdrücklich wiederaufgenommen: „Lies die neuen Kommentare in <ISSUE-URL> seit deiner letzten Bearbeitung und führe den bestehenden Analyseauftrag fort.“
4. Der Analyst verarbeitet die Antwort, aktualisiert den aktuellen Entwurf, berücksichtigt zwischenzeitliche Änderungen und zeigt die Gesamtschau. Rückfragen bleiben im Issue.

Damit ist der manuelle Arbeitsweg vom RE zum Analysten und zurück geprüft. Eine automatische Reaktion auf Kommentare, eine gemeinsame dauerhaft laufende Chat-Instanz oder spätere Workerübergaben sind dadurch nicht eingerichtet.

## Geplante Ausbaustufe: Analyst reagiert selbstständig

Der Nutzer möchte den bislang manuellen Start und die Wiederaufnahme bei neuen Issue-Antworten künftig automatisieren. Dies ist als Ausbauauftrag vorgemerkt, kein bereits laufender Dienst und kein Auftrag, in dieser Methodensession Produktinfrastruktur einzurichten.

Aktuell präzisiertes Zielverhalten: Eine erkennbare RE-Beauftragung startet den projektgebundenen Analysten. Antworten werden in einer Fragerunde gesammelt; erst ein ausdrücklicher Fortsetzungsauftrag des RE stößt ihre Verarbeitung an. Dieser Auftrag darf auch bei unvollständigen Antworten erfolgen. Der früher erwogene unmittelbare Wiederanlauf nach jedem menschlichen Kommentar wird nicht weiterverfolgt. Bearbeitungsstand, Rückfragen, Fehler und Ergebnis bleiben am Issue sichtbar. Eigene Analystenkommentare lösen keine endlosen weiteren Läufe aus; wiederholte Ereignisse starten keine doppelten Aufträge. Unterbrechen und Wiederaufnehmen müssen möglich sein. Die ausdrückliche Beauftragung des Requirements Designers durch den RE bleibt bestehen.

Die genaue Bedeutung von `RE-Eingang` als möglichem Erststartsignal, die Umsetzung des ausdrücklichen Fortsetzungssignals, Laufumgebung, Berechtigungen und Fehlerbehandlung werden vor Umsetzung gemeinsam festgelegt. Die vorgeschlagene Bediensprache „Factory: weiter“ und die Verarbeitung teilweise beantworteter Runden stehen im [Feature-Vorgang](feature-vorgang.md#fragerunden-mit-ausdrücklicher-fortsetzung). Die ersten manuellen Durchläufe sollen zeigen, ob Dialog und sichtbare Ergebnisse fachlich funktionieren. Die Wahl der Zustellung ist noch offen; eine DevOps-Auftragssteuerung wird dadurch nicht wieder eingeführt.

## Was als Nächstes offen bleibt

Automatisierter Start und Ausführung, eigener technischer Analystenbenutzer, weitere Workerrollen und Veröffentlichung werden erst nach diesem ersten Durchlauf konkretisiert. Zugriffe und Inhalte des tatsächlichen Fachprojekts werden von dessen zuständiger Session eingerichtet; das Methodenrepository hält nur diese allgemeine Anleitung.

## UI-Arbeitsbereich bei Einrichtung und Update

Eine Factory-Version mit UI-Designer ergänzt im Fachrepository `ui-design/README.md`, `ui-design/vorlagen/README.md` und `ui-design/entwuerfe/README.md`, soweit sie fehlen. `factory.md` nennt das tatsächliche UI-Arbeitsverzeichnis; ein bereits eingetragener relativer Projektpfad und bestehende Materialien bleiben erhalten. Bei älteren Bindungen geschieht dies erst im ausdrücklich beauftragten Update. Der Assistent meldet die tatsächlich eingerichtete Ablage. Das Kopieren der Gerüste ist kein UI-Design-Auftrag. Für vorhandene Vorlagen, je Konzept begrenzte Beauftragung und Rückmeldungen gilt [UI-Designer](ui-designer.md).
