# FIX3-LOG — W51 it-ja, kinsoku pull-down (published-edition correction), 2026-12-10

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-it-ja/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-it-ja-kinsoku-dec09/`
Basis: FIX2 (font SC → JP, 2026-12-10; round 3 independent proofread
FINAL). Core: core-it, **not touched** (all core-it `*.py` mtimes still
2026-12-07; freeze baseline 8/8 byte-identical).
No insert, no commit, no push, no index.json change. A fresh full
proofread round follows; the correction publish is a separate agent's job.

## Defect (coordinator-verified before this fix)

3 true kinsoku violations + 1 strict-note found by the FIX2 agent's
whole-edition sweep (FIX2-LOG.md, kinsoku section), all pre-existing
build-7 geometry in the Japanese gloss layer, each verified against
SVG runs and zoomed card crops, and reproduced on the pre-fix backup
SVGs (same 1,361 visual lines):

1. P1 "。" at a line start (il Dunesday box gloss, y=1841.8) — the
   first sentence's closing 。 stranded at the start of the next
   visual line ("。イタリアは12月16日、アメリカは12月18日。").
2. P7 "」" at a line start (B1 periodo ipotetico gloss, y=690.0) —
   the quote opened with 「se at the end of the previous line and
   closes with 」 at the start of this one
   ("」の後では条件法は決して使わない。").
3. P7 "。" alone on a line (LETTERE DEI LETTORI gloss, y=1574.8) —
   the final 。 of the letter-box gloss wrapped onto its own line.
Strict-note: P7 line starts with "っ" ("っていない。6ページを見なさい。",
y=1217.4) — the tredicesima gloss split "入っ" across the wrap ("入"
ends the previous line, "っていない" starts this one).

Root cause (FIX2 conclusion, confirmed): this edition's `wrap()` had
no kinsoku pull-down logic (nl-ja FIX4 has `_NO_START`).

## Starting SHAs verified (before any edit — matched the brief exactly)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-it-ja.text.md` | 53,088 | `57b739d4f96f81a234248dcb24df200644ff10fb8cebfd4d8164d2e3cb12f43c` |
| `La-Lucerna-VOL8-it-ja.pdf` (print) | 576,324 | `dc5668f7d005468996734f9e36db0cac48d4fbfcf4c7db755a75ae9c0f7bf110` |
| `La-Lucerna-VOL8-it-ja.web.pdf` (web, flate-slimmed, shipped) | 747,216 | `a6ec5708ef2a194679bb85fc3813306a4903413a9f7847f86060f0d6acc4493e` |
| `ABSTRACT.txt` | 361 | `ac00789117662719a0d45a00410fd9ceec618a8d63e5dcbb1086048fcd05abbb` |

Pre-fix backups (text.md, ABSTRACT.txt, all 8 SVGs, both shipped PDFs,
pre-fix `svglib.py`) in `scratch-fix-it-ja-kinsoku-dec09/backup/`.

## Fix — kinsoku pull-down, edition copy only

- `svglib.py:201–212` (the two sets; applied by
  `scratch-fix-it-ja-kinsoku-dec09/patch_svglib.py`, no hand edit):
  - `_NO_START` (line 204): nl-ja FIX4's set verbatim (small hiragana/
    katakana kana, ー, 》/〉, 。、，．）」』！？), extended with
    **：/；/〕/…/‥** (brief) **plus ］/｝/】 and ASCII , . ; : ! ?**
    so the set covers the kinsoku scanner's full CLOSING set
    (verified: scanner CLOSING ∪ SMALL-KANA ⊆ `_NO_START`, missing []).
  - `_NO_END` (line 212, new for this edition): opening brackets/quotes
    （/〔/「/『/〈/《/【/“/‘ — the brief's line-end class （/〔/「/『
    plus the scanner's remaining opening brackets/quotes. ASCII `"`
    is deliberately NOT in the set: no rendered string contains it
    (0 string literals with `"` in `content*.py`), same as es-ja FIX3.
  - `wrap()` (line 214): at each greedy break, first the line-start
    pull (lines 244–266), then the line-end pull (lines 268–271: pull
    trailing opening brackets down to the next line). A `if new:` guard
    (line 272) avoids appending an empty line if a pull-down empties
    the line.
