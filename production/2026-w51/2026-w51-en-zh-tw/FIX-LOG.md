# FIX LOG — W51 en-zh-tw E1–E4 cascade (build 3)

Edition `2026-w51-en-zh-tw` (English target × Chinese (Traditional)
reader, VOL.8). Core `core-en` build 7 (round-4 independent proofread
FINAL, 0 issues). Cascade agent: 2026-12-08.

## What was wrong

The core's build-5/6/7 fixes had not yet been ported to this edition
(last en-* edition pending):

- **E1** — "three days" for the Dec 16 → Dec 18 film openings (two days apart).
- **E2** — Ashes team news: the old sentence said Tongue replaced Wood;
  in fact Tongue replaced Gus Atkinson, and Wood was already out of the
  rest of the series (core build-5 F2, plus build-7 "already").
- **E3** — The third Test is a day Test with a red ball, not under lights.
- **E4** — Meta's 1,536,000 removed accounts are more than double 750,000.
- **P7** — CLEAN: the 8th golden sentence + attribution are whole in the
  middle column (quote y=2349.30/2382.67, attribution y=2437.04,
  x=538.5; drills column top clean). No orphan, no spacing fix needed.

## Pre-fix inventory (recorded before editing)

- `content34.py:17`: "open three days apart" + "Two films, three days — …"
- `content34.py:106`: "Josh Tongue comes in, and Mark Wood is out with
  a knee injury."
- `content34.py:117`: "played under lights — and the evening session …"
- `content56.py:17`: "That is double the 750,000 …"
- `content7.py:52`: "Two films, three days — and one very busy cinema."
- `content7.py:69`: Q102 stem "“Two ___, three days — …”" (instr 填空)
- No other `.py` occurrence of any old wording (full-edition grep).
- `ABSTRACT.txt`: no "three days" wording at all — the zh-tw abstract
  does not list the films — so NO abstract change (unlike en-de, whose
  abstract named the films). ABSTRACT.txt unchanged, 338 B, sha256
  `8c929b66769c69647c30b563e157fe1a89b777d251d26d27d147948d993d0ef9`.

## Fixes (content files only; svglib.py untouched)

Core build 7 and published sibling en-de agree verbatim on every fix
below (verified by `cmp` before rebuilding — no disagreement, no guess).

### E1 — "three days" → "two days" (4 places in .py)

- `content34.py:17` lede: `Two of the biggest films of the year open
  three days apart.` → `... open two days apart.`
- `content34.py:17` same-paragraph closing sentence: `Two films, three
  days — and one very busy cinema.` → `Two films, two days — and one
  very busy cinema.`
- `content7.py:52` golden sentence: same `three days` → `two days`.
- `content7.py:69` Q102 stem: `“Two ___, three days — and one very busy
  cinema.”` → `“Two ___, two days — and one very busy cinema.”`
  (Q102 key `films` unchanged; `instr="填空"` kept.)

### E2 — Ashes paragraph, whole-sentence replacement (content34.py:106)

- Old: `England have made one change: Josh Tongue comes in, and Mark Wood
  is out with a knee injury.`
- New: `England have made one change: Josh Tongue comes in for Gus
  Atkinson. Mark Wood is already out of the rest of the series with a
  knee injury.`
- Per the coordinator ruling 2026-12-07 19:41–19:43 UTC: full-sentence
  replacement to core build-7 wording (including "already"), not a
  partial edit. Byte-identical to core build-7 line 106 (verified with
  `cmp`).

### E3 — WHY ADELAIDE? box (content34.py:117)

- Old: `The third Test is played under lights — and the evening session
  is the hardest time to bat.`
- New: `The third Test is played in daylight, with a red ball — and the
  first session, in the Adelaide heat, is the hardest time to bat.`
- Byte-identical to core build-7 line 117.

### E4 — ban paragraph (content56.py:17)

- Old: `That is double the 750,000 it reported at the end of June.`
- New: `That is more than double the 750,000 it reported at the end of
  June.`
- Byte-identical to core build-7 line 17.

## Dependency check (before editing)

No exercise key or stem depends on the four fixed passages: registry
re-dumped from the edited sources (150 entries, 0 differ vs the
pre-fix registry); no key or note contains "three days", "Tongue",
"Wood", "Atkinson", "under lights" or "double". Q102 key `films`
unchanged. The only other "750,000" hits are quiz options (untouched).

## Rebuild

- `run.py` (scratch copy only): rc=0, zero warnings, TOTAL 150,
  MODEL 99 words. Flow ends identical to the build (P3-main 1665,
  P4-main 1345, P5-main 1345, P7-main 1787, P8-keys 2571/2560).
- SVG changes vs pre-fix baseline: p3, p4, p5, p7 only; p1, p2, p6, p8
  byte-identical. Text-node diff of the changed SVGs: exactly the four
  fixes plus re-wrapping, nothing else.
- `.text.md` regenerated from the sources: diff vs pre-fix is exactly
  6 lines (E1 lede, E2, E3, E4, golden sentence, Q102 stem). Registry
  keydiff vs core [150] (unchanged — translated Q150 writing label).
- Render lock `cascade-fix-en-zh-tw-e14`, claimed 06:38:24Z
  (1,075 MB available), render.py rc=0, webpdf.py rc=0, released
  cleanly 06:39:22Z. Lock waited through 2 holders
  (fix-ru-en-palladium, ru-fr-w51-cascade-fix); no other holder's lock
  touched; no stale-lock removal needed.
