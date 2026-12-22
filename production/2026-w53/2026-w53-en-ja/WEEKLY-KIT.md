# WEEKLY KIT — W53 en-ja (The Lucerna 英語週刊 VOL.10)

English core frozen from core-en; Japanese explanation layer only.
Week 2026-12-28–2027-01-03. Headline: "One Night, Four Midnights".
8 pages, 150 exercises (P1 10 / P2 17 / P3 18 / P4 18 / P5 18 /
P6 18 / P7 12 / P8 39; A2 60 / B1 68 / B2 22), MODEL 94 words,
P8 noted set 73/150.
Types: 選択問題45 文の完成33 言葉のマッチング20 書き換え16
ゴールデンセンテンスの空欄8 空欄補充8 グラフ読解6 対話5
間違い直し4 言い換え4 ライティング1.

Insert seed (frontmatter, not done by builder):
excerpt "On Thursday, December 31, four cities count down to midnight.
Auckland goes first: lights on the Sky Tower from 9 p.m., then
fireworks at midnight, in summer."; exercises=150.

## Core (core-en, independent proofread round 6 FINAL; recomputed)
- text `b3017ca033cb22ccaeb0e59f5b992ed4a7b33e01677950deab3a9e3f8852bb7a` 52,945 B
- print `eeff342733a754232d8f0cfebf7b26e3a52a5b651ffc0d3813238982a5a1d4f5` 805,937 B
- web `b35354524bed46964e15b531fb5b1aca67c1bf5b4774795b21cba756af4d4432` 355,971 B
- ABSTRACT `9b8e281abf634a431165a3a0992ea775e7d008ba4f4da4d39189f23fec7f3b45` 467 B

Core explanation language is English; this edition rewrites the whole
explanation layer natively in Japanese. English article text, headlines,
exercise stems, options, keys, layout, images and TO-FILL boxes are
inherited from the frozen core.

## Japanese furniture source
W52 en-ja (`production/2026-w52/2026-w52-en-ja/`), inherited verbatim
where the slot is the same and VOL advanced 9 -> 10: 英語週刊,
footer "The Lucerna　英語週刊 VOL.10　英語テキスト　日本語解説",
"{n} / {total} ページ", gloss prefix "注 — ", kicker second half
トップ記事, subtitle "英語テキスト　日本語の解説 — 日本語読者のための版",
exercise type/instruction names, Japanese-style dates and times.
The writing prompt uses the W52 *-ja published form
"正解は一つではありません。モデル文は下記。" for
"no single correct answer".

## Edition deliverables (measured)
- `2026-w53-en-ja.text.md` `807e2f72253bc43822eba6a24c009ef2ba3db68c4a9a1d2a934653f3923161cb` 67,647 B
  first line: `# The Lucerna — 英語週刊 VOL.10 (2026-W53, 2026年12月28日–2027年1月3日)`
- `The-Lucerna-VOL10-en-ja.pdf` (print) `eab567588af8bbb7a5e0c4267f1accecb78c9123d66bfbb5c67d53bfe7192dcf` 983,824 B
- `The-Lucerna-VOL10-en-ja.web.pdf` (web) `9ddafa8c6ccd14b43d7dd0f501a627f1cfaca44b8c74ea29d416f8c6c5c6b484` 806,755 B
- `ABSTRACT.txt` `cbe39e17a766c2d3d4ab9f6332faf01519cd0385cec98c0ad4357c5b8f4dbc10` 598 B
  (Japanese, single line, no ASCII quotes; exercise frame
  「今週の話題を素材にした150問の練習」)
- sources (run.py, content12/34/56/7/8.py, bslib4.py, svglib.py,
  dump_reg.py, render.py), assets/ (7 JPG + lucerna-moth.svg;
  wembley.jpg copied unused as in core), svg/ 8 files,
  cards/ 8 PNG (10,385,721 B total).

## TO-FILL (8 boxes, verbatim from core, same order; no answer depends on them)
- T1/T2 (P1), T7 (P1), T2 (P3), T1 (P4), T6/T7 (P4), T3/T4 (P4),
  T5 (P5), T8 (P6).
- T1 Boxing Day Premier League scores; T2 Christmas Number One;
  T3 Melbourne Test; T4 Sydney–Hobart; T5 Canada v Switzerland
  World Juniors; T6 darts third round; T7 darts final;
  T8 New Year Honours 2027 names/total.
- Counted in text export, print text layer and web text layer: 8 each.
  Nothing pre-written.

## Build / gates (all measured on final build)
- Translation map: scratch `map.json`, 186 entries, 354 replacements,
  two-phase count-verified quoted-literal replacement; counted map in
  scratch `map-counted.json`. Later caption/junction fixes were applied
  by exec Python replace scripts with count assertions.
- run.py TOTAL 150, MODEL 94, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE. Flow ends include P1-headline y1756/1828,
  P2-feature y1303/1500, P3-main y2302/2560, P4-main y2269/2560,
  P5-main y2426/2560, P6-main y2526/2560, P7-main y2503/2560,
  P8-battery y1476/1555, P8-keys y2552/2560.
- Freeze baseline 8/8 byte-identical; core SVG integrity unchanged.
  Freeze diff rc=0: added CJK 3,406 chars (Japanese explanation layer,
  expected), added Latin 309 strings (run fragments at CJK boundaries
  and rewrap fragments, adjudicated). Removed strings inspected page
  by page: explanation/furniture/notes and P8 key rewrap fragments
  only; no core article, headline, stem or key removed.
