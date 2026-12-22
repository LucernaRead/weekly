# WEEKLY KIT — La Lucerna Spanish Weekly, VOL.10 (2026-W53, 28 Dec 2026–3 Jan 2027)

Fan-out edition (target=es, reader=en). 8 pages, 150 exercises, A2–B2.
Built 2026-12-21 by the W53 fanout-es-en builder. No insert, no commit,
no push. Spanish core frozen from core-es (FINAL, proofread
round6-independent, zero findings); only the explanation layer is
English (glosses, notes, furniture, answer notes, instructions).
TO-FILL slots verbatim from the core.

## Spec

- Masthead VOL.10, week of 28 December 2026–3 January 2027. Pairing
  badge on the masthead: "TEXT IN SPANISH　EXPLANATIONS IN ENGLISH —
  THE EDITION FOR ENGLISH-SPEAKING READERS"; footer "Spanish text
  English explanations", "Page n of 8".
- Exercises 150; by page 10/18/18/18/18/18/12/38; by level A2 43 /
  B1 79 / B2 28; by type Sentence completion 51, Multiple choice 52,
  Vocabulary matching 12, Sentence transformation 9, True or false 4,
  Cloze choice 13, Sentence building 4, Translation 4, Writing 1.
- P8 model text 83 words. P8 answers minimum font 10.12pt.
- Contents identical to the core: P1 twelve grapes, Thu 31 midnight,
  Puerta del Sol + Santiago, preuvas Wed 30; P2 Inocentes Mon 28,
  Aledo prices at 20 Dec, cabalgata Tue 5 Jan 18:00, El Niño Wed 6;
  P3 Puerta Santa Thu 31 11:30, Xacobeo 2027, TV bells, 1 Jan films;
  P4 San Silvestre Vallecana (popular 40,000 + international 2,000,
  up to 42,000; elite women 19:55, rest 19:56), Liga matchday 18
  derbies Sat 2 / Sun 3; P5 chat jokes, resolutions, rebajas custom
  dates; P6 minimum wage 1,286 euros (+5.3%), pensions +3.5% pending
  ratification, retirement 67, transport 20/10/0, CPI flash vs final;
  P7 future simple / campanada, brindar, me gustaría / cuando +
  subjunctive, word of the week campanada, editor example letter +
  disclosure, 8 sentences quoted from this issue, VOL.11 preview;
  P8 assessment + all answers.
- Images: same licensed files as the core (P1 Paret 1773 PD, P3 Holy
  Door CC0 August Dominus, P5 editorial line drawing, P7/P8 PD);
  no new images added.

## TO-FILL (11 spots, verbatim from the core)

1. P1 campanadas audience, channels and share (data 1–2 Jan).
2. P3 Puerta Santa opening ceremony report (Thu 31, 11:30, cathedral source).
3. P3 New Year film first-weekend box office (1–3 Jan, distributor).
4. P4 San Silvestre winners and times (Thu 31) and Liga matchday 18
   results 2–3 Jan — six printed spots: article x2, results box,
   Liga box, results table row, table note. (Core KIT groups these
   as five; the printed count on P4 is six.)
5. P6 December CPI flash figure (Wed 30, 9:00, INE) — two spots:
   article and timeline. Final figure Thu 14 Jan.

## Target identity (fan-out proof)

- Core four SHA-256 re-verified before starting, all matched (see
  SYNC-LOG.md). freeze.py baseline: core 8/8 SVG byte-identical,
  core integrity intact.
- freeze.py diff core vs edition: 448 added Latin strings, all
  English explanation layer plus re-wrapped Spanish fragments; added
  CJK characters 8, all U+3000 (furniture separator). No CJK
  ideographs in visible text (style_check: 0).
- Registry vs core: level/page/type counts identical; key diffs only
  [137, 138] translation model answers Chinese -> English; stems
  139/140 prompts Chinese -> English, Spanish keys unchanged; Q150
  registry key Chinese -> English (printed note only).
- p8.py extract 150/150; compare vs core CLEAN, missing=[],
  extra_count=0, keydiff=[137, 138].
- Sentences of the week: each quoted sentence occurs twice in the
  exported text (body + P7), 8/8.

