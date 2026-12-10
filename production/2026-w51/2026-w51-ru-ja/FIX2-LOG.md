# FIX2-LOG — W51 ru-ja, Japanese layer SC → JP fonts (published-edition correction), 2026-12-10

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-ru-ja/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-correction-ru-ja-dec09/`
Basis: build 7 + palladium cascade fix (FIX-LOG.md; round 2 proofread FINAL).
Core: core-ru, **not touched** (all core-ru `*.py` mtimes still 2026-12-07;
freeze baseline 8/8 byte-identical, core SVGs unchanged by the run).
No insert, no commit, no push, no index.json change. A fresh full proofread
round follows; the correction publish is a separate agent's job.

## Defect (single, coordinator-verified before this fix)

The published Japanese-reader edition rendered its Japanese explanation
layer in Simplified Chinese fonts. Whole-edition CJK font sweep
(`cjk-font-sweep-report-dec09.md`, pixel-proved): 570 wrong-glyph
occurrences / 104 distinct characters. Pre-fix web PDF (`bebd368b…`)
pdffonts: 16 CJK subsets, all CJKSC, 0 CJKJP; print PDF (`eb588dfe…`):
16 CJKsc, 0 CJKjp. Root cause: this edition's OWN `svglib.py` copy used
`_sc_index` (TTC index 2, SC).

## Starting SHAs verified (before any edit — matched the brief exactly)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-ru-ja.text.md` | 65,102 | `a8fa890d1ba02cb780df41664625068eeb3b7e36b6e900a36057ed08f505c1ca` |
| `Lucerna-VOL8-ru-ja.pdf` (print, fat) | 25,029,896 | `eb588dfe986dc688a490d3cf3b89460f0412292c4b4c07f07f2acd3335ee9091` |
| `Lucerna-VOL8-ru-ja-web.pdf` (web, fat, shipped) | 3,069,379 | `bebd368bcee623f8da3fee9e92822c18de0117fdffc5fd0863d74e53e623405e` |
| `ABSTRACT.txt` | 543 | `e2262f3ccc740b29571c7df65e677af81f5c29bf250af1de1bdebd141114ea63` |

Pre-fix backups (text.md, ABSTRACT.txt, all 8 SVGs, pre-fix `svglib.py`)
in `scratch-correction-ru-ja-dec09/backup/`; pre-fix registry check vs the
Answers appendix in the backed-up text.md (see below).

## Fix — font SC → JP, edition copy only

