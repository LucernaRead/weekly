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
- `2026-w53-en-ja.text.md` `0d4bcfffc6405a49423db6e27d0807241b750b0f4137520d8878fd5dd9e7140d` 66,896 B (fix2)
  first line: `# The Lucerna — 英語週刊 VOL.10 (2026年12月28日–2027年1月3日)`
- `The-Lucerna-VOL10-en-ja.pdf` (print) `3f95f049833eb1e6258ac662cd67d6a855dea0aaae0d0b1a1acab203fd4d5d23` 984,946 B (fix2)
- `The-Lucerna-VOL10-en-ja.web.pdf` (web) `f715a3769f78c7da1a6c36b49e4c047abfde8f902ef45dd26b95796d4457fd79` 808,410 B (fix2)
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
  extra_count=0, uncertain=[], keydiff=[150] since fix2 (Japanese Q150
  「自由記述 — ライティングの枠を参照。モデル文は枠の中です」;
  note 「内容ポイントで採点」).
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

## Correction 2026-12-22 — .text.md build-log / internal-fragment leak
Published .text.md carried the en-family export leak cluster: the 8
build-log lines (`P1`–`P7 saved, exercises so far:`, `P8 saved, TOTAL
exercises:`) plus `MODEL words:` and the associated internal fragments
(flow tags, font name, hex colours, `P2 col3 ends`, registry fragments
after the ANSWERS header) — 37 content lines in total,
each with its blank separator, deleted; nothing else changed
(deletions-only diff, 2,589 → 2,515 lines,
67,647 → 67,121 B). New text SHA-256
1279faa2cfa138cfa1de567941f1a08604c870758f284c261e88bd9bb1641152 (was 807e2f72253bc43822eba6a24c009ef2ba3db68c4a9a1d2a934653f3923161cb). Print/web/ABSTRACT unchanged and
re-verified against the SHA above; no re-render, no publish, index.json
untouched. Internal-semantics grep on the corrected file = 0 (saved, /
exercises so far / TOTAL exercises / MODEL words / standalone
serif/sans/middle/end/key/note/type / flow tags / font names / hex
colours / FLOW OVERFLOW / TOO WIDE); TO-FILL 8, TOC p.2–p.8, golden
attributions P1/P3 ×2 each, numbered answers 150 — all unchanged.
See FIX-LOG.md. Fixer self-check only, not FINAL; a fresh independent
proofread round over the changed .text.md is still required (SOP §8.4).

## Correction fix2 2026-12-22 — independent NOT FINAL, 5 groups (coordinator: fix all)

Scope: fix + self-check only. No publish/insert/commit/push, index.json
untouched. Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fix2-en-ja/` (text-before-fix2.md,
content8.py.before, p8-before.svg, svg-before.sha, run/render/gates
logs, print-raw/web-raw/print-q80, qc/contact-sheet.png +
qc/p8-keys-crop.png).

1. Residual flow tags P3-col3/P4-col3/P5-col3/P6-col3/P7-col3 deleted
   with blank separators (`^P\d+-[a-z0-9-]+$` now 0).
2. Header/answers internal semantics cleaned (en-pt/en-nl form):
   title `# The Lucerna — 英語週刊 VOL.10 (2026年12月28日–2027年1月3日)`; reader line `英語のテキスト、日本語の解説。レベル A2–B2。150問。`; exporter
   preamble (content*.py + registry wording) deleted; answers heading
   `## 答え（8ページ）`.
3. Golden-sentence bare page codes P1/P2/P3/P4/P5/P6/P1/P3 expanded to
   `——本号のNページより。` (N = 1,2,3,4,5,6,1,3, as printed); orphan split
   fragment `——本号の / ページより。` deleted.
4. Cloze standalone `. [` deleted; levels restored to `レベル：145–149 [A2]`.
5. Q150 key in content8.py + .text.md body + answers:
   `open question — see the writing box; model text in the box` →
   `自由記述 — ライティングの枠を参照。モデル文は枠の中です` (note `内容ポイントで採点` kept). Rebuilt (run.py TOTAL 150,
   MODEL 94, P8-keys 2552/2560; P1–P7 SVGs byte-identical, only
   P8 changed) and whole issue re-rendered print/web serially under
   the shared render lock (atomic mkdir + owner.txt self-verified, own
   lock released; 0 waits, available 1,158 MB ≥ 500 MB;
   render.py + webpdf.py + flate_to_jpeg q80 + font_dedup on print).

Text diff old vs new: exactly the five groups above (2,515 → 2,493
lines) — no other line changed.

Gates (self-run): freeze baseline 8/8 byte-identical, core integrity
unchanged; freeze diff reader-layer only (no core article/stem/key
removed); p8.py compare CLEAN, noted 73/150 = core 73, missing=[],
extra_count=0, uncertain=[], keydiff=[150] (the adjudicated
Japanese Q150; all other keys identical); occlusion_audit
selftest OK, 0 flags; boxtitle 29 titles/320 body lines
0 DEFECT/0 OBSERVE; spill 45 boxes/221 candidates 0 SPILL;
style_check rc=0 (8 pages, P8 min 11.25pt, paper #fbfaf6, badges 121
A2 42/B1 57/B2 22, mismatches none); pdf_edge_scan 0 TOUCH/0 NEAR;
pdftotext print vs web byte-identical, 53,681 B each, also
identical to raw print/web; pdfinfo 8 pages 1462.5x2025 pts.
.text.md internal-semantics grep all 0 (flow tags incl. col3, bare
P1–P6, saved,/exercises so far/TOTAL/MODEL words, standalone
serif/sans/middle/end/key/note/type, hex, font names,
registry/registro/реестра, content*.py/.py, 2026-w53/2026-W53,
export/manuscript/scratch/proofread/lint/SOP, Edition/Target:,
open question, `. [` fragment, double-blank runs); golden
attributions 8, numbered answers 150/150 in order, TO-FILL 8.
All 8 cards visually checked (contact sheet) + P8 keys crop: no
overflow/overlap/footer intrusion, Q150 Japanese fits above
the footer.

Four SHA after fix2:
- text: 66,896 B
  0d4bcfffc6405a49423db6e27d0807241b750b0f4137520d8878fd5dd9e7140d
  (was 67,121 B
  1279faa2cfa138cfa1de567941f1a08604c870758f284c261e88bd9bb1641152)
- print: 984,946 B
  3f95f049833eb1e6258ac662cd67d6a855dea0aaae0d0b1a1acab203fd4d5d23
  (was 983,824 B
  eab567588af8bbb7a5e0c4267f1accecb78c9123d66bfbb5c67d53bfe7192dcf)
- web: 808,410 B
  f715a3769f78c7da1a6c36b49e4c047abfde8f902ef45dd26b95796d4457fd79
  (was 806,755 B
  9ddafa8c6ccd14b43d7dd0f501a627f1cfaca44b8c74ea29d416f8c6c5c6b484)
- ABSTRACT: 598 B
  cbe39e17a766c2d3d4ab9f6332faf01519cd0385cec98c0ad4357c5b8f4dbc10
  (unchanged)

Fixer self-check only, not FINAL; a fresh full independent proofread
round is still required (SOP §8.4).

WEEKLY-KIT.md measured SHA lines above superseded by this fix2 section where they differ.