- Cards: 8 PNGs re-rendered; p3/p4/p5/p7 sizes changed, the other four
  re-rendered from byte-identical SVGs.

## Gates (all re-run on the rebuilt edition)

- `freeze.py baseline` (core build 7 self-reproduction): 8/8 SVGs
  byte-identical; core integrity intact.
- `freeze.py diff` core build 7 vs edition: TOTAL added CJK 1,701
  (per page 138/164/129/118/122/132/310/588), added Latin strings 185
  — substance byte-identical to the builder's build-2 freeze-diff.json.
  ADJUDICATED PASS: the four fixes restored the build-2 freeze state.
- `p8.py extract`: noted set 100/150 (same set as the build).
  `p8.py compare`: EXTRA_ONLY, missing=[], extra 26 (same list),
  keydiff=[150] — identical to the pre-cascade baseline.
  p8-test.svg byte-identical to pre-fix.
- P8 last key baseline measured in the rendered SVG (NOT flow cursor):
  y=2558.78 — identical to the independent proofreader's 2558.78;
  last ink row 2561, footer rule 2596, footer text 2624; 37.2 px clear.
- `occlusion_audit.py`: selftest OK, 0 flags.
- `checks.py`: PASS (8 golden sentences 2× each — the one expectation
  updated in the cascade scratch copy to the corrected "two days"
  wording; badge 1, footer 8, forbidden 0, TO-FILL 6 = core 6,
  "cover" 2 = core 2, page lines 1 each).
- `boxtitle_check.py`: 22 titles, 236 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal.
- `spill_sweep.py`: 36 boxes, 161 candidates, 0 SPILL, 161 OBSERVE.
- `pdftotext` print vs web: byte-identical, 46,512 bytes (raw) and
  100,250 bytes (-layout). Web PDF carries a real text layer.
- Three-way key check: (a) registry vs core 149/150 — only Q150;
  (b) pdftotext parse 142/150 with missing [1, 11, 28, 46, 64, 82,
  100, 112] — proven parse artifact, threeway.log byte-identical to
  the builder's; (c) key-in-article: 150 checked, 0 missing.
- D2 watch (re-run on the new cards): 330 junctions; 30 read 0px,
  9 read 1px, 60 read 2px — identical distribution to the
  round-1-independent scan. All 39 gap≤1 crops viewed: distinct,
  non-touching glyphs in every case. Only differences vs the build's
  scan are the P4 re-wrap shifts (TO-FILL T4 junction y=1427.2 →
  1463.7; "讀第|4" y=1138.4 → 1168.5; one extra gap=2 left-bracket row
  for the same T4 box). No fix needed. (No standalone D3 script exists
  for this edition; the D2 re-scan is the D3 verification pass.)
- Sorted-multiset diff of print text pre → post: only the four fixes
  plus re-wrapped line fragments and the blank-line count shift
  (780 → 776); web diff identical; print/web sorted multisets
  identical. Nothing else changed.
- Old wording grep across all `.py` + `.text.md` + print/web raw and
  -layout text layers: 0 occurrences (`three days`, `under lights`,
  `evening session`, `That is double the`, `comes in, and Mark Wood`).
  New wording present in both text layers (E2 sentence split across
  pdftotext line fragments by column interleave, as expected; verified
  in the raw text, in the SVG text nodes, and on the P4 card).

## Printed verification (rendered PDFs, pdftotext + card views)

- Print PDF: `The-Lucerna-VOL8-en-zh-tw.pdf` — 17,518,496 B, sha256
  `fa7cfe3cbbfc77da16fbf42063283d941e7b8f3e3171df8a6a7fc2b12ae4d1be`
  (was 17,518,427 B,
  `1028d39efd08ac41147c8592e80c38a03ef3bc314defb6f7ead68ea1d5fff733`).
- Web PDF: `The-Lucerna-VOL8-en-zh-tw.web.pdf` — 2,127,148 B (< 7 MB),
  sha256 `22dad1fb10c6a3278bf39b137b3705262233dd22405232aebea83b275e1e9467`
  (was 2,127,078 B,
  `5c4307ef4edb8250735d16e0a33a7bdabd47567b9853992d194d7a40b5d01b90`).
- Text export: `2026-w51-en-zh-tw.text.md` — 50,457 B, sha256
  `4f2a3c74f53064347761eb4126a3178a77e88911d21ade407b75f95b84dd90e6`
  (was 50,371 B,
  `123fb4dfdc9e962fb43f7bf62565381eb6d696b386b0aef9f41178cda1f9aaf3`).
- ABSTRACT.txt: unchanged (see above).
- SVG sha256 (first 16 chars): p1 f6452927b33cc47a, p2 7f8879936384f958,
  p3 edb130465d386d49, p4 81bf82711f747786, p5 3e9b4b8da11aee34,
  p6 0f8413570b8b3d70, p7 bfa3f4cd809cb31c, p8 96141c3defd2ff939.
- P3 card viewed: "open two days apart" in the lede; closing "Two
  films, two days — and one very busy cinema." intact; TO-FILL T3
  intact; no overflow/overlap; footer clean.
- P4 card viewed: fixed Ashes sentence reads in full, reflow fits
  inside the column; WHY ADELAIDE? box reads in full and fits;
  TO-FILL T4/T5 intact; no overflow/overlap; footer clean.