## Build / repro commands

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-es-en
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
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w53/core-es --core-svg production/2026-w53/core-es/svg --out <scratch>/freeze-base
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w53/core-es/svg --edition-svg production/2026-w53/2026-w53-es-en/svg --json <scratch>/freeze-diff.json
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w53/2026-w53-es-en/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w53/core-es/svg/p8-ejercicios.svg --edition-p8 production/2026-w53/2026-w53-es-en/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w53/2026-w53-es-en/svg --core production/2026-w53/core-es/svg --json <scratch>/occlusion.json
tools/venv/bin/python tools/boxtitle_check.py production/2026-w53/2026-w53-es-en --json-dir <scratch>
tools/venv/bin/python tools/spill_sweep.py production/2026-w53/2026-w53-es-en --json-dir <scratch>
tools/venv/bin/python tools/style_check.py production/2026-w53/2026-w53-es-en/La-Lucerna-VOL10-es-en.pdf production/2026-w53/2026-w53-es-en/svg
tools/venv/bin/python tools/pdf_edge_scan.py production/2026-w53/2026-w53-es-en
pdftotext La-Lucerna-VOL10-es-en.pdf print.txt
pdftotext La-Lucerna-VOL10-es-en-web.pdf web.txt   # byte-identical
```
Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-es-en/
(map.json 285 entries, apply_map.py, fix1-3.py, export_text.py,
render_driver.sh, logs, gate JSON).

## Measurements

- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE; TOTAL 150; MODELO 83.
  Flow ends P1-headline 1745/1828, P1-quiz 2491/2560, P2-feature
  1519/1540, P3-main 1500/1560, P4-main 1043/1080, P5-main
  1438/1560, P6-main 1288/1540, P6-ex 2434/2580, P7 a2/b1/b2
  1322/1447/1480 (bottom 1850), P8-ex 899/1252, P8-keys 2411/2560.
- P8 lowest answer baseline measured in SVG: y=2550.4 (entry 76),
  footer rule y=2596, clearance 45.6px; entry 150 baseline y=2395.3.
- occlusion_audit: selftest OK (6 planted classes), 0 flags, NEW vs
  core 0. boxtitle_check: 48 titles, 301 body lines, 0 DEFECT,
  0 marginal. spill_sweep: 38 boxes, 151 candidates, 0 SPILL.
- style_check rc=0: 8 pages, paper #fbfaf6, badges 141 mismatch 0,
  CJK visible 0; font minima p1/p3/p5/p7 11.62pt, p2/p4/p6 12.75pt,
  p8 10.12pt. pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web byte-identical, 52,249 bytes. Fonts:
  Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC subsets
  (U+3000/full-width parens only); web Lucerna* subsets.
- Print PDF La-Lucerna-VOL10-es-en.pdf: 547,943 B (raw 2,370,992 ->
  flate_to_jpeg q80), sha256
  84f116483cf4b0f4027ffad20cfc066b10b4c995f87a137ab2f71aea1f9e0679
- Web PDF La-Lucerna-VOL10-es-en-web.pdf: 300,185 B (raw 703,580 ->
  flate_to_jpeg q80), sha256
  f9e51cea0eabdd22c7e44cec9cd898570d9dca95182708c70a2cf41799605d2b
- text 2026-w53-es-en.text.md: 51,254 B, sha256
  120e6af73928527dcc2635b1428c2f10150e80ccb0481b5a6de268ec4cc9ebf8
- ABSTRACT.txt: 307 B English single line, no ASCII double quotes,
  sha256 65064583ea9c252b01c40784bbb5c3547fad92644b206113c5203bef1456ec00
- Edition SVG sha256: p1 29a8254ddc9ea6ee58b50d34ad2f2f7970a030278a935515c452f610f99fff69;
  p2 75d84cfb72d8f24f514dee5ef87c71f972d0abd48ddbceb5b51f7f4177bf8b9e;
  p3 4a2d9a503d4e45f57cdbd21eadcc322338d377eb09e1f6b867edafed303a258d;
  p4 ab204003f7e0892eeb9f3bbd6dbc7e892311c5a34fec7609b8f7bb1589499bf7;
  p5 6b68aa18f5ab607c68c0207cff8a3ee111c2d36fbec34c384bcfcd4688a49337;
  p6 4339f0375febf936773d2222062f8856d1da9ac2fc961263faa860ab0453160b;
  p7 485b0997b685c5022138d93d204dd607b6901ae44d018f366feec9681ed00a84;
  p8 6afc4fbc33a8fc1e6ac664fb444123f184a090de39dafcdd4731c9564a63dda6.
- Render lock: first render claimed 2026-12-21T13:30:01Z (avail
  1,527 MB), rc=0, own lock released. Fix-round re-render: two waits
  lost to contention (30-min timeout; one driver SIGTERMed while
  waiting), third claimed with avail 1,782 MB, rc=0, own lock
  released. No other holder's lock touched.

## Proofread record

Builder self-pass round 1: proofread-round1.md (4 findings, all
fixed, rebuilt, gates re-run, re-rendered, cards re-checked).
Not self-certified FINAL; fresh full independent proofread required.

## Correction 2026-12-22 (published-edition fix, P8 note 148)

- Stem: "— ¿Dónde está la ___ del Sol? (A. Puerta · B. Liga)", key A.
  Note "Where is the square?" -> "Where is the Puerta del Sol?"
  (wrong noun; correct is Puerta del Sol, cf. correct es-de note).
  Count-asserted replace (==1) in content8.py and .text.md; core
  untouched, no other change. See FIX-LOG.md.
- Rebuilt (TOTAL 150, zero warnings, P8-keys 2411/2560), re-rendered
  print/web under render lock (avail 1,034 MB, own lock released).
  Gates: freeze baseline 8/8, diff added CJK 8 all U+3000, added
  Latin 448; p8 extract 150/150, compare CLEAN keydiff [137, 138];
  occlusion 0 (NEW vs core 0); boxtitle 48/301 0 DEFECT; spill
  38 boxes 0 SPILL; checks PASS (TO-FILL 11); style rc=0; edge 0;
  pdftotext print/web byte-identical 52,249 B; old note grep 0 in
  content8.py/.text.md/P8 SVG/PDF text; P8 card viewed (full +
  tail crop), note 148 single line, no overlap.
- New four SHA in Measurements above (text/print/web updated,
  ABSTRACT unchanged). Not self-certified FINAL; awaiting
  independent re-proof. No insert, no index.json change, no publish.
