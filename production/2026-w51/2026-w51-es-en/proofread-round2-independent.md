# Independent proofread — round 2 — 2026-w51-es-en (build 4)

- Edition: `2026-w51-es-en` — Spanish target, English reader-native
- Week: 2026-W51, issue dates 14–20 December 2026, VOL. 8
- Proofreader: independent round 2 (did not build this edition)
- Date: 2026-12-08 (all work done this day; fact-checks against 2026-12-08 sources)
- Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-es-en`
- Core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-es`
- Scratch logs: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-es-en-r2-dec08/` (`$SCR` below)
- Method: SOP §8 full independent proofread from scratch. Every builder claim re-verified personally; nothing taken on trust. No edition source, PDF, SVG or WEEKLY-KIT.md file was modified; no git commands were run; nothing was published. All gates were run in a scratch copy, never in the edition dir.

## 1. SHA verification — all four builder claims MATCHED

Measured with `sha256sum` in the edition dir (`$SCR/sha4.txt`; re-measured after all gates in `$SCR/sha4-after.txt` — identical):

| File | Size | sha256 | Claim |
|---|---|---|---|
| `La-Lucerna-VOL8-es-en.pdf` (print) | 1,558,168 B | `699dad032e1398806b44921600c214652011cad5f9e0a4384a45ee92932308de` | MATCH |
| `La-Lucerna-VOL8-es-en-web.pdf` (web) | 411,947 B | `613607550dd290ff40d0fccf72d9ee774de5718b75bf028752337e85cd45cd1c` | MATCH |
| `2026-w51-es-en.text.md` | 52,227 B | `c2e8b0626668703ceedf1bd194497e43c4a9b6613b6b46da3e8bc7b3804be52c` | MATCH |
| `ABSTRACT.txt` | 266 B | `8a531d2bafbf257869030f124b7bda39f276b176f151139bbef8faa8269730be` | MATCH |

ABSTRACT.txt content (one line, English, practice-framed): "La Lucerna, a weekly in Spanish: El Gordo and its 22 December draw, Christmas in the streets, the Goya and Forqué awards, La Liga and the Copa, the Benidorm Fest and the investiture — 150 exercises from A2 to B2 built on this week's topics, with all the answers." It matches the edition.

### 1a. SVG hashes vs WEEKLY-KIT.md §5 — all 8 MATCHED

`$SCR/hashes-before.txt`, re-measured after every gate in `$SCR/hashes-after.txt` — **identical, nothing moved**:

| Page | sha256 |
|---|---|
| p1-portada | `3307ba3ccaac3076016a17047e7fffb206f393e812a8cf32c11f4986cba2ac60` |
| p2-vida | `ed1d7fdc927276c5ebc9ec128c8c5a49eb41c9b0db17f9948bc218cd85e8337f` |
| p3-cultura | `08ea99406c33bfebe181e10ef74bd0eeb215ce99da6c43fc501eff79585f1d06` |
| p4-deporte | `745d985e5e7990ef66c6a042596ca4c279c62b56feaea36c4643a2c8ddea06b2` |
| p5-juventud | `8f310d09b10a8f00514a02ba88a643c1f1b316f4c2b27e2722954bc1d6073b27` |
| p6-afondo | `f4f9f50111d04d06ddfce6d7e273d26c053e15090656d0feda3a4c668e619d08` |
| p7-lengua | `3c4e0f7262ef77ddcd6a75944266e797777529c96cc696925b67f6c4fa1d951c` |
| p8-ejercicios | `01b4f890296460ae731a5be0212f0d95a76d0ae4fba3b07beca2593aea8a0e9a` |

### 1b. Card PNG hashes — GAP (not a defect in the edition)

The task asked to verify all 8 card PNG hashes against WEEKLY-KIT.md, but **the KIT contains no card PNG hashes to compare against**. Card PNG hashes were measured and saved in `$SCR/hashes-before.txt` for the record:

- p1 `c7175eab934806a34236843321bb939dbd8e1e0eaf0f84c1ddaa4965826022f6`
- p2 `2f3f75a5a5c7aa31c06fa511c3f45e106f4d800d91a0dc8f083705d7744426f8`
- p3 `b4e92ab7118fa2ff589e5d9870da43f1b1ec022219da67339fcc62767da4b789`
- p4 `0ee90652c69f88ff493f72a380b13588f8b782549a3d7ffcd610053957a15e66`
- p5 `8bb97498f233d2d25bf09a68fb98f8fa64722dc260fcf2dc7d0aa15bbca58484`
- p6 `c481de4292e2f555d08d693f472762870d7ec515dc19290747348f4e8998cde1`
- p7 `0c3a5097806a78dfcf8f21e6b9ff4bfb81975f0e09b2a98be0251e6c5ae14ba6`
- p8 `79f0969447ebf7a921fd0a0b3b6ec16480bd01eb38fab471fedf4435c03b0dca`

## 2. Gates — all run personally, all green

Tools: `/home/hatch/workspace/weekly-git/tools/venv/bin/python` (Pillow 13.0.0, FreeType 2.14.3). Scratch build in `$SCR/build/` (content12/34/56/7/8.py, bslib4.py, svglib.py, run.py, render.py, dump_reg.py, checks.py + assets/).

### 2a. run.py repro — PASS (rc=0, `$SCR/run-r2.log`)

- TOTAL 150; by level A2 48 / B1 74 / B2 28; by page 1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38; by type Sentence completion 47, Multiple choice 52, Vocabulary matching 16, Sentence building 7, Sentence transformation 6, True or false 4, Cloze choice 13, Translation 4, Writing 1; MODELO 99 words.
- 0× "FLOW OVERFLOW" / "HEAD TOO WIDE" / "NOSPACE".
- Scratch SVGs byte-identical to edition SVGs, 8/8 (`cmp` identical; `$SCR/svg-hashes-r2.txt` matches §1a exactly).
- P7 col3 ends 1963.89 = core exactly. P8-ex flow ends 1024/1252; P8-keys flow ends 2486/2560; footer rule y=2596, footer text y=2624.

### 2b. checks.py (edition-local script) — PASS (rc=0, `$SCR/checks-r2.log`)

File `checks.py` exists in the edition dir; it was run personally in the scratch copy. Exact output tail: `CHECKS PASS`. Full counts: PHRASE 2 expect 2 for all 8 golden sentences; BADGE 1; FOOTER 8; TO-FILL 19 expect 19; FORBIDDEN 2026-w51 0, W51 0, TODO 0; FORBIDDEN-WORD cover 0; CJK-IN-SVG 0; PAGELINE 1–8 each ×1.

### 2c. freeze.py baseline + diff — PASS (rc=0 both)

- Baseline (`$SCR/freeze-baseline-r2.log`): 8/8 SVGs byte-identical; core integrity intact. Core hashes match KIT (p1 `b033ef06…`, p8 `8cedb243…`, etc.).
- Diff (`$SCR/freeze-diff-r2.log`, `$SCR/freeze-diff-r2.json`): TOTAL added CJK 9, all U+3000; TOTAL added Latin 434. Per page added/removed: p1 +54/−91, p2 +58/−118, p3 +41/−53, p4 +44/−67, p5 +52/−93, p6 +23/−25, p7 +56/−159, p8 +176/−731; added CJK per page 2,1,1,1,1,1,1,1 = 9.
- Added-string adjudication (`$SCR/freeze-adjudication-r2.txt`, 402 lines): **all 434 added strings read**; zero contain CJK ideographs; all are English explanation layer, furniture, glosses, P8 key notes, or re-wrapped Spanish gloss fragments (e.g. "20 — euros cuesta un décimo (20 euros").
- Removed-string adjudication (`$SCR/freeze-removed-r2.txt`): 828 removed strings; only 9 flagged, all legitimate furniture replacements — "EL PERIÓDICO SEMANAL PARA APRENDER — LA VIDA REAL, EN ESPAÑOL, DESDE ESPAÑA" → "REAL SPANISH, EVERY WEEK", and "LUCERNA SPANISH WEEKLY" ×8 → "SPANISH WEEKLY". Brand retained: "La Lucerna" wordmark is the large UnifrakturMaguntia masthead text (y=262, verified in p1 SVG and on card). Remaining removed strings are CJK explanation layer or re-wrapped Spanish fragments whose words all still appear in the edition. Long no-CJK removed strings on p8 are truncated re-wraps of key lines, not lost article text. **No article text, stem, headline or key removed.**

### 2d. p8.py extract + compare — PASS (rc=0 both)

- Extract (`$SCR/p8-extract-r2.log`): noted set 150/150.
- Compare (`$SCR/p8-compare-r2.log`): core 150 noted, edition 150 noted, status CLEAN, missing=[], extra_count=0, uncertain=[], keydiff=[137, 138].
- Keydiff adjudication (`$SCR/keydiff-adjudication-r2.txt`): registry entries 137 "Tuesday is the El Gordo draw day." / note "Cf. original." and 138 "The songs are unveiled on Thursday." / note "Cf. original." — legitimate translation keys. Verified against sources: core content8.py has Chinese model answers （周二是圣诞彩票开奖日。/ 周四歌曲亮相。) for stems "El martes es El Gordo. → ___" and "El jueves suenan las canciones. → ___"; English keys are REQUIRED for an English-reader edition.
- Q150 registry key stays Chinese "（开放题，范文如下）", note English "See the model text in section H on this page (99 words)" — never printed in PDF by design; only its note prints. Verified as settled pattern, not a defect.
- Printed-keys check (`$SCR/printed-keys-r2.txt`): all 149 printed keys found verbatim in print-PDF text (`$SCR/print-r2.txt`); Q150 note printed. Missing=[].
- Note: running `dump_reg.py` in `$SCR/build` wrote `registry.json` to the builder's hardcoded scratch path (`.../hidden_files/w51/scratch-fanout-es-en-dec08/registry.json`), regenerating identical content from identical sources (verified byte-identical SVGs). Do not re-run it; use the already-written registry.

### 2e. occlusion_audit.py — PASS (rc=0)

- Selftest first (`$SCR/occlusion-selftest-r2.log`): selftest OK, all 6 planted classes fired {BOXTITLE 1, COVER 1, EDGE 1, FOOTER 1, LINEX 1, TEXTX 1}; clean controls silent.
- Edition run (`$SCR/occlusion-r2.log`): **0 flags**; core 0 flags; NEW vs core 0.

### 2f. spill_sweep.py — PASS (rc=0)

- Two runs agree (`$SCR/spill-r2.log`, `$SCR/spill-r2b.log`): 30 boxes, 75 candidates, **0 SPILL, 75 OBSERVE**.
- BREVES box confirmed in output as (1439.5, 1874.0, 422.5, 432.0), bottom 2306.0 — height 432 fix present in edition copy only; the +42px BELOW observe is footer furniture "Answers on page 8", not a spill.
- The 75 OBSERVE items are ABOVE/BELOW/SIDE near-misses (adjacent-column text, section heads, footers); adjudicated visually via full-card views — no actual spill seen.

### 2g. boxtitle_check.py — PASS (rc=0 on correct invocation)

- First run from inside the edition dir with `.` (no core found, "core=None") returned rc=1 with 2 DEFECT — this was an **invocation error, NOT an edition defect**: the tool derives the core from the edition's parent week dir. Do not report it as a defect.
- Correct re-run with full edition path (`$SCR/boxtitle-r2b.log`, rc=0): 34 titles, 284 body lines, **0 DEFECT, 2 OBSERVE**, 0 marginal.
  - P2 "Markets" over +69.0px (right), core +112.0px, inherited.
  - P5 "Figures" over +55.7px (right), core +17.7px, inherited.
  - Both overhangs verified visually to land in empty next-column space (wide crops `p2-title-wide.png`, `p5-title-wide.png` in `$SCR/crops/`). Observation: the P5 overhang is worse than core (+55.7 vs +17.7) because the English title is longer; it still lands in empty space and is not a defect.

### 2h. Print == web text layer — PASS

`pdftotext` both PDFs (`$SCR/print-r2.txt`, `$SCR/web-r2.txt`): byte-identical raw, 49,030 B each; `-layout` also byte-identical, 112,134 B each.

## 3. P8 last baseline — MEASURED (not flow cursor)

- SVG text y=2470.24 for entry 150 ("150. ✓ See the model text in section H on this page (99 words)").
- PDF (PyMuPDF/fitz on print PDF p8): span yMin 1845.24 / yMax 1855.36 pt, **baseline 1852.68 pt** (= 2470.24 × 0.75). Core last baseline 2454.58 (+15.66px = one answers line-height; English note longer than Chinese note). Flow cursor 2486 = baseline + 15.76.
- Footer clearance: footer rule y=2596 SVG → 2596 − 2470.24 = **125.76px SVG = 94.32pt**.
- Font minima: whole-doc minimum **10.12pt**; page 8 minimum **10.12pt** — above the 9.75pt floor. (Per-page minima claimed in KIT — p1 11.62, p2 12.75, p3 11.62, p4 12.75, p5 11.62, p6 12.75, p7 11.62, p8 10.12 — were NOT re-measured per page; only doc/page-8 minima were measured.)

## 4. D2 junction scan — clean (no eaten spaces found)

Scan (`$SCR/d2-scan-r2.txt`): 357 same-baseline junctions flagged across 8 pages (p1 42, p2 34, p3 44, p4 44, p5 30, p6 31, p7 41, p8 91). Classes:
- (a) U+3000 furniture separators (the U+3000 glyph itself renders as the gap; x-gaps confirm, e.g. P1 y=92 "VOL. 8" ends x=155.7, U+3000 element 155.7–174.4, next text at 174.4);
- (b) TRAIL-SPACE + "→" + LEAD-SPACE " " + "___" sentence-building patterns — all elements have absolute x positions, so a stripped trailing space cannot collapse the gap.
- Tight junctions adjudicated visually against card crops in `$SCR/crops/`: P1 footer quiz y=2348, P2 days strip y=1594, P3 byline "A2 → B1" y=168, P7 future line "tener → tendré, haber → habrá." y=690.03, P7 letter "– Marta （ejemplo, escrito por la redacción）" y=1721.01 (full-width parens inherited from core), P8 keyhead y=1302 "✓ marks the writing task", P8 entry 150 y=2470.24. All render with correct spacing. No source-text change for D2 (spaces exist in sources); **no D2 issue to report**.

## 5. Visual check — all 8 full cards viewed

Downscaled full cards at 975×1350 in `$SCR/full/` (p1-portada … p8-ejercicios), all viewed: no overflow, overlap, footer intrusion, or truncated text on any page.

### 5a. Build fixes verified visually

- (F1) P7 col3 ends 1963.89 = core exactly, disclosure ends "See VOL.9." above box rule (crop `p7-col3-end.png`).
- (F2) P1 LINEX gloss "décimo = lottery ticket (a tenth), 20 euros." on one line, clear of row-B rule (crop `p1-linex-gloss.png`).
- (F3) P2 title "LA NAVIDAD EN LAS CALLES Markets" +69px overhang in empty space (crop `p2-title-wide.png`).
- (F4) P1 BREVES last line "bajo la lluvia." inside the box, box bottom 2306 (crop `p1-breves-box.png`).

### 5b. Other visual observations

- P7 frases rows 2/6/7 wrap to 2 lines with no glyph collision (crop `p7-frases.png`) — inherited from core, documented non-defect.
- P5 title "Figures" overhang verified in empty space.
- Masthead, badge line "TEXT IN SPANISH EXPLANATIONS IN ENGLISH — THE EDITION FOR ENGLISH-SPEAKING READERS", footers "Page N of 8" all clean.
- P8 entry 150 sits clear above footer rule (crops `p8-entry150.png`, `p8-footer.png`).

## 6. Text read — 2026-w51-es-en.text.md, 1,384 lines, read in full

- All 150 keys checked against stems/exercises/answers during the read; matching sets verified: P2 (belén=c, caseta=a, tió=d, alumbrado=b), P3 (nominación=d, gala=c, largometraje=a, cartelera=b), P4 (jornada=b, fase liga=d, eliminatoria=a, pleno=c), P6 F (investidura=c, escaño=a, mayoría=b, gestora=d). Present perfect 60–64, comparatives 56–59, gerunds 75–78, futures 101–104, cloze 113–120, dialogue 145–149 all correct.
- Model text word count verified programmatically (`$SCR/wordcount-model-r2.txt`): exactly 99 words, whitespace split.
- 8 P7 frases verified verbatim against P1–P6 articles including page attributions (also checks.py PHRASE 2×8).
- 19 TO-FILL spots unfilled (checks.py count 19); no fill data invented. (text.md grep counts 13 lines containing TO-FILL; several lines hold more than one spot.)
- No internal labels in reader-facing text found (checks.py: no "2026-w51"/"W51"/"TODO"/standalone "cover", CJK-in-SVG 0). "VOL.8"/"VOL.9" are legitimate reader-facing volume references; "covers" at text.md:1347 is the verb in an answer note ("The title covers two cities, one week").
- Typo sweep (teh/recieve/seperate/occured/adress/exercice/grammer, double spaces): only legitimate hits ("a ver", "haber → habrá"). No typos found.

## 7. Dates, weekdays, arithmetic — all verified

Verified with `TZ='Europe/Madrid' date -d`: Mon 2026-12-14, Tue 15, Wed 16, Thu 17, Fri 18, Sat 19, Sun 20, Mon 21, Tue 22, Wed 23, Fri 25, Thu 31 Dec 2026; Sun 2026-11-29; Tue 2027-01-26, Thu 28, Sat 30 Jan 2027; Sat 2027-02-06; Fri 2026-11-27; Mon 2026-12-07; Fri 2027-01-01. All consistent across pages, exercises, answers.

Arithmetic verified: 29 Nov → 23 Dec = 24 days; 29 Nov → 15–20 Jan = 47–52 days; 176 + 174 = 350 seats; 8.6% > 2 × 4.1%; 2,870 − 98 = 2,772 (2025 prizes); "8 DAYS TO THE DRAW" (Mon 14 → Tue 22); 132 + 52 = 184; 184 + 2 (UPN) = 186; 186 − 176 = 10 above absolute majority.

## 8. Fresh fact-checks (browser.search, 2026-12-08) — all checked claims CONFIRMED

- **El Gordo**: Tue 22 Dec 2026, 9:00, Teatro Real; 2,870M prizes (+98M vs 2,772M in 2025); 205 series; 100,000 numbers; 1,807 prize balls; décimo 20€; Gordo 400,000; 2nd 125,000; 3rd 50,000; all balls new; San Ildefonso children sing; campaign "Corazonada" honours organ donors. Sources: navidad.es, betbrothers.es, elpaisaguilar.es, vozdeldia.es.
- **Goya**: nominations Tue 15 Dec 11:00, Irene Escolar & Ricardo Gómez, YouTube, 232 features, 41st edition, gala Sat 6 Feb 2027 Navarra Arena Pamplona. Sources: box-office.es, mundocine.com, audiovisual451.com, kinotico.es.
- **"La bola negra"**: 10 Feroz nominations, Spain's Oscar candidate (Academia chose it 30 Nov), Cannes Best Direction ex aequo with Pawlikowski. Sources: cinerama.es, articulo14.es.
- **Forqué**: 32nd, Sat 19 Dec, Palacio Municipal IFEMA, presenters Gorka Otxoa & Rocío Muñoz; "La bola negra" 5 nominations; fiction nominees El ser querido / La bola negra / Tres adioses / Yo no moriré de amor; series Celeste T2 / El castillo / Ravalejar / Se tiene que morir mucha gente; César Benítez Medalla de Oro. Sources: cinerama.es, 35milimetros.es, rubik-audiovisual.com, vanidad.es.
- **Spelling "Ravalejar"**: CONFIRMED correct; majority of sources (cameraandlightmag, audiovisual451, bestmovie, extradigital, 35milimetros, box-office) use "Ravalejar"; vanidad.es is internally inconsistent ("Ravalear" in its list, "Ravalejar" in its body). Not a defect.
- **Granada Capital 2031**: announced Thu 3 Dec, Museo Arqueológico Nacional, Tanja Mlaker, beat Cáceres / Las Palmas de Gran Canaria / Oviedo, shared with Victoria (Gozo), motto "Una llave para Europa", 9 cities in process. Sources: granadasocial.org, viajar365.com, cronicadeandalucia.com, EFE via canariasnews.es.
- **Benidorm Fest**: 18 songs Thu 17 Dec; 896 entries; artists presented 14 Oct incl. Vicco, Merche, Isabel Aaiún, Bombai, Ladilla Rusa, Andrés Koi (ex-Dvicio), Pipiolas; semis Tue 26 / Thu 28 Jan 2027, final Sat 30 Jan, Palau d'Esports L'Illa; Eurovision participation undecided, RTVE president proposed maintaining withdrawal. Sources: masdecibelios.es, es.wikipedia.org/wiki/Benidorm_Fest_2027, elfocodiario.com.
- **Stranger Things**: vol. 2 Fri 25 Dec, 3 episodes "Shock Jock" / "Escape from Camazotz" / "The Bridge"; vol. 1 26 Nov, 4 episodes, briefly crashed platform; finale Thu 31 Dec, also in US cinemas. Source: chicabinaria.com. (Some stale search results misdate these to 2025 — the freshest source confirms 2026 dates.)
- **Cinema**: "Vengadores: Doomsday" Thu 17 Dec Spain; "Dune: Parte tres" Fri 18 Dec Spain; Dune re-releases from 4 Dec. Sources: 3djuegosguias.com, guiadelocio.es, allnira.online.
- **"Puedes verlo todo"**: 25 Dec 2026 Spanish cinemas, Nathan Fielder & Lance Oppenheim, documentary about Elizabeth Holmes / Theranos, 174 min, pre-screened 26 Nov in 100+ cinemas. Sources: eldiariodemadrid.es, encadenados.org, cinemagavia.es, mundocine.com.
- **La Liga J17**: Sat 19 Sevilla–Racing 14:00, Valencia–Espanyol 16:15, Osasuna–Villarreal 18:30, Barça–Real Sociedad 21:00; Sun 20 Rayo–Málaga 14:00, Celta–Atlético 16:15, Alavés–Elche 18:30, Depor–Real Madrid 21:00 Riazor; Mon 21 Athletic–Betis 21:00; Getafe–Levante pending programming. Sources: riazor.org, yhocam.com, lagrada.org, realmadrid.com. Edition lists Getafe–Levante on Sunday with no time — acceptable; one API-derived source lists it Sun 18:30, others say pending.
- **J16**: Fri 11–Mon 14 Dec, closes Mon 14 21:00 Espanyol–Celta. Source: panoramahoje.com.
- **Champions MD6**: Tue 8 Villarreal–Sabah 18:45, Barça–Man City 21:00 Camp Nou; Wed 9 Betis–Como 18:45, Arsenal–Real Madrid 21:00, PSV–Atlético 21:00. After MD5: Real Madrid only team with full wins, 15 pts, 1st; Barcelona in 12-pt group, 4th; MD7 19–20 Jan 2027. Sources: flashscore.es, stats-data.com, futbolhorarios.com.
- **Copa del Rey round of 32**: all 8 edition fixtures + times confirmed via RFEF (rfef.es, eurosport.es): Zaragoza–Barça Tue 15 21:00; Zamora–Betis Tue 15 19:00; Cartagena–Sevilla Tue 15 21:00; Reus–Real Sociedad Wed 16 19:00; Arosa–Atlético Wed 16 21:00; Sant Andreu–Valencia Wed 16 21:00; Granada–Athletic Thu 17 21:00; Real Ávila–Real Madrid Thu 17 21:00. Single leg at lower-league ground; Supercopa four enter this round.
- **Christmas markets**: Plaza Mayor 27 Nov–31 Dec, 104 casetas, belenes/adornos/artículos de broma; Santa Llúcia 27 Nov–23 Dec, since 1786, oldest in Catalonia; Seville Belén fair to 22 Dec; Madrid lights 21 Nov–6 Jan; La Navideña Plaza de España 21 Nov–7 Jan with ice rink. Sources: tourism-tickets.com, prensahotelera.com, elfolio.es.
- **Tourism**: 89.97M (~90M) international tourists Jan–Oct 2026, +4.9%, record; spending 127,524M, +7.5%, record. Sources: INE Frontur/Egatur via diariofinanciero.com, lamoncloa.gob.es.
- **OCU basket**: 17 fresh foods, +8.6% y/y, highest since 2018; Nov CPI advance 4.1%. Sources: elpaisaguilar.es, diariofinanciero.com, democrata.es.
- **Randstad**: 588,365 Christmas contracts, +9.1% vs 539,210 in 2025. Sources: corresponsables.com, periodicodeltalento.com. Unemployment: −4,234 in Nov to 2,418,399 ≈ 2.4M. Sources: infoempleonews.com, factorhumano.es.
- **Pensions/retirement**: contributory pensions provisionally +3.5% from Jan 2027, definitive figure with 15 Dec CPI (edition's TO-FILL is correct); ordinary retirement age 67 from 1 Jan 2027 (65 with 38 years 6 months contributions). Sources: tribunazamora.com, elfolio.es, oikosconsultores.es.
- **Words of the year**: Oxford "slopaganda" announced 1 Dec, usage +1,300%; Cambridge "human" 18 Nov (one roundup notes Cambridge's date appears as both 17 and 18 Nov in its own materials — edition says 18 Nov, within that range); Collins "mogging" 3 Nov; Dictionary.com "maxxing" — Dictionary.com's own article dated 25 Oct 2026, press release datelined 26 Oct (edition says 25 Oct, matching the article date; the 26 Oct date is the press-release/reporting date). Sources: dictionary.com, smithsonianmag.com, arcwize.com, lootpur.in, theworlddata.com, freshcalendars.com.
- **RAE director**: first vote Thu 3 Dec, no absolute majority (Fernández-Ordóñez 15, Cebrián 10); second vote Thu 10 Dec, Fernández-Ordóñez vs Cebrián. Sources: theintelligent.es, diariodia.es, letralia.com, es.fixnews.net, vamospanish.org. Edition's BREVES TO-FILL is correct.
- **FundéuRAE 2025 word**: "arancel", announced Wed 17 Dec 2025. Source: fundeu.es. Edition text.md:869 states this exactly.
- **Valencia DANA Sun 6 Dec**: >100 l/m² at points in the province (Gandía 110, Tavernes 101); Valencia city 81.2 l/m²; Valencia Marathon ran in rain. Sources: 7televalencia.com, diariogandia.com, runningvalencia.com. Edition says "más de 100 litros por metro cuadrado" without pinning it to the city observatory — consistent with provincial records.
- **Santo Tomás Bilbao**: Mon 21 Dec 2026, 77th edition, El Arenal, from 9:00, talo/txakoli/queso/miel. Sources: pulsohotelero.com, elbebe.com, kulturklik.euskadi.eus. Edition text.md:211 states this exactly.
- **Vigo lights**: encendido Sat 14 Nov 2026, 20:00, Porta do Sol, ~12M LED, ~500 streets. **Málaga Calle Larios**: encendido 27 Nov 18:30, show "Natividad de luz" 3 passes daily 18:30/20:30/22:00 until 4 Jan. Sources: travel-casa.com, elconstitucional.es, chenoaventuras.com, megustaviajarbarato.es.
- **Election 29 Nov 2026 (edition's P6 premise)**: CONFIRMED by multiple sources — PP won with 132 seats (32.53%, 9.2M votes), PSOE 116 (28.87%), Vox 52 (16.10%, +19); PP+Vox = 184, +UPN 2 = 186, ten above the 176 absolute majority; PP also won the Senate (126 directly elected); new Congress to be constituted Wed 23 Dec; investiture window 15–20 Jan per the Senate president's forecast. Sources: politico.es, lagacetadecanarias.com, reporterosdelsur.org, diariodia.es, junior-report.media. The edition's P6 figures (132/116/52, 184, 186, 176, 350 seats, 23 Dec constitution, 15–20 Jan investiture) all match.

## 9. Spanish/English language check

Full text read (1,384 lines). Spanish article text and English explanation/notes layer both checked for grammar, spelling and idiom. No errors found. Notable verified points:

- Q137/Q138 translation keys are correct English ("Tuesday is the El Gordo draw day." / "The songs are unveiled on Thursday.").
- P6 F matching set and the D'Hondt explanation (text.md:751) are accurate.
- P7 future-tense rule "tener → tendré, haber → habrá" and the "a ver"/"haber" distinction are correct.
- Q95 note (text.md:1273) "Christmas season to create 588,365 jobs" paraphrases "contratos" (contracts) as "jobs" — the key itself is "588.365 contratos" (correct); round 1 already considered this a journalistic paraphrase and left it. Independent view: acceptable gloss, not a defect. Recorded as a considered observation, not an issue.

## 10. Observations (not issues — no fix required)

1. **Q95 note paraphrase** — "jobs" for "contratos" (text.md:1273). Acceptable journalistic gloss; key is correct. Not an issue.
2. **P5 title overhang worse than core** — +55.7px vs core +17.7px (English title longer), but lands in empty next-column space, verified visually. Not a defect.
3. **Getafe–Levante listed Sunday with no time** — sources conflict ("pending programming" vs one API listing Sun 18:30); listing without a time is the safe choice. Not an issue.
4. **RAG vote clause (text.md:869)** — "la votación gallega de la Real Academia Galega cierra el miércoles 16 de diciembre" could not be externally verified (search returned RAE Madrid results instead); it is a single BREVES clause, not a tested exercise, and there is no evidence it is wrong. Recorded as unverified, not an issue.
5. **Dictionary.com "maxxing" date** — 25 Oct (article date) vs 26 Oct (press-release/reporting date); edition uses 25 Oct, matching Dictionary.com's own article. Not an issue.
6. **Cambridge "human" date** — 17 vs 18 Nov appears across sources; edition uses 18 Nov, the majority date. Not an issue.
7. **Card PNG hashes** — KIT lists none (§1b). Gap in the KIT, not in the edition.
8. **dump_reg.py scratch path** — running it in the scratch build wrote `registry.json` to the builder's hardcoded scratch path; content regenerated identical. Avoid re-running; use the already-written registry.
9. **Per-page font minima in KIT** — not re-measured per page; only doc/page-8 minima (10.12pt) were measured, above the 9.75pt floor.

## 11. Round 1 cross-check

`proofread-round1.md` claims CLEAN, zero findings. Independent round 2 agrees: no finding in round 1 was missed, and no new defect was found. The Q150 Chinese-key pattern, the P5 overhang, the P7 frases wraps and the Q95 note were all already noted in round 1 / FIX-LOG.md and are confirmed here as settled patterns or acceptable glosses, not defects.

**Verdict: FINAL — 0 issues.**
