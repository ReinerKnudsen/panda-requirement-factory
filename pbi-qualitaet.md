# Qualitätsprofil für Akzeptanzkriterien und PBI Beschreibung

Dieses Profil beschreibt, wie Anforderungen als PBIs verständlich, fachlich prüfbar und im Zusammenhang bearbeitbar werden. Es ergänzt die Definition of Ready im [Playbook](playbook.md) und die [Abhängigkeitsführung](pbi-abhaengigkeiten.md).

## Bestätigte Vorgaben und Stand der Ausgestaltung

Der Nutzer bestätigte am 9. Dezember 2026:

- Akzeptanzkriterien beschreiben prüfbare fachliche Ergebnisse mit konkreten Beispielen und relevanten Grenzfällen.
- Jedes Kriterium beschreibt den fachlichen Sollzustand beziehungsweise das beobachtbare Sollergebnis, das für seine Erfüllung vorliegen muss. Auch ein weiterhin bestehender Zustand oder eine fachliche Ausgabe kann dieses Ergebnis sein.
- Kriterien müssen testbar sein; fachliche Testfälle sollen möglichst mitgeliefert werden.
- Kriterien beschreiben das erwartete Ergebnis positiv, statt lediglich festzuhalten, was nicht passiert. Fehler- und Berechtigungsfälle behalten dabei einen ausdrücklich beschriebenen Sollausgang.
- Wenn geeignet, werden sie als Given–When–Then formuliert. Eine unpassende Aussage wird nicht allein der Form wegen in ein Szenario gepresst.
- Akzeptanzkriterien enthalten keine technischen Umsetzungsvorgaben.
- PBI-Zuschnitt und PBI-Beschreibung sollen ausdrücklich definiert werden. Das zuvor verwendete Wort „entschieden“ war als „beschrieben“ gemeint und begründet keine zusätzliche Entscheidungs- oder Freigabestufe.
- Abhängigkeiten zwischen PBIs sollen deutlich erfasst und sichtbar gemacht werden.

Die folgenden Beschreibungsfelder und Zuschnitthinweise konkretisieren den Arbeitsentwurf. Sie sind keine Behauptung, dass der Nutzer jede Einzelformulierung bereits als persönlichen Maßstab bestätigt hat. Das Profil wird anhand konkreter guter und mangelhafter PBI-Beispiele weiterentwickelt. [DEC-010](decisions/DEC-010-pbi-qualitaet-und-abhaengigkeiten.md) hält die grundlegenden Vorgaben fest; [DEC-011](decisions/DEC-011-sollzustaende-und-testfaelle.md) ergänzt Sollzustand, Testfälle und positive Ergebnisbeschreibung.

## Fachliche Akzeptanzkriterien

| Prüfpunkt | Erwartung |
| --- | --- |
| Beobachtbares Ergebnis | Es ist erkennbar, wann ein Kriterium erfüllt oder verletzt ist. Vage Begriffe wie korrekt, schnell oder intuitiv werden fachlich konkretisiert. |
| Positiver Sollzustand | Der nach der beschriebenen Handlung erwartete Zustand oder Ausgang ist ausdrücklich benannt. Eine bloße Aussage über ausbleibende Vorgänge genügt nicht. |
| Testbarkeit und Testfälle | Die Bedingungen und das Sollergebnis lassen sich fachlich prüfen. Möglichst mitgelieferte Testfälle verweisen auf das jeweilige Kriterium; sie sind keine behaupteten Testergebnisse. |
| Benannte Bedingungen | Relevante Rolle, Ausgangslage, Eingabe, Zustand oder Auslöser sind verständlich. Die Erwartung gilt für genau diese Bedingungen. |
| Fachliche Begründung | Das Kriterium verweist auf Ergebnis, Regel, Modell oder bestätigte Entscheidung. Es fügt keine unbegründete neue Pflicht hinzu. |
| Konkrete Beispiele | Repräsentative Fälle zeigen Eingaben und erwartete Ergebnisse. Unbekannte Werte werden geklärt; illustrative Werte werden als Beispiele kenntlich gemacht. |
| Relevante Grenzen | Fachlich bedeutsame Rand-, Fehler- und Gegenfälle werden berücksichtigt. Nicht jede denkbare Kombination ist für jedes PBI erforderlich. |
| Eindeutige Modalität | Unterstützte Fähigkeit, Pflicht ihrer Nutzung und betrachteter Lieferumfang sind erkennbar. Zustandsabhängige Pflichten gelten nicht unbesehen schon bei Anlage. |
| Technische Freiheit | Frameworks, Tabellen, Klassen, interne Methoden, Infrastrukturprodukte oder Testbibliotheken werden nicht durch Akzeptanzkriterien vorgeschrieben. |
| Nachvollziehbarkeit | Jedes Kriterium hat eine stabile ID und bei Bedarf einen fachlichen Prüfansatz. Änderungen bleiben über Regeln und Decision Records nachvollziehbar. |