- P5 card viewed: "That is more than double the 750,000 it reported
  at the end of June." reads in full, fits in the column; no
  overflow/overlap; footer clean.
- P7 card viewed: golden sentence "Two films, two days — and one very
  busy cinema." and Q102 "“Two ___, two days — and one very busy
  cinema.”" both read in full; 8th quote + attribution whole in the
  middle column; no overflow/overlap; footer clean.
- P8 card viewed: keys end clear of the footer ("102. films" in the
  P7 key list; Q80 "Young people are going online.", no "still").
  P8 SVG is byte-identical to pre-fix, so the card is unchanged from
  the round-1-independent viewing except for the re-render.
- TO-FILL ×6 all present and unfilled (T1–T6, incl. P2 weather).

## Note on the slim-print gate (flagged for the coordinator)

The brief's gate line names a slim print PDF (JPEG passthrough +
A4×150 q80, < 1 MB). No W51 production print PDF is slimmed — the
core build 7 (16,610,833 B) and every published en-* cascade
(including en-de, 16,618,039 B) ship the fat render.py output, and
the brief's own named step alone does NOT reach < 1 MB for this CJK
edition. Measured on a scratch copy of the rebuilt print PDF
(edition artifact untouched, text layer byte-identical in both cases):
jpeg passthrough → 1,428,782 B; passthrough + font_dedup →
679,121 B (< 1 MB). The edition's print PDF is left fat per the
uniform W51 pattern; the slim numbers above are recorded so the
coordinator can slim at insert time if desired.

## Status

All gates green. Rendered 2026-12-08 06:38–06:39Z. No commit, no push,
no change to the core. Ready for a FRESH full independent proofread —
round 2 (SOP §8 rule 4). Handoff to the coordinator.

## Files

- Cascade logs:
  `hidden_files/w51/scratch-fix-en-zh-tw-e14/` (apply_e14.py,
  svg-pre.sha, svg-post.sha, svg-post-edition.sha, svg-post-final.sha,
  svg-textdiff.txt, run-cascade.log, dump-cascade.log,
  registry-post.json, registry-pre.json, export_text.py,
  export-cascade.log, text-pre.md, print-pre.txt, web-pre.txt,
  print-pre-layout.txt, web-pre-layout.txt, render_driver.sh,
  render.log, freeze-base/, freeze-baseline.log, freeze-diff.json,
  freeze-diff.log, p8-extract.json/.log, p8-compare.json/.log,
  occlusion.log, checks.py, checks.log, boxtitle.log, spill.log,
  print.txt, web.txt, print-layout.txt, web-layout.txt,
  pre-sorted.txt, post-sorted.txt, web-pre-sorted.txt,
  web-post-sorted.txt, three_way_check.py, threeway.log,
  registry.json, d2_scan2.py, d2_scan.log, d2_small.json,
  d2_tight.json, d2_crops.py, d2_crops_tight.py, d2_crops.png,
  print-fat.pdf, print-slim.pdf, print-slim.txt, slim.log,
  print-slim-dedup.pdf, print-slim-dedup.txt, dedup.log,
  prefix-check/, build/)
- WEEKLY-KIT.md §3 refreshed to the post-cascade SHAs/sizes.

---

# Correction fix — SC fonts → TC, 隱秘→隱祕, web PDF re-slim (2026-12-09/10)

Edition `2026-w51-en-zh-tw` (English target × Chinese (Traditional)
reader, VOL.8). Already published; independent proofread flagged the
same defect class as de-zh-tw, coordinator verified all three items
(run-log 2026-12-09 en-zh-tw section). Core `core-en` untouched.
Correction fix agent: 2026-12-10 ~00:35–01:00 UTC.

## Defects (all coordinator-verified)

1. **MAIN — Chinese set in SC fonts, not TC.** The edition's own
   `svglib.py` used `_sc_index` (TTC index 2, SC) with families
   hardcoded "Noto Serif CJK SC" / "Noto Sans CJK SC". Local print
   PDF (17,518,496 B) pdffonts: 19 CJK subsets, all CJKsc, 0 CJKtc.
   Published web PDF (SHA `22dad1fb…`) likewise all CJKSC.
2. **Web PDF unslimmed:** 2,127,148 B, 7/7 FlateDecode.
3. **Minor, 1 character:** `隱秘部分` (text.md:687, source
   content56.py:110) → `隱祕部分` (Taiwan standard; `秘` is the
   mainland-side writing). NOT defects, left unchanged: `平台`'s 台
   (correct Taiwan usage) and `看電影吃的`'s 吃 (Taiwan modern usage).

## Pre-fix inventory (recorded before editing)

- `svglib.py:11` `def _sc_index`, `:15` `endswith("SC")`, `:25`
  `_IDX` built from `_sc_index`, `:52` comment "Noto Serif CJK SC",
  `:76–77` `_FAMILY` "Noto Serif CJK SC" / "Noto Sans CJK SC".
  (`:49` comment already said TC; `:114` already said "SC/TC" —
  both left as is.)