- **Order matters — es-ja FIX3 lesson, honoured here.** The line-end
  pull runs AFTER the line-start pull. (A start pull can leave the
  line ending with an opening bracket — e.g. `…（送` + `っ` →
  `…（` / `送っ…` — which only the following end pull sees.)
- **Latin-word pull (FIX3 extension, needed for flag 2).** The nl-ja
  start-pull only pulls preceding CJK characters, guarded by
  `ord(new[-1]) >= 0x2E80`. Flag 2's break is `…条件法。「se` /
  `」…`: the preceding unit is the Latin word `se`, so the guard
  blocked the pull and the 」 stayed stranded (first trial build:
  1 violation left, P7 y=690.02). The pull now also moves a trailing
  Latin word down **whole** (lines 258–266; a trailing run with no
  letter/digit, i.e. bare punctuation, is not pulled). The chain for
  flag 2: start-pull moves `se` down → line ends with 「 → end-pull
  moves 「 down → line 1 ends `…条件法。`, line 2 starts `「se」…`.
  Layout logic only; no source string changed.
- `content12.py:112` — the P1 Dunesday gloss para, **19 → 18.5 pt**
  (one para only, text unchanged; see "Knock-on geometry" below).
  This is a layout adjustment, not a text change: the string, the
  position (`gx, y2 + 28`), the line-height factor (1.35) and the
  column width are all unchanged.
- Nothing under `/home/hatch/workspace/weekly-git/tools/` touched; no
  other edition, no core-it file opened for editing.
- **No source string changed.** The fix is layout logic only.

## Simulation-first (before touching any source)

`simulate_wrap.py`: old `wrap()` (pre-fix `svglib.py`) vs patched
`wrap()` (trial copy) on all 468 CJK-bearing string literals in
`content*.py` × 7 parameter combos actually used in the edition.
Result: **old flags 141, new flags 14; text-preservation mismatches 0**
(joined new-wrap lines == source strings modulo break-spaces, U+3000
included — the first run's 33 "mismatches" were a comparison artifact:
`str.rstrip()` also strips U+3000 at breaks, identically in old and
new wrap; fixed the comparison, re-ran to 0).
The 14 residual new flags are all the SAME simulation artifact, not
real defects: `content8.py:107/108`, two P8-key fragments whose source
strings END with "（" (`…モデル文（` + `Hの枠内のモデル文（`) — the
continuation joins on the same visual line in the real build (the
trial SVG scan below shows 0 flags, including P8). The flag-2 string
at its real bridge parameters wraps clean after the Latin-word pull
was added (`['解説 — se + 接続法半過去 → 現在条件', '法。「se」の後では条件法は決して使わ', 'ない。']`
at 388.5 — no violation at any tested width).

## Trial build (scratch build-copy first)

- Trial `run.py` rc=0, TOTAL **150** (A2 46 / B1 71 / B2 33; per page
  10/18/18/18/18/18/12/38; model essay 87 words) — identical flow
  numbers to FIX2. 0 FLOW OVERFLOW / TOO WIDE lines.
- Trial kinsoku scan (FIX2's script verbatim, repointed at the trial
  SVGs): **total visual lines 1,362; raw flags 0; real violations 0;
  strict-notes 0** — after the Latin-word pull was added. (First trial
  run, before the Latin-word pull: 1 violation left, P7 y=690.02 」 —
  see "Fix" above.)
- Trial occlusion audit: **0 flags** (with the 18.5 pt gloss; see
  "Knock-on geometry").

## Knock-on geometry — the P1 gloss and the fixed row-B rule (found by the gates, fixed in this round)

The first real render (pull-down only, gloss still 19 pt) fixed all
4 kinsoku spots but tripped the occlusion gate: **NEW [LINEX] P1
'日。'** — the gloss reflowed 2 → 3 lines and its third line
("日。", baseline y=1867.5, ink to 1869.0) crossed the fixed full-width
hairline rule at y=1864 (`content12.py:115`, `p.hline(MX, RIGHT, 1864,
LINE, 1.2)`). Visually confirmed on a zoomed card crop
(`linex-p1-crop.png`): the rule strikes straight through the 日 glyph
and sits on the 。. Pre-fix the gloss ended at y=1841.8, clear of the
rule; the rule and the row-B content below it (image / IN BREVE box
at y=1874, quiz hline at 2312) are all fixed-coordinate, so the 3rd
line cannot be absorbed by shifting anything below.

