# WEEKLY KIT — La Lucerna Spanish Weekly, VOL.11 (2027-W01, 4–10 Jan 2027)

Fan-out edition (target=es, reader=en). 8 pages, 150 exercises, A2–B2.
Built 2026-12-28 by the W01 fanout-es-en builder. No insert, no commit,
no push. Spanish core frozen from core-es (FINAL,
proofread-round3-independent, zero findings); only the explanation layer
is English (glosses, notes, furniture, answer notes, instructions).
TO-FILL slots verbatim from the core.

## Spec

- Masthead VOL.11, week of 4–10 January 2027. Pairing badge on the
  masthead: "TEXT IN SPANISH　EXPLANATIONS IN ENGLISH — THE EDITION FOR
  ENGLISH-SPEAKING READERS"; footer "Spanish text　English
  explanations", "Page n of 8".
- Exercises 150; by page 10/18/18/18/18/18/12/38; by level A2 43 /
  B1 79 / B2 28; by type Sentence completion 51, Multiple choice 52,
  Vocabulary matching 12, Sentence transformation 9, True or false 4,
  Cloze choice 13, Sentence building 4, Translation 4, Writing 1.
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
- freeze.py diff core vs edition: 432 added Latin strings, all English
  explanation layer plus re-wrapped Spanish fragments; added CJK
  characters 8, all U+3000 (furniture separator). No CJK ideographs in
  visible text (style_check: 0).
- Registry vs core: level/page counts identical; key diffs only
  [137, 138] translation model answers Chinese -> English and [150]
  open-task key; stems 139/140 prompts Chinese -> English, Spanish
  keys unchanged.
- p8.py extract 150/150; compare vs core CLEAN, missing=[],
  extra_count=0, keydiff=[137, 138].
- Sentences of the week: each quoted sentence occurs in the body and
  on P7, 8/8 (the carta sentence also as the Q138 stem).

## Build / repro commands

```
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-es-en
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py <scratch>/registry-edition.tsv
/home/hatch/workspace/weekly-git/tools/venv/bin/python checks.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text.py /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-es-en 2027-w01-es-en
# render: memory gate (available >= 500 MB) + atomic mkdir
# tools/render.lock.d with owner.txt; release only own lock.
# render.py does cards PNG, print PDF, webpdf.py web PDF, then
# flate_to_jpeg q80 on both PDFs in place.
sh <scratch>/render_driver.sh
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2027-w01/core-es --core-svg production/2027-w01/core-es/svg --out <scratch>/freeze-base
tools/venv/bin/python tools/freeze.py diff --core-svg production/2027-w01/core-es/svg --edition-svg production/2027-w01/2027-w01-es-en/svg --json <scratch>/freeze-diff.json
tools/venv/bin/python tools/p8.py extract --p8 production/2027-w01/2027-w01-es-en/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2027-w01/core-es/svg/p8-ejercicios.svg --edition-p8 production/2027-w01/2027-w01-es-en/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2027-w01/2027-w01-es-en/svg --core production/2027-w01/core-es/svg --json <scratch>/occlusion.json
tools/venv/bin/python tools/boxtitle_check.py production/2027-w01/2027-w01-es-en --json-dir <scratch>
tools/venv/bin/python tools/spill_sweep.py production/2027-w01/2027-w01-es-en --json-dir <scratch>
tools/venv/bin/python tools/style_check.py production/2027-w01/2027-w01-es-en/La-Lucerna-VOL11-es-en.pdf production/2027-w01/2027-w01-es-en/svg
tools/venv/bin/python tools/pdf_edge_scan.py production/2027-w01/2027-w01-es-en
pdftotext La-Lucerna-VOL11-es-en.pdf print.txt
pdftotext La-Lucerna-VOL11-es-en-web.pdf web.txt   # byte-identical
```
Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-es-en/
(build_map.py, map.json 280 entries, apply_map.py, fix1.py,
export_text.py, render_driver.sh, registries, logs, gate JSON).
The text exporter was validated on the core first: it reproduces
2027-w01-es-es.text.md byte-identically (51,131 B).

