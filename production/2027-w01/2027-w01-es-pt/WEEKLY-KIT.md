# WEEKLY KIT — La Lucerna Spanish Weekly, VOL.11 (2027-W01, 4–10 Jan 2027)

Fan-out edition (target=es, reader=pt). 8 pages, 150 exercises, A2–B2.
Built 2026-12-28 by the W01 fanout-es-pt builder. No insert, no commit,
no push. Spanish core frozen from core-es (FINAL,
proofread-round3-independent, zero findings); only the explanation layer
is Portuguese (glosses, notes, furniture, answer notes, instructions).
TO-FILL slots verbatim from the core.

## Spec

- Masthead VOL.11, week of 4–10 January 2027. Pairing badge on the
  masthead: "TEXTOS EM ESPANHOL　EXPLICAÇÕES EM PORTUGUÊS — A EDIÇÃO PARA
  OS LEITORES PORTUGUESES"; footer "La Lucerna　SEMANÁRIO ESPANHOL
  VOL.11　TEXTOS EM ESPANHOL　EXPLICAÇÕES EM PORTUGUÊS", "Página n de 8"
  (tables.json pt furniture).
- Exercises 150; by page 10/18/18/18/18/18/12/38; by level A2 43 /
  B1 79 / B2 28; by type Completar frases 51, Múltipla escolha 52,
  Emparelhamento 12, Transformar frases 9, Verdadeiro ou falso 4,
  Completar o texto 13, Construir frases 4, Traduzir 4, Redação 1.
- P8 model text 83 words. P8 answers minimum font 10.12pt.
- Contents identical to the core: P1 Reyes parade Tue 5, 18:00 Madrid,
  district parades 3–5 Jan; P2 Reyes Day Wed 6, roscón, back to school
  7/8/11 Jan, sales custom Thu 7, El Niño preview; P3 Alcoy, oldest
  parade (1866 documented, 1885 continuous); P4 Copa del Rey round of
  16, 5–7 Jan, LaLiga matchday 19, 8–10 Jan; P5 letter to the Reyes,
  exchanges, sales, resolutions; P6 El Niño numbers and the
  previous-price rule with two practice charts; P7 ir a + infinitive /
  carroza, paje, roscón, me gustaría / aunque, para que, sin que +
  subjunctive, word of the week carroza, editor example letter +
  disclosure, 8 sentences quoted from this issue, VOL.12 preview;
  P8 assessment + all answers.
- Images: same licensed files as the core (P1 Velázquez 1619 PD,
  P3 Alcoy CC0 Zarateman, P5 editorial line drawing, P7/P8 PD);
  no new images added.

## TO-FILL (11 spots, verbatim from the core)

1. P1 parade attendance and weather (Tue 5 evening, municipal source).
2. P3 Alcoy parade atmosphere and attendance (Tue 5 evening).
3. P4 Copa round-of-16 results 5–7 Jan and LaLiga matchday 19 results
   8–10 Jan — six printed spots: article x2, Copa box, Liga box,
   results table row, table note.
4. P6 El Niño winning numbers (Wed 6, 12:00, official list) and
   confirmed sales dates / first-day sales (from Thu 7) — three spots:
   article x2, timeline.

## Target identity (fan-out proof)

- Core four SHA-256 re-verified before starting and after the build,
  all matched (see SYNC-LOG.md). freeze.py baseline: core 8/8 SVG
  byte-identical, core integrity intact.
- freeze.py diff core vs edition: 430 added Latin strings, all
  Portuguese explanation layer plus re-wrapped Spanish fragments; added
  CJK characters 8, all U+3000 (furniture separator). No CJK ideographs
  in visible text (style_check: 0).
- Registry vs core: level/page counts identical; key diffs only
  [137, 138] translation model answers Chinese -> Portuguese and [150]
  open-task key; stems 139/140 prompts Chinese -> Portuguese, Spanish
  keys unchanged.
- p8.py extract 150/150; compare vs core CLEAN, missing=[],
  extra_count=0, keydiff=[137, 138].
- Sentences of the week: each quoted sentence occurs in the body and
  on P7, 8/8 (the carta sentence also as the Q138 stem).

## Build / repro commands

```
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-es-pt
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py <scratch>/registry-edition.tsv
/home/hatch/workspace/weekly-git/tools/venv/bin/python checks.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text.py /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-es-pt 2027-w01-es-pt
# render: memory gate (available >= 500 MB) + atomic mkdir
# tools/render.lock.d with owner.txt; release only own lock.
# render.py does cards PNG, print PDF, webpdf.py web PDF, then
# flate_to_jpeg q80 on both PDFs in place.
sh <scratch>/render_driver.sh
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2027-w01/core-es --core-svg production/2027-w01/core-es/svg --out <scratch>/freeze-base
tools/venv/bin/python tools/freeze.py diff --core-svg production/2027-w01/core-es/svg --edition-svg production/2027-w01/2027-w01-es-pt/svg --json <scratch>/freeze-diff.json
tools/venv/bin/python tools/p8.py extract --p8 production/2027-w01/2027-w01-es-pt/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2027-w01/core-es/svg/p8-ejercicios.svg --edition-p8 production/2027-w01/2027-w01-es-pt/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2027-w01/2027-w01-es-pt/svg --core production/2027-w01/core-es/svg --json <scratch>/occlusion.json
tools/venv/bin/python tools/boxtitle_check.py production/2027-w01/2027-w01-es-pt --json-dir <scratch>
tools/venv/bin/python tools/spill_sweep.py production/2027-w01/2027-w01-es-pt --json-dir <scratch>
tools/venv/bin/python tools/style_check.py production/2027-w01/2027-w01-es-pt/La-Lucerna-VOL11-es-pt.pdf production/2027-w01/2027-w01-es-pt/svg
tools/venv/bin/python tools/pdf_edge_scan.py production/2027-w01/2027-w01-es-pt
pdftotext La-Lucerna-VOL11-es-pt.pdf print.txt
pdftotext La-Lucerna-VOL11-es-pt-web.pdf web.txt   # byte-identical
```
Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-es-pt/
(build_map.py, map.json 280 entries, apply_map.py, fix1.py, fix2.py,
export_text.py, render_driver.sh, registries, logs, gate JSON).
The text exporter was validated on the core first: it reproduces
2027-w01-es-es.text.md byte-identically (51,131 B).

