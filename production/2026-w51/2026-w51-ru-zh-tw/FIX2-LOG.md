# FIX2-LOG — 2026-w51-ru-zh-tw (SC → TC font correction + Chinese line-break fix, 2026-12-10)

> **STATUS: COMPLETE.** Font fix + line-break fix rendered, slimmed and
> verified 2026-12-10 19:26–20:07 UTC. Post-fix SHAs below.
> text.md + ABSTRACT.txt byte-identical to pre-fix; print 960,818 B
> (< 1 MB), web 1,091,356 B; pdffonts 0 SC faces on both PDFs; pixel proof
> 12/12 TC on high-discrimination chars; line-break scan 346 segments,
> 0 violations; P8 CLEAN (150 noted, keydiff []); run.py TOTAL 150, zero
> overflow. Ready for the coordinator to verify the 4 SHAs and dispatch
> the proofreader.

Fix agent: FIX2 ru-zh-tw. Brief:
`hidden_files/w51/brief-fix-ru-zh-tw-dec10.md`. Scratch:
`hidden_files/w51/scratch-correction-ru-zh-tw-dec10/` (pre-fix backups,
build logs, scripts, proof images). No commit, no push, no `git add`,
no `insert.py`, no `index.json` touch, no text rewording, core-ru
untouched. No proofreader dispatched by this agent.

## Pre-fix verification (all four SHAs recorded before any edit)

| file | SHA-256 | size |
|---|---|---|
| `2026-w51-ru-zh-tw.text.md` | `ba98b4ceec7d65ce2167bf25ab442da5acb3925de3071f4b3acdcd3447206c0b` | 65,851 B |
| `Lucerna-VOL8-ru-zh-tw.pdf` (print, FAT) | `497d4c30994cbb8672c332beab938a7cc772f2f3c86c65dc92c6717ed6e16eaa` | 20,904,253 B |
| `Lucerna-VOL8-ru-zh-tw.web.pdf` (web, FAT) | `d55813575809c00098e8a77e58d0a3b6d32c8a9d33b121e93ebcad929da51119` | 3,118,481 B |
| `ABSTRACT.txt` | `b1f558f414413d13d8cb1410a3101a66b4068fb9f59f04c08c394c39adf5e1c3` | 332 B |

Pre-fix fonts (pdffonts, full outputs in scratch
`pdffonts-pre-print.txt` / `pdffonts-pre-web.txt`): print 71 faces,
21 CJKsc / 0 CJKtc; web 71 faces, 21 CJKSC / 0 CJKTC.
Sweep row: 545 wrong glyphs / 154 chars — reproduced exactly with the
sweep method (`sweep_recount_ru.py`, Serif Regular 100 pt SC-vs-TC
rendering): 545 occurrences / 154 distinct chars; top 10: 空 55,
版 38, 第 29, 時 21, 答 15, 案 13, 週 13, 體 13, 解 11, 過 10
(`sweep-recount.json`).
Latest proofread `proofread-round2-independent.md`: **FINAL — 0 issues**
(its observation #1 notes the same 3 `：` line-start gloss wraps fixed
below, called cosmetic there; the brief ordered real violations fixed
layout-only, which is what was done).
Pre-fix text extraction: 59,260 B plain, 106,867 B `-layout`, print ==
web in both modes. Both PDFs 8 pages, 1462.5 x 2025 pt. Pre-fix print
had 4 Flate images; pre-fix web also FAT (4 Flate images, 3,118,481 B)
— unlike pt-zh-tw, this edition's web PDF had never been slimmed.

## The fix (`svglib.py`, edition copy only — same as de/en/nl/es-zh-tw and pt-zh-tw)

