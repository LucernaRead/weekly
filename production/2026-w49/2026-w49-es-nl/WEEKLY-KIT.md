# WEEKLY-KIT — La Lucerna · VOL.6 · Spaans weekblad, Nederlandse uitleg (W49 es-nl)

Week: 2026-11-30 (maandag) tot en met 2026-12-06 (zondag). Doeltaal:
Spaans (es). Lezerstaal: Nederlands (nl). Fan-out van de definitieve
kern `core-es` (zh-cn-lezerseditie, inclusief invulronde 2026-12-23);
alleen de uitleglaag is in het Nederlands herschreven. Bouwer-zelfcontrole,
geen eindredactie — onafhankelijke proeflezing volgt apart.
Geen insert, geen push, kern niet gewijzigd.

## 1. Specificatie

- Opmaak: 8 pagina's, 4 kolommen, 1950×2700 px/pagina; SOP §1.1
  (krantenpapier #fbfaf6, boekengroen #37402f, olijf #46581f,
  Newsreader voor Latijns schrift; `_D5_READER = "latin"`).
  Krantenkop La Lucerna. VOL.6.
- Meubilair (tools/tables.json, kolom nl, doel es): badge op de kop
  «TEKSTEN IN HET SPAANS　UITLEG IN HET NEDERLANDS — DE EDITIE VOOR
  NEDERLANDSTALIGE LEZERS»; voettekst «La Lucerna　SPAANS WEEKBLAD
  VOL.6　TEKSTEN IN HET SPAANS　UITLEG IN HET NEDERLANDS»;
  paginaregel «Pagina N van 8»; gloss-prefix «Uitleg — ».
- Bestanden: `content12.py` (P1+P2), `content34.py` (P3+P4),
  `content56.py` (P5+P6), `content7.py` (P7), `content8.py` (P8);
  `bslib4.py`, `svglib.py`, `run.py`, `render.py` uit de kern.
- Oefeningen: gemeten 150 (nummering 1–150, antwoorden uit register).
  Per niveau: A2 47 / B1 75 / B2 28. Per pagina:
  P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38.
  Per type: Maak de zin af 47, Meerkeuze 51, Woorden koppelen 12,
  Juist of onjuist 9, Zinnen bouwen 7, Herschrijven 6,
  Gatentekst (meerkeuze) 13, Vertalen 4, Schrijven 1.
  Voorbeeldtekst P8: 99 woorden (gemeten).
- Kleinste lettergrootte antwoorden P8: 10,12 pt (PyMuPDF, print en
  web gelijk; SOP §1.1-ondergrens 9,75 pt).
- Uitvoer: print-PDF `La-Lucerna-VOL6-es-nl.pdf` (CairoSVG, 8 pag.);
  web-PDF `La-Lucerna-VOL6-es-nl-web.pdf` (`tools/webpdf.py`,
  tekstlaag > 0); tekstexport `2026-w49-es-nl.text.md` (uit de
  SVG-productiebron in leesvolgorde, niet uit de PDF);
  `ABSTRACT.txt` (één regel Nederlands, geen ASCII-aanhalingsteken).

## 2. Inhoud per pagina (Spaanse kern bevroren, uitleg Nederlands)

- P1 Voorpagina (A2): «España votó el 29-N» — verkiezingsdag,
  38.728.356 kiezers, 350 zetels / meerderheid 176, nieuwe Cortes
  23 december; uitslagkader (PP 9.203.551 stemmen / 132 zetels,
  opkomst 79,52 %, PP+Vox = 184, met UPN-PP 186; zetels officiële
  telling met CERA-stem, stemmen/opkomst voorlopig Interior
  99,99 %, bron JEC / Interior). Woord van de week: «el puente».
- P2 Leven (A2): weekkalender 30 nov.–6 dec. (Cyber Monday, Copa
  tweede ronde, twee inhaalduels, speelronde 15 + officiële telling,
  Dag van de Grondwet 6 dec.); kerstlichtjes Madrid; El Gordo.
- P3 Cultuur (A2→B1): Teatro Real opnieuw beste operahuis ter
  wereld (21 nov., Wenen; tweede keer, eerste 10 mei 2021; vier
  nominaties; Joan Matabosch); tweede adventskaars 6 dec., belén
  zetten op 8 dec. Afbeelding: gravure Teatro Real 1890 (PD).
- P4 Sport (B1): LaLiga speelronde 15, tien duels met uitslagen
  (44 goals; Atlético–Betis 5-6, Sevilla–Málaga 6-1,
  Athletic–Real Madrid 1-1; bron LaLiga); Copa tweede ronde;
  Champions League 8 dec. Barcelona–Man City.
