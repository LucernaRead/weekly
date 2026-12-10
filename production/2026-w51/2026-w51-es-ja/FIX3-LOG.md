# FIX3-LOG — W51 es-ja, kinsoku pull-down (published-edition correction), 2026-12-10

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-es-ja/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-es-ja-kinsoku-dec09/`
Basis: FIX2 (font SC → JP, 2026-12-10; round 3 independent proofread
FINAL). Core: core-es, **not touched** (all core-es `*.py` mtimes still
2026-12-07; freeze baseline 8/8 byte-identical, core p8 hash
`8cedb243…` same as FIX2/build 7).
No insert, no commit, no push, no index.json change. A fresh full
proofread round follows; the correction publish is a separate agent's job.

## Defect (coordinator-verified before this fix)

9 true kinsoku violations + 1 strict-note found by the FIX2 agent's
whole-edition sweep (FIX2-LOG.md, kinsoku section), all pre-existing
build-7 geometry in the Japanese gloss layer, each verified against
SVG runs and zoomed card crops:

1. P1 "）" alone on a line (EL SORTEO EN CIFRAS box gloss, y=940.7).
2. P1 line ends with "（" ("400.000 — euros por décimo, El Gordo（", y=1372.7).
3. P2 line starts with "：" ("：11月27日〜12月23日、1786年から）", y=440.8).
4. P2 "）" alone on a line (Belén fair gloss, y=552.5).
5. P3 "。" alone on a line (bridge gloss, y=797.0).
6. P5 line ends with "（" ("896 — canciones recibidas por RTVE（", y=746.0).
7. P6 "。" alone on a line (exercise instruction, y=2096.2).
8. P7 line ends with "「" ("-é/-ás/-á/-emos/-éis/-án。「tener」→「", y=690.0).
9. P7 line ends with "「" ("伝 · 「human」は人間 · 「mogging」「", y=853.4).
Strict-note: P3 line starts with "ー" ("ーン：パートスリー」のどちらですか。ゴ",
y=1494.2) — chouonpu at a line start; pt-ja round 6 adjudicated the
same class as a true problem, so fixed together.

Root cause (FIX2 conclusion, confirmed): this edition's `wrap()` had
no kinsoku pull-down logic (nl-ja FIX4 has `_NO_START`).

## Starting SHAs verified (before any edit — matched the brief exactly)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-es-ja.text.md` | 55,737 | `78a5bd4e5a14b485824f04e9cb4020a197bf70ebd56739dc4d21e0d7f0eec7a6` |
| `La-Lucerna-VOL8-es-ja.pdf` (print) | 560,437 | `242769f349b0dd4c0a269b41a4dc05859e255356925dd3651d792431634ba74a` |
| `La-Lucerna-VOL8-es-ja-web.pdf` (web, flate-slimmed, shipped) | 740,310 | `891c9a0ba1025e83e7cbdc3578ece0e3afb16528f84ad51e592c8eb9eb7f17bf` |
| `ABSTRACT.txt` | 281 | `c2e55f3a580ee27f42b7d260a2cb4b90ba4ec651b8b2369f46da59c45bb33b80` |

Pre-fix backups (text.md, ABSTRACT.txt, all 8 SVGs, both shipped PDFs)
in `scratch-fix-es-ja-kinsoku-dec09/backup/`.

## Fix — kinsoku pull-down, edition copy only

- `svglib.py:199–256` (`wrap()` + the two new sets; applied by
  `scratch-fix-es-ja-kinsoku-dec09/patch_svglib.py`, no hand edit):
  - `_NO_START` (line 204): nl-ja FIX4's set verbatim (small hiragana/
    katakana kana, ー, 》/〉, 。、，．）」』！？), extended with
    **：/；/〕/…/‥** — this edition's flags include a ：-start line
    (flag 3), and the brief's line-start class lists ：/；/〕.
  - `_NO_END` (line 211, new for this edition): opening brackets/quotes
    （/〔/「/『/〈/《/【/“/‘ — the brief's line-end class （/〔/「/『
    plus the scanner's remaining opening brackets/quotes. ASCII `"`
    is deliberately NOT in the set: no rendered string contains it
    (0 escaped quotes in `content*.py`), and Spanish uses «» here.
  - `wrap()` (line 213): at each greedy break, first the line-start
    pull (lines 240–245, nl-ja FIX4 verbatim: pull preceding CJK chars
    down while the new line would start with a forbidden char), then
    the line-end pull (lines 246–252: pull trailing opening brackets
    down to the next line). A `if new:` guard (line 253) avoids
    appending an empty line if a pull-down empties the line.
