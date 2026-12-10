# FIX2-LOG — W51 en-ja, Japanese layer SC → JP fonts (published-edition correction), 2026-12-10

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-en-ja/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-correction-en-ja-dec09/`
Basis: build 7 + cascade fixes (FIX-LOG.md; round 2 proofread FINAL).
Core: core-en, **not touched** (all core-en `*.py` mtimes still 2026-12-07;
freeze baseline 8/8 byte-identical, core SVGs unchanged by the run).
No insert, no commit, no push, no index.json change. A fresh full proofread
round follows; the correction publish is a separate agent's job.

## Defect (single, coordinator-verified before this fix)

The published Japanese-reader edition rendered its Japanese explanation
layer in Simplified Chinese fonts. Whole-edition CJK font sweep
(`cjk-font-sweep-report-dec09.md`, pixel-proved): 425 wrong-glyph
occurrences / 95 distinct characters. Pre-fix web PDF (`ecdac8dd…`)
pdffonts: 19 CJK subsets, all CJKSC, 0 CJKJP; print PDF (`fba6d021…`):
19 CJKsc, 0 CJKjp. Root cause: this edition's OWN `svglib.py` copy used
`_sc_index` (TTC index 2, SC).

## Starting SHAs verified (before any edit — matched the brief exactly)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-en-ja.text.md` | 53,231 | `d0c7c25188ca13086ab3546f75d53db883c6a9aefcc28900e75227df5e47b86b` |
| `The-Lucerna-VOL8-en-ja.pdf` (print, fat) | 23,335,594 | `fba6d021fda55e9893dadf48fddc303be73ac87b980a889b7dbbca9b5e2511f5` |
| `The-Lucerna-VOL8-en-ja.web.pdf` (web, fat, shipped) | 2,139,768 | `ecdac8dd30f6ded66a310a0c765ab1b34e4f75e4a75f180b7a40bbda71daea15` |
| `ABSTRACT.txt` | 441 | `e730b0d9a4159afade6792c60423dcba19fd324049ebecd0d03e476d67034b15` |

Pre-fix backups (text.md, ABSTRACT.txt, all 8 SVGs, pre-fix `svglib.py`,
pre-fix web PDF) in `scratch-correction-en-ja-dec09/backup/` (+
`web-prefixed.pdf`); pre-fix registry dumped to
`scratch-correction-en-ja-dec09/registry-prefixed.json` (see below).
Pre-fix pdffonts re-confirmed by this agent before editing: web 19 CJKSC /
0 CJKJP, print 19 CJKsc / 0 CJKjp.

## Fix — font SC → JP, edition copy only

- `svglib.py:11` `def _sc_index` → `def _jp_index`
- `svglib.py:15` `endswith("SC")` → `endswith("JP")`
- `svglib.py:25` `_IDX` built from `_jp_index`
- `svglib.py:52` comment SC → JP (serif family in use)
- `svglib.py:76–77` `_FAMILY`: `Noto Serif CJK JP` / `Noto Sans CJK JP`
- Line 114 still says "SC/TC" (generic statement about the fix2 quote
advance; JP shares the full-width design) — left as is, same as the
nl-ja FIX7 / es-ja FIX2 / it-ja FIX2 / ru-ja FIX2 precedents. Line 295
(`"　包裹"` probe string in a U+3000 comment) is pre-existing template
text, not a font reference — left as is.
- `_D5_READER` left as `"latin"` (en-ja's own value; latin/cjk share
routing per the file's own comment — the brief's fix is the index
function + family names only).
- Nothing under `/home/hatch/workspace/weekly-git/tools/` touched; no
other edition, no core-en file opened for editing.
- Verified at import: `_IDX` is **0** for all four TTCs (Serif/Sans,
Regular/Bold); TTC index 0 confirmed JP by face-name listing
(JP, KR, SC, TC order).

## Re-render

