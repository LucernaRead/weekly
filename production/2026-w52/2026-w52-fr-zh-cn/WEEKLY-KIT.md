# WEEKLY-KIT — Le Lucerna · 法语周报 VOL.9 · 简体中文讲解 (fr-zh-cn)

- Target fr, reader native zh-cn, slug fr-zh-cn, week 2026-12-21–2026-12-27, VOL.9, 8 pages, A2–B2.
- Fan-out of core-fr (FINAL, proofread-round3-independent.md, whole round zero issues).
  Core four SHA recomputed at takeover, all match dispatch: text 5a437053…8760 (48,082 B);
  print c12a1c46…ad7 (830,538 B); web d9731dd1…099 (393,579 B); ABSTRACT f2734450…da3a (338 B).
- Takeover: predecessor builder was drained after translation + gates; this builder verified
  its work, rendered, compressed, viewed 8 cards, wrote KIT/SYNC/proofread. No re-translation.
- Only expl.py differs from core in content (309 keys, Simplified Chinese native-written;
  stem_e1–e5 frozen French reformulation stems byte-identical; chart_note keeps
  [TO-FILL 2026-12-27]), plus svglib.py (-kern CJK measurement + Chinese kinsoku port,
  _D5_READER cjk, SC faces) and render.py print PDF name. content*.py byte-identical to
  core (diff -rq). Translation map: scratch-fanout-fr-zh-cn/map.json (two-phase apply_map.py,
  count-verified before writing; scratch cleaned after delivery per dispatch).
- Exercises 150 (10/15/18/18/17/18/12/42; A2 51 B1 76 B2 23). Registry vs core: only note
  fields and #150 writing key differ; all answer keys/stems identical.
- TO-FILL: 10 literal markers preserved verbatim (8 items, core KIT table): P2 La Poste
  2026-12-20; P3 cinema box office 2026-12-28; P4 PSG 2026-12-16, Coupe 2026-12-20,
  handball 2026-12-20, snow 2026-12-21, Top 14 2026-12-27; P6 budget 2026-12-17,
  chart-note Top 14 2026-12-27; P8 Q111 Top 14 2026-12-27. Grep: text.md 10, SVG 10, pdftotext 10.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-fr-zh-cn
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
# render under render.lock.d tight poll + memory gate (available >= 500 MB):
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # cards/ + print PDF (raw)
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw> <print-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> La-Lucerna-VOL9-fr-zh-cn.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 85 <web-raw> La-Lucerna-VOL9-fr-zh-cn.web.pdf  # see Measurements
```
text.md exported from SVG text runs in document order (method verified byte-exact against
core text.md body); header Simplified Chinese. ABSTRACT.txt single line, no ASCII double quotes.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings. P1-headline ends
  y=1825/1812 (same as core, visually clear); P6-ex 2555/2560; P1-quiz 2557/2560.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity re-hash unchanged.
  freeze.py diff core→edition: added CJK 2,483 chars (Simplified Chinese explanation layer);
  removed strings are the French explanation layer only.
- p8.py compare: CLEAN, noted 121/150 both, missing=[] extra=0, keydiff=[150] (translated
  writing label). P8 answer min font 11.25 pt; last content bbox bottom 1971.7 pt / 2025 pt.
- occlusion_audit: 0 flags (selftest 6 classes fired; re-run at takeover). boxtitle_check:
  42 titles, 398 body lines, 0 DEFECT. spill_sweep: 33 boxes, 0 SPILL / 118 OBSERVE.
- pdftotext print vs web byte-identical (47,231 B, sha256 f8afbb37…), unchanged by JPEG
  passthrough and font_dedup.
- Print PDF 997,991 B (<1 MB): raw 6,379,561 B → flate q80 2,283,908 B → font_dedup
  (Noto Sans/Serif CJK SC subsets merged) 997,991 B; render mean-abs-diff worst page 0.000137.
- Web PDF 755,038 B: raw 1,790,634 B; q80 worst-page diff 0.000524 (>0.0005 gate), so web
  used q85 (worst 0.000141, mean 0.000032, text layer byte-identical) — deviation from
  brief q80 noted here for adjudication.
- pdffonts: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC embedded subsets
  (reader layer SC face, Latin in Newsreader); no tofu on cards. CJK↔Latin junctions checked
  on all 8 cards: no negative gaps (-kern measurement port).
- 8 cards viewed: no overflow/overlap/footer intrusion; badge pairing visible P1,
  footer pairing every page; images credited as core.
- Render lock: tight poll (1 ms) claimed 2026-12-14 20:17 UTC, available 1,502 MB;
  render+webpdf+flate done in one claim, own lock released. Earlier claims by other
  builders never touched.

## Files & SHA256
- 2026-w52-fr-zh-cn.text.md — 47,139 B — 1bdba0fce754ee31d9a52b27c122c2533d03a266935f414d983b7dd97aff0f02
- La-Lucerna-VOL9-fr-zh-cn.pdf — 997,991 B — c9f3e76c26486b41fe3d04492a2200fdb8e43cc2122a238b0df793a9ae197425
- La-Lucerna-VOL9-fr-zh-cn.web.pdf — 755,038 B — 68e42590097321a88557c0fcc3c4a281cd64ecdcd91216d1dc2f6a5b7c50062a
- ABSTRACT.txt — 292 B — 8bd126707c3ee323bd678a1c2f2b398798450a9f6e21508fb3472385f921b1b5

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