- P8 compare CLEAN: core noted 73, edition noted 73, missing=[],
  extra_count=0, uncertain=[], keydiff=[]. Q150 key kept as frozen
  English "open question — see the writing box; model text in the
  box"; its note is Japanese 「内容ポイントで採点」.
- Occlusion audit 0 flags; selftest planted classes BOXTITLE / COVER /
  EDGE / FOOTER / LINEX / TEXTX fired, clean controls silent.
- boxtitle_check: 29 titles, 320 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal.
- spill_sweep: 45 boxes, 221 candidates, 0 SPILL, 221 OBSERVE.
- Registry: 150 entries; page counts 10/17/18/18/18/18/12/39;
  levels A2 60 / B1 68 / B2 22; keys, levels and pages match core;
  note print-status flips [].
- SVG font-family census: Newsreader 2164, Noto Sans CJK JP 563,
  Noto Serif CJK JP 297, UnifrakturMaguntia 1 — JP face only,
  no SC/TC/KR.
- Golden sentences: all 8 occur exactly twice in the text export.
- Dates/weekdays verified with `date -d` in Europe/London:
  Dec 21 Mon, Dec 25 Fri, Dec 26 Sat, Dec 28 Mon, Dec 29 Tue,
  Dec 30 Wed, Dec 31 Thu, Jan 1 Fri, Jan 2 Sat, Jan 3 Sun,
  Jan 4 Mon, Jan 5 Tue.
- Gloss headwords checked present in the text export, including
  countdown, fireworks, vantage point, resolution, Hogmanay, fixture,
  honour and service.
- Reader surface contains no SOP/proofread/geometry/freeze/scratch
  internal semantics; only the inherited TO-FILL markers remain.

## Japanese typesetting fixes found in builder QC
- CJK faces use the JP layer (index 0); explanation text is not set in
  a single face defaulting to Simplified Chinese. Kinsoku wrap rules
  are active in svglib.py.
- P4 caption was reworded so a line does not begin with ・; P1 caption
  was shortened to avoid splitting ライトアップ across lines.
- Latin-to-CJK junctions were zoom-checked, especially all P8 printed
  notes. CairoSVG draws Newsreader about 2.2% wider than the PIL
  advance used for run placement, which initially overstruck the last
  Latin glyph before Japanese notes (for example matches+は and
  Thursday.+大晦日). svglib.py now measures runs kern-off and adds a
  2.5% Latin-run-width pad only at non-space Latin->CJK boundaries,
  in both text_w and Page.text. Final P8 zoom check is clean:
  matchesは, Thursday.(大, fireworksは, warm.(想像,
  Westminster.(自分, Sunday (決勝.

## Render record
Final render driver: scratch `render_driver.sh`, log `render3.log`.
Lock `/home/hatch/workspace/weekly-git/tools/render.lock.d` claimed by
atomic mkdir after 0 waits, owner
`en-ja-builder 2026-12-22T01:06:03Z pid=71983`, available memory
1,711 MB at claim (>=500 MB). Owner verified before rendering and
before release; only own lock released; no other lock touched.
Earlier renders in the same session also waited for other builders'
locks rather than touching them.
Inside lock: render.py (8 cards + print raw 10,168,533 B) and
webpdf.py from svg/ (web raw 1,709,280 B, 483 distinct chars,
families Newsreader / Noto Sans CJK JP / Noto Serif CJK JP /
UnifrakturMaguntia). Outside lock: print flate_to_jpeg q80 ->
6,239,441 B -> font_dedup -> 983,824 B; web flate_to_jpeg q80 ->
806,755 B. Raw PDFs and q80 print intermediate kept in scratch.
- pdftotext print vs web byte-identical, also identical to print raw:
  53,658 B each, non-empty; TO-FILL count 8 in print and web.
- Render diff raw vs final (PyMuPDF 100 dpi mean-abs): print worst
  0.000102, mean 0.000039; web worst 0.000293, mean 0.000161
  (<=0.0005).
- pdfinfo both: 8 pages, 1462.5 x 2025 pts.
- pdffonts: Newsreader, UnifrakturMaguntia, Noto Serif/Sans CJK JP
  only, all embedded/subset/unicode.
- Minimum font by page: P1–P5 and P7 11.62 pt, P6 12.75 pt,
  P8 11.25 pt. P8 last non-footer baseline 1919.09 pt of 2025 pt
  page height, clear of the footer.
- All 8 cards visually inspected on the final build, with P8 answer
  junctions zoom-checked; no overflow, overlap or footer intrusion
  found in builder self-check.

## Repro
Python `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Build: `run.py` -> `dump_reg.py` -> scratch `export_text.py`.
Render only under the shared render lock with available memory
>=500 MB: `render.py` + `tools/webpdf.py svg/`, then
`tools/flate_to_jpeg.py --quality 80` on both PDFs and
`tools/font_dedup.py` on the print PDF after q80.
Gates: `tools/freeze.py`, `tools/p8.py`, `tools/occlusion_audit.py`,
`tools/boxtitle_check.py`, `tools/spill_sweep.py`, pdftotext/pdfinfo/
pdffonts. Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-en-ja/`.

Status: builder self-pass complete (proofread-round1.md); NOT FINAL —
independent proofreading still required. No git, insert, publish or
index.json change done.
