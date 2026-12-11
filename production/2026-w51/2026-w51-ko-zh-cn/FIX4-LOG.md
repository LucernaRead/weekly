# FIX4-LOG — W51 ko-zh-cn round-4 fix: KDCA week-48 dates (in-map, one string) (2026-12-10/11)

Fix agent: fix-ko-zh-cn-r4-dec10. Source: `proofread-round4.md` (verdict NOT
FINAL — 1 issue, factual). Precedent: ko-fr `FIX2-LOG.md` Fix 1 — the SAME
error, fixed the SAME way (in-map `content12.py:172`, same string). This
edition ONLY, in-map; core-ko untouched; no sibling edition touched. No
commit / push / staging / `insert.py` / `index.json` / `weekly-direct`
contact. No proofreader dispatched (coordinator does that after verifying
this log). Scratch:
`hidden_files/w51/scratch-fix-ko-zh-cn-r4-dec10/` (pre-fix copies, run/render/
webpdf/slim logs, gates, eye checks).

## The error + independent verification (before any edit)

- Shipped text (`2026-w51-ko-zh-cn.text.md:181`, `content12.py:172`, printed
  P2 text layer): "질병관리청 표본감시 기준 48주(11월 23~29일) 독감 의사환자
  분율은 외래환자 1,000명당 48.2명이에요."
- Correct: KDCA surveillance weeks run Sunday–Saturday; week 48 of 2026 is
  **11월 22~28일**. The shipped 11월 23~29일 is the ISO Mon–Sun week.
- Verified myself before editing:
  - `date -d` (Asia/Seoul): 2026-11-22 Sunday, 2026-11-28 Saturday;
    2026-11-23 Monday, 2026-11-29 Sunday.
  - External: Busan Metropolitan City Institute of Health & Environment
    (busan.go.kr/ihe): "2026년 48주차(2026.11.22. ~ 2026.11.28.)"; KDCA
    influenza weekly report week 48 published 2026-12-04 (kdca.go.kr),
    week 47 = Nov 15–21 (Sun–Sat) corroborates the Sun–Sat convention;
    KDCA 48th-week sentinel surveillance newsletter 2026-12-03
    (dportal.kdca.go.kr). Same sources the round-4 proofreader cited.
- The string appeared exactly once in the edition's build sources
  (`content12.py`: 1; `text.md`: 1; print/web PDF text layers: 1 each;
  `svg/`: 0 as a contiguous string — the P2 SVG splits it across text
  nodes, see below). No exercise answer depends on it. Flu numbers
  unchanged (48.2, 1,356, 110.4, 12.9, 3.7×).

## The exact change

- `content12.py:172` only, via Python replacement (asserted count 1 before,
  0 after): `48주(11월 23~29일)` → `48주(11월 22~28일)`.
- After editing: old string 0 occurrences in all `.py`, `text.md`, both PDF
  text layers; new string exactly 1 occurrence in each. No other text
  change. Core-ko untouched (verified still 1 occurrence — see Scope).

## Pre-fix baseline (verified on arrival; matches proofread-round4.md exactly)

| File | Bytes | SHA-256 |
|---|---|---|
| `2026-w51-ko-zh-cn.text.md` | 39,859 | `3d65551010eeb50023a1b309199c05da96d749703f4d09d952503fdbb4239a73` |
| `Lucerna-VOL8.pdf` (print, slimmed) | 843,322 | `c034db6cda30dcac4be086f7974afa66e8284b0b8136699944c403d73aed6d77` |
| `Lucerna-VOL8-web.pdf` (slimmed) | 1,713,524 | `3d9fa616e1460f372b572b4ff68794c4caa610fac9f3ffe6a311da4b09990b25` |
| `ABSTRACT.txt` | 422 | `79900d17efca58b0603d502de1957e49d00ff613cebda4b33a9233fb767e718c` |

Pre-fix copies saved in scratch: `text-pre-fix.md`, `print-pre-fix.pdf`,
`web-pre-fix.pdf`, `svg-pre-fix/` (all 8 SVGs), `registry.json` (re-dumped
post-fix; no pre-fix registry existed in the edition dir).

## Build

