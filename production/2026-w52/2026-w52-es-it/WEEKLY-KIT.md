# WEEKLY-KIT — 2026-W52 es-it (VOL.9)

- Edition: target Spanish (`es`), reader Italian (`it`), VOL.9, issue dates 2026-12-21–2026-12-27.
- Directory: `/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-es-it/`
- Core (read-only, untouched): `/home/hatch/workspace/weekly-git/production/2026-w52/core-es/`
- Spanish core layer frozen; only the explanation layer (glosses, vocabulary notes,
  exercise instructions, answer notes, caption explanation parts, headers/footers,
  masthead badge/furniture) is in native Italian.
- Status: built + self-proofread (`proofread-round1.md`); round-2 independent
  proofread NOT FINAL (6 findings) fixed + self-checked, see `FIX-LOG.md`.
  NOT self-certified FINAL; a fresh full independent round is still required.
  No insert/commit/push performed.

## Contents

- P1 El Gordo, Tuesday 2026-12-22 09:00, Teatro Real; slogan «Compartir nos da la vida».
- P2 Christmas at home, Nochebuena/Navidad/San Esteban, school calendar, OCU Christmas
  table +8,6%, Reyes letter/cabalgata/roscón.
- P3 «Corazonada» advert, markets, cinema incl. «Jumanji: Mundo abierto» 2026-12-25.
- P4 LaLiga matchday 17 + Christmas break; San Silvestre Salmantina 2026-12-27,
  Vallecana 2026-12-31.
- P5 Second-hand presents/surveys; «Stranger Things» volume 2 on 2026-12-25.
- P6 New Cortes constituting Wednesday 2026-12-23 10:00; 29-N proclamation status;
  lottery probability/tax.
- P7 Future simple; `compartir` + `me gustaría`; `cuando` + subjunctive /
  `es probable que`; common errors; word of week `compartir`; editor example letter
  + disclosure; 8 quoted sentences; VOL.10 preview.
- P8 38 exercises + registry-generated answers; model text 89 words.
- Exercises: 150 total, continuous numbering; A2 48 / B1 74 / B2 28;
  by page P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38.
- Images only from the core PD/CC0 set (no new images): P1 `assets/teatro_real1890.jpg`
  (PD), P7 `assets/book_hours.jpg` (PD), P8 `assets/swan_pen.jpg` (PD),
  P3/P5 editorial line illustrations, moth asset.

## Core identity (verified before build, all four matched the assignment)

- core text `2026-w52-es-es.text.md`
  `57d9c792bc17a8eaffed6ba498c9e71b91292115230386fb1b37d2d1b20ede5f` 53,052 B
- core print `La-Lucerna-VOL9.pdf`
  `b0b9ba23aa110bccb6ee51c4ec0d2f7c37c8cfc45970235587d2abbd894a9c57` 2,429,198 B
- core web `La-Lucerna-VOL9-web.pdf`
  `be76b5d67fc5e7172164686d1b8d77dd6e0e96989926e2cd90f0a84ef2927e86` 711,879 B
- core `ABSTRACT.txt`
  `4d55d5eb1ba4064da3cf2415c33486a6e30af5c0bc7538f3248f7e995a1ae988` 244 B
- `freeze.py baseline` on the core: 8/8 SVGs byte-identical (core integrity intact).
- `freeze.py diff` core vs edition (final): added CJK characters 14, all U+3000
  full-width spaces; added Latin strings 472, all Italian explanation layer /
  rewrapped fragments; 0 CJK ideographs in visible text.

## Method

- Copied core true sources (`content12/34/56/7/8.py`, `bslib4.py`, `svglib.py`,
  `run.py`, `render.py`, `dump_reg.py`) + `assets/` into the edition directory.
  Baseline unmodified copy built green (TOTAL 150, no overflow/head warnings).
