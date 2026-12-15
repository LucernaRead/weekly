# WEEKLY KIT — La Lucerna Spanish Weekly, VOL.9 (2026-W52, 21–27 Dec 2026)

Fan-out edition (target=es, reader=en). 8 pages, 150 exercises, A2–B2.
Built 2026-12-14 by the W52 fanout-es-en builder. No insert, no commit,
no push. Spanish core frozen from core-es (FINAL, proofread round 3
independent, zero findings); only the explanation layer is English
(glosses, notes, furniture, answer notes, instructions, captions
glosses). TO-FILL slots and the 29-N proclamation wording are verbatim.

## Spec

- Masthead VOL.9, week of 21–27 December 2026. Pairing badge on the
  masthead: "TEXT IN SPANISH　EXPLANATIONS IN ENGLISH — THE EDITION FOR
  ENGLISH-SPEAKING READERS"; footer "Spanish text　English explanations".
- Exercises 150; by page 10/18/18/18/18/18/12/38; by level A2 48 /
  B1 74 / B2 28; by type Sentence completion 47, Multiple choice 52,
  Vocabulary matching 16, Sentence building 7, Sentence transformation 6,
  True or false 4, Cloze choice 13, Translation 4, Writing 1.
- P8 model text 89 words. P8 answers minimum font 10.12pt.
- Contents identical to the core: P1 El Gordo Tue 22 9:00 Teatro Real;
  P2 Christmas at home (Nochebuena, OCU table +8.6%, Reyes letter);
  P3 «Corazonada» advert, markets, cinema; P4 La Liga matchday 17 and
  Christmas break, San Silvestre; P5 second-hand presents, surveys,
  Stranger Things vol. 2 Fri 25; P6 new Cortes Wed 23 10:00, 29-N
  proclamation status (not complete at 14 Dec close; no party seats
  printed as official), lottery odds and tax; P7 future simple /
  compartir + me gustaría / cuando + subjunctive, word of the week
  compartir, editor example letter + disclosure, 8 sentences quoted
  from this issue, VOL.10 preview; P8 assessment + all answers.

## TO-FILL (10 spots, verbatim from the core)

1. P1 El Gordo winning number and place of sale (SELAE, after Tue 22).
2. P2 king's message theme (Thu 24 21:00, Casa Real text only).
3. P2 OCU third price check before Nochebuena (with its date).
4. P3 Jumanji opening-weekend box office (distributor figures).
5. P4 matchday 17 results incl. Athletic–Betis (3 spots: article,
   results box, table note; LaLiga official).
6. P4 San Silvestre Salmantina results (Sun 27).
7. P6 29-N proclamation date and official publication (specialist
   fill task; this edition only mirrors the status).
8. P6 Congreso and Senado presidents (after Wed 23 sitting).

## Target identity (fan-out proof)

- Core four SHA-256 re-verified before starting, all matched (see
  SYNC-LOG.md). freeze.py baseline: core 8/8 SVG byte-identical,
  core integrity intact.
- freeze.py diff core vs edition: 473 added Latin strings, all English
  explanation layer plus re-wrapped Spanish fragments; added CJK
  characters 9, all U+3000 (furniture separator). No CJK ideographs in
  visible text (style_check: 0).
- Registry vs core: level+key diffs only [137, 138, 150] — 137/138
  translation model answers Chinese -> English; 150 registry key
  Chinese -> English (printed note only). Stems 139/140 prompts
  Chinese -> English, Spanish keys unchanged.
- p8.py extract 150/150; compare vs core CLEAN, missing=[],
  extra_count=0, keydiff=[137, 138].
- Sentences of the week: each quoted sentence occurs twice in the
  exported text (body + P7), 8/8.

## Build / repro commands

```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-es-en
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py <scratch>/registry.tsv
/home/hatch/workspace/weekly-git/tools/venv/bin/python checks.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text.py
# render: memory gate (available >= 500 MB) + atomic mkdir
# tools/render.lock.d with owner.txt; release only own lock.
# render.py does cards PNG, print PDF, webpdf.py web PDF, then
# flate_to_jpeg q80 on both PDFs in place.
sh <scratch>/render_driver.sh
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w52/core-es --core-svg production/2026-w52/core-es/svg --out <scratch>/freeze-base
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w52/core-es/svg --edition-svg production/2026-w52/2026-w52-es-en/svg --json <scratch>/freeze-diff.json
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w52/2026-w52-es-en/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w52/core-es/svg/p8-ejercicios.svg --edition-p8 production/2026-w52/2026-w52-es-en/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w52/2026-w52-es-en/svg --core production/2026-w52/core-es/svg --json <scratch>/occlusion.json
tools/venv/bin/python tools/boxtitle_check.py production/2026-w52/2026-w52-es-en --json-dir <scratch>
tools/venv/bin/python tools/spill_sweep.py production/2026-w52/2026-w52-es-en --json-dir <scratch>
tools/venv/bin/python tools/style_check.py production/2026-w52/2026-w52-es-en/La-Lucerna-VOL9-es-en.pdf production/2026-w52/2026-w52-es-en/svg
tools/venv/bin/python tools/pdf_edge_scan.py production/2026-w52/2026-w52-es-en
pdftotext La-Lucerna-VOL9-es-en.pdf print.txt
pdftotext La-Lucerna-VOL9-es-en-web.pdf web.txt   # byte-identical
```
Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-es-en/
(map.json 285 entries, apply_map.py, pairs.py, logs, gate JSON).