- Trial run in a scratch build-copy first: `run.py` rc=0, TOTAL **150**
(A2 58 / B1 68 / B2 24; per page 10/17/18/18/18/18/12/39; model essay
99 words) — identical flow numbers to build 7. Trial SVGs vs pre-fix
SVGs: after normalising only the font-family names (SC→JP), the diff
is **0 lines on all 8 pages** — geometry byte-identical; only the named
font family changed (Noto CJK faces share metrics across variants).
(The build-copy needed `assets/` copied in: `svglib.py` loads
`assets/lucerna-moth.svg` at import.)
- Render lock `tools/render.lock.d/`: the directory existed, empty, no
`owner.txt`, no render process running. Memory at claim 1,394 MB
available (≥ 500 MB gate; an earlier check during prep read 480 MB,
so the render waited until memory recovered). Lock claimed
2026-12-10T13:02:39Z as `w51-fix-en-ja` (atomic create of `owner.txt`
with `noclobber`) and released 13:03:57Z by removing only my
`owner.txt` (the directory was left in place).
- Real-dir `run.py` rc=0, TOTAL **150**, same flow numbers, 0
FLOW OVERFLOW / NOSPACE / TOO WIDE lines; all 8 SVGs byte-identical
to the trial build.
- `render.py` rc=0, 8 cards + print PDF merged; `webpdf.py` rc=0, font
report lists **only** `NotoSansCJKJP` / `NotoSerifCJKJP` (+ Newsreader,
UnifrakturMaguntia) — 0 SC. Fat print PDF **23,332,256 B** (sha
`31c53626…`); fat web PDF **2,136,496 B** (sha `594f161f…`),
47,816 text bytes (same 47,816 B as build 7).
- PDF completeness check: **both fat PDFs are 8 pages, 1462.5×2025 pts,
text layers byte-identical plain + layout** (47,816 B each).
- Shipped into the edition dir: `svg/` (8), `cards/` (8), print PDF,
web PDF (both slimmed, see below). Fat intermediates kept only in
scratch (`web-fat.pdf`; the 23 MB fat print and the 7,242,542 B print
passthrough intermediate were deleted after the slim was verified;
their SHAs/sizes are recorded above and in SLIM-LOG.md).

## Gates re-run (all green, all identical to build 7 unless noted)

- `verify-en-ja.py` (new, in scratch; adapted from the en-zh-tw
`verify.py` — same en core, en-ja expectations, adaptations documented
in its header: en-ja footer/page-line format, P1 top band / edition
line / headline, post-cascade "two days" golden sentence, MODEL 99
words with bare "MODEL" label, registry freeze expects diff [] on
(page,level,key), JP font checks, fullwidth punctuation informational
only, TO-FILL 6): **rc=0, 89 PASS** — TOTAL 150, numbering continuous,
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
identical to build 7 (KIT §3: fragments of translated explanation
strings).
- `freeze.py diff` (pre-fix backup SVGs vs post-fix SVGs): **+0/−0
strings on all 8 pages**, added CJK 0, added Latin 0 — the font switch
changed zero strings.
- `p8.py extract`: noted set **76/150** (same set as build 7).
`p8.py compare` vs core: **EXTRA_ONLY**, missing=[], extra=[38, 41],
keydiff=[] — identical to build 7 (adjudicated acceptance, same as
W50 en-ja).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
controls silent); real audit **0 flags**; core 0 flags; NEW vs core 0.
- `boxtitle_check.py`: **22 titles, 240 body lines, 0 DEFECT, 0 OBSERVE,
0 marginal** (identical to build 7).
- `spill_sweep.py`: **36 boxes, 160 candidates, 0 SPILL, 160 OBSERVE**
(identical to build 7).
- `style_check.py` (print PDF + svg/): rc=0; 8 pages; min fonts
11.62/11.62/11.62/11.62/11.62/12.75/11.62/11.25 pt; badges 121 total,
0 mismatches, Latin-only; paper #fbfaf6 present; VOL.4/5 counts 0.
- `pdf_edge_scan.py`: rc=0; **8 pages, 0 TOUCH, 0 NEAR**.
- `.text.md` re-export (`export_text_fanout_ja.py`, the edition's own
exporter from the preserved cascade scratch): **byte-identical to the
pre-fix file** (53,231 B, same SHA); 150 exercises; Answers appendix
150 lines, numbering continuous 1–150; item 150 intact
(`150. [B1] ライティング — open question — see the writing box; model
text in the box (内容点で採点)`); registry keydiff vs core [].
(The 8 other `^\d+\. \[` matches in the file are the P8 battery MCQ
option lines 112–119 in the body, legitimate.)
- `dump_reg_enja.py` post-fix registry vs the pre-fix registry:
**0 differing entries**; all 150 answer keys and all 150 notes
identical — the font switch changed no text and no answer key.
- Three-way check: (a) registry keys vs core 150/150, keydiff=[];
(b) `p8.py compare` keydiff=[] (the KIT's known Q150 dash artifact —
`detect_note` truncating the key at ` — ` — is a parser artifact, the
full key prints verbatim and `p8.compare` keydiff=[]); (c) key-in-article
covered by the registry freeze (150/150).
- Web PDF re-slim (`tools/flate_to_jpeg.py --quality 80`):
2,136,496 → **812,690 B (38.0%)**; 7 images re-encoded, 0 skipped;
7/7 DCTDecode (pdfimages + pikepdf), 0 Flate; `pdftotext` slim vs
fat byte-identical (plain + layout); print slim vs web slim
byte-identical; render diff web-vs-slim worst **0.000330 ≤ 0.0005**
(P1 0.000330, P2 0.000187, P3 0.000230, P4 0.000218, P5 0.000187,
P6 0.000000, P7 0.000058, P8 0.000104); 8 pages. See `SLIM-LOG.md` (new).
- Print PDF slim (`jpeg_passthrough.py` + `font_dedup.py`, build-7
precedent): 23,332,256 → 7,242,542 → **597,451 B**; text layer
byte-identical at each step (plain + layout); print slim vs web slim
byte-identical.

