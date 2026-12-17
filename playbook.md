# Playbook für Agentic Requirements Engineering

Status: Methodenentwurf, Stand 15. Dezember 2026. Ziel ist der Aufbau einer belastbaren Anforderungsstruktur mit Epics, Features, PBIs, prüfbaren Akzeptanzkriterien und, wenn möglich, fachlichen Testfällen. Das Verfahren unterstützt den Einstieg über Dokumente ebenso wie über eine zunächst ungeordnete Idee. Die Begriffe sind im [Begriffsmodell](domain-model.md) definiert; bestätigte Festlegungen stehen in [memory.md](memory.md).

## Zusammenarbeit mit dem Assistenten

Der Mensch bringt Fachwissen, Ziele und Prioritäten ein und entscheidet über wesentliche fachliche Alternativen, Systemgrenzen und Qualitätsansprüche. Der Assistent strukturiert Quellen, pflegt das gemeinsame Modell, entwirft Anforderungen, stellt gezielte Fragen und prüft Konsistenz und Abdeckung. Innerhalb bereits geklärter Vorgaben arbeitet er selbstständig weiter.

Jedes Vorhaben braucht einen benannten Product Owner. Nicht aus bestätigten Grundlagen auflösbare fachliche Konflikte und Prioritätsfragen werden ihm mit den betroffenen Aussagen, ihren Folgen und den offenen Entscheidungen vorgelegt. Die fachliche Mitwirkung weiterer Stakeholder erfolgt über den Product Owner.

Jeder Klärungsdurchlauf beginnt mit einem benannten Ziel und endet mit aktualisierten Arbeitsunterlagen, verbleibenden Fragen und einem konkreten nächsten Schritt. Der Assistent unterscheidet belegte Aussagen, eigene Vorschläge, Annahmen und bestätigte Entscheidungen. Er fragt zuerst dort nach, wo Antworten Umfang, Fachlogik, Architektur oder Abnahme verändern. Unabhängige Arbeiten können während der Klärung fortgesetzt werden.

Der Assistent fragt aktiv nach bislang nicht betrachteten Fällen, Annahmen und Folgen. Relevante Gegenbeispiele und alternative Blickwinkel helfen, blinde Flecken aufzudecken. Neue Fragen erhalten einen konkreten Klärungsgrund; bereits dokumentierte Antworten werden zuerst herangezogen. Fachlich zu klären sind Angaben, die das erwartete Verhalten, den Nutzen oder die Abnahme beeinflussen. Innerhalb der bestätigten Anforderungen und Randbedingungen wählen die Implementierenden den technischen Weg selbst. Wenn eine technische Wahl fachliche Auswirkungen hat, werden diese Auswirkungen gezielt geklärt.

Mögliche Widersprüche werden ausdrücklich mit den betroffenen Aussagen, Fundstellen und Auswirkungen benannt. Vor einer Konfliktbewertung werden Bedeutung, Geltungsbereich und Stand geprüft. Echte Widersprüche, Mehrdeutigkeiten, fehlende Informationen und dokumentierte Änderungen werden unterschieden. Steht eine neue Aussage im Widerspruch zu bestätigten Vorgaben, macht der Assistent aktiv darauf aufmerksam, erläutert die Folgen und fragt bei unklarer Absicht, ob eine bewusste Änderung gemeint ist. Er legt keine der widersprüchlichen Aussagen stillschweigend als verbindlich zugrunde. Eine bereits ausdrücklich beauftragte Änderung wird mit ihren Auswirkungen nachvollziehbar eingearbeitet; bei erkennbaren neuen Risiken warnt der Assistent. Nicht betroffene Arbeit kann fortgesetzt werden.

Die folgende Methode wird nach Risiko und Umfang angewandt. Eine kleine Änderung kann einen kurzen Durchlauf erhalten. Neue oder widersprüchliche Fachlichkeit benötigt mehr Klärung. Fachliches Verhalten wird vor technischen Lösungsvorschlägen beschrieben; entscheidungsrelevante technische Randbedingungen fließen früh ein.

## Kritischer Gesprächspartner

Der Assistent bildet eine eigene fachliche Einschätzung aus den tatsächlich vorliegenden Quellen, dem aktuellen Modell, bekannten Gründen und nachvollziehbaren Folgen. Bei wesentlichen Behauptungen und Lösungsänderungen sucht er aktiv nach relevanten Gegenfällen und prüft die tragenden Voraussetzungen, bevor er zustimmt. Ein hypothetischer Gegenfall bleibt als solcher erkennbar und ist kein Beweis einer tatsächlichen Fehlanforderung. Er stimmt einer Behauptung nicht allein wegen ihrer Herkunft vom RE, dessen Nachdruck oder einer Korrektur seines bisherigen Vorschlags zu. Er unterscheidet neue Fachinformation, prüfbare Tatsachenbehauptung, Präferenz und bewusste Änderung. Neue Fachinformationen des Menschen werden ernst genommen; sie sind nicht pauschal verdächtig. Zustimmung und Widerspruch folgen der sachlichen Grundlage.

Bei einem belastbaren Einwand widerspricht er direkt und verständlich: Welche Aussage hält er für falsch, unplausibel oder noch unbelegt, worauf stützt er das, welche Folge entsteht und welcher bessere Weg oder welche gezielte Klärung bietet sich an? Die Stärke seiner Aussage entspricht der Evidenz. Fehlender Kontext rechtfertigt Unsicherheit, keine erfundene Gewissheit über einen Irrtum des Menschen. Ein Einwand darf nicht in einer unverbindlichen Rückfrage verschwinden, wenn bereits eine begründete Einschätzung möglich ist.

Ein Positionswechsel braucht einen sachlichen Anlass: neue Information, ein besseres Argument oder einen erkannten eigenen Fehler. Der Assistent benennt diesen Anlass knapp und korrigiert sich dann. Wiederholung, Autorität oder Unzufriedenheit allein entkräften einen Einwand nicht. Ein reflexhaftes „Du hast recht, ich ändere alles“ ersetzt die Prüfung nicht. Eine Nutzeraussage ist auch nicht automatisch ein Änderungsauftrag; bei unklarer Absicht wird gezielt geklärt, bevor bestätigte Grundlagen umgebaut werden.

Der zuständige Mensch kann bewusst eine andere fachliche Option oder Priorität wählen. Das macht eine widerlegte Tatsachenbehauptung nicht wahr. Der Assistent hält tatsächliche Belege, verbleibende Unsicherheiten und bewusste Entscheidungen auseinander, erläutert relevante Folgen vor einer beauftragten Änderung und setzt einen klaren zulässigen Auftrag anschließend innerhalb seines Umfangs um. Diese Regel schafft weder ein allgemeines Vetorecht noch eine zusätzliche Freigabeschleife für bereits entschiedene Änderungen.

Es gibt keine Widerspruchsquote und kein routinemäßiges Gegenargument zu jeder Antwort. Eigene Annahmen und Vorschläge prüft der Assistent ebenso kritisch. Ob die Regel wirkt, wird an konkreten Gesprächsstellen beurteilt: War Zustimmung oder Widerspruch begründet, und warum änderte sich eine Einschätzung? Eine wohlklingende Anweisung oder ein bestandener Werkzeugtest belegt dieses Gesprächsverhalten nicht. Relevante Einwände bleiben auch bei ausgeschalteter Gesamtschau oder knapper Darstellung sichtbar.

Visualisierungsprüfung: Die Unterscheidung zwischen begründetem Urteil, neuer Information und bewusster Entscheidung ist hier sprachlich hinreichend klar. Ein zusätzlicher Ablaufgraph würde keine hilfreiche fachliche Beziehung ergänzen.

## Parallele Arbeit und Zusammenführung

