# Workerübersicht und Timeline

Stand: 14. Dezember 2026. Beauftragt ist eine gemeinsame Sicht darauf, welcher Worker woran arbeitet, auf Rückmeldung wartet oder fertig ist, während der RE mit dem Analysten weiterarbeitet. Eine erste lokale Umsetzung ist vorhanden: [Starter und Journal](scripts/factory_activity.py), [Browseransicht](scripts/factory_activity.html). Die Übersicht ist von Featurephasen und fachlichen Freigaben getrennt.

## Was sichtbar wird

Jeder Auftrag erhält eine eigene Lauf-ID, Rolle, kurze Aufgabenbeschreibung, konkreten Eingabestand sowie bei Verfügbarkeit Issue- und Sessionverweis. Arbeitskopie, Status, letzte Aktivmeldung, Wartegrund und Ergebnisverweis stehen auf seiner Karte. Derselbe Worker kann nacheinander mehrere Aufträge haben; neue Aufträge erhalten neue IDs.

Die Timeline stellt die gemeldeten Phasen mit Start- und Endzeit dar. Suche und Statusfilter begrenzen Karten und Timeline gemeinsam. Die Ansicht aktualisiert sich alle drei Sekunden. Eine Verbindungsstörung wird deutlich angezeigt; die zuletzt geladenen Daten gelten dann nicht als aktuelle Aktivitätsauskunft.

| Laufstatus | Aussage |
| --- | --- |
| Beauftragt (`queued`) | Auftrag registriert; kein Nachweis eines laufenden Workers. |
| In Arbeit (`running`) | Session oder Starter hat die Ausführung gemeldet. |
| Wartet auf Rückmeldung (`waiting`) | Benannte Rückmeldung wird benötigt; der Grund steht am Auftrag. |
| Fertig (`completed`) | Auftrag beendet; Ergebnisverweis vorhanden. Keine automatische fachliche Bestätigung oder Ready-Bewertung. |
| Fehlgeschlagen (`failed`) | Ausführung mit dokumentiertem Fehler beendet. |
| Abgebrochen (`cancelled`) | Abbruch dokumentiert. Die Meldung allein beendet keinen Prozess. |

Bei laufenden Aufträgen wird nach zwei Minuten ohne Aktivmeldung zusätzlich **Aktivmeldung veraltet** angezeigt. Daraus wird weder ein Abbruch noch eine erfolgreiche Weiterarbeit abgeleitet. Eine wartende Session benötigt keine laufenden Aktivmeldungen. Aktivmeldungen erzeugen keine zusätzlichen Timelineereignisse.

```mermaid
stateDiagram-v2
  [*] --> Beauftragt
  Beauftragt --> InArbeit: Ausführung gestartet
  Beauftragt --> Abgebrochen
  InArbeit --> Wartet: Rückmeldung benötigt
  Wartet --> InArbeit: ausdrücklich fortgesetzt
  InArbeit --> Fertig: Ergebnisverweis
  Wartet --> Fertig: Auftrag bereits erledigt
  InArbeit --> Fehlgeschlagen
  Wartet --> Fehlgeschlagen
  InArbeit --> Abgebrochen
  Wartet --> Abgebrochen
```

Visualisierungsprüfung: Das Zustandsbild zeigt den Unterschied zwischen Auftrag, tatsächlicher Ausführung und Rückfrage. Die interaktive Timeline ergänzt die zeitliche Sicht auf mehrere parallele Läufe. Abgeschlossene Läufe bleiben unverändert; eine neue Bearbeitungsrunde erhält einen neuen Lauf.

## Start im Fachprojekt

Benötigt werden Python 3.10 oder neuer und Git. Zusätzliche Pythonpakete, GitLab-Tokens oder externe Dienste sind für diese Ansicht nicht erforderlich. Der Methodencheckout mit diesen Dateien muss lokal verfügbar sein. Beispielbefehle aus dem Methodencheckout; Platzhalter durch die eigenen Fachprojektpfade ersetzen:

