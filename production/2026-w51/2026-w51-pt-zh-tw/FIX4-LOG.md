# FIX4-LOG — 2026-w51-pt-zh-tw (SC → TC font correction + Chinese line-break fix, 2026-12-10)

> **STATUS: COMPLETE.** Font fix + line-break fix rendered, slimmed and
> verified 2026-12-10 18:47–19:06 UTC (resume agent). Post-fix SHAs below.
> text.md + ABSTRACT.txt byte-identical to pre-fix; print 708,208 B
> (< 1 MB), web 847,898 B; pdffonts 0 SC faces on both PDFs; pixel proof
> 7/8 TC on high-discrimination chars; line-break scan 353 segments,
> 0 violations; P8 CLEAN (150 noted, keydiff [98]). Ready for the
> coordinator to verify the 4 SHAs and dispatch the proofreader.

Fix agent: FIX4 pt-zh-tw. Brief:
`hidden_files/w51/brief-fix-pt-zh-tw-dec09.md`. Resume brief:
`hidden_files/w51/brief-resume-pt-zh-tw-fix4-dec10.md`. Scratch:
`hidden_files/w51/scratch-correction-pt-zh-tw-dec09/` (pre-fix backups,
build copy, scripts, logs). No commit, no push, no `git add`, no
`insert.py`, no `index.json` touch, no text rewording, core-pt untouched.

## Pre-fix verification (all four SHAs matched the brief before any edit)

| file | SHA-256 | size |
|---|---|---|
| `2026-w51-pt-zh-tw.text.md` | `ba97c3c8d38992d2b12a3b903baecac9742948b01f52e1972f57a6b899b8f8b4` | 50,414 B |
| `Lucerna-VOL8.pdf` (print, FAT) | `baa31a9248be67e35144d07e952f4543756ae65e8c58feb8cc4db6dd0376b4c9` | 11,121,964 B |
| `Lucerna-VOL8.web.pdf` (web, slim) | `e68d535d5517e33b1c5681e4a6da8e526dd902b5bc225f300e4ee600acadc549` | 847,792 B |
| `ABSTRACT.txt` | `df19859a1d7caa25c414105f986f26c567e2dab4b1ef6129e09426056cfac840` | 490 B |

Pre-fix fonts (pdffonts re-verified, full outputs in scratch
`pdffonts-pre-print.txt` / `pdffonts-pre-web.txt`): print 37 faces,
18 CJKsc / 0 CJKtc; web 37 faces, 18 CJKSC / 0 CJKTC.
Sweep row: 862 wrong glyphs / 161 chars.
Latest proofread `proofread-round4-independent.md`: FINAL — 0 issues.
Pre-fix text extraction: 48,368 B plain, 102,319 B `-layout`, print ==
web in both modes. Both PDFs 8 pages, 1462.5 x 2025 pt.

## The fix (`svglib.py`, edition copy only — same as de/en/nl/es-zh-tw)

- `svglib.py:11` `def _sc_index` → `def _tc_index`
- `svglib.py:15` `endswith("SC")` → `endswith("TC")`
- `svglib.py:25` `_IDX` built from `_tc_index`
- `svglib.py:49,52` comments "Noto Serif CJK SC" → "Noto Serif CJK TC"
- `svglib.py:76–77` `_FAMILY`: `Noto Serif CJK TC` / `Noto Sans CJK TC`
- Line 114 comment "Noto Sans CJK SC/TC" left as is (generic, mentions both).
- Verified at import (tools venv, PIL): `_IDX` is **3 for all four
TTCs** (Serif/Sans, Regular/Bold); face names `Noto Serif CJK TC` /
`Noto Sans CJK TC`, Regular + Bold. Re-verified by the resume agent
2026-12-10 18:52 UTC — same result.
- No other source file changed except the `wrap()` line-break fix below
(same file). `text.md` / `ABSTRACT.txt` were never re-exported
(no `append_answers.py` run anywhere in this fix).