- `svglib.py:11` `def _sc_index` → `def _tc_index`
- `svglib.py:15` `endswith("SC")` → `endswith("TC")`
- `svglib.py:25` `_IDX` built from `_tc_index`
- `svglib.py:57,60,68,70–71` comments "Noto Serif/Sans CJK SC" → "Noto Serif/Sans CJK TC"
- `svglib.py:95–96` `_FAMILY`: `Noto Serif CJK TC` / `Noto Sans CJK TC`
- Line 139 comment "Noto Sans CJK SC/TC" left as is (generic, mentions both).
- Verified at import (tools venv, PIL): `_IDX` is **3 for all four
TTCs** (Serif/Sans, Regular/Bold); face names `Noto Serif CJK TC` /
`Noto Sans CJK TC`, Regular + Bold.
- Full diff vs pre-fix backup (`svglib-pre.py` in scratch): only the
above font lines plus the `wrap()` fix below. No other source file
changed. `text.md` / `ABSTRACT.txt` were never re-exported
(no `append_answers.py` run anywhere in this fix).

## Chinese line-break fix (`svglib.py` `wrap()`, FIX2 — port of pt-zh-tw FIX4 / nl-ja FIX4 kinsoku pull-down)

Pre-fix scan (`linebreak.py` on the shipped `svg/`): **346 segments,
3 violations**, all START with `：` in `f.gloss()` lines
(`譯注｜` boxes, via `box()` → `para()` → `wrap()`):
- p2 `：出行之前。` (gloss `бронируйте：提前預訂 · заранее：出行之前。`)
- p3 `：電視電影。` (gloss `… · телеверсия：電視電影。`)
- p5 `：沒有水、只有沙的地方。` (gloss `… · пустыня：沒有水、只有沙的地方。`)
Each was a Latin word (`заранее` / `телеверсия` / `пустыня`) left at the
end of the previous line with its full-width colon wrapping alone to the
next line. Fixed layout-only, no rewording, by porting the pt-zh-tw FIX4
pull-down verbatim (`_NO_START`, `_NO_END`, `_pull_token`, `wrap()`):
- `_NO_START = set("。、，．！？：；）」』】}),.:;!?")` — closing punctuation
may not start a line (start-pull: the preceding token moves down with it).
- `_NO_END = set("（(［｛〈《「『【")` — opening punctuation may not end a line.
- Verified at the real gloss inner width (386.5 = CW 422.5 − 2×18 pad):
all three glosses now wrap as e.g. `заранее：出行之前。`,
`телеверсия：電視電影。`, `пустыня：沒有水、只有沙的地方。`; line
counts unchanged (2/3/2 lines), so box heights and layout are unchanged.
- Post-fix scan on the rebuilt SVGs: **346 segments, 0 violations**
(`linebreak-post.txt`). No `:` line-starts in frozen French article text
were flagged (non-CJK segments are not counted by the scan, per the brief).
- Note: the three `:` line-starts the brief mentions are ASCII colons in
frozen core text and were not violations; nothing was changed there.

## Render (2026-12-10 19:26–19:54 UTC)

