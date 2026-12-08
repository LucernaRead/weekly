# WEEKLY KIT — La Lucerna · VOL.8 · Spanish target, Portuguese reader (2026-W51, 14–20 Dec 2026)

Fan-out edition (target=es, reader=pt). 8 pages, 150 exercises, levels A2–B2.
Built 2026-12-08 by the W51 es-pt fan-out builder. No commit, no push in
this task. Target-language content (articles, headlines, stems, keys,
facts, TO-FILL boxes, captions, model text) is BYTE-IDENTICAL to core-es —
only the explanation layer is translated into Portuguese (Chinese → Portuguese).

## Spec

- Masthead: VOL.8, week of December 14 to December 20, 2026. Frontmatter
  vol = 8 (production/volumes.json, VOL.8 already allocated for 2026-W51).
- Layout: 8 pages, 4 columns, 1950×2700 px/page; SOP §1.1 (newsprint
  #fbfaf6, book-green #37402f, olive #46581f, Newsreader / Noto Serif).
  Masthead `SEMANÁRIO ESPANHOL　VOL.8　EL GORDO　A INVESTIDURA　O CINEMA`,
  spacing 3.0 — measured 1614.5 px vs 1797 px available (W50 es-pt
  precedent: 1622.1 px at 3.0).
- Structure (SOP §4): P1 lead + hot list + contents + briefs + lightning
  quiz; P2 life; P3 culture; P4 sports; P5 youth; P6 deep-read + charts;
  P7 language column (3 levels) + error clinic + word of the week +
  readers' letters + golden sentences + next-week preview; P8 assessment
  + writing + all answers.
- Exercises: 150 total; by page 10 / 18 / 18 / 18 / 18 / 18 / 12 / 38;
  by level A2 48 / B1 74 / B2 28; by type (Portuguese names): Completar
  frases 47, Múltipla escolha 52, Emparelhamento 16, Construir frases 7,
  Transformar frases 6, Verdadeiro ou falso 4, Completar o texto 13,
  Traduzir 4, Redação 1. Unified registry numbering 1–150; P8 answers
  registry-generated.
- P8 model text: 99 words («Mi semana de Navidad»), byte-identical to
  the core.
- P8 last baseline MEASURED (SVG text y, not the flow cursor): y=2555.36
  (key 72 note line); flow cursor ended y=2562. Footer rule at 2596,
  clearance 40.6 px. Core's last baseline is 2538.04 (Chinese notes are
  shorter); Portuguese notes run 17 px lower, still clear.
- Explanation layer translated into Portuguese (precedent: W50 es-pt,
  same pair): kicker (`Todas as semanas　O que os espanhóis leem, em
  espanhol`), masthead, band subtitles, bridge/gloss strings
  (`Nota — ` prefix), box titles + parenthetical glosses, ¿Y TÚ?
  prompts, exercise type names / instr labels (Complete / Decida /
  Reescreva / Traduzir / Construir frases / Emparelhe as palavras /
  Ver original), P7 bridges/clinic/word-box/letter-note/golden-sentence
  translations/next-week line, P8 band/notes/match notes, bslib4 footer
  (`La Lucerna　SEMANÁRIO ESPANHOL VOL.8　TEXTOS EM ESPANHOL
  EXPLICAÇÕES EM PORTUGUÊS`, `Página {n} de {total}`), render.py
  filenames. NOT translated (kept Spanish, target content): section
  heads, bylines, chart titles, `VOL. 8　OCTAVA EDICIÓN`, tagline,
  article text, exercise stems, P8 section heads, the `ld` letter note,
  the `— PÁGINA {N} —` separator (identical in both languages).
- Translation map: 255 entries, 468 replacements
  (`scratch-fanout-es-pt-dec08/map.json`, longest-first so substring
  containment is safe). 7 W50 carryovers removed (not in W51).
- ABSTRACT.txt: Portuguese, one line, practice framing, 294 bytes.

## Contents (same as core-es; only the explanation layer differs)

- P1 LEAD — El Gordo draw Tue Dec 22, 9:00, Teatro Real: 2,870 million
  euros in prizes (98m more than 2025); El Gordo 400,000 euros per
  décimo (20 euros); second prize 125,000, third 50,000; 205 series;
  campaign «Corazonada», tribute to organ donors. Hot list: investiture
  talks, Goya nominations Tue 15, Copa Dec 15–17, La Liga closes the year.
- P2 LIFE — Christmas in the streets: Plaza Mayor market Nov 27–Dec 31
  (104 stalls), Fira de Santa Llúcia since 1786, Feria del Belén to
  Dec 22; lights (Madrid Nov 21–Jan 6, Vigo from Nov 14); ice rink
  La Navideña to Jan 7; Santo Tomás fair Mon Dec 21 (outside the week).
- P3 CULTURE — Cinema closes the year: Goya nominations Tue Dec 15,
  11:00 (232 features); Forqué Sat Dec 19; Goya gala Sat Feb 6, 2027,
  Navarra Arena, Pamplona; premieres «Vengadores: Doomsday» Thu Dec 17
  and «Dune: Parte tres» Fri Dec 18; Granada European Capital of
  Culture 2031 (announced Thu Dec 3).
- P4 SPORT — Matchday 16 Fri Dec 11–Mon Dec 14 (Espanyol–Celta closes
  Mon 21:00); matchday 17 Sat Dec 19–Sun Dec 20 (Barça–Real Sociedad
  Sat 21:00, Deportivo–Real Madrid Sun 21:00); Copa del Rey round of 32
  Tue Dec 15–Thu Dec 17 at the modest team's ground; Champions
  matchday 6 Tue Dec 8–Wed Dec 9 (Real Madrid sole team with a full
  house: 15 points, first).
- P5 YOUTH — Benidorm Fest: 18 candidate songs revealed Thu Dec 17;
  896 songs received; semi-finals Tue Jan 26 / Thu Jan 28, 2027, final
  Sat Jan 30; Eurovision representation undecided. «Stranger Things»
  final volume Fri Dec 25 on Netflix; final episode Thu Dec 31.
- P6 DEEP READ — How a president is chosen: Feijóo won the Nov 29
  election; investiture needs an absolute majority (176 of 350);
  new Cortes constituted Wed Dec 23; investiture expected Jan 15–20;
  Christmas basket up 8.6%; pensions up ~3.5% from Jan 2027;
  retirement age rises to 67 on Jan 1, 2027.
