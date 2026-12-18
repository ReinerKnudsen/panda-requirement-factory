# Linear als Feature-Quelle

Stand: 17. Dezember 2026. Linear ist neben GitLab eine zweite Quelle für Feature-Issues und deren Diskussion. Jedes Fachprojekt wählt genau eine Quelle. GitLab bleibt vollständig erhalten. Die Zulässigkeit von Linear gilt für eigene Projekte; siehe Q-009 in [memory.md](memory.md).

## Was gleich bleibt

Vorgang, Rollen, Phasenlabels und Startregeln aus [feature-vorgang.md](feature-vorgang.md) und [label-automatisierung.md](label-automatisierung.md) gelten unverändert. Die Issue-Beschreibung hält den Entwurf, Kommentare halten den Dialog. Ein nach Aktivierung neu menschlich gesetztes `RE-Eingang` startet einmalig den Analysten.

| GitLab | Linear |
| --- | --- |
| Projekt-URL `https://gitlab.example.test/gruppe/projekt` | Team-URL `https://linear.app/<workspace>/team/<KEY>` |
| Issue `#12` | Issue `<KEY>-12`; der Helfer erwartet nur die Nummer `12` |
| Projektbot mit `GITLAB_ANALYST_TOKEN` | App-Akteur einer Linear-OAuth-App mit `LINEAR_ANALYST_TOKEN` |
| [analyst_gitlab.py](.agents/skills/use-analyst/scripts/analyst_gitlab.py) | [analyst_linear.py](.agents/skills/use-analyst/scripts/analyst_linear.py) mit denselben Befehlen |
| Labelereignisse der Issues API | Issue-Historie (`addedLabelIds`, Akteur, Zeitpunkt) |

## Einrichtung

1. **Labels:** Im Team eine Label-Gruppe `RE-Phase` mit den sechs Labels `RE-Eingang`, `RE-Analyse`, `RE-Umfang-zur-Sichtung`, `RE-Umfang-bestaetigt`, `RE-Design` und `RE-QS` anlegen. Linear erlaubt je Gruppe nur ein Label am Issue; das passt zur Regel „genau ein Phasenlabel“. Workspace-Labels gleichen Namens werden ebenfalls erkannt; Teamlabels haben Vorrang.
2. **App-Akteur:** In Linear in den Workspace-Einstellungen (nicht im Team) unter API eine OAuth-App anlegen: nur „Application name“ (z. B. `RE-Analyst`) ausfüllen und „Client credentials“ einschalten; Redirect URIs, GitHub username, Public und Webhooks bleiben leer beziehungsweise aus. Ein Token mit `grant_type=client_credentials` und `scope=read,write` gilt 30 Tage und handelt als App, nicht als Person; siehe [Linear OAuth](https://linear.app/developers/oauth-2-0-authentication). Ein persönlicher API-Key wird abgelehnt, wie beim GitLab-Projektbot.
3. **Token ablegen:** `LINEAR_ANALYST_TOKEN=<token>` in die ignorierte `.env.analyst` des Fachprojekts schreiben, Rechte `600`. Nach 30 Tagen erneuern.
4. **Prüfen:** `python3 analyst_linear.py --project-root <checkout> --project-url https://linear.app/<workspace>/team/<KEY> check`.

## Automatischer Start

Mit `factory-source.json` im Fachprojekt (siehe [requirement-quellen.md](requirement-quellen.md)) braucht der Dispatcher nur `--project-root`. Der ältere Aufruf unten bleibt gültig: Der [Dispatcher](scripts/factory_dispatch.py) erkennt die Quelle am Helfer. Weil eine Linear-URL kein Git-Remote ist, wird das Repository des Fachprojekts mit `--repo-url` angegeben. Der Default-Branch kommt aus `origin/HEAD` des Checkouts.

```sh
python3 scripts/factory_dispatch.py --project-root /pfad/zum/fachprojekt \
  --project-url https://linear.app/<workspace>/team/<KEY> \
  --repo-url https://github.com/<owner>/<repo> \
  --analyst-helper /pfad/zum/analyst_linear.py scan
```

`init`, `scan` und `watch` verhalten sich wie bei GitLab. Ausgelöst wird nur ein Label, das ein menschlicher Akteur gesetzt hat. Labels von Apps, Automationen oder dem Analysten selbst starten nichts.

## Linear-MCP in Gesprächssessions

Im Dialog mit dem RE kann eine Session Linear auch über den Linear-MCP lesen, zum Beispiel Issues, Kommentare und Dokumente. Der MCP handelt mit der persönlichen Anmeldung. Schreibzugriffe des Analysten laufen deshalb weiterhin über den Helfer, damit Beiträge dem App-Akteur zugeordnet bleiben.

## Grenzen

- Wie bei GitLab gibt es keine atomare Versionsprüfung; die Session koordiniert Schreiber pro Issue.
- Die Zuordnung zwischen Linear-Team und Git-Repository prüft der Dispatcher nicht inhaltlich; sie folgt aus den angegebenen URLs.
- Ein Live-Durchlauf gegen Linear steht noch aus. Die Tests nutzen eine nachgebildete GraphQL-Antwort.
- GitHub Issues als dritte Quelle können denselben Weg nehmen: ein Helfer mit denselben Befehlen und `candidates`.
