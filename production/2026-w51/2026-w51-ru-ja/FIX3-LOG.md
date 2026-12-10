# FIX3-LOG — W51 ru-ja, kinsoku pull-down (published-edition correction), 2026-12-10

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-ru-ja/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-ru-ja-kinsoku-dec09/`
Basis: FIX2 (font SC → JP, 2026-12-10; round 2 independent proofread
FINAL). Core: core-ru, **not touched** (all core-ru `*.py` mtimes still
2026-12-07; freeze baseline 8/8 byte-identical, core p8 hash
`7f7e2c33…` same as FIX2/build 7).
No insert, no commit, no push, no index.json change. A fresh full
proofread round follows; the correction publish is a separate agent's job.

## Defect (coordinator-verified before this fix)

1 true kinsoku violation + 0 strict-notes found by the FIX2 agent's
whole-edition sweep (FIX2-LOG.md, kinsoku section), pre-existing
build-7 geometry in the Japanese gloss layer, verified against SVG
runs and zoomed card crops, and reproduced on the pre-fix backup SVGs
(same 1,551 visual lines):

1. P8 key 138, line ends with "「" (P8-test.svg y=1806.73, keys
   column 3): the key line ends with 「 — "138. В финале Гран-при
   только одна россиянка — Трусова. — 「" — and the note continues on
   the next line "только одна」＝唯一の". The quoted note 「только одна」
   is split so its opening bracket strands at the end of the line
   (行末禁則).

Root cause (FIX2 conclusion, confirmed): this edition's `wrap()` had
no kinsoku pull-down logic (nl-ja FIX4 has `_NO_START`).

## Critical first check — does the P8 key 138 line go through wrap()?

**Yes.** The P8 answer-key area is laid out by `Flow.para(..., split=False)`
(`content8.py:121-130`, `af.para(txt, 13.0, lh=1.13, gap=0.5, split=False)`)
→ `Flow.para` with `split=False` calls `Page.para` (`bslib4.py:127-131`)
→ `Page.para` (`svglib.py:387`) wraps every paragraph with `wrap()`.
The key 138 string is wrapped at 13.0 pt serif, column width 422.5 px —
the pull-down port reaches it. No other layout path, no source-string
change needed.

## Starting SHAs verified (before any edit — matched the brief exactly)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-ru-ja.text.md` | 65,102 | `a8fa890d1ba02cb780df41664625068eeb3b7e36b6e900a36057ed08f505c1ca` |
| `Lucerna-VOL8-ru-ja.pdf` (print, slimmed, shipped) | 856,600 | `664515a1a3206aa662029fc90ff2837b4222b5477ba2f270dece0b2094747e98` |
| `Lucerna-VOL8-ru-ja-web.pdf` (web, flate-slimmed, shipped) | 1,056,706 | `05c52e9403d91a76ed66a848effc914baa1e42359017f34c64e9a613023030e4` |
| `ABSTRACT.txt` | 543 | `e2262f3ccc740b29571c7df65e677af81f5c29bf250af1de1bdebd141114ea63` |

Pre-fix backups (text.md, ABSTRACT.txt, all 8 SVGs, pre-fix `svglib.py`)
in `scratch-fix-ru-ja-kinsoku-dec09/backup/` (copied from the FIX2 scratch).

## Fix — kinsoku pull-down, edition copy only

- `svglib.py:274–350` (`wrap()` + the two new sets; applied by
  `scratch-fix-ru-ja-kinsoku-dec09/patch_svglib.py`, no hand edit):
  - `_NO_START` (line 281): nl-ja FIX4's set verbatim (small hiragana/
    katakana kana, ー, 》/〉, 。、，．）」』！？), extended with
    **：/；/〕/…/‥/］/｝/】** — the brief's line-start class plus the
    fullwidth closing brackets. ASCII closing punctuation is
    deliberately NOT in the set: the 52 Russian-punctuation raw flags
    are adjudicated non-violations (kinsoku governs Japanese text
    only); pulling Russian words down would reflow Russian lines for
    no benefit. The scanner still reports them as raw flags and they
    are re-adjudicated below, unchanged.
  - `_NO_END` (line 288, new for this edition): opening brackets/quotes
    （/〔/「/『/〈/《/【/“/‘ — the brief's line-end class （/〔/「/『
    plus the scanner's remaining opening brackets/quotes. ASCII `"`
    is deliberately NOT in the set: no rendered string contains it
    (same call as es-ja/it-ja FIX3).
  - `wrap()` (line 290): at each greedy break, first the line-start
    pull (lines 320–339, nl-ja FIX4 verbatim + the it-ja FIX3
    Latin-word pull: a preceding CJK char moves down one char at a
    time; a preceding Latin word moves down whole — a trailing run
    with no letter/digit, i.e. bare punctuation, is not pulled), then
    the line-end pull (lines 340–344: pull trailing opening brackets
    down to the next line). A `if new:` guard (line 346) avoids
    appending an empty line if a pull-down empties the line.