Technische Rahmenbedingungen und Architekturentscheidungen werden bei Bedarf separat dokumentiert und referenziert. Ihre fachlich beobachtbaren Auswirkungen können Teil der Abnahme sein. Beispielsweise sind eine fachliche Zugangsentscheidung oder eine messbare Antwortzeit beobachtbare Anforderungen; die Wahl einer Bibliothek ist eine Umsetzungsvorgabe. Qualitätsgrenzen brauchen fachlich begründete Werte und Messbedingungen, keine erfundenen Standardzahlen.

Für den Junior-Review hat der Nutzer am 11. Dezember 2026 ausdrücklich drei Prüfschwerpunkte ergänzt: offensichtliche Auslassungen, klare Unterscheidung von Fähigkeit und Pflicht sowie verständliche Konsequenzen nicht erfüllter Bedingungen. Eine Aussage wie „Der Wert muss definiert sein“ kann den fachlichen Anlass und die Folge offenlassen. Eine eindeutig formulierte Voraussetzung wie „Zum Speichern müssen dem Vorgang die benötigten Eingabedaten zugeordnet sein“ bindet die Handlung dagegen bereits an die Bedingung; ein zusätzlicher Negativsatz oder eine erfundene Fehlermeldung wird dadurch nicht erforderlich. Diese Formulierungen sind illustrative Beispiele, keine Produktvorgaben.