- `content56.py:110` gloss: "the dark web = 互聯網的隱秘部分。"
- Pre-fix 4 SHA: text
  `4f2a3c74f53064347761eb4126a3178a77e88911d21ade407b75f95b84dd90e6`
  50,457 B; print
  `fa7cfe3cbbfc77da16fbf42063283d941e7b8f3e3171df8a6a7fc2b12ae4d1be`
  17,518,496 B; web
  `22dad1fb10c6a3278bf39b137b3705262233dd22405232aebea83b275e1e9467`
  2,127,148 B; ABSTRACT
  `8c929b66769c69647c30b563e157fe1a89b777d251d26d27d147948d993d0ef9`
  338 B.
- Determinism check first: the pristine scratch build copy
  reproduced the shipped SVGs byte-identically (all 8 SHAs match
  the E1–E4 cascade record), so the rebuild below is a true
  before/after comparison, not a rebuild drift.

## Fixes (edition files only; tools + core-en untouched)

### Fix 1 — SC → TC fonts (`svglib.py`, edition copy only)

- `svglib.py:11` `def _sc_index` → `def _tc_index`
- `svglib.py:15` `endswith("SC")` → `endswith("TC")`
- `svglib.py:25` `_IDX` built from `_tc_index`
- `svglib.py:52` comment "Noto Serif CJK SC" → "Noto Serif CJK TC"
- `svglib.py:76–77` `_FAMILY`: `Noto Serif CJK TC` /
  `Noto Sans CJK TC`
- Verified at import: `_IDX` is 3 for all four TTCs (Serif/Sans,
  Regular/Bold); TTC index 3 confirmed TC by face-name listing
  (`Noto Serif CJK TC` / `Noto Sans CJK TC`, Regular + Bold).

### Fix 2 — 1 character (`content56.py:110`)

- Old: `f.gloss("a breach = 入侵計算機系統；a database = 信息庫；the dark web = 互聯網的隱秘部分。")`
- New: same line with `隱祕部分` (only `秘` → `祕`).
- No other `.py` occurrence of `隱秘` (full-edition grep: 1 hit,
  this line only). `平台`'s 台 and `看電影吃的`'s 吃 untouched.

## Rebuild

- `run.py` (scratch copy only): rc=0, zero warnings, TOTAL 150,
  MODEL 99 words. Flow ends identical to the cascade (P3-main 1665,
  P4-main 1345, P5-main 1345, P7-main 1787, P8-keys 2571/2560).
- Registry re-dumped pre/post: byte-identical JSON (150 entries,
  0 differ) — the gloss change is not a registry entry.
- SVG text-node multiset diff pre → post: exactly one string,
  `網的隱秘部分。` → `網的隱祕部分。` (a re-wrapped fragment of the
  gloss line); 2,289 text nodes both sides. All 8 SVGs changed
  (font metrics re-wrap); content change is the one gloss only.
- Render lock `w51-fix-en-zh-tw`, claimed 00:38:33Z (3,317 MB
  available), render.py rc=0, webpdf.py rc=0, released cleanly.
  The fr-de builder held the lock before this fix (released
  00:38Z); waited, never touched another agent's lock. Cards: 8
  PNGs re-rendered (p1 1,228,989 B; p2 1,225,900 B; p3 1,256,175 B;
  p4 1,109,523 B; p5 1,227,233 B; p6 1,008,419 B; p7 1,111,768 B;
  p8 1,412,930 B).
- Web PDF re-slim (`tools/flate_to_jpeg.py --quality 80`):
  2,130,319 → 806,513 B (37.9%); 7 swapped, 0 already JPEG,
  0 skipped. See `SLIM-LOG.md` (created).

## Gates (all re-run on the rebuilt edition)

- `verify.py` (new in this directory, adapted from de-zh-tw's
  verify.py with en-specific expectations): build copy rc=0;
  edition dir after shipping rc=0 — 80 PASS, 0 FAIL. TOTAL 150,
  numbering continuous, SVGs byte-identical after the run, SIMP
  probe `{}`, registry freeze vs core (only Q150 translated label),
  P8 floor 11.25pt, MUSTER/MODEL 99 words, P8 last text row
  y=2558.78 (identical to the cascade measurement; footer rule
  2596, footer text 2624).
- `freeze.py diff` (core-en SVG vs edition SVG): TOTAL added CJK
  1,701 (per page 138/164/129/118/122/132/310/588), added Latin
  strings 185 — identical totals to the pre-fix (E1–E4 cascade)
  baseline. ADJUDICATED PASS: the fix restored no content change;
  every difference is the explanation-layer translation.
- `p8.py extract`: noted set 100/150 (same set as the build).
  `p8.py compare`: EXTRA_ONLY, missing=[], extra 26 (same list),
  keydiff=[150] — identical to the pre-fix baseline.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired,
  clean controls silent); real audit 0 flags; core 0 flags.
- `.text.md` re-export: diff vs pre-fix is exactly 1 line
  (text.md:687, 隱秘→隱祕); 隱秘 0× / 隱祕 1×; 1,343 lines;
  numbering continuous 1–150; Answers section byte-identical to
  pre-fix; item 150 intact (`150. [B1] 寫作 — 開放題——見寫作框；範文在框內 (按內容要點評分)`).
- `pdftotext` print vs web: byte-identical, 46,512 bytes (raw) and
  100,250 bytes (-layout). Web PDF carries a real text layer.
- Render diff web-vs-slim worst 0.000327 (p1) ≤ 0.0005 gate
  (p1 0.000327, p2 0.000187, p3 0.000231, p4 0.000217,
  p5 0.000187, p6 0.000000, p7 0.000058, p8 0.000105); 8 pages.