```sh
python3 scripts/factory_activity.py --project-root /pfad/zum/fachprojekt serve
```

Unter Windows entsprechend `py -3` und den tatsächlichen Pfad verwenden. Die Ausgabe nennt die Browseradresse, standardmäßig [http://127.0.0.1:8765](http://127.0.0.1:8765). Bei belegtem Port beispielsweise `serve --port 8766` verwenden. Der Prozess bleibt für die Anzeige geöffnet; Beenden mit Strg+C. Das Journal bleibt erhalten. Der RE muss die Befehle nicht laufend selbst ausführen: Die beauftragenden Sessions übernehmen die Statuspflege nach den folgenden Regeln.

### Bestehende Session anbinden

Die Session registriert nur einen tatsächlich beauftragten Auftrag. Sie erfindet keine früheren Startzeiten oder Laufaktivitäten. `create` liefert die Lauf-ID als JSON:

```sh
python3 scripts/factory_activity.py --project-root /pfad/zum/worktree create \
  --role Designer --title "Beauftragtes Feature ausarbeiten" \
  --input-ref "Gesicherter Featurestand und Methodencommit" \
  --issue "https://gitlab.example.test/gruppe/projekt/-/issues/1" \
  --session "Referenz zur beauftragten Session"
```

Der Status wird beim tatsächlichen Beginn, bei Rückfragen und bei der Rückgabe gepflegt. `LAUF-ID` steht für die ausgegebene ID:

```sh
python3 scripts/factory_activity.py --project-root /pfad/zum/worktree status LAUF-ID running
python3 scripts/factory_activity.py --project-root /pfad/zum/worktree heartbeat LAUF-ID
python3 scripts/factory_activity.py --project-root /pfad/zum/worktree status LAUF-ID waiting --detail "Q-01: Umfangsentscheidung im Feature-Issue benötigt"
python3 scripts/factory_activity.py --project-root /pfad/zum/worktree status LAUF-ID running
python3 scripts/factory_activity.py --project-root /pfad/zum/worktree status LAUF-ID completed --result "reviews/entwurf.md"
```

Für eine bestehende Session meldet die Session selbst Aktivität vor und nach längeren Arbeitsschritten. Eine lange Berechnung ohne Meldung darf als veraltet erscheinen. Das Aufrufen der Ansicht oder das Aktualisieren eines GitLab-Labels meldet keine Aktivität.

Bei explizit gemeinsam betreuten Aufträgen schützt `status --expected-version N` vor dem Überschreiben einer zwischenzeitlich geänderten Version. Die aktuelle Version liefert `list`; Statuswechsel bleiben auch ohne diesen Parameter serialisiert und auf zulässige Übergänge geprüft. Bevorzugt bleibt genau eine zuständige Session pro Lauf.

### Neuen Prozess automatisch begleiten

Wenn ein ausdrücklich beauftragter Worker über einen konkreten lokalen Prozess gestartet wird, kann `track` Start, Aktivmeldung alle 15 Sekunden und Prozessende erfassen:

```sh
python3 scripts/factory_activity.py --project-root /pfad/zum/worktree track LAUF-ID \
  --result "entwuerfe/ergebnis.md" -- PROGRAMM ARGUMENTE
```

`PROGRAMM ARGUMENTE` ist der tatsächliche, bereits festgelegte Workeraufruf. Der Starter erfindet keine Designer-CLI und legt keine Berechtigungen fest. Die Ausführung erfolgt im mit `--project-root` benannten Worktree mit der geerbten Prozessumgebung. Der Aufruf wird als Argumentliste ohne zusätzliche Shell ausgeführt. Geheimnisse gehören weder in Auftragstexte noch in Aufrufargumente.

Exitcode 0 führt zu `completed`, andere Exitcodes zu `failed`; Strg+C beendet den unmittelbaren Kindprozess und meldet `cancelled`. Das ist ein Prozessnachweis, keine Prüfung der Qualität oder Existenz des angegebenen Ergebnisses. Die beauftragende Session bleibt für die Ergebnisprüfung verantwortlich. Eine externe Rückfrage kann den Lauf auf `waiting` setzen, ohne dass Aktivmeldungen ihn wieder auf `running` setzen. Der Starter setzt bei einem tatsächlichen Prozessende einen Abschluss, sofern nicht bereits ein Endstatus vermerkt wurde. Prozessbäume oder entfernte Worker werden hiermit nicht verwaltet.

## Zusammenarbeit der Sessions

- Der Analyst bleibt im Dialog, während ein Designer einen referenzierbaren Eingabestand ausarbeitet. Jeder Auftrag wird vor seiner Ausführung registriert.
- Die ausführende Session meldet Beginn, relevante Rückfragen, ausdrückliche Fortsetzung und Abschluss. Bei fehlender Schreibmöglichkeit benennt sie die fehlende Sichtbarkeit; sie behauptet keine erfolgreiche Registrierung.
- Beim Warten steht am Lauf, welche Rückmeldung wo benötigt wird. Eine eingegangene Antwort startet keinen Worker; die bisherige ausdrückliche Fortsetzungsregel gilt weiter.
- Neue Erkenntnisse zum laufenden Designauftrag werden mit ihren Auswirkungen abgeglichen. Die Übersicht führt keine Fachmodelle zusammen und verhindert keine Dateikonflikte. Getrennte Worktrees und klare Schreibzuständigkeiten bleiben nötig.
- Beim Junior-Review erfasst ausschließlich die beauftragende Session den Laufstatus. Der Junior erhält weder zusätzliche Informationen noch Werkzeuge oder eine Pflicht zur Journalpflege.

Eine Übernahme in bereits gebundene Fachprojekte erfolgt ausdrücklich nach deren Update- und Zugriffsregeln. Vorhandene Sessions erkennen diese neue Möglichkeit nicht automatisch; die Projekt-Session muss ihre laufenden Aufträge anbinden. Es werden keine Produktläufe in diesem Methodenrepository geführt.

## Ablage und Grenzen der ersten Umsetzung

Das SQLite-Journal liegt unter `factory-activity/activity.sqlite3` im gemeinsamen Git-Verwaltungsverzeichnis des Fachprojekts. Dadurch sehen alle Worktrees derselben lokalen Git-Instanz dieselben Läufe, und Produktdaten erscheinen nicht im Methodenrepository oder in Commits. Gleichzeitige Änderungen werden transaktional verarbeitet. Statusänderungen bleiben als Ereignisse erhalten. Bestehende Einträge werden nicht nachträglich in der Timeline umgeschrieben.

**Andere Klone, Rechner oder RE-Arbeitsplätze teilen dieses Journal nicht.** Für eine gemeinsame Liveansicht über mehrere Rechner braucht es später einen vereinbarten gemeinsamen Dienst oder einen Abgleich. Diese erste Version ist für parallele Sessions und Worktrees auf einem Arbeitsplatz ausgelegt.

Der HTTP-Server bindet ausschließlich an `127.0.0.1`, lädt keine externen Schriften oder Skripte und bietet nur lesende Endpunkte. Statusänderungen erfolgen lokal über den Helfer. Host- und Herkunftsprüfungen begrenzen Browserzugriffe von fremden Webseiten; dies ist keine Benutzeranmeldung oder Trennung verschiedener lokaler Benutzer. Nur kurze Auftragsangaben und Referenzen speichern, keine Tokens, vollständigen Prompts oder fachlichen Gesprächsprotokolle.

Nicht eingerichtet sind automatische Erkennung beliebiger Desktop-Sessions, nachträgliche Rekonstruktion fremder Läufe, ein zentraler Worker-Dispatcher, automatische GitLab-Kommentartrigger oder eine rechnerübergreifende Timeline. Die Oberfläche bleibt auch ohne registrierte Läufe nutzbar und zeigt dann ausdrücklich einen leeren Stand.
