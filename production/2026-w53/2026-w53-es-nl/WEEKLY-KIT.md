# WEEKLY KIT — La Lucerna, Spaans weekblad VOL.10 (2026-W53, 28 december 2026 – 3 januari 2027)

Fan-out edition (target=es, reader=nl). 8 pages, 150 exercises, A2–B2.
Spanish core frozen from core-es (FINAL, independent proofread round 6,
zero findings); only the explanation layer is Dutch (glosses, box
titles, furniture, instructions, answer notes, chart glosses).
TO-FILL slots are verbatim from the core (11 spots, same order).
No insert, no commit, no push; weekly-direct untouched.
Builder self-proof: proofread-round1.md (not self-certified FINAL).

## Spec

- Masthead La Lucerna (Spanish article), VOL.10, week of
  28 December 2026 – 3 January 2027. Furniture from
  `tools/tables.py furniture nl --target es --week 2026-w53`:
  pairing badge on the masthead "TEKSTEN IN HET SPAANS　UITLEG IN
  HET NEDERLANDS — DE EDITIE VOOR NEDERLANDSTALIGE LEZERS";
  footer "La Lucerna　SPAANS WEEKBLAD VOL.10　TEKSTEN IN HET
  SPAANS　UITLEG IN HET NEDERLANDS"; page line "Pagina N van 8";
  gloss prefix "Uitleg — ".
- Exercises 150, numbering 1–150 continuous; by page
  10/18/18/18/18/18/12/38; by level A2 43 / B1 79 / B2 28; by type
  Maak de zin af 51, Meerkeuze 52, Woorden koppelen 12,
  Herschrijven 9, Juist of onjuist 4, Gatentekst (meerkeuze) 13,
  Zinnen bouwen 4, Vertalen 4, Schrijven 1.
- P8 model text 83 words. P8 answers minimum font 10.12 pt
  (13.5 px × 0.75; SOP §1.1 floor 9.75 pt). Lowest P8 answer
  baseline measured in the SVG: entry 114 at y=2551.30 px,
  footer rule y=2596, clearance 44.70 px.
- Contents identical to the core: P1 twelve grapes, Puerta del
  Sol, preuvas, two midnight plazas; P2 Inocentes, Aledo grapes,
  family calendar, El Niño, DGT; P3 Puerta Santa / Xacobeo 2027,
  TV campanadas, New Year cinema; P4 San Silvestre Vallecana
  (popular 40.000 + internacional 2.000, hasta 42.000) and
  LaLiga matchday 18 derbies; P5 chat inocentadas, rebajas,
  propósitos; P6 numbers changing 1 January (SMI 1.286,
  pensiones +3,5 %, jubilación 67, transporte, IPC) with two
  charts; P7 future simple / campanada, brindar, me gustaría /
  cuando + subjunctive, word of the week campanada, editor
  example letter + Dutch disclosure, 8 sentences quoted from
  this issue, VOL.11 preview; P8 assessment + answers.
- Images unchanged from the core (licences as core KIT §5): P1
  Paret 1773 Puerta del Sol (PD), P3 Santiago Puerta Santa
  (August Dominus, CC0), P5 editorial microphone line drawing,
  P7 book of hours (PD), P8 swan pen (PD), moth. Captions are
  core Spanish, verbatim, and match the images (P3 door shown
  closed, caption says so).
- ABSTRACT.txt: Dutch, single line, 600 B, no ASCII double
  quote, names La Lucerna / VOL.10 / 28 december 2026 tot en met
  3 januari 2027 / topics / 150 exercises A2–B2 / Dutch
  explanations.
- Excerpt seed for the es family (recorded, not published by
  this builder; exercises=150): "El jueves 31 de diciembre,
  España come doce uvas a medianoche. Una uva por cada
  campanada, un deseo por cada mes."

## TO-FILL (11 spots, verbatim from the core, same order)

1. P1 campanadas audience (channels and share, data of 1–2 Jan).
2. P3 Puerta Santa opening ceremony as it happened (31 Dec
   11:30, cathedral source).
3. P3 New Year opening-weekend box office (1–3 Jan,
   distributor).
4. P4 San Silvestre results and LaLiga matchday 18 scores
   2–3 Jan (5 spots: article ×2, results boxes, schedule table,
   table note; organiser / LaLiga official).
5. P6 December IPC adelantado (2 spots: article, timeline;
   30 Dec 9:00 INE, labelled adelantado, final 14 Jan).

No results pre-written; fill in the content*.py slots, re-run
run.py + render.py (holding the render lock) + all gates, and
confirm TO-FILL residue 0.

## Target identity (fan-out proof)

