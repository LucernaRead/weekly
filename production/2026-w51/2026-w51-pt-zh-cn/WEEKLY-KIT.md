# WEEKLY-KIT — 2026-w51-pt-zh-cn

Edition: Portuguese target × Chinese (Simplified) reader, VOL.8, week
14–20 December 2026. Slug `2026-w51-pt-zh-cn`.

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-pt/`
  (read-only; build 2). Independent proofread round 3, 2026-12-07
  15:30–17:00 UTC: **Verdict: FINAL — 0 issues.** Core print PDF
  9,428,192 B, sha256
  `92d1c24bf0577ec7e20f0427b5ccf8bac417ce79e120183c19bca7731c7ebb69`;
  core web PDF 935,690 B, sha256
  `eb48e43608a34ddeda5d843154f65fb8f633c54b34756c7f4d8176106e12d0e5`;
  core text 48,277 B, sha256
  `9b5d1ff2ee037c1a3a02d5d4a6afb342af17c650a590a3e2ccd14bc776cd9c7e`;
  core ABSTRACT.txt 418 B, sha256
  `5ae24b740e552644aa8148d7cb052c8bbf168fc76270f8db1f267595c905b855`.
  Core content: 150 exercises (A2 48 / B1 71 / B2 31; by page
  10/18/18/18/18/18/12/38); P8 min font 10.125 pt; model text 100 words.
- Reference: W50 pt-zh-cn fan-out KIT (pair precedent) and W51
  pt-en / pt-de maps (same-family inventory, 206 strings).
- SOP: `hidden_files/w51/SOP-2026-w51.md`; trend
  `hidden_files/w51/trend-pt.md`; promises
  `hidden_files/w51/w50-promises.md` (§9 pt, 7 promises).
- Scratch (this build):
  `hidden_files/w51/scratch-fanout-pt-zh-cn-dec08/` (map.json,
  apply_map.py, run.log, render.log, registry.json, export.log,
  freeze-baseline/, freeze-diff.json, adjudicate_freeze.py,
  p8-extract.json, p8-compare.json, occlusion.json, boxtitle/,
  spill/, three-way.log, print.txt, web.txt, core-rebuild/).

## Build

- Copied the core's build sources (content12/34/56/7/8.py, bslib4.py,
  svglib.py, run.py, render.py, dump_reg.py, assets/) unchanged, then
  applied a 206-entry literal translation map (scratch `map.json`,
  applied by `apply_map.py` with per-entry count verification; the
  applier aborts without writing on any count mismatch and checks for
  U+FFFD). Diff vs core is symmetric per file (content12 53/53,
  content34 71/71, content56 69/69, content7 30/30, content8 52/52,
  bslib4 3/3, render.py 1/1, svglib.py 0/15 — D2 fix only): only
  explanation-layer lines changed.
- D2 fix ported from core-ko via pt-de into this edition's svglib.py
  (map entry 0, same code block); `_D5_READER` stays `"cjk"`.
  Q150 type-check entry included (`e_["type"] == "Escreva"` →
  `e_["type"] == "写作"`) — this fixes the latent bug present in
  pt-en, where Q150 prints the model-text label instead of `✓`.
- run.py: rc=0, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO
  WIDE; TOTAL 150. Flow ends: P1-headline 1672/1828; P1-tv 2184/2300;
  P1-quiz 2559/2560; P2-feature 1409/1540; P2-ex 2338/2580; P3-main
  1477/1560; P3-ex 2467/2580; P4-main 1009/1080; P4-ex 2427/2580;
  P5-main 879/1560; P5-ex 1794/2580; P6-main 930/1520; P6-ex 2445/2580;
  P7-a2 1220/1560; P7-b1 1154/1560; P7-b2 1246/1560; P8-ex 949/1252;
  P8-keys 2299/2560 (flow cursor; last answer baseline y=2550.59,
  footer hline 2596 — see Measurements).
- 150 exercises; by page 10/18/18/18/18/18/12/38; A2 48 / B1 71 /
  B2 31. Types (translated names): 完成句子 74, 选择题 49,
  词语配对 12, 造句 7, 判断正误 3, 改写 4, 写作 1.
- Print PDF: `Lucerna-VOL8.pdf` — 11,069,947 B, sha256
  `f9c83297cadc381e99205abe94951afb12d013bca4517598ec9a5aa720d32ea0`
  (raw CairoSVG render, same-family pt-de precedent; NOT slimmed —
  see open item below).
- Web PDF: `Lucerna-VOL8.web.pdf` — 1,318,896 B, sha256
  `f95d841840837b3d920d9ad8beb9dfe79f6a3087cb649816b7d2befa67438c93`
  (via `tools/webpdf.py svg/ …`; 48,553 text bytes; Noto Sans/Serif
  CJK SC subset fonts embedded).
- Text export: `2026-w51-pt-zh-cn.text.md`, 50,685 B, sha256
  `b694c64603490bfe5c3c2293921dbadbdde9c132ea9d256fcef12527e5cdb257`
  (exported from the build sources, not from the PDF; 150 answer
  lines in the appendix; 5/5 captions + credits; registry keydiff
  vs core `[]`).
- ABSTRACT.txt: Simplified Chinese, one line, no ASCII double quotes
  (224 B, sha256
  `cb9a6558ba278d1860eb6fc63b338b7678c18f6f6a8c95631bf870ea532c6d83`):
  "A Lucerna 葡萄牙语周报 VOL.8：本周两部大片同周首映、第二笔 13 薪
  12 月 18 日到账、跨年彩票 Mega da Virada 奖金超 10 亿雷亚尔；150 道
  A2–B2 葡萄牙语练习，答案在第 8 版。"

## Gates (2026-12-08, all green or adjudicated-pass)

- run.py: rc=0, TOTAL 150, zero warnings.
- freeze.py baseline: 8/8 SVGs byte-identical (shipped SVGs reproduce
  from the edited sources). Core reference SVGs: reproduced by running
  core run.py in scratch `core-rebuild/` (on-disk core-pt/svg is
  stale); SHAs match core KIT §4 exactly.
- freeze.py diff (same slug, `--strict-cjk`): added CJK 2,927; rc=1 is
  the expected strict-cjk trip on the intended Chinese explanation
  layer — ADJUDICATED PASS (adjudicate_freeze.py, FAILURES: 0): all
  412 added CJK strings are re-wrap fragments of map new-strings; 0
  removed CJK content; all 304 added Latin strings are re-wraps of
  core strings. Same magnitude as the W50 same-pair precedent
  (2,929).
- p8.py extract: 150/150 noted; compare vs core-rebuild P8 CLEAN,
  missing=[], extra_count=0, keydiff=[].
- occlusion_audit.py: 0 flags (selftest OK: all planted classes fired).
- boxtitle_check.py: 20 titles, 289 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal. spill_sweep.py: 31 boxes, 82 candidates, 0 SPILL,
  82 OBSERVE (P7 A PALAVRA lines above the CARTAS box confirmed
  visually inside their own boxes, no overlap).
- pdftotext print vs web: byte-identical (48,553 B raw; 106,011 B
  -layout).
- Three-way key check: (a) registry keys vs core 150/150, diff=[];
  (b) registry vs printed keys 149/150, only Q150 (`Texto modelo
  abaixo` → `✓`, by design); (c) key-in-article (first word) 64
  checked, missing=[].
- D2 boundary check: 2× zoom crops at 5 CJK↔Latin sites (P7 A2/B2
  teaching paragraphs, P1 + P2 gloss boxes, P8 keys) — spaces
  preserved at every junction, no eaten spaces.
- Dates verified with `TZ='America/Sao_Paulo' date -d`: 14 Mon, 15 Tue,
  16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 21 Mon, 25 Fri, 26 Sat,
  2027-01-01 Fri — all match the edition.
- 8 cards viewed: no overflow, overlap, truncation, orphan, wrong
  image, or footer intrusion. TO-FILL visible on P3.

## Measurements

- P8 last answer baseline y=2550.59 (Q118 note, 2nd line), measured
  from the P8 SVG `<text y>` max below the footer hline — NOT from a
  flow cursor. Footer hline y=2596 — 45.4 clear.
- P8 min font 10.125 pt (PyMuPDF on print PDF p.8; same as core).
  Print PDF 8 pages; web PDF 8 pages.

## Translation decisions

Translated into Simplified Chinese (W50 pair precedent + W51 pt-family
convention of full translation): masthead furniture lines ("VOL. 8
第八期"; "每周一期 葡萄牙语正文 简体中文讲解"; kicker
"葡萄牙语周报 VOL.8 电影 13薪 跨年大奖"; learners' line
"葡萄牙语正文 简体中文讲解 — 为简体中文读者编写的版本"),
gloss/bridge strings, exercise type names + registry notes, `instr`
values, match-set label lists, quiz instructions, E VOCÊ prompts,
P7 teaching paragraphs, reader-letter label + disclosure, P8 ANSWERS
header / page separators / "✓ 表示开放题。", footer left
("A Lucerna 葡萄牙语周报 VOL.8 正文葡萄牙语 讲解简体中文"),
footer right page ("第{n}版／共{total}版"), gloss prefix
("译注｜"), P1 word-of-the-week headword gloss, P7 A PALAVRA box.

Kept Portuguese (byte-identical to core): section heads, band
subtitles, box titles, article paragraphs, captions + credits,
TO-FILL body, P7 language-column paragraphs, golden-sentence
attributions, example letter body, model text, cloze/dialogue
passages, writing instruction, exercise stems and options, all P8
answer keys (registry keys 150/150 identical to core).

Type names: Complete→完成句子, Escolha→选择题, Vocabulário→词语配对,
Construa→造句, Verdadeiro ou falso→判断正误, Reescreva→改写,
Escreva→写作. instr: Complete→填空, Construa→造句, Reescreva→改写,
Escreva→写作, Responda→回答,
"Ligue a palavra à definição"→将单词与释义连线.

## TO-FILL (1, carried over from core, not filled)

- P3 Prêmio Multishow 2026 winners (ceremony Wed 9 Dec, after
  7 Dec press time and after this build) — fill at closing review
  with official winners.

## Standing rules honoured

- W50 pt promises (§9, 7 items): 4th Advent candle Sun 20 Dec
  (purple — the promises file wrongly says pink; the edition is
  correct); summer Mon 21 Dec 17h50 (VOL.9 preview); Enem
  reapplication Tue 15 + Wed 16 Dec; cinema Thu 17 Dec (Avengers
  Wed 16, Dune Thu 17, per Disney Brasil/Omelete); Encontro de Natal
  Sat 26 Dec Palco Rio Copacabana (VOL.9 preview); Christmas Fri
  25 Dec (VOL.9 preview); reader letters (no real letter arrived;
  editor example + disclosure, promise carries to VOL.9).
- F-MAIL: only letters the user sends directly count; no reader
  letter invented.
- Simplified Chinese only; never translated to/from zh-tw.
- No git operations, no publish, no Discord; no other edition/core
  touched; nothing deleted.

## Open item (coordinator decision)

- Print PDF is the raw CairoSVG render (11,069,947 B), same-family
  pt-de precedent. The reference en-zh-cn KIT slimmed via
  jpeg_passthrough + font_dedup to 601 KB; the brief does not require
  slimming. Coordinator to decide whether to slim before insertion.

## Proofread record

- Self-proofread round 1: `proofread-round1-self.md` in this
  directory. Verdict: CLEAN — 0 defects; 2 minor observations (not
  defects, no change made). Builder self-check, NOT FINAL.
- Independent proofread: REQUIRED before insertion (builder may not
  self-certify FINAL).