- **Order matters — found by simulation, not by luck.** The first
  version ran the line-end pull BEFORE the line-start pull. Simulation
  showed it fixing the strict-note but CREATING a new violation: the
  P3 prompt's start pull (`…「デュ` + `ー` pulls デュ down to join ー)
  left the line ending with 「, which the already-run end pull could
  not see. The pulls were reordered (start first, end second) and the
  simulation re-run: 0 flags. Note the reverse interaction is also
  covered: a start pull that leaves the line ending with （ is caught
  by the following end pull (e.g. `…（送` + `っ` → `…` / `（送っ`).
- Nothing under `/home/hatch/workspace/weekly-git/tools/` touched; no
  other edition, no core-es file opened for editing.
- **No source string changed.** The fix is layout logic only.

## Simulation-first (before touching any source)

`simulate_wrap.py`: old `wrap()` (edition) vs patched `wrap()` (trial
copy) on all 36 Japanese-bearing wrap call sites (box items, glosses,
bridges, P3 prompt, P8 bridge). Result: **old flags 10, new flags 0**;
10/36 call sites changed, all line counts unchanged except P2 NAVIDAD
#2 (3 → 4 lines — the box grows one line, see below). Text
preservation: joined new-wrap lines == source strings modulo
break-spaces for all 36 sites (wrap drops spaces at breaks by design,
identically in old and new).

## Trial build (scratch build-copy first)

- Trial `run.py` rc=0, TOTAL **150** (A2 48 / B1 74 / B2 28; per page
  10/18/18/18/18/18/12/38; model essay 99 words) — identical flow
  numbers to FIX2. 0 FLOW OVERFLOW / TOO WIDE lines.
- Trial SVG structural diff vs pre-fix SVGs (text elements only):
  P1 8 removed / 7 added (the 2 reflowed box items), P2 60 / 61
  (NAVIDAD #2 +1 line, #3 reflowed, everything below the box shifted
  +28.56 units = one 21 pt × 1.36 line), P3 7 / 8, P4 0 / 0,
  P5 5 / 5, P6 2 / 2, P7 10 / 12, P8 0 / 0. No other content changed.
- Only flow difference vs FIX2: `flow[P2-feature]` ends y=1262 →
  **1291** (+28.56, the one extra box line); all other flows end at
  identical positions, all within their bottoms.

## Re-render

- Render lock `tools/render.lock.d/`: free when claimed (no holder);
  claimed as `w51-fix-es-ja-kinsoku-dec09` (available 577 MB, gate
  ≥ 500 MB). Released after the slimmed PDFs were verified and
  shipped, by removing only my `owner.txt`.
- Real-dir `run.py` rc=0, TOTAL **150**, same flow numbers, 0 FLOW
  OVERFLOW / TOO WIDE lines; **all 8 SVGs byte-identical to the trial
  build**.
- `render.py` rc=0, 8 cards + print PDF merged; webpdf.py font report
  lists **only** `NotoSansCJKJP` / `NotoSerifCJKJP` (+ Newsreader,
  UnifrakturMaguntia) — 0 SC. Fat print PDF **7,541,295 B**; fat web
  PDF **877,005 B**, 53,201 text bytes.
- PDF completeness check: both fat PDFs are 8 pages, 1462.5×2025 pts,
  text layers byte-identical plain + layout (53,201 B each);
  "Todos estaban" 1× / "Todos están" 0× in both (FIX2 content
  preserved).
- Shipped into the edition dir: `svg/` (8), `cards/` (8), print PDF,
  web PDF (both slimmed, see below). Fat intermediates kept only in
  scratch (`print-fat.pdf`, `web-fat.pdf`).

## Gates re-run (all green, all identical to FIX2 unless noted)

- `verify-es-ja.py`: rc=0 — TOTAL 150, numbering continuous, SOP 1.1
  style audit True, `_IDX` all 0, JP families only, P7 verbatim 8/8,
  stale/forbidden strings absent except TO-FILL (the 19
  carried-verbatim TO-FILL spots), CJK on all 8 pages, P1 headline
  40/56 chars, footer + page line on all 8 pages, P6 olive bars
  422.4/417.6/153.6/300.8, MODEL 99 words, P8 min font 10.125 pt
  (floor 9.75), chart/date arithmetic True, registry freeze vs core
  exactly [137, 138, 150], notes translated 140/150.
- `freeze.py baseline` (core-es rebuild): **8/8 SVGs byte-identical**,
  rc=0; core integrity: shipped core SVGs unchanged by the run.
- `freeze.py diff`: rc=0; TOTAL added CJK **3,537** (identical to FIX2),
  added Latin **112** (identical; per-page CJK
  220/377/289/295/348/125/453/1430 — identical to FIX2).
- `p8.py extract`: noted set **150/150**; `p8.py compare`: **CLEAN**
  (missing=[] extra_count=0 keydiff=[137, 138] — the two legitimate
  Japanese translation keys).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent); real audit **0 flags**; core 0 flags; NEW vs core 0.
