# FIX-LOG — 2026-w51-de-zh-tw (fix round, 2026-12-09)

Fix agent for independent proofread round 2 (verdict NOT FINAL — 3 issues,
all coordinator-verified). All three fixed, whole edition re-rendered,
all mechanical gates re-run green. Ready for a fresh full proofread round.
No insert, no commit, no push, no index.json change.

Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-de-zh-tw-dec09/`
(all render intermediates there; never /tmp. Pre-fix SHAs + Answers-tail
backup in `scratch-fix-de-zh-tw-dec09/backup/`.)

## Fix 1 — P8 answer 40 note: mainland transliteration of Dresden

- `content34.py:118`: `紐倫堡和德累斯頓` → `紐倫堡和德勒斯登`
  (Taiwan usage; mainland: 德累斯頓). 紐倫堡 unchanged (correct Taiwan usage).
- Consequence: re-rendered P8 SVG + re-exported `.text.md` line 1281
  (`40. [A2] 選擇題 — A (紐倫堡和德勒斯登)`). Diff of the new `.text.md`
  vs the pre-fix export is exactly that one line.
- German stem untouched (core text).

## Fix 2 — ABSTRACT.txt: mainland name for Sachsen-Anhalt

- `ABSTRACT.txt` (whole file, single line): `薩克森-安哈爾特州` →
  `薩克森-安哈特邦` (Taiwan Judicial Yuan usage; mainland uses 安哈爾特 + 州).
- `WEEKLY-KIT.md:203`: the quoted ABSTRACT updated to match verbatim.
- ABSTRACT stays single line, no ASCII double quotes, no trailing newline;
  306 → 303 B. ABSTRACT is not rendered into the PDFs.

## Fix 3 — Chinese set in SC fonts, not TC

- Root cause: this edition's OWN `svglib.py` copy hardcoded SC
  (`_sc_index` picked the TTC face whose name ends "SC", i.e. index 2;
  `_FAMILY` named `Noto Serif CJK SC` / `Noto Sans CJK SC`).
- Change (edition copy ONLY — nothing under
  `/home/hatch/workspace/weekly-git/tools/` touched, no other edition,
  no core-de):
  - `svglib.py:11` `def _sc_index` → `def _tc_index`
  - `svglib.py:15` `endswith("SC")` → `endswith("TC")`
  - `svglib.py:25` `_IDX` built from `_tc_index`
  - `svglib.py:76–77` `_FAMILY`: `Noto Serif CJK TC` / `Noto Sans CJK TC`
  - comments at lines 49, 52, 113 updated SC → TC (face in use)
  - line 134 already said "SC/TC", left as is.
- Verified at import: `_IDX` is 3 for all four TTCs (Serif/Sans,
  Regular/Bold); TTC index 3 confirmed TC by face-name listing.
- Whole edition re-rendered (8 pages). Flow numbers unchanged:
  TOTAL 150, 0 FLOW OVERFLOW / TOO WIDE, P8-keys 2327, P7 col3 1395.5.

## Re-render

- Build in the fix scratch copy only (`run.py` never in the edition dir).
- Render lock `tools/render.lock.d/`: claimed 2026-12-09 23:47:33Z as
  `w51-fix-de-zh-tw`, released cleanly 23:48:20Z (own marker only).
  Memory before each step 582–709 MB available (≥500 MB gate).
  Waited for a memory window first: available was 226–507 MB
  23:39–23:47Z, then 662 MB at 23:47:28Z.
- 8 cards + print PDF merged + web PDF via `tools/webpdf.py`.
  Print PDF 8,561,859 B (was 8,554,212 B); unslimmed web PDF
  1,571,343 B (was 1,570,477 B); text bytes 45,941 (unchanged).
- Shipped into the edition dir: `svg/` (8), `cards/` (8), print PDF,
  web PDF. Unslimmed web PDF kept only as `scratch-fix-de-zh-tw-dec09/web-orig-flate.pdf`.

## Gates re-run (all green)

- `verify.py`: build copy rc=0; edition dir after shipping rc=0 —
  TOTAL 150, numbering continuous, SVGs byte-identical after the run,
  SIMP probe `{}`, registry freeze vs core 150/150, P8 floor 9.75pt,
  MUSTER 100 words, chart math verified.
- `freeze.py diff` (core-de SVG vs edition SVG): rc=0 — added CJK
  1,793 chars, added Latin 203 strings (identical totals to the first
  build). Adjudicated (`adjudicate_freeze.py`, fix-scratch copy):
  0 unmatched removed, 0 unmatched added, ADJUDICATED PASS.
  Freeze-diff JSON holds 德勒斯登, no 德累斯頓; distinct added-CJK
  393 (was 394: 累/頓 left with the fix, 登 was already present).
- `p8.py compare` (core P8 vs edition P8, total 150): CLEAN —
  150/150 noted, missing=[], extra_count=0, uncertain=[], keydiff=[].
- `occlusion_audit.py`: selftest OK first (all 6 planted classes fired,
  clean controls silent); real audit 0 flags; core 0 flags; NEW vs core 0.
- `.text.md` re-export: 48,125 B, 1502 lines; numbering continuous
  1–150; item 150 intact (`offene Aufgabe`, `自由評分`); registry
  freeze vs core OK 150/150; notes translated 84/150 (as before).
  Answers appended from the registry (not `append_answers.py`); the
  pre-fix Answers tail was backed up first and the new tail verified
  item by item (diff = line 1281 only).
- Web PDF re-slim (`tools/flate_to_jpeg.py --quality 80`):
  1,571,343 → 725,062 B (46.1%); 5/5 DCTDecode (pdfimages + pikepdf);
  `pdftotext` slim vs print byte-identical, default AND `-layout`
  (45,941 / 101,556 B); render diff web-vs-slim worst 0.000261 ≤ 0.0005
  (p1 0.000261, p2 0.000000, p3 0.000098, p4 0.000154, p5 0.000000,
  p6 0.000000, p7 0.000057, p8 0.000063); 8 pages; P8 min span 9.75pt.
  See `SLIM-LOG.md` (updated).

## TC font verification

- Print PDF `pdffonts`: 19 subsets, all `NotoSerifCJKtc-*` /
  `NotoSansCJKtc-*`; **0** `CJKsc` fonts. (Before: only SC.)
- Web PDF (unslimmed + slim) families: `Noto Serif CJK TC` /
  `Noto Sans CJK TC` only (webpdf.py font report + `pdffonts`).
- All 8 shipped SVGs: 416 `font-family="Noto Sans CJK TC"` +
  63 `font-family="Noto Serif CJK TC"` elements, 0 SC.
- SC-vs-TC reference renders (same chars, Noto Serif CJK Regular,
  TTC index 2 vs 3) differ for all four: 過 0.09461, 還 0.12318,
  啟 0.09354, 別 0.04059 (mean abs diff / 255).
- Spot-check on the rendered cards (zoomed crops in
  `scratch-fix-de-zh-tw-dec09/tc-spotcheck.png` and `tc-zoom.png`):
  過 (P1 超過半數的選票) and 還 (P3 杯子退還的押金) show the
  Taiwan-standard two-dot 辶, matching the TC reference, not the
  one-dot SC reference; 啟 (P2 鐵路啟用新時刻表) and 別 (P7 級別相符)
  render in the TC shapes. (Pixel-diff card-vs-reference at 20pt is
  dominated by rasterizer alignment noise and was not relied on;
  the decisive evidence is the embedded TC font subsets + TC SVG
  families + the visual two-dot 辶 check.)

## Expanded sweep (whole text, beyond the two reported items)

- Simplified leftovers: OpenCC `STCharacters.txt`, Simplified-only set
  (3,810 chars: simplified form not among its traditional options).
  `.text.md` 0, `ABSTRACT.txt` 0, all 6 build sources 0.
  Only hits are in code comments, never rendered: `bslib4.py:19` 數
  ("版數", already noted in round 2) and `svglib.py` comments
  (燈籠, 重陽, 自帶的). `verify.py` SIMP probe `{}`.
- Mainland place names / terms: 德累斯頓 0, 安哈爾特 0,
  薩克森-安哈爾特 0; no 视频/软件/网络/信息/质量/水平/激活/打印/
  鼠标/搜索/通过/屏幕/程序/概率/博客/光盘/互联网/文件夹 anywhere;
  no mainland variant chars (周/为/着/启/众/钟/想象/泄露/祕/里 0 —
  只有 2× is the correct TC form, not the 隻有 variant).
  Place names present are all Taiwan forms: 紐倫堡, 漢堡, 多特蒙德,
  沙爾克, 德勒斯登 (other round-2 cities — 慕尼黑, 斯圖加特,
  法蘭克福, 科隆, 萊比錫, 勒沃庫森, 弗萊堡, 霍芬海姆, 奧格斯堡,
  不萊梅, 柏林 — occur only as German text, no Chinese transliteration
  involved, as round 2 noted).
- `州` occurs only in the Bundesrat gloss `各聯邦州的議院`
  (text.md:47 / content12.py:42) — a generic descriptive gloss of the
  chamber of the federal states, already read and passed in round 2;
  no change (out of the 3-issue scope, no mainland proper name).
- No other content changed: German core, stems, answers and all other
  explanations untouched (source diff vs pre-fix backup: only
  `content34.py:118`, `svglib.py`, `ABSTRACT.txt`, plus the generated
  products and the KIT/SLIM-LOG records).

## New files (SHA-256, lowercase)

- `2026-w51-de-zh-tw.text.md`: 48,125 B,
  `e374571b88e140058bbc63834d15caf8e0d75a397e77face889561eb6340bfe0`
- Print `Die-Lucerna-VOL8-de-zh-tw.pdf`: 8,561,859 B,
  `b45d6a6af2f970ef52dca40836b68892541290830138ba6e9f273bf8d4ce9b6f`
- Web `Die-Lucerna-VOL8-de-zh-tw.web.pdf` (slim): 725,062 B,
  `974194fd3c4a13a6ed2e3172a2435e9b02000354c1e8bd78e830e6a058982d51`
- `ABSTRACT.txt`: 303 B,
  `ee81f0bff600d585c357a681b368888a9a1b37e7a26cba0ec8d62ca6010770ab`

Old SHAs (superseded): text `2a1234c3…` 48,125 B; print `9327d1da…`
8,554,212 B; web `e65b81e8…` 724,196 B; ABSTRACT `67235264…` 306 B.

## Unresolved items

None.