## Chinese line-break fix (`svglib.py` `wrap()`, FIX4 — port of nl-ja FIX4 kinsoku pull-down)

The line-break scan (see §Line-break scan) found 8 violations in the
shipped edition, all in `bridge()` paragraphs, all going through
`wrap()`. Fixed layout-only, no rewording, by porting the nl-ja FIX4
pull-down to Chinese:

- `_NO_START = set("。、，．！？：；）」』】}),.:;!?")` — closing punctuation
may not start a line (start-pull: the preceding token moves down with it).
- `_NO_END = set("（(［｛〈《「『}),.:;!?`, must not END with `（(［｛〈《「『【`.
CJK-bearing test includes CJK punctuation U+3000–U+303F (a first pass
with only U+4E00–U+9FFF missed the three lone-`。` lines — segments
consisting solely of `。` were filtered out; corrected and re-run).
- Result: **pre-fix 353 segments, 8 violations; post-fix 353 segments,
0 violations.** All 8 fixed by the layout-only pull-down above;
nothing unresolved.
- Note: the em-dash separator paragraphs (`— 第 N 頁 —`, P8,
`content8.py`, `split=False`) were NOT flagged: `—` is not in the
no-start set, same adjudication as es-zh-tw FIX2.

## Render (resume run, 2026-12-10 18:47–18:49 UTC)

- Memory gate (parent decision 2026-12-10 18:39 UTC, recorded in
`brief-coordinator-cjk-successor-dec10.md`): **available ≥ 500 MB**,
NOT free. `free -m` before render: available 1010 MB (first check),
845 MB (immediately pre-render). The old free-column gate (never met
in ~55 min of watching, 40 samples max 478 MB) is superseded; not
re-litigated.
- Render lock `/home/hatch/workspace/weekly-git/production/.render-lock/`:
free (empty dir, no `owner.txt`, no fr agent waiting). Claimed 18:52 UTC
by writing `owner.txt` (FIX4 pt-zh-tw resume agent); released 18:48 UTC
by removing only my own `owner.txt` after webpdf finished. Lock dir
left in place, empty.
- Commands (tools venv `tools/venv/bin/python`, edition dir as cwd,
separate processes):
  - `python render.py` → rc=0, print FAT 11,130,766 B
    (backup: scratch `post-render-print-fat.pdf`,
    sha256 `ded63c0598039651b206655dbd8b4a2ced1fda202a69887bf3643cbbb917d0d6`)
  - `python tools/webpdf.py svg/ Lucerna-VOL8.web.pdf` → rc=0,
    8 pages, 580 distinct chars, families Newsreader / Noto Sans CJK TC /
    Noto Serif CJK TC / UnifrakturMaguntia, 48,366 text bytes,
    web FAT 1,426,825 B
    (backup: scratch `post-render-web-fat.pdf`,
    sha256 `576259f2e9df1c10cda36766240792310b7608904778e3876a99b804e379f4cc`)
- `run.py` had already been run on the scratch build copy by the FIX4
agent (rc=0, TOTAL 150, registry identical to published); not re-run in
the edition dir. P8 gate re-run post-render (see §Post-fix verification).

## Slimming (2026-12-10 18:49–18:50 UTC)

Print (`tools/jpeg_passthrough.py`, JPEG passthrough + A4 × 150 PPI + q80):
- `python tools/jpeg_passthrough.py Lucerna-VOL8.pdf . scratch/post-print-slim1.pdf`
→ 5/5 images swapped (all downscaled to A4 placement size), 0 skipped,
11,130,766 B → **2,070,479 B** (18.6%). Still > 1 MB, so `font_dedup.py`
ran next, as nl-zh-tw FIX5 / es-zh-tw FIX2 did.
- `python tools/font_dedup.py scratch/post-print-slim1.pdf scratch/post-print-slim2.pdf`
→ merged NotoSansCJKtc-Bold 2 subsets → 1 (23 glyphs),
NotoSansCJKtc-Regular 8 → 1 (244 glyphs),
NotoSerifCJKtc-Bold 1 → 1 (6 glyphs),
NotoSerifCJKtc-Regular 7 → 1 (412 glyphs); 8/8 pages remapped,
0 skipped; 2,070,479 B → **708,208 B** (34.2%). Installed as
`Lucerna-VOL8.pdf`.