## Measurements

- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE; TOTAL 150; MODELO 89.
  Flow ends P1-headline 1743/1828, P1-quiz 2491/2560, P2-ex 2356/2580,
  P3-ex col2 2554/2580, P4-ex 1954/2580, P5-ex col2 2406/2580,
  P6-ex 2434/2580, P7 a2/b1/b2 1385/1477/1575 (bottom 1850),
  P8-ex 1054/1252, P8-keys 2534/2560.
- P8 last entry (150) baseline measured: PDF span origin y=1888.61pt
  (= SVG y 2518.1); lowest answer baseline entry 75 at PDF y=1914.03pt
  (= SVG 2552.0), footer rule SVG y=2596, clearance 44.0px.
- occlusion_audit: selftest OK (6 planted classes), 0 flags, NEW vs
  core 0. boxtitle_check: 47 titles, 332 body lines, 0 DEFECT,
  1 marginal. spill_sweep: 38 boxes, 168 candidates, 0 SPILL.
- style_check rc=0: 8 pages, paper #fbfaf6, badges 138 mismatch 0,
  CJK visible 0; font minima p1/p3/p5/p7 11.62pt, p2/p4/p6 12.75pt,
  p8 10.12pt. pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web byte-identical, 54,991 bytes (plain and
  -layout). Fonts: Newsreader + UnifrakturMaguntia + Noto Sans/Serif
  CJK SC subsets (U+3000/full-width parens only); web Lucerna* subsets.
- Print PDF La-Lucerna-VOL9-es-en.pdf: 466,233 B (raw 1,043,122 ->
  flate_to_jpeg q80, render diff 0.000015), sha256
  3cd2defc848804b8d105c9759f75995348838eef9aaa56000c2c3dc99a19c393
- Web PDF La-Lucerna-VOL9-es-en-web.pdf: 283,078 B (raw 420,349 ->
  flate_to_jpeg q80, render diff 0.000037), sha256
  59be7487f5533ea59d9bf8dbf30495abb3055145de1dcf6117272bba36e61e6c
- text 2026-w52-es-en.text.md: 54,073 B, sha256
  a86ca6ba5be57cb4b670a29a0ca1337d7a983084a5a85e87d14910f3577631f9
- ABSTRACT.txt: 287 B English single line, no ASCII double quotes,
  sha256 31198af336af790f87f4e4f818b2bc02514efd0b3fd7c229b737a23b6308b1c2
- Edition SVG sha256: p1 1fadbaea62170a433728e31e451568e931988c54443876fd50ce5d7093c69e60;
  p2 6f0350886afc2ca58f7ec7d58697e88e794ab82d61b8909979a7563c8135fc17;
  p3 6a43d4bec244fff6f1655ec80f9489d862eb369cf9ad93cc31a870c1133c5ab7;
  p4 016227509fbe6ebdfad36265e2bbe56358d934398cbd8d8c0dad6e562fe67feb;
  p5 9d378a9720830a14086f2772ddfecceeae7b98665d9e96df6c0af8085a704512;
  p6 7852311f1e6dd1ecbac84e2bcbdfa981be8bc7319240053840d2bd90a8d24eea;
  p7 41b154001c19eb4b821cf43c5eb73c8b7560ab507d0fa434dec85583444b325d;
  p8 a176d75baf894bd3d201af2d80bc735d5ac985018581d2b3cb6fdb37395cd57c.
- Render lock: three drivers timed out under contention (13:11–15:26
  UTC, one killed by a service restart); fourth claimed 15:33:51 UTC
  (avail 2,290 MB), render rc=0, own lock released. Fix round 3
  re-render claimed 2026-12-14T16:46:22Z (avail 1,071 MB), rc=0, own
  lock released. No other holder's lock touched.

## Proofread record

Builder self-pass round 1: proofread-round1.md. Independent round 2:
PROOFREAD-round2.md (NOT FINAL, 2 issues); fixer round 3:
FIX-round3.md (both fixed + same-class sweep). Not self-certified
FINAL; fresh full independent proofread still required.
