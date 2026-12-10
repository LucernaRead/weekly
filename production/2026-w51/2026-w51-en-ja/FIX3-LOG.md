# FIX3-LOG — W51 en-ja, kinsoku pull-down (published-edition correction), 2026-12-10

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-en-ja/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-en-ja-kinsoku-dec09/`
Basis: FIX2 (font SC → JP, 2026-12-10; round 2 proofread FINAL).
Core: core-en, **not touched** (all core-en `*.py` mtimes still 2026-12-07;
freeze baseline 8/8 byte-identical, core SVGs unchanged by the run).
No insert, no commit, no push, no index.json change. A fresh full proofread
round follows; the correction publish is a separate agent's job.

## Defect (coordinator-verified before this fix)

4 true kinsoku violations + 0 strict-notes found by the FIX2 agent's
whole-edition sweep (FIX2-LOG.md, kinsoku section), all pre-existing
build-7 geometry in the Japanese gloss / TO-FILL layer, each verified
against SVG runs and zoomed card crops, and reproduced on the pre-fix
backup SVGs (same 1,421 visual lines):

1. P1 "【" at a line end (y=1452.77) — the TO-FILL note line ends "be
   filled in here before printing. " and the Japanese-style bracket pair
   【TO-FILL T2】 is split, its opening bracket stranded at the line end.
2. P5 "；" at a line start (y=1020.79) — the gloss "注 — a ban =
   何かを止める規則；an account = ウェブサイトのあなたのページ；
   to comply = 規則に従うこと。" wraps so the second ； starts the
   third visual line ("；to comply = 規則に従うこと。").
3. P6 "。" alone on a line (y=675.62, col 3) — the instruction
   "6ページの記事を読んで、答えを選びましょう" wraps so its final 。
   sits alone on the next visual line.
4. P6 "。" alone on a line (y=880.63, col 4) — the gloss
   "注：名前は数字です——誰かに盗まれるまでは" wraps so its final 。
   sits alone on the next visual line.

Root cause (FIX2 conclusion, confirmed): this edition's `wrap()` had
no kinsoku pull-down logic (nl-ja FIX4 has `_NO_START`).

## Starting SHAs verified (before any edit — matched the brief exactly)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-en-ja.text.md` | 53,231 | `d0c7c25188ca13086ab3546f75d53db883c6a9aefcc28900e75227df5e47b86b` |
| `The-Lucerna-VOL8-en-ja.pdf` (print, slimmed) | 597,451 | `10737662924536bafe4162065917235ac39b815867154fae47124310c0485bea` |
| `The-Lucerna-VOL8-en-ja.web.pdf` (web, flate-slimmed, shipped) | 812,690 | `16345d30285104ce1da2f912c7609936e599f46526da35ae1b74fce8843e958e` |
| `ABSTRACT.txt` | 441 | `e730b0d9a4159afade6792c60423dcba19fd324049ebecd0d03e476d67034b15` |

Pre-fix backups (text.md, ABSTRACT.txt, both shipped PDFs, all 8 SVGs,
pre-fix `svglib.py`) in `scratch-fix-en-ja-kinsoku-dec09/backup/`.

## Fix — kinsoku pull-down, edition copy only