- `svglib.py:11` `def _sc_index` → `def _jp_index`
- `svglib.py:15` `endswith("SC")` → `endswith("JP")`
- `svglib.py:25` `_IDX` built from `_jp_index`
- `svglib.py:95–96` `_FAMILY`: `Noto Serif CJK JP` / `Noto Sans CJK JP`
- Comments naming the CJK face in current use updated SC → JP
  (`svglib.py:57, 60, 68, 70` — it-ja precedent). Left as-is, deliberately:
  `svglib.py:71` (historical "the old build rendered all sans text with
  CJK SC" — a true statement about the old build) and `svglib.py:139`
  (fix2 quote-advance note, factual about the SC/TC faces — same call as
  it-ja FIX2 leaving its line 114).
- `_D5_READER` left as `"cjk"` (ru-ja's own value; the brief's fix is the
  index function + family names only).
- Nothing under `/home/hatch/workspace/weekly-git/tools/` touched; no
  other edition, no core-ru file opened for editing.
- Verified at import: `_IDX` is **0** for all four TTCs (Serif/Sans,
  Regular/Bold); TTC index 0 confirmed JP by face-name listing
  (JP, KR, SC, TC order).

## Re-render

- Trial run in a scratch build-copy first: `run.py` rc=0, TOTAL **150**
  (A2 41 / B1 84 / B2 25; per page 10/18/18/18/18/18/12/38; model essay
  86 words) — identical flow numbers to build 7. Trial SVGs vs pre-fix
  SVGs: after normalising only the font-family names (SC→JP), the diff
  is **0 lines on all 8 pages** — geometry byte-identical; only the named
  font family changed (Noto CJK faces share metrics across variants).
  Pre-fix build-copy run first reproduced all 8 pre-fix SVGs
  byte-identically (hashes match WEEKLY-KIT §5), proving the trial is a
  clean comparison.
- Render lock `tools/render.lock.d/`: the directory existed, empty, no
  `owner.txt`, no render process running. Memory at claim 1,643 MB
  available (≥ 500 MB gate). Lock claimed 2026-12-10T11:13:33Z as
  `w51-fix-ru-ja` (atomic create of `owner.txt`) and released 11:15:33Z
  by removing only my `owner.txt` (the directory was left in place).
- Real-dir `run.py` rc=0, TOTAL **150**, same flow numbers, 0
  FLOW OVERFLOW / NOSPACE / TOO WIDE lines; all 8 SVGs byte-identical
  to the trial build.
- `render.py` rc=0, 8 cards + print PDF merged; `webpdf.py` rc=0, font
  report lists **only** `NotoSansCJKJP` / `NotoSerifCJKJP` (+ Newsreader,
  Noto Sans/Serif, UnifrakturMaguntia) — 0 SC. Fat print PDF
  **25,028,093 B** (sha `4dfd9a07…`); fat web PDF **3,066,558 B**,
  59,907 text bytes (same 59,907 B as build 7).
- PDF completeness check: **both fat PDFs are 8 pages, 1462.5×2025 pts,
  text layers byte-identical plain + layout** (59,907 B each).
- Shipped into the edition dir: `svg/` (8), `cards/` (8), print PDF,
  web PDF (both slimmed, see below). Fat intermediates kept only in
  scratch (`web-fat.pdf`; the 6,047,638 B print passthrough intermediate
  was deleted after the slim was verified; the 25 MB fat print is no
  longer held anywhere — its SHA is recorded above and in SLIM-LOG.md).

## Gates re-run (all green, all identical to build 7 unless noted)

- `verify-ru-ja.py` (new, in scratch; adapted from the de-ja `verify.py`
  with ru-ja specifics from this edition's `gates.py` / WEEKLY-KIT.md —
  adaptations documented in its header: ru-ja footer/page line, P1
  headline, P6 chart bars = val × 600/38, MODEL 86 words, Q150 key
  translated by design so the freeze mismatch is exactly [150], P7
  quotes compared whitespace-insensitively because runs split «» and
  digits across font runs): rc=0 — TOTAL 150, numbering continuous,
  SVGs byte-identical after the run, SOP 1.1 style audit True, `_IDX`
  all 0, JP families only, P7 verbatim 8/8 (×2 each), stale/forbidden
  strings absent, TO-FILL == 10, CJK on all 8 pages, fullwidth
  punctuation only （） ： ？ ＋ ＝ ～ (legitimate Japanese punctuation),
  P1 headline 42/56 chars, footer + page line on all 8 pages, P1 top
  band no overlap, P6 chart bars 537/426/332/284, MODEL 86 words, model
  label (86 語) present,
  P8 min font 9.75 pt (floor 9.75, exactly at the floor as in build 7),
  registry freeze vs core mismatch exactly [150] (translated Q150 key,
  same as the pre-fix registry — see below).
- `freeze.py baseline` (core-ru rebuild): **8/8 SVGs byte-identical**,
  rc=0; core integrity: shipped core SVGs unchanged by the run.
- `freeze.py diff`: rc=0; TOTAL added CJK **2,268** (per-page
  108/264/186/181/197/224/335/773 — identical to the pre-fix diff run
  against the backed-up SVGs, line for line), added Latin **66**
  (identical; p7 1 + p8 65 — Japanese explanation layer / P8 key lines,
  as in build 7).
- `p8.py extract`: noted set **150/150**; `p8.py compare`: **CLEAN**
  (missing=[] extra_count=0 keydiff=[] — same as build 7).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent); real audit **0 flags**; core 0 flags; NEW vs core 0.
- `gates.py`: **17/17 PASS, rc=0** (footer+page 8/8, TO-FILL == 10,
  P1 top-strip gap 354.9px, 0 same-baseline collisions, 0 page-frame
  crossings, min margins L/R/T/B 47.0/7.7/35.0/33.0, P6 chart labels 0%
  coverage, gloss items 21, P7 quotes 8 all ×2 with page tags + notes,
  readers-corner disclosure, images+credits 3/3, P7 quotes clear of
  preview box (max baseline 2372.67), headline 42 chars ≤ 56) —
  every number identical to build 7.
- `check_core.py`: GOLDEN 8, BAD 0, gloss fails 0, same-baseline
  collisions 0; orphan `」`-initial line-starts 15 (unchanged class —
  all `」`-initial runs on P7/P8, same as build 7; see the kinsoku
  adjudication below for why these are run-starts, not line-starts).
  Note: `check_core.py` hardcodes the family name "Noto Serif CJK SC"
  in its serif-kind test, so post-fix JP serif runs are measured as
  sans by that helper — its string-based checks (golden/gloss/orphan)
  are unaffected, and its 0-collision result agrees with `gates.py`'s
  independent collision check (which keys on 'Serif', correct for JP).
  The helper was left untouched (brief: only `svglib.py` changes).