Web (`tools/flate_to_jpeg.py`, Flate → JPEG q80 at exact dimensions):
- `python tools/flate_to_jpeg.py Lucerna-VOL8.web.pdf scratch/post-web-slim.pdf --quality 80`
→ 5/5 swapped (626x505 L, 186x140, 303x202, 186x257, 303x224),
0 already JPEG, 0 skipped; 1,426,825 B → **847,898 B** (59.4%).
Installed as `Lucerna-VOL8.web.pdf`.
- `pdfimages -list` on the installed web PDF: all 5 images `jpeg`,
0 Flate. Print PDF: all 5 images `jpeg` as well.

## Post-fix verification (all on the installed files, 2026-12-10 18:50–19:06 UTC)

### SHAs + sizes (post-fix)

| file | SHA-256 | size |
|---|---|---|
| `2026-w51-pt-zh-tw.text.md` | `ba97c3c8d38992d2b12a3b903baecac9742948b01f52e1972f57a6b899b8f8b4` | 50,414 B — UNCHANGED |
| `Lucerna-VOL8.pdf` (print, slim) | `d6168a05df5eb1f6bc31f5fcfff0dbabf97019aa9f20dc7ff691aadf2369cdd0` | 708,208 B |
| `Lucerna-VOL8.web.pdf` (web, slim) | `4d9f1e7db7135654a44de948e01a4e83bed76f32cedec566c9c55684fa588771` | 847,898 B |
| `ABSTRACT.txt` | `df19859a1d7caa25c414105f986f26c567e2dab4b1ef6129e09426056cfac840` | 490 B — UNCHANGED |

Both PDFs 8 pages, 1462.5 x 2025 pt.

### pdffonts (full outputs in scratch `pdffonts-post-print.txt` / `pdffonts-post-web.txt`)

- Print: 23 faces; CJK 4 faces, **all TC** (`NotoSansCJKtc-Bold`,
`NotoSansCJKtc-Regular`, `NotoSerifCJKtc-Bold`, `NotoSerifCJKtc-Regular`),
**0 SC**. Rest: Newsreader variants + UnifrakturMaguntia.
- Web: 37 faces; CJK 18 faces, **all TC** (`LucernaNotoSansCJKTC-*`,
`LucernaNotoSerifCJKTC-*`), **0 SC**.
- SVGs: 0 `CJK SC` refs, 670 `CJK TC` refs.

### Text layer

- `pdftotext` plain + `-layout`: post-fix print == post-fix web
(`cmp` clean on both modes), 48,366 B plain / 102,318 B `-layout`.
- vs pre-fix (48,368 B plain / 102,319 B `-layout`): the 2-byte / 1-byte
difference is **newline placement only, from the line-break pull-down** —
verified: whitespace-stripped plain text is byte-identical (31,818 chars
both); `-layout` character multiset identical (31,818 chars both), the
only differences being the 8 pulled-down tokens now starting the next
line (e.g. lone `。` now follows `明` on the next line; `首`/`映。`,
`斯`/`？`, `18`/`」；` likewise). No character added, removed or changed.
text.md SHA unchanged confirms the source text is untouched.

### Line-break scan

- `python linebreak.py <edition>/svg` → **353 segments, 0 violations**
(post-fix; pre-fix was 8 violations). Script + method in scratch
(`linebreak.py`).

### Render diff (scratch `renderdiff.py`; system scipy is incompatible
with the venv numpy, so a scratch copy `renderdiff-noscipy.py` with a
pure-numpy 3x3 dilation was used — same numbers otherwise)