- P7 LANGUAGE — future simple; lottery vocabulary; words of the year
  (Oxford «slopaganda», Cambridge «human», FundéuRAE 2025 «arancel»);
  error clinic; word of the week «corazonada»; readers' letters (no
  real letters arrived — editor's example + disclosure, promise rolled
  to VOL.9); 8 golden sentences from this issue; NEXT WEEK VOL.9
  preview (El Gordo result, Christmas at home, readers' letters).
- P8 TEST — complete the chronicle 8 + general questions 8 + read and
  answer 4 + build sentences 4 + translate 4 (2 ES→PT, 2 PT→ES) +
  keywords matching 4 + at the lottery office 5 + writing 1.

## TO-FILL (19, all open at press time, all boxed, carried over exactly from core §6)

1. **P1 BREVES** (1): RAE director result — second vote Thu Dec 10
   (Inés Fernández-Ordóñez vs Juan Luis Cebrián); fill after the vote,
   source RAE official.
2. **P3 fact box** (2): Goya nominations — fill after Tue Dec 15, 11:00;
   Forqué winners — fill Sat Dec 19 evening. Sources: Academia de Cine
   / Premios Forqué official.
3. **P4 results** (5 strings, 2 number sets):
   - Matchday 16 results (3 strings, one set): article
     `[TO-FILL — JORNADA 16]`, results box
     `[TO-FILL — JORNADA 16, fuente oficial de LaLiga]`, calendar note
     `[TO-FILL — JORNADA 16]`; fill Dec 11–14 (after Mon 14, 21:00
     Espanyol–Celta), source LaLiga official.
   - Champions matchday 6 results (2 strings, one set): article
     `[TO-FILL — CHAMPIONS, JORNADA 6]`, results box
     `[TO-FILL — CHAMPIONS, JORNADA 6, fuente oficial de la UEFA]`;
     fill after Dec 8–9, source UEFA official.
   - Calendar note «Resultados de la jornada 16 y de la Champions,
     jornada 6: [TO-FILL].» covers both sets; counted in the J16 three.
4. **P6 result box** (10 strings): title mark 1 (`EL RESULTADO —
   [TO-FILL]`); header mark 1
   (`[TO-FILL — RESULTADO OFICIAL DEL 29-N]`); 8 number slots —
   turnout 1, PP votes/seats 2, PSOE votes/seats 2, Vox votes/seats 2,
   absolute majority (176)? 1. Fill after the official count, sources
   Junta Electoral Central / Ministerio del Interior.
5. **P6 pensions figure** (1): `[TO-FILL — PENSIONES, DATO DEFINITIVO
   15 DIC]` — fill after Tue Dec 15, source government/INE official.

Fill procedure: fill the `[TO-FILL]` slots in the matching `content*.py`,
re-run `run.py` + `render.py`, re-run all §7 gates (freeze 8/8, p8
compare, occlusion 0 flags, print/web text identical, keycheck, quotes
census), confirm TO-FILL residue is 0, then hand to independent
proofreading.

**§6 consistency (from core §6, inherited from W50 §6)**: P6 article
already names the winner — «Feijóo ganó las elecciones del 29 de
noviembre». When the P6 result box is filled, the winner must match the
article (PP / Feijóo); if the official result contradicts the article,
fix the article first, then fill the box — never one side only.

## Images (all public domain, frozen from the core)

| Page | Image | Licence / credit |
|---|---|---|
| P1 | `assets/teatro_real1890.jpg` — 1890 Teatro Real ball engraving | PD (verified W49, reused file); credit «Grabado, 1890 — dominio público (Wikimedia Commons)» |
| P3 | editorial line-drawn cinema camera `illus_cine` (new in `svglib.py`) | not a photo, editorial illustration, labelled |
| P5 | editorial line-drawn microphone `illus_micro` (new in `svglib.py`) | not a photo, editorial illustration, labelled |
| P7 | `assets/book_hours.jpg` — medieval book of hours decorated initial | PD, reused W47–W50 |
| P8 | `assets/swan_pen.jpg` — swan pen photo | PD, reused W47–W50 |
| Top bar | `assets/lucerna-moth.svg` | reused W50 |

- `svglib.py` also defines `illus_bombo` (lottery drum line drawing),
  unused this week, kept for later.
- Copied into `assets/` but unused this week: `teatro_real1853.jpg`
  (1853 Teatro Real photo, used in W50 P3).
- No image changed, added, or removed in this fan-out.

## Build / repro commands

Build sources in this dir: content12.py, content34.py, content56.py,
content7.py, content8.py, bslib4.py, svglib.py, run.py, render.py,
dump_reg.py. NEVER edit the Python build sources with muse.write/edit —
they silently strip bracketed text and flatten indentation; use exec
Python replacements instead. Translation map + apply script in the
scratch dir (map.json, 255 entries; make_map.py, apply_map.py).
Portuguese forms per W50 es-pt: footer SEMANÁRIO ESPANHOL VOL.8 /
TEXTOS EM ESPANHOL / EXPLICAÇÕES EM PORTUGUÊS, gloss prefix
`Nota — `, footer `Página N de 8`, P8 separator `— Página N —`,
kicker spacing 3.0, type names Completar frases / Múltipla escolha /
Completar o texto / Verdadeiro ou falso / Construir frases /
Transformar frases / Traduzir / Emparelhamento / Redação, instr
Complete / Decida / Reescreva / Traduzir / Construir frases /
Emparelhe as palavras / Ver original.

```
cd production/2026-w51/2026-w51-es-pt
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text_fanout_pt.py
# render (memory + lock gated: free -m available >= 500 MB; claim the
# lock first — see "Render lock" below)
#   scratch/render_driver.sh (trap-based release only if this agent
#   created the lock; 5 s tight polls; never delete another agent's lock)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
# gates (from weekly-git/tools/)
./venv/bin/python freeze.py baseline --build ../production/2026-w51/core-es \
  --core-svg ../production/2026-w51/core-es/svg --out <scratch>/freeze-baseline
./venv/bin/python freeze.py diff --core-svg ../production/2026-w51/core-es/svg \
  --edition-svg ../production/2026-w51/2026-w51-es-pt/svg
./venv/bin/python p8.py extract --p8 ../production/2026-w51/2026-w51-es-pt/svg/p8-ejercicios.svg --total 150
./venv/bin/python p8.py compare --core-p8 <scratch>/freeze-baseline/build-copy/svg/p8-ejercicios.svg \
  --edition-p8 ../production/2026-w51/2026-w51-es-pt/svg/p8-ejercicios.svg --total 150
./venv/bin/python occlusion_audit.py ../production/2026-w51/2026-w51-es-pt/svg
./venv/bin/python boxtitle_check.py ../production/2026-w51/2026-w51-es-pt/
./venv/bin/python spill_sweep.py ../production/2026-w51/2026-w51-es-pt/
./venv/bin/python <scratch>/keycheck_es_pt.py   # REG vs printed P8 keys + quotes census
pdftotext La-Lucerna-VOL8-es-pt.pdf print.txt
pdftotext La-Lucerna-VOL8-es-pt-web.pdf web.txt   # must be byte-identical
```

Render lock: `mkdir tools/render.lock.d` atomic claim, `owner.txt` with
agent id + PID + start time, release only if owner.txt names my PID
(rm owner.txt + rmdir); never remove another holder's lock; check free
memory before rendering, do not start below 500 MB available; 5 s tight
poll in foreground when contended.

## Measurements (final build 11, 2026-12-08 — supersedes build 10 above)

Build 11 fixes independent-proofread round-5 issues 1–2 (see FIX-LOG.md,
build 11): the two reframe items build 10 deliberately left unchanged.
Exactly two changes in `content56.py` only (Q69 answer note, Q78 stem);
core-es untouched. All keys preserved by design (Q69 C, Q78 "esperando").

- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE; TOTAL 150; MODELO 99
  words. Flow ends identical to build 10: P5-main col 1/2 y=1358
  (bottom 1560); P5 col3 ends 1462.28; P5-ex 2406/2580; P8-keys ended
  y=2562 (flow cursor; MEASURED last baseline 2555.36, 40.6 px clear
  of the footer rule at 2596 — see below).
- Build is deterministic: dump_reg11 rebuild SVGs byte-identical to the
  edition SVGs (8/8); registry diff vs build 10 is exactly one entry
  (Q69 note, quinta-feira → quarta-feira); Q78's stem is not in the
  registry (key "esperando", gloss "esperar → esperando" unchanged).
- SVG sha256 (final build 11): p1 3b845b1214f1c902 (= build 10),
  p2 d3ff71be986416a6 (= build 10), p3 812ca874910dcb16 (= build 10),
  p4 9e6c205ef33410ca (= build 10),
  p5 f62d30ddd26636635e661272a8e9a029d6feb98a5497ae6acc9fc23258132684
  (CHANGED — Q78 stem: "Todos están" → "Todos estaban"),
  p6 51a5219d754f3a0e (= build 10),
  p7 0bb604718f53d45a2b87c13f6d69c2fab962ffbc3ebb4c70b55249402bb3aaaa
  (= build 10),
  p8 3521568d9057da98a51382e25f9b046cd37d4a9d1990ef9207cc8fdb21e685b1
  (CHANGED — exactly one line: the Q69 answer note now reads
  "69. C — O capítulo final é na quarta-feira, 31 de dezembro, também
  nos cinemas dos EUA"; the Q69 note is registry-generated).
- freeze.py baseline (core self-reproduction): 8/8 SVGs byte-identical;
  core integrity intact (shipped core SVGs unchanged by this build).
- freeze.py diff (core SVG vs edition SVG), canonical form, rc=0:
  added CJK chars 6, all U+3000 full-width spaces (SOP §1.1 separators,
  no CJK text). Added Latin strings 470 (p1 39, p2 49, p3 33, p4 37,
  p5 68, p6 17, p7 52, p8 175) — identical to build 10 on every page
  except p5 (67 → 68, +1: reflow fragment of the Q78 stem).
  String-set diff vs the saved build-10 freeze JSON: exactly the two
  items (p5 added "Todos estaban ___ el capítulo final. (esperar)",
  removed the "están" stem; p8 added the "quarta-feira" Q69 note first
  line, removed the "quinta-feira" one). No Spanish target text lost.
  (The `--strict-cjk` run exits 1 on the same 6 adjudicated U+3000;
  recorded, not a gate.)
- p8.py extract: noted set 150/150 (parse: lines). Compare vs core:
  CLEAN, missing=[], extra_count=0, uncertain=[], keydiff=[137, 138]
  (the two ES→PT translation exercises; keys are Portuguese sentences
  by design — same as W50 es-pt).
- occlusion_audit.py: selftest OK (all 6 planted classes fired), 0 flags.
- boxtitle_check.py: 31 titles, 288 body lines (as build 10),
  0 DEFECT, 1 OBSERVE, 0 marginal. The OBSERVE is P2
  `LA NAVIDAD EN LAS CALLES　Os mercados de Natal` (over +215 px right
  vs core +112 px): crop-verified in build 10, the title overhangs its
  tinted box into the empty gutter, hits nothing, is not clipped —
  inherited layout pattern, not a defect.
- spill_sweep.py: 30 boxes, 78 candidates, 0 SPILL, 78 OBSERVE.
- keycheck (`keycheck_es_pt.py`, REG vs printed P8 keys + quotes
  census): REG total 150; printed answers 150; KEY DIFFS 0; quotes
  8/8 (each golden sentence once in P1–P6 body and once on P7).
  Three-way check (`three_way_check.py`): (a) registry vs core
  147/150, diff [137, 138, 150] — all by design; (b) registry vs
  printed PDF keys 150/150; (c) key-in-article (Completar frases
  first word) 32 checked, 0 missing.
- style_check.py: rc=0; 8 pages; min fonts P1 11.62 / P2 12.75 /
  P3 11.62 / P4 12.75 / P5 11.62 / P6 12.75 / P7 11.62 / P8 10.12 pt
  (identical to core and to build 10; log byte-identical to build 10
  modulo fitz warnings); paper #fbfaf6 present; VOL.4/5 count 0; CJK
  chars in visible text 0; badges 138 (A2 42 / B1 71 / B2 25),
  mismatches 0; badge non-ASCII none. «Fills outside palette»
  11 colours, all inherited items identical to the core's list (moth
  SVG colours + #cac8ba + #f4efe0/#efe8d2).
- Edge scan (`pdf_edge_scan.py`): 8 pages, 0 TOUCH, 0 NEAR; P1 SVG
  byte-identical to build 10.
- P5 render check (rendered card viewed): Q78 "Todos estaban ___
  el capítulo final. (esperar)" on one line in section C, neighbours
  Q65/Q71 unaffected. P8 crop viewed: Q69 note "69. C — O capítulo
  final é na quarta-feira, 31 de dezembro, também nos cinemas dos
  EUA" across two lines; Q68 note unchanged ("68. B — O volume 2 de
  «Stranger Things» estreou a 25 de dezembro").
- P8 last baseline y=2555.36 (unchanged), 40.64 px clear of footer
  rule 2596; re-measured from the final print PDF spans: lowest
  non-footer word yMax → SVG y=2558.94 (descenders), footer words at
  SVG y=2628.5. D5 rect 434 still correct (bottom 2308, quiz rule
  2312, 4 px clear; last brief line `bajo la lluvia.` baseline
  y=2300.4).
- Print PDF (slimmed): 256,967 bytes (< 1 MB), 8 pages (1462.5 ×
  2025 pts),
  sha256 `7d557d3520c3a9c7082f8aa5767e232c5e4d878f5714940fc7c9ef4a37737d26`.
  Raw render was 1,559,106 bytes; jpeg_passthrough (3 swapped,
  0 skipped) → 300,279 B, then font_dedup (3 CJK families merged) →
  256,967 B; text layer byte-identical before/after slimming
  (50,550 B).
- Web PDF (slimmed): 276,203 bytes (< 7 MB), 8 pages,
  sha256 `b3ee4dd4ca2111013f6bf0d419539a182e9b26506507b51a32d6fe16912456be`,
  text layer 50,550 bytes. Slimmed with flate_to_jpeg only (no
  font_dedup on web): 412,877 → 276,203 B (3 swapped, 0 skipped).
- pdftotext print vs web: byte-identical, 50,550 bytes (raw); layout
  output also byte-identical (114,887 bytes). Web PDF has a text layer
  (50,550 text bytes). Print text diff vs build 10: exactly 2 changed
  lines (Q78 stem, Q69 note), nothing else.
- Text export `2026-w51-es-pt.text.md` 53,534 bytes, 1,383 lines,
  sha256 `439d1a2dbdf71e7798c8afe01f9b7c4845ace9ad81ca6d246a7bc5e2d2331a9c`
  (+1 byte vs build 10 — exactly the "están" → "estaban" byte; diff
  vs build 9 shows 9 changed lines = the five build-10 items + the
  two build-11 items, nothing else);
  0 Chinese ideographs (98 U+3000 furniture separators only). Registry
  cross-check vs core registry (page/level/key): keydiff [137, 138, 150]
  — 137/138 are the ES→PT translation items, 150 is the redação note,
  all by design.
- ABSTRACT.txt: 294 bytes,
  sha256 `096ad279347eb0d09ffaa5dae6d36d98f9f756b9abd1fbc87164b6ea6d12313f`
  (unchanged).
- Cards: 8 PNG 1950×2700, 6,860,554 B total. P5 Q78 crop + P8 Q69
  crop viewed (see above).
- Render lock: held at start by `cascade-zh-tw-nl-dec08` (pid 61286,
  alive); driver waited (5 s polls), claimed 11:33:20 UTC (pid 69166,
  long-lived driver shell; 1,734 MB available), released after render.
  No edition-local `checks.py` exists; the gates above are the ones
  actually run. No index.json touched, no commit, no publish.

## Measurements (final build 10, 2026-12-08 — supersedes build 9 above)

Build 10 fixes independent-proofread round-4 issue 1 (see FIX-LOG.md,
build 10): the P5 «Stranger Things» item dated the season-5 release to
December 2026; it aired in 2025 (Vol. 1 Nov 26, 2025; Vol. 2 Thu Dec 25,
2025; finale Wed Dec 31, 2025 — verified with `date -d`). Anniversary
reframe, exactly five changes in `content56.py` only (article para,
fact-box line, shb line 1, etvous + PT gloss, Q68 stem + PT key gloss);
core-es untouched. All keys preserved by design (Q68 B, Q69 C, Q76
"viendo", D V/F "Verdadero", Q120 B).

- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE; TOTAL 150; MODELO 99
  words. Flow ends: P5-main col 1/2 y=1358 (bottom 1560, was 1293 in
  build 9 — the longer para); P5 col3 ends 1462.28 (was 1431.75);
  P5-ex 2406/2580 (unchanged); all other flows identical to build 9;
  P8-keys ended y=2562 (flow cursor; MEASURED last baseline 2555.36,
  40.6 px clear of the footer rule at 2596 — see below).
- Build is deterministic: dump_reg rebuild SVGs byte-identical to the
  edition SVGs (8/8); keycheck in-process rebuild also left all hashes
  unchanged.
- SVG sha256 (final build 10): p1 3b845b1214f1c902 (= build 9),
  p2 d3ff71be986416a6 (= build 9), p3 812ca874910dcb16 (= build 9),
  p4 9e6c205ef33410ca (= build 9),
  p5 6b9d05ca04cf50f779a04105ee1ab4787ceb8504b15bf144ee2fc0c59886e036
  (CHANGED — the five fixes),
  p6 51a5219d754f3a0e (= build 9),
  p7 0bb604718f53d45a2b87c13f6d69c2fab962ffbc3ebb4c70b55249402bb3aaaa
  (= build 9),
  p8 a1b3076b5a57aefd52c1a034d79300c746069f4da9ebb4d9c0388489b1d442f9
  (CHANGED — exactly one line: the Q68 answer note now reads
  "68. B — O volume 2 de «Stranger Things» estreou a 25 de dezembro";
  the Q68 key gloss is part of fix item 5, and P8 answers are
  registry-generated).
- freeze.py baseline (core self-reproduction): 8/8 SVGs byte-identical;
  core integrity intact (shipped core SVGs unchanged by this build).
- freeze.py diff (core SVG vs edition SVG), canonical form, rc=0:
  added CJK chars 6, all U+3000 full-width spaces (SOP §1.1 separators,
  no CJK text). Added Latin strings 469 (p1 39, p2 49, p3 33, p4 37,
  p5 67, p6 17, p7 52, p8 175) — identical to build 9 on every page
  except p5 (49 → 67, +18: reflow fragments of the longer para, fact
  box, shb, etvous and Q68 stem). Removed-string sets vs the saved
  build-8 freeze JSON: p1–p4/p6 identical; p5 only the five items'
  fragments; p7 only the 3 build-8 golden-translation fixes; p8 only
  the 3 build-9 notes + the Q68 gloss. (No build-9 freeze-diff JSON was
  saved in the old scratch, so the string-level comparison is against
  the build-8 JSON plus the KIT build-9 per-page counts.) No Spanish
  target text lost. (The `--strict-cjk` run exits 1 on the same 6
  adjudicated U+3000; recorded, not a gate.)
- p8.py extract: noted set 150/150 (parse: lines). Compare vs core:
  CLEAN, missing=[], extra_count=0, uncertain=[], keydiff=[137, 138]
  (the two ES→PT translation exercises; keys are Portuguese sentences
  by design — same as W50 es-pt).
- occlusion_audit.py: selftest OK (all 6 planted classes fired), 0 flags.
- boxtitle_check.py: 31 titles, 288 body lines (build 9: 286 — the
  longer P5 para), 0 DEFECT, 1 OBSERVE, 0 marginal. The OBSERVE is P2
  `LA NAVIDAD EN LAS CALLES　Os mercados de Natal` (over +215 px right
  vs core +112 px): crop-verified, the title overhangs its tinted box
  into the empty gutter, hits nothing, is not clipped — inherited
  layout pattern, not a defect.
- spill_sweep.py: 30 boxes, 78 candidates, 0 SPILL, 78 OBSERVE.
- keycheck (`keycheck_es_pt.py`, REG vs printed P8 keys + quotes
  census): REG total 150; printed answers 150; KEY DIFFS 0; quotes
  8/8 (each golden sentence once in P1–P6 body and once on P7).
  Three-way check (`three_way_check.py`): (a) registry vs core
  147/150, diff [137, 138, 150] — all by design; (b) registry vs
  printed PDF keys 150/150; (c) key-in-article (Completar frases
  first word) 32 checked, 0 missing.
- style_check.py: rc=0; 8 pages; min fonts P1 11.62 / P2 12.75 /
  P3 11.62 / P4 12.75 / P5 11.62 / P6 12.75 / P7 11.62 / P8 10.12 pt
  (identical to core and to build 9); paper #fbfaf6 present; VOL.4/5
  count 0; CJK chars in visible text 0; badges 138 (A2 42 / B1 71 /
  B2 25), mismatches 0; badge non-ASCII none. «Fills outside palette»
  11 colours, all inherited items identical to the core's list (moth
  SVG colours + #cac8ba + #f4efe0/#efe8d2).
- D2 scan: P1 SVG byte-identical to build 9 and occlusion 0 flags (no
  LINEX) — the P1 word-of-week gloss is still one line, clear of the
  row-B rule.
- P5 render check (rendered card viewed): article para reflows cleanly
  across cols 1–2 and ends "¿qué pasó con Once y con Vecna?"; the
  fact-box Stranger entry wraps to 5 lines inside its box (build 9: 4
  lines — the box wraps entries by design, as do the sibling entries;
  box auto-sized, no spill); shb "viernes 25 vuelve «Stranger
  Things», un año después.", etvous "¿Vuelves a ver «Stranger
  Things» el 25…", PT gloss "outra vez no dia 25", Q68 "se estrenó
  el..." all as printed; P5-ex ends 2406/2580; footer clean. P8 crop:
  Q68 note "68. B — O volume 2 de «Stranger Things» estreou a 25 de
  dezembro" on one line; Q69 note unchanged.
- P8 last baseline y=2555.36 (unchanged), 40.64 px clear of footer
  rule 2596; re-measured from the final print PDF spans: lowest
  non-footer word yMax → SVG y=2558.94 (descenders), footer words at
  SVG y=2628.5. D5 rect 434 still correct (bottom 2308, quiz rule
  2312, 4 px clear; last brief line `bajo la lluvia.` baseline
  y=2300.4).
- Print PDF (slimmed): 256,960 bytes (< 1 MB), 8 pages (1462.5 ×
  2025 pts),
  sha256 `538b655a0cc1e0673bd4cd72830c23127ea6e3d85b9f07b741f02f29d1493410`.
  Raw render was 1,559,098 bytes; jpeg_passthrough (3 swapped,
  0 skipped) → 300,271 B, font_dedup (3 CJK families merged) →
  256,960 B; text layer byte-identical before/after slimming.
- Web PDF (slimmed): 276,197 bytes (< 7 MB), 8 pages,
  sha256 `5d4a6d82f08479cbd907a256de254fd56a37d25f16cbe0dd2cd3cb14d3dba576`,
  text layer 50,549 bytes. flate_to_jpeg only (no font_dedup on web):
  412,871 → 276,197 B (3 swapped, 0 skipped).
- pdftotext print vs web: byte-identical, 50,549 bytes (raw); layout
  output also byte-identical (114,914 bytes). Web PDF has a text layer
  (50,549 text bytes).
- text.md: 53,533 bytes, 1,383 lines,
  sha256 `933ed943137c33ecdcc7b1c3abcd68a6ec7de8f6a78bc64af4275d61d8c868f7`
  (+101 bytes vs build 9 — exactly the five fixes; diff vs build 9
  shows 7 changed lines, nothing else);
  0 Chinese ideographs (98 U+3000 furniture separators only). Registry
  cross-check vs core registry (page/level/key): keydiff [137, 138, 150]
  — 137/138 are the ES→PT translation items, 150 is the redação note,
  all by design.
- ABSTRACT.txt: 294 bytes,
  sha256 `096ad279347eb0d09ffaa5dae6d36d98f9f756b9abd1fbc87164b6ea6d12313f`
  (unchanged).
- Cards: 8 PNG 1950×2700, 6,860,279 B total. P5 card viewed; P8 Q68
  crop viewed (see above).
- Render lock: held at start by `es-ru-fix-note14-dec08` (pid 55689);
  waited, verified the holder pid gone and the lock dir released, then
  claimed 11:13:22 UTC (pid 56738, long-lived sleeper; 1,380 MB
  available), released after render + gates. No edition-local
  `checks.py` exists; the gates above are the ones actually run. No
  index.json touched, no commit, no publish.

## Measurements (final build 9, 2026-12-08 — supersedes build 8 below)

Build 9 fixes independent-proofread round-3 issues 1–3 (see FIX-LOG.md,
build 9). Only the three P8 answer notes changed (`content12.py:264`,
`content34.py:106`, `content8.py:65`); p1–p7 SVGs are byte-identical to
build 8, p8 differs in exactly the 3 fixed lines. Round-2 P7 fixes
untouched and still present.

- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE; TOTAL 150; MODELO 99
  words. Flow ends identical to build 8; P7 col3 ends 1963.89 (= core);
  P8-keys ended y=2562 (flow cursor; MEASURED last baseline 2555.36,
  40.6 px clear of the footer rule at 2596 — see Spec; re-measured from
  the final print PDF spans: lowest non-footer word yMax → SVG
  y=2558.94, footer words at SVG y=2628.5).
- Build is deterministic: runcopy rebuild SVGs byte-identical to the
  edition SVGs (8/8).
- SVG sha256 (final build 9): p1 3b845b1214f1c902 (= build 8),
  p2 d3ff71be986416a6 (= build 8), p3 812ca874910dcb16 (= build 8),
  p4 9e6c205ef33410ca (= build 8), p5 86e49211fd9cd0b8 (= build 8),
  p6 51a5219d754f3a0e (= build 8),
  p7 0bb604718f53d45a2b87c13f6d69c2fab962ffbc3ebb4c70b55249402bb3aaaa
  (= build 8),
  p8 60a3a2fd031b227b0857d9f9d610cf79cd74640e97c65009fbc4c6cf984a83aa.
- freeze.py baseline (core self-reproduction): 8/8 SVGs byte-identical;
  core integrity intact (shipped core SVGs unchanged by this build).
- freeze.py diff (core SVG vs edition SVG), canonical form, rc=0:
  added CJK chars 6, all U+3000 full-width spaces (SOP §1.1 separators,
  no CJK text). Added Latin strings 451 (p1 39, p2 49, p3 33, p4 37,
  p5 49, p6 17, p7 52, p8 175) — identical to build 8. Removed strings
  adjudicated as build 8. No Spanish target text lost. (The
  `--strict-cjk` run exits 1 on the same 6 adjudicated U+3000;
  recorded, not a gate.)
- p8.py extract: noted set 150/150 (parse: lines). Compare vs core:
  CLEAN, missing=[], extra_count=0, uncertain=[], keydiff=[137, 138]
  (the two ES→PT translation exercises; keys are Portuguese sentences
  by design — same as W50 es-pt).
- occlusion_audit.py: selftest OK (all 6 planted classes fired), 0 flags.
- boxtitle_check.py: 31 titles, 286 body lines, 0 DEFECT, 1 OBSERVE,
  0 marginal. The OBSERVE is P2 `LA NAVIDAD EN LAS CALLES　Os mercados
  de Natal` (over +215 px right vs core +112 px): crop-verified, the
  title overhangs its tinted box into the empty gutter, hits nothing,
  is not clipped — inherited layout pattern, not a defect.
- spill_sweep.py: 30 boxes, 78 candidates, 0 SPILL, 78 OBSERVE.
- keycheck (`keycheck_es_pt.py`, REG vs printed P8 keys + quotes
  census): REG total 150; printed answers 150; KEY DIFFS 0; quotes
  8/8 (each golden sentence once in P1–P6 body and once on P7).
  Three-way check (`three_way_check.py`): (a) registry vs core
  147/150, diff [137, 138, 150] — all by design; (b) registry vs
  printed PDF keys 150/150; (c) key-in-article (Completar frases
  first word) 32 checked, 0 missing.
- style_check.py: 8 pages; min fonts P1 11.62 / P2 12.75 / P3 11.62 /
  P4 12.75 / P5 11.62 / P6 12.75 / P7 11.62 / P8 10.12 pt (identical
  to core); paper #fbfaf6 present; VOL.4/5 count 0; CJK chars in
  visible text 0; badges 138 (A2 42 / B1 71 / B2 25), mismatches 0;
  badge non-ASCII none. «Fills outside palette» 11 colours, all
  inherited items identical to the core's list (moth SVG colours +
  #cac8ba + #f4efe0/#efe8d2).
- The three fixed P8 notes (measured from the SVG + viewed on the
  rendered card): Q14 `14. 7 — A Navideña da Plaza de España abre até
  7 de janeiro` 1 line at y=1791.56; Q45 `45. Granada será Capital
  Europea de la Cultura en 2031. — sujeito + verbo + predicativo +
  tempo` 2 lines at y=1564.78 / 1580.44 (same baselines as build 8);
  Q135 `135. El sábado es la gala de los Forqué. — tempo + verbo +
  sujeito` 1 line at y=2085.58 (same baseline as build 8). The old
  strings (`A Navideña da Plaza Mayor`, `objeto`) occur 0× in SVG,
  text.md, print and web text layers; the new strings occur 1× each
  in all four.
- Print PDF (slimmed): 256,889 bytes (< 1 MB), 8 pages (1462.5 ×
  2025 pts),
  sha256 `8d5bd422bde648cd6069386c688190366254658b57d80a349dd65879d21c28cf`.
  Raw render was 1,559,027 bytes; jpeg_passthrough (3 swapped,
  0 skipped) → 300,200 B, font_dedup (3 CJK families merged) →
  256,889 B; text layer byte-identical before/after slimming.
- Web PDF (slimmed): 276,119 bytes (< 7 MB), 8 pages,
  sha256 `a9999e6498215cf4fe81d27bffb459e6fc8333ce739188d3584e26441ebf6850`,
  text layer 50,449 bytes. flate_to_jpeg only (no font_dedup on web):
  412,793 → 276,119 B (3 swapped, 0 skipped).
- pdftotext print vs web: byte-identical, 50,449 bytes (raw); layout
  output also byte-identical (114,651 bytes). Web PDF has a text layer
  (50,449 text bytes).
- text.md: 53,432 bytes, 1,383 lines,
  sha256 `b66d35e931dbed0bb5d6bee2cb5a59650437d0f679ac251fcea69d49e5c59715`
  (+9 bytes vs build 8 — exactly the three fixes);
  0 Chinese ideographs (98 U+3000 furniture separators only). Registry
  cross-check vs core registry (page/level/key): keydiff [137, 138, 150]
  — 137/138 are the ES→PT translation items, 150 is the redação note,
  all by design.
- ABSTRACT.txt: 294 bytes,
  sha256 `096ad279347eb0d09ffaa5dae6d36d98f9f756b9abd1fbc87164b6ea6d12313f`
  (unchanged).
- Cards: 8 PNG 1950×2700, 6,847,132 B total. P8 card viewed + crops
  (Q14, Q45, Q135, P8 bottom): all three fixes present as printed,
  no overflow, overlap, or footer intrusion.
  D5 rect 434 still correct (bottom 2308, quiz rule 2312, 4 px clear;
  last brief line `bajo la lluvia.` baseline y=2300.4).

## Measurements (build 8, 2026-12-08 — SUPERSEDED by build 9 above)

Build 8 fixes round-2 issues 1–3 (see FIX-LOG.md, builds 7–8). Only
`content7.py` P7 golden translations + per-line sizes changed; p1–p6/p8
SVGs are byte-identical to build 6. Build 7 (same strings at 19.5/18.5 pt)
is superseded: its two longest lines wrapped at the true column width
873 (see FIX-LOG root cause), failing occlusion with 2 TEXTX flags.
Build 8 re-rendered with San Ildefonso at 19.0 pt and Jornada 17 at
18.0 pt; all gates green.

- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE; TOTAL 150; MODELO 99
  words. Flow ends identical to build 6; P7 col3 ends 1963.89 (= core);
  P8-keys ended y=2562 (flow cursor; MEASURED last baseline 2555.36,
  40.6 px clear of the footer rule at 2596 — see Spec).
- Build is deterministic: runcopy rebuild SVGs byte-identical to the
  edition SVGs (8/8), including after the bslib4 `# 1885` → `# 1862`
  comment correction (comment only, zero output change, re-verified).
- SVG sha256 (final build 8): p1 3b845b1214f1c902 (= build 6),
  p2 d3ff71be986416a6 (= build 6), p3 812ca874910dcb16 (= build 6),
  p4 9e6c205ef33410ca (= build 6), p5 86e49211fd9cd0b8 (= build 6),
  p6 51a5219d754f3a0e (= build 6),
  p7 0bb604718f53d45a2b87c13f6d69c2fab962ffbc3ebb4c70b55249402bb3aaaa,
  p8 b531927d6fb6d7f5 (= build 6).
- freeze.py baseline (core self-reproduction): 8/8 SVGs byte-identical;
  core integrity intact (shipped core SVGs unchanged by this build).
- freeze.py diff (core SVG vs edition SVG), canonical form, rc=0:
  added CJK chars 6, all U+3000 full-width spaces (SOP §1.1 separators,
  no CJK text). Added Latin strings 451 (p1 39, p2 49, p3 33, p4 37,
  p5 49, p6 17, p7 52, p8 175) — p7 +63 strings vs core (was +61 in
  build 6; the restored words add strings). Removed strings adjudicated
  fresh: TOTAL removed 1,116, same flagged set as build 6, all resolved
  (`40`→`400.000`, `12.5`→`125.000`, `28.7`→`2.870`, `9800`→`98`,
  `1807`→`1.807`, `–1`→"6 de janeiro", `12`/`11`→month names,
  `AI`→`IA`, footer tagline `LUCERNA SPANISH WEEKLY` correctly replaced
  per `tables.json`). No Spanish target text lost. (The `--strict-cjk`
  run exits 1 on the same 6 adjudicated U+3000; recorded, not a gate.)
- p8.py extract: noted set 150/150 (parse: lines). Compare vs core:
  CLEAN, missing=[], extra_count=0, uncertain=[], keydiff=[137, 138]
  (the two ES→PT translation exercises; keys are Portuguese sentences
  by design — same as W50 es-pt).
- occlusion_audit.py: selftest OK (all 6 planted classes fired), 0 flags.
- boxtitle_check.py: 31 titles, 286 body lines, 0 DEFECT, 1 OBSERVE,
  0 marginal. The OBSERVE is P2 `LA NAVIDAD EN LAS CALLES　Os mercados
  de Natal` (over +215 px right vs core +112 px): crop-verified, the
  title overhangs its tinted box into the empty gutter, hits nothing,
  is not clipped — inherited layout pattern, not a defect.
- spill_sweep.py: 30 boxes, 78 candidates, 0 SPILL, 78 OBSERVE.
- keycheck (`keycheck_es_pt.py`, REG vs printed P8 keys + quotes
  census): REG total 150; printed answers 150; KEY DIFFS 0; quotes
  8/8 (each golden sentence once in P1–P6 body and once on P7).
  Three-way check (`three_way_check.py`): (a) registry vs core
  147/150, diff [137, 138, 150] — all by design; (b) registry vs
  printed PDF keys 150/150; (c) key-in-article (Completar frases
  first word) 32 checked, 0 missing.
- style_check.py: 8 pages; min fonts P1 11.62 / P2 12.75 / P3 11.62 /
  P4 12.75 / P5 11.62 / P6 12.75 / P7 11.62 / P8 10.12 pt (identical
  to core); paper #fbfaf6 present; VOL.4/5 count 0; CJK chars in
  visible text 0; badges 138 (A2 42 / B1 71 / B2 25), mismatches 0;
  badge non-ASCII none. «Fills outside palette» 11 colours, all
  inherited items identical to the core's list (moth SVG colours +
  #cac8ba + #f4efe0/#efe8d2).
- P7 golden translations (measured from the SVG + viewed on the card):
  8/8 single `<text>` lines with `(Página N)` tail; the three fixed
  lines at y=2252.23 (San Ildefonso, 19.0 pt), y=2252.23 (Jornada 17,
  18.0 pt), y=2360.23 (Benidorm Fest, 19.5 pt). The three build-6
  strings occur 0× in SVG, text.md, print and web text layers; the
  three new strings occur 1× each in all four.
- Print PDF: 1,559,020 bytes, 8 pages (1462.5 × 2025 pts),
  sha256 `79d01c178d2074669a7b4936c731d80a903531fec7b98682aef15e235e451aff`.
- Web PDF: 412,789 bytes (< 7 MB), 8 pages,
  sha256 `8afb46566ae2a878a57cc81806b11fb8ed563170859e702e1bd94dc7d6e47e24`,
  text layer 50,440 bytes.
- pdftotext print vs web: byte-identical, 50,440 bytes (raw); layout
  output also byte-identical (114,651 bytes). Web PDF has a text layer
  (50,440 text bytes).
- text.md: 53,423 bytes, 1,383 lines,
  sha256 `578ba79018e5dd287f59b7b99115afd3e566dc0111b90420edfa229e0b37152d`
  (same hash as build 7 — text content identical; only P7 font sizes
  changed between 7 and 8);
  0 Chinese ideographs (98 U+3000 furniture separators only). Registry
  cross-check vs core registry (page/level/key): keydiff [137, 138, 150]
  — 137/138 are the ES→PT translation items, 150 is the redação note,
  all by design.
- ABSTRACT.txt: 294 bytes,
  sha256 `096ad279347eb0d09ffaa5dae6d36d98f9f756b9abd1fbc87164b6ea6d12313f`
  (unchanged).
- Cards: 8 PNG 1950×2700, 6,846,493 B total. All 8 viewed + crops
  (P7 quotes band, P1 BREVES, P1 D2 junction, P2 title overhang,
  P7 col-3, P8 bottom): no overflow, overlap, or footer intrusion.
  D5 rect 434 still correct (bottom 2308, quiz rule 2312, 4 px clear;
  last brief line `bajo la lluvia.` baseline y=2300.4).

## Measurements (build 6, 2026-12-08 — SUPERSEDED by build 8 above)

- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE; TOTAL 150; MODELO 99
  words. Flow ends: P1-headline 1770/1828; P1-citas 2262/2300;
  P1-quiz 2491/2560; P2-feature 1290/1540; P2 col3 ends 1101.83;
  P2-ex 2492/2580; P3-main 1522/1560; P3 col3 ends 1528.25;
  P3-ex 2465/2580; P4-main 998/1080; P4 col3 ends 1134.0;
  P4-ex 2130/2580; P5-main 1293/1560; P5 col3 ends 1431.75;
  P5-ex 2406/2580; P6-main 961/1540; P6 col3 ends 1416.45;
  P6-ex 2458/2580; P7-a2 1187/1560; P7-b1 1220/1560; P7-b2 1410/1560;
  P7 col3 ends 1963.89 (= core, after the geometry fixes);
  P8-ex 1054/1252; P8 image bottom approx 1267.75;
  P8-keys ended y=2562 (flow cursor; MEASURED last baseline 2555.36,
  40.6 px clear of the footer rule at 2596 — see Spec).
- Build is deterministic: build4 == build5 SVG hashes; a dump_reg
  rebuild changes no SVG hash. Only P1/P8 hashes changed between
  build5 and build6 (the 40万 numeral fix).
- SVG sha256 (first 16 chars, final build): p1 3b845b1214f1c902,
  p2 d3ff71be986416a6, p3 812ca874910dcb16, p4 9e6c205ef33410ca,
  p5 86e49211fd9cd0b8, p6 51a5219d754f3a0e, p7 6a1d0f2d3df9de8f,
  p8 b531927d6fb6d7f5.
- freeze.py baseline (core self-reproduction): 8/8 SVGs byte-identical;
  core integrity intact (shipped core SVGs unchanged by this build).
- freeze.py diff (core SVG vs edition SVG): rc=0. Added CJK chars: 6,
  all U+3000 full-width spaces (SOP §1.1 separators, no CJK text).
  Added Latin strings 451 (all Portuguese explanation layer; W50 es-pt
  had 457 in its first diff). Removed strings adjudicated: every
  removed Latin string is a re-split fragment whose words all survive
  in the edition, except `LUCERNA SPANISH WEEKLY` — the core footer's
  English tagline, correctly replaced by the Portuguese footer per
  `tables.json`. No Spanish target text lost.
- p8.py extract: noted set 150/150 (parse: lines). Compare vs core:
  CLEAN, missing=[], extra_count=0, uncertain=[], keydiff=[137, 138]
  (the two ES→PT translation exercises; keys are Portuguese sentences
  by design — same as W50 es-pt).
- occlusion_audit.py: selftest OK (all 6 planted classes fired), 0 flags.
- boxtitle_check.py: 31 titles, 286 body lines, 0 DEFECT, 1 OBSERVE,
  0 marginal. The OBSERVE is P2 `LA NAVIDAD EN LAS CALLES　Os mercados
  de Natal` (over +215 px right vs core +112 px): crop-verified, the
  title overhangs its tinted box into the empty gutter, hits nothing,
  is not clipped — inherited layout pattern, not a defect.
- spill_sweep.py: 30 boxes, 78 candidates, 0 SPILL, 78 OBSERVE.
- keycheck (`keycheck_es_pt.py`, REG vs printed P8 keys + quotes
  census): REG total 150; printed answers 150; KEY DIFFS 0; quotes
  8/8 (each golden sentence once in P1–P6 body and once on P7).
  Three-way check (`three_way_check.py`): (a) registry vs core
  147/150, diff [137, 138, 150] — all by design; (b) registry vs
  printed PDF keys 150/150; (c) key-in-article (Completar frases
  first word) 32 checked, 0 missing.
- style_check.py: 8 pages; min fonts P1 11.62 / P2 12.75 / P3 11.62 /
  P4 12.75 / P5 11.62 / P6 12.75 / P7 11.62 / P8 10.12 pt (identical
  to core); paper #fbfaf6 present; VOL.4/5 count 0; CJK chars in
  visible text 0; badges 138 (A2 42 / B1 71 / B2 25), mismatches 0;
  badge non-ASCII none. «Fills outside palette» 11 colours, all
  inherited items identical to the core's list (moth SVG colours +
  #cac8ba + #f4efe0/#efe8d2).
- Print PDF: 1,558,808 bytes, 8 pages (1462.5 × 2025 pts),
  sha256 `950b23a25e8cf0e8181d0cb96414f2659a8fa698704e63e209268ff95fb1318e`.
- Web PDF: 412,572 bytes (< 7 MB), 8 pages,
  sha256 `c851e9177b19a8284c89224af1c5987cf0c8840a93426e29acfdc5b7c31e2915`,
  text layer 50,430 bytes.
- pdftotext print vs web: byte-identical, 50,430 bytes (raw); layout
  output also byte-identical (114,734 bytes). Web PDF has a text layer
  (50,430 text bytes).
- text.md: 53,413 bytes, 1,383 lines,
  sha256 `5a191836d6f7f34adefca3c96684018ffb2da6849abcd1c1004e0c3e388e95b2`;
  0 Chinese ideographs (98 U+3000 furniture separators only). Registry
  cross-check vs core registry (page/level/key): keydiff [137, 138, 150]
  — 137/138 are the ES→PT translation items, 150 is the redação note,
  all by design.
- ABSTRACT.txt: 294 bytes,
  sha256 `096ad279347eb0d09ffaa5dae6d36d98f9f756b9abd1fbc87164b6ea6d12313f`.
- Cards: 8 PNG 1950×2700, 6,842,646 B total.

## Self-check record (builder, SOP §8)

See `proofread-round1.md` (2026-12-08, builder's round 1): 5 findings,
all fixed and re-gated green — D1 40万 numeral mistranslation (40.000 →
400.000, P1 word bank + P8 key 3); D2 P1 gloss striking the row-B rule;
D3 P7 golden translations wrapping into the next row; D4 P7 col-3 boxes
pushing the next-week band into the footer; D5 P1 BREVES box spill
(core-inherited, fixed by extending the rect 416 → 434). Adjudicated
with no change: P2 title overhang (OBSERVE), freeze-diff tagline
replacement, P8-keys 2 px cursor overage (measured baseline clear),
p8 keydiff [137, 138]. All 150 P8 keys checked against the articles;
dates/weekdays re-checked with `date -d` (Europe/Lisbon); TO-FILL 19,
all verbatim/boxed.

## Final files (build 8)

- `production/2026-w51/2026-w51-es-pt/La-Lucerna-VOL8-es-pt.pdf` —
  print PDF, 1,559,020 bytes, 8 pages, SHA-256
  `79d01c178d2074669a7b4936c731d80a903531fec7b98682aef15e235e451aff`
- `production/2026-w51/2026-w51-es-pt/La-Lucerna-VOL8-es-pt-web.pdf` —
  web PDF, 412,789 bytes, text layer 50,440 bytes, SHA-256
  `8afb46566ae2a878a57cc81806b11fb8ed563170859e702e1bd94dc7d6e47e24`
- `production/2026-w51/2026-w51-es-pt/svg/` — 8 pages SVG (freeze 8/8
  byte-identical vs core baseline reproduction)
- `production/2026-w51/2026-w51-es-pt/2026-w51-es-pt.text.md` — text
  export, 53,423 bytes, 1,383 lines
- `production/2026-w51/2026-w51-es-pt/FIX-LOG.md` — fan-out fix record
  (geometry fixes + 40万 numeral fix)
- `production/2026-w51/2026-w51-es-pt/ABSTRACT.txt` — «La Lucerna,
  semanário em espanhol para leitores portugueses: o sorteio de El Gordo
  a 22 de dezembro, o Natal nas ruas, os Goya e os Forqué, a Liga e a
  Taça, o Benidorm Fest e a investidura, com 150 exercícios de A2 a B2
  e todas as respostas — pratica espanhol com as notícias da semana.»
- `production/2026-w51/2026-w51-es-pt/WEEKLY-KIT.md` — this file
- `production/2026-w51/2026-w51-es-pt/proofread-round1.md` — builder's
  round-1 report
- `production/2026-w51/2026-w51-es-pt/content12.py`, `content34.py`,
  `content56.py`, `content7.py`, `content8.py`, `bslib4.py`,
  `svglib.py`, `run.py`, `render.py`, `dump_reg.py` — build code
- `production/2026-w51/2026-w51-es-pt/cards/` — 8 render cards
  (p1–p8 PNG, final render)
- `production/2026-w51/2026-w51-es-pt/assets/` — teatro_real1890.jpg,
  teatro_real1853.jpg (unused), book_hours.jpg, swan_pen.jpg,
  lucerna-moth.svg

## Scratch

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-es-pt-dec08/`
(map.json, make_map.py, apply_map.py, extract_inventory.py,
inventory.json/txt, w50-diff.txt, freeze-baseline/, freeze-diff*.json/log,
p8-extract*.json/log, p8-compare*.json/log, occlusion*.json/log,
boxtitle*.log, spill*.log, build*.log, dump-reg*.log, render_driver.sh,
render.log, export_text_fanout_pt.py, keycheck_es_pt.py, all-text.txt,
qc/*.png, svg-hashes-*.txt, registry.json, reg_keycheck.json).

Build-11 scratch (round-5 fix, this build):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-es-pt-stranger2-dec08/`
(build11-run.log, dump_reg11.py, dump-reg-build11*.log,
registry-build11.json, export-build11.log, render_driver11.sh,
render-build11.log, slim-*-build11.log, print/web-build11-*.txt,
freeze-baseline/, freeze-diff-build11*.json/log, p8-*-build11.log,
occlusion/boxtitle/spill/style/edge/keycheck/three-way-build11.log,
p8-baseline-build11.log, shas-build11.txt, svg-hashes-*.txt,
content56.py.build10.bak, qc-q78-p5.png, qc-q69-p8.png).

Nothing committed or pushed. No other core/edition directory touched.