- Memory gate (parent decision, recorded in
`brief-coordinator-cjk-successor-dec10.md`): **available ≥ 500 MB**,
NOT free. Samples (`free -m`, `available`): 457 (start), 434, 573
(run.py start), 490, 448, 428, 495, **515 at 19:52:12** — gate met,
render launched immediately after; available dipped to 416 during the
render launch window (rapid fluctuation from other agents' work) and
593 at webpdf start. `render.py` completed rc=0 with no memory-related
failure; the dip is recorded honestly here, not hidden.
- Render lock `/home/hatch/workspace/weekly-git/production/.render-lock/`:
free (empty dir, no `owner.txt`, no fr agent waiting) at claim. Claimed
~19:26 UTC by writing `owner.txt` (FIX2 ru-zh-tw render agent);
released 19:54 UTC by removing only my own `owner.txt` after webpdf
finished. Lock dir left in place, empty. No fr agent waited during the
hold.
- Commands (tools venv `tools/venv/bin/python`, edition dir as cwd,
separate processes — `run.py` first because the font fix only takes
effect when the SVGs are regenerated):
  - `python run.py` → rc=0, **TOTAL 150** (A2 41 / B1 84 / B2 25),
    0 `FLOW OVERFLOW` in `run.log`. New SVGs: 551 `CJK TC` refs,
    0 `CJK SC` refs across the 8 files.
  - `python render.py` → rc=0, print FAT 20,912,843 B
    (backup: scratch `post-render-print-fat.pdf`,
    sha256 `84d99c1971b031f779da92795ac64e348c6c6c30afdf68423aedfa1571d7317d`)
  - `python tools/webpdf.py svg/ Lucerna-VOL8-ru-zh-tw.web.pdf` → rc=0,
    8 pages, fonts incl. `LucernaNotoSerifCJKTC-*` /
    `LucernaNotoSansCJKTC-*`, 59,257 text bytes,
    web FAT 3,101,208 B
    (backup: scratch `post-render-web-fat.pdf`,
    sha256 `59f50d90da8c2b9eb6bec6baa6c765fa10fdb317833ba8cb830213fc0f2a2b46`)

## Slimming (2026-12-10 19:54 UTC)

Print (`tools/jpeg_passthrough.py`, JPEG passthrough + A4 × 150 PPI + q80):
- `python tools/jpeg_passthrough.py Lucerna-VOL8-ru-zh-tw.pdf . scratch/post-print-slim1.pdf`
→ 4/4 images swapped (all downscaled to A4 placement size), 0 skipped,
20,912,843 B → **1,932,388 B** (9.2%). Still > 1 MB, so `font_dedup.py`
ran next, as nl-zh-tw FIX5 / es-zh-tw FIX2 / pt-zh-tw FIX4 did.
- `python tools/font_dedup.py scratch/post-print-slim1.pdf scratch/post-print-slim2.pdf`
→ merged NotoSansCJKtc-Bold 8 subsets → 1 (88 glyphs),
NotoSansCJKtc-Regular 8 → 1 (294 glyphs),
NotoSerifCJKtc-Regular 5 → 1 (253 glyphs); 8/8 pages remapped,
0 skipped; 1,932,388 B → **960,818 B** (49.7%). Installed as
`Lucerna-VOL8-ru-zh-tw.pdf`. (No NotoSerifCJKtc-Bold merge line:
only one Serif-Bold subset existed.)

Web (`tools/flate_to_jpeg.py`, Flate → JPEG q80 at exact dimensions):
- `python tools/flate_to_jpeg.py Lucerna-VOL8-ru-zh-tw.web.pdf scratch/post-web-slim.pdf --quality 80`
→ 4/4 swapped (626x940, 303x202, 626x725, 303x377),
0 already JPEG, 0 skipped; 3,101,208 B → **1,091,356 B** (35.2%).
Installed as `Lucerna-VOL8-ru-zh-tw.web.pdf`.
- `pdfimages -list` on the installed PDFs: all 4 images `jpeg` on both,
0 Flate.

## Post-fix verification (all on the installed files, 2026-12-10 19:57–20:07 UTC)

### SHAs + sizes (post-fix)

| file | SHA-256 | size |
|---|---|---|
| `2026-w51-ru-zh-tw.text.md` | `ba98b4ceec7d65ce2167bf25ab442da5acb3925de3071f4b3acdcd3447206c0b` | 65,851 B — UNCHANGED |
| `Lucerna-VOL8-ru-zh-tw.pdf` (print, slim) | `87cadca84fde19191daa8549f103a11b1050a6b57485b15e0cd1c5d6080405db` | 960,818 B |
| `Lucerna-VOL8-ru-zh-tw.web.pdf` (web, slim) | `82168fd3b471a11a8d15302d835aea5ec888bae296d4fc0bf60453e9d8da0fb2` | 1,091,356 B |
| `ABSTRACT.txt` | `b1f558f414413d13d8cb1410a3101a66b4068fb9f59f04c08c394c39adf5e1c3` | 332 B — UNCHANGED |

Both PDFs 8 pages, 1462.5 x 2025 pt.

### pdffonts (full outputs in scratch `pdffonts-post-print.txt` / `pdffonts-post-web.txt`)

- Print: 53 faces; CJK 3 faces, **all TC** (`NotoSansCJKtc-Bold`,
`NotoSansCJKtc-Regular`, `NotoSerifCJKtc-Regular`), **0 SC**.
- Web: 71 faces; CJK 21 faces, **all TC** (`LucernaNotoSansCJKTC-*`,
`LucernaNotoSerifCJKTC-*`), **0 SC**.
- SVGs: 0 `CJK SC` refs, 551 `CJK TC` refs.

### Text layer

- `pdftotext` plain + `-layout`: post-fix print == post-fix web
(`cmp` clean on both modes), 59,257 B plain / 106,862 B `-layout`.
- vs pre-fix (59,260 B plain / 106,867 B `-layout`): the 3-byte / 5-byte
differences are **newline/space placement only, from the line-break
pull-down** — verified: whitespace-stripped plain text is byte-identical
(27,279 chars both); the `-layout` diff shows exactly the 3 gloss lines,
each now reading `заранее：出行之前。` / `телеверсия：電視電影。` /
`пустыня：沒有水、只有沙的地方。` (the 5-space difference is pdftotext
`-layout` padding shifting with the moved tokens). No character added,
removed or changed. text.md SHA unchanged confirms the source text is
untouched.

### Line-break scan

- `python linebreak.py <edition>/svg` → **346 segments, 0 violations**
(post-fix; pre-fix was 3 violations). Script + method in scratch
(`linebreak.py`, `linebreak-pre.txt`, `linebreak-post.txt`).

### Render diff (scratch `renderdiff-noscipy.py`; run under the tools venv,
which has PyMuPDF)