## TC font verification

- Print PDF `pdffonts`: 19 subsets, all `NotoSerifCJKtc-*` /
  `NotoSansCJKtc-*`; **0** `CJKsc` fonts. (Before: only SC.)
- Web PDF (unslimmed + slim) families: `Noto Serif CJK TC` /
  `Noto Sans CJK TC` only (webpdf.py font report + `pdffonts`:
  `LucernaNotoSansCJKTC-*` / `LucernaNotoSerifCJKTC-*`).
- All 8 shipped SVGs: 44 `font-family="Noto Serif CJK TC"` +
  427 `font-family="Noto Sans CJK TC"` elements, 0 SC.
- SC-vs-TC reference renders (same chars, Noto Serif CJK Regular,
  TTC index 2 vs 3) differ: 過 0.06874, 還 0.09743
  (mean abs diff / 255). 啟/別 do not occur in this edition
  (0× each); 過 ×7 (all in 過去), 還 ×1 (還是).
- Spot-check on the rendered cards (zoomed crops in
  `scratch-correction-en-zh-tw-dec09/tc-spotcheck.png`,
  `tc-zoom.png`, `tc-zoom-huan.png`): 過 (P3 過去時改寫, P7
  過去分詞) and 還 (P2 還是讀一本書) show the Taiwan-standard
  two-dot 辶, matching the TC reference, not the one-dot SC
  reference.

## Expanded sweep (whole text, beyond the reported items)

- Simplified leftovers: OpenCC `STCharacters.txt`, Simplified-only
  set (3,810 chars: simplified form not among its traditional
  options). `.text.md` 0, `ABSTRACT.txt` 0, all 6 build sources 0,
  `bslib4.py` 0. Only hits are in code comments, never rendered:
  `svglib.py:96` 體/帶 ("自帶的", quoting SOP wording) and
  `svglib.py:343` 陽 ("重陽", the Double Ninth illustration
  subject). `verify.py` SIMP probe `{}`.
- Mainland place names / terms — adjudicated per hit:
  - 搜索 ×3 (content12.py:70,84,85; Google Trends captions
    "世界正在搜索什麼", "搜索熱度在一天中會變化",
    "相對熱度，並非精確搜索次數"): mainland wording — Taiwan
    Google Trends uses 搜尋熱度. Genuine finding, PRE-EXISTING
    (both proofread rounds passed it), NOT changed: outside this
    fix's 3-defect scope; coordinator to rule (fresh proofread
    round can decide 搜索→搜尋).
  - 概率 ×1 (content56.py:128, Q84 note "市場認為加息概率約為75%"):
    mainland wording — Taiwan standard is 機率. Genuine finding,
    PRE-EXISTING (same note in the zh-cn sibling uses 概率, the
    wording came from the mainland side), NOT changed: same scope
    reason as 搜索; coordinator to rule.
  - 信息庫 ×1 (content56.py:110 gloss): NOT a defect — round 1
    proofread explicitly quoted this gloss without flagging it;
    信息 is acceptable Taiwan usage in this compound. Unchanged.
  - 曼城 ×1 (ABSTRACT.txt): NOT a defect — 曼城 is the standard
    abbreviation in Taiwan sports press too. Unchanged.
  - 平台 台 ×1 (Q66 note), 看電影吃的 吃 ×1 (Q148 note): NOT
    defects — correct Taiwan usage, per the brief. Unchanged.
  - No other mainland terms anywhere: no 视频/软件/网络/质量/
    水平/激活/打印/鼠标/屏幕/程序/博客/光盘/互联网/文件夹/
    数据/服务器/账号; no mainland place names (德累斯顿/
    安哈尔特/萨克森/曼彻斯特/伦敦/伯明翰/爱丁堡/悉尼/
    墨尔本/新西兰/澳大利亚/阿森纳 0). Place names present are
    Taiwan forms: 曼徹斯特, 曼聯, 英國, 蘇格蘭, 愛爾蘭.
  - Variant chars: 秘 0× / 祕 1× in text.md (the fixed 隱祕);
    為/着/启/众/钟/里/周 0× as mainland variants.
- Unresolved items for the coordinator: the two pre-existing
  mainland-wording findings above (搜索 ×3, 概率 ×1) — reported,
  not changed. Nothing else outstanding.

## Printed verification (rendered PDFs, pdftotext + card views)

- Print PDF: `The-Lucerna-VOL8-en-zh-tw.pdf` — 17,524,696 B, sha256
  `bd0fb1200550425f27b7d9925d6e5312b428029405be95033a480aa50b5f71b8`
  (was 17,518,496 B,
  `fa7cfe3cbbfc77da16fbf42063283d941e7b8f3e3171df8a6a7fc2b12ae4d1be`).
- Web PDF: `The-Lucerna-VOL8-en-zh-tw.web.pdf` — 806,513 B (< 7 MB),
  sha256 `202de71163f5f55db1e8d231c6b98e08852b3cf4870fd5bbf9c8a024bd62db25`
  (was 2,127,148 B,
  `22dad1fb10c6a3278bf39b137b3705262233dd22405232aebea83b275e1e9467`).
- Text export: `2026-w51-en-zh-tw.text.md` — 50,457 B, sha256
  `cd41e1b004def6fcfa5e7efde40e566d6cbb5768f5f0dcb71f32b6b9f412e000`
  (was 50,457 B,
  `4f2a3c74f53064347761eb4126a3178a77e88911d21ade407b75f95b84dd90e6`).