- `boxtitle_check.py`: **1 DEFECT, 1 OBSERVE, rc=1** — identical to
  build 7: P1 `[BODY] 2026 ` +16.7px OBSERVE, P5 `[TITLE] КТО` +40.3px
  DEFECT (inherited core geometry, tool artifact — see FIX-LOG.md).
- `spill_sweep.py`: **0 SPILL, 203 OBSERVE** (identical to build 7).
- `style_check.py` (print PDF + svg/): rc=0; 8 pages; min fonts
  11.62/11.62/12.75/12.75/12.75/12.75/11.62/9.75 pt; badges 135 total,
  0 mismatches, Latin-only; paper #fbfaf6 present.
- `pdf_edge_scan.py`: rc=0; **8 pages, 0 TOUCH, 0 NEAR**.
- `.text.md` re-export (`ru_textmd.py`, title "VOL.8 · Russian text ·
  Japanese explanations"): **byte-identical to the pre-fix file**
  (65,102 B, same SHA); 150 exercises, 288 blocks; numbering continuous
  1–150; item 150 intact
  (`150. [B1 · 作文] «Моя неделя 14–20 декабря» Напишите 80–100 слов:
  что вы будете делать каждый день недели? — key: (自由課題、模範文は下にあります)
  (模範文はこのページの H 欄（86 語）) [作文]`; Answers appendix
  `150. ✓ 模範文はこのページの H 欄（86 語）`).
- `dump_reg_ruja.py` post-fix registry vs the pre-fix registry:
  **0 differing entries**; all 150 answer keys identical — the font
  switch changed no text and no answer key.
- Registry freeze vs core (page/level/key): mismatch exactly **[150]**
  — Q150's key is the translated writing-exercise instruction
  ("(自由課題、模範文は下にあります)" vs core "(открытое задание,
  образец ниже)"), by design (W50 ru-ja precedent: types/notes
  translated); the pre-fix registry has the identical [150] mismatch,
  so this is inherited build-7 state, not a regression. Notes
  translated 143/150, types translated 150/150 (informational).
- P8 last key baseline (SVG `<text y>`): y=2557.448 (key 82) —
  unchanged from build 7.
- Web PDF re-slim (`tools/flate_to_jpeg.py --quality 80`):
  3,066,558 → **1,056,706 B (34.5%)**; 4 images re-encoded, 0 skipped;
  4/4 DCTDecode (pdfimages + pikepdf), 0 Flate; `pdftotext` slim vs
  fat byte-identical (plain + layout); print slim vs web slim
  byte-identical; render diff web-vs-slim worst **0.000350 ≤ 0.0005**
  (P1 0.000350, P2 0.000132, P7 0.000255, P8 0.000138, P3–P6 0.000000);
  8 pages. See `SLIM-LOG.md` (new).
- Print PDF slim (`jpeg_passthrough.py` + `font_dedup.py`, build-7
  precedent): 25,028,093 → 6,047,638 → **856,600 B**; text layer
  byte-identical at each step (plain + layout); print slim vs web slim
  byte-identical.

## JP font verification

- Print PDF `pdffonts` (fat): **16 CJKjp subsets, 0 CJKsc**. After
  font_dedup (slim, shipped): **3 merged CJKjp subsets**
  (NotoSansCJKjp Regular/Bold, NotoSerifCJKjp Regular — no Serif Bold
  CJK subset exists in this edition), **0 SC**. (Before: 16 CJKsc, 0 JP.)
- Web PDF `pdffonts` (fat and slim, shipped): **16 CJKJP subsets,
  0 CJKSC**. (Before: 16 CJKSC, 0 JP.)
- All 8 shipped SVGs: 222 `font-family="Noto Serif CJK JP"` + 278
  `font-family="Noto Sans CJK JP"` elements, **0 SC** (Newsreader 4636,
  UnifrakturMaguntia 1).
- SC-vs-JP reference renders (same chars, CairoSVG refs, tight-cropped)
  differ clearly for all three spot-check chars at 100pt: 今 0.12387,
  探 0.16532, 本 0.04628 (mean abs diff / 255).