- Core four SHA-256 re-verified, all matched the core KIT:
  text d4e937a0a0d109f972ad16dbed5f4562b83ccd6772f33c363b5b2b6a3cb8d58f
  (51,241 B); print
  27a784aaa089b18b1f5bc589abf5a64b8174de3803c0899ca9fa7722c671d361
  (2,087,228 B); web
  aef7041d6d0e9ff646b8a7f5885e02b9e8e43cdbfb518fb2dc1e8b08e5de13cd
  (675,636 B); ABSTRACT
  14518432373d90e7f7579b2b70b1462fc87e3d977d214b808955f297cd6361ac
  (270 B). Core verdict FINAL (proofread-round6-independent.md).
- freeze.py baseline on core: 8/8 SVG byte-identical, core SVGs
  unchanged by the run. freeze.py diff core vs edition: 451
  added Latin strings (Dutch explanation layer plus re-wrapped
  Spanish fragments); added CJK characters 8, all U+3000
  (furniture separator); no CJK ideographs in visible text
  (style_check: 0; the moth asset <title> metadata and two
  svglib.py code comments are core-inherited, not visible).
- Source-level check: every non-CJK (Spanish) string literal of
  the core build sources is present in the edition sources with
  at least the same multiplicity (2,201 literals, 779 distinct,
  0 missing) — Spanish core verbatim. The fullwidth parentheses
  in the Marta example letter are core Spanish, kept verbatim
  (same as es-de).
