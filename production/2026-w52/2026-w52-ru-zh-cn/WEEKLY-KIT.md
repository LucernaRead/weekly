# WEEKLY-KIT — Lucerna · 俄语周报 VOL.9 · 简体中文讲解 (ru-zh-cn)

- Target ru, reader native zh-cn, slug 2026-w52-ru-zh-cn, week 2026-12-21–2026-12-27,
  VOL.9, 8 pages, A2–B2. Russian body frozen; explanation layer Simplified Chinese,
  native-written from the Russian core (never converted from zh-tw).
- Fan-out of core-ru (FINAL, proofread-round4-independent.md, whole round zero issues).
  Core four SHA recomputed at takeover, all match core KIT: text f8295e32…09f5 (74,591 B);
  print 4c965ecf…ae2 (596,250 B); web 15ea7954…ba (569,015 B); ABSTRACT 72a2bceb…dc (700 B).
- Takeover: predecessor builder was drained after translation + gates, before render.
  This builder ported the CJK -kern wrap measurement + Chinese kinsoku into svglib.py
  (fr-zh-cn / ru-zh-tw precedent; Latin/Cyrillic measurement unchanged, so Russian
  line-breaking is byte-identical to core), rebuilt (only p5/p7 SVG changed), re-ran all
  gates, rendered under the shared render lock, viewed 8 cards, wrote this KIT.
- Translation: scratch map.json 330 entries / 516 replacements, two-phase apply_map.py
  (count-verified on copies before writing). Source diff vs core is explanation lines only
  (content12 76/76, content34 86/86, content56 95/95, content7 49/49, content8 63/63,
  bslib4 footer/gloss/NOTE_RIGHT, render.py PDF name, svglib.py -kern/kinsoku above).
- Exercises 150 (10/18/18/18/18/18/12/38; A2 41 B1 84 B2 25). P8 note-set 150/150.
- TO-FILL: 19 markers preserved verbatim (core KIT list 1–19): grep text.md 19, SVG 19,
  pdftotext print 19. Fill before print per core KIT deadlines.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ru-zh-cn
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
# render under render.lock.d tight poll + memory gate (available >= 500 MB):
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # cards/ + print PDF (raw)
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py <print-raw> <print-q80> --quality 80
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> Lucerna-VOL9-ru-zh-cn.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py <web-raw> Lucerna-VOL9-ru-zh-cn.web.pdf --quality 80
/home/hatch/workspace/weekly-git/tools/venv/bin/python ru_textmd.py . 2026-w52-ru-zh-cn.text.md "Lucerna 俄语周报 VOL.9 · 新年倒数周：圣诞树已立，假期未到 · 正文俄语，讲解简体中文"
```
ABSTRACT.txt: Simplified Chinese single line, no ASCII double quotes (511 B).

## Measurements (2026-12-15, final build)
- run.py RC 0, FLOW OVERFLOW / HEAD TOO WIDE = 0, TOTAL 150. Only flow change vs
  predecessor build: P7-a2 ends y=1190/1560 (kinsoku pull, one line).
- check_core: golden 8 ×2, BAD 0, gloss fails 0, same-baseline collisions 0.
  Orphan scan 6 entries, all adjudicated false positives: closing-punctuation text
  runs at x=1493.9–1733.1 (mid/end of line, column starts 1461.5), i.e. Cyrillic→CJK
  run boundaries, not line starts. The one true orphan (p5) was fixed by kinsoku (7→6).
- freeze.py diff core→edition: added CJK 2,398 chars (Simplified Chinese explanation
  layer; --strict-cjk applies to zh/ja targets only, not here); removed strings are the
  Russian explanation layer only; added Latin 73 strings are furniture/answer-key labels.
- p8.py compare: CLEAN, noted 150/150 both, missing=[] extra=0, keydiff=[].
  P8 answer min font 9.75 pt; last content bbox bottom 1920.9 pt / 2025 pt (footer rule 1947 pt).
- occlusion_audit: selftest OK (6 planted classes fired), 0 flags. boxtitle_check:
  97 titles, 822 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep:
  39 boxes, 0 SPILL / 187 OBSERVE.
- CJK layering: _D5_READER="cjk", SC face auto-indexed; pdffonts shows only
  NotoSerifCJKsc / NotoSansCJKsc for Chinese, Noto Serif (Medium/Bold/Italic) for
  Cyrillic serif, Noto Sans for Cyrillic sans, Newsreader for Latin, UnifrakturMaguntia
  masthead; all embedded/subset/unicode. Cyrillic runs measured unkerned in Noto Serif
  (_run_w single-char advances); CJK wrap measured with -kern.
- Seam scan (PyMuPDF char bboxes, web PDF): 62 CJK↔Latin/Cyrillic seams, 4 negative,
  min gap -0.06 pt (CJK punctuation cells p7/p8, bbox rounding; no ink overlap on cards).
- pdftotext print vs web byte-identical (63,635 B each), unchanged by flate q80 + font_dedup.
- Print PDF 1,044,674 B, 8 pages 1462.5×2025 pt: raw 4,739,094 B → flate q80 2,369,202 B
  → font_dedup 1,044,674 B (44.1%); render mean-abs-diff vs raw worst page 0.000061.
  Note: above the 1 MB guide (Cyrillic + CJK subsets; ru-zh-tw print is 1,130,626 B).
- Web PDF 957,003 B: raw webpdf 1,738,396 B → flate q80 957,003 B; render diff vs raw
  worst page 0.000363 (p1), all pages ≤0.0005 gate.
- 8 cards viewed in full: no overflow/overlap/footer intrusion/clipped text; badge
  正文俄语　讲解简体中文 on P1 strip, footer pairing + 第N版／共8版 every page;
  images credited as core (P1/P2 Retired electrician CC0, P7 Bilibin 1932 PD).
- Render lock claimed 2026-12-15 12:29 UTC after tight poll, MemAvailable 960 MB at
  render, 1,108 MB at webpdf, 829 MB at flate; own lock released. Other holders' locks
  never touched (one stale lock, owner pid dead >30 min, was cleared by another agent).

## Files & SHA256
- 2026-w52-ru-zh-cn.text.md — 68,941 B — 7cfdc6f076ad3eaa28c35549b5a555a6b2816176beb380a756c488cdc5cb7282
- Lucerna-VOL9-ru-zh-cn.pdf — 1,044,674 B — 88502e768be97370cda200759369bd3f0e1751839f83523028a2344ba273793d
- Lucerna-VOL9-ru-zh-cn.web.pdf — 957,003 B — 60752bfdb131350286ce7f1c7907d658160f84b7368b9453b3475a7fbc7e99e7
- ABSTRACT.txt — 511 B — 18664fa231fbec0f85820b9e1f3ba7dcc3b614a1168f844173e1d8e928352980

## Proofread
proofread-round1.md: builder self-check (not independent, not FINAL), with takeover
addendum. Awaiting independent proofread. No insert/commit/push; index.json untouched.
