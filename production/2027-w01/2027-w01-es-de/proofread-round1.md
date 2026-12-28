# Proofread round 1 (Builder-Selbstprüfung) — 2027-w01 es-de

Selbstprüfung des Builders, keine unabhängige Korrektur, keine
Selbstzertifizierung als FINAL. Unabhängige Korrekturrunde erforderlich.

## Gelesen / geprüft

- Voller Textexport `2027-w01-es-de.text.md` P1–P8 inkl. aller
  Antwortnotizen gelesen. Antworten 1–150 gegen Vorgaben und Kern geprüft;
  alle Schlüssel stimmen, Antwortnotizen deutsch und erklären den Schlüssel
  (inkl. 148 plaza/Cibeles).
- Übersetzungen 137–140 geprüft: 137 „Jeder König grüßt von seinem
  Festwagen.", 138 „Die Dreikönigswoche beginnt mit einem Brief.",
  139 Vorgabe „Der Hauptgewinn beträgt 200.000 Euro." Schlüssel spanisch,
  140 Vorgabe „Den Januar lesen heißt erkennen, welche Zahl Gesetz ist."
  Schlüssel spanisch. P8-Keydiff [137, 138] wie erwartet.
- Alle 8 gerenderten Cards (1950×2700) vollformatig angesehen:
  P1 Badge-Zeile ohne Kollision mit LA NOTICIA/CINCO CLAVES, Masthead,
  Velázquez-Bild + Credit, Fußzeile „Seite 1 von 8"; P2 enge Glosse
  (Flow-Ende 1535/1540) ohne Überlauf, „Zuordnen" ohne Überlagerung;
  P3 Alcoy-Bild + CC0-Credit, Boxtitel „LA TRILOGÍA DE ALCOY × 3";
  P4 PARA SEGUIR in Sp.3 oben, „Zuordnen" frei, Byline-Umbruch „Nivel de /
  lectura: B1" wie Kernlayout, kein Defekt; P5 Mikrofonzeichnung + Caption,
  Boxtitel „Kalender"; P6 Boxtitel „Kuchenpreise", Grafiken/Balken korrekt;
  P7 Stundenbuch + Credit, Marta-Brief spanisch wörtlich + Offenlegung,
  goldene Sätze mit deutscher Übersetzung; P8 Schwanenfeder + Credit,
  Antworten vollständig 1–150, tiefste Grundlinie 2551,30 px, Abstand zur
  Fußzeilenlinie 44,70 px. Kein Überlauf, keine Überlagerung, kein
  Fußzeileneingriff, keine abgeschnittene deutsche Zeile, Umlaute korrekt.
- Wiederholte Nachbarwörter im Textexport (36 Treffer) inspiziert:
  Möbel/Überschriften/Lauf-Splits, keine echte Wiederholung.
- Beibehaltene knappe Formulierungen als akzeptabel beurteilt:
  Notiz 115 „Alcoy ist der älteste" (elliptisch für ältester Umzug),
  Notiz 147 „Festwagen am 5. Januar" für Schlüssel 5,
  Notiz 146 „wie viel kostet es" (kleingeschriebenes Fragment).

## Gates

Alle rc=0, Details in WEEKLY-KIT.md: run.py TOTAL 150/MODELO 83/null
Warnungen; p8 150/150 + compare CLEAN keydiff=[137, 138]; occlusion 0/NEW 0;
boxtitle 0 DEFECT/0 OBSERVE/0 marginal; spill 0 SPILL; freeze diff +13
U+3000/+443 lateinisch, Textexport 0 CJK-Ideogramme/0 U+FFFD/TO-FILL 11;
freeze baseline Kern 8/8 byte-identisch; style_check 8 Seiten, sichtbares
CJK 0, Badges ohne Fehlzuordnung, P8-Mindestschrift 10,12 pt;
pdf_edge_scan 0 TOUCH/0 NEAR; pdftotext Druck=Web 53.066 B cmp-identisch;
beide PDFs 8 Seiten 1462,5×2025 pt; pdffonts wie KIT.
Goldene Sätze: 7 je 2×, „La semana de Reyes empieza con una carta." 3×.

## Während der Selbstprüfung behoben

P2 FLOW OVERFLOW (Glosse/Box gekürzt); 6 neue Occlusion-Flags (P4 PARA
SEGUIR off-page → feste Sp.3-Oberkante, Zuordnungsanweisung → „Zuordnen",
P5-Boxtitel → „Kalender"); boxtitle-DEFECTs → „× 3", „Kuchenpreise".
Nach jeder Korrektur Build/Gates erneut, Render erst nach letztem Stand.

## Schluss

Selbstprüfung ohne offene Befunde auf Builder-Ebene; TO-FILL 11 Stellen
bleiben planmäßig offen bis nach den Terminen. Nicht FINAL —
unabhängige Korrektur und TO-FILL-Füllung stehen aus.