- p8.py extract 150/150; compare vs core CLEAN, missing=[],
  extra_count=0, uncertain=[], keydiff=[137, 138] (the two
  Spanish→Dutch translation keys only: 137 "Eén druif per
  klokslag.", 138 "Op donderdag opent de Heilige Deur.").
- Sentences of the week: each quoted sentence occurs twice in
  the exported text (body + P7), 8/8 (core-verbatim Spanish,
  Dutch gloss below each).
- Gloss headwords (campanada, cuartos, preuvas, brindar,
  inocentada, monigote, uva, pepita, atasco, Año Santo, Puerta
  Santa, peregrino, credencial, sello, oleada, dorsal,
  acreditar, derbi, jornada, propósito, rebajas, cuesta de
  enero, tique, salario mínimo, pensión, cotizar, jubilación,
  convalidar) all occur in the Spanish body text.
- Dates/weekdays re-checked with `date -d` (Europe/Madrid):
  2026-12-28 Mon, 12-30 Wed, 12-31 Thu; 2027-01-01 Fri,
  01-02 Sat, 01-03 Sun, 01-05 Tue, 01-06 Wed, 01-07 Thu,
  01-14 Thu, 07-25 Sun. Arithmetic re-checked: 1.286−1.221=65,
  65/1.221=5,3 %, 1.286×14=18.004, 1,29/0,045=28,67,
  40.000+2.000=42.000.

## Build / repro commands

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-es-nl
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py <scratch>/reg.tsv
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text.py . 2026-w53-es-nl 2026-w53-es-nl.text.md
# render: memory gate (available >= 500 MB) + atomic mkdir
# tools/render.lock.d with owner.txt, 1 s tight poll; release
# only own lock. render.py does cards PNG, print PDF,
# webpdf.py web PDF, then flate_to_jpeg q80 on both.
/home/hatch/workspace/weekly-git/tools/venv/bin/python -u <scratch>/render_driver.py
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w53/core-es --core-svg production/2026-w53/core-es/svg --out <scratch>/freeze
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w53/core-es/svg --edition-svg production/2026-w53/2026-w53-es-nl/svg --json <scratch>/freeze-diff.json
tools/venv/bin/python tools/occlusion_audit.py production/2026-w53/2026-w53-es-nl/svg --core production/2026-w53/core-es/svg --json <scratch>/occlusion.json
tools/venv/bin/python tools/boxtitle_check.py production/2026-w53/2026-w53-es-nl --json-dir <scratch>
tools/venv/bin/python tools/spill_sweep.py production/2026-w53/2026-w53-es-nl --json-dir <scratch>
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w53/2026-w53-es-nl/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w53/core-es/svg/p8-ejercicios.svg --edition-p8 production/2026-w53/2026-w53-es-nl/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/style_check.py production/2026-w53/2026-w53-es-nl/La-Lucerna-VOL10-es-nl.pdf production/2026-w53/2026-w53-es-nl/svg
tools/venv/bin/python tools/pdf_edge_scan.py production/2026-w53/2026-w53-es-nl
pdftotext La-Lucerna-VOL10-es-nl.pdf print.txt
pdftotext La-Lucerna-VOL10-es-nl-web.pdf web.txt   # byte-identical
```

Scratch (map.json 271 entries / 495 replacements, apply_map.py,
fix1–fix3 scripts, export_text.py, render_driver.py, gate
logs/JSON, reg.tsv, pdftotext extracts):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-es-nl/`

## Measurements

- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO
  WIDE; TOTAL 150; MODELO 83 words. Flow ends P1-headline
  1745/1828, P1-quiz 2491/2560, P2-feature 1519/1540, P2-ex
  2290/2580, P3-main 1500/1560, P3-ex 2200/2580, P4-main
  1073/1080, P4-ex 1983/2580, P5-main 1468/1560, P5-ex
  2199/2580, P6-main 1358/1540, P6-ex 2434/2580, P7 a2/b1/b2
  1352/1477/1509 (bottom 1850), P8-ex 899/1252, P8-keys
  2443/2560.
- occlusion_audit: selftest OK (6 planted classes), 0 flags,
  NEW vs core 0. boxtitle_check: 48 titles, 306 body lines,
  0 DEFECT, 0 OBSERVE, 0 marginal. spill_sweep: 38 boxes,
  150 candidates, 0 SPILL (150 OBSERVE).
- style_check rc=0: 8 pages, paper #fbfaf6, badges 141
  (A2 40 / B1 76 / B2 25) mismatch 0, CJK visible 0; font
  minima p1/p3/p5/p7 11.62 pt, p2/p4/p6 12.75 pt, p8 10.12 pt;
  palette outside colours are moth colours + inherited tints.
  pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web byte-identical, 53,227 bytes each.
  Fonts embedded+subset throughout (pdffonts emb/sub/uni yes):
  Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC
  subsets (U+3000 furniture separator only); web Lucerna*
  subsets. Print and web both 8 pages, 1462.5×2025 pt.
- 8 cards viewed full size (P1–P8, P2 re-viewed after fix):
  no overflow, overlap, footer intrusion or clipped Dutch;
  images + credits present and matching; badge and footers
  correct; charts match their values; no internal labels on
  the reader surface beyond the core TO-FILL slots.
- Print PDF La-Lucerna-VOL10-es-nl.pdf: 548,763 B, 8 pages,
  sha256 aaaf804d09c492ecd2192ec5f248845e7b8c0abbe614bd3a95d004a3e2e372f1
- Web PDF La-Lucerna-VOL10-es-nl-web.pdf: 301,017 B, 8 pages,
  sha256 35ebe5488c40bb69bfca5e6255151d426c5b46048e5b5a34214fb93df1d883f2
- text 2026-w53-es-nl.text.md: 52,238 B, sha256
  be8eb1165d6cbf97344934676e90052ad544e5b6aa4d4f5fdaeb90682bfdd212
- ABSTRACT.txt: 600 B, sha256
  589aa24af486d3f871ab77768df8e7b3249b33138b23aedf0cb051bb4f2f5db1
- Render lock: claimed at attempt 1 three times (available
  4,142 / 3,576 / 3,696 MB), render rc=0 each time, own lock
  released each time. No other holder's lock touched.

## Proofread record

Builder self-pass: proofread-round1.md. Fixes during build:
P2 gloss shortened to 3 lines (flow overflow), P1 side line
and P7 errors box title shortened (boxtitle DEFECTs), P2
bridge shortened (orphan line), P7 word box title shortened
(edge). Each fix re-rendered and all gates re-run green.
Not self-certified FINAL; a fresh full independent proofread
round is still required.

## Fix after proofread round 2 (2026-12-21)

Single coordinator-ruled fix, nothing else changed; Spanish
frozen layer untouched, Marta fullwidth parentheses kept.
content8.py:98 P8 section H ESCRIBE TÚ bridge:
«Schrijfopdracht (geen enige juiste oplossing);
voorbeeldtekst hieronder.» →
«Schrijfopdracht (niet één juist antwoord);
voorbeeldtekst hieronder.» (count-asserted replace, ==1).
Re-ran run.py (zero warnings, TOTAL 150), re-exported text,
re-rendered holding the render lock (claimed attempt 1,
3,668 MB available, own lock released), all gates re-run
green: freeze baseline 8/8, freeze diff added CJK 8 all
U+3000 / visible 0, p8 extract 150/150, compare CLEAN
keydiff [137, 138], occlusion 0, boxtitle 0 DEFECT,
spill 0, style rc=0, edge 0, pdftotext print/web
byte-identical 53,227 B each; 8 cards viewed full size,
new P8 bridge confirmed on the page. New four SHA in
Measurements above (ABSTRACT unchanged). Scratch:
hidden_files/w53/scratch-fix-es-nl/. No git, no insert,
no index.json change. Not self-certified FINAL; awaiting
a fresh independent proofread round.