- `boxtitle_check.py`: **0 DEFECT, 2 OBSERVE** (P2 title over +134.0 px,
  core +112.0 px; P5 title over +17.7 px, core +17.7 px — both inherited
  from core, unchanged from FIX2).
- `spill_sweep.py`: **0 SPILL, 106 OBSERVE** (identical to FIX2).
- `style_check.py` (print PDF + svg/): rc=0; 8 pages; min fonts
  11.62/12.75/11.62/12.75/11.62/12.75/11.62/10.12 pt; badges 138 total,
  0 mismatches, Latin-only; paper #fbfaf6 present; VOL.4/5 counts 0.
- `pdf_edge_scan.py`: rc=0; **8 pages, 0 TOUCH, 0 NEAR**.
- `d2_check.py`: rc=0, **D2 PASS**, 74 junctions, min ink gap
  **0.486 pt**; 4 junctions < 1.0 pt, all p8 '='→CJK (0.49/0.62/0.63/0.77
  — identical to FIX2, same bbox artifact, verified clean on card
  crops in FIX-LOG.md); 9 unmatched SVG junctions (8× footer masthead
  "刊→V" at y=2624, 1× p8 header "✓ = モデル文" at y=1302 — not
  defects, same as FIX2).
- `p8_baseline_fix2.py`: P8 last baseline **1910.85 pt** (SVG 2547.80
  units), span yMin 1899.20 / yMax 1913.75 pt; deepest ink 1918.17 pt;
  clearances 36.15 pt to footer rule / 57.15 pt to footer text /
  28.83 pt deepest ink to footer rule — **identical to FIX2**.
- `.text.md` re-export (`export_text_fanout.py`): **byte-identical to
  the pre-fix file** (55,737 B, 1,383 lines, same SHA `78a5bd4e…`);
  `diff` vs pre-fix **0 lines**; numbering continuous 1–150; item 150
  intact (`150. [B1] 作文 — 自由回答 — モデル文はこのページの下にあります
  (モデル文はHセクションを参照（99語）)`); registry keydiff vs core
  [137, 138, 150].
- `dump_reg.py` post-fix vs pre-fix registry (`registry-prefixed.json`):
  **0 differing entries**; all 150 answer keys identical.
- `three_way_check.py`: rc=0. (a) registry keys vs core 147/150,
  diff=[137, 138, 150] (adjudicated); (b) printed keys from P8 SVG
  150/150, registry vs printed 150/150, missing=[]; Q150 prints
  "✓ モデル文はHセクションを参照（99語）"; (c) key-in-article 150
  checked, missing=[].
- Web PDF re-slim (`tools/flate_to_jpeg.py --quality 80`):
  877,005 → **740,331 B (84.4%)**; 3 images re-encoded, 0 skipped;
  3/3 DCTDecode (pdfimages + pikepdf), 0 Flate; `pdftotext` slim vs
  fat byte-identical (plain + layout); print slim vs web slim
  byte-identical; render diff web-vs-slim worst **0.000149 ≤ 0.0005**
  (P1 0.000149, P7 0.000105, P8 0.000048, P2–P6 0.000000); 8 pages.
  See `SLIM-LOG.md` (updated).
- Print PDF slim (`jpeg_passthrough.py` + `font_dedup.py`, FIX2
  precedent): 7,541,295 → 6,282,469 → **560,460 B**; text layer
  byte-identical at each step (plain + layout); print slim vs web slim
  byte-identical.

## Kinsoku re-scan (FIX2's script verbatim, only the scratch path changed)

