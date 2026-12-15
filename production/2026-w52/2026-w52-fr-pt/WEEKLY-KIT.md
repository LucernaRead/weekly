# WEEKLY-KIT — Le Lucerna · French Weekly VOL.9 · Portuguese (pt) explanations

- Target fr, reader native pt (European Portuguese), slug fr-pt, week 2026-12-21–2026-12-27, VOL.9, 8 pages, A2–B2.
- Fan-out of core-fr (FINAL, proofread-round3-independent.md, whole round zero issues).
  Core four SHA recomputed at start and end, all match dispatch: text 5a437053…8760 (48,082 B);
  print c12a1c46…ad7 (830,538 B); web d9731dd1…099 (393,579 B); ABSTRACT f2734450…da3a (338 B).
- Reference edition: 2026-w51-fr-pt (same pair) — furniture, badge, gloss prefix `Nota — `,
  footer `TEXTOS EM FRANCÊS　EXPLICAÇÕES EM PORTUGUÊS`, `Página {n} de 8`, `VOL. 9　Nº 9`,
  _D5_READER latin, PDF naming La-Lucerna-VOL9-fr-pt.pdf followed from it.
- Only expl.py differs from core (309 keys, European Portuguese native-written; stem_e1–e5 frozen
  French reformulation stems byte-identical; chart_note keeps [TO-FILL 2026-12-27]), plus
  svglib.py _D5_READER cjk→latin and render.py print PDF name. content*.py byte-identical
  to core (cmp). Translation map: scratch-fanout-fr-pt/map.json (297 literal entries,
  two-phase apply_map.py, count-verified before writing).
- Exercises 150 (10/15/18/18/17/18/12/42; A2 51 B1 76 B2 23). Registry vs core: only note
  fields (145) and #150 writing key differ; all answer keys/stems identical.
- TO-FILL: 10 literal markers preserved verbatim (8 items, core KIT table): P2 La Poste
  2026-12-20; P3 cinema box office 2026-12-28; P4 PSG 2026-12-16, Coupe 2026-12-20,
  handball 2026-12-20, snow 2026-12-21, Top 14 2026-12-27; P6 budget 2026-12-17,
  chart-note Top 14 2026-12-27; P8 Q111 Top 14 2026-12-27. Grep: text.md 10, SVG 10,
  pdftotext print 10.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-fr-pt
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL9-fr-pt.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print> <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 85 <web> <out>  # see Measurements
```
text.md exported from SVG text runs in document order; header Portuguese. ABSTRACT.txt single
line, no ASCII double quotes. Dates/weekdays verified with `TZ='Europe/Paris' date -d`
(2026-12-21 Monday, 2026-12-25 Friday, 2026-12-27 Sunday).

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings. P1-headline ends
  y=1825/1812 (same as core, visually clear); P6-ex 2555/2560; P1-quiz 2557/2560.
  Fix during build (boxtitle DEFECT ×1 → 0, no content*.py change): mots_photo first line
  `une émission — um programa de televisão` (+11.5 px over) → `une émission — um programa de TV`.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity re-hash unchanged.
- freeze.py diff core→edition: added CJK = 17 chars, all U+3000 fullwidth furniture
  separators, no CJK glyphs; removed strings are the French explanation layer only.
- p8.py compare: CLEAN, noted 121/150 both, missing=[] extra=0, keydiff=[150] (translated
  writing label). P8 answer min font 11.25 pt; last content bbox bottom 1914.4 pt / 2025 pt
  (footer 1971.4 pt), measured with PyMuPDF.
- occlusion_audit: 0 flags (selftest 6 classes fired). boxtitle_check: 39 titles,
  287 body lines, 0 DEFECT. spill_sweep: 33 boxes, 0 SPILL / 105 OBSERVE.
- pdftotext print vs web byte-identical (48,901 B, sha256 38271f51…), unchanged by JPEG
  passthrough (fat/thin both).
- Print PDF 835,204 B after flate q80 (from 4,930,858 B), render mean-abs-diff worst page
  0.000137. Web PDF 412,855 B: q80 gave worst-page diff 0.000524 (>0.0005 gate), so web
  used q85 (worst 0.000141, mean 0.000032, text layer byte-identical) — deviation from
  brief q80 noted here per dispatch allowance.
- pdffonts web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC subsets embedded
  (fullwidth separators); reader layer Latin (Newsreader), no tofu seen on cards.
- 8 cards viewed: no overflow/overlap/footer intrusion; images credited as core.
- Render lock: three LOCK-TIMEOUT rounds under contention (5 s×180, 1 s×900, 1 s×3600;
  no other lock touched), then claimed after 158×0.2 s polls, released by this builder
  only; memory available 1,466 MB at claim (≥500 MB gate).

## Files & SHA256
- 2026-w52-fr-pt.text.md — 48,340 B — dea38dcd76283658c3918824e6897949b0c749aa49d81c3f4b257c09cced74f3
- La-Lucerna-VOL9-fr-pt.pdf — 835,204 B — c934161754ca2369f9e69631915ceb75714f1a611474c9aa659600d4c287258e
- La-Lucerna-VOL9-fr-pt.web.pdf — 412,855 B — ee6507aab6463a3727c9c81849bc9e6883f07a72ab3a81a56e990a9fa4f4562d
- ABSTRACT.txt — 318 B — 03f3c02686b9c8e1bc9fc6fb96f599dbfdbd4c88a0392381246d903248540179

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