- Extracted CJK-bearing string literals (539 occurrences, 320 unique), authored
  Italian pairs, built `map.json` (286 entries, 500 replacements, sorted by
  descending old-string length against prefix collisions) and applied with a
  two-phase `apply_map.py` (verify every count in memory first, abort without
  writing on mismatch, then write; compile-checked, no U+FFFD).
- After application: 0 CJK ideographs in edition content/bslib/render/run/dump
  sources; `svglib.py` retains CJK only in comments/docstring (not rendered),
  matching W51 precedent.
- Spanish-frozen exceptions (translation layer only): Q137 key
  `Condividere ci dà la vita.`; Q138 key `Mercoledì si costituiscono le nuove Cortes.`;
  Q137/Q138 note `Cfr. l'originale.`; Q139 Italian stem
  `La tavola di Natale sale in media dell'8,6%. → ___` (Spanish key unchanged);
  Q140 Italian stem `Senza la maggioranza assoluta bisogna negoziare. → ___`
  (Spanish key unchanged); Q150 registry key
  `Domanda aperta — testo modello sotto in questa pagina`, printed note
  `Vedi il testo modello nella sezione H (89 parole)`.
- Modality preserved: `se plantea regalar de segunda mano` → `pensa di regalare
  usato` / `pensa di regalare di seconda mano` (not strengthened).
- Deadlines: `entro cinque giorni dalla costituzione`; `Riscossione entro il 22 marzo 2027`
  (Italian `entro` includes the stated day).
- Italian number format in the explanation layer (dot thousands, comma decimals):
  `400.000`, `125.000`, `328.000`, `40.000`, `72.000`, `360.000`, `15.304`,
  `108.000`, `8,6%`, `42,7%`, `70,4%`, `24,6%`.
- Dates/weekdays verified with `date -d` (Europe/Rome): 2026-12-21 Mon …
  2026-12-27 Sun; 2026-12-31 Thu; 2027-01-05 Tue; 2027-01-06 Wed; 2027-03-22 Mon.
- Furniture: masthead badge
  `TESTI IN SPAGNOLO　SPIEGAZIONI IN ITALIANO — L'EDIZIONE PER CHI PARLA ITALIANO`;
  footer `La Lucerna　SETTIMANALE SPAGNOLO VOL.9　TESTI IN SPAGNOLO　SPIEGAZIONI IN ITALIANO`;
  `Pagina {n} di {total}`; gloss prefix `Nota — `.
- P7 Marta example letter and full-width parentheses kept verbatim (core Spanish
  target content). Spanish bylines/article text/stems/keys/model text/TO-FILL
  slots/29-N wording frozen except the exceptions above.

## Layout fixes during build (edition sources only, via exec Python scripts)

1. Box titles shortened after occlusion/boxtitle flags:
   `EL SORTEO EN CIFRAS　L'estrazione in cifre` → `…　In cifre`;
   `EN ESTA EDICIÓN　In questo numero` → `…　Sommario`;
   `CORRER EN NAVIDAD　Correre a Natale` → `…　Si corre`.
2. Self-proofread wording: note 14 → `Sfilata dei Re Magi il 5 gennaio, pomeriggio`;
   note 80 → `Campioni diversi: non si fondono in una media`.
3. Visual card check: P1 top strip collided with the date line
   (`GLI SPAGNOLISEMANA`) → shortened to
   `CADA SEMANA EN ESPAÑOL　LO SPAGNOLO DEGLI SPAGNOLI`;
   P2 exercise bridge orphaned across columns → one line
   `Leggi pagina 2 e scegli la risposta giusta.`
   Rebuilt and re-rendered; P1/P2 cards re-inspected clean.

## Build / render