## JP font verification

- Print PDF `pdffonts` (fat): **19 CJKjp subsets, 0 CJKsc**. After
font_dedup (slim, shipped): **4 merged CJKjp subsets**
(NotoSansCJKjp Regular/Bold, NotoSerifCJKjp Regular/Bold), **0 SC**.
(Before: 19 CJKsc, 0 JP.)
- Web PDF `pdffonts` (fat and slim, shipped): **19 CJKJP subsets,
0 CJKSC**. (Before: 19 CJKSC, 0 JP.)
- All 8 shipped SVGs: 50 `font-family="Noto Serif CJK JP"` + 376
`font-family="Noto Sans CJK JP"` elements, **0 SC** (Newsreader +
UnifrakturMaguntia for the Latin/masthead runs).
- SC-vs-JP reference renders (same chars, CairoSVG refs, tight-cropped,
200pt serif) differ clearly for all eight spot-check chars:
語 0.14301, 本 0.05940, 週 0.09855, 今 0.09973, 直 0.29735,
骨 0.10357, 令 0.14521, 海 0.10634 (mean abs diff / 255).
(An earlier 100pt attempt returned all-zero diffs — an alpha-handling
bug in that throwaway script: transparent background read as black ink.
Re-run with proper white compositing; the PNG bytes differed all along.)
- Whole-page render proof (stronger than single-glyph crops): the same
SVG re-rendered with CairoSVG in JP vs SC gives measurably different
pages — P7 0.000564, P1 0.000157 mean abs diff — while the shipped
cards are **pixel-identical (0.000000)** to the JP re-render and differ
from the SC re-render by exactly the JP-vs-SC amount. The cards ARE
the JP render.
- Spot-check on the rendered cards (zoomed crops in
`scratch-correction-en-ja-dec09/jp-spotcheck-2x.png`): 語 (P1 edition
line, serif bold 36), 週 (P1 top band, sans 17), 本 (P7 readers'
letter, serif 22), 直 (P7 error clinic, sans 19.5) all show the JP
shapes.
- 8-card visual check (`cards-contact.png`): P1–P8 all viewed. Clean:
no overflow, overlap, truncation, orphaned 。, wrong image, tofu, or
footer intrusion anywhere. P8 keys bottom confirmed with a clean gap
above the footer rule.

## Whole-edition re-sweeps

- Kinsoku (`kinsoku_enja.py`, ko-ja visual-line method: baseline-y
clustering + column-start-zone grouping, 4 px tolerance):
**total visual lines 1,421; raw flags 4; real violations 4 (see
Unresolved items below); strict-notes 0.** The identical 4 flags +
0 strict-notes reproduce on the PRE-FIX backup SVGs (same 1,421
lines) — they are build-7 geometry, not introduced by this font fix
(geometry is byte-identical apart from font names).
Adjudication of all 4, verified against the SVG runs and against
zoomed crops of the rendered cards (`kinsoku-flags-board.png`):
1. P1 END-OPENING 【 (y=1452.77): the TO-FILL note line ends "be
filled in here before printing. " — the Japanese-style bracket pair
is split so its opening bracket strands at the end of the line
(行末禁則). The bracketed content is the Latin TO-FILL tag, but
the bracket itself is Japanese-style and the split is visible on
the card — counted real, same standard as ru-ja FIX2's P8 key 138.
2. P5 START-CLOSING ； (y=1020.79): the gloss "注 — a ban =
何かを止める規則；an account = ウェブサイトのあなたのページ；
to comply = 規則に従うこと。" wraps so the second ； (closing
the "…ページ" clause) starts the third visual line
("；to comply = 規則に従うこと。"). Real — Japanese gloss layer.
3. P6 START-CLOSING 。 (y=675.62, col 3): the instruction
"6ページの記事を読んで、答えを選びましょう" wraps so its final
。 sits alone on the next visual line. Real — same shape as
it-ja FIX2 violation #3.
4. P6 START-CLOSING 。 (y=880.63, col 4): the gloss
"注：名前は数字です——誰かに盗まれるまでは" wraps so its final
。 sits alone on the next visual line. Real.
- Simplified residue (`scan_simplified_enja.py`, OpenCC s2t-changing
AND not-encodable-in-euc_jp set — the JA-correct refinement from
the nl-ja FIX7 scan): rendered text (8 SVGs + `.text.md` +
ABSTRACT.txt) **0 chars, 0 occurrences**. Build sources: 1 hit —
`帯` U+5E26 in `svglib.py:96`'s comment (`不用思源宋体自带的拉丁字形排西文`),
a code comment, never rendered, pre-existing template text (same
disclosure as nl-ja FIX7 / es-ja FIX2 / it-ja FIX2 / ru-ja FIX2).
Not a defect.