- **Order matters — es-ja FIX3 lesson, honoured here.** The line-end
  pull runs AFTER the line-start pull. (A start pull can leave the
  line ending with an opening bracket, which only the following end
  pull sees.)
- Nothing under `/home/hatch/workspace/weekly-git/tools/` touched; no
  other edition, no core-ru file opened for editing.
- **No source string changed.** The fix is layout logic only.

## Simulation-first (before touching any source)

`simulate_wrap.py` + `simulate_sweep.py`: old `wrap()` (edition) vs
patched `wrap()` (trial copy).
- Key 138 at its real parameters (13.0 pt serif, CW 422.5): old wraps
  as `138. … Трусова. — 「` / `только одна」＝唯一の` (reproduces the
  violation exactly); new wraps as `138. … Трусова. — ` /
  `「только одна」＝唯一の` — 「 pulled down, still 2 lines, same
  baselines.
- Full sweep: all 436 CJK-bearing string literals in `content*.py` ×
  9 parameter combos actually used (13.0/13.8/14.5/15.0 pt × 422.5,
  sans 20.5 × 422.5, 21.5/19.5/20.0 × 378.5, 23.0 × 388.5): old flags
  31 → new flags 18; 13 changed call sites, all improvements (orphaned
  。 pulled back onto their lines, small-kana ード line-starts fixed);
  text-preservation mismatches **0** (joined new-wrap lines == source
  strings modulo break-spaces for all 436 × 9).
- The 18 residual new flags are all the SAME simulation artifact as
  it-ja FIX3: the two P8 fragments `content8.py:109/110` whose source
  strings END with "（" (`…模範文（` + `模範文はこのページの H 欄（`) —
  the continuation joins on the same visual line in the real build.
  At the real combos the bridge wraps identically old vs new
  (`['作文（決まった答えはありません）。模範文', '（86語）は下にあります。']`,
  no violation) and the Q150 key line ends with ）, not （. The trial
  SVG scan below confirms 0 flags in reality, including P8.

## Trial build (scratch build-copy first)

- Trial `run.py` rc=0, TOTAL **150** (A2 41 / B1 84 / B2 25; per page
  10/18/18/18/18/18/12/38; model essay 86 words) — identical flow
  numbers to FIX2. 0 FLOW OVERFLOW / TOO WIDE lines.
- Trial kinsoku scan (FIX2's script verbatim, repointed at the trial
  SVGs): **total visual lines 1,551; raw flags 57; real violations 0;
  strict-notes 0.** The 57 are byte-identical (same page, y, bucket,
  x-range) to FIX2's 57 adjudicated non-violations; the only
  difference from FIX2's 58 is the missing P8 key 138 flag.
- Trial SVG structural diff vs shipped (FIX2) SVGs (text elements
  only): P1–P7 **0 changes**; P8 only the two key 138 lines — line 1
  loses the trailing 「 run (x=1841.8, y=1806.73), line 2 gains a
  leading 「 run (x=1439.5, y=1821.42) with the following runs shifted
  right by the 「 width. Same baselines, same line count.
- P8 keys end col 3, y 2174.89; Morozko ends 2516.49; max text y
  2624.0 — all identical to FIX2. P8 last key baseline y=2557.448
  (key 82) unchanged.
- Only then was the same patch applied to the real edition dir; its
  SVGs are **byte-identical to the trial build** (all 8).

## Re-render

- Render lock `tools/render.lock.d/`: the directory existed, empty, no
  `owner.txt`, no render process running. Memory at first check 419 MB
  available — BELOW the 500 MB gate, so the render waited; re-checked
  after 60 s (available 792 MB, gate passed) and claimed 11:42:27Z as
  `w51-fix-ru-ja-kinsoku-dec09` (atomic create of `owner.txt`),
  released 11:45:38Z by removing only my `owner.txt` (the directory
  was left in place). The fr grid has priority; no other agent's lock
  was touched.