- Build: edition `run.py` with `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
  → TOTAL 150, MODELO 89 words, 0 FLOW OVERFLOW / HEAD TOO WIDE.
  Flow ends (final build): P1-headline 1715/1828, P1-quiz 2491/2560,
  P2-feature 1484/1540, P3-main 1524/1560, P4-main 1039/1080, P5-main 1293/1560,
  P6-main 1395/1540, P7 a2 1414 / b1 1477 / b2 1605 (bottom 1850),
  P8-ex 1054/1252, P8-keys 2518/2560.
- Render: edition `render.py` under the render lock
  (`/home/hatch/workspace/weekly-git/tools/render.lock.d`, atomic `mkdir` claim,
  `owner.txt` written, foreground tight polling, only own lock released;
  available memory at claim 675 MB ≥ 500 MB (fix re-render)).
  8 cards 1950×2700; print raw 1,038,151 B → q80 JPEG 461,262 B;
  web raw 415,392 B (54,773 text bytes) → q80 JPEG 278,121 B.
  Image streams swapped 3 + 3 (560×414, 620×190, 620×611 print;
  272×201, 303×92, 303×298 web); already-JPEG 0, skipped 0.
- q80 render difference (embedded JPEG vs source asset pixels, page-area weighted):
  print max 0.000218 (P1), web max 0.000429 (P1, includes downscale-filter
  mismatch) — both ≤ 0.0005. q85 was pre-authorized for the fix pass; not needed.
- All 8 rendered cards visually inspected (P1/P2 re-inspected after fix 3):
  masthead badge/kicker, boxes, P7 quotes/errors/word/letter/preview, P8 exercise
  area, swan-pen image/caption, answers and footer clearance all clean;
  no overlap, clipping, or covered text.

## Gates (final artifacts)

- `checks.py` PASS: 8 SVGs, badge ×1, footer ×8, TO-FILL 10, CJK ideographs 0,
  ABSTRACT 1 line, no ASCII double quotes.
- `occlusion_audit.py`: selftest OK; 0 flags; NEW vs core 0.
- `boxtitle_check.py`: 47 titles, 329 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal.
- `spill_sweep.py`: 38 boxes, 164 candidates, 0 SPILL, 164 OBSERVE.
- `p8.py extract`: 150/150 noted. `p8.py compare` vs core: CLEAN,
  `missing=[]`, `extra_count=0`, `uncertain=[]`, `keydiff=[137, 138]`
  (expected Italian translation-answer keys).
- Registry vs core: 150/150; level diffs none; page diffs none;
  key diffs [137, 138, 150] by design.
- Golden sentences: each of the 8 core quoted sentences occurs exactly 2× in the
  edition text (body + P7), 8/8.
- PDFs: print and web both 8 pages, 1462.5×2025 pts.
  `pdftotext` print vs web byte-identical (54,773 B each), also `-layout`
  byte-identical — web PDF has a real text layer.
- `style_check.py`: pages 8; paper `#fbfaf6` present; CJK chars in visible text 0;
  badges 138 (A2 42 / B1 71 / B2 25), badge mismatches none;
  min font P1 11.62pt, P2 12.75pt, P3 11.62pt, P4 12.75pt, P5 11.62pt,
  P6 12.75pt, P7 11.62pt, P8 10.12pt.
  Palette observations are the inherited moth/illustration colours.
- `pdf_edge_scan.py`: 8 pages, 0 TOUCH, 0 NEAR.
- P8 lowest non-footer baseline (PDF spans): SVG y ≈ 2552.0, clearance ≈ 44.0
  to the footer rule at y=2596.
- Fonts: Newsreader + UnifrakturMaguntia embedded; Noto Sans/Serif CJK SC subsets
  present only for U+3000 / full-width punctuation (0 CJK ideographs visible).
- `pdfimages`: 3 images per PDF, matching core count; print 141 ppi, web 69 ppi.

## TO-FILL (10 spots, verbatim from core, unfilled)