- ABSTRACT.txt: unchanged, 338 B, sha256
  `8c929b66769c69647c30b563e157fe1a89b777d251d26d27d147948d993d0ef9`.
- SVG sha256 (first 16 chars): p1 5d4600805c238fcc, p2 7d39c92d8f45325a,
  p3 259571870489294b, p4 911817e1dd082d55, p5 49857cddc098b9be,
  p6 ed6bbbff5d515fd3, p7 d3e8b746535a2cf3, p8 825e764bf1400e03.
- P8 last key baseline (SVG `<text y>`): y=2558.78 — identical to
  the cascade measurement; last ink row 2561, footer rule 2596,
  footer text 2624; 37.2 px clear.
- TO-FILL ×6 all present and unfilled (T1–T6). No overflow/overlap
  (occlusion audit 0 flags); no other content changed (SVG text-node
  multiset diff = the one gloss only).

## Status

All gates green. Rendered 2026-12-10 00:38–00:39Z. No commit, no push,
no change to the core. Ready for a FRESH full independent proofread —
round 2 (SOP §8 rule 4), which must also cover this fix (all 8 pages
re-rendered). Handoff to the coordinator.

## Files

- Fix logs:
  `hidden_files/w51/scratch-correction-en-zh-tw-dec09/` (build/,
  svg-pre.sha, svg-post.sha, registry-pre.json, registry-post.json,
  dump_registry.py, text-pre.md, text-post.md, render.log,
  webpdf.log, web-orig-flate.pdf, slim.log, freeze-diff.json,
  freeze-diff.log, p8-extract.json/.log, p8-compare.json/.log,
  occlusion.log, occlusion-core.json, occlusion.json,
  verify-build.log, verify-edition.log, print.txt, web-slim.txt,
  print-layout.txt, web-slim-layout.txt, renderdiff/,
  tc-spotcheck.png, tc-zoom.png, tc-zoom-huan.png)
- New in the edition dir: `verify.py`, `SLIM-LOG.md`.
- WEEKLY-KIT.md refreshed to the post-fix SHAs/sizes (new
  "Correction fix" section + proofread record note).

---

# Correction fix round 2 — Taiwan usage: 搜尋 / 機率 / 帳號・帳單 (2026-12-10)

Edition `2026-w51-en-zh-tw` (English target × Chinese (Traditional)
reader, VOL.8). Already published; independent proofread round 3
verdict **NOT FINAL — 3 issues** (`proofread-round3.md`), all Taiwan
usage in the Chinese explanation layer. Core `core-en` untouched.
Correction fix agent (round 2): 2026-12-10 ~01:05–01:20 UTC.

## Defects (all coordinator-verified, round 3 §2e/§4)