## Measurements

- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE; TOTAL 150; MODELO 83.
  Flow ends P1-headline 1715/1828, P1-quiz 2491/2560, P2-feature
  1535/1540, P3-main 1537/1560, P4-main 1000/1080, P4-ex col 3
  y=1865, P5-main 1373/1560, P6-main 1358/1540, P6-ex 2434/2580,
  P7 a2/b1/b2 1388/1355/1477 (bottom 1850), P8-ex 970/1252,
  P8-keys 2411/2560.
- P8 lowest answer baseline measured in SVG: y=2550.38, footer rule
  y=2596, clearance 45.62px (same as core).
- occlusion_audit: selftest OK (6 planted classes), 0 flags, NEW vs
  core 0. boxtitle_check: 48 titles, 293 body lines, 0 DEFECT,
  0 marginal. spill_sweep: 38 boxes, 141 candidates, 0 SPILL.
- style_check rc=0: 8 pages, paper #fbfaf6, badges 141 mismatch 0,
  CJK visible 0; font minima p1/p3/p5/p7 11.62pt, p2/p4/p6 12.75pt,
  p8 10.12pt. pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web byte-identical, 52,641 bytes. Fonts:
  Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC subsets
  (U+3000/full-width punctuation only); web Lucerna* subsets.
- Print PDF La-Lucerna-VOL11-es-pt.pdf: 537,537 B (raw 2,168,487 ->
  flate_to_jpeg q80), sha256
  8489ffe91b387df54b24b0a2ff8cdb5d7d7ea6c4a9f090370491dc7707dbac62
- Web PDF La-Lucerna-VOL11-es-pt-web.pdf: 302,360 B (raw 708,915 ->
  flate_to_jpeg q80), sha256
  d0d20bf371a1615b6d088945c101dc8876c60268ac95222e1355608dac9df6d1
- text 2027-w01-es-pt.text.md: 51,647 B, sha256
  d41dfdcce755f59df5892ef8c0c1fe978c2260ab50b7a8940ce52bed4a08b18e
- ABSTRACT.txt: 281 B Portuguese single line, no ASCII double quotes,
  sha256 a3d326b54a6df9868db6653c819a6b488d35466df26cfeb950d58c090f7b3e12
- Edition SVG sha256: p1 60697025a8ea79bf176791f01f304772ed6b0b70b6123d4f08bff733216deefa;
  p2 dde086cc57d40c0551c78463cb99d8da094f823c463f8665930b46b49790a2fe;
  p3 2556d48caebd37a3957fd687c2271098a4d3485c8cb46d85cda5275452b2e616;
  p4 4729ec8483cfca856c37dcc3bea03cc7c02f949e1c774d01121714c053d9fbac;
  p5 a7fe373788ed20684728bc41df248ecf412970d8a745917bd1f417f02f0a7ef3;
  p6 58afc83fd40b29948d13b99060f899fe67fa7d5f57e9d3b150f707755f4b2711;
  p7 f3eb80b62599cafa84363b08235c2e3e048bca4f145c34dc1ec1d00614e43b1d;
  p8 f2fb0cb925fbea30378df376fa360a2a84aafaa6765e4eab3ff14b8b911f41d7.
- Render lock: claimed 2026-12-28T15:56:38Z (avail 1,411 MB), rc=0,
  own lock released. Fix re-render: claimed 2026-12-28T16:43:41Z
  (avail 3,156 MB), rc=0, own lock released.

## Proofread record

Builder self-pass round 1: proofread-round1.md (layout findings fixed
before render, gates re-run; 8 cards viewed after render, no overlap
or footer invasion). Not self-certified FINAL; fresh full independent
proofread required.

Round 2 independent (proofread-round2-independent.md): NOT FINAL,
2 Portuguese-layer findings, both fixed 2026-12-28 — P4 exercise D
"(present perfect)" -> "(pretérito perfeito composto)"; P8 note 68
"à noite" -> "à tarde". Core untouched; TO-FILL 11 retained.
Rebuilt (TOTAL 150, zero warnings), text re-exported, re-rendered
under the lock, all gates re-run green (checks, freeze diff 430/8
U+3000, p8 CLEAN keydiff=[137,138], occlusion 0/NEW 0, boxtitle
48/0 DEFECT, spill 0, style rc=0, edge 0 TOUCH/0 NEAR, pdftotext
print=web 52,641 B, 8 pages); cards p4/p8 viewed clean. Four SHA
above are post-fix. Fresh full independent proofread required.