- Real-dir `run.py` rc=0, TOTAL **150**, same flow numbers, 0 FLOW
  OVERFLOW / TOO WIDE lines; **all 8 SVGs byte-identical to the trial
  build**.
- `render.py` rc=0, 8 cards + print PDF merged; `webpdf.py` rc=0, font
  report lists **only** `NotoSansCJKJP` / `NotoSerifCJKJP` (+ Newsreader,
  Noto Sans/Serif, UnifrakturMaguntia) — 0 SC. Fat print PDF
  **25,028,094 B** (sha `ed923781…`); fat web PDF **3,066,577 B**
  (sha `ebbdc5a7…`), 59,906 text bytes.
- PDF completeness check: both fat PDFs are 8 pages, 1462.5×2025 pts,
  text layers byte-identical plain + layout (59,906 B each).
- Shipped into the edition dir: `svg/` (8), `cards/` (8), print PDF,
  web PDF (both slimmed, see below). Fat web intermediate kept only in
  scratch (`web-fat.pdf`); the fat print is no longer held anywhere —
  its SHA is recorded above and in SLIM-LOG.md.

## Gates re-run (all green, all identical to FIX2 unless noted)

- `verify-ru-ja.py`: rc=0 — **27 PASS, FAILURES: none** — TOTAL 150,
  numbering continuous, SOP 1.1 style audit True, `_IDX` all 0, JP
  families only, P7 verbatim 8/8, stale/forbidden strings absent,
  TO-FILL == 10, CJK on all 8 pages, P1 headline 42/56 chars, footer +
  page line on all 8 pages, P6 chart bars 537/426/332/284, MODEL 86
  words, model label (86 語) present, P8 min font 9.75 pt (floor 9.75,
  exactly at the floor as in build 7), registry freeze vs core
  mismatch exactly [150] (translated Q150 key, same as the pre-fix
  registry — see below).
- `freeze.py baseline` (core-ru rebuild): **8/8 SVGs byte-identical**,
  rc=0; core integrity: shipped core SVGs unchanged by the run.
  (First run in this round self-reported 0/8 because the `--out`
  scratch dir also held the trial-build SVGs, which the tool's
  fallback collector picked up before the core rebuild output — the
  core rebuild itself reproduced 8/8 in that run too, verified by
  direct cmp; re-run with a clean `--out` dir gives the clean 8/8
  record. Lesson for the next agent: never point freeze baseline
  `--out` at a scratch dir that already holds SVGs.)
- `freeze.py diff`: rc=0; TOTAL added CJK **2,268** (per-page
  108/264/186/181/197/224/335/773 — identical to the pre-fix diff run,
  line for line), added Latin **66** (identical; p7 1 + p8 65).
- `p8.py extract`: noted set **150/150**; `p8.py compare`: **CLEAN**
  (missing=[] extra_count=0 keydiff=[] — same as build 7).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent); real audit **0 flags**; core 0 flags; NEW vs core 0.
- `gates.py`: **17/17 PASS, rc=0** — every number identical to build 7.
- `check_core.py`: GOLDEN 8, BAD 0, gloss fails 0, same-baseline
  collisions 0; orphan `」`-initial runs 15 (unchanged count and class —
  all `」`-initial runs on P7/P8; the reflowed key 138 second line
  contributes the `」＝唯一の` run-start at y=1821, a run-start not a
  line-start, same as the others).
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
  **0 differing entries**; all 150 answer keys identical.
- Registry freeze vs core (page/level/key): mismatch exactly **[150]**
  — Q150's key is the translated writing-exercise instruction, by
  design; the pre-fix registry has the identical [150] mismatch, so
  this is inherited build-7 state, not a regression. Notes translated
  143/150, types translated 150/150 (informational).
- P8 last key baseline (SVG `<text y>`): y=2557.448 (key 82) —
  unchanged from build 7.