1. **搜索 ×3 → 搜尋** (Taiwan standard; Google Trends UI: 搜尋熱度).
2. **概率 ×1 → 機率** (Taiwan standard for probability).
3. **賬號 ×4 + 賬單 ×2 → 帳號 / 帳單** (Taiwan standard 帳號/帳單/帳戶;
   this edition's 賬 was a mechanical 1:1 conversion of the zh-cn
   sibling's 账号/账单).

## Pre-fix inventory (recorded before editing)

- `content12.py:70,84,85` 搜索 ×3; `content56.py:128` 概率 ×1;
  `content56.py:26,31,45,59,132` 賬 ×5 (賬號 ×4, 賬單 ×1);
  `content8.py:54` 賬單 ×1. Text.md lines 75, 89, 91 / 1211 /
  579, 1173, 1185, 1193, 1215 / 1299. No other `.py` occurrence.
- Pre-fix 4 SHA: text
  `cd41e1b004def6fcfa5e7efde40e566d6cbb5768f5f0dcb71f32b6b9f412e000`
  50,457 B; print
  `bd0fb1200550425f27b7d9925d6e5312b428029405be95033a480aa50b5f71b8`
  17,524,696 B; web
  `202de71163f5f55db1e8d231c6b98e08852b3cf4870fd5bbf9c8a024bd62db25`
  806,513 B; ABSTRACT
  `8c929b66769c69647c30b563e157fe1a89b777d251d26d27d147948d993d0ef9`
  338 B.
- Determinism check first: the pristine scratch build copy reproduced
  the shipped SVGs byte-identically (8/8 SHAs match the round-1 fix
  record), and the adapted text export (`export_text_r2.py`, adapted
  from the core-en `export_text.py`: zh-tw header + ANSWERS heading
  `ANSWERS　全部答案及簡要註釋（第1–8頁）`) reproduced the shipped
  `.text.md` byte-identically — so the rebuild below is a true
  before/after comparison, not rebuild drift. (One export-script trap
  caught en route: my first ANS heading used 解 U+89E3 for 釋 U+91CB,
  so the P8 keys-flow paras were not truncated; fixed, export then
  byte-identical.)

## Fixes (edition .py files only; tools + core-en untouched)

### Fix 1 — 搜索 → 搜尋 (content12.py, ×3)

- `:70` `世界正在搜索什麼` → `世界正在搜尋什麼`
- `:84` `搜索熱度在一天中會變化。` → `搜尋熱度在一天中會變化。`
- `:85` `相對熱度，並非精確搜索次數。` → `相對熱度，並非精確搜尋次數。`

### Fix 2 — 概率 → 機率 (content56.py:128, ×1)

- Q84 note `市場認為加息概率約為75%` → `市場認為加息機率約為75%`

### Fix 3 — 賬號 → 帳號 (×4), 賬單 → 帳單 (×2)

- `content56.py:26` P5 gloss `你在網站上的賬號` → `你在網站上的帳號`
- `content56.py:31` Q65 note `Meta刪除了153.6萬個賬號` →
  `Meta刪除了153.6萬個帳號`
- `content56.py:45` Q71 note `account = 你在網站上的賬號` →
  `account = 你在網站上的帳號`
- `content56.py:59` Q75 matching `賬號 b` → `帳號 b`
- `content56.py:132` Q86 note `自1月起能源賬單為2166英鎊` →
  `自1月起能源帳單為2166英鎊`
- `content8.py:54` Q128 note `能源賬單漲至2166英鎊` →
  `能源帳單漲至2166英鎊`

All 10 replacements applied with per-file count assertions
(3/1/4+1/1) in both the edition sources and the scratch build copy;
edition == build sources after the edit. Old wording 0× in all
edition `.py` after the fix.

## Rebuild

- `run.py` (scratch copy only): rc=0, zero warnings, TOTAL 150,
  MODEL 99 words. Flow ends identical to round 1 (P3-main 1665,
  P4-main 1345, P5-main 1345, P7-main 1787, P8-keys 2571/2560).
- Registry re-dumped pre/post: 150 entries; exactly 6 note-only
  diffs (Q65, Q71, Q75, Q84, Q86, Q128 — the fixed notes); **all 150
  keys byte-identical**.
- SVG changes vs pre-fix: p1, p5, p8 only; p2, p3, p4, p6, p7
  byte-identical. Text-node multiset diff (2,289 nodes both sides):
  exactly the 10 fix fragments (re-wrap splits), nothing else.
  New SVG sha256 (first 16): p1 9b7683a216e6f0f7, p2 7d39c92d8f45325a,
  p3 259571870489294b, p4 911817e1dd082d55, p5 27392d98367d6542,
  p6 ed6bbbff5d515fd3, p7 d3e8b746535a2cf3, p8 c52fffb792a3c87d.
- Render lock `w51-fix-en-zh-tw-r2`, claimed 01:10:13Z at first
  attempt (1,303 MB available), render.py rc=0, webpdf.py rc=0,
  released cleanly 01:11:38Z. No other holder waited on; no other
  agent's lock touched. Cards: 8 PNGs re-rendered (p8 1,412,920 B;
  p1 1,228,338 B; p5 1,227,206 B; the other five re-rendered from
  byte-identical SVGs).
- Web PDF re-slim (`tools/flate_to_jpeg.py --quality 80`):
  2,130,104 → 806,298 B (37.9%); 7 swapped, 0 already JPEG,
  0 skipped. See `SLIM-LOG.md` (new section).

## Gates (all re-run on the rebuilt edition)

- `verify.py` (edition dir): rc=0 — **80 PASS, 0 FAIL**. TOTAL 150,
  numbering continuous, SIMP probe `{}`, registry freeze vs core
  (only Q150 translated label), notes translated 120/150, P8 floor
  11.25pt, MODEL 99 words, P8 last text row y=2558.78 (identical to
  the round-1 measurement; footer rule 2596, footer text 2624).
- `freeze.py diff` (core-en SVG vs edition SVG): TOTAL added CJK
  1,701 (per page 138/164/129/118/122/132/310/588), added Latin
  strings 185 — identical totals to the pre-fix (round-1) baseline.
  ADJUDICATED PASS: the fix changed no content beyond the 3 issues;
  every difference is the explanation-layer translation.
- `p8.py extract`: noted set 100/150 (same set as the build).
  `p8.py compare`: EXTRA_ONLY, missing=[], extra 26 (same list),
  keydiff=[150] — identical to the pre-fix baseline.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired,
  clean controls silent); edition svg **0 flags**; core 0 flags.
- `.text.md` re-export: diff vs pre-fix is exactly 10 lines
  (75, 89, 91, 579, 1173, 1185, 1193, 1211, 1215, 1299 — the 3
  issues); 50,457 B, unchanged byte count. Answers section: 150
  lines, numbering 1–150 continuous, **0 key diffs vs pre-fix**,
  item 150 byte-identical
  (`150. [B1] 寫作 — 開放題——見寫作框；範文在框內 (按內容要點評分)`).
  The Answers tail was backed up before re-export
  (`answers-tail-pre.md`) as guard against the `append_answers.py`
  fullwidth-bracket bug; the export used the registry-direct path
  and the tail diff is exactly the 6 fixed notes.
- `pdftotext` print vs web (shipped files): byte-identical, 46,512
  bytes (raw) and 100,250 bytes (-layout). Web PDF carries a real
  text layer. Shipped print text layer: new forms on 8 lines
  (Trends ×3, P5 gloss ×1, P8 keys Q75/Q84/Q86/Q128), old wording 0×.
- Render diff web-vs-slim worst 0.000327 (p1) ≤ 0.0005 gate
  (p1 0.000327, p2 0.000187, p3 0.000231, p4 0.000217,
  p5 0.000187, p6 0.000000, p7 0.000058, p8 0.000105); 8 pages.
  Identical numbers to round 1 (same images, same quality).
