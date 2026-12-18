# Requirement-Quellen: GitLab, GitHub Issues, Linear

Stand: 18. Dezember 2026. Ein Fachprojekt führt seine Feature-Issues in genau einer Quelle. Die Factory selbst kennt nur ihr eigenes kleines Modell; alles Quellenspezifische steckt in je einem Connector unter [`.agents/skills/use-analyst/scripts/factory_source/`](.agents/skills/use-analyst/scripts/factory_source/). Jira und Azure DevOps werden nicht betrachtet.

## Wie es zusammenhängt

```text
Factory (Rollen, Skills, Dispatcher)   kennt nur: Feature, Beitrag, Akteur, Phase, Phasenereignis
        |
factory_source (Kern)                  liest factory-source.json und .env.analyst, wählt den Connector
        |
  gitlab.py | github.py | linear.py    übersetzen je Quelle
```

Beispiel: Ein RE setzt in GitHub das Label `RE-Eingang` an Issue `#42`. Der GitHub-Connector meldet „Phase gesetzt, Feature 42, Akteur ist ein Mensch“. Der Dispatcher startet den Analysten genauso wie bei GitLab `#42` oder Linear `MAT-42`.

## factory-source.json

Die Initialisierung legt sie im Fachprojekt an; niemand muss sie von Hand bearbeiten. Sie enthält kein Geheimnis, nur den Namen der Variable in `.env.analyst`. JSON statt YAML, weil die Helfer nur die Python-Standardbibliothek nutzen.

```json
{
  "version": 1,
  "connector": "github",
  "url": "https://github.com/acme/webshop",
  "credentials": {"file": ".env.analyst", "token": "GITHUB_ANALYST_TOKEN"}
}
```

| Quelle | `url` | Tokenvariable | Zusatz |
| --- | --- | --- | --- |
| GitLab | Projekt-URL | `GITLAB_ANALYST_TOKEN` | |
| GitHub Issues | `https://github.com/<owner>/<repo>` | `GITHUB_ANALYST_TOKEN` | |
| Linear | `https://linear.app/<workspace>/team/<KEY>` | `LINEAR_ANALYST_TOKEN` | `repository`: Git-URL des Fachprojekts |

Die Initialisierung schreibt außerdem `.env.analyst.example` mit dem leeren Variablennamen und trägt `.env.analyst` in `.gitignore` ein. Bei GitHub kommt die Feature-Vorlage als `.github/ISSUE_TEMPLATE/feature.md` dazu.

## Technische Identität

| Quelle | Identität | Wie anlegen |
| --- | --- | --- |
| GitLab | Projektbot | Projekt → Settings → Access tokens, Name `RE-Analyst`, Scope `api` ([factory-start.md](factory-start.md)) |
| Linear | App-Akteur | OAuth-App mit Client Credentials ([linear-anbindung.md](linear-anbindung.md)) |
| GitHub | Maschinenkonto oder GitHub App | Repository in einer Organisation, Maschinenkonto ist Mitglied mit Rolle Write. Fine-grained Token des Maschinenkontos mit Resource owner = Organisation, nur dieses Repository, Berechtigungen Contents, Issues und Pull requests jeweils Read and write (Contents für den Push des Analysten-Branches). Ein Org-Owner gibt das Token unter Organization settings → Personal access tokens → Pending requests frei; jede spätere Änderung der Rechte ebenso. Klassische Tokens (`ghp_…`) lehnt der Helfer ab. Ein App-Installationstoken (`ghs_…`) gilt eine Stunde und muss außerhalb erneuert werden. |

Der Helfer kann bei GitHub ein Maschinenkonto technisch nicht von einer Person unterscheiden. Deshalb: ein eigenes Konto nur für den Analysten, kein persönlicher Token.

GitHub lässt Fine-grained Tokens nicht für Repositories zu, in denen das Konto nur Collaborator ist. Ein Repository unter einem persönlichen Konto reicht deshalb nicht: Lege es in einer (kostenlosen) Organisation an und erlaube dort unter Settings → Personal access tokens die Fine-grained Tokens.

## Ticketaufbau und Dialog

Alle Texte sind reiner Text; Listen sind einfache „- “-Zeilen.

```text
Anliegen
- Was soll erreicht werden, für wen, warum

=== RE-Entwurf (Factory) ===
Ziel
- ...
=== Ende RE-Entwurf ===
```

Den Teil über den Markierungen schreiben Menschen; die Factory ändert ihn nie. Der Befehl `draft` ersetzt nur den markierten Abschnitt oder hängt ihn an, wenn er fehlt.

Der Analyst stellt jede Frage als eigenen Kommentar mit Kennung, zum Beispiel `F2.1: Gilt die Regel auch für Retouren?`.

- GitLab und Linear: direkt im Thread der Frage antworten.
- GitHub: die Antwort mit der Kennung beginnen, `F2.1: Ja, aber nur innerhalb von 14 Tagen.` Mehrere Antworten in einem Kommentar, je Zeile eine Kennung.

## Befehle

```sh
python3 .agents/skills/use-analyst/scripts/analyst_source.py --project-root <checkout> check
python3 .agents/skills/use-analyst/scripts/analyst_source.py --project-root <checkout> dialog 12
python3 .agents/skills/use-analyst/scripts/analyst_source.py --project-root <checkout> draft 12 --body-file entwurf.txt --expected-version <version>
```

Der Dispatcher braucht nur noch den Checkout:

```sh
python3 scripts/factory_dispatch.py --project-root /pfad/zum/fachprojekt scan
```

Die älteren Aufrufe mit `--project-url` und `--analyst-helper` funktionieren weiter.

## Grenzen

- Keine Quelle bietet eine atomare Versionsprüfung; pro Feature schreibt eine Session.
- Ein Wechsel der Quelle eines laufenden Fachprojekts ist kein Ziel.
- Live-Durchläufe gegen Linear und GitHub stehen noch aus; die Tests nutzen nachgebildete Antworten.
