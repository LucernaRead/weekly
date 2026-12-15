# WEEKLY-KIT — Le Lucerna · French Weekly VOL.9 · Italian (it) explanations

- Target fr, reader native it, slug fr-it, week 2026-12-21–2026-12-27, VOL.9, 8 pages, A2–B2.
- Fan-out of core-fr (FINAL, proofread-round3-independent.md, whole round zero issues).
  Core four SHA recomputed at start, all match dispatch: text 5a437053…8760 (48,082 B);
  print c12a1c46…ad7 (830,538 B); web d9731dd1…099 (393,579 B); ABSTRACT f2734450…da3a (338 B).
- Reference edition: 2026-w51-fr-it (same pair) — furniture, badge
  `TESTI IN FRANCESE　SPIEGAZIONI IN ITALIANO — L'EDIZIONE PER I LETTORI ITALIANI`,
  gloss prefix `Nota — `, _D5_READER latin, PDF naming La-Lucerna-VOL9-fr-it.pdf followed from it.
- Only expl.py differs from core (309 keys, Italian native-written; stem_e1–e5 frozen French
  reformulation stems byte-identical; chart_note keeps [TO-FILL 2026-12-27]), plus
  svglib.py _D5_READER cjk→latin and render.py print PDF name. content*.py byte-identical
  to core (diff -rq). Translation map: scratch-fanout-fr-it/map.json (297 literal entries,
  two-phase apply_map.py, count-verified before writing).
- Exercises 150 (10/15/18/18/17/18/12/42; A2 51 B1 76 B2 23). Registry vs core: only note
  fields and #150 writing key differ; all answer keys/stems identical.
- TO-FILL: 10 literal markers preserved verbatim (8 items, core KIT table): P2 La Poste
  2026-12-20; P3 cinema box office 2026-12-28; P4 PSG 2026-12-16, Coupe 2026-12-20,
  handball 2026-12-20, snow 2026-12-21, Top 14 2026-12-27; P6 budget 2026-12-17,
  chart-note Top 14 2026-12-27; P8 Q111 Top 14 2026-12-27. Grep: text.md 10, SVG 10, pdftotext 10.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-fr-it
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings (run in scratch copy)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL9-fr-it.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print> <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 85 <web> <out>  # see Measurements
```
text.md exported from SVG text runs in document order; header Italian. ABSTRACT.txt
single line, no ASCII double quotes.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings (two initial
  HEAD TOO WIDE fixed by shortening head_lire/head_outils in expl.py only). P1-headline
  ends y=1825/1812 (same as core, visually clear); P6-ex 2555/2560; P1-quiz 2557/2560.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity re-hash unchanged.
- freeze.py diff core→edition: added CJK = 14 chars, all U+3000 fullwidth furniture
  separators, no CJK glyphs; removed strings are the French explanation layer only.
- p8.py compare: CLEAN, noted 121/150 both, missing=[] extra=0, keydiff=[150] (translated
  writing label). P8 answer min font 11.25 pt; last content bbox bottom 1971.4 pt / 2025 pt.
- occlusion_audit: 0 flags (selftest 6 classes fired). boxtitle_check: 38 titles,
  279 body lines, 0 DEFECT. spill_sweep: 33 boxes, 0 SPILL / 105 OBSERVE.
- pdftotext print vs web byte-identical (48,407 B), unchanged by JPEG passthrough.
- Print PDF 830,401 B after flate q80 (from 4,926,055 B), render mean-abs-diff worst page
  0.000137. Web PDF 408,088 B: q80 gave worst-page diff 0.000524 (>0.0005 gate), so web
  used q85 (worst 0.000141, mean 0.000032, text layer byte-identical) — deviation from
  brief q80 noted here for adjudication.
- pdffonts web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC subsets embedded
  (fullwidth separators); reader layer Latin (Newsreader), no tofu seen on cards.
- 8 cards viewed: no overflow/overlap/footer intrusion; images credited as core.
- Render lock claimed after 209×5 s waits, released by this builder only; memory
  available 2,874 MB at claim.

## Files & SHA256
- 2026-w52-fr-it.text.md — 47,867 B — d05261997a1e6228864100f1c21ab3ab6830317528a4b7abd49ed590578edc91
- La-Lucerna-VOL9-fr-it.pdf — 830,401 B — fd2a515a3b8bcaf2d7a7c73e17f1b255d7bc2d86dd381c230495e226df184c01
- La-Lucerna-VOL9-fr-it.web.pdf — 408,094 B — 7592b715ce4a55688968bbbf999d01ab2c4720be8d0c2f6b6e9429f888dc052d
- ABSTRACT.txt — 311 B — 9bb85ae9093c5cdafbe495b03fd4a7062deb43f48f3baf351914ca0340cdfef4

## Proofread
proofread-round1.md: builder self-check (not FINAL).
proofread-round2-independent.md: NOT FINAL, 1 finding (P6 chart_sub
"con dei risultati" → "con i risultati"). Fixed 2026-12-14, see FIX-LOG.md
(same-class sweep clean, re-rendered, all gates re-run green, web q85 as
above). Awaiting fresh full independent proofread round.