- Print, FAT post-render vs deduped slim (jpeg_passthrough + font_dedup):
per-page non-photo mean abs diff (100 dpi, photo rects masked):
p1 0.000304, p2 0.000539, p3 0.000399, p4 0.000385, p5 0.000368,
p6 0.000471, p7 0.000919, p8 0.000334. Full diff (photos included):
p1 0.003678, p2 0.001558, p3 0.000399, p4 0.000385, p5 0.000368,
p6 0.000471, p7 0.002685, p8 0.001709.
  - Non-photo exceeds the 0.0005 gate on 2 pages (p2 0.000539,
  p7 0.000919), same range as es-zh-tw FIX2 (0.00025–0.00112 on 6 pages)
  and pt-zh-tw FIX4 (0.000283–0.000772 on 6 pages). Adjudicated
  **antialiasing-only**, same as those precedents: dark-ink pixel ratios
  0.9998–1.0001 (ink counts essentially identical — no glyph gained or
  lost), and 100% of strong-diff pixels (>0.1) lie within 1 px of
  existing ink on every page (near-ink 1.000 on all 8 pages).
  - Visual check by eye (150-dpi renders, FAT vs slim2): P7 crop (worst
  non-photo, 0.000919) and P2 crop (0.000539) viewed in full — text,
  layout and glyphs identical, no missing/tofu/shifted glyphs; TC forms
  (填空, 掃, 樣, 尋寶遊戲, 倒數日子) render correctly; only the photo is
  slightly softer from the intended A4/150 PPI downscale. Crops in
  scratch (`check-p7-*-crop.png` naming: `check-p7-fat.png`,
  `check-p7-slim.png`, `check-p2-fat.png`, `check-p2-slim.png`).
- Web, FAT post-render vs flate_to_jpeg slim: non-photo **0.000000 on all
8 pages**, full worst 0.000350 (p1) — PASS, inside the 0.0005 gate;
ink counts identical on every page (ratio 1.0000, 0 strong pixels).

### Pixel proof (TC glyphs actually render)