- Print, FAT post-render vs deduped slim (jpeg_passthrough + font_dedup):
per-page non-photo mean abs diff (100 dpi, photo rects masked):
p1 0.000517, p2 0.000548, p3 0.000735, p4 0.000593, p5 0.000518,
p6 0.000290, p7 0.000772, p8 0.000283. Full diff (photos included):
p1 0.002583, p2 0.000548, p3 0.001170, p4 0.000593, p5 0.001401,
p6 0.000290, p7 0.001941, p8 0.000764.
  - Non-photo exceeds the 0.0005 gate on 6 pages (p1–p5, p7), same range
  as es-zh-tw FIX2 (0.00025–0.00112 on 6 pages). Adjudicated
  **antialiasing-only**, same as es-zh-tw FIX2: dark-ink pixel ratios
  0.9999–1.0008 (ink counts essentially identical — no glyph gained or
  lost), and 100% of strong-diff pixels (>0.1) lie within 1 px of
  existing ink on every page (near-ink 1.000 on all 8 pages).
  - Visual check by eye (150-dpi renders, FAT vs slim2): P7 crop
  (worst non-photo, 0.000772) and P3 crop (0.000735) viewed in full —
  text, layout and glyphs identical, no missing/tofu/shifted glyphs;
  only the photo is slightly softer from the intended A4/150 PPI
  downscale. Crops in scratch (`check-p7-*-crop.png`, `check-p3-*-crop.png`).
- Web, FAT post-render vs flate_to_jpeg slim: non-photo **0.000000 on all
8 pages**, full worst 0.000252 (p1) — PASS, inside the 0.0005 gate;
ink counts identical on every page (ratio 1.0000, 0 strong pixels).

### Pixel proof (TC glyphs actually render)

