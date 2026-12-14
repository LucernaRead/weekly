# WEEKLY-KIT — Le Lucerna · French Weekly VOL.9 · Spanish (es) explanations

- Target fr, reader native es, slug fr-es, week 2026-12-21–2026-12-27, VOL.9, 8 pages, A2–B2.
- Fan-out of core-fr (FINAL, proofread-round3-independent.md, whole round zero issues).
  Core four SHA recomputed at start and end, all match dispatch: text 5a437053…8760 (48,082 B);
  print c12a1c46…ad7 (830,538 B); web d9731dd1…099 (393,579 B); ABSTRACT f2734450…da3a (338 B).
- Reference edition: 2026-w51-fr-es (same pair) — furniture, badge, gloss prefix `Nota — `,
  footer `TEXTO EN FRANCÉS　EXPLICACIONES EN ESPAÑOL`, `Página {n} de 8`, `VOL. 9　N.º 9`,
  _D5_READER latin, PDF naming La-Lucerna-VOL9-fr-es.pdf followed from it.
- Only expl.py differs from core (309 keys, Spanish native-written; stem_e1–e5 frozen French
  reformulation stems byte-identical; chart_note keeps [TO-FILL 2026-12-27]), plus
  svglib.py _D5_READER cjk→latin and render.py print PDF name. content*.py byte-identical
  to core (cmp). Translation map: scratch-fanout-fr-es/map.json (299 literal entries,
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
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-fr-es
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings (run in scratch copy)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL9-fr-es.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print> <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 85 <web> <out>  # see Measurements
```
text.md exported from SVG text runs in document order; header Spanish. ABSTRACT.txt single
line, no ASCII double quotes. Dates/weekdays verified with `TZ='Europe/Paris' date -d`
(2026-12-21 Monday, 2026-12-25 Friday, 2026-12-27 Sunday).

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings. P1-headline ends
  y=1825/1812 (same as core, visually clear); P6-ex 2555/2560; P1-quiz 2557/2560.
  Fixes during build (boxtitle DEFECT ×2 → 0, no content*.py change): head_mots_tennis
  `LES MOTS DU SPORT　DEPORTE` → `MOTS DU SPORT　DEPORTE` (+2.5 px over);
  mots_photo séance line → `une séance — una sesión de cine` (+38.5 px over).
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity re-hash unchanged.
- freeze.py diff core→edition: added CJK = 17 chars, all U+3000 fullwidth furniture
  separators, no CJK glyphs; removed strings are the French explanation layer only.
- p8.py compare: CLEAN, noted 121/150 both, missing=[] extra=0, keydiff=[150] (translated
  writing label). P8 answer min font 11.25 pt; last content bbox bottom 1914.4 pt / 2025 pt
  (footer 1971.4 pt), measured with PyMuPDF.
- occlusion_audit: 0 flags (selftest 6 classes fired). boxtitle_check: 39 titles,
  289 body lines, 0 DEFECT. spill_sweep: 33 boxes, 0 SPILL / 108 OBSERVE.
- pdftotext print vs web byte-identical (48,879 B, sha256 44f92f17…), unchanged by JPEG
  passthrough (fat/thin both).
- Print PDF 833,979 B after flate q80 (from 4,929,633 B), render mean-abs-diff worst page
  0.000137. Web PDF 411,672 B: q80 gave worst-page diff 0.000524 (>0.0005 gate), so web
  used q85 (worst 0.000141, mean 0.000032, text layer byte-identical) — deviation from
  brief q80 noted here per dispatch allowance.
- pdffonts web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC subsets embedded
  (fullwidth separators); reader layer Latin (Newsreader), no tofu seen on cards.
- 8 cards viewed: no overflow/overlap/footer intrusion; images credited as core.
- Render lock claimed after 16 tries (5 s poll), released by this builder only;
  memory available 987 MB at claim (≥500 MB gate).

## Files & SHA256
- 2026-w52-fr-es.text.md — 48,328 B — ee0191c73297cc78537f29f62684ed98a165b7e365a1ba88f1ef7dabba18f291
- La-Lucerna-VOL9-fr-es.pdf — 833,979 B — b49587516a67900ec129baf0006ab028f6a0b21bbfceac7004970bbb9d495c1d
- La-Lucerna-VOL9-fr-es.web.pdf — 411,672 B — 5034382865bef4f646e3e090b2ad9a0630a0a934d048042b6dfe6f8fbbcb2c0f
- ABSTRACT.txt — 331 B — 2fec19ce655a414e8e161a7d648585eff635340a894c049d7b56a602db24eb57

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