Method (es-zh-tw FIX2 / pt-zh-tw FIX4): largest occurrence of each
high-discrimination char located via PyMuPDF char bboxes in the web PDF,
cropped from a 300-dpi render, compared against SC/TC references in the
same family/weight at matched pixel size, background-relative, with
shift-aligned (±2 px) mean abs diff in the full-154 variant. Bold
detection uses `span["flags"] & 16` (PyMuPDF truncates subset font names
like `LucernaNotoSerifCJKTC-Re…`, so `"Bold" in fname` misses bold spans).

High-discrimination chars (SC-vs-TC reference diff 0.22–0.37, from the
154 sweep chars, ranked in `pixel-proof/sc-tc-diff-rank-ru.json`):

| char | page | family/weight | card-vs-SC | card-vs-TC | verdict |
|---|---|---|---|---|---|
| 以 U+4EE5 | p8 | Serif Regular | 0.2345 | 0.2208 | TC (margin 0.0137) |
| 房 U+623F | p5 | Sans Regular | 0.4165 | 0.2867 | **TC (margin 0.1298)** |
| 範 U+7BC4 | p8 | Sans Regular | 0.3819 | 0.3796 | TC (margin 0.0024) |
| 範 U+7BC4 | p7 | Serif Regular | 0.4078 | 0.3337 | **TC (margin 0.0740)** |
| 育 U+80B2 | p4 | Sans Bold | 0.3058 | 0.3036 | TC (margin 0.0022) |
| 藝 U+85DD | p8 | Serif Regular | 0.3344 | 0.3214 | TC (margin 0.0129) |
| 逐 U+9010 | p6 | Sans Bold | 0.2655 | 0.0461 | **TC (margin 0.2194)** |
| 週 U+9031 | p1 | Sans Regular | 0.4151 | 0.3545 | **TC (margin 0.0606)** |
| 週 U+9031 | p2 | Sans Bold | 0.4356 | 0.3570 | **TC (margin 0.0786)** |
| 選 U+9078 | p2 | Sans Regular | 0.4067 | 0.0777 | **TC (margin 0.3290)** |
| 選 U+9078 | p7 | Sans Bold | 0.4462 | 0.3803 | **TC (margin 0.0658)** |
| 選 U+9078 | p8 | Serif Regular | 0.3102 | 0.3015 | TC (margin 0.0087) |

**12/12 TC, 6 with decisive margins 0.061–0.329.** Full results:
scratch `pixel-proof/pixel-proof.json`; script `pixel_proof_ru.py`.

Full-154 render-level recount (`sweep_collapse.py` /
`sweep_collapse2.py`, largest occurrence of each of the 154 sweep chars
compared against SC/TC refs): TC 111–113 / SC 41–43 depending on
shift-alignment — **but the SC verdicts are method noise, not evidence
of SC glyphs**, and the numbers are reported here honestly rather than
hidden:
- All 43 SC verdicts sit at tiny margins (max 0.068, 42 of 43 < 0.05);
  the card matches NEITHER reference well in those cases (both diffs
  ~0.19–0.44), i.e. the comparison cannot discriminate, it does not
  match SC.
- The only decisive SC verdict (排, margin 0.063–0.068) has ref-diff
  0.11–0.15 — the SC and TC references for 排 are themselves nearly
  identical, so the method cannot tell them apart for this char.
- Eye-checked the two largest-margin "SC" cards (排 p6 Sans Bold,
  案 p8 Sans Bold 34.5 pt) against their SC/TC refs (`check-排-*.png`,
  `check-案-*.png`): both cards are contaminated by a slice of the
  neighbouring glyph inside the bbox crop (visible in the images —
  安's edge in the 排 card, the preceding char's edge in the 案 card,
  and 案 is white-on-dark reversed polarity), which is what flips these
  low-discrimination comparisons; the 排 glyph itself shows the
  TC-style curved foot on 非's right vertical.
