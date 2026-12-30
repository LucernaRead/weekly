# WEEKLY-KIT — 2027-w01 ru-zh-tw (VOL.11)

Builder self-check only. NOT FINAL — independent proofread still required.
Not published: no insert, commit, push, or index.json change by this builder.

## Spec
- Target Russian (ru) × reader Traditional Chinese (zh-tw, Taiwan usage).
  Week 2027-01-04–01-10, 8 pages, 150 exercises (P1 10, P2 18, P3 18,
  P4 18, P5 18, P6 18, P7 12, P8 38; A2 41 / B1 84 / B2 25).
  By type: 填空 54, 選擇 55, 配對 20, 組句 12, 改寫 4, 換句話說 4, 寫作 1.
  Model text 81 words (core).
- Lead (core): «Рождество в четверг: тихая неделя каникул». Word: сочельник.
- Russian core layer frozen verbatim; explanation layer native Traditional
  Chinese written from the Russian core — the zh-cn edition was not
  consulted or converted. Every gloss/word entry carries a Traditional
  Chinese definition. Masthead badge visible P1 （俄語正文　繁體中文講解）
  and footer every page （第n版／共8版）.
- ABSTRACT.txt: Traditional Chinese single line, no ASCII double quotes,
  frame 「150道以本週話題為素材的練習」.

## Core (read-only) four SHA-256, re-hashed and matched
- text 71,519 B `4fc7d22514922f479907944b9b1c555e7cc1664b372f553e2cd55f0c134ccb4e`
- print 523,744 B `f26197bddd3365b2829a295c77687dfc12c3ab772828a210b8bc378029b6f0bf`
- web 564,865 B `33f85d54e39dcc9b4401203f67a16060cdf5b7eedbf62e5acdc3c34af43c6fc6`
- ABSTRACT 591 B `0eae913327cd05e858044970aabf76bc4ca10c25483d3c6ce28479def400377b`
- Facts/trend: core KIT + `hidden_files/w01/trend-ru.md`; no new facts.
  Weekdays re-verified `date -d` Europe/Moscow (Jan 4 Mon, 7 Thu,
  10 Sun, 11 Mon, 14 Thu). Assets identical to core (`diff -rq` clean):
  redsquare_snow.jpg, rink_bolotnaya.jpg (CC0), morozko.jpg (Bilibin 1932,
  public domain), moth SVG.

## This edition four SHA-256
- text `2027-w01-ru-zh-tw.text.md` 66,469 B
  `df24d47e4ac30a369e6bcc532225cadb83c6cc1061a8ef4dd21c259797db8235`
- print `Lucerna-VOL11-ru-zh-tw.pdf` 860,582 B
  `2d65b79d19833eebf3618ae6136cdd99b309c8e45b2260f0a601471c090771d3`
- web `Lucerna-VOL11-ru-zh-tw.web.pdf` 1,010,949 B
  `1def2273f2c908bfb0ccbb13db5299e3c6ce3aabc223e7a1031c253513552d00`
- ABSTRACT `ABSTRACT.txt` 535 B
  `2f1b45ed5bc66d460954c69abcf0ee4eee1752c6dda65599091ba70b28f0b505`

## Build / reproduce
Python `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Core sources copied to edition dir; Traditional Chinese layer via scratch
`hidden_files/w01/scratch-fanout-ru-zh-tw/map.json` (285 count-asserted
literal entries, 471 replacements) + `apply_map.py` (two-phase
verify-then-write; .py sources never edited with write/edit tools).
`svglib.py`: CJK face SC→TC (TTC index lookup by TC name + family names
Noto Serif/Sans CJK TC), `_D5_READER="cjk"` kept, Chinese kinsoku
(_NO_START/_NO_END) added to wrap, D1 leading-space fix retained.
Built in scratch copy (`scratch-fanout-ru-zh-tw/build`), not edition dir:
`run.py`, `dump_reg.py`, `ru_textmd.py . 2027-w01-ru-zh-tw.text.md
"VOL.11 · 俄語正文 · 繁體中文講解"`.
Render under `tools/render.lock.d` (atomic mkdir, owner
`fanout-ru-zh-tw-w01`, 2026-12-28T21:01:16Z, available 1225 MB, own lock
released): `render.py` cards+print raw, `tools/jpeg_passthrough.py`,
`tools/font_dedup.py`, `tools/webpdf.py svg`,
`tools/flate_to_jpeg.py --quality 80`. Raws/logs in scratch.

## Measurements & gates
- run.py rc 0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE.
- check_core.py: GOLDEN 8 all ×2, BAD 0, gloss fails 0, orphan
  line-starts [], same-baseline collisions 0, P8 svg text chars 7552.
- freeze baseline: 8/8 core SVGs byte-identical, core integrity OK.
- freeze diff: added CJK 2,373 chars = Traditional Chinese layer; added
  Latin strings 61 adjudicated as digits/rewrap fragments/retained
  credit line; no core article/stem/key removed beyond explanation layer.
- p8.py compare vs core: CLEAN, 150=150 noted, missing=[] extra=0
  uncertain=[] keydiff=[].
- Registry vs core (dump_reg): n/page/level/key 150/150 identical except
  Q150 key label translated （開放題，範例在下方）.
- occlusion_audit: selftest OK (all classes fired), 0 flags.
- boxtitle_check: 76 titles, 826 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep: 34 boxes, 184 candidates, 0 SPILL.
- pdftotext print = web byte-identical, 61,130 B each; raw print/web
  text layers also byte-identical after compression; TO-FILL 6 in
  text/print/web; both PDFs 8 pages, 1462.5×2025 pt.
- pdffonts print/web: Noto Serif/Sans (Cyrillic) + Newsreader +
  UnifrakturMaguntia + Noto Serif/Sans CJK **TC only**, no SC/JP/KR.
- Web flate q80 render mean-abs-diff vs web-raw worst 0.000481 ≤ 0.0005
  (72 dpi). Print A4×150 PPI image cap per SOP (text layer identical).
- P8 answers: last answer (150) baseline y=2230.77 SVG units
  (1673.1 pt; footer rule 1947 pt); minimum answer font 9.75 pt.
- Simplified-character probe on reader layer: none (hits only in core
  code comments). All 8 cards viewed full-page: clean, badge visible,
  no overflow/overlap/footer intrusion, no tofu, CJK↔Cyrillic seams clean.

## TO-FILL (6 markers, carried verbatim from core; no answer depends)
1. P2 official Moscow transport schedule night 6–7 Jan.
2. P3 four films' box office 1–10 Jan.
3. P4 scores of matches 4–10 Jan (article).
4. P4 table: weather/ice 9–10 Jan.
5. P4 table: scores of matches 4–10 Jan.
6. P4 note: scores of matches 4–10 Jan.

## Not done
No insert/commit/push/index.json; independent proofread not done (by
design); TO-FILL not filled; scratch not cleaned.

## Fix after independent proofread round2 (builder fix, NOT FINAL)
See `FIX-LOG.md`: 4 P8 gloss-context fixes (Q34/Q36/Q39/Q60) + digit-space
fix (81個詞/H區), explanation layer only, core frozen, TO-FILL 6 kept.
Rebuilt in scratch `hidden_files/w01/scratch-fix-ru-zh-tw/` under render
lock (owner `fix-ru-zh-tw-w01`, avail 810 MB, own lock released); all
gates re-run (see FIX-LOG). Independent re-proofread still required.
