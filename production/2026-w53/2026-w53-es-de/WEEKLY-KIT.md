# WEEKLY KIT — La Lucerna, spanische Wochenzeitung VOL.10 (2026-W53, 28. Dez. 2026 – 3. Jan. 2027)

Fan-out edition (target=es, reader=de). 8 pages, 150 exercises, A2–B2.
Spanish core frozen from core-es (FINAL, independent proofread round 6,
zero findings); only the explanation layer is German (glosses, box
titles, furniture, instructions, answer notes, chart glosses).
TO-FILL slots are verbatim from the core (11 spots). No insert, no
commit, no push; weekly-direct untouched. Builder self-proof:
proofread-round1.md (not self-certified FINAL).

## Spec

- Masthead La Lucerna (Spanish article), VOL.10, week of
  28 December 2026 – 3 January 2027. Pairing badge on the masthead:
  "SPANISCHER TEXT　DEUTSCHE ERKLÄRUNGEN — DIE AUSGABE FÜR
  DEUTSCHSPRACHIGE LESER"; footer "TEXT AUF SPANISCH　ERKLÄRUNGEN
  AUF DEUTSCH / Seite N von 8".
- Exercises 150; by page 10/18/18/18/18/18/12/38; by level A2 43 /
  B1 79 / B2 28; by type Sätze vervollständigen 51, Multiple Choice
  52, Wörter zuordnen 12, Sätze umformen 9, Richtig oder falsch 4,
  Lückentext (Auswahl) 13, Sätze bilden 4, Übersetzen 4, Schreiben 1.
- P8 model text 83 words. P8 answers minimum font 10.12 pt
  (13.5 px × 0.75; SOP §1.1 floor 9.75 pt). Lowest P8 answer
  baseline measured in the SVG: entry 38 at y=2535.64 px, footer
  rule y=2596, clearance 60.36 px; entry 150 answer baseline
  y=2426.58 px.
- Contents identical to the core: P1 twelve grapes, Puerta del Sol,
  preuvas, two midnight plazas; P2 Inocentes, Aledo grapes, family
  calendar, El Niño, DGT; P3 Puerta Santa / Xacobeo 2027, TV
  campanadas, New Year cinema; P4 San Silvestre Vallecana (popular
  40.000 + internacional 2.000, hasta 42.000) and LaLiga matchday
  18 derbies; P5 chat inocentadas, rebajas, propósitos; P6 numbers
  changing 1 January (SMI 1.286, pensiones +3,5 %, jubilación 67,
  transporte, IPC) with two charts; P7 future simple / campanada,
  brindar, me gustaría / cuando + subjunctive, word of the week
  campanada, editor example letter + German disclosure, 8 sentences
  quoted from this issue, VOL.11 preview; P8 assessment + answers.
- Images unchanged from the core (licences as core KIT §5): P1
  Paret 1773 Puerta del Sol (PD), P3 Santiago Puerta Santa
  (August Dominus, CC0), P5 editorial microphone line drawing,
  P7 book of hours (PD), P8 swan pen (PD), moth.
- ABSTRACT.txt: German, single line, 400 B, no ASCII double quote,
  names La Lucerna / VOL.10 / 28. Dezember 2026 bis 3. Januar 2027
  / topics / 150 exercises A2–B2 / German explanations.

## TO-FILL (11 spots, verbatim from the core)

1. P1 campanadas audience (channels and share, data of 1–2 Jan).
2. P3 Puerta Santa opening ceremony as it happened (31 Dec 11:30,
   cathedral source).
3. P3 New Year opening-weekend box office (1–3 Jan, distributor).
4. P4 San Silvestre results and LaLiga matchday 18 scores 2–3 Jan
   (5 spots: article ×2, results boxes, schedule table, table note;
   organiser / LaLiga official).
5. P6 December IPC adelantado (2 spots: article, timeline;
   30 Dec 9:00 INE, labelled adelantado, final 14 Jan).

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
  unchanged by the run. freeze.py diff core vs edition: 456 added
  Latin strings (German explanation layer plus re-wrapped Spanish
  fragments); added CJK characters 13, all U+3000 (furniture
  separator); no CJK ideographs in visible text (style_check: 0;
  the moth asset <title> metadata is core-inherited, not visible).
- Source-level check: every non-CJK (Spanish) string literal of the
  core build sources is present in the edition sources with at
  least the same multiplicity (0 missing) — Spanish core verbatim.
- p8.py extract 150/150; compare vs core CLEAN, missing=[],
  extra_count=0, uncertain=[], keydiff=[137, 138] (the two
  Spanish→German translation keys only).
- Sentences of the week: each quoted sentence occurs twice in the
  exported text (body + P7), 8/8 (core-verbatim Spanish, German
  gloss below each).