- Web PDF re-slim (`tools/flate_to_jpeg.py --quality 80`):
  3,066,577 → **1,056,725 B (34.5%)**; 4 images re-encoded, 0 skipped;
  4/4 DCTDecode (pdfimages + pikepdf), 0 Flate; `pdftotext` slim vs
  fat byte-identical (plain + layout); print slim vs web slim
  byte-identical; render diff web-vs-slim worst **0.000350 ≤ 0.0005**
  (P1 0.000350, P2 0.000132, P7 0.000255, P8 0.000138, P3–P6 0.000000);
  8 pages. See `SLIM-LOG.md` (updated).
- Print PDF slim (`jpeg_passthrough.py` + `font_dedup.py`, FIX2
  precedent): 25,028,094 → 6,047,639 → **856,602 B**; text layer
  byte-identical at each step (plain + layout); print slim vs web slim
  byte-identical.
- PDF text-layer note: the fat print/web text is 59,906 B vs FIX2's
  59,907 B — the 1-byte difference is exactly the key 138 reflow
  (the 「 moved from the end of line 1 to the start of line 2, so
  `pdftotext` emits the line break one character later); the
  character content is unchanged, confirmed by the 0-line `.text.md`
  diff and the 0-entry registry diff above.

## Kinsoku re-scan (FIX2's script verbatim, only the scratch path changed)

- `kinsoku_ruja.py` on the shipped SVGs: **total visual lines 1,551;
  raw flags 57; real violations 0; strict-notes 0.** rc=1 is the
  raw-flag exit, as in FIX2.
- The 57 are byte-identical (same page, y, bucket, x-range) to FIX2's
  57 adjudicated non-violations — re-verified, not just carried over:
  - 52 START-CLOSING flags, all Latin punctuation (. , : ! ?): NOT
    kinsoku violations. Kinsoku governs Japanese text; these are
    Russian-text punctuation or 4-column-bucket grouping artifacts
    (same pages, same lines as FIX2's adjudication — the flag diff
    between the FIX2 and FIX3 logs is empty apart from the removed
    P8 key 138 flag). Zero Japanese visual lines start with a
    Japanese closing character.
  - 5 END-OPENING 「 flags, all bucket-grouping artifacts (P7 y=417,
    600, 811, 1049, 1313 — identical coordinates to FIX2): 「 mid-line
    or at a true line start, confirmed on the FIX2 card crops.
- Elimination evidence for the 1 real violation (new visual lines at
  the old coordinates, from the shipped P8 SVG runs + the zoomed card
  crop `crop-p8-key138-fix3-2x.png` in the scratch dir — 目检 confirmed):
  old P8 y=1806.73 line ended with 「; new lines are y=1806.73
  `138. В финале Гран-при только одна россиянка — Трусова. —` (ends
  with —, no 「) and y=1821.42 `「только одна」＝唯一の` (the quoted
  note 「только одна」 now whole on one line). Key 139 below is
  unaffected.
- 8-card visual check (`cards-contact-fix3.png`): P1–P8 all viewed.
  Clean: no overflow, overlap, truncation, orphaned 。, wrong image,
  tofu, or footer intrusion anywhere. P5 boxtitle overhang (adjudicated,
  build 7) unchanged.

## JP font verification (re-check)

- Print PDF `pdffonts` (fat): **16 CJKjp subsets, 0 CJKsc**. After
  font_dedup (slim, shipped): **3 merged CJKjp subsets**
  (NotoSansCJKjp Regular/Bold, NotoSerifCJKjp Regular — no Serif Bold
  CJK subset exists in this edition), **0 SC**.
- Web PDF `pdffonts` (fat and slim): **16 CJKJP subsets, 0 CJKSC**.
- All 8 shipped SVGs: 222 `font-family="Noto Serif CJK JP"` + 278
  `font-family="Noto Sans CJK JP"` elements, **0 SC** (Newsreader 4636,
  UnifrakturMaguntia 1) — identical counts to FIX2.

## Simplified-residue re-scan

- `scan_simplified_ruja.py` (OpenCC s2t-changing AND not-encodable-in-
  euc_jp set): rendered text (8 SVGs + `.text.md` + ABSTRACT.txt)
  **0 chars, 0 occurrences**. Build sources: 8 occurrences / 5 distinct
  chars — all inside `svglib.py` code comments (語/標/題/読/帯 in the
  Chinese-language SOP comments at lines 66, 69, 117 — same lines as
  FIX2, the patch sits below them), never rendered, pre-existing
  template text (same disclosure as FIX2). Not a defect.