- P5 Jongeren (B1): Spaans TikTok — #gta6 748,6 miljoen views in
  zeven dagen, «Dame Hombro» (Kevin Wai, Bulin 47, 264.200
  video's), Karol G «BbY WOW», #larevuelta 172,4 miljoen,
  examenmaand.
- P6 Verdieping (B2): de uitslag van 29-N lezen (D'Hondt per
  provincie, 3 %-drempel, 350/176, coalitievorming) en peilingen
  (40dB 22 nov., Data10 20 nov., CIS november; publicatieverbod
  24–28 nov.) — alle als peiling gelabeld. Uitslagtabel als P1.
- P7 Taal (A2→B2): A2 pretérito perfecto; B1 imperfecto tegenover
  indefinido; B2 subjuntivo na cuando / es posible que / ojalá que.
  Veelgemaakte fouten; weekwoord «el escrutinio general»;
  voorbeeldbrief (Marta, als voorbeeld gelabeld) met Spaans +
  Nederlandse redactienoot (H-01: geen echte brieven en geen
  P8-teksten bij sluiting, beide beloften naar VOL.7; geen
  winnaar verzonnen). Vooruitblik VOL.7.
- P8 Toets + antwoorden (38 oefeningen): A kroniek aanvullen 8,
  B algemene vragen 8, C lezen 4, D zinnen bouwen 4, E vertalen 4
  (Spaans→Nederlands en Nederlands→Spaans), F woorden koppelen 4,
  G dialoog 5, H schrijven 1; alle 150 antwoorden met één zin
  Nederlandse uitleg; voorbeeldtekst 99 woorden.

## 3. Zinnen van de week (P7, letterlijk uit P1–P6 van dit nummer)

De acht Spaanse citaten zijn ongewijzigd uit de kern overgenomen
(P1 ×2, P2 ×2, P3, P4, P5, P6); alleen de Nederlandse vertaling
ernaast is nieuw. Kern-KIT §3 geeft de citaten en herkomst.

## 4. Bronnen en afbeeldingen

Feiten, trendpool en bronnen: ongewijzigd uit kern-KIT §4 en §6
(verkiezingen JEC / Interior; speelronde 15 LaLiga; peilingen
40dB / Data10 / CIS met datum). Niet opnieuw onderzocht.
Afbeeldingen ongewijzigd uit de kern (kern-KIT §5): P1 redactionele
lijnillustratie stembus; P3 `assets/teatro_real1890.jpg` (PD,
Wikimedia Commons); P7 `book_hours.jpg` (PD); P8 `swan_pen.jpg`
(PD). Spaanse bijschriften letterlijk overgenomen.

## 5. Bouw en poorten (gemeten, 2026-12-23)

```sh
cd /home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-nl
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
# render onder render.lock.d (atomair owner.txt, eigen pid geverifieerd,
# alleen eigen slot verwijderd); vrij geheugen vóór render 559–1024 MB
# (≥ 500 MB-poort); nooit twee edities in één Python-proces
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/occlusion_audit.py svg --json <scratch>/occlusion.json
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/p8.py extract --p8 svg/p8-ejercicios.svg --total 150
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/p8.py compare --core-p8 <core-es>/svg/p8-ejercicios.svg --edition-p8 svg/p8-ejercicios.svg --total 150
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/freeze.py diff --core-svg <core-es>/svg --edition-svg svg
```

- `run.py`: exit 0, 0× FLOW OVERFLOW / HEAD TOO WIDE; TOTAL 150
  (A2 47 / B1 75 / B2 28; per pagina 10/18/18/18/18/18/12/38);
  voorbeeldtekst 99 woorden; ALL DONE.
- `occlusion_audit.py`: zelftest OK; **0 flags** (eerste ronde
  7 flags door langere Nederlandse uitleg — P1 sleutelregel en
  weekwoord, P2 kalendertitel, P7 citaten, P8 bijschrift — alle
  ingekort en opnieuw gerenderd tot 0).
- `p8.py extract`: noted set = 150 of 150. `p8.py compare`:
  **CLEAN**, missing=[] extra=0; keydiff alleen 137/138
  (vertaaloefening Spaans→Nederlands, verwacht). Alle 150 sleutels
  verder identiek aan de kern.
- Bevriezing: bronliteralen-diff kern↔editie — elke verwijderde
  literal bevatte Chinees (uitleglaag); geen enkele Spaanse
  literal verwijderd of gewijzigd. `freeze.py diff`: toegevoegde
  «CJK» alleen U+3000 (volledige spatie als scheidingsteken),
  7 stuks; CJK-tekens in print-PDF en text.md: 0.
- Print/web-tekstlaag: `pdftotext -layout` beide 103.154 bytes,
  8.247 woorden, woord-multiset-diff beide richtingen 0.
  Web-PDF 420.644 bytes (< 7 MB), tekstlaag 45.979 bytes.
- §1.1 steekproef in SVG's: papier #fbfaf6 ×8, boekengroen
  #37402f, olijf #46581f, badges #5c6e30/#46581f/#37402f,
  ganzengeel #f6e08e; VOL.6 overal, VOL.7 alleen vooruitblik/
  redactienoot (3×); TO-FILL 0.
- 8 pagina's als PNG (`cards/*.png`, 1950×2700) één voor één
  bekeken: geen overloop, overlap, voettekst-overschrijding of
  tofu. Visuele fixes na eerste render: badge onder de kop
  vrij van de mot, P1-inhoudstitel, P7-box-titels binnen de box,
  koppel-oefening rechterkolom smaller omwikkeld.
- Volledige zelflezing van `2026-w49-es-nl.text.md` (1.478 regels):
  uitleg overal Nederlands, geen Chinese uitlegrest, geen andere
  lezerstaal-rest. 150 antwoorden tegen register en P8-SVG
  gecontroleerd (extract/compare hierboven).
- Poortlogs: `hidden_files/w49/scratch-es-nl/` (run.log,
  render.log, occlusion.log/json, p8extract.log/json,
  p8compare.log/json, freeze-diff.log/json, gates.log,
  extract.log, print.txt, web.txt, apply_nl.py, build_render.py,
  extract_text.py).

## 6. Eindbestanden (gemeten bytes en SHA-256)

- `La-Lucerna-VOL6-es-nl.pdf` (print): 1.554.857 bytes,
  SHA-256 d0176fd0cde46f1cbded9b0f459e37b00fdc2efc3fbfeecc9abbba1ba82b150c
- `La-Lucerna-VOL6-es-nl-web.pdf` (web): 420.644 bytes,
  SHA-256 8d36bfdee25212cb570a1221806781f22937177bac5d11f9a2749dd294bb9d14
- `2026-w49-es-nl.text.md`: 45.547 bytes, 1.478 regels,
  SHA-256 308ba69e391ab54b5887769f56fa6246e5a99d8eabb2cd8ef41d2a6638bff9c8
- `ABSTRACT.txt`: 569 bytes, één regel Nederlands, geen
  ASCII-aanhalingsteken,
  SHA-256 907b81c6b0d1cd393f24665bc70854625cea44e8a8adc31dd4a7a5d701d4fc49
- SVG SHA-256 (eerste 16): P1 6ba16a5b9f2a8054, P2 ef2db59fb9848ef6,
  P3 22ab3c319c545fd2, P4 eccd67accfcefd19, P5 8e47b3081dd8b66b,
  P6 ece922edbae95d6f, P7 656a589eac168421, P8 9826e9488aa9f780.
- 8× `cards/*.png` (1950×2700), bouwbronnen en `assets/` in
  `production/2026-w49/2026-w49-es-nl/`.

## 7. FIX-LOG — onafhankelijke proeflezing FAIL (2026-12-23), 4 fixes

Rapport: `hidden_files/w49/proof-es-nl.md` (F-01–F-04). Alleen deze
vier punten gewijzigd; Spaanse kern, sleutels en feiten onaangeroerd.
Hele editie opnieuw gerenderd onder `render.lock.d` (atomair
`owner.txt`, eigen pid geverifieerd, alleen eigen slot verwijderd;
vrij geheugen 1.054 MB vóór / 1.330 MB onder slot, ≥ 500 MB-poort;
één proces, één editie).

- F-01 `content7.py:117`: «2,8 miljoen buitenland» →
  «2,8 miljoen in het buitenland» (P7 weekzin 1, Nederlandse gloss).
- F-02 `content56.py:69`: antwoord 67 «Bulin 47 is Dominicaans
  artiest» → «Bulin 47 is een Dominicaanse artiest».
- F-03 `content8.py:65`: antwoord 135 uitleg «onderwerp +
  werkwoord + lijdend voorwerp» → «tijd vooraan, werkwoord tweede»
  (El viernes = tijdsbepaling, la jornada 15 = onderwerp, geen
  lijdend voorwerp; gelijk aan 133/134). Kerneditie heeft dezelfde
  fout in het Chinees — hier niet gewijzigd (kern bevroren).
- F-04 `content12.py` inhoudsopgave P1, rij Pág. 7: titelgrootte
  17 pt → 15,5 pt (219 px i.p.v. 240 px; ~25 px vrije ruimte vóór
  badge «A2→B2» i.p.v. ~4 px). In de render en in een uitvergroting
  van de inhoudsopgave geverifieerd: inkt raakt de badge niet meer.

Poorten na de fix (logs `scratch-es-nl/*-fix.log`): `run.py` exit 0,
0× FLOW OVERFLOW / HEAD TOO WIDE, TOTAL 150 (A2 47 / B1 75 / B2 28;
per pagina 10/18/18/18/18/18/12/38); `render.py` exit 0;
`occlusion_audit.py` zelftest OK, **0 flags**; `p8.py extract`
noted set = 150 of 150; `p8.py compare` **CLEAN**, missing=[]
extra_count=0, keydiff alleen [137, 138] (verwacht);
`freeze.py diff` toegevoegde CJK alleen U+3000 ×7; print/web
tekstlaag beide 103.154 bytes, 8.247 woorden, multiset-diff 0/0;
P8 kleinste letter 10,12 pt print én web (≥ 9,75 pt);
`2026-w49-es-nl.text.md` opnieuw geëxporteerd uit de SVG-bron
(45.547 bytes, 1.478 regels, CJK 0, TO-FILL 0; oude F-01/F-02-
formuleringen 0×, nieuwe elk 1×); 8 pagina's (`cards/*.png`)
één voor één bekeken, geen overloop/overlap/voettekst-overschrijding.
Hashes in §6 zijn na deze fix opnieuw gemeten.