- Whole-page render proof (stronger than single-glyph crops, which are
  unstable at 21–27pt — the single-char card-vs-ref comparison came out
  near-tied for 探/本, as the es-ja FIX2 補 note also found, and the
  run-level comparison was diluted by the many shared chars): the same
  SVG re-rendered with CairoSVG in JP vs SC gives measurably different
  pages — P7 0.000388, P1 0.000078 mean abs diff — while the shipped
  cards are **pixel-identical (0.000000)** to the JP re-render and differ
  from the SC re-render by exactly the JP-vs-SC amount. The cards ARE
  the JP render.
- Spot-check on the rendered cards (zoomed crop in
  `scratch-correction-ru-ja-dec09/jp-spotcheck-2x.png`): the P7 readers'
  disclosure ("本物の手紙は届きませんでした。ここは編集部の例です。
  約束はVOL.9に持ち越します。") renders cleanly in JP shapes.
- 8-card visual check (`cards-contact.png`): P1–P8 all viewed. Clean:
  no overflow, overlap, truncation, orphaned 。, wrong image, tofu, or
  footer intrusion anywhere. P5 boxtitle overhang (adjudicated, build 7)
  unchanged.

## Whole-edition re-sweeps

- Kinsoku (`kinsoku_ruja.py`, ko-ja visual-line method: baseline-y
  clustering + column-start-zone grouping, 4 px tolerance):
  **total visual lines 1,551; raw flags 58; real violations 1 (see
  Unresolved items below); strict-notes 0.** The identical 58 flags +
  0 strict-notes reproduce on the PRE-FIX backup SVGs (same 1,551
  lines) — they are build-7 geometry, not introduced by this font fix
  (geometry is byte-identical apart from font names).
  Adjudication of all 58, verified against the SVG runs and against
  zoomed crops of the rendered cards (`kinsoku-flags-board.png`):
  - 52 START-CLOSING flags, all Latin punctuation (. , : ! ?): NOT
    kinsoku violations. Kinsoku governs Japanese text; these are
    Russian-text punctuation or 4-column-bucket grouping artifacts:
    P1 contents-list number periods ("Стр. 2" … "Стр. 8", the "." after
    the number falls in the next bucket); sentence-final periods of
    Russian sentences whose preceding words sit in another column
    (e.g. P3 "…декабря." y=319.53, P2 "…коньках." y=477.12);
    colons ending Russian lines before a quote (P1 "17 декабря — день
    большого кино:" y=1709.96); section-head colons (P4 ": ТРИ ЗОЛОТА");
    caption colons (P2 ": Retired electrician — CC0…"). Zero of the 52
    lines is Japanese text, and zero Japanese visual lines start with
    a Japanese closing character — the sweep found no 。、」-initial
    Japanese lines at all.
  - 6 END-OPENING 「 flags: 5 are bucket-grouping artifacts, 1 is real.
    Artifacts: P7 y=417 ("日付：「17 декабря」は生格。" — 「 mid-line,
    the bucket cut at x=1462.5 split the line); P7 y=600 ("「на
    каток」— どこへ？「на катке」— ど…" — 「 at the true line start);
    P7 y=811 (Russian exercise line "Я ___ желание — и оно сбылось!"
    and the separate gloss column starting "「на коньках」…" share a
    baseline; the 「 belongs to the gloss column); P7 y=1049 ("「чемпионат」
    は主語で文頭に。" — 「 at line start); P7 y=1313 ("「метель」は「мести」
    （掃く）から：" — 「 at line start). All five confirmed on the card
    crops.
  - The 1 real violation is P8 key 138 (see Unresolved items).
  - Non-kinsoku observation (disclosed, not a violation): P7 y=600
    gloss wraps "どこで" across two lines ("ど" ends the line, "こで？"
    starts the next) — a mid-word wrap split, not kinsoku (no
    punctuation/small kana at the edge). Noted for the proofread round.
  - `check_core.py`'s 15 orphan `」`-initial runs are run-starts, not
    line-starts (e.g. P7 y=417 "」は生格。" continues the line "日付：
    「17 декабря」は生格。"); the visual-line sweep is the adjudicator
    for line starts and finds 0 Japanese line-start violations.
- Simplified residue (`scan_simplified_ruja.py`, OpenCC s2t-changing
  AND not-encodable-in-euc_jp set — the JA-correct refinement from
  the nl-ja FIX7 scan): rendered text (8 SVGs + `.text.md` +
  ABSTRACT.txt) **0 chars, 0 occurrences**. Build sources: 8
  occurrences / 5 distinct chars — all inside `svglib.py` code comments
  (語/標/題/読/帯 in the Chinese-language SOP comments at lines 66, 69,
  117), never rendered, pre-existing template text (same disclosure as
  nl-ja FIX7 / es-ja FIX2 / it-ja FIX2). Not a defect.

## New SHAs (FIX2)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-ru-ja.text.md` | 65,102 | `a8fa890d1ba02cb780df41664625068eeb3b7e36b6e900a36057ed08f505c1ca` (unchanged) |
| `Lucerna-VOL8-ru-ja.pdf` (print, slimmed, shipped) | 856,600 | `664515a1a3206aa662029fc90ff2837b4222b5477ba2f270dece0b2094747e98` |
| `Lucerna-VOL8-ru-ja-web.pdf` (web, flate-slimmed, shipped) | 1,056,706 | `05c52e9403d91a76ed66a848effc914baa1e42359017f34c64e9a613023030e4` |
| `ABSTRACT.txt` | 543 | `e2262f3ccc740b29571c7df65e677af81f5c29bf250af1de1bdebd141114ea63` (unchanged) |

Web PDF intermediate (webpdf.py output, before flate_to_jpeg — not shipped):
3,066,558 B, sha256 `1b9feb101438ef149fe3b6d7c99e5f25b7f904db7101030aca379927b686537d`,
kept only as `scratch-correction-ru-ja-dec09/web-fat.pdf`.
Print PDF intermediates (not shipped): fat 25,028,093 B
(sha `4dfd9a074f5b4efe98ed4d8d9117eadb333cf059a01c1b94accafd6a7a017ffb`),
passthrough 6,047,638 B (deleted after verification).

## New SVG hashes (FIX2 — changed only in font-family names)

- p1-pervaya `f0245bef56e9ee6576362452f81727b3111a797265714cc231e47ebd9461e122`
- p2-zhizn `a0272f8f1d2f094fc068fd77c4c4a87c97aa8d033c1b50ffda307c051e01f09a`
- p3-kultura `b17d12a8dc0c2ff36c37c276b2650d80ee8f57204e5d79dff4d133446af6263e`
- p4-sport `16f0cd2714885964ad16e20d2e3154c2fbf1687f3ff8c2ca60f945fb63fb2758`
- p5-molodezh `526aa6069235657063a275b3e8f94df81febf4a311de21662e98e007f16cc455`
- p6-razbor `368e1d9ae7a920e12fb7f6485971a2f603dc4d41169bf4fd08b7819e29ffd1c7`
- p7-yazyk `cb6d155fedbb184bc6d7d4cee9d4311d669b5f7eb81335a35b6127bfb4021bb6`
- p8-test `65d18de1ab13329c06b65ef8a87094513cbc38e553ca104d7fe74990e79b53b1`

## Left as-is (inherited from the core / build 7, NOT fixed — same as build 7)

10 TO-FILL nodes (carried verbatim); P1 `[BODY] 2026 ` +16.7px OBSERVE
and P5 `[TITLE] КТО` +40.3px DEFECT (boxtitle, inherited core geometry);
spill OBSERVE 203 (false positives); P8 min font 9.75 pt (at the floor,
as in build 7); Q150 registry key translated by design (freeze mismatch
[150]); 15 orphan `」`-initial runs (see kinsoku adjudication above);
the `svglib.py:71` / `:139` SC mentions (historical / factual comments).

## Core untouched

Only one source change, in the edition dir only: `svglib.py` (index
function + family names + comments). No core-ru file was opened for
editing; core-ru `*.py` mtimes are 2026-12-07, and freeze baseline
reproduced core SVGs 8/8 byte-identical.

## Unresolved items

**1 pre-existing true kinsoku violation, inherited from build 7.**
It is NOT fixed in this FIX2 because the brief's fix is the font defect
only ("唯一修复") and its red line forbids any other change ("只改上述缺陷
及其直接后果…不改任何其他内容"). Fixing it requires porting the nl-ja
FIX4 `_NO_START` pull-down into this edition's `wrap()` (a layout-logic
change that reflows the affected line and changes SVG geometry),
re-running all gates, and re-checking the reflowed line — a separate
fix, for the coordinator to dispatch. The fresh proofread round should
be told about it; it is visible on the rendered card (crop in
`kinsoku-flags-board.png`) and does not affect the font correction itself.

1. P8 key 138, END-OPENING 「 (P8-test.svg y=1806.73, keys column 3):
   the key line ends with 「 — "138. В финале Гран-при только одна
   россиянка — Трусова. — 「" — and the note continues on the next line
   "только одна」＝唯一の". The quoted note 「только одна」 is split so
   its opening bracket strands at the end of the line (行末禁則).
   Nothing else is unresolved.
