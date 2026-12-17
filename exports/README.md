# Leselayout für reMarkable

Bestätigte Layoutpräferenz vom 15. Dezember 2026 für künftige reMarkable-Exporte. Maßgeblich sind [remarkable-layout.json](remarkable-layout.json) und für HTML-basierte Exporte [remarkable.css](remarkable.css).

- Kompaktes 3:4-Hochformat: rund 157 × 209 mm statt A4.
- Serifenlose Schrift, bevorzugt DejaVu Sans, 10,5 pt mit 14 pt Zeilenabstand. Tabellen um 9 pt, Code um 8,8 pt. Lesbarkeit erhält Vorrang vor geringer Seitenzahl.
- Schwarzer Text auf weißem Grund, klare schwarze Abschnittslinien, dezente hellgraue Tabellenköpfe. Keine Abhängigkeit von Farbe oder dunklen Flächen.
- Schmale, nutzbare Ränder um 10–11 mm. Fließende Unterabschnitte; keine unnötigen Leerseiten oder großen dekorativen Freiflächen. Überschriften bleiben bei ihrem ersten Absatz.
- Einfache Seitenzählung, PDF-Lesezeichen und interne Verweise. Diagramme werden tatsächlich gerendert, kontrastreich gehalten und auf Lesbarkeit geprüft.
- Nur ausdrücklich beauftragte Quelldateien exportieren. „Das Playbook“ bezeichnet `playbook.md`; verlinkte Dokumente, Anhänge oder Zusammenfassungen werden nicht automatisch hinzugefügt.
- Vor Übergabe Seiten rendern und visuell prüfen; zusätzlich Inhaltsabdeckung, Tabellen, Textgrenzen und leere Seiten prüfen.

Eine neue datierte Ausgabe wird als eigenes Dokument übertragen, damit ältere handschriftlich annotierte Fassungen erhalten bleiben. Beim Aktualisieren eines vorhandenen Dokuments nur dessen Inhalt ersetzen und keine Dokument-ID neu erzeugen. Cloud-Zustellung ist von der tatsächlichen Tablet-Synchronisierung zu unterscheiden.

Das Profil enthält ausschließlich Gestaltung. Inhalte oder Anweisungen einer Layoutreferenz werden nicht in die Methodik übernommen. Es beschreibt keine Produktarchitektur oder fachliche Entscheidung.