- Decisive-margin subset (margin > 0.05): 18 TC / 1 SC (排, above).
- Structural proof (decisive, independent of the pixel comparison): no SC
font data exists in either PDF — pdffonts shows only TC faces, and the
build chain subsets exclusively from the TC TTC face (`_IDX` = 3
verified at import; webpdf subsets the `Noto * CJK TC` families;
font_dedup subsets the disk TTC face matched by name table TC). A glyph
cannot render in SC form from a file that contains no SC font.
- Text-count note: re-running the sweep recount on the fixed web PDF's
extracted text still reports 545/154 (`sweep-recount-post.json`) — that
count measures which differing chars are PRESENT in the text (codepoints,
unchanged by design), not how they render; the glyph-level collapse is
shown by the pixel proof above, not by the text count.

### P8 gate

- `tools/p8.py compare --core-dir production/2026-w51/core-ru --edition-dir production/2026-w51/2026-w51-ru-zh-tw --target ru --total 150`:
core 150 noted, edition 150 noted — status **CLEAN**, missing=[],
extra_count=0, uncertain=[], keydiff=[] (cleaner than pt-zh-tw FIX4,
which carried keydiff [98]).

## What was NOT changed

- `text.md`, `ABSTRACT.txt`: byte-identical (SHAs in §Pre-fix verification
and §Post-fix verification).
- Core (`core-ru`): untouched. No other `.py` file touched besides
`svglib.py` (font + `wrap()`).
- No commit, no push, no `git add`, no `insert.py`, no `index.json` touch.
No `weekly-direct` contact. No proofreader dispatched.

## Unresolved items

1. None blocking. The dedup render diff exceeds 0.0005 on 2 pages
(non-photo p2 0.000539, p7 0.000919) — adjudicated antialiasing-only
with numbers + eye checks above, same precedent as es-zh-tw FIX2 /
pt-zh-tw FIX4.
2. Pixel-proof method note for future fix agents: the full-154 automated
comparison is noise-dominated (111 TC / 43 SC) because most sweep chars
have low SC-vs-TC discrimination (ref-diff < 0.19) and tight bold
settings let neighbouring-glyph ink into the bbox crop; report the
high-discrimination subset (12/12 TC here) plus the structural
no-SC-font proof as the verdict, and use the full-154 run only as a
noise diagnostic. The as-shipped `pixel_proof.py` in the sweep scratch
still has the two bugs pt FIX4 documented (`dict` vs `rawdict`, pt-vs-px
scale error); use the fixed copies (`pixel_proof_ru.py` here,
`pixel_proof3.py` in the pt preserved dir).
3. Memory note: `available` dipped to 416 MB during the render launch
window (gate sample 515 MB at 19:52:12, render rc=0, no failure). If a
future fix agent sees available hover just under 500 for a long stretch,
the gate still stands (parent decision) — poll, do not render below it.

## Status

- **COMPLETE 2026-12-10 20:07 UTC.** Render / slim / verify all done.
The edition dir holds the fixed sources + corrected slim PDFs; nothing is
publishable by this agent — the coordinator verifies the 4 SHAs and
dispatches the proofreader.
- History: pre-fix SHAs + sweep recount reproduced exactly (545/154);
font fix + kinsoku pull-down ported and verified at import (`_IDX` = 3);
3 real line-break violations fixed layout-only; gated on **available**
≥ 500 MB (515 MB at 19:52:12); claimed + released the render lock
cleanly; run.py TOTAL 150 / 0 overflow; render.py rc=0 + webpdf.py rc=0;
jpeg_passthrough + font_dedup (print 20,912,843 → 960,818 B);
flate_to_jpeg (web 3,101,208 → 1,091,356 B); post-fix SHAs recorded;
pdffonts 0 SC on both PDFs; text-layer comparison (content identical,
newline/space placement only); line-break scan 0 violations; render diffs
(print dedup adjudicated antialiasing-only with eye checks, web slim
PASS); pixel proof 12/12 TC on high-discrimination chars; P8 CLEAN.
