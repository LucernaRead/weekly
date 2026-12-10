# WEEKLY-KIT — 2026-w51-en-zh-tw

Edition: English target × Chinese (Traditional) reader, VOL.8, week
14–20 December 2026. Slug `2026-w51-en-zh-tw`. Last en-family edition
(FIFO).

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-en/`
(build 7, 2026-12-07 19:15 UTC). Core print PDF 16,610,833 B, sha256
`645b5fea1d0cd4eb00c561d55620e7798c8d6a0e8c8c4161a23402fc33927e5f`;
core web PDF 1,837,355 B, sha256
`a1b0a28cef727f529a6cd8bfd74ca8843c983eb2fc7668b5bddeb06ab7fd6382`;
core text.md 51,396 B, sha256
`6f1843156abc119b782fcd30a700b6e6f8cdcfd3bc42615ac4e8665c22493c1c`.
Core independent proofread round 4: FINAL — 0 issues.
(This edition was built from core build 4 and cascaded to build 7 by
the E1–E4 fix below; see FIX-LOG.md.)
- Reference: W50 en-zh-tw fan-out (furniture: footer
`The Lucerna　英語週報 VOL.n　正文英語　講解繁體中文`, gloss prefix
`譯註｜`, page `第{n}頁／共{total}頁`, P8 separator `— 第{pg}頁 —`,
Readers' Corner rollover wording) + W51 en-zh-cn fan-out (same-week
sibling: 162-entry translation map, gate scripts, proofread pattern).
- SOP: `hidden_files/w51/SOP-2026-w51.md`.
- Scratch (this build): `hidden_files/w51/scratch-fanout-en-zh-tw-dec07/`
(map.json, build_map.py, fix_map.py, apply_map.py, build.log,
dump_reg.log, registry.json, freeze1, freeze-diff.json/.log,
adjudicate_freeze.py, p8-extract.json, p8-compare.json, occlusion.log,
checks.py, export_text_fanout.py, export.log, compare_textmd*.py,
three_way_check.py, three_way.log, d2_scan.py, d2_scan2.py,
d2_crops*.png, render_driver.sh, render_driver_tight.sh, render.log,
print.txt, web.txt, svg-sha256.txt).

## Build

- Copied the core's build sources (content12/34/56/7/8.py, bslib4.py,
svglib.py, run.py, render.py, dump_reg.py, assets/) unchanged, then
applied a 164-entry literal translation map (scratch `map.json`,
applied by `apply_map.py` with per-entry count verification; the
applier aborts without writing on any count mismatch and checks for
U+FFFD). Map built from the W51 en-zh-cn map: new sides converted
Simplified→Traditional with OpenCC s2t, then 19 entries corrected
for Taiwan standard forms (為 not 爲, 裡 not 裏, 拿著, 想像, 洩露,
隱秘, 統計週, 平台, 頁 for page numbers) and W50 zh-tw precedent
(繁體中文 learners' line, kicker spacing 19.8, footer 頁, gloss
prefix 譯註｜). Diff vs core is symmetric per file (content12 106,
content34 120, content56 120, content7 68, content8 92, bslib4 6,
svglib 0, run 0, render 2, dump_reg 2 — same counts as en-zh-cn):
only explanation-layer lines changed.
- run.py (in a scratch copy per the no-in-place-run rule; SVGs copied
into the edition dir): rc=0, zero warnings, TOTAL 150 exercises,
MODEL 99 words. Flow ends: P1-headline 1756/1828; P1-countries
2264/2300; P1-quiz 2487/2560; P2-feature 358/1540; P2-ex 2231/2560;
P3-main 1665/2560; P3-col3 1594/2560; P4-main 1345/2560; P4-col3
1535/2560; P5-main 1345/2560; P5-col3 1656/2560; P6-main 2287/2560;
P6-col3 1199/2560; P7-main 1787/2560; P7-col3 1877/2560; P8-battery
1269/1555; P8-keys 2571/2560 (11 over the flow bottom — same as
en-zh-cn; LAST BASELINE y=2558.8 on the rendered P8 card, last ink
row 2561, footer rule 2596, footer text 2624 — 35px / 26.3pt clear).
- 150 exercises; by page 10/17/18/18/18/18/12/39; A2 58 / B1 68 /
B2 24. Types (translated names): 完成句子 33, 選擇題 45, 改寫 20
(Rewrite 16 + Paraphrase 4), 詞語配對 20, 讀圖表 6, 補全金句 6,
條件句 1, 被動語態 1, 改正錯誤 4, 完形填空 8, 對話 5, 寫作 1.
- Print PDF: `The-Lucerna-VOL8-en-zh-tw.pdf` — 17,524,698 B, sha256
`60cbeea7da5d555d876518883922ee663134388c3be3c536fb814c239f4fd18b`
(post-correction-fix-round-2 2026-12-10; was 17,524,696 B,
`bd0fb1200550425f27b7d9925d6e5312b428029405be95033a480aa50b5f71b8`).
- Web PDF: `The-Lucerna-VOL8-en-zh-tw.web.pdf` — 806,298 B, sha256
`5f7ec382007f5cf32699cdc27285b52ddb3d7a205e0b47deb893239a296ad1f0`
(post-correction-fix-round-2 2026-12-10; was 806,513 B,
`202de71163f5f55db1e8d231c6b98e08852b3cf4870fd5bbf9c8a024bd62db25`)
(via `tools/webpdf.py svg/ …` then `tools/flate_to_jpeg.py --quality 80`;
7/7 DCTDecode; Traditional CJK TC subset fonts embedded —
`LucernaNotoSansCJKTC` / `LucernaNotoSerifCJKTC`; see SLIM-LOG.md).
- Text export: `2026-w51-en-zh-tw.text.md`, 50,457 B, sha256
`bc7005353a5b8998d521e7ab4a795754da0c6feb8c60598591d0fc29f9a58d4b`
(post-correction-fix-round-2 2026-12-10; was 50,457 B,
`cd41e1b004def6fcfa5e7efde40e566d6cbb5768f5f0dcb71f32b6b9f412e000` —
same byte count; diff is exactly the 10 fix lines)
(exported from the build sources, not from the PDF).
- ABSTRACT.txt: Traditional Chinese, one line, practice framing, no
ASCII double quotes (338 B), sha256
`8c929b66769c69647c30b563e157fe1a89b777d251d26d27d147948d993d0ef9`
(UNCHANGED by the cascade — the zh-tw abstract lists no film dates,
so it carries no "three days" wording; see FIX-LOG.md).

## Cascade rebuild (E1–E4, 2026-12-08 ~06:30–06:40 UTC)

- Applied the core build-7 E1–E4 fixes verbatim (content34.py:17, :106,
:117; content56.py:17; content7.py:52, :69). Fixed lines byte-identical
to core build 7 and to published sibling en-de (`cmp` on each line;
content7.py:69 `instr="填空"` kept — explanation layer). Old wordings
0× in all .py + .text.md + both PDF text layers.
- run.py (scratch copy only): rc=0, zero warnings, TOTAL 150, MODEL 99.
Flow ends identical to the build (P3-main 1665, P4-main 1345, P5-main
1345, P7-main 1787, P8-keys 2571/2560). Registry re-dumped: 150
entries, 0 differ vs pre-fix. SVG changes vs pre-fix: p3, p4, p5, p7
only; p1/p2/p6/p8 byte-identical. Text-node diff of the changed SVGs:
exactly the four fixes plus re-wrapping, nothing else.
- Render lock `cascade-fix-en-zh-tw-e14`, claimed 06:38:24Z
(1,075 MB available), render.py rc=0, webpdf.py rc=0, released
cleanly 06:39:22Z. Cards: 8 PNGs re-rendered (p3 1,255,505 B; p4
1,109,438 B; p5 1,226,880 B; p7 1,110,669 B; p1/p2/p6/p8 re-rendered
from byte-identical SVGs).
- P7 NOT touched beyond the E1 content changes: the 8th golden
sentence + attribution are whole in the middle column (quote
y=2349.30/2382.67, attribution y=2437.04, x=538.5) — no orphan, no
spacing fix needed.
- Slim-print check (scratch copy only, edition print PDF stays the
render.py output per the W51 pattern — see FIX-LOG.md): jpeg
passthrough 17,518,496 → 1,428,782 B, text layer byte-identical;
+ font_dedup → 679,121 B (< 1 MB), text layer byte-identical.

## Correction fix (TC fonts + 隱祕, 2026-12-09/10)

- Defects (coordinator-verified): (1) Chinese set in SC fonts —
edition `svglib.py` used `_sc_index` (TTC index 2) and families
"Noto Serif CJK SC" / "Noto Sans CJK SC"; print PDF 19 CJK subsets
all CJKsc, 0 CJKtc; (2) web PDF unslimmed, 2,127,148 B, 7/7
FlateDecode; (3) `隱秘部分` (text.md:687, content56.py:110) —
Taiwan standard is `隱祕`.
- Fix (edition files only; core-en untouched, tools untouched):
`svglib.py:11,15,25` `_sc_index` → `_tc_index` (TTC index 3),
`:52` comment, `:76–77` families → `Noto Serif CJK TC` /
`Noto Sans CJK TC`; `content56.py:110` 隱秘→隱祕. New `verify.py`
in this directory (adapted from de-zh-tw's, en-specific
expectations; 80 checks, rc=0 in the build copy and in the edition
dir). See FIX-LOG.md for the full record.
- Re-render: run.py rc=0, TOTAL 150, MODEL 99; flow ends identical
to the cascade (P3-main 1665, P4-main 1345, P5-main 1345, P7-main
1787, P8-keys 2571/2560). Render lock `w51-fix-en-zh-tw`, claimed
00:38:33Z (3,317 MB available), render.py rc=0, webpdf.py rc=0,
released cleanly. Print PDF 17,524,696 B; unslimmed web PDF
2,130,319 B → slimmed 806,513 B (37.9%, 7/7 DCTDecode q80).
- Gates re-run green: freeze.py diff TOTAL added CJK 1,701 (per page
138/164/129/118/122/132/310/588), added Latin 185 — identical to the
pre-fix baseline; p8.py compare EXTRA_ONLY, missing=[], extra 26
(same list), keydiff=[150]; occlusion_audit.py selftest OK, 0 flags
(edition + core); verify.py rc=0 (80 PASS), SVGs byte-identical
after the run; pdftotext print vs web byte-identical (46,512 B raw;
100,250 B -layout); render diff web-vs-slim worst 0.000327 ≤ 0.0005.
- TC verification: print PDF 19 CJK subsets all `NotoSerifCJKtc-*` /
`NotoSansCJKtc-*`, 0 CJKsc; all 8 SVGs 44 serif-TC + 427 sans-TC
font-family elements, 0 SC; SC-vs-TC reference renders differ
(過 0.06874, 還 0.09743); card crops show the Taiwan-standard
two-dot 辶 on 過 (P3/P7) and 還 (P2) — 啟/別 do not occur in this
edition. `verify.py` SIMP probe `{}`.
- Expanded sweep: OpenCC Simplified-only set (3,810 chars): text.md
0, ABSTRACT 0, all 6 build sources 0; only hits are 3 chars in
`svglib.py` code comments (體/帶 "自帶的", 陽 "重陽"), never
rendered. Mainland terms adjudicated: 搜索 ×3 (Google Trends
captions) and 概率 ×1 (Q84 note) are mainland wording (Taiwan:
搜尋 / 機率) — pre-existing, both proofread rounds passed them,
NOT changed (out of the 3-defect fix scope; coordinator to rule);
信息庫 ×1, 曼城 (ABSTRACT) ×1, 平台 台, 看電影吃的 吃 are correct
Taiwan usage, unchanged. 秘 0× / 祕 1× (the fixed 隱祕) in text.md.
- New 4 SHAs: text
`cd41e1b004def6fcfa5e7efde40e566d6cbb5768f5f0dcb71f32b6b9f412e000`
(50,457 B); print
`bd0fb1200550425f27b7d9925d6e5312b428029405be95033a480aa50b5f71b8`
(17,524,696 B); web
`202de71163f5f55db1e8d231c6b98e08852b3cf4870fd5bbf9c8a024bd62db25`
(806,513 B); ABSTRACT unchanged
`8c929b66769c69647c30b563e157fe1a89b777d251d26d27d147948d993d0ef9`
(338 B).

## Correction fix round 2 (Taiwan usage: 搜尋 / 機率 / 帳號・帳單, 2026-12-10)

- Defects (coordinator-verified, independent proofread round 3,
  NOT FINAL — 3 issues): (1) 搜索 ×3 (P1 Google Trends box,
  content12.py:70,84,85) — Taiwan standard 搜尋; (2) 概率 ×1 (Q84
  note, content56.py:128) — Taiwan standard 機率; (3) 賬號 ×4 +
  賬單 ×2 (content56.py:26,31,45,59,132; content8.py:54) — Taiwan
  standard 帳號 / 帳單. All Chinese-explanation-layer wording only;
  English core untouched. See FIX-LOG.md for the full record.
- Fix (edition files only; core-en untouched, tools untouched):
  10 literal replacements with per-file count assertions
  (content12 搜索→搜尋 ×3; content56 概率→機率 ×1, 賬號→帳號 ×4,
  賬單→帳單 ×1; content8 賬單→帳單 ×1). Old wording 0× in all
  edition `.py` after the fix.
- Re-render: run.py rc=0, TOTAL 150, MODEL 99; flow ends identical
  to round 1 (P3-main 1665, P4-main 1345, P5-main 1345, P7-main
  1787, P8-keys 2571/2560). Render lock `w51-fix-en-zh-tw-r2`,
  claimed 01:10:13Z at first attempt (1,303 MB available),
  render.py rc=0, webpdf.py rc=0, released cleanly 01:11:38Z.
  Print PDF 17,524,698 B; unslimmed web PDF 2,130,104 B → slimmed
  806,298 B (37.9%, 7/7 DCTDecode q80). SVGs changed: p1, p5, p8
  only; p2/p3/p4/p6/p7 byte-identical.
- Gates re-run green: freeze.py diff TOTAL added CJK 1,701 (per page
  138/164/129/118/122/132/310/588), added Latin 185 — identical to
  the pre-fix baseline; p8.py compare EXTRA_ONLY, missing=[], extra
  26 (same list), keydiff=[150]; occlusion_audit.py selftest OK,
  0 flags (edition + core); verify.py rc=0 (80 PASS), P8 last text
  row y=2558.78; pdftotext print vs web byte-identical (46,512 B raw;
  100,250 B -layout); render diff web-vs-slim worst 0.000327 ≤ 0.0005.
  Registry re-dumped: 150 entries, exactly 6 note-only diffs
  (Q65/Q71/Q75/Q84/Q86/Q128), all 150 keys identical. `.text.md`
  diff vs pre-fix exactly 10 lines; Answers 150 lines, numbering
  continuous, 0 key diffs, item 150 intact.
- Expanded sweep: 搜索 / 概率 / 賬 0× in text.md, all build sources,
  all 8 SVGs, both PDF text layers. Mainland-wording battery 0 hits
  except pre-adjudicated 平台 台 / 看電影吃的 吃 / 信息庫 /
  曼城 (ABSTRACT), all intact; 計算機系統 ×2 reviewed and accepted
  in round 3 §2e, unchanged.
- New 4 SHAs: text
  `bc7005353a5b8998d521e7ab4a795754da0c6feb8c60598591d0fc29f9a58d4b`
  (50,457 B); print
  `60cbeea7da5d555d876518883922ee663134388c3be3c536fb814c239f4fd18b`
  (17,524,698 B); web
  `5f7ec382007f5cf32699cdc27285b52ddb3d7a205e0b47deb893239a296ad1f0`
  (806,298 B); ABSTRACT unchanged
  `8c929b66769c69647c30b563e157fe1a89b777d251d26d27d147948d993d0ef9`
  (338 B).

## Gates (final artifacts, 2026-12-07 ~18:00 UTC)

- run.py: zero warnings.
- freeze.py baseline (core self-reproduction): 8/8 byte-identical;
core integrity intact (shipped core SVGs unchanged by the run).
- freeze.py diff core-vs-edition: rc=0; added CJK 1,701 chars.
Adjudicated PASS by `adjudicate_freeze.py`: 0 unexplained added
strings, 0 unexplained removed strings, every added CJK character
traceable to a map new side — explanation-layer only. (The
--strict-cjk "added CJK must be empty" rule applies to zh/ja
TARGET editions; here the target is English and the reader
explanation layer is legitimately Chinese.)
- p8.py extract: 100/150 noted (noted set byte-identical to en-zh-cn's);
compare vs core EXTRA_ONLY, missing=[], extra 26
[1, 3, 4, 5, 7, 11, 12, 13, 14, 15, 19, 21, 31, 32, 33, 38, 41, 47,
49, 50, 52, 54, 64, 69, 89, 102] (adjudicated acceptance per
DECISION.md — Chinese notes that fit the ≤12-char print rule;
includes the [38, 41] match-set lefts), keydiff=[150] (translated
Q150 writing label — see below; same as en-zh-cn).
- p8.py keys vs registry (SVG-level, authoritative): all 150 keys
printed in the P8 SVG, 0 mismatches vs the registry.
- occlusion_audit.py: 0 flags (selftest OK, all 6 planted classes fired).
- checks.py: PASS (8 golden sentences 2x each; badge 1; footer 8;
forbidden 2026-w51/W51/TODO 0; core-literal TO-FILL 6 = core 6,
"cover" 2 = core 2; page lines 1 each).
- pdftotext print vs web: byte-identical (46,430 B).
- Three-way key check: (a) registry vs core 149/150 — only Q150, whose
key is the explanation-layer writing label ("open question — see the
writing box; model text in the box" → "開放題——見寫作框；範文在框內",
note "marked by content points" → "按內容要點評分"); (b) pdftotext
parse shows 142/150 with missing [1, 11, 28, 46, 64, 82, 100, 112] —
PROVEN a parse artifact: the identical parse of the CORE print.txt
gives the same 142/150 and the same missing list (page-separator and
footer lines interleave in pdftotext reading order); the SVG-level
check above is authoritative (150/150, 0 mismatches). (c)
key-in-article: 150 checked, 0 missing.
- Text comparison (.text.md vs core.text.md): body lines identical
except map-covered translations; answers keys identical for all 150
except Q150's label; all 44 translated notes traced to the map.
- D2 watch: 330 Latin↔CJK junctions measured; 30 read 0px, 9 read 1px.
All 39 crops viewed at 3× — distinct, non-touching glyphs with a
clear visible gap in every case (U+3000 separators,
brackets, no-space-by-design note strings). 0px readings are scan
artifacts (masthead rule / box borders crossing the scan band).
No glyph-touching junction; no fix needed; no source note edited.
59 junctions at 2px (1.5pt) are the normal reduced-gap renderer
characteristic.

## Gates (cascade re-run, 2026-12-08 ~06:30–06:45 UTC)

- run.py: zero warnings; TOTAL 150; MODEL 99 words.
- freeze.py baseline (core build 7 self-reproduction): 8/8
byte-identical; core integrity intact.
- freeze.py diff core build 7 vs edition: TOTAL added CJK 1,701
(per page 138/164/129/118/122/132/310/588), added Latin strings 185
— substance byte-identical to the builder's build-2 freeze-diff.json
(paths differ only). ADJUDICATED PASS: the four fixes restored the
build-2 freeze state; every remaining difference is the
explanation-layer translation.
- p8.py extract: noted set 100/150 (same set as the build). p8.py
compare vs core: EXTRA_ONLY, missing=[], extra 26 (same list),
keydiff=[150] (translated Q150 writing label — accepted, as before).
p8-test.svg byte-identical to pre-fix.
- P8 true baseline (SVG `<text y>`, not flow cursor): LAST BASELINE
y=2558.78, last ink row 2561, footer rule 2596, footer text 2624 —
37.2 px clear. Identical to the round-1-independent measurement.
- occlusion_audit.py: 0 flags (selftest OK, all 6 planted classes fired).
- checks.py: PASS (8 golden sentences 2× each with the corrected
"two days" wording — the one expectation updated in the cascade
scratch copy; badge 1, footer 8, forbidden 0, TO-FILL 6 = core 6,
"cover" 2 = core 2, page lines 1 each).
- boxtitle_check.py: 22 titles, 236 body lines, 0 DEFECT, 0 OBSERVE,
0 marginal.
- spill_sweep.py: 36 boxes, 161 candidates, 0 SPILL, 161 OBSERVE.
- pdftotext print vs web: byte-identical (46,512 B raw; 100,250 B
-layout). Web PDF carries a real text layer.
- Three-way key check: (a) registry vs core 149/150 — only Q150
(translated writing label); (b) pdftotext parse 142/150 with missing
[1, 11, 28, 46, 64, 82, 100, 112] — proven parse artifact, identical
to the builder's three_way.log (byte-identical log); (c)
key-in-article: 150 checked, 0 missing.
- D2 watch (re-run on the new cards): 330 Latin↔CJK junctions; 30
read 0px, 9 read 1px, 60 read 2px — identical distribution to the
round-1-independent scan. All 39 gap≤1 crops viewed: distinct,
non-touching glyphs in every case (same artifact classes as the
build: level bands, TO-FILL brackets, P8 notes, NEXT WEEK). Only
differences vs the build's scan are the P4 re-wrap shifts (TO-FILL
T4 junction y=1427.2 → 1463.7; "讀第|4" y=1138.4 → 1168.5; one extra
gap=2 left-bracket row for the same T4 box). No fix needed.
- Text comparison (.text.md pre → post): diff is exactly 6 lines
(E1 lede, E2, E3, E4, golden sentence, Q102 stem). Registry
keydiff vs core [150] (unchanged).
- Sorted-multiset diff of print text pre → post: only the four fixes
plus re-wrapped line fragments and the blank-line count shift
(780 → 776); web diff identical; print/web sorted multisets
identical. Nothing else changed.
- Cards viewed: P3 ("two days" twice), P4 (new E2 sentence + daylight
E3 box, TO-FILL T4/T5 intact), P5 ("more than double"), P7 (golden
sentence + Q102 "two days", 8th quote + attribution whole in the
middle column), P8 (keys end clear of footer, Q80 no "still").
P1/P2/P6 SVGs byte-identical to pre-fix.

## Translation decisions

Translated into Traditional Chinese (W50 zh-tw pair precedent +
W51 en-zh-cn map): masthead furniture lines ("WEEKLY IN ENGLISH
每週一期　讀英語世界正在談的事"; kicker "英語週報 · VOL.8 · CITY ·
SPOTY · THE JUNGLE", spacing 19.8 — same as zh-cn, only 4 full-width
CJK glyphs differ; learners' line "英語正文　繁體中文講解 — 為中文讀者
編寫的版本"), gloss/bridge strings, exercise type names + registry
notes, `instr` values, match-set label lists, quiz instructions, P7
glosses/bridges/drills/clinic notes, Readers' Corner promise + disclosure paras (VOL.7→VOL.8 /
VOL.8→VOL.9 rollover, W50 wording), P8 ANSWERS header / page
separators / "選項：", footer left ("The Lucerna 英語週報 VOL.8
正文英語 講解繁體中文"), footer right page ("第N頁／共8頁"), gloss
prefix ("譯註｜"), kicker line, P1 word-of-the-week headword gloss
("裁決。").

Kept English (byte-identical to core): section heads, band subtitles,
box titles, article paras, captions + credits, TO-FILL box bodies, P7
language-column paras, golden-sentence attributions, example letter
body, model text, cloze/dialogue passages, writing instruction,
"Note: " is NOT kept — gloss prefix is "譯註｜" and inline "Note:"
sentences became "提示：".

Type names: Complete the sentence→完成句子, Multiple choice→選擇題,
Rewrite→改寫, Match the words→詞語配對, Chart reading→讀圖表,
Fill in the golden sentence→補全金句, Conditional→條件句,
Passive→被動語態, Correct the mistake→改正錯誤, Cloze→完形填空,
Paraphrase→改寫, Dialogue→對話, Writing→寫作. instr: Fill in→填空,
Rewrite→改寫, Match the words→詞語配對, Correct it→改正它.
content8.py type-check tuple updated to `("改正錯誤", "讀圖表")`.

Q150 note: the writing exercise's registry key is an explanation-layer
label, not an English answer, so it is translated (same as en-zh-cn);
p8.py keydiff=[150] and three-way (a) 149/150 follow from that and are
accepted, not hidden. The parent task's "keydiff=[]" expectation does
not hold for any zh edition without leaving the writing instruction in
English.

## TO-FILL T1–T6 (carried over verbatim, none filled)

- T1 I'm a Celebrity winner (final Mon Dec 7, 9 p.m. ITV1).
- T2 SPOTY winner (announced Sun Dec 13, Salford).
- T3 Strictly winner (final Sat Dec 19, 6:30 p.m. BBC One).
- T4 Ashes 3rd Test result (Thu Dec 17–Mon Dec 21, Adelaide).
- T5 PL Matchweek 16 results (Sat Dec 19–Mon Dec 21).
- T6 Bank of England decision (Thu Dec 17, 12:00 noon).

## Standing rules honoured

- P6 "about 75%" market figure kept as in the core.
- F-MAIL: no real letter arrived; the editor's example letter +
disclosure are printed, in Chinese framing; no reader letter invented.
- EN story mix (non-US preference) unchanged — translation did not
alter the mix.
- No commit, no push (parent handles insertion).

## Proofread record

- Self-proofread round 1: `proofread-round1.md` in this directory.
Full read of the.text.md (1,343 lines) + visual check of all 8
cards + D2 crop adjudication. Verdict: CLEAN — 0 findings.
No fixes required; no gate re-run needed.
- Independent proofread: pending (this edition is ready for it).
- E1–E4 cascade (2026-12-08): core build-7 fixes applied verbatim;
full gates re-run green (see Gates §cascade re-run and FIX-LOG.md).
Ready for a FRESH full independent proofread — round 2 (SOP §8
rule 4: a new independent proofreader verifies from scratch). The
round-1-independent FINAL predates this cascade and does not cover
the changed passages.
- Correction fix (2026-12-09/10): SC→TC fonts + 隱秘→隱祕 + web
PDF re-slim (see FIX-LOG.md, new section). All gates re-run green.
The fresh full independent proofread must cover this fix too (the
font change re-rendered all 8 pages).
- Correction fix round 2 (2026-12-10): Taiwan usage — 搜索→搜尋 ×3,
概率→機率 ×1, 賬號→帳號 ×4, 賬單→帳單 ×2 (see FIX-LOG.md, new
section). All gates re-run green. Ready for a FRESH full independent
proofread — round 4 (SOP §8 rule 4), which must also cover this fix
(all 8 pages re-rendered; p1/p5/p8 content-changed).

## Notes / incidents

- Render lock contention: the lock cycled through 6 holders
(fanout-en-fr, fanout-en-nl, fix-zh-tw-nl, fix-zh-tw-pt-r2,
fanout-en-pt, en-ko) while this build waited ~25 min; 120 s polls
missed 6 times, then 5 s tight polling (allowed per the task) was
used; claimed 17:53:15Z, render rc=0 17:54:13Z, webpdf rc=0
17:55:24Z, lock released cleanly 17:55:24Z (owner.txt verified
before release).
- Service restart ~17:48Z killed the first (120 s) render driver
while it was waiting (it held no lock); restarted as a 5 s
tight-poll driver (pid 2185), which claimed the lock.
- checks.py first run FAILed on two false positives: "TO-FILL" ×6 and
"cover" ×2 are core-inherited literals (TO-FILL box titles; "£100
covers" / "97. covers"), identical counts in the core and in
en-zh-cn. checks.py now asserts equality with the core instead of
zero; re-run PASS.
- webpdf.py invoked as `webpdf.py svg/ <out.pdf>` (SVG directory as
first arg, per the core KIT trap note); verified mtime + size +
text bytes after.
- OpenCC s2t alone is NOT sufficient for zh-tw: it leaves 爲/裏/喫/
想象/泄露/祕/統計周/平臺 and misses 着→著 in one entry. All 19
affected map entries were corrected against the W50 zh-tw precedent
(為 11/0, 裡 2/0, 想像 2/0, 週 8/0 in W50 en-zh-tw) and Taiwan
standard forms before applying.
- KIT hygiene: the en-zh-cn KIT lists a translated furniture line
  ("获奖者将于付印前补填"), but grep finds that string in NONE of the
  en-zh-cn edition files, map, or text.md — it is a stale claim in
  that KIT, not a shipped string. It is NOT repeated in this KIT:
  this edition's TO-FILL box bodies are kept English verbatim from
  the core ("The winner will be filled in here before printing.
  【TO-FILL Tn】").