## New SHAs (FIX3)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-ru-ja.text.md` | 65,102 | `a8fa890d1ba02cb780df41664625068eeb3b7e36b6e900a36057ed08f505c1ca` (unchanged) |
| `Lucerna-VOL8-ru-ja.pdf` (print, slimmed, shipped) | 856,602 | `5223ef62a2338bb63b915779f698f6fb4ea672380b8724d398717177090d3115` |
| `Lucerna-VOL8-ru-ja-web.pdf` (web, flate-slimmed, shipped) | 1,056,725 | `8f9f40677142810e60341e182c028266eae48308a69f257f2fc00072dea536a2` |
| `ABSTRACT.txt` | 543 | `e2262f3ccc740b29571c7df65e677af81f5c29bf250af1de1bdebd141114ea63` (unchanged) |

Web PDF intermediate (webpdf.py output, before flate_to_jpeg — not shipped):
3,066,577 B, sha256 `ebbdc5a7d9cfcf773b3abbc665825cfa2dd7cf41081f6fa28b3facf6b14ab06a`,
kept only as `scratch-fix-ru-ja-kinsoku-dec09/web-fat.pdf`.
Print PDF intermediates (not shipped): fat 25,028,094 B
(sha `ed9237814e2b32fe82f473e808e4a2f476f41589c72c8190e807b41a8191ed92`),
passthrough 6,047,639 B (deleted after verification).

## New SVG hashes (FIX3 — only p8 changed)

- p1-pervaya `f0245bef56e9ee6576362452f81727b3111a797265714cc231e47ebd9461e122`
- p2-zhizn `a0272f8f1d2f094fc068fd77c4c4a87c97aa8d033c1b50ffda307c051e01f09a`
- p3-kultura `b17d12a8dc0c2ff36c37c276b2650d80ee8f57204e5d79dff4d133446af6263e`
- p4-sport `16f0cd2714885964ad16e20d2e3154c2fbf1687f3ff8c2ca60f945fb63fb2758`
- p5-molodezh `526aa6069235657063a275b3e8f94df81febf4a311de21662e98e007f16cc455`
- p6-razbor `368e1d9ae7a920e12fb7f6485971a2f603dc4d41169bf4fd08b7819e29ffd1c7`
- p7-yazyk `cb6d155fedbb184bc6d7d4cee9d4311d669b5f7eb81335a35b6127bfb4021bb6`
- p8-test `393f34a9060f91dd7282109eecd514c380cd3f25dc69f300547a3afe4c17a958`

(P1–P7 byte-identical to FIX2; only p8 changed, by the one key 138
reflow.)

## Left as-is (inherited from the core / build 7, NOT fixed — same as build 7)

10 TO-FILL nodes (carried verbatim); P1 `[BODY] 2026 ` +16.7px OBSERVE
and P5 `[TITLE] КТО` +40.3px DEFECT (boxtitle, inherited core geometry);
spill OBSERVE 203 (false positives); P8 min font 9.75 pt (at the floor,
as in build 7); Q150 registry key translated by design (freeze mismatch
[150]); 15 orphan `」`-initial runs (see kinsoku adjudication above);
the `svglib.py:71` / `:139` SC mentions (historical / factual comments).

## Non-kinsoku observation (disclosed by FIX2, NOT fixed here — for the proofread round)

P7 y=600 gloss wraps "どこで" across two lines ("ど" ends the line,
"こで？" starts the next) — a mid-word wrap split, not kinsoku (no
punctuation/small kana at the edge). The pull-down does not touch it
(it is not a forbidden line-start/line-end character), and the P7 SVG
is byte-identical to FIX2, so the observation stands exactly as FIX2
disclosed it. Left for the proofread round, per the brief.

## Core untouched

Only one source change, in the edition dir only: `svglib.py` (the two
kinsoku sets + `wrap()` pull-downs). No core-ru file was opened for
editing; core-ru `*.py` mtimes are 2026-12-07, and freeze baseline
reproduced core SVGs 8/8 byte-identical.

## Unresolved items

None. The 1 kinsoku violation is fixed by the pull-down alone; no
source string needed rewriting, and no spot was left unresolved. The
P8 key 138 line goes through `wrap()` (via `Flow.para(split=False)` →
`Page.para` → `wrap()`), confirmed before any fix was applied.