Method (es-zh-tw FIX2): largest occurrence of each top differing char
located via PyMuPDF char bboxes in the web PDF, cropped from a 300-dpi
render, compared against SC/TC references in the same family/weight at
matched pixel size, background-relative, with shift-aligned (±2 px)
mean abs diff. Two script bugs found and fixed in scratch copies
(`pixel_proof2.py`, `pixel_proof3.py`): the original used
`get_text("dict")`, whose spans lack `chars` in this PyMuPDF
(`rawdict` needed), and rendered references at `size` pt instead of
`size × 300/72` px for the 300-dpi card (a 4.17× scale error that made
the first run's verdicts noise: 3 SC / 4 TC on margins ≤ 0.0014).
Bold detection also fixed: PyMuPDF truncates subset font names
(`LucernaNotoSerifCJKTC-Bo…`), so `"Bold" in fname` misses bold spans;
`span["flags"] & 16` is used instead.

High-discrimination chars (SC-vs-TC reference diff 0.19–0.33, from
`sweep-recount.json` 161 chars, ranked in `sc-tc-diff-rank.json`):

| char | page | family/weight | card-vs-SC | card-vs-TC | verdict |
|---|---|---|---|---|---|
| 燭 U+71ED | p3 | Sans Regular | 0.3770 | 0.3800 | SC (margin 0.0030 — noise, see note) |
| 燭 U+71ED | p8 | Serif Regular | 0.2962 | 0.2837 | TC (margin 0.0125) |
| 編 U+7DE8 | p7 | Sans Regular | 0.2258 | 0.0518 | **TC (margin 0.1740)** |
| 編 U+7DE8 | p2 | Serif Regular | 0.2773 | 0.2679 | TC (margin 0.0094) |
| 週 U+9031 | p4 | Sans Regular | 0.3381 | 0.2662 | **TC (margin 0.0719)** |
| 週 U+9031 | p1 | Serif Regular | 0.1455 | 0.0720 | **TC (margin 0.0735)** |
| 週 U+9031 | p1 | Serif Bold | 0.3052 | 0.2325 | **TC (margin 0.0727)** |
| 選 U+9078 | p2 | Sans Regular | 0.1382 | 0.0682 | **TC (margin 0.0700)** |

**7/8 TC, 5 with decisive margins 0.070–0.174.** The single SC verdict
(燭 Sans p3) is method noise, not evidence of an SC glyph: the card
matches neither reference (both diffs ~0.38, vs 0.05–0.27 for the clean
cases) and the margin is 0.003; the context crop (`zhu-context.png`)
shows the glyph rendering cleanly with no tofu. Dense 17-stroke chars
at 15 pt are the known-noisy corner of this comparison (PIL vs MuPDF
hinting); the decisive cases are the signal.
- Structural proof (decisive, independent of the pixel comparison): no SC
font data exists in either PDF — pdffonts shows only TC faces, and the
build chain subsets exclusively from the TC TTC face (`_IDX` = 3
verified at import; webpdf subsets the `Noto * CJK TC` families;
font_dedup subsets the disk TTC face matched by name table TC). A glyph
cannot render in SC form from a file that contains no SC font.
- Full results: scratch `pixel-proof-post.json`; comparison panel
`pixel-compare-3chars.png` (PDF card | SC ref | TC ref for 版/牙/空).

### P8 gate

- `tools/p8.py compare --core-dir production/2026-w51/core-pt --edition-dir production/2026-w51/2026-w51-pt-zh-tw --target pt --total 150`:
core 150 noted, edition 150 noted — status **CLEAN**, missing=[],
extra_count=0, uncertain=[], keydiff=[98] (informational only, same as
before the fix).

## What was NOT changed

- `text.md`, `ABSTRACT.txt`: byte-identical (SHAs in §Pre-fix verification
and §Post-fix verification).
- Core (`core-pt`): untouched. No other `.py` file touched besides
`svglib.py` (font + `wrap()`).
- No commit, no push, no `git add`, no `insert.py`, no `index.json` touch.
No `weekly-direct` contact. No proofreader dispatched.

## Unresolved items

1. None blocking. The dedup render diff exceeds 0.0005 on 6 pages
(non-photo 0.000517–0.000772) — adjudicated antialiasing-only with
numbers + eye checks above, same precedent as es-zh-tw FIX2.
2. Pixel-proof method note for future fix agents: the as-shipped
`pixel_proof.py` has two live bugs (see §Pixel proof) — `dict` vs
`rawdict` and the pt-vs-px scale error. Use the fixed scratch copies
(`pixel_proof3.py`) or the high-discrimination-char variant run here.
The original top-4 chars (空/第/版/牙) are near-identical between SC and
TC (reference diffs 0.02–0.18) and cannot carry the verdict; use
週/選/編-class chars (reference diff > 0.19).

## Status

- **COMPLETE 2026-12-10 19:06 UTC.** Render / slim / verify all done;
this log replaces the BLOCKED banner. The edition dir holds the fixed
sources + corrected slim PDFs; nothing is publishable by this agent —
the coordinator verifies the 4 SHAs and dispatches the proofreader.
- History: FIX4 agent (font + line-break fix, built + installed, blocked
on the old free-memory gate after ~55 min of watching: 40 samples, min
165 / max 478 / median 255 MB; lock free the whole time; no render
attempted — no deviation). Resume agent: re-verified the four pre-fix
SHAs (4/4 match), re-verified `_IDX` = 3, gated on **available**
≥ 500 MB per the parent decision (1010 MB at first check, 845 MB
pre-render), claimed + released the render lock cleanly, rendered,
slimmed, verified per §Render / §Slimming / §Post-fix verification.
- Work completed in this run: pre-fix SHA re-verification (4/4 match);
font-fix re-verification at import; render.py rc=0 + webpdf.py rc=0;
jpeg_passthrough + font_dedup (print 11,130,766 → 708,208 B);
flate_to_jpeg (web 1,426,825 → 847,898 B); post-fix SHAs recorded;
pdffonts 0 SC on both PDFs; text-layer comparison (content identical,
newline placement only); line-break scan 0 violations; render diffs
(print dedup adjudicated antialiasing-only with eye checks, web slim
PASS); pixel proof 7/8 TC; P8 CLEAN.