- `svglib.py:201–219` (the two sets; applied by
  `scratch-fix-en-ja-kinsoku-dec09/patch_svglib.py`, no hand edit):
  - `_NO_START` (line 210): it-ja FIX3's set verbatim (= nl-ja FIX4's
    set extended with **：/；/〕/…/‥** per the brief, **plus ］/｝/】
    and ASCII `,.;:!?`** so the set covers the kinsoku scanner's full
    CLOSING set — verified: scanner CLOSING ∪ SMALL-KANA ⊆
    `_NO_START`, missing []). ASCII is included on the it-ja precedent:
    the scanner flags ASCII at a line start too, and this edition's
    scan found 0 ASCII-start lines, so inclusion changes nothing
    unless a reflow would create one (ru-ja excluded ASCII for
    Russian/English text; en-ja keeps it for scanner alignment —
    the simulation below shows it changes no extra line).
  - `_NO_END` (line 219, new for this edition): opening brackets/quotes
    （/〔/「/『/〈/《/【/“/‘ — the brief's line-end class, identical
    to it-ja FIX3's set.
  - `wrap()` (line 220): at each greedy break, first the line-start
    pull (lines 250–271: pull preceding CJK chars down one at a time,
    or a preceding Latin word down whole — it-ja's Latin-word pull),
    then the line-end pull (lines 274–276: pull trailing opening
    brackets down to the next line). A `if new:` guard (line 277)
    avoids appending an empty line if a pull-down empties the line.
- **Order matters — es-ja FIX3 lesson, honoured here.** The line-end
  pull runs AFTER the line-start pull. (A start pull can leave the
  line ending with an opening bracket, which only the following end
  pull sees.)
- **Latin-word pull: present but NOT needed for spot 1.** The brief
  flagged that spot 1's preceding unit is Latin text and a Latin-word
  pull might be needed. Simulation showed the end-pull alone fixes it:
  the token `【` is its own token, so the end-pull moves it down
  directly (`…printing. 【` / `TO-FILL T2】` →
  `…printing. ` / `【TO-FILL T2】`); no Latin word is pulled. The
  Latin-word pull stays in the code (it-ja precedent) for quoted-Latin
  start-pull cases elsewhere.
- **No source string changed.** The fix is layout logic only. No
  size/position change was needed anywhere: all 4 spots reflow within
  the same line count, so no knock-on geometry (unlike it-ja FIX3's
  P1 gloss, which needed a 0.5 pt absorption).
- Nothing under `/home/hatch/workspace/weekly-git/tools/` touched; no
  other edition, no core-en file opened for editing.

## Simulation-first (before touching any source)

`simulate_wrap.py`: old `wrap()` (pre-fix `svglib.py`) vs patched
`wrap()` (trial copy) on all 391 CJK-bearing string literals in
`content*.py` × 24 parameter combos actually used in the edition
(serif/sans × 20.5/22/23/23.5/24 pt × 386.5/422.5 px, plus bold
23/24 pt).
Result: **old flags 268, new flags 0; text-preservation mismatches 0**
(joined new-wrap lines == old-wrap lines modulo break-spaces);
265 changed wraps, all of them flag removals (the 268 old flags
include the same latent `。`-alone shapes at non-real combos, e.g.
`content12.py:84` at 23 pt).
The 4 flagged strings at their real parameters, all fixed with the
same line count:

| # | spot | old | new |
|---|---|---|---|
| 1 | P1 TO-FILL T2 box (serif 20.5, 386.5) | `…printing. 【` / `TO-FILL T2】` | `…printing. ` / `【TO-FILL T2】` |
| 2 | P5 gloss (sans 20.5, 386.5) | `…ページ` / `；to comply…` | `…ペー` / `ジ；to comply…` |
| 3 | P6 bridge (sans 20.5, 422.5) | `…選びましょう` / `。` | `…選びましょ` / `う。` |
| 4 | P6 bridge v6 (sans 20.5, 422.5) | `…までは` / `。` | `…まで` / `は。` |

(Spot 4's real width is 422.5, not 386.5: `v6.bridge` is a Flow para,
not a gloss box — first simulated at 386.5 by mistake, re-checked at
422.5: OLD `['…までは', '。']`, NEW `['…まで', 'は。']`.)

## Trial build (scratch build-copy first)

- Trial `run.py` rc=0, TOTAL **150** (A2 58 / B1 68 / B2 24; per page
  10/17/18/18/18/18/12/39; model essay 99 words) — identical flow
  numbers to FIX2. 0 FLOW OVERFLOW / TOO WIDE lines.
- Trial SVG run-diff vs FIX2 SVGs: ONLY the 4 intended line changes
  (P1/P5/P6 runs); P2/P3/P4/P7/P8 **byte-identical**. No other run
  moved, no line count changed anywhere.
- Trial kinsoku scan (FIX2's script verbatim, repointed at the trial
  SVGs): **total visual lines 1,421; raw flags 0; real violations 0;
  strict-notes 0.**
- Trial occlusion audit: **0 flags** (selftest OK, all 6 planted
  classes fired); core 0 flags; NEW vs core 0.

## Re-render

- Render lock `tools/render.lock.d/`: the directory existed, empty, no
  `owner.txt`, no render process running. Memory at claim 1,030 MB
  available (≥ 500 MB gate). Lock claimed 2026-12-10T13:26:23Z as
  `w51-fix-en-ja-kinsoku-dec09` (atomic O_EXCL create of `owner.txt`)
  and released 13:27:30Z by removing only my `owner.txt` (the
  directory was left in place).
- Real-dir `run.py` rc=0, TOTAL **150**, same flow numbers, 0 FLOW
  OVERFLOW / TOO WIDE lines; **all 8 SVGs byte-identical to the trial
  build**.
- `render.py` rc=0, 8 cards + print PDF merged; `webpdf.py` rc=0, font
  report lists **only** `NotoSansCJKJP` / `NotoSerifCJKJP` (+ Newsreader,
  UnifrakturMaguntia) — 0 SC. Fat print PDF **23,332,262 B** (sha
  `b4131249…`); fat web PDF **2,136,493 B** (sha `908819a9…`),
  47,816 text bytes (same 47,816 B as FIX2).
- PDF completeness check: both fat PDFs are 8 pages, 1462.5×2025 pts,
  text layers byte-identical plain + layout (47,816 B each).
- Shipped into the edition dir: `svg/` (8), `cards/` (8), print PDF,
  web PDF (both slimmed, see below). Fat intermediates were kept in
  scratch during verification and then removed to save disk
  (print-fat 23,332,262 B, print-passthrough 7,242,548 B, web-fat
  2,136,493 B — all reproducible from the sources; SHAs/sizes recorded
  here and in SLIM-LOG.md).

## Gates re-run (all green, all identical to FIX2 unless noted)

- `verify-en-ja.py` (FIX2's script, run in the trial build-copy):
  **rc=0, 89 PASS, 0 FAIL** — TOTAL 150, numbering continuous,
  SVGs byte-identical after the run, `_IDX` all 0, JP families only
  (SVG refs: Serif JP 50, Sans JP 376, SC 0), SOP 1.1 style audit True,
  P7 verbatim 8/8 (×2 each), stale/forbidden strings absent, TO-FILL == 6,
  CJK on all 8 pages, fullwidth punctuation only （） ： ？ ＋ ＝ ～ 。、
  」 (legitimate Japanese punctuation), P1 headline 19/56 chars, footer +
  page line on all 8 pages, P1 top band no overlap, P1 edition line
  1611.2/1774, MODEL 99 words, model label present, P8 min font ≥ 9.75 pt
  (floor), P8 last text row y=2558.78 (footer rule 2596), chart/date
  arithmetic True, registry freeze vs core OK 150/150 (diff []), notes
  translated 120/150 (informational).
- `freeze.py baseline` (core-en rebuild): **8/8 SVGs byte-identical**,
  rc=0; core integrity: shipped core SVGs unchanged by the run.
- `freeze.py diff` (core vs edition): rc=0; TOTAL added CJK **2,095**
  (per-page 182/258/183/182/192/197/458/443), added Latin **142** —
  identical to FIX2 (KIT §3: fragments of translated explanation
  strings).
- `p8.py extract`: noted set **76/150** (same set as FIX2).
  `p8.py compare` vs core: **EXTRA_ONLY**, missing=[], extra=[38, 41],
  keydiff=[] — identical to FIX2 (adjudicated acceptance, same as
  W50 en-ja).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent); real audit **0 flags**; core 0 flags; NEW vs core 0.
- `boxtitle_check.py`: **22 titles, 240 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal** (identical to FIX2).
- `spill_sweep.py`: **36 boxes, 160 candidates, 0 SPILL, 160 OBSERVE**
  (identical to FIX2).
- `style_check.py` (print PDF + svg/): rc=0; 8 pages; min fonts
  11.62/11.62/11.62/11.62/11.62/12.75/11.62/11.25 pt; badges 121 total,
  0 mismatches, Latin-only; paper #fbfaf6 present; VOL.4/5 counts 0.
- `pdf_edge_scan.py`: rc=0; **8 pages, 0 TOUCH, 0 NEAR**.
- `.text.md` re-export (`export_text_fanout_ja.py`, the edition's own
  exporter from the preserved cascade scratch): **byte-identical to the
  pre-fix file** (53,231 B, same SHA `d0c7c251…`); `diff` vs pre-fix
  **0 lines**; 150 exercises; Answers appendix 150 lines, numbering
  continuous 1–150; item 150 intact
  (`150. [B1] ライティング — open question — see the writing box; model
  text in the box (内容点で採点)`); registry keydiff vs core [].
- `dump_reg_enja.py` post-fix registry vs the FIX2 registry
  (`registry-postfixed.json`): **0 differing entries**; all 150 answer
  keys and all 150 notes identical — the pull-down changed no text and
  no answer key.
- Web PDF re-slim (`tools/flate_to_jpeg.py --quality 80`):
  2,136,493 → **812,687 B (38.0%)**; 7 images re-encoded, 0 skipped;
  7/7 DCTDecode (pdfimages + pikepdf), 0 Flate; `pdftotext` slim vs
  fat byte-identical (plain + layout); print slim vs web slim
  byte-identical; render diff web-vs-slim worst **0.000330 ≤ 0.0005**
  (P1 0.000330, P2 0.000187, P3 0.000230, P4 0.000218, P5 0.000187,
  P6 0.000000, P7 0.000058, P8 0.000104 — identical to FIX2); 8 pages.
  See `SLIM-LOG.md` (updated).
- Print PDF slim (`jpeg_passthrough.py` + `font_dedup.py`, FIX2
  precedent): 23,332,262 → 7,242,548 → **597,454 B**; text layer
  byte-identical at each step (plain + layout); print slim vs web slim
  byte-identical.

## Kinsoku re-scan (FIX2's script verbatim, only the scratch path changed)

- `kinsoku_enja_fix3.py` on the shipped SVGs: **total visual lines
  1,421; raw flags 0; real violations 0; strict-notes 0.** (1,421
  before — the count is unchanged: every fix kept the same line count.)
  rc=0.
- Per-item elimination evidence (new visual lines at the old
  coordinates, from `kinsoku-fix3-lines.tsv` + zoomed card crops
  `crop-spot{1,2,3,4}-*-2x.png` — each spot目检 confirmed):

  | # | old flag | new lines at the same spot |
  |---|---|---|
  | 1 | P1 y=1452.77 "【" line-end | y=1452.77 `be filled in here before printing.` (ends with `.`); y=1480.44 `【TO-FILL T2】` (whole bracket pair on its own line) |
  | 2 | P5 y=1020.79 "；" line-start | y=991.06 `account = ウェブサイトのあなたのペー`; y=1020.79 `ジ；to comply = 規則に従うこと。` (starts with ジ, ； mid-line) |
  | 3 | P6 y=675.62 "。" alone | y=645.9 `6ページの記事を読んで、答えを選びましょ`; y=675.62 `う。` (。 closes う) |
  | 4 | P6 y=880.63 "。" alone | y=850.91 `注：名前は数字です——誰かに盗まれるまで`; y=880.63 `は。` (。 closes は) |

- 8-card visual check (`cards-contact-fix3.png`): P1–P8 all viewed.
  Clean: no overflow, overlap, truncation, orphaned 。, wrong image,
  tofu, or footer intrusion anywhere.

## JP font verification (re-check)

- Print PDF `pdffonts` (fat): **19 CJKjp subsets, 0 CJKsc**. After
  font_dedup (slim, shipped): **4 merged CJKjp subsets**
  (NotoSansCJKjp Regular/Bold, NotoSerifCJKjp Regular/Bold), **0 SC**.
- Web PDF `pdffonts` (fat and slim, shipped): **19 CJKJP subsets,
  0 CJKSC**.
- All 8 shipped SVGs: 50 `font-family="Noto Serif CJK JP"` + 376
  `font-family="Noto Sans CJK JP"` elements, **0 SC** (Newsreader +
  UnifrakturMaguntia for the Latin/masthead runs) — identical counts
  to FIX2.

## Simplified-residue re-scan

- `scan_simplified_enja.py` (OpenCC s2t-changing AND not-encodable-in-
  euc_jp set): rendered text (8 SVGs + `.text.md` + ABSTRACT.txt)
  **0 chars, 0 occurrences**. Build sources: 1 hit — `帯` U+5E26 in
  `svglib.py:96`'s comment (`不用思源宋体自带的拉丁字形排西文`),
  a code comment, never rendered, pre-existing template text (same
  disclosure as FIX2/nl-ja FIX7). Not a defect.

## New SHAs (FIX3)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-en-ja.text.md` | 53,231 | `d0c7c25188ca13086ab3546f75d53db883c6a9aefcc28900e75227df5e47b86b` (unchanged) |
| `The-Lucerna-VOL8-en-ja.pdf` (print, slimmed, shipped) | 597,454 | `c4b3c6b6471c6614b600782b9418c576daddab3e536e29a5ba95227806b78399` |
| `The-Lucerna-VOL8-en-ja.web.pdf` (web, flate-slimmed, shipped) | 812,687 | `0a12ae418b346e88a9adf483a47b200da5e367375dcaa1bace496d6abd2a4b13` |
| `ABSTRACT.txt` | 441 | `e730b0d9a4159afade6792c60423dcba19fd324049ebecd0d03e476d67034b15` (unchanged) |

Web PDF intermediate (webpdf.py output, before flate_to_jpeg — not shipped):
2,136,493 B, sha256 `908819a9c956576a6f3452344911ee039c379fe563269f904816384eb4b7295a`,
deleted after verification (reproducible from sources; the slimmed copy
is kept in scratch as `web-slim.pdf`).
Print PDF intermediates (not shipped): fat 23,332,262 B
(sha `b413124949e3c1e3f8424a172453409925f96b60076dfc5893d2e08b2d107e33`),
passthrough 7,242,548 B (both deleted after verification).

## New SVG hashes (FIX3 — changed only on P1/P5/P6, and only the 4 flagged lines)

- p1-front `0e912dbbb51415b21cc93894ee35440b20428a112b244da50263ce163bc68204`
- p2-life `87930d04b5561175a97276891cc733b51412ab50f9cfe3002fcf88afca5f34ce` (unchanged)
- p3-culture `e6e9ba7118eb2f0b2d2e14adfe8c70d0225afc4b7d5eada48c033c2711ee898d` (unchanged)
- p4-sport `754d944e8164b1b4c885b4c8d20db25c194efe0c88e48aab0f9fb5bebc965980` (unchanged)
- p5-youth `60b3986ee5ca2a1f9feef00af52f43594360cf82d2874c473e15fb8f89a78053`
- p6-deep `fdc851ca93179f2ea2350e06aed0364468835d420de878284e38c314ab2fda6f`
- p7-lang `fc189e927cd95a0fc79da9ebd5988c37db0f44329f77ee5f22d98d405fe7cf02` (unchanged)
- p8-test `79cf0ce82b178c5a26be549ba90d768468865e89e83e348e341441c7222d199f` (unchanged)

## Left as-is (inherited from the core / FIX2, NOT fixed — same as FIX2)

6 TO-FILL nodes (carried verbatim); P8 noted-set extras [38, 41]
(adjudicated acceptance); spill OBSERVE 160 (false positives); P8 min
font 11.25 pt (style_check) / 9.75 pt floor (verify); Q150 key kept in
English by design (registry freeze diff []); the `svglib.py:114` /
`:295` SC mentions (factual comment / pre-existing probe string).

## Core untouched

Only one source change, in the edition dir only: `svglib.py` (the two
kinsoku sets + `wrap()` pull-downs, lines 201–219 + 220–285). No core-en
file was opened for editing; core-en `*.py` mtimes are 2026-12-07, and
freeze baseline reproduced core SVGs 8/8 byte-identical.

## Unresolved items

None. All 4 kinsoku violations are fixed by the pull-down alone; no
source string needed rewriting, and no spot was left unresolved.
