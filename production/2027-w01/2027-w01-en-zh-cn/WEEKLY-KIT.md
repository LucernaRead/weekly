# WEEKLY-KIT — 2027-w01-en-zh-cn (VOL.11)

Builder self-check complete; **not FINAL** — independent proofreader decides.
Not inserted, not published, no git, `index.json` untouched.

## Spec
- Target en, reader native zh-cn. English core frozen verbatim; explanation
  layer native Simplified Chinese (glosses with definitions, instructions,
  captions, furniture, answer notes, Readers' Corner disclosure).
  Masthead pairing badge visible P1: 英语正文　简体中文讲解 — 给简体中文读者的版本;
  footer every page 英语正文　简体中文讲解. Simplified/Traditional independent:
  written natively, zh-tw never consulted, traditional-sample scan 0 hits.
- Issue 2027-01-04–01-10, VOL.11, 8 pages, 150 exercises
  (P1 10/P2 17/P3 18/P4 18/P5 18/P6 18/P7 12/P8 39; A2 60/B1 68/B2 22).
  Model text 92 words (core). Headline "The First Monday", word term.
- ABSTRACT Simplified Chinese single line, no ASCII double quotes,
  frame 150道以本周话题为素材的练习.

## Core (read-only)
- text 51,796 B `22b450cb2ebce7147e8920351ee3bb312ab2d621d8f2c7a4c528c4a9b882ff6e`
  (Q115 key wears, verified in source/text/P8 card)
- print 733,808 B `6c9148c3f089cff5af8caccdf9efe6b146ef4012e0afef43a56d5776210843a7`
- web 340,613 B `6fc15350ce3cf3c4963ef914c82c0fc777f0b5d0cdaeaf4bdf845790d3368f46`
- ABSTRACT 425 B `55cab0d70f67337aed5df2cf4ca067efeaf0f655782e767246a7d1ae466a482b`
- Trend/facts: core KIT + hidden_files/w01/trend-en.md; no new facts.
  Weekdays re-verified `date -d` Europe/London (Jan 3 Sun, 4 Mon, 5 Tue,
  6 Wed, 7 Thu, 8 Fri, 10 Sun, 25 Mon).

## This edition four SHA-256
- text `2027-w01-en-zh-cn.text.md` 59,327 B
  `e2d4284a5028544954edcf3903398f2835ac84ba3c79b2700f737fd5e0e1eb27`
- print `The-Lucerna-VOL11-en-zh-cn.pdf` 871,907 B
  `a35bcf2d39b1eecfbc3c2452f7fc0bace51d2ae48bfb8726edf42437664d44ce`
- web `The-Lucerna-VOL11-en-zh-cn.web.pdf` 661,379 B
  `567b76958afd5501209dc265327a253696c3389e91c2fccd66c0934656108900`
- ABSTRACT `ABSTRACT.txt` 491 B
  `06a8d3513d58472159a6ee32e75a3e8d7aece1204a46ebb41afd8f5e46c306d4`

## Build / reproduce
Python `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Core copied to edition dir; Chinese layer via scratch
`hidden_files/w01/scratch-fanout-en-zh-cn/map.json` (173 count-asserted
literal entries, 344 replacements) + `apply_map.py` (two-phase
verify-then-write; .py sources never edited with write/edit tools).
`svglib.py` ported verbatim from W53 en-zh-cn (SC faces only,
_D5_READER="cjk", kern-off measure, kinsoku, D2 trailing-space,
Latin→CJK junction pad). One layout patch in content8.py: printed-note
set explicit (core's 76 numbers; len<=12 rule is English-length based).
Build in scratch `build/` copy (run.py never run in edition dir):
run.py TOTAL 150, MODEL 92, zero FLOW OVERFLOW / HEAD TOO WIDE warnings;
dump_reg 150; scratch export_text_fanout.py → text.md; svg/cards/PDF
synced back. Render under `tools/render.lock.d` (atomic mkdir,
owner fanout-en-zh-cn-w01, 2026-12-28T20:15:35Z, available 2295MB ≥500MB,
own lock released): render.py cards+print raw, tools/webpdf.py,
flate_to_jpeg --quality 80 both PDFs, font_dedup.py on print
(1,838,166 → 871,907 B). Raws/logs in scratch.

## Measurements & gates
- freeze baseline: 8/8 core SVGs byte-identical, core integrity OK.
- freeze diff: added CJK 2,129 chars = Simplified Chinese explanation;
  added Latin 329 strings = rewrap fragments. Source-level: added string
  literals with no CJK = only `n` (f-string fragment); core untouched.
- p8.py compare vs core: CLEAN, 76=76 noted, missing=[] extra=0
  uncertain=[] keydiff=[150] (writing key translated).
- occlusion_audit: selftest OK (all classes fired), 0 flags.
- boxtitle_check: 30 titles, 311 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep: 46 boxes, 0 SPILL (208 OBSERVE).
- pdftotext print = web byte-identical, 48,937 B each (>0), also
  identical to both raws; TO-FILL 6 in text/print/web; 8 pages both,
  1462.5×2025 pt.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto
  Serif/Sans CJK **SC only, no TC/JP/KR**, emb=yes throughout.
- P8 answers last baseline y=2558.78 (SVG units, footer excluded,
  same as core); minimum answer font 15 SVG units = 11.25 pt.
- All 8 cards viewed in full: clean, badge/kicker/footer fit, glosses
  carry Chinese definitions (none bare), no overflow/overlap/footer
  intrusion, CJK↔Latin seams clean, no tofu.

## TO-FILL (6 markers, carried from core; no answer depends)
- T1 darts final (P1+P4, due Jan 3), T2 FA Cup results (P4, Jan 11),
  T3 hockey medal results (P5, Jan 5), T4 Honours 2027 (P6),
  T5 Melbourne Test result (P6, Dec 30). Boxes verbatim English (core).

## Proofread record
Builder self-check round 1 (proofread-round1.md): full Chinese layer
(493 lines) vs core, all 150 registry answers, 8 cards, dates, TO-FILL;
zero defects found. **Not self-certified FINAL.**
No insert, no commit, no push, index.json untouched.