- Memory gate (parent decision: `available` ≥ 500 MB): 505 MB at first
  check, 665 MB at lock claim, 537–569 MB through `run.py`, 778 MB before
  `render.py`, 770 MB before `webpdf.py`. It dipped to 322–465 MB in the
  gaps between steps (other agents' work); no build step ran while below
  the gate — I waited for recovery before each heavy step. No cache
  dropping.
- Render lock `/home/hatch/workspace/weekly-git/production/.render-lock/`:
  free at claim; claimed 2026-12-11 00:20 UTC (`owner.txt` =
  `fix-ko-zh-cn-r4-dec10 2026-12-10T23:20:00Z` — the label I wrote was
  one hour behind actual UTC, cosmetic only); released 00:32 UTC
  by removing only my own `owner.txt` (lock dir left in place). No fr
  agent was waiting. Renders ran in-map in the edition dir (FIX3
  precedent for this edition); pre-fix products were backed up in scratch
  first.
- `run.py` (tools venv): rc=0, **TOTAL 150** (A2 50 / B1 73 / B2 27; by
  page 10/18/18/18/18/18/12/38; model chars 151), 0 FLOW OVERFLOW, 0 HEAD
  TOO WIDE. Log: `run.log`.
- SVG diff vs pre-fix: **only `p2-saenghwal.svg` differs**, and by exactly
  4 characters — `23~29` → `22~28` inside the flu-paragraph text node
  (common-prefix/suffix analysis over the whole 491,828-char file; image
  base64 blobs byte-identical). All other 7 SVGs byte-identical.
- `render.py`: rc=0, print FAT 55,126,243 B (FIX3 FAT was 55,126,245 B;
  the 2-byte difference is a font-subset artifact of the changed digits,
  not a content change — see multiset check). Log: `render.log`.
- `webpdf.py svg <scratch>/web-fat.pdf` (default `--page-px 1400`): rc=0,
  2,630,868 B, 51,149 text bytes; SC subsets built alongside KR. Log:
  `webpdf.log`. (FAT web written to scratch, not the edition dir, per the
  "tmp web PDFs only in scratch" rule.)
- `text.md` re-export: `textmd.py <edition> 2026-w51-ko-zh-cn
  <scratch>/text-new-noapp.md "<title from line 1>"`, then installed.
  **Note — no Answers appendix in this edition:** the installed pre-fix
  text.md contains 0 "Answers" / 0 "第1面" lines (1,129 lines, ends with
  the 「每题附一句中文简析」 line); the fanout exported textmd.py only.
  I initially ran `append_answers.py` (ko-fr precedent, label "第{}面")
  and it produced a 42,160 B file with an appendix the installed file
  never had — that file was DISCARDED, not installed. The installed
  text.md is the textmd.py-only export, byte-identical to pre-fix except
  line 181 (see diff below).
- `registry.json` re-dumped to scratch (inline runpy driver; the
  edition-local `dump_reg.py` hardcodes the deleted fanout scratch path,
  so it was not run as-is). 150 entries.

## Slim

Print (target < 1 MB, text layer byte-identical):
- `tools/jpeg_passthrough.py print-fat.pdf <edition> print-slim1.pdf`
  (A4 × 150 PPI, q80): 55,126,243 → 8,941,045 B. Log: `jpeg-print.log`.
- `tools/font_dedup.py print-slim1.pdf print-slim2.pdf`: 8,941,045 →
  843,319 B. Merged 7 families; pages with CJK remapped 8/8. Log:
  `fontdedup-print.log`.
- Installed as `Lucerna-VOL8.pdf`.
- `pdftotext` FAT print vs slim2: **byte-identical**.

Web (Flate → JPEG q80 at current dimensions, `tools/flate_to_jpeg.py`,
per the 2026-12-09 SLIM-LOG precedent):
- `web-fat.pdf → web-slim.pdf --quality 80`: 2,630,868 → 1,713,525 B;
  6/6 images swapped, 0 skipped. `pdfimages -list`: all 6 `enc jpeg`,
  0 Flate. Log: `flate-web.log`.
- Installed as `Lucerna-VOL8-web.pdf`.
- `pdftotext` FAT web vs slim web: **byte-identical**.

## Post-fix SHAs (new deliverables; installed files)

| File | Bytes | SHA-256 |
|---|---|---|
| `2026-w51-ko-zh-cn.text.md` | 39,859 | `da1124ea51d8a50765cde264875e9ba8a3e4a9b59e37a871e11239667d4c3e9e` |
| `Lucerna-VOL8.pdf` (print, slimmed) | 843,319 | `920e2e7da66dfcd529079474b4fb3388127fb3872e04667b4c9c9733006d10e8` |
| `Lucerna-VOL8-web.pdf` (slimmed) | 1,713,525 | `564f3ae90339b155fc08469751c9f91acb5d120ffdbf7e916c6ee295ec5fb2d9` |
| `ABSTRACT.txt` | 422 | `79900d17efca58b0603d502de1957e49d00ff613cebda4b33a9233fb767e718c` (unchanged) |

FAT intermediates (scratch): print
`04a55b6fa1e724929d8c6d267a54d5eb3c8efb9d18bfbc217185cdadb4bbd1eb`
(55,126,243 B); web
`cfa342d205875b1266321ec9bdc061709fda46f15d507e8270dcb79ad920a208`
(2,630,868 B).

## Verification

### text.md diff — exactly one string

`diff text-pre-fix.md <installed text.md>`: exactly **one line changed,
line 181** (`23~29일` → `22~28일`); 39,859 B both sides. No other
difference. (The discarded appendix-bearing export is documented above
and is NOT installed.)

### Fonts — Method A survives the re-render (STILL SC+KR, 0 JP/TC)

- `pdffonts` installed print: `NotoSansCJKsc-Regular/Bold`,
  `NotoSerifCJKsc-Regular`, `NotoSansCJKkr-Regular/Bold`,
  `NotoSerifCJKkr-Regular/Bold` (+ Newsreader, UnifrakturMaguntia).
  No `NotoSerifCJKsc-Bold` (0 bold serif Han, as before). Full lists in
  scratch: `pdffonts-print-post.txt`, `pdffonts-web-post.txt`.
- `pdffonts` installed web: `LucernaNotoSansCJKSC` ×16,
  `LucernaNotoSerifCJKSC` ×1, `LucernaNotoSansCJKKR` ×16,
  `LucernaNotoSerifCJKKR` ×15 — counts identical to FIX3. 0 JP / 0 TC
  faces on either PDF. (Two apparent JP hits on print are the known
  random-subset-prefix false positives on Newsreader, `DJPEIQ+` /
  `VGRMJP+` — same as round 4 noted; no CJK JP/TC face exists.)
- Span-font census on the FAT print (`span_census.py`, PyMuPDF):
  **all 2,439 Han chars in SC spans, 0 in KR spans** — identical to
  FIX3. KR faces carry only Hangul/punctuation. Log: `span-census.log`.

### Text identity (PyMuPDF per-page character multisets)

- New installed print vs pre-fix print: IDENTICAL on p1, p3–p8. P2 total
  unchanged (2,032); the ONLY delta is exactly the fix:
  `'9': 8→7, '8': 27→28, '3': 19→18, '2': 92→93` (one '3'→'2', one
  '9'→'8'). Log: `multiset.log`.
- FAT print vs installed slim print: IDENTICAL all 8 pages.
- Installed web vs installed print: IDENTICAL all 8 pages. Total 19,040
  chars, per-page [2030, 2032, 2105, 1785, 2194, 1935, 1911, 5048] —
  same counts as the published baseline.

### Line-break scan

New SVGs vs pre-fix SVGs (`line_scan.py`): **1,202 lines both sides, 1
text diff (the date string), 0 y diffs, 0 x diffs** — zero layout shifts.
Log: `line-scan.log` / `line-scan.json`.

### P8 gate

- `tools/p8.py extract` (P8, total 150): **noted set 150/150**.
- `tools/p8.py compare` (core vs edition P8): **CLEAN, missing=[]
  extra_count=0, keydiff=[]**. Logs: `p8-extract.log`,
  `p8-compare.log`, `p8-compare.json`.
- Three-way check (`three_way_check.py`, registry dumped from the fixed
  build): (a) registry vs core 150/150, diff=[]; (b) registry vs printed
  keys 150/150; (c) noted set edition 150/150, core 150/150. Q150
  printed key `✓`. Log: `three-way.log`.
- P8 last-line baseline (PyMuPDF on installed print): last body span
  y=**1889.04 pt** (footer hline 1935 pt, ~46 pt clear); min answer
  font **9.975 pt** (floor 9.75 pt). 8 pages.

### Freeze diff + occlusion + boxtitle + spill

- `tools/freeze.py diff` (core-ko → edition SVGs): TOTAL added CJK **1**
  — exactly the deliberate one-character divergence from the round-3
  reference (P6 「延期、暂缓」 vs core 「猝期、暂缓」, {延: 1}); all other
  pages added CJK 0, added Latin 0. Logs: `freeze-diff.json` /
  `freeze-diff.log`.
- Occlusion audit: selftest OK (all 6 planted classes fired, clean
  controls silent); **0 flags**. Log: `occlusion.log`.
- Boxtitle check: **0 DEFECT, 0 OBSERVE, 0 marginal** (111 titles, 1181
  body lines). Log: `boxtitle.log`.
- Spill sweep: **0 SPILL, 441 OBSERVE** (proximity notes only). Log:
  `spill.log`.
- `check_core.py`: rc=0. `check_gloss.py`: 16 misses — the SAME 16 as
  rounds 3/4, each already adjudicated a false positive. Logs:
  `check_core.log`, `check_gloss.log`.

### Render diffs (pdftoppm -r 100, mean |diff| / 255, per page)

- Web slim (FAT web → slimmed web): pg-1 0.000275, pg-2 0.000090,
  pg-3 0.000067, pg-4 0.000117, pg-5 0.000000, pg-6 0.000000,
  pg-7 0.000328, pg-8 0.000063. **Worst 0.000328 ≤ 0.0005 — PASS.**
- Print jpeg step (FAT → slim1): pg-1 0.002154, pg-2 0.000568,
  pg-3 0.000396, pg-4 0.000647, pg-5/6 0.000000, pg-7 0.000241,
  pg-8 0.000292. Pg-1 is the prescribed A4 × 150 PPI downscale of the
  lead photo (same numbers as FIX3/R4).
- Print dedup step (slim1 → slim2): pg-1 0.004918, pg-2 0.004848,
  pg-3 0.005782, pg-4 0.004089, pg-5 0.005145, pg-6 0.005085,
  pg-7 0.004585, pg-8 0.000737. **Above the 0.0005 gate — reproduced to
  6 decimal places the exact numbers round 4 reproduced.** Adjudication,
  with my own evidence (not asserted):
  - My own 200-dpi eye check, this fix: P2 dense-text crop
    (slim1 top vs slim2 bottom, `eye/dedup-eye-p2-crop.png`) and P3
    full page, the worst-diff page (slim1 left vs slim2 right,
    `eye/dedup-eye-p3.png`): **no visible degradation** — same glyphs,
    same weight, same positions, no thinner/broken glyphs, no missing
    strokes, no layout shift. This matches the round-4 proofreader's
    independent eye check on p1/p5/p7, which adjudicated the same
    numbers antialiasing-only.
  - Text extraction identical (multiset + `pdftotext` byte-identical
    FAT vs slim2, all pages).
  - Log: `render_diff.log`; renders in `rd-jpeg/`, `rd-dedup/`,
    `rd-web/`.

### Eye check — the fix itself

Installed print P2 flu paragraph, 200 dpi (`eye/installed-p2-flu.png`):
reads "질병관리청 표본감시 기준 48주(11월 22~28일) 독감 의사환자 분율은
외래환자 1,000명당 48.2명이에요." — clean, no overflow, no reflow damage.
SC glyphs visible in the 译注 box (蔓延、扩散、疑似患者、标准）.

## Sibling scope (read-only check, this edition ONLY fixed)

Old string `11월 23~29일` still present (1 occurrence in `content12.py`
each) in **core-ko** and all 8 sibling ko editions: ko-de, ko-en, ko-es,
ko-it, ko-ja, ko-nl, ko-pt, ko-zh-tw. ko-fr already fixed (0; precedent).
This agent touched none of them. Sequencing is for the coordinator/parent.

## Files changed in the edition dir

`content12.py` (the one string); `2026-w51-ko-zh-cn.text.md`,
`svg/p2-saenghwal.svg`, `cards/*.png`, `Lucerna-VOL8.pdf`,
`Lucerna-VOL8-web.pdf` (rebuilt); this `FIX4-LOG.md` (new).
`FIX-LOG.md`, `FIX2-LOG.md`, `FIX3-LOG.md`, proofread reports,
`ABSTRACT.txt`, `WEEKLY-KIT.md`, `svglib.py`, `__pycache__` untouched.
(`WEEKLY-KIT.md` still lists pre-fix PDF/text.md sizes + SHAs — known
stale measurement per round 3/4, not a defect.)

## Unresolved / open items

1. Dedup render diff 0.0041–0.0058 on pages 1–7 exceeds the 0.0005 gate —
   same numbers, same adjudication as FIX3/R4 (antialiasing-only, now
   with my own eye check on p2/p3 added to the round-4 independent eye
   check). No action needed unless the coordinator wants more pages
   eye-checked.
2. Sibling scope above (core-ko + 8 ko editions still carry the wrong
   dates) — for the coordinator/parent to sequence; not this agent's job.
3. Nothing committed, pushed, staged, or published by this agent. The
   coordinator verifies the 4 SHAs and font evidence, then dispatches the
   proofreader.