Measurement (PIL, same renderer): the gloss string is 831.7 units wide
at 19 pt vs 2-line capacity 845.0 — but no 2-line kinsoku-clean layout
exists at 19 pt: L1 + 。 = 438.2 > 422.5 and L2 with the pulled-down 日
= 431.5 > 422.5. At **18.5 pt** the patched wrap gives a clean 2-line
layout (L1 `…される`, L2 `日。イタリアは12月16日、アメリカは12月18日。`
= 420.1 ≤ 422.5), baselines 1816.2 / 1841.17, ink ending ~1843, well
above the 1864 rule. At 18 pt it also fits (L1 ends with 。); 18.5 was
chosen as the minimal change (L1 identical to the 19 pt post-fix L1).
The 3-line alternative cannot fit: clearing the rule would need a
line-height ≤ 0.84. The para's return value is unused (the hline
follows at a fixed y), so there is no cascade. Applied to the trial
copy first, re-verified (kinsoku 0/0, occlusion 0, 1,361 lines — back
to the pre-fix count), then to the real edition. The occlusion gate
is green on the final build (see below).

## Re-render

- Render lock `tools/render.lock.d/`: the directory itself was **missing**
  again at claim time (same as FIX2 — another agent's driver removes
  the whole directory on release instead of just `owner.txt`); no
  `owner.txt`, no render process running anywhere. Memory at claim
  758 MB available (gate ≥ 500 MB). Claimed 2026-12-10T10:04:49Z as
  `w51-fix-it-ja-kinsoku-dec09` (created the missing directory +
  `owner.txt`), released 10:19Z by removing only my `owner.txt` (the
  directory was left in place).
- Real-dir `run.py` rc=0, TOTAL **150**, same flow numbers, 0 FLOW
  OVERFLOW / TOO WIDE lines; **all 8 SVGs byte-identical to the trial
  build** (second real run, after the 18.5 pt change — the first real
  run's SVGs matched the first trial build and were superseded).
- `render.py` rc=0, 8 cards + print PDF merged; `webpdf.py` rc=0, font
  report lists **only** `NotoSansCJKJP` / `NotoSerifCJKJP` (+ Newsreader,
  UnifrakturMaguntia) — 0 SC. Fat print PDF **18,430,210 B**; fat web
  PDF **1,393,096 B**, 50,129 text bytes.
- PDF completeness check: both fat PDFs are 8 pages, 1462.5×2025 pts,
  text layers byte-identical plain + layout (50,129 B each — the same
  50,129 B as FIX2).
- Shipped into the edition dir: `svg/` (8), `cards/` (8), print PDF,
  web PDF (both slimmed, see below). Fat intermediates were kept in
  scratch during verification and then removed to save disk
  (reproducible from the sources; all text-identity checks logged).

## Gates re-run (all green, all identical to FIX2 unless noted)

- `verify-it-ja.py`: rc=0 — TOTAL 150, numbering continuous, SOP 1.1
  style audit True, `_IDX` all 0, JP families only, P7 verbatim 8/8,
  stale/forbidden strings absent except TO-FILL (the 8
  carried-verbatim nodes), CJK on all 8 pages, P1 headline 45/56 chars,
  footer + page line on all 8 pages, MODEL 87 words, P8 min font
  9.75 pt (floor 9.75, exactly at the floor as in build 7), chart/date
  arithmetic True, registry freeze vs core exactly [], types translated
  into Japanese on all 150 items, notes translated 146/150.
- `freeze.py baseline` (core-it rebuild): **8/8 SVGs byte-identical**,
  rc=0; core integrity: shipped core SVGs unchanged by the run.
- `freeze.py diff`: rc=0; TOTAL added CJK **3,639** (identical to FIX2),
  added Latin **256** (identical; per-page CJK
  208/265/234/181/208/191/482/1870 — identical to FIX2).
- `p8.py extract`: noted set **150/150**; `p8.py compare`: **CLEAN**
  (missing=[] extra_count=0 keydiff=[150] — Q150, the translated
  type/note, same as FIX2).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent); real audit **0 flags**; core 0 flags; NEW vs core 0.
- `boxtitle_check.py`: **0 DEFECT, 0 OBSERVE** (24 titles, 258 body lines).
- `spill_sweep.py`: **0 SPILL, 111 OBSERVE** (FIX2: 112 — one fewer;
  the P1 gloss reflow removed one candidate).