- TC fonts unchanged by this fix: print PDF `pdffonts` CJK subsets
  all `NotoSansCJKtc-*` / `NotoSerifCJKtc-*`, **0** `CJKsc`; web PDF
  `LucernaNotoSansCJKTC-*` / `LucernaNotoSerifCJKTC-*`, 0 `CJKsc`.

## Expanded sweep (whole text, beyond the reported items)

- 搜索 / 概率 / 賬: **0×** in `.text.md`, all 6 build sources, all 8
  shipped SVGs, and the shipped print/web text layers. New forms:
  搜尋 ×3, 機率 ×1, 帳號 ×4, 帳單 ×2 (text.md lines).
- Mainland-wording battery over post-fix `.text.md` (視頻/軟件/網絡/
  打印/質量/屏幕/鼠標/光盤/文件夾/數據/服務器/寬帶/公交/地鐵/
  出租車/摩托/土豆/西紅柿/黃瓜/玉米/激活/定制/會員/水平/約會/
  寒假/洗手間/衛生間/饅頭/普通話/大陸/互聯網/程序/博客): 0 hits
  except the two already-adjudicated items below.
- Pre-adjudicated, untouched and intact: 平台's 台 ×1, 看電影吃的
  吃 ×1, 信息庫 ×1 (the 信息 hit), 曼城 ×1 (ABSTRACT.txt).
- 計算機系統 ×2 (text.md:687, 795): round 3 §2e reviewed and
  accepted as defensible Taiwan technical usage — NOT flagged,
  unchanged.

## Printed verification (rendered PDFs, pdftotext + card views)

- Print PDF: `The-Lucerna-VOL8-en-zh-tw.pdf` — 17,524,698 B, sha256
  `60cbeea7da5d555d876518883922ee663134388c3be3c536fb814c239f4fd18b`
  (was 17,524,696 B,
  `bd0fb1200550425f27b7d9925d6e5312b428029405be95033a480aa50b5f71b8`).
- Web PDF: `The-Lucerna-VOL8-en-zh-tw.web.pdf` — 806,298 B (< 7 MB),
  sha256 `5f7ec382007f5cf32699cdc27285b52ddb3d7a205e0b47deb893239a296ad1f0`
  (was 806,513 B,
  `202de71163f5f55db1e8d231c6b98e08852b3cf4870fd5bbf9c8a024bd62db25`).
- Text export: `2026-w51-en-zh-tw.text.md` — 50,457 B, sha256
  `bc7005353a5b8998d521e7ab4a795754da0c6feb8c60598591d0fc29f9a58d4b`
  (was 50,457 B,
  `cd41e1b004def6fcfa5e7efde40e566d6cbb5768f5f0dcb71f32b6b9f412e000` —
  same byte count; diff is exactly the 10 fix lines).
- ABSTRACT.txt: unchanged, 338 B, sha256
  `8c929b66769c69647c30b563e157fe1a89b777d251d26d27d147948d993d0ef9`.
- P1 card viewed: `世界正在搜尋什麼` + box note `搜尋熱度在一天中會
  變化。相對熱度，並非精確搜尋次數。` read in full, fits in the box;
  no overflow/overlap; footer clean.
- P5 card viewed: gloss `an account = 你在網站上的帳號` reads in
  full, fits in the column; no overflow/overlap; footer clean.
- P8 card viewed: P8 keys `75. b (帳號 b)`, `84. C (市場認為加息機率
  約為75%)`, `86. A (自1月起能源帳單為2166英鎊)`,
  `128. B (能源帳單漲至2166英鎊)` all read in full; keys end clear
  of the footer; no overflow/overlap.
- TO-FILL ×6 all present and unfilled (T1–T6). No other content
  changed (SVG text-node multiset diff = the 10 fix fragments only).

## Status

All gates green. Rendered 2026-12-10 01:10–01:11Z. No commit, no
push, no change to the core. Ready for a FRESH full independent
proofread — round 4 (SOP §8 rule 4), which must also cover this fix
(all 8 pages re-rendered, p1/p5/p8 content-changed). Handoff to the
coordinator.

## Files

- Fix logs:
  `hidden_files/w51/scratch-correction-en-zh-tw-r2-dec09/` (build/,
  svg-pre.sha, svg-post.sha, svg-post-edition.sha, registry-pre.json,
  registry-post.json, dump_registry.py, export_text_r2.py,
  export_text_dbg.py, text-pre.md, text-post.md, answers-tail-pre.md,
  answers-tail-post.md, run-pristine.log, run-post.log, render.log,
  render-driver.sh, render-driver.log, webpdf.log, web-orig-flate.pdf,
  slim.log, freeze-diff.json, freeze-diff.log, p8-extract.json/.log,
  p8-compare.json/.log, occlusion.log, occlusion-core.json,
  occlusion-core.log, occlusion.json, verify-edition.log, print.txt,
  web-slim.txt, print-layout.txt, web-slim-layout.txt, web-orig.txt,
  web-orig-layout.txt, print-edition.txt, web-edition.txt,
  print-edition-layout.txt, web-edition-layout.txt, renderdiff/)
- SLIM-LOG.md: new round-2 section. WEEKLY-KIT.md refreshed to the
  post-fix SHAs/sizes (new "Correction fix round 2" section).