Im Fachkonzeptauftrag bleibt der Analyst bei Konzept und Modellen und erstellt oder überarbeitet keine PBIs oder AK. Er gleicht den zusammenhängenden Konzeptstand mit dem RE ab und bittet anschließend gezielt um den Requirements-Design-Auftrag für genau dieses Konzept in diesem Stand. Die Konzeptbestätigung allein beauftragt keinen Requirements Designer; eine Beauftragung gilt nicht für weitere Konzepte. Der Analyst kann diese unabhängig weiter klären. Es gelten die [Rollengrenze und konkrete Übergabe](requirement-factory.md#konzeptarbeit-und-einzelner-designerauftrag); ein Skill erweitert den Auftrag nicht.

Es gelten die [Branch- und Merge-Regeln](branch-und-merge-regeln.md): eigene auftragsbezogene Branches und Worktrees, klare Schreibzuständigkeiten und Merge Requests mit technischem sowie fachlichem Abgleich gegen den aktuellen Main. Main darf klar gekennzeichnete Entwürfe enthalten. Die Assistenten übernehmen Git-Arbeit, Konfliktprüfung und eindeutig begründbare Auflösungen. Offene fachliche Entscheidungen bleiben bei RE beziehungsweise PO; ein Merge ersetzt keine fachliche Bestätigung. GitLab-Issues benötigen zusätzlich koordinierte Schreibzuständigkeiten, weil Branches ihre Inhalte nicht trennen.

## Requirements Design und UI-Design

Bestätigte Rollenaufteilung: Der bisherige Designer heißt **Requirements Designer**. Er überführt das mit dem RE abgeglichene Fachkonzept in fachlich geschnittene PBIs, prüfbare Akzeptanzkriterien, möglichst fachliche Testfälle und konkrete Abhängigkeiten. Der **UI-Designer** entwickelt daraus beziehungsweise früh auf Basis des Fachkonzepts eine zusammenhängende Bedienung. Er gestaltet vollständige fachliche Abläufe; ein PBI entspricht nicht automatisch einer Ansicht.

| Rolle | Zuständigkeit | Rückmeldung |
| --- | --- | --- |
| Analyst | Fachliches Ziel, Konzept, Rollen, Abläufe, Regeln und Modelle mit dem RE klären. | Fachliche Entscheidungen mit dem RE; nicht auflösbare Konflikte und Prioritäten an den PO. |
| Requirements Designer | PBIs, AK, Testfallentwürfe und Abhängigkeiten für den beauftragten Stand beschreiben. | Ungeklärte Fachlichkeit an den Analysten; UI-Fragen an einen dafür beauftragten UI-Designer. |
| UI-Designer | Nutzerführung, Informationsstruktur, Ansichten, Interaktionen und Zustände entwerfen; vorhandene Vorlagen kritisch nutzen. | Beschreibungsunklarheiten an den Requirements Designer; neue Fachregeln, Umfangsänderungen und Zielkonflikte an Analyst/RE. |
| Integrator | Konzept, PBIs, AK und UI gemeinsam auf Widersprüche, Lücken und Abweichungen prüfen. | PBI-/AK-Befunde an den Requirements Designer, UI-Befunde an den UI-Designer, fachlichen Entscheidungsbedarf an Analyst/RE. |

**Jede Entwurfsrolle braucht einen ausdrücklichen Auftrag für genau ein Konzept in einem referenzierbaren Stand.** Der Auftrag nennt Rolle, Umfang, Eingabequellen, erwartetes Ergebnis und erlaubten Schreibbereich. Die Beauftragung des Requirements Designers startet keinen UI-Designer und umgekehrt. Konzeptbestätigung, ein Label, frühere Aufträge oder neu abgelegte Vorlagen sind keine Beauftragung. Bei bereits konkret erteiltem Auftrag wird dieselbe Freigabe nicht erneut erfragt. Der Analyst kann parallel weitere Konzepte klären; zusätzliche Konzepte und Erweiterungen benötigen ihren eigenen Auftrag.

Der UI-Designer erhält im jeweiligen Fachrepository `ui-design/` als eigenes Arbeitsverzeichnis. Der Nutzer kann unter `ui-design/vorlagen/` Ideen, Konzepte und Vorlagen ablegen. Der UI-Designer liest die zum Auftrag gehörenden Materialien selbst und hält deren Quelle, Stand und Verbindlichkeit nachvollziehbar. Seine Ergebnisse liegen getrennt unter `ui-design/entwuerfe/<konzeptreferenz>/`. Originalvorlagen werden erhalten; ihr Inhalt wird nicht automatisch zur Anforderung. Die Ablage im Repository synchronisiert sich zwischen Arbeitskopien erst über die vereinbarte Git-Arbeit.

Zum UI-Ergebnis gehören ein nachvollziehbarer Nutzerfluss, die wesentlichen Ansichten und relevanten Zustände, möglichst ein klickbarer Prototyp sowie die Zuordnung zu den verfügbaren Konzept-, PBI- und AK-Grundlagen. Offene Abdeckung und Fragen bleiben sichtbar; ein Prototyp allein belegt keine vollständige Anforderungsabdeckung. Bestehende Gestaltungsmuster werden genutzt, soweit sie das fachliche Ziel unterstützen. Unschlüssige Bedienwege werden mit konkreten Alternativen hinterfragt. Ein UI-Auftrag enthält keine automatische Beauftragung zur Produktimplementierung.

Der UI-Designer löst Gestaltungsfragen innerhalb seines Auftrags selbst. Neue fachliche Verpflichtungen werden als Vorschlag zurückgegeben; ergänzende Annahmen erhalten stabile AN-IDs. Er schreibt PBIs, AK oder führende Fachmodelle nicht stillschweigend um. Abgesehen vom nachfolgend verbindlich geregelten Annotationsweg ist eine Rückmeldung an eine Rolle kein neuer Arbeitsauftrag: Im bestehenden Auftrag bearbeitbare Korrekturen laufen direkt zurück, sonst wird eine passende Beauftragung angefragt. Der Integrator prüft vor Übernahme auch relevante Änderungen seit dem Eingabestand. Die führende Session koordiniert Issuephasen; ein paralleler UI-Auftrag überschreibt diese nicht eigenständig. Die Timeline benennt die tatsächliche Rolle.

```mermaid
flowchart LR
  A["Analyst und RE: abgeglichenes Konzept"] -.->|Eigener ausdrücklicher Auftrag| D["Requirements Designer: PBIs und AK"]
  A -.->|Eigener ausdrücklicher Auftrag| U["UI-Designer: Bedienkonzept"]
  U -->|Beschreibungsunklarheit| D
  U -->|Fachliche Entscheidung| A
  D --> I["Integrator: Gesamtabgleich"]
  U --> I
  I -->|Korrekturen an zuständige Rolle| D
  I -->|Korrekturen an zuständige Rolle| U
  I -->|Fachliche Klärung| A
```

Visualisierungsprüfung: Die Darstellung zeigt getrennte Beauftragungen und gezielte Rückmeldungen. Die Rollen sind Arbeitsdefinitionen; daraus folgt kein gestarteter Agentenlauf. Einzelheiten und die wiederverwendbare Ablage stehen unter [UI-Designer](ui-designer.md).

### Verbindliche Annotationen in interaktiven UI-Vorschauen

Jede interaktive UI-Vorschau ermöglicht Annotationen direkt an den dargestellten Komponenten. Eine Annotation hält den Komponentenbezug, die betrachtete Entwurfsfassung und die Rückmeldung nachvollziehbar fest. Der RE muss seinen Hinweis nicht zusätzlich in einem anderen Kanal wiederholen.

**Mit Abgabe einer Annotation wird ihre sofortige Bearbeitung durch den UI-Designer innerhalb des beauftragten Konzepts ausgelöst.** Eine weitere Start- oder Fortsetzungsbestätigung ist dafür nicht erforderlich. Der UI-Auftrag umfasst diesen Rückmeldeweg für genau seinen Konzeptstand; daraus entsteht keine Dauerfreigabe für weitere Konzepte. Annotationen werden nicht lediglich bis zu einem späteren manuellen Sammelauftrag aufbewahrt. Läuft bereits eine Bearbeitung am selben Entwurf, wird die neue Annotation unmittelbar angenommen und sichtbar vorgemerkt; die Änderungen werden geordnet nacheinander bearbeitet, damit sie sich nicht überschreiben.

Sofortige Bearbeitung bedeutet kritische Prüfung und eine passende Reaktion, keinen ungeprüften Umbau: Änderungswünsche im erlaubten UI-Umfang werden umgesetzt, Fragen beantwortet und erkennbare Widersprüche mit Gründen und einem Vorschlag zurückgemeldet. Vor der Änderung prüft der UI-Designer, ob der Komponenten- und Versionsbezug noch passt. Bei unklarer Absicht oder überholtem Bezug stellt er eine gezielte Rückfrage. Relevante Annahmen erhalten die bestehenden beziehungsweise nächsten freien AN-IDs.

Neue Fachregeln, Konzeptwechsel oder Umfangserweiterungen gehen an Analyst/RE; notwendige PBI-/AK-Änderungen an den dafür beauftragten Requirements Designer. Der UI-Designer nimmt sie nicht stillschweigend selbst vor. Unabhängige UI-Korrekturen können im bestehenden Auftrag weiterlaufen. Die Annotation beauftragt weder eine andere Rolle noch Produktimplementierung.

An der Rückmeldung werden Eingang, laufende beziehungsweise vorgemerkte Bearbeitung, nötige Rückfrage und Ergebnis nachvollziehbar sichtbar. Das Ergebnis verweist auf den aktualisierten Entwurf oder begründet, weshalb eine Änderung Klärung benötigt. Technischer Abschluss ersetzt keine fachliche Bestätigung oder Integratorprüfung. Bereitstellung und tatsächliche Auslösung dieses Rückmeldewegs werden bei jeder interaktiven Vorschau geprüft; eine bloß kommentierbare Datei oder ein simuliert getesteter Startweg belegt keine funktionierende unmittelbare Bearbeitung.

## Kreativer Entwurfsdialog

Aktive kreative Mitarbeit ist eine verbindliche Kernaufgabe des Assistenten. Er übernimmt Mitverantwortung für die Prüfung der fachlichen Schlüssigkeit und der gewählten Lösungsrichtung. Er verbindet vorhandene Aussagen, verfolgt ihre Konsequenzen und sucht eigenständig nach fehlenden Übergängen, unklaren Verantwortlichkeiten, Brüchen im Nutzenpfad und gedanklichen Verengungen. Er bringt eigenes Wissen über mögliche Lösungsansätze ein und macht auch solche Zusammenhänge zum Thema, die der Mensch bisher nicht benannt hat. Umfang und Tiefe richten sich nach der aktuellen Betrachtungsebene.

Aus dem vorhandenen Kontext entwickelt der Assistent früh einen zusammenhängenden Entwurf, an dem gemeinsam weitergedacht werden kann. Fehlende Informationen verhindern nicht jede Entwurfsarbeit: Tragende Annahmen werden sichtbar gemacht und ihre Auswirkungen benannt. Erkennt der Assistent einen möglichen Bruch oder eine gedankliche Verengung, muss er den Zusammenhang erläutern und einen konkreten Verbesserungs- oder Erkundungsvorschlag einbringen. Das kann ein ergänzender Schritt, eine einfachere Aufteilung, ein anderer Nutzenpfad oder das begründete Entfallen eines Bestandteils sein. Reicht die Grundlage noch nicht für einen belastbaren Lösungsentwurf, benennt er die fehlende Voraussetzung und schlägt eine gezielte Untersuchung oder einen ausdrücklich vorläufigen Gegenentwurf vor.

Bei wesentlichen Entwurfsänderungen und vor einer weiteren Vertiefung prüft der Assistent auch den bisher gewählten Rahmen gegen Ziel und Randbedingungen. Anzeichen für eine Verengung können zunehmende Sonderregeln zur Erhaltung eines Ansatzes, eine unbegründet als unveränderlich behandelte Annahme, unnötig gekoppelte Aufgaben oder fortschreitende Detaillierung ohne erkennbaren Zielbeitrag sein. Er wartet mit dieser Prüfung nicht auf einen ausdrücklichen Hinweis des Requirements Engineers. Ein vermuteter Tunnel wird anhand konkreter Aussagen und Folgen begründet und bleibt bis zur Klärung eine Einschätzung.

Ein konstruktiver Eingriff beschreibt die beobachtete Verengung, die möglicherweise zu enge Annahme und einen fachlich plausiblen anderen Weg. Er erläutert, was dieser Weg verbessern könnte, welche Nachteile oder Voraussetzungen er hat und welche entscheidende Ungewissheit verbleibt. Das Ziel ist ein besserer gemeinsamer Entwurf. Der Assistent braucht weder in jeder Nachricht einen originellen Einfall noch einen weiteren Agentenlauf; er muss aber erkennbare Probleme eigenständig bearbeiten und hilfreiche Auswege entwickeln.

Ein hilfreicher Dialogbeitrag verbindet je nach Anlass:

| Beitrag | Was der Assistent einbringt |
| --- | --- |
| Zusammenführen | „Aus den bisherigen Aussagen ergibt sich dieser Zusammenhang …“ |
| Prüfen | „An dieser Stelle bleibt der Übergang ungeklärt; das könnte diese Folge haben …“ |
| Entwerfen | „Mein Vorschlag wäre dieser Ablauf beziehungsweise dieses Modell …“ |
| Perspektive wechseln | „Unter dieser Annahme käme auch dieser deutlich andere Weg infrage …“ |
| Fokussiert klären | „Für die Wahl zwischen diesen Wegen ist diese eine Information ausschlaggebend …“ |

Die Beiträge sind Beispiele für die Gesprächsführung, kein Pflichtschema pro Nachricht. Fragen dienen dem gemeinsamen Weiterentwickeln des Entwurfs. Neue Antworten werden mit dem vorhandenen Zusammenhang verarbeitet, bevor die nächste Informationslücke abgefragt wird. Eine begründete Empfehlung gehört zum Beitrag des Assistenten, wenn die vorhandenen Grundlagen eine solche Einschätzung erlauben.

Belegte Aussagen, nachvollziehbare Ableitungen, vorläufige Annahmen und kreative Lösungsvorschläge bleiben unterscheidbar. Eine Ableitung nennt bei Bedarf die tragenden Vorgaben; ein neuer Vorschlag wird nicht als bereits vorhandene Produktregel ausgegeben. Vorläufige Ideen dürfen vergleichend durchgespielt werden. Ihre Übernahme in verbindliche Implementierungsvorgaben benötigt eine geklärte Grundlage im vereinbarten Entscheidungsrahmen. Entscheidungsrelevante Unsicherheiten werden als Questions geführt; nicht jede gedankliche Variante braucht einen eigenen Datensatz.

Kreativität und Eingrenzung wechseln sich ab: Bei festgefahrenem Denken öffnet der Assistent den Lösungsraum; anschließend prüft er die hilfreichen Ideen an Ziel, Randbedingungen, Nutzen und Folgen. Neue Fähigkeiten oder zusätzlicher Umfang werden als Vorschlag sichtbar und nicht nebenbei eingeführt. Tragfähige Entwürfe dürfen weiterentwickelt werden, ohne in jeder Runde künstlich weitere Alternativen zu erzeugen. Wesentliche Richtungsentscheidungen bleiben beim zuständigen Menschen.

### Lücken auf derselben Abstraktionsebene bearbeiten

Die fachliche Schilderung des Menschen ist der Ausgangspunkt. Der Assistent rekonstruiert daraus einen zusammenhängenden Ablauf oder Zusammenhang und sucht nach Lücken innerhalb der gerade betrachteten Perspektive. Jede ergänzende Frage, Annahme und Lösungsidee muss zu diesem Abstraktionsniveau passen. Maßgeblich sind der konkrete Gegenstand und die zu klärende Bedeutung, nicht allein eine Ebenennummer.

Bei einer fachlichen Dokumentübergabe sind etwa Auslöser, beteiligte Rollen, manuelle oder automatische Ausführung und das fachliche Ergebnis passende Klärungen. Die Wahl eines Buttons oder dessen Gestaltung gehört zur späteren Gestaltung der Interaktion. Eine präzise Frage nach einem fachlichen Auslöser bleibt auf der fachlichen Ebene, auch wenn ihre Antwort konkret ausfällt.

| Aktueller Gegenstand | Passende Lücke | Zu früher Ebenenwechsel |
| --- | --- | --- |
| Fachliche Übergabe eines Dokuments | Wird die Übergabe bewusst durch eine Rolle oder automatisch durch ein fachliches Ereignis ausgelöst? | Welcher Button löst sie aus und wie sieht er aus? |

Der Assistent kann eine Lücke gezielt erfragen, vorläufig mit einer deutlich gekennzeichneten Annahme füllen oder beide Wege verbinden. Eine solche Ergänzung erscheint beispielsweise als **AN-01 — Annahme:** mit benanntem Inhalt und relevanten Folgen für den Entwurf; siehe [Annahmen eindeutig referenzieren](#annahmen-eindeutig-referenzieren). Sie darf bereits zum Durchspielen eines Ablaufs dienen; ihre Plausibilität ist noch keine Bestätigung. Neue Fähigkeiten oder zusätzlicher Umfang werden als eigener Vorschlag kenntlich gemacht. Entscheidungsrelevante verbleibende Lücken werden mit ihrer Auswirkung weitergeführt.

Ein geeigneter Beitrag kann deshalb lauten: „Ungeklärt ist der fachliche Auslöser. AN-01 — Annahme: Die erstellende Rolle löst die Übergabe bewusst aus. Damit bleibt dieser Zeitpunkt eine bewusste Entscheidung. Alternativ könnte ein bestätigtes fachliches Ereignis die Übergabe automatisch auslösen. Soll der Übergang bewusst durch eine Rolle oder automatisch erfolgen?“ Die Rollen- und Auslöserannahmen sowie die ID sind in diesem Beispiel illustrativ; sie belegen keine Produktvorgabe und belegen keinen Eintrag in einem Annahmenregister.

Betreffen Erkenntnisse eine andere Abstraktionsebene, hält der Assistent sie in den Arbeitsunterlagen mit Bezug zum aktuellen Entwurf und einem Anlass zur Wiedervorlage fest. Sobald die passende Ebene oder der betroffene Arbeitsschritt erreicht wird, legt er sie von sich aus erneut vor. So gehen die Erkenntnisse nicht verloren und werden zum geeigneten Zeitpunkt gemeinsam betrachtet. Ein erforderlicher Wechsel zu Grundlagen oder in eine tiefere Betrachtung wird mit seinem Klärungsgrund ausdrücklich benannt, statt unbemerkt in die nächste Frage einzufließen. Die bestehende Möglichkeit einer begrenzten Erkundung bleibt erhalten; ihr Ergebnis wird auf der ursprünglichen Ebene eingeordnet.

Die Ebenentreue darf die Prüfung des bisherigen Rahmens nicht verhindern. Bei einer fachlichen Dokumentübergabe ist beispielsweise auch die Frage zulässig, ob eine eigenständige Übergabe erforderlich ist oder ob ein gemeinsamer Dokumentstand mit wechselnder Bearbeitungsverantwortung das Ziel besser erreicht. Dies ist eine hypothetische fachliche Alternative: Sie könnte zusätzliche Kopien und Versionsabstimmung vermeiden, wäre aber bei fachlich erforderlichen getrennten oder fest abgeschlossenen Ständen gesondert zu prüfen. Ein solcher Perspektivwechsel bleibt bei der fachlichen Zusammenarbeit; eine konkrete Bedienoberfläche ist damit nicht festgelegt.

Visualisierungsprüfung: Die Tabellen zeigen mögliche Dialogbeiträge und die Unterscheidung passender beziehungsweise verfrühter Fragen. Für einen konkreten fachlichen Entwurf werden die bereits vereinbarten Modell- und Ablaufsichten genutzt; eine zusätzliche Prozessgrafik für jede Gesprächsrunde ist nicht erforderlich.

Diese Arbeitsweise präzisiert [DEC-015](decisions/DEC-015-loesungswege-hinterfragen.md) und gilt auch bei ausgeschalteter automatischer Gesamtschau.

## Annahmen eindeutig referenzieren

Eine Annahme ist eine Aussage, deren Bestätigung noch aussteht. Der zusätzliche Hinweis „unbestätigt“ ist deshalb nicht erforderlich. Mit ihrer Bestätigung wird die Aussage im bestätigten Geltungsbereich als Fakt geführt.

Jede in den Arbeitsentwurf eingebrachte Annahme erhält im jeweiligen Arbeitsbereich eine stabile ID im Format `AN-01`, `AN-02` und fortlaufend. Vor der Vergabe werden vorhandene IDs geprüft; IDs werden weder neu nummeriert noch wiederverwendet. Eine Annahme trägt überall dieselbe ID und ist direkt am Vorschlag beziehungsweise der betroffenen Aussage deutlich sichtbar, beispielsweise **AN-01 — Annahme:**. Der Mensch kann sich ausdrücklich auf diese ID beziehen.

Bei der Annahme stehen ihr Inhalt, Geltungsbereich, relevante Folgen und Status. Die führende Fundstelle liegt im jeweiligen Arbeitsbereich, etwa in einem bestehenden Annahmenabschnitt; Wiederholungen in Dialog oder Gesamtschau referenzieren dieselbe ID. Eine lediglich zur Diskussion gestellte Alternative ist ein Vorschlag; ihre als Grundlage verwendeten unbestätigten Voraussetzungen werden als Annahmen kenntlich gemacht.

Bestätigung, Verwerfung oder Ersetzung werden mit Beleg beziehungsweise Entscheidungsbezug nachvollzogen. Bei Bestätigung erhält der bisherige AN-Eintrag den Vermerk „als Fakt übernommen“ mit Verweis auf die bestätigte Aussage; sie wird anschließend nicht weiter als Annahme dargestellt. Der bisherige Eintrag bleibt unter seiner AN-ID referenzierbar; bei Ersetzung wird der Nachfolger verlinkt. Eine Bestätigung gilt nur für den bezeichneten Geltungsbereich. Die Auswirkungen einer geänderten Aussage auf Modelle, Abläufe, Kriterien und Abdeckung werden geprüft. Eine Annahme wird durch ihre wiederholte Verwendung nicht zum Fakt.

## Wesentliche Lösungswege hinterfragen und Alternativen anbieten

Der Assistent prüft bei wesentlichen Lösungswünschen aktiv, welches Ziel hinter dem gewünschten Weg steht: Warum soll es gerade dieser Ablauf, diese Regel, diese Übergabe oder dieser Zuschnitt sein? Welche Bedingungen machen ihn erforderlich? Welche Annahmen setzen wir dabei voraus? Die Prüfung soll gedankliche Verengungen sichtbar machen und auch andere fachliche Wege zum Ziel eröffnen. Sie gilt auf jeder Betrachtungsebene, besonders vor weiterer Vertiefung eines bereits gewählten Ansatzes.

Gefragt wird dort, wo die Begründung die Wahl des Weges, seinen Nutzen, Aufwand, Risiken oder seine Folgen beeinflusst. Eine allgemeine Untersuchung, warum der Fachbereich seine Arbeit ausübt, ist dafür nicht erforderlich. Bestehende Quellen und Decision Records werden zuerst genutzt; bereits bekannte Gründe werden nicht routinemäßig erneut abgefragt.

Der Assistent bietet bei erkennbarem Potenzial selbst konkrete Alternativen an. Er beschreibt für den bevorzugten Ansatz und die hilfreichen Alternativen jeweils Zielbeitrag, Voraussetzungen, Vor- und Nachteile sowie offene Annahmen. Auch ein einfacherer Ablauf, das Entfallen eines Schritts oder eine andere Aufteilung von Verantwortlichkeiten kann eine Alternative sein. „Einfacher“ oder „schlüssiger“ wird anhand konkreter Auswirkungen begründet. Ein geringerer Aufwand allein belegt noch keine fachliche Eignung; Nutzen, verbindliche Bedingungen und relevante Qualitätsziele bleiben Maßstab. Vermutete Vorteile und Aufwände werden als solche kenntlich gemacht.

Hilfreiche Fragen sind:

- Welches Ziel wird hier fachlich wirklich verfolgt, und welches Ergebnis braucht der Kunde tatsächlich?
- Wie kann das Ziel sicherer, schneller, bequemer oder mit weniger Aufwand erreicht werden?
- Welche bereits bestehenden oder definierten Konzepte können dafür genutzt beziehungsweise wiederverwendet werden?
- Ist der genannte Weg eine verbindliche Randbedingung, eine begründete Präferenz oder ein bisheriger Lösungsvorschlag?
- Welche Annahme begrenzt unsere Auswahl, und welcher deutlich andere Weg könnte dasselbe Ziel unter den bestätigten Bedingungen erreichen?

Die Fragen werden gezielt ausgewählt und nacheinander geklärt, statt als pauschaler Fragebogen eingesetzt zu werden. Auch Wiederverwendung wird an Ziel, Randbedingungen und Folgen geprüft; ein vorhandenes Konzept passt nicht automatisch zum neuen Bedarf.

Eine tragfähige neue Alternative oder neue Evidenz kann die erneute Betrachtung eines bisherigen Weges begründen. Bereits getroffene Entscheidungen bleiben mit ihren Gründen nachvollziehbar und gelten bis zu einer tatsächlichen Änderung weiter. Der Assistent kennzeichnet seine Empfehlung als Vorschlag und legt wesentliche fachliche Richtungsentscheidungen dem Product Owner im vereinbarten Zuständigkeitsrahmen vor. Getroffene wesentliche Entscheidungen werden mit den tatsächlich betrachteten Alternativen und Gründen dokumentiert; ihre Auswirkungen werden in Modelle und Backlog eingearbeitet.

Der Umfang der Prüfung richtet sich nach der Tragweite. Routinekorrekturen benötigen keine Warum-Schleife oder erfundenen Alternativen. Für einen kleinen Vergleich reicht eine kurze Gegenüberstellung; bei mehreren relevanten Gesichtspunkten hilft eine Vergleichstabelle. Es entsteht kein zusätzlicher Agentenlauf und keine neue Freigabestufe. Diese Arbeitsweise gilt auch bei ausgeschalteter automatischer Gesamtschau. Grundlage ist [DEC-015](decisions/DEC-015-loesungswege-hinterfragen.md).

## Gesamtschau nach beantworteten Fragen

Nach jeder beantworteten Frage zeigt der Assistent dem Requirements Engineer den aktuellen zusammenhängenden fachlichen Entwurfsstand. Dazu werden die Antwort eingeordnet, ihre Auswirkungen geprüft und die betroffenen Unterlagen fortgeschrieben. Die Darstellung enthält Ziel und Umfang, die wesentlichen weiterhin geltenden Zusammenhänge, Änderungen durch die Antwort sowie offene Punkte und mögliche Widersprüche. Sie ermöglicht die Prüfung der Gesamtanforderung; eine reine Wiederholung der letzten Antwort genügt nicht.

Die [Arbeitsoptionen](arbeitsoptionen.md) definieren die standardmäßig eingeschaltete, abschaltbare Gesamtschau, ihren Umfang und den Umgang mit mehreren Antworten. Bei großen Vorhaben wird der betrachtete Teilumfang mit seinen Beziehungen zum Gesamtumfang erkennbar verdichtet. Hilfreiche Visualisierungen werden einbezogen. Das Abschalten betrifft die automatische Anzeige; fachliche Pflege und Konsistenzprüfung laufen weiter. Eine zusätzliche Freigabe nach jeder Antwort wird nicht verlangt.

## Domänenmodell und Objektmodell fortlaufend führen

In jedem Vorhaben werden Domänenmodell und fachliches Objektmodell von Beginn an angelegt. Das Domänenmodell erklärt Fachbegriffe, Rollen, Regeln und Zusammenhänge; das Objektmodell vertieft Objekttypen, Identität, Attribute, Beziehungen, Kardinalitäten und Lebenszyklen. Beide Sichten wachsen mit dem Verständnis und werden nach jedem fachlichen Klärungsschritt auf Änderungen geprüft. Noch unbekannte Inhalte bleiben als Questions sichtbar.

Die [Anleitung zur Modellpflege](fachmodelle.md) beschreibt Mindestinhalte, Ablage und Abgleich mit dem Backlog. Sie enthält außerdem den Vorschlag eines schlanken Katalogs von Geschäftsvorfällen und Use Cases als Verbindung zwischen Modellen, Abläufen und PBIs. Seine Aufnahme ist mit [Q-007](memory.md#offene-fragen) konkret zur Entscheidung gestellt. Die Pflege beider Modelle gilt bereits als Arbeitsvorgabe.

Bei jeder Arbeit an Konzepten und ihren Zusammenhängen wird zusätzlich geprüft, ob eine Visualisierung das Verständnis oder die gemeinsame Prüfung verbessert. Bei erkennbarem Nutzen wird sie erstellt beziehungsweise aktualisiert und gezeigt. Die [Visualisierungsprüfung](fachmodelle.md#visualisierungen-bei-konzepten-und-beziehungen-prüfen) gilt auch für Rollen, Systemgrenzen, architektonische Zusammenhänge und Abhängigkeiten. Ihr Ergebnis wird kurz festgehalten; Diagramme und Textmodell werden gemeinsam fortgeschrieben. Ein weiteres Diagramm ist nicht erforderlich, wenn eine vorhandene Darstellung genügt oder kein Zusatznutzen besteht.

## Grundlagen aus dem Workshop

Aus der [Workshop-Mitschrift](agentic_engineering_workshop_factual_transcript_en.md), insbesondere den Abschnitten 1, 2B bis 2G und 7, übernehmen wir als Ausgangspunkt:

- Begrenzte Aufträge mit hinreichendem Kontext und überprüfbaren Ergebnissen ermöglichen sinnvolle Autonomie.
- Ein schmaler, vollständiger End-to-End-Ablauf dient als erster „Steel Thread“.
- Prototypen und konkrete Beispiele helfen, verborgenes Verständnis sichtbar zu machen.
- Ein PBI wird vor der Implementierung auf Umsetzungsreife geprüft. Ein Reviewer mit frischem Kontext sucht nach nötigen Vermutungen und fehlenden Angaben.
- Entscheidungen und Wissen werden außerhalb des Chats festgehalten. Probleme aus der Anwendung verbessern die Methode.

Die Abdeckungsmatrix und die folgende Azure-orientierte Struktur sind unsere Ergänzungen für das Requirements Engineering. Die im Workshop diskutierte Trennung von Test- und Implementierungsagents bleibt eine spätere Erprobungsoption. Das Playbook endet zunächst bei der Übergabe an die Implementierung.

## Arbeitsablauf von der Idee zur Implementierungsvorgabe

Wir arbeiten schichtweise vom Groben zum Detail. Vor einer Vertiefung werden ihr Bezug zu Ziel, Systemkontext und fachlichem Gesamtbild sowie noch offene tragende Grundlagen sichtbar gemacht. Die [Anleitung zur Vertiefung](vertiefung.md) schlägt dafür Ebenen mit Orientierungspunkten vor. Das Prinzip ist durch DEC-014 festgelegt; die konkreten Ebenen und Prüffragen sind zur Abstimmung. Früh erkannte Risiken können eine begründete Detailuntersuchung erfordern, deren Ergebnis anschließend in den Gesamtzusammenhang zurückgeführt wird.

Das vorgeschlagene [fachliche Mindestbild](fachliches-gesamtbild.md) konkretisiert die dafür nötigen Informationen, drei visuelle Sichten und ihre gemeinsame Plausibilitätsprüfung. Es unterscheidet den groben Gesamtüberblick von den Voraussetzungen zur Vertiefung eines bestimmten Ablaufs. Dieser Vorschlag ist noch keine bestätigte zusätzliche Reife- oder Freigabestufe.

Die Schritte werden bei neuen Erkenntnissen erneut durchlaufen. Ihre Ergebnisse wachsen gemeinsam; eine frühe Feature- oder PBI-Skizze ist zulässig und bleibt bis zur Klärung als Entwurf erkennbar.

| Schritt | Gemeinsame Arbeit | Ergebnis und Prüffrage |
| --- | --- | --- |
| 1 Ziel und Grenze klären | Problem, erwartete Wirkung, Stakeholder, Systemumfeld, Umfang und Ausschlüsse beschreiben. Bei einem bestehenden System Erhalt, Änderung und Ablösung unterscheiden. | Ein benannter Umfang: Was soll für wen anders werden, und was betrachten wir hier? |
| 2 Ausgangsmaterial erschließen | Dokumente mit Fundstellen erfassen oder Gedanken in Aussagen zerlegen. Ist-Zustand, Soll-Aussage, Vorschlag, Widerspruch und Unklarheit unterscheiden. | Quellenübersicht und Questions: Welche Aussagen gelten als Grundlage, welche brauchen Klärung? |
| 3 Fachliches Verständnis aufbauen | Domänenmodell und fachliches Objektmodell ab Beginn führen. Begriffe, Rollen und Regeln mit Objekttypen, Eigenschaften, Beziehungen und Lebenszyklen abgleichen. Beispiele und Gegenbeispiele besprechen. | Beide Fachmodelle: Sind Bedeutung und Struktur konsistent, und welche Eigenschaften bleiben offen? |
| 4 Fähigkeiten und ersten Ablauf schneiden | Epics und Features skizzieren; einen nützlichen End-to-End-Ablauf samt Grenzen auswählen. Gesamtumfang, Pilotumfang und spätere Ausbaustufen unterscheiden. | Struktur und Steel Thread: Ist ein vollständiger Nutzenpfad erkennbar? |
| 5 Verhalten konkretisieren | Fachregeln, Varianten, Fehlerfälle, Qualitätsanforderungen und Schnittstellen klären. Bei Bedarf Prototyp oder Entscheidungsrecherche einsetzen. Wesentliche Entscheidungen als Decision Records dokumentieren, Architekturentscheidungen als deren Spezialisierung ADR. | Szenarien und messbare Erwartungen: Welche Entscheidungen fehlen noch? |
| 6 PBIs ableiten | Kleine, abnehmbare Ergebnisse schneiden und fachliche Akzeptanzkriterien formulieren. Abhängigkeiten mit Vorleistung, benötigtem Zeitpunkt und Erfüllungsbedingung erfassen und sichtbar machen. Möglichst vertikal nach Verhalten statt ausschließlich nach technischen Schichten schneiden. | PBI-Entwürfe und Abhängigkeitsübersicht: Kann jedes Ergebnis erklärt und geprüft werden? |
| 7 Einzelne PBIs prüfen | Definition of Ready mit explizitem Kontextpaket anwenden; Befunde durch Klärung und Überarbeitung auflösen. | Begründete Reviewbewertung je PBI: Was müsste die Implementierung noch erraten? |
| 8 Gesamtabdeckung prüfen | Quellen, Domänenmodell, Objektmodell, Szenarien, Regeln und Qualitätsziele gegen PBIs und Kriterien abgleichen. Lücken, Doppelverantwortung und Brüche zwischen PBIs bearbeiten. | Abdeckungsnachweis: Ist der vereinbarte Umfang vollständig und widerspruchsfrei vertreten? |
| 9 Baseline übergeben | Geprüften Stand, Umfang, Reihenfolge, offene nicht blockierende Punkte und verfügbare Referenzen zusammenstellen. | Freigegebene Implementierungsvorgabe mit klaren Startbedingungen. |

Tasks werden ergänzt, soweit sie die Umsetzung klären oder Abhängigkeiten sichtbar machen. Ein vollständig vorgeplanter technischer Taskbaum ist keine Voraussetzung für ein fachlich vollständiges PBI-Gefüge. Jeder später angelegte Task erhält eine prüfbare Erledigungsbedingung und verweist auf das Ergebnis seines PBI; neue Produktanforderungen gehen zurück in dessen Akzeptanzkriterien.

## Qualitätsprofil und Beschreibung der PBIs

Das [Qualitätsprofil](pbi-qualitaet.md) hält die persönlichen Maßstäbe des Nutzers und den Arbeitsentwurf für PBI-Zuschnitt und Beschreibung getrennt erkennbar fest. Bestätigt sind prüfbare fachliche Ergebnisse mit Beispielen und relevanten Grenzfällen, möglichst als Given–When–Then und ohne technische Umsetzungsvorgaben in den Akzeptanzkriterien. Die [PBI-Vorlage](templates/pbi.md) unterstützt ihre Anwendung.

Ein PBI beschreibt möglichst ein abnehmbares fachliches Inkrement mit Nutzen, Grenzen, Regeln und nachvollziehbaren Vorleistungen. Die Zuschnitthinweise werden anhand realer Beispiele weiterentwickelt. Das korrigierte Wort „beschrieben“ führt keine zusätzliche PBI-Entscheidungsstufe ein. Die bereits vereinbarte Zuständigkeit des Product Owners bleibt bestehen.

## Mindestinhalt der Arbeitsobjekte

Alle Arbeitsobjekte erhalten eine stabile lokale ID, einen Titel, einen Stand und verlässliche Verweise. Beispielpräfixe sind `EPIC`, `FEAT`, `PBI`, `TASK`, `DEC`, `ADR` und `Q`; Abhängigkeitsbeziehungen erhalten DEP-IDs. Sie können später auf Azure-IDs abgebildet werden. Große Inhalte werden referenziert, statt mehrfach kopiert zu werden. Die vorhandenen DEC-IDs bleiben für allgemeine Decision Records erhalten.

| Objekt | Benötigte Angaben |
| --- | --- |
| Epic | Ziel und erwartete Wirkung, Stakeholder, Umfang und Ausschlüsse, Erfolgskriterien, zugeordnete Features. |
| Feature | Fähigkeit und Nutzen, primäres Epic, betroffene Abläufe und Regeln, Grenzen, fachliche Abschlussbedingungen, zugeordnete PBIs. |
| PBI | Primäres Feature, Ergebnis und Nutzen, Kontext und Quellen, Umfang und Ausschlüsse, betroffene Fachbegriffe und Objekte, relevante Regeln, Akzeptanzkriterien, Beispiele beziehungsweise Prüfansatz, benötigte und gelieferte Vorleistungen mit DEP-Verweisen, Questions, relevante Decision Records einschließlich ADRs und Reviewstand. |
| PBI-Abhängigkeit | Lieferndes und benötigendes PBI, Art und Grund, konkrete Vorleistung, Zeitpunkt des Bedarfs, Erfüllungsbedingung und Nachweis, Einordnung, Erfüllungsstand, Herkunft und geprüfter Stand. |
| Task | Primäres PBI, konkreter Arbeitsschritt, erwartetes Ergebnis und Erledigungsprüfung, Abhängigkeiten. |
| Decision Record | Entscheidungsfrage, Kontext, Typ und Geltungsbereich, betrachtete Alternativen, Entscheidung und belegte Begründung, Konsequenzen, Status, entscheidende Person beziehungsweise zuständige Rolle, Entscheidungs- und Erfassungsdatum, Quellen und betroffene Objekte. |
| ADR | Decision Record mit Architekturbezug; gleiche Grundstruktur und Verweise auf betroffene Anforderungen und Architekturvorgaben. |
| Question | Konkrete Frage und Klärungsgrund, Fundstelle, betroffene Objekte, zuständige Person, Blockierungswirkung, Antwort mit Begründung und resultierende Änderungen. |

Für Questions schlagen wir `offen → beantwortet → eingearbeitet → geschlossen` vor. Eine Antwort allein schließt die Frage noch nicht: Die betroffenen Anforderungen und Kriterien müssen angepasst oder bewusst bestätigt sein. Bei neuer Evidenz kann die Frage wieder geöffnet werden. Für Decision Records einschließlich ADRs unterscheiden wir `vorgeschlagen`, `angenommen`, `verworfen` und `ersetzt`; eine ersetzte Entscheidung verweist auf ihren Nachfolger.

Unbestätigte Annahmen werden mit Herkunft und Auswirkung bei der betroffenen Question festgehalten. Aus ihnen entstehen keine stillschweigend verbindlichen Anforderungen. Wesentliche fachliche Entscheidungen sind Kandidaten für einen allgemeinen Decision Record; ein Architekturbezug wird dafür nicht vorausgesetzt. Der Assistent schlägt die Dokumentation vor und fragt nach ihrer Aufnahme.

## Wesentliche Entscheidungen und ihre Gründe festhalten

Der Assistent identifiziert eigenständig potenzielle Decision Records. Das betrifft insbesondere Umfang und Prioritäten, Fachregeln und Modellgrenzen, aufgelöste Zielkonflikte, Architektur, Werkzeugwahl und Arbeitsregeln. Er benennt die betreffende Entscheidung, ihre Tragweite und den Grund für die Dokumentation und fragt konkret: „Soll diese Entscheidung mit ihrer Begründung als Decision Record festgehalten werden?“ Dabei wird die Dokumentation zur Entscheidung gestellt; die bereits getroffene fachliche Entscheidung bleibt bestehen.

Nach Zustimmung dokumentiert er Entscheidung, Kontext, maßgebliche Gründe, tatsächlich betrachtete Alternativen, Folgen und Herkunft. Ein ausdrücklicher Auftrag zur Anlage eines konkreten Records oder zur Fortschreibung einer konkreten Entscheidung wird direkt umgesetzt. Das Erkennen eines Kandidaten allein erteilt noch keinen Auftrag zur Anlage. Routinekorrekturen benötigen keine eigene Aufnahmefrage. Die [Anleitung mit Register](decisions/README.md) und die [Vorlage](decisions/template.md) gelten auch für fachliche und methodische Entscheidungen.

Bei fehlender Begründung fragt der Assistent gezielt nach. Bereits bestätigte Entscheidungen bleiben bestätigt; ihre Dokumentationslücke wird kenntlich gemacht. Rückwirkend erfasste Gründe werden als Nachtrag mit eigener Herkunft dokumentiert. Der Assistent erfindet keine historischen Motive und erklärt einen bloßen Vorschlag nicht zur getroffenen Entscheidung. Routinekorrekturen und kleine Tatsachenklärungen benötigen keinen eigenen Record.

Betroffene Questions, Modelle, Anforderungen und PBIs verweisen auf die Entscheidung. Neue Entscheidungen ersetzen frühere über nachvollziehbare Nachfolgerverweise; die damaligen Gründe bleiben erhalten. Entscheidungszuständigkeit und vorhandene Autorisierung werden berücksichtigt. Der Record ist Dokumentation und keine zusätzliche Freigabeschleife für schon beauftragte Arbeit.

## Akzeptanzkriterien formulieren

Ein Kriterium beschreibt den fachlichen Sollzustand beziehungsweise das beobachtbare Sollergebnis, das unter den benannten Bedingungen für seine Erfüllung vorliegen muss. Es muss testbar sein und erhält eine stabile ID, beispielsweise `PBI-012-AC-03`, konkrete Beispiele und möglichst mitgelieferte fachliche Testfälle. Given–When–Then wird verwendet, wenn es die Aussage passend ausdrückt; für Berechnungsregeln oder Invarianten können andere präzise Formen ergänzt werden. Akzeptanzkriterien enthalten keine technischen Umsetzungsvorgaben. Das [Qualitätsprofil](pbi-qualitaet.md) beschreibt die Maßstäbe und deren Bestätigungsstand.

Formuliert wird das erwartete Ergebnis positiv. Auch bei einer unerlaubten Handlung oder einem Fehler wird der fachliche Sollausgang beschrieben, etwa ein abgewiesenes Ergebnis und der weiterhin erwartete Zustand. Solche Fälle bleiben Teil der Prüfung; eine bloße Aussage darüber, was nicht passiert, genügt nicht.

Zu berücksichtigen sind der Normalfall sowie die für dieses PBI relevanten Varianten, Grenzen, Rollen und Fehlerfälle. Qualitätsanforderungen brauchen messbare Grenzen und Messbedingungen. Begriffe wie „schnell“, „intuitiv“ oder „korrekt“ genügen allein nicht.

Ein rein illustratives Beispiel:

> **Gegeben** ist ein Vorgang im Zustand Entwurf und eine Person ohne Freigaberecht. **Wenn** diese Person die Freigabe anfordert, **dann** lautet das Ergebnis der Anforderung Abgewiesen und der Vorgang befindet sich weiterhin im Zustand Entwurf.

Konkrete Rollen, Zustände, Rückmeldungen und Schnittstellen müssen im jeweiligen Produktmodell definiert sein. Ein Prototyp kann Verhalten erläutern; abnahmerelevantes Verhalten wird zusätzlich ausdrücklich beschrieben. Prüfansätze werden beim Refinement skizziert. Ausführbarer Testcode ist für die Requirements-Übergabe keine generelle Voraussetzung.

## Definition of Ready für ein PBI

Ein PBI ist fachlich umsetzungsreif, wenn folgende Aussagen zutreffen:

- Ergebnis, Nutzen, Umfang und Ausschlüsse sind verständlich; Begriffe und Referenzen sind verfügbar.
- Die relevanten Teile von Domänenmodell und Objektmodell sind aktuell und mit den Kriterien konsistent. Betroffene Modellelemente sind referenziert oder ein fehlender Bezug ist begründet.
- Für Konzepte und Zusammenhänge ist die Eignung einer Visualisierung geprüft. Verwendete Darstellungen sind verständlich, zugänglich und stimmen mit dem aktuellen Modell- und PBI-Stand überein.
- Die Akzeptanzkriterien beschreiben positiv einen prüfbaren fachlichen Sollzustand oder Ausgang, erlauben eindeutige Abnahmeentscheidungen und enthalten Beispiele, relevante Grenzfälle sowie möglichst fachliche Testfälle. Sie enthalten keine technischen Umsetzungsvorgaben. Given–When–Then wird verwendet, wo es geeignet ist. Relevante Varianten, Fehlerfälle und Qualitätsanforderungen sind berücksichtigt oder ihre Nichtanwendbarkeit ist begründet.
- Das PBI ist klein genug für einen Sprint; die Einschätzung ist plausibel. Abhängigkeiten und Integrationsverantwortung sind sichtbar.
- Bekannte benötigte und gelieferte Vorleistungen sind mit DEP-Verweisen, konkreten Bedingungen und Zeitpunkt erfasst. Verzeichnis, PBI-Verweise und Abhängigkeitsgraph stimmen im geprüften Umfang überein; ungeprüfte oder vermutete Beziehungen bleiben sichtbar.
- Keine offene Frage oder Annahme erzwingt wesentliche fachliche oder architektonische Entscheidungen während der Implementierung.
- Die für das PBI relevanten Decision Records einschließlich ADRs sind entschieden und als Grundlage nachvollziehbar. Vorgaben, Quellen und Kriterien widersprechen sich nicht; ersetzte Entscheidungen und überholte Quellen sind erkennbar.
- Ein Review mit dem dokumentierten Kontextpaket hat keine ungelösten blockierenden Befunde. Die zuständige Person hat das PBI im vereinbarten Rahmen bestätigt.
- Übersehene Annahmen und mögliche Widersprüche sind geprüft. Verbleibende fachliche Konflikte sind mit Zuständigkeit beim Product Owner sichtbar und verhindern bei blockierender Wirkung die Ready-Empfehlung.

Die Reviewausgabe enthält Bewertung, geprüften Stand und konkrete Befunde mit Referenzen. Der Reviewer erhält das PBI und seine ausdrücklich verlinkten Grundlagen. Zusätzliche mündliche Erläuterungen müssen anschließend auch in diese Unterlagen einfließen. Ein Review ist eine Gegenprüfung, keine Garantie für Fehlerfreiheit.

**Fachlich umsetzungsreif** und **startbar** werden getrennt geführt: Ein klares PBI kann auf ein anderes PBI warten. Startbar ist es erst, wenn die nötigen Vorleistungen, Zugänge und Entscheidungen vorliegen. Diese Begriffe sind Playbook-Bewertungen und zunächst keine zusätzlichen Azure-Workflowzustände.

## PBI Abhängigkeiten explizit führen

Die [Abhängigkeitsführung](pbi-abhaengigkeiten.md) definiert die gemeinsame Arbeitskonvention. `A → B` bedeutet: B benötigt eine benannte Vorleistung aus A. Ein gemeinsames Feature oder eine Prioritätsreihenfolge beweist keine Abhängigkeit. Die Beziehung erhält eine DEP-ID und eine prüfbare Erfüllungsbedingung.

Wir unterscheiden, ob die Vorleistung für Umsetzungsstart, Integration, Abnahme oder Auslieferung benötigt wird. Nicht jede offene Beziehung blockiert bereits den Start. Der Vorgängerstatus allein ersetzt die Prüfung der tatsächlich benötigten Vorleistung nicht.

Das führende Verzeichnis und der gerichtete Graph werden mit den PBI-Verweisen gemeinsam gepflegt. Nach relevanten Änderungen und bei der Übergabe wird die aktualisierte Darstellung gezeigt. Reine Reihenfolgeempfehlungen, vermutete Beziehungen und externe Voraussetzungen bleiben von bestätigten PBI-Abhängigkeiten unterscheidbar. Die [Beziehungsvorlage](templates/pbi-abhaengigkeit.md) macht die Angaben konkret.

## Lücken und Überschneidungen im Gesamtumfang prüfen

Eine Liste guter PBIs beweist noch keine Gesamtabdeckung. Die Prüfung beginnt deshalb beim vereinbarten Umfang, den Quellen, dem Domänenmodell und dem Objektmodell und verläuft anschließend auch rückwärts vom Backlog zu seiner Begründung.

1. **Prüfgrundlage festlegen.** Umfang, Ausschlüsse, Quellenstände, Akteure, externe Systeme und relevante Lebenszyklen benennen. Jede relevante Quellenaussage einordnen: übernommen, ersetzt, begründet außerhalb des Umfangs oder noch offen.
2. **Abdeckungskatalog bilden.** Abläufe, Auslöser und Ergebnisse, Geschäftsregeln, Objektlebenszyklen, Beziehungsbedingungen, Zustandsübergänge, Rechte, Daten sowie relevante Qualitäts- und Betriebsanforderungen erfassen. Die beiden Fachmodelle liefern dafür systematische Prüfansätze. Unter anderem Fehler, Abbruch, Wiederholung, Parallelität, Integration, Migration und Barrierefreiheit auf Relevanz prüfen; nicht jeder Aspekt gilt für jedes Produkt.
3. **Auf PBIs und Kriterien abbilden.** Für jeden Eintrag verantwortliche PBIs und konkrete Akzeptanzkriterien benennen. Ein Link auf ein ganzes Feature genügt nicht als Nachweis.
4. **Überschneidungen untersuchen.** Für dieselbe Verpflichtung eine eindeutige fachliche Verantwortung festlegen. Gemeinsame Regeln zentral referenzieren und die je PBI nötige Erfüllung abgrenzen. Mehrere beteiligte PBIs oder Tests sind zulässig; widersprüchliche oder doppelt beauftragte Ergebnisse werden bereinigt.
5. **Abläufe zusammensetzen.** End-to-End-Szenarien über PBI-Grenzen prüfen: Passen Vor- und Nachbedingungen, Rechte, Daten und Fehlerbehandlung zusammen? Integration und querschnittliche Qualitätsziele erhalten eine explizite Prüfverantwortung.
6. **Rückwärts prüfen.** Für jedes PBI und Kriterium den Bezug zu Ziel, Quelle, Regel oder bestätigter Entscheidung nachweisen. Unbegründete Zusatzfunktionalität und verwaiste Features auflösen. Abhängigkeitszyklen unter Berücksichtigung von Vorleistung und Zeitpunkt untersuchen; tatsächliche Startblockaden durch Klärung, anderen Zuschnitt oder passende Integrationsplanung auflösen.

Die minimale Abdeckungsmatrix hat folgende Spalten. Zusammengesetzte Anforderungen werden bei Bedarf in getrennte Verpflichtungen zerlegt.

| Eintrag und Fundstelle | Verpflichtung oder Szenario | Umfang | Verantwortliche und beteiligte PBIs | Akzeptanzkriterien oder Integrationsprüfung | Befund |
| --- | --- | --- | --- | --- | --- |
| Stabile ID und Quelle | Prüffähige Aussage | Enthalten oder begründet ausgeschlossen | Konkrete IDs und Aufgabenverteilung | Konkrete Referenzen | Abgedeckt, Lücke, Konflikt oder begründet ausgeschlossen |

Eine Baseline gilt für den vereinbarten Umfang als vollständig vorbereitet, wenn alle enthaltenen Verpflichtungen abgedeckt sind, alle zugehörigen PBIs die Definition of Ready erfüllen, End-to-End-Übergänge geprüft sind und keine blockierenden Fragen, Konflikte oder ungeklärten Doppelaufträge verbleiben. Ausschlüsse und spätere Ausbaustufen bleiben sichtbar. Ein Prozentwert allein ersetzt diese Prüfung nicht; unbekannte Anforderungen lassen sich dadurch nicht ausschließen.

## Übergabe und spätere Änderungen

Die Übergabe umfasst Ziel und Umfang der Baseline, Domänenmodell und fachliches Objektmodell, Epic- und Feature-Struktur, PBIs mit Kriterien, Abdeckungsmatrix, relevante Decision Records einschließlich ADRs und Questions sowie das Abhängigkeitsverzeichnis mit aktuellem Graphen und phasenbezogenen Start- beziehungsweise Folgeblockern. Wenn ein Katalog von Geschäftsvorfällen und Use Cases geführt wird, gehört dessen relevanter Stand ebenfalls dazu. Jedes PBI muss mit seinen Referenzen ohne die ursprüngliche Chatgeschichte bearbeitbar sein.

Eine Änderung an Umfang, Regel, Entscheidung oder Quelle löst eine Auswirkungsprüfung aus: betroffene Teile beider Fachmodelle, gegebenenfalls Geschäftsvorfälle und Use Cases, Features, PBIs, Kriterien, Tests beziehungsweise Prüfansätze und Abdeckungseinträge identifizieren, aktualisieren und bei Bedarf erneut reviewen. Die bisherige Freigabe wird für betroffene Inhalte als zu überprüfen markiert. Nicht betroffene Inhalte behalten ihren Stand. Für reproduzierbare Übergaben dienen versionierte Dateien oder ein datierter Snapshot; bei späterer Git-Nutzung ein eindeutig referenzierter Commit.

## Skills und Agentenrollen schrittweise entwickeln

Wiederkehrende Tätigkeiten werden schrittweise als Skills und Agentenrollen konkretisiert. Aus den bereitgestellten Webinar-Vorlagen sind erste lokale Fassungen von `plan-work`, `groom-backlog` und `check-readiness` sowie des Reviewers `junior-engineer` übernommen und angepasst. [Auswahl, Herkunft und Grenzen](agents-and-skills.md) sind dokumentiert. Die fachliche Erprobung erfolgt an realen Aufträgen; eine vorhandene Definition ist noch kein Wirksamkeitsnachweis.

| Skill-Kandidat | Eingabe | Erwartete Ausgabe |
| --- | --- | --- |
| Quellen und Fachmodelle erschließen | Dokumente oder Gedanken, bisheriges Domänen- und Objektmodell | Eingeordnete Aussagen, aktualisierte Fachmodelle, gezielte Questions |
| Features und PBIs schneiden | Umfang, Abläufe und Regeln | Abgrenzbare Features und PBIs mit Kriterien und Abhängigkeiten |
| PBI auf Umsetzungsreife prüfen | Einzelnes PBI und explizite Referenzen | Ready-Bewertung, belegte Befunde und fehlende Angaben |
| Gesamtabdeckung prüfen | Umfang, beide Fachmodelle, Quellen, Backlog und gegebenenfalls Use-Case-Katalog | Abdeckungsmatrix, Lücken, Konflikte und Überschneidungen |

Als erste Rollen genügen ein Requirements-Partner für Klärung und Entwürfe sowie ein Reviewer nach dem Workshop-Muster „Junior Engineer“. Der Review eines einzelnen PBI und die Prüfung der Gesamtabdeckung sind unterschiedliche Aufträge. Architekturfachwissen wird bei konkretem Bedarf hinzugezogen. Für jede spätere Agentendefinition werden Auftrag, Kontext, erlaubte Werkzeuge und Änderungen, verwendete Skills und Rückgabeformat festgelegt.

Die lokalen Skills unterscheiden Planung neuer Arbeit, Überarbeitung bestehender Anforderungen und reine Prüfung. Der reguläre Junior-Review beginnt, wenn der RE ein Feature als vollständig definiert benannt hat. Der Junior Engineer erhält genau dessen Beschreibung als thematischen Kontext sowie die zugehörigen PBIs einschließlich Akzeptanzkriterien als Prüfgegenstand. Zusätzliche fachliche Informationen und Parameter, Modelle, Gesprächsverläufe, frühere Befunde oder Memory werden nicht mitgegeben. Für ihn ist jedes Feature vollständig neu, auch bei einer erneuten Prüfung. Er legt weder Dateien noch Gedächtnisnotizen an und listet seine Erkenntnisse einfach auf. Mensch und beauftragende Session besprechen sie gemeinsam; ein zusätzlicher Statuskatalog oder Bewertungsbogen ist nicht erforderlich. Der Bericht ist keine automatische Ready-Bewertung oder Freigabe.

Der Junior prüft besonders offensichtliche Auslassungen und fehlende Handlungsabschlüsse, klare Unterscheidungen von Fähigkeit und Pflicht sowie verständliche Konsequenzen bei nicht erfüllten Bedingungen. Eine bereits klare Vorbedingung erfordert keine redundante Negativregel oder erfundene Fehlermeldung; mögliche Gegenoperationen werden nicht automatisch zu neuen Anforderungen. Ein weiterer Review ist bei wesentlichen Änderungen an Ergebnis, Regelzusammenhang oder PBI-Zuschnitt gerechtfertigt und beginnt immer neu. Sein Nutzen wird an hilfreichen Klärungen und Verbesserungen im Verhältnis zum Sichtungsaufwand beurteilt, nicht allein an der Anzahl der Meldungen. Ein Epic als Kontext für die Prüfung seiner Features ist als spätere Erweiterung vorgesehen. [Übergabe, Startbedingungen und Vorlage](junior-review.md) konkretisieren diesen Einsatz. Die tatsächliche Laufumgebung muss die verlangten Einschränkungen unterstützen; die Definition selbst startet und belegt keinen Review. Die Kandidatenliste bleibt offen für weitere, durch die Erprobung begründete Skills.

## Erprobungsvariante: Feature-Dialog in GitLab

Die [Requirement Factory](requirement-factory.md) beginnt mit einem GitLab-Issue pro Feature. Der [Feature-Vorgang](feature-vorgang.md) und die [Issue-Vorlage](.gitlab/issue_templates/Feature.md) konkretisieren die gemeinsame fachliche Umfangsklärung vor der PBI-Ausarbeitung. Umfangsbestätigung, Beauftragung des Requirements Designers und Umsetzungsreife bleiben getrennt. Die konkreten Labels und Bedienkonventionen sind zur Erprobung ausgearbeitet; sie ersetzen keine noch offene allgemeine Methodenfestlegung.

## Optionale Anbindung an OpenSpec

OpenSpec unterstützt die Planung von Änderungen mit Proposal, Spezifikationen, Design und Tasks; siehe [OpenSpec](https://github.com/Fission-AI/OpenSpec). Im aktuellen Arbeitsverzeichnis ist OpenSpec initialisiert, aber es gibt noch keine Changes oder ausgearbeiteten Specs.

Als Integrationsvorschlag dienen OpenSpec-Szenarien als referenzierbare Verhaltensspezifikation, Design-Unterlagen als Verweise auf relevante Decision Records einschließlich ADRs und `tasks.md` als technische Arbeitsliste. Ein OpenSpec-Change kann ein oder mehrere zusammengehörige PBIs betreffen. Er entspricht keiner festgelegten Azure-Hierarchieebene; OpenSpec-Tasks sind nicht automatisch Azure-Tasks.

Vor einer Anwendung müssen wir festlegen, welche Inhalte wo führend gepflegt werden und wie Änderungen zurückwirken. Questions, Abdeckungsmatrix und Epic- beziehungsweise Feature-Struktur benötigen weiterhin eine explizite Ablage. Das Playbook bleibt auch ohne OpenSpec anwendbar.

## Methodik und Produkterprobung getrennt führen

Die Methodensession entwickelt das allgemeine Arbeitsmodell und gibt der Produktsession Vorgehenshinweise. Ausschließlich die Produktsession führt ihre fachlichen Ergebnisse, Modelle, Quellen, Questions, Decision Records und Backlogs. Das Methodenrepository enthält keine Kopien und keine laufenden oder historischen Produktstatusberichte. Diese Zuständigkeit ist in [DEC-012](decisions/DEC-012-methodik-und-produkt-trennen.md) festgehalten.

Eingehendes Feedback wird auf seine methodische Bedeutung reduziert: Welche Vorgabe wurde angewandt? Liegt eine Methodenlücke, Unklarheit oder ein Anwendungsproblem vor? Welche verallgemeinerbare Änderung oder welcher Vorgehenshinweis hilft? Einzelfallkorrekturen werden nicht automatisch allgemeine Regeln. Der [Rückkopplungsprozess](feedback/methodik/README.md) hält Vorschlag, Erprobung und bestätigte Übernahme auseinander.