## New SHAs (FIX2)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-en-ja.text.md` | 53,231 | `d0c7c25188ca13086ab3546f75d53db883c6a9aefcc28900e75227df5e47b86b` (unchanged) |
| `The-Lucerna-VOL8-en-ja.pdf` (print, slimmed, shipped) | 597,451 | `10737662924536bafe4162065917235ac39b815867154fae47124310c0485bea` |
| `The-Lucerna-VOL8-en-ja.web.pdf` (web, flate-slimmed, shipped) | 812,690 | `16345d30285104ce1da2f912c7609936e599f46526da35ae1b74fce8843e958e` |
| `ABSTRACT.txt` | 441 | `e730b0d9a4159afade6792c60423dcba19fd324049ebecd0d03e476d67034b15` (unchanged) |

Web PDF intermediate (webpdf.py output, before flate_to_jpeg — not shipped):
2,136,496 B, sha256 `594f161fceefe788583fd70fef7321fdac808f4eac4316ec99a53a8f0ca8d02c`,
kept only as `scratch-correction-en-ja-dec09/web-fat.pdf`.
Print PDF intermediates (not shipped): fat 23,332,256 B
(sha `31c536261632aec87f307635dba87fe7c1c028b562bc58f2193ae9c5890dfb78`),
passthrough 7,242,542 B (both deleted after verification).

## New SVG hashes (FIX2 — changed only in font-family names)

- p1-front `847c8d1117949910c381f6183af3471cc5ba51f4d640d0c7ca4f83e9159c02f0`
- p2-life `87930d04b5561175a97276891cc733b51412ab50f9cfe3002fcf88afca5f34ce`
- p3-culture `e6e9ba7118eb2f0b2d2e14adfe8c70d0225afc4b7d5eada48c033c2711ee898d`
- p4-sport `754d944e8164b1b4c885b4c8d20db25c194efe0c88e48aab0f9fb5bebc965980`
- p5-youth `87dd57888d95ccc6773e937716ff6da149a13296dea44dc8301795e5c1e200f7`
- p6-deep `bbd6c3cac23c20d2ff26222c2a71443734be2c2017a7a23773175f6bf8698348`
- p7-lang `fc189e927cd95a0fc79da9ebd5988c37db0f44329f77ee5f22d98d405fe7cf02`
- p8-test `79cf0ce82b178c5a26be549ba90d768468865e89e83e348e341441c7222d199f`

## Left as-is (inherited from the core / build 7, NOT fixed — same as build 7)

6 TO-FILL nodes (carried verbatim); P8 noted-set extras [38, 41]
(adjudicated acceptance); spill OBSERVE 160 (false positives); P8 min
font 11.25 pt (style_check) / 9.75 pt floor (verify); Q150 key kept in
English by design (registry freeze diff []); the `svglib.py:114` /
`:295` SC mentions (factual comment / pre-existing probe string).

## Core untouched

Only one source change, in the edition dir only: `svglib.py` (index
function + family names + comments). No core-en file was opened for
editing; core-en `*.py` mtimes are 2026-12-07, and freeze baseline
reproduced core SVGs 8/8 byte-identical.

## Unresolved items

**4 pre-existing true kinsoku violations, inherited from build 7**
(listed above). They are NOT fixed in this FIX2 because the brief's fix
is the font defect only ("唯一修复") and its red line forbids any other
change ("只改上述缺陷及其直接后果…不改任何其他内容"). Fixing them
requires porting the nl-ja FIX4 `_NO_START` pull-down into this edition's
`wrap()` (a layout-logic change that reflows the affected lines and
changes SVG geometry), re-running all gates, and re-checking the
reflowed lines — a separate fix, for the coordinator to dispatch. The
fresh proofread round should be told about them; they are visible on
the rendered cards (crops in `kinsoku-flags-board.png`) and do not
affect the font correction itself. Nothing else is unresolved.
