# WEEKLY-KIT — Le Lucerna · French Weekly VOL.9 · English (en) explanations

- Target fr, reader native en, slug fr-en, week 2026-12-21–2026-12-27, VOL.9, 8 pages, A2–B2.
- Fan-out of core-fr (FINAL, proofread-round3-independent.md, whole round zero issues).
  Core four SHA recomputed at start, all match dispatch: text 5a437053…8760 (48,082 B);
  print c12a1c46…ad7 (830,538 B); web d9731dd1…099 (393,579 B); ABSTRACT f2734450…da3a (338 B).
- Reference edition: 2026-w51-fr-en (same pair) — furniture, badge, gloss prefix NOTE,
  _D5_READER latin, PDF naming La-Lucerna-VOL9-fr-en.pdf followed from it.
- Only expl.py differs from core (309 keys, English native-written; stem_e1–e5 frozen French
  reformulation stems byte-identical; chart_note keeps [TO-FILL 2026-12-27]), plus
  svglib.py _D5_READER cjk→latin and render.py print PDF name. content*.py byte-identical
  to core (diff -rq). Translation map: scratch-fanout-fr-en/map.json (293 literal entries,
  two-phase apply_map.py, count-verified before writing).
- Exercises 150 (10/15/18/18/17/18/12/42; A2 51 B1 76 B2 23). Registry vs core: only note
  fields and #150 writing key differ; all answer keys/stems identical.
- TO-FILL: 10 literal markers preserved verbatim (8 items, core KIT table): P2 La Poste
  2026-12-20; P3 cinema box office 2026-12-28; P4 PSG 2026-12-16, Coupe 2026-12-20,
  handball 2026-12-20, snow 2026-12-21, Top 14 2026-12-27; P6 budget 2026-12-17,
  chart-note Top 14 2026-12-27; P8 Q111 Top 14 2026-12-27. Grep: text.md 10, SVG 10, pdftotext 10.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-fr-en
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings (run in scratch copy)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL9-fr-en.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print> <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 85 <web> <out>  # see Measurements
```
text.md exported from SVG text runs in document order (method verified byte-exact against
core text.md body); header English. ABSTRACT.txt single line, no ASCII double quotes.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings. P1-headline ends
  y=1825/1812 (same as core, visually clear); P6-ex 2555/2560; P1-quiz 2557/2560.
  Fixes during build: g1 gloss shortened (P1 overflow), head_budget3 shortened to
  CHRISTMAS IN 3 SENTENCES (HEAD TOO WIDE), three bilingual box titles shortened
  (boxtitle DEFECT ×3 → 0). No content*.py change.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity re-hash unchanged.
- freeze.py diff core→edition: added CJK = 21 chars, all U+3000 fullwidth furniture
  separators, no CJK glyphs; removed strings are the French explanation layer only.
- p8.py compare: CLEAN, noted 121/150 both, missing=[] extra=0, keydiff=[150] (translated
  writing label). P8 answer min font 11.25 pt; last content bbox bottom 1971.4 pt / 2025 pt.
- occlusion_audit: 0 flags (selftest 6 classes fired). boxtitle_check: 38 titles,
  284 body lines, 0 DEFECT. spill_sweep: 33 boxes, 0 SPILL / 104 OBSERVE.
- pdftotext print vs web byte-identical (47,820 B), unchanged by JPEG passthrough.
- Print PDF 833,450 B after flate q80 (from 4,929,104 B), render mean-abs-diff worst page
  0.000173. Web PDF 411,132 B: q80 gave worst-page diff 0.000526 (>0.0005 gate), so web
  used q85 (worst 0.000141, mean 0.000032, text layer byte-identical) — deviation from
  brief q80 noted here for adjudication.
- pdffonts web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC subsets embedded
  (fullwidth separators); reader layer Latin (Newsreader), no tofu seen on cards.
- 8 cards viewed: no overflow/overlap/footer intrusion; images credited as core.
- Render lock claimed/released twice by this builder only; memory available ≥1,356 MB.

## Files & SHA256
- 2026-w52-fr-en.text.md — 47,243 B — c86841027354059de674586782756ebc6c3e3bc570e23c0893abbf026f6269eb
- La-Lucerna-VOL9-fr-en.pdf — 833,450 B — f7b4f669d21465402d649582f47fc3cea40e75e0f03e7cefd8a95c3515ff69cb
- La-Lucerna-VOL9-fr-en.web.pdf — 411,132 B — 5d68445ac291dbef1ccdc530199b8cc24d24395b90245db737faffc9126fe38f
- ABSTRACT.txt — 272 B — df1fec62d45bf57b840dabdba8184d2c2b5dd7c1f27b260cc32dac0ad2249b32

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