- `kinsoku_esja_fix3.py` on the shipped SVGs: **total visual lines
  1,417; raw flags 0; real violations 0; strict-notes 0.** (1,416
  before; +1 is the P2 NAVIDAD #2 extra line.) rc=0.
- Per-item elimination evidence (new visual lines at the old
  coordinates, from `kinsoku-esja-lines.tsv` + zoomed card crops in
  `kinsoku-fix3-board.png` — each spot目检 confirmed):

  | # | old flag | new lines at the same spot |
  |---|---|---|
  | 1 | P1 y=940.7 "）" alone | y=940.7 `い）` — the closing bracket now closes the word 多い |
  | 2 | P1 y=1372.7 line ends "（" | y=1372.67 `400.000 — euros por décimo, El Gordo` (no trailing （); y=1400.35 `（頭賞は1枚40万ユーロ）` |
  | 3 | P2 y=440.8 line starts "：" | y=440.8 `場：11月27日〜12月23日、1786年か` (starts with 場); new line y=469.36 `ら）` |
  | 4 | P2 y=552.5 "）" alone | y=552.48 `（セビリアのベレン市場：12月22日ま`; new line y=581.04 `で）` |
  | 5 | P3 y=797.0 "。" alone | y=796.96 `開。` — the period now closes 公開 |
  | 6 | P5 y=746.0 line ends "（" | y=746.0 `896 — canciones recibidas por RTVE` (no trailing （); y=774.56 `（RTVEは896曲を受け取った）` |
  | 7 | P6 y=2096.2 "。" alone | y=2096.22 `い。` — the period now closes 選びなさい |
  | 8 | P7 y=690.0 line ends "「" | y=690.03 `-é/-ás/-á/-emos/-éis/-án。「tener」→` (no trailing 「); y=719.75 `「tendré」、「haber」→「habrá」。` |
  | 9 | P7 y=853.4 line ends "「" | y=853.43 `伝 · 「human」は人間 · 「mogging」` (no trailing 「); y=883.15 `「maxxing」はいずれもネット新語。` |
  | 10 | P3 y=1494.2 strict-note "ー" start | y=1494.2 `「デューン：パートスリー」のどちらです` (starts with 「, not ー) |

- 8-card visual check (`cards-contact-fix3.png`): P1–P8 all viewed.
  Clean: no overflow, overlap, truncation, orphaned 。, wrong image,
  tofu, or footer intrusion anywhere. P2 spill into whitespace
  (adjudicated) and P4/P5 boxtitle overhangs (adjudicated) unchanged
  from FIX2. The P2 column shift (+28.56 from the one extra box line)
  reads naturally with room to spare.

## JP font verification (re-check)

- Print PDF `pdffonts` (fat): **24 CJKjp subsets, 0 CJKsc**. After
  font_dedup (slim): **4 merged CJKjp subsets** (one per family:
  NotoSansCJKjp Regular/Bold, NotoSerifCJKjp Regular/Bold), **0 SC**.
- Web PDF `pdffonts` (fat and slim): **24 CJKJP subsets, 0 CJKSC**.
- All 8 shipped SVGs: 418 `font-family="Noto Serif CJK JP"` + 388
  `font-family="Noto Sans CJK JP"` elements (FIX2: 418 + 385; +3 Sans
  runs from the reflow splitting runs differently), **0 SC**
  (Newsreader 1980, UnifrakturMaguntia 1).

## Simplified-residue re-scan

- `scan_simplified_esja.py` (OpenCC s2t-changing AND not-encodable-in-
  euc_jp set): rendered text (8 SVGs + `.text.md` + ABSTRACT.txt)
  **0 chars, 0 occurrences**. Build sources: 1 hit — `帯` U+5E26 in
  `svglib.py:96`'s comment (`不用思源宋体自带的拉丁字形排西文`),
  a code comment, never rendered, pre-existing template text (same
  disclosure as FIX2/nl-ja FIX7). Not a defect.

## New SHAs (FIX3)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-es-ja.text.md` | 55,737 | `78a5bd4e5a14b485824f04e9cb4020a197bf70ebd56739dc4d21e0d7f0eec7a6` (unchanged) |
| `La-Lucerna-VOL8-es-ja.pdf` (print) | 560,460 | `8fcbf15fa237382da02d3ae5fb340b8e635421002c163220a991c663d743682a` |
| `La-Lucerna-VOL8-es-ja-web.pdf` (web, flate-slimmed, shipped) | 740,331 | `f6c7bb1830c200471e200c9053ba9b4de313c30638a5b1a94806da29965f6e86` |
| `ABSTRACT.txt` | 281 | `c2e55f3a580ee27f42b7d260a2cb4b90ba4ec651b8b2369f46da59c45bb33b80` (unchanged) |

Web PDF intermediate (webpdf.py output, before flate_to_jpeg — not shipped):
877,005 B, kept only as `scratch-fix-es-ja-kinsoku-dec09/web-fat.pdf`.
Print PDF intermediates (not shipped): fat 7,541,295 B
(`print-fat.pdf`), passthrough 6,282,469 B (`print-passthrough.pdf`).

## Left as-is (inherited from the core / FIX2, NOT fixed — same as FIX2)

P2 SPILL (identical in core); P2/P5 boxtitle OBSERVE (+134.0/+17.7 px);
19 TO-FILL items (carried verbatim); 4 sub-1.0 pt D2 junctions (bbox
artifact, verified clean on crops in FIX-LOG.md); 9 unmatched D2
junctions (footer/header U+3000 lines).

## Core untouched

Only one source change, in the edition dir only: `svglib.py` (the two
kinsoku sets + `wrap()` pull-downs). No core-es file was opened for
editing; core-es `*.py` mtimes are 2026-12-07, and freeze baseline
reproduced core SVGs 8/8 byte-identical.

## Unresolved items

None. All 9 kinsoku violations + the strict-note are fixed by the
pull-down alone; no source string needed rewriting, and no spot was
left unresolved.
