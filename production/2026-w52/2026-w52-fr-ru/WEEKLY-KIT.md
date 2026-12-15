# WEEKLY-KIT — Le Lucerna · French Weekly VOL.9 · Russian (ru) explanations

- Target fr, reader native ru, slug fr-ru, week 2026-12-21–2026-12-27, VOL.9, 8 pages, A2–B2.
  Weekdays verified with `TZ='Europe/Paris' date -d`: 21 Mon … 25 Fri … 27 Sun;
  12 Dec Sat, 6 Jan 2027 Wed, 18 Apr 2027 Sun.
- Fan-out of core-fr. Core four SHA recomputed at start, all match dispatch:
  text 5a43705333a8aa4332a1b8a04b9629e6cc3ec08cf7e58ca8a044a896d7cb8760 (48,082 B);
  print c12a1c4652985b057e76843af38f3aa6ec2a8919edcfe0244a137ac844ec4ad7 (830,538 B);
  web d9731dd18103f7d9c96506e151340375e9d3aa520343e44bbadb411425b30099 (393,579 B);
  ABSTRACT f2734450f7a031c0bb89d7d78ec2454c370c47b363d1e642c87f8606d18bda3a (338 B).
- Reference edition: 2026-w51-fr-ru (same pair) — furniture, badge
  `ТЕКСТЫ НА ФРАНЦУЗСКОМ　ОБЪЯСНЕНИЯ НА РУССКОМ — ВЫПУСК ДЛЯ РУССКОЯЗЫЧНЫХ ЧИТАТЕЛЕЙ`,
  footer, page line `Страница {n} из {total}`, gloss prefix `Пояснение — `,
  _D5_READER ru, PDF naming La-Lucerna-VOL9-fr-ru.pdf followed from it.
- Only expl.py differs in content from core (309 keys, Russian native-written;
  stem_e1–e5 frozen French reformulation stems byte-identical; chart_note keeps
  [TO-FILL 2026-12-27]), plus svglib.py _D5_READER cjk→ru and render.py print PDF
  name. content*.py / bslib4.py / run.py / dump_reg.py byte-identical to core
  (diff -rq). 131 keys whose French source is byte-identical to the W51 core reuse
  the W51 fr-ru Russian value; 178 keys are new Russian translations; 11 reused
  headings adjusted (Russian half added where width allows, Russian-only where the
  bilingual form crossed the box/page edge). Translation map:
  scratch-fanout-fr-ru/map.json (299 literal entries, 320 replacements, two-phase
  gen_and_apply.py, count-verified on a copy before writing, round-trip parsed
  back to the exact target dict).
- Font routing: _D5_READER="ru" — sans Latin+Cyrillic in Noto Sans (Medium/Bold),
  French serif in Newsreader, serif Cyrillic runs in Noto Serif CJK SC (as W51
  fr-ru / W52 it-ru). pdffonts web: all embedded, subset, ToUnicode; no tofu on cards.
  Serif Cyrillic inter-word spaces measure ~5 px at 21.5 px (positive gap, no ink
  overlap; visually narrow in the mots lists — same mechanism as shipped W51 fr-ru).
- Exercises 150 (10/15/18/18/17/18/12/42; A2 51 B1 76 B2 23). Registry vs core:
  only note fields and #150 writing key differ; all answer keys/stems identical;
  6 formula notes identical to core.
- TO-FILL: 10 literal markers preserved verbatim (8 items, core KIT table): P2 La Poste
  2026-12-20; P3 cinema box office 2026-12-28; P4 PSG 2026-12-16, Coupe 2026-12-20,
  handball 2026-12-20, snow 2026-12-21, Top 14 2026-12-27; P6 budget 2026-12-17,
  chart-note Top 14 2026-12-27; P8 Q111 Top 14 2026-12-27.
  Grep occurrences: text.md 10, SVG 10, pdftotext print 10.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-fr-ru
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL9-fr-ru.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print> <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 85 <web> <out>  # see Measurements
```
text.md exported from SVG text runs in document order; header Russian.
ABSTRACT.txt single line, Russian, no ASCII double quotes (600 B).

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE.
  P1-headline ends y=1825/1812 (same as core, visually clear); P6-ex 2555/2560;
  P6-opinion 1289/1300; P1-quiz 2557/2560; P8-keys 2408/2560.
  Fixes during build (expl.py only): g1 gloss shortened to 6 lines (P1 overflow),
  box_senat shortened (P6-opinion), five headings shortened/Russian-only
  (HEAD TOO WIDE), four right-column box titles Russian-only + three mots glosses
  shortened (occlusion EDGE ×2 / boxtitle DEFECT ×8 → 0). No content*.py change.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity re-hash unchanged.
- freeze.py diff core→edition: added CJK = 23 chars, all U+3000 fullwidth furniture
  separators, no Han/Kana/Hangul; removed strings >55 chars are the French
  explanation layer only (badge, bridges, date lines, chart sub, courrier, writing
  instruction, answer-note fragments); no article text removed.
- p8.py compare: CLEAN, noted 121/150 both, missing=[] extra=0, keydiff=[150]
  (translated writing label). P8 answer min font 11.25 pt; last content baseline
  origin y=1913.5 pt, bbox bottom 1916.8 pt / 2025 pt (PyMuPDF, footer excluded).
- occlusion_audit: 0 flags (selftest 6 classes fired). boxtitle_check: 38 titles,
  391 body lines, 0 DEFECT. spill_sweep: 33 boxes, 0 SPILL / 113 OBSERVE.
- pdftotext print vs web byte-identical (56,213 B), unchanged by JPEG passthrough.
- Print PDF 1,121,538 B after flate q80 (from 5,217,191 B), render mean-abs-diff
  worst page 0.000137 (≤0.0005). Web PDF 674,171 B: q80 gave worst-page diff
  0.000524 (>0.0005 gate), so web used q85 (worst 0.000141, text layer
  byte-identical) — per dispatch instruction, noted here.
- 8 cards viewed: no overflow/overlap/footer intrusion/tofu; images credited as core.
- Render lock: claimed after contention (several LOCK-TIMEOUT rounds, no other
  lock touched), available 1,695 MB at claim, released own lock after render+webpdf.

## Files & SHA256
- 2026-w52-fr-ru.text.md — 55,797 B — 79dcac9d7cc956de20d02dc4e1713630eb0b8ff562486a425a2c4c670acc6616
- La-Lucerna-VOL9-fr-ru.pdf — 1,121,538 B — c6f94e169c8c14d98b52fe44ae3c3c6925e481ae11e31f1b6434a4c74405c172
- La-Lucerna-VOL9-fr-ru.web.pdf — 674,171 B — e2a52d95387251d3118c1661f248887d13a45a58facaa9145a901c486a031176
- ABSTRACT.txt — 600 B — e1248c18b41af4caa8eedbb29c4061c16ab21196f760846d82434dba1a4bea4c

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
Not published: no insert/commit/push, index.json and weekly-direct untouched.