1. `[TO-FILL — EL GORDO: número premiado y lugar de venta, fuente oficial de Loterías]`
2. `[TO-FILL — MENSAJE DEL REY, jueves 24, 21:00, texto oficial de la Casa Real]`
3. `[TO-FILL — OCU, tercera medición, con su fecha]`
4. `[TO-FILL — TAQUILLA, primer fin de semana]`
5. `[TO-FILL — JORNADA 17, resultados y Athletic–Betis del lunes 21]`
6. `[TO-FILL — SAN SILVESTRE SALMANTINA, domingo 27]`
7. `[TO-FILL — JORNADA 17, fuente oficial de LaLiga]`
8. `[TO-FILL]`
9. `[TO-FILL — PROCLAMACIÓN DEL 29-N, fecha y publicación oficial]`
10. `[TO-FILL — PRESIDENCIAS, Congreso y Senado, miércoles 23]`

29-N: at core close (2026-12-14) proclamation was not complete; no party seats are
printed as official results (`no imprime escaños por partido como resultado oficial`
present verbatim in the edition text).

## ABSTRACT.txt

`La Lucerna, settimanale in spagnolo per imparare lo spagnolo leggendo: El Gordo e Condividere ci dà la vita, il Natale a casa, le nuove Cortes, la Liga in pausa e i regalos di seconda mano, con 150 esercizi da A2 a B2 e tutte le risposte.`

## Artifacts (SHA-256 / bytes)

- `2026-w52-es-it.text.md`
  `a32f37b6d727ce31f3d3f72eeb28da176297eedfdc2f938982bb3d3d60caf3e5` 53,859 B
- `La-Lucerna-VOL9-es-it.pdf` (print)
  `240a1eb1499bc9055dc97f08d5d0a51eedd930d17738c52fcae172ff12ba3a8a` 461,262 B
- `La-Lucerna-VOL9-es-it-web.pdf` (web)
  `cf32af22a964888a16c1886e6ab843fbce94d3bfa772b190b4b33c36402fe09a` 278,121 B
- `ABSTRACT.txt`
  `a17a541ffe1f6494189c6624c13568425bc673a5fd6e290886c5859e8754c110` 239 B

SVGs:

- `svg/p1-portada.svg` `c78b52f3ceda373685f48a041cf1dbbb17663ca254e812b91f7cc06b2ea4b521` 138,834 B
- `svg/p2-vida.svg` `aef4d42fe7eb8689f2d45bce301e916f23a4f5de612530b535802cf94ab7064f` 38,909 B
- `svg/p3-cultura.svg` `2faf7ac3fee9f61581c826014d73b6e90aefe0513eceeb7ba94ba03d14123a0c` 41,558 B
- `svg/p4-deporte.svg` `8dfe98eac99966f07fa6786f3bed37a342f591f23f5d66b82a1ac4b9af5f2b81` 37,161 B
- `svg/p5-juventud.svg` `29e06e932d07fa32456ecdafec1c17f7408e94aa0f911f98a4d8df215fbbaa38` 39,980 B
- `svg/p6-afondo.svg` `81385ce6d80babc9e41888a5db33ee23ab51c81a48f3f9b1ffe3d9ca724f225f` 42,189 B
- `svg/p7-lengua.svg` `338e88ebbd9654153cd48cec65320bba1f6bc57552f075cf5bf31dd017333315` 85,682 B
- `svg/p8-ejercicios.svg` `91e9df62f0a1a61d2cda18f694eafb8c210485764a37bf1a640fef8dca79f202` 176,188 B

Also in the edition directory: true sources (`content12.py`, `content34.py`,
`content56.py`, `content7.py`, `content8.py`, `bslib4.py`, `svglib.py`, `run.py`,
`render.py`, `dump_reg.py`, `checks.py`), `assets/`, `cards/` (8 PNGs),
`SYNC-LOG.md`, `proofread-round1.md`, `proofread-round2-independent.md`, `FIX-LOG.md`.

## Observations / open items

- Round-2 findings fixed (see `FIX-LOG.md`); a fresh full independent proofread
  round is still required; this build does not self-certify FINAL.
- TO-FILL 10 spots await their dated official results (see list above).
- `svglib.py` CJK appears only in comments/docstring, not rendered text.
- CJK font subsets in the PDFs serve only U+3000/full-width punctuation.
- No insert, commit, or push was performed; `weekly-direct` was not touched.