Fehlende Gegenoperationen oder Handlungsabschlüsse werden als mögliche Lücken angesprochen, etwa Hinzufügen ohne Entfernen oder Anlegen ohne verständliche Speicherung. Daraus folgt keine pauschale Pflicht zu sämtlichen CRUD-Funktionen, einem gesonderten Speicherschritt oder einer bestimmten Oberfläche. Ist die Funktion im beschriebenen Ablauf bereits enthalten oder eine Einschränkung fachlich begründet, wird keine zusätzliche Anforderung erfunden. Die konkrete Prüfanweisung steht im [Junior-Reviewverfahren](junior-review.md#bestätigte-prüfschwerpunkte-des-juniors).

## Ergänzende Maßstäbe zur Abstimmung

Über die ausdrücklich bestätigten Vorgaben hinaus schlagen wir diese Präzisierungen vor:

- **Eindeutigkeit und messbare Grenzen:** Fachbegriffe, Werte, Einheiten und gegebenenfalls Fristen sind so bestimmt, dass zwei Prüfende dieselbe Abnahmeentscheidung treffen können.
- **Geltungsbedingungen:** Rolle, Ausgangslage, Auslöser und relevante Lebenszyklusphase sind benannt. Ein Sollzustand wird nicht losgelöst davon für alle Situationen behauptet.
- **Einzeln prüfbarer Gegenstand:** Jedes Kriterium hat einen überschaubaren Prüfgegenstand. Mehrere zusammengehörige Beobachtungen eines Ergebnisses sind möglich; voneinander unabhängige Pflichten werden getrennt.
- **Passung und gemeinsame Abdeckung:** Jedes Kriterium gehört zum PBI-Ziel und zum vereinbarten Umfang. Gemeinsam decken die Kriterien die relevante Zusage widerspruchsfrei ab, ohne unbegründete zusätzliche Anforderungen einzuführen.

Diese Punkte konkretisieren vorhandene Arbeitsentwürfe und werden dem Nutzer zur Abstimmung vorgelegt. Sie werden nicht allein durch ihre Aufnahme als zusätzliche bestätigte persönliche Präferenzen ausgegeben. Die bereits bestätigte Fachlichkeit ohne technische Umsetzungsvorgaben gilt weiterhin.

## Geeignete Ausdrucksformen

Given–When–Then ist die bevorzugte Form für Abläufe. Auf Deutsch kann ein Kriterium Gegeben–Wenn–Dann verwenden. Berechnungsregeln können zusätzlich durch Ein-/Ausgabetabellen konkretisiert werden; eine Invariante kann als präzise Fachregel mit passenden Beispielen stehen. Entscheidend bleibt die prüfbare Aussage.

Rein illustratives Beispiel:

> **BEISPIEL-AK-01**  
> **Gegeben** ist ein Vorgang im Zustand Entwurf und eine Person ohne Freigaberecht.  
> **Wenn** diese Person die Freigabe anfordert,  
> **dann** lautet das Ergebnis der Freigabeanforderung Abgewiesen und der Vorgang befindet sich weiterhin im Zustand Entwurf.

Das Kriterium legt den beobachtbaren Ausgang fest. Berechtigung und Zustand benötigen im konkreten Produkt ihre fachliche Definition. Technische Umsetzung und automatisiertes Testwerkzeug werden damit nicht entschieden. Ein Prüfansatz darf den fachlichen Testfall erläutern; ausführbarer Testcode ist für die Requirements-Übergabe keine generelle Voraussetzung.

## Fachliche Testfälle mitliefern

Ein Testfall enthält einen Kriteriumsverweis, konkrete Ausgangslage und Eingaben, Handlung beziehungsweise Auslöser sowie das erwartete fachliche Ergebnis. Ein hinreichend konkretes Given–When–Then-Szenario kann bereits diese Funktion erfüllen. Separate Testfälle ergänzen etwa relevante Varianten und Grenzwerte; derselbe Inhalt muss nicht ohne Nutzen doppelt gepflegt werden.

Illustrativer Testfall zum obigen Kriterium:

| Angabe | Inhalt |
| --- | --- |
| Testfall und Kriterium | BEISPIEL-TF-01 prüft BEISPIEL-AK-01 |
| Ausgangslage | Ein Beispielvorgang hat den Status Entwurf. Die handelnde Beispielperson hat für ihn kein Freigaberecht. |
| Handlung | Die Person fordert die Freigabe dieses Vorgangs an. |
| Erwartetes Ergebnis | Ergebnis der Anforderung ist Abgewiesen; der Vorgang hat weiterhin den Status Entwurf. |
| Nachweisstand | Entworfener fachlicher Testfall, nicht als ausgeführt oder bestanden ausgewiesen. |

Ein Fehler- oder unerlaubter Fall wird damit weiterhin geprüft. Positive Ergebnisbeschreibung bedeutet nicht, solche Fälle auszuschließen. Bei einer erforderlichen unveränderten Datenlage wird die weiterhin erwartete fachliche Datenlage benannt. Es wird keine bloße Abwesenheit beliebiger Nebenwirkungen als ausreichender Nachweis behauptet.

## Arbeitsentwurf für den PBI Zuschnitt

Ein PBI beschreibt möglichst ein zusammenhängendes, abnehmbares fachliches Inkrement. Bevorzugte Schnittlinien können ein Anwendungsfall, eine fachliche Variante, eine Rolle, eine Regelgruppe oder ein klar abgegrenzter Lebenszyklusabschnitt sein. Eine Fähigkeit wird nach ihrem Ergebnis geschnitten, nicht automatisch in Oberfläche, Backend und Datenbank zerlegt.

Für jeden Zuschnitt werden folgende Fragen geprüft:

- Welches konkrete Ergebnis liefert das PBI, und worin liegt sein Nutzen?
- Welche Kriterien müssen gemeinsam erfüllt sein, damit dieses Ergebnis sinnvoll abgenommen werden kann?
- Ist der Umfang im Sinne des Playbooks innerhalb eines Sprints plausibel umsetzbar, oder werden mehrere Ergebnisse zusammengefasst?
- Lassen sich Varianten trennen, ohne wesentliche Teile einer vereinbarten Abnahme als scheinbar optionale Folgearbeit zu verstecken?
- Welche Vorleistungen bleiben tatsächlich nötig? Welche zusätzliche Kopplung entsteht nur durch den gewählten Zuschnitt?
- Ist ein technisches Befähigungs-PBI erforderlich, lässt sich dessen eigenes Ergebnis und seine Abnahme konkret benennen?

Abhängigkeiten sind nicht pauschal ein Fehler. Fachliche Abläufe können notwendige Reihenfolgen enthalten. Viele oder zyklische Abhängigkeiten sind jedoch ein Anlass, Zuschnitt, gemeinsame Regeln, Schnittstellen und Integration zu prüfen. Ein kleineres PBI gilt nicht schon deshalb als besser, wenn seine Beschreibung entscheidende Pflichten nur in andere PBIs verschiebt.

## Arbeitsentwurf für die PBI Beschreibung

Die [PBI-Vorlage](templates/pbi.md) bündelt die Angaben aus dem Playbook:

- Stabile ID, Titel, Stand und primäres Feature.
- Ergebnis, Nutzen, betroffene Rolle und fachlicher Kontext; eine User-Story-Form ist möglich, aber keine pauschale Pflicht.
- Enthaltener Umfang und klare Ausschlüsse.
- Betroffene Begriffe, Objekttypen, Regeln, Quellen und Decision Records.
- Akzeptanzkriterien mit Beispielen, relevanten Grenzen und fachlichem Prüfansatz.
- Explizite Verweise auf benötigte und gelieferte Vorleistungen nach dem Abhängigkeitsverzeichnis.
- Offene Questions, Reviewer-Befunde, getrennte Bewertung von Umsetzungsreife und Startbarkeit sowie bekannte Grenzen der Prüfung.

Gemeinsame Fachregeln werden referenziert, statt widersprüchlich in mehrere PBIs kopiert zu werden. Die PBI-Beschreibung muss mit ihren Referenzen ohne die vorbereitende Chatgeschichte verständlich sein. Produktabnahme bleibt am PBI; Tasks konkretisieren die Durchführung. Übergreifende Qualitätsmaßstäbe bleiben zentral referenziert, während die Akzeptanzkriterien die konkrete PBI-Abnahme beschreiben.

## Anwendungsbeispiel: Bestätigter Kern und offene Ausgestaltung

Erläuternder Arbeitsentwurf zur Erprobung, angeregt durch [FB-012](feedback/methodik/FB-012-bewertung.md). Das Beispiel führt keine zusätzliche bestätigte Methodenregel ein. Alle folgenden fachlichen Inhalte und die AN-ID sind rein illustrativ; sie belegen keinen Produktstand und legen keinen Eintrag in einem realen Annahmenregister an.

- **Im Beispiel bestätigter Kern:** Die fachlich zuständige Rolle sieht eine Übersicht der ihr zugeordneten Vorgänge.
- **AN-01 — Annahme; nur für diesen Beispielentwurf:** Wir setzen vorläufig voraus, dass die Übersicht zeitlich nach Eingang geordnet sein soll. Davon hängt die vorgeschlagene Reihenfolge der Darstellung ab.
- **Kriterienentwurf abhängig von AN-01:** In der Übersicht stehen Vorgänge mit späterem Eingang vor Vorgängen mit früherem Eingang. Die Behandlung gleicher Eingangszeitpunkte wäre bei Bedarf ebenfalls zu klären. Der Entwurf gilt noch nicht als bestätigte Vorgabe.

Der bestätigte Kern darf weiter beschrieben werden. Die Annahmenabhängigkeit steht als Entwurfsinformation unmittelbar am betroffenen Kriterium. Eine Aussage wie „gilt, falls AN-01 bestätigt wird“ beschreibt den Status der Anforderungsarbeit; sie ist keine fachliche Eintrittsbedingung, die das spätere System auswerten soll.

Eine stabile AN-ID allein erlaubt keine Ready-Bewertung. Ob die offene Ausgestaltung die Abnahme oder den Zuschnitt des gesamten PBI wesentlich beeinflusst, wird konkret geprüft. Ein möglicher eigenständiger Zuschnitt des Kerns braucht ein sinnvoll abnehmbares Ergebnis und einen geklärten Umfang. Bestätigung, Verwerfung oder Ersetzung der Annahme werden in den betroffenen Kriterien, Prüffällen und Referenzen nachvollzogen.

## Review und Weiterentwicklung

Das Review verwendet die bestätigten Vorgaben und kennzeichnet weitergehende Vorschläge als solche. Es prüft insbesondere versteckte technische Vorgaben in Akzeptanzkriterien, nicht belegte Pflichten, unklare Ergebnisschnitte und unsichtbare Vorleistungen. Ein fachlich gutes PBI kann noch auf eine Vorleistung warten. Ein allein fehlender Vorgängerabschluss beweist keine unklare Anforderung.

Bei der Erprobung werden konkrete Gegenbeispiele gesammelt: Welches Kriterium ließ zwei fachlich verschiedene Ergebnisse zu? Wo verdeckte ein Schnitt eine Pflicht? Welche Abhängigkeit wurde erst in der Umsetzung entdeckt? Aus diesen Fällen entstehen gezielte Profilpräzisierungen mit nachvollziehbarer Entscheidung.