## Build / repro commands

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-es-de
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py <scratch>/reg.tsv
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text.py . 2026-w53-es-de 2026-w53-es-de.text.md
# render: memory gate (available >= 500 MB) + atomic mkdir
# tools/render.lock.d with owner.txt, 1 s tight poll under heavy
# contention; release only own lock. render.py does cards PNG,
# print PDF, webpdf.py web PDF, then flate_to_jpeg q80 on both.
/home/hatch/workspace/weekly-git/tools/venv/bin/python -u <scratch>/render_driver.py
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w53/core-es --core-svg production/2026-w53/core-es/svg --out <scratch>/freeze
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w53/core-es/svg --edition-svg production/2026-w53/2026-w53-es-de/svg --json <scratch>/freeze-diff.json
tools/venv/bin/python tools/occlusion_audit.py production/2026-w53/2026-w53-es-de/svg --core production/2026-w53/core-es/svg --json <scratch>/occlusion.json
tools/venv/bin/python tools/boxtitle_check.py production/2026-w53/2026-w53-es-de --json-dir <scratch>
tools/venv/bin/python tools/spill_sweep.py production/2026-w53/2026-w53-es-de --json-dir <scratch>
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w53/2026-w53-es-de/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w53/core-es/svg/p8-ejercicios.svg --edition-p8 production/2026-w53/2026-w53-es-de/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/style_check.py production/2026-w53/2026-w53-es-de/La-Lucerna-VOL10-es-de.pdf production/2026-w53/2026-w53-es-de/svg
tools/venv/bin/python tools/pdf_edge_scan.py production/2026-w53/2026-w53-es-de
pdftotext La-Lucerna-VOL10-es-de.pdf print.txt
pdftotext La-Lucerna-VOL10-es-de-web.pdf web.txt   # byte-identical
```

Scratch (map.json 281 entries, apply_map.py, fix scripts, gate
logs/JSON, pdftotext extracts):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-es-de/`

## Measurements

- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE;
  TOTAL 150; MODELO 83 words. Flow ends P1-headline 1745/1828,
  P1-quiz 2491/2560, P2-feature 1519/1540, P2-ex 2290/2580,
  P3-main 1500/1560, P3-ex 2200/2580, P4-main 1073/1080,
  P4-ex 1983/2580, P5-main 1468/1560, P5-ex 2288/2580,
  P6-main 1358/1540, P6-ex 2434/2580, P7 a2/b1/b2 1322/1447/1509
  (bottom 1850), P8-ex 899/1252, P8-keys 2443/2560.
- occlusion_audit: selftest OK (6 planted classes), 0 flags,
  NEW vs core 0. boxtitle_check: 48 titles, 313 body lines,
  0 DEFECT, 0 OBSERVE, 1 marginal. spill_sweep: 38 boxes,
  150 candidates, 0 SPILL.
- style_check rc=0: 8 pages, paper #fbfaf6, badges 141
  (A2 40 / B1 76 / B2 25) mismatch 0, CJK visible 0; font minima
  p1/p3/p5/p7 11.62 pt, p2/p4/p6 12.75 pt, p8 10.12 pt; palette
  outside colours are moth colours + inherited tints.
  pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web byte-identical, 53,488 bytes each.
  Fonts: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC
  subsets (U+3000 furniture separator only); web Lucerna* subsets.
  Print and web both 8 pages, 1462.5×2025 pt.
- 8 cards viewed full size (P1–P8): no overflow, overlap, footer
  intrusion or clipped German; images + credits present; badge
  and footers correct. Fixes during build: P2 gloss shortened to
  3 lines (flow overflow), P1 top line shortened twice (overlap
  with the date line, seen on card), three box titles shortened
  (boxtitle DEFECTs).
- Print PDF La-Lucerna-VOL10-es-de.pdf: 552,676 B (raw 2,375,725
  -> flate_to_jpeg q80), 8 pages, sha256
  b7962ca04e3eb9232f46635f3701ae141b61c4645701bfd80f3cc5a316ec55d2
- Web PDF La-Lucerna-VOL10-es-de-web.pdf: 304,967 B (raw 708,362
  -> flate_to_jpeg q80), 8 pages, sha256
  e80168ad90ad9aa73996bcc79ece2bb520c493708b11413c73f0f3b00473b669
- text 2026-w53-es-de.text.md: 52,464 B, sha256
  de9332d3bc456f6e6822045f5cdc6c7d67d2fc7a0cc2ade36b8b295650f4f81f
- ABSTRACT.txt: 400 B, sha256
  b8b5a5b133161332819b8b666b5a830830eb27157ede7d2c228ccafcdd45e99a
- Render lock: first claim 2026-12-21T13:36:27Z (available
  2,296 MB), render rc=0, own lock released; after the P1 top-line
  fix, second claim at attempt 1027 under heavy contention
  (available 2,102 MB), render rc=0, own lock released. No other
  holder's lock touched. Round-3 fix render: claimed at
  attempt 616 (available 1,930 MB), render rc=0, own lock
  released (see FIX-LOG-round3.md).

## Proofread record

Builder self-pass: proofread-round1.md. Independent round 2
(proofread-round2-independent.md): NOT FINAL, 1 finding — P8
answer note 148 explained "plaza" instead of the keyed
"Puerta del Sol". Round-3 fix (FIX-LOG-round3.md): note 148
changed to "¿dónde está la Puerta del Sol? Wo ist die Puerta
del Sol?" (explanation layer only, key A and all 150 keys
unchanged), full re-render, all gates re-run green; fixer
self-check proofread-round3.md. Not self-certified FINAL;
a fresh full independent proofread round is still required.