- `style_check.py` (print PDF + svg/): rc=0; 8 pages; min fonts
  11.62/11.62/11.62/11.62/11.62/12.75/11.62/9.75 pt; badges 141 total,
  0 mismatches, Latin-only; paper #fbfaf6 present; VOL.4/5 counts 0.
- `pdf_edge_scan.py`: rc=0; **8 pages, 0 TOUCH, 0 NEAR**.
- `d2_check.py`: rc=0, **D2 PASS**, 73 junctions, min ink gap
  **0.604 pt**; 4 junctions < 1.0 pt, all p8 '='→CJK (0.60/0.62/0.65/0.88
  — identical to FIX2, same bbox artifact); 9 unmatched SVG junctions
  (8× footer masthead "刊→V" at y=2624, 1× p7 "LA PROSSIMA SETTIMANA
  来週の予告 (VOL.9)" at y=2448 — not defects, same as FIX2).
- `p8_baseline_itja.py`: P8 last baseline **1851.63 pt** (SVG 2468.84
  units — matches the KIT's 2468.8); deepest ink 1905.09 pt;
  clearances 95.37 pt to footer rule / 116.37 pt to footer text /
  41.91 pt deepest ink to footer rule — **identical to FIX2**.
- `.text.md` re-export (`export_text_fanout_itja.py`): **byte-identical to
  the pre-fix file** (53,088 B, same SHA `57b739d4…`); `diff` vs pre-fix
  **0 lines**; numbering continuous 1–150; item 150 intact
  (`150. [B1] 作文 — (tema aperto, testo modello sotto) (Hの枠内のモデル文（87 語）)`);
  registry keydiff vs core [].
- `dump_reg_itja.py` post-fix registry vs the FIX2 registry
  (`registry-fix2.json`): **0 differing entries**; all 150 answer keys
  identical.
- `three_way_itja.py`: rc=0. (a) registry keys vs core 150/150,
  diff=[]; (b) printed keys from P8 SVG 150/150, registry vs printed
  150/150, missing=[]; Q150 prints
  "(tema aperto, testo modello sotto)"; (c) key-in-article 150
  checked, missing=[].
- Web PDF re-slim (`tools/flate_to_jpeg.py --quality 80`):
  1,393,096 → **747,221 B (53.6%)**; 7 images re-encoded, 0 skipped;
  7/7 DCTDecode (pdfimages + pikepdf), 0 Flate; `pdftotext` slim vs
  fat byte-identical (plain + layout); print slim vs web slim
  byte-identical; render diff web-vs-slim worst **0.000153 ≤ 0.0005**
  (P1 0.000104, P2 0.000153, P3 0.000089, P4 0.000047, P5 0.000087,
  P6 0.000000, P7 0.000059, P8 0.000077 — identical to FIX2); 8 pages.
  See `SLIM-LOG.md` (updated).
- Print PDF slim (`jpeg_passthrough.py` + `font_dedup.py`, FIX2
  precedent): 18,430,210 → 7,784,175 → **576,328 B**; text layer
  byte-identical at each step (plain + layout); print slim vs web slim
  byte-identical.

## Kinsoku re-scan (FIX2's script verbatim, only the scratch path changed)

- `kinsoku_itja.py` on the shipped SVGs: **total visual lines
  1,361; raw flags 0; real violations 0; strict-notes 0.** (1,361
  before — the count is back to the pre-fix count: the P1 gloss is
  2 lines again after the 18.5 pt change.) rc=0.
- Per-item elimination evidence (new visual lines at the old
  coordinates, from `kinsoku-itja-lines.tsv` + zoomed card crops in
  `kinsoku-fix3-board.png` + `kinsoku-spot4.png` — each spot目检 confirmed):

  | # | old flag | new lines at the same spot |
  |---|---|---|
  | 1 | P1 y=1841.8 "。" line-start | y=1841.17 `日。イタリアは12月16日、アメリカは12月18日。` — the period now closes 日 mid-line; the 1864 rule is clear of the text |
  | 2 | P7 y=690.0 "」" line-start | y=660.3 `解説 — se + 接続法半過去 → 現在条件法。` (ends 。); y=690.02 `「se」の後では条件法は決して使わない。` (starts with 「se」) |
  | 3 | P7 y=1574.8 "。" alone | y=1574.82 `る。` — the period now closes 載る at the line end |
  | 4 | P7 y=1217.4 strict-note "っ" start | y=1217.36 `入っていない。6ページを見なさい。` (starts with 入, っ joined to 入) |

- 8-card visual check (`cards-contact-fix3.png`): P1–P8 all viewed.
  Clean: no overflow, overlap, truncation, orphaned 。, wrong image,
  tofu, or footer intrusion anywhere. P2 spill into whitespace
  (adjudicated) and P4/P5 boxtitle overhangs (adjudicated) unchanged
  from FIX2.

## JP font verification (re-check)

- Print PDF `pdffonts` (fat): **21 CJKjp subsets, 0 CJKsc**. After
  font_dedup (slim): **4 merged CJKjp subsets** (one per family:
  NotoSansCJKjp Regular/Bold, NotoSerifCJKjp Regular/Bold), **0 SC**.
- Web PDF `pdffonts` (fat and slim): **21 CJKJP subsets, 0 CJKSC**.
- All 8 shipped SVGs: 319 `font-family="Noto Serif CJK JP"` + 351
  `font-family="Noto Sans CJK JP"` elements (FIX2: 319 + 350; +1 Sans
  run from the reflow splitting runs differently), **0 SC**
  (Newsreader 1930, UnifrakturMaguntia 1).
- Spot-check (same three chars as FIX2, same-rasterizer card-vs-
  reference): 語 card-vs-JP 0.20890 vs card-vs-SC 0.24947 (1.19x),
  本 0.09944 vs 0.10679 (1.07x), 週 0.22798 vs 0.24192 (1.06x) —
  all three favour JP, values identical to FIX2.

## Simplified-residue re-scan

- `scan_simplified_itja.py` (OpenCC s2t-changing AND not-encodable-in-
  euc_jp set): rendered text (8 SVGs + `.text.md` + ABSTRACT.txt)
  **0 chars, 0 occurrences**. Build sources: 1 hit — `帯` U+5E26 in
  `svglib.py:96`'s comment (`不用思源宋体自带的拉丁字形排西文`),
  a code comment, never rendered, pre-existing template text (same
  disclosure as FIX2/nl-ja FIX7). Not a defect.

## New SHAs (FIX3)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-it-ja.text.md` | 53,088 | `57b739d4f96f81a234248dcb24df200644ff10fb8cebfd4d8164d2e3cb12f43c` (unchanged) |
| `La-Lucerna-VOL8-it-ja.pdf` (print) | 576,328 | `d7cd3ed5905bef039fd4cb2bbee1507ff4aa70e239fa7fc7cb2f56d6ec36fafc` |
| `La-Lucerna-VOL8-it-ja.web.pdf` (web, flate-slimmed, shipped) | 747,221 | `c90d93f64c74e6400aa68a6ce07eca5208a15d58fbb4803938f0fa3a2a997282` |
| `ABSTRACT.txt` | 361 | `ac00789117662719a0d45a00410fd9ceec618a8d63e5dcbb1086048fcd05abbb` (unchanged) |

Web PDF intermediate (webpdf.py output, before flate_to_jpeg — not shipped):
1,393,096 B, kept in scratch during verification, then removed to save
disk (reproducible from sources).
Print PDF intermediates (not shipped): fat 18,430,210 B
(`print-fat.pdf`), passthrough 7,784,175 B (`print-passthrough.pdf`) —
same, removed after verification.

## Left as-is (inherited from the core / FIX2, NOT fixed — same as FIX2)

8 TO-FILL nodes (carried verbatim); P2 SPILL OBSERVE (adjudicated in
build 7); 4 sub-1.0 pt D2 junctions (bbox artifact, verified clean in
build 7); 9 unmatched D2 junctions (footer/header U+3000 lines); P8 min
font 9.75 pt (at the floor, as in build 7).

## Core untouched

Only two source changes, in the edition dir only: `svglib.py` (the two
kinsoku sets + `wrap()` pull-downs) and `content12.py:112` (the one
gloss para 19 → 18.5 pt, text unchanged). No core-it file was opened
for editing; core-it `*.py` mtimes are 2026-12-07, and freeze baseline
reproduced core SVGs 8/8 byte-identical.

## Unresolved items

None. All 3 kinsoku violations + the strict-note are fixed by the
pull-down alone (plus the one 0.5 pt size absorption for the P1 gloss,
which keeps the occlusion gate green); no source string needed
rewriting, and no spot was left unresolved.