## Measurements

- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE; TOTAL 150; MODELO 83.
  Flow ends P1-headline 1715/1828, P1-quiz 2491/2560, P2-feature
  1535/1540, P3-main 1537/1560, P4-main 1000/1080, P4-ex col 3
  y=1865, P5-main 1373/1560, P6-main 1322/1540, P6-ex 2434/2580,
  P7 a2/b1/b2 1388/1355/1477 (bottom 1850), P8-ex 970/1252,
  P8-keys 2411/2560.
- P8 lowest answer baseline measured in SVG: y=2550.38, footer rule
  y=2596, clearance 45.62px (same as core).
- occlusion_audit: selftest OK (6 planted classes), 0 flags, NEW vs
  core 0. boxtitle_check: 48 titles, 294 body lines, 0 DEFECT,
  0 marginal. spill_sweep: 38 boxes, 146 candidates, 0 SPILL.
- style_check rc=0: 8 pages, paper #fbfaf6, badges 141 mismatch 0,
  CJK visible 0; font minima p1/p3/p5/p7 11.62pt, p2/p4/p6 12.75pt,
  p8 10.12pt. pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web byte-identical, 51,717 bytes. Fonts:
  Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC subsets
  (U+3000/full-width punctuation only); web Lucerna* subsets.
- Print PDF La-Lucerna-VOL11-es-en.pdf: 536,264 B (raw 2,167,214 ->
  flate_to_jpeg q80), sha256
  0703a499caa69342e3537ae320019282c57c51aecf59bf77afdd675acfe78d84
- Web PDF La-Lucerna-VOL11-es-en-web.pdf: 301,047 B (raw 707,602 ->
  flate_to_jpeg q80), sha256
  258b80341342f499eb8f7771bc7518d410e8fe6a28d31e47af27831b52474901
- text 2027-w01-es-en.text.md: 50,729 B, sha256
  2b822995d76e0a57340aed0a31ddc7530a35f49311e1ee8e558834aa85f0f9d3
- ABSTRACT.txt: 279 B English single line, no ASCII double quotes,
  sha256 6fce688321b6a28907518ec93a8d525c86ea41868f6ad74b5a1cbf69f8e22339
- Edition SVG sha256: p1 267b95c5219af524cf88f75224041f18fd3c86ba7d978a2ec7b76ee3e857f312;
  p2 fc1d1978bc878511bdb264c156adcb7317e8db942b5ab173bd8fe119754b0409;
  p3 a8a6d52df17f27d3ad135a8f824dc2359ab1ead93cea00d862b0c177ca74ee50;
  p4 ee869f6ed233ec21f95e7a193f567e19d54d9887537cbd8ff8f51e70d4aa58d5;
  p5 9b3c65cefebbaedc6a497a7be7370705bf171e05aded219c83762acbac7234d3;
  p6 15a957ba739ac261a4a6bbbf9432eb09db1a04bc352289f9d84865b06ae90eff;
  p7 e229ab6fce1374c06b8b07a51fa59e95f06584c4eff9bcbe253cf50343de1233;
  p8 b87eead1729ae4021416f8e744fac72715bd4a91199b3df566b6f11d07e48162.
- Render lock: claimed 2026-12-28T14:29:16Z (avail 1,485 MB) after a
  long queue (one driver SIGTERMed while waiting, one 60-min wait
  timed out, a stale fr-de lock cleared by another builder at its
  30-minute mark; no other holder's lock touched by this builder),
  rc=0, own lock released.

## Proofread record

Builder self-pass round 1: proofread-round1.md (1 layout finding,
fixed before render, gates re-run; 8 cards viewed after render, no
overlap or footer invasion). Not self-certified FINAL; fresh full
independent proofread required.
