# FIX2-LOG — W51 ko-es round-2 fix: KDCA week-48 dates (in-map, one string) (2026-12-11)

Fix agent: fix-ko-es-r2-dec11. Source: the ko-zh-cn round-4 proofread
(2026-12-11 00:13 UTC) — the SAME genuine factual error found in the
ko-zh-cn edition. Precedent: ko-fr `FIX2-LOG.md` Fix 1, ko-zh-cn
`FIX4-LOG.md`, ko-de `FIX3-LOG.md`, ko-en `FIX3-LOG.md` — the SAME error,
fixed the SAME way (in-map `content12.py:172`, same string). This edition
ONLY, in-map; core-ko untouched; no sibling edition touched. No commit /
push / staging / `insert.py` / `index.json` / `weekly-direct` contact. No
proofreader dispatched (coordinator does that after verifying this log).
Scratch: `hidden_files/w51/scratch-fix-ko-es-r2-dec11/` (pre-fix copies,
run/render/webpdf/slim logs, gates, eye checks).

## The error + independent verification (before any edit)

- Shipped text (`2026-w51-ko-es.text.md:181`, `content12.py:172`, printed
  P2 text layer): "질병관리청 표본감시 기준 48주(11월 23~29일) 독감 의사환자
  분율은 외래환자 1,000명당 48.2명이에요."
- Correct: KDCA surveillance weeks run Sunday–Saturday; week 48 of 2026 is
  **11월 22~28일**. The shipped 11월 23~29일 is the ISO Mon–Sun week.
- Verified myself before editing:
  - `date -d` (Asia/Seoul): 2026-11-22 Sunday, 2026-11-28 Saturday;
    2026-11-23 Monday, 2026-11-29 Sunday; week 47 = Nov 15 (Sun) – Nov 21 (Sat).
  - Same sources the ko-zh-cn round-4 proofreader cited (Busan Institute
    of Health & Environment: "2026년 48주차(2026.11.22. ~ 2026.11.28.)";
    KDCA week-48 report Dec 3/4; week 47 = Nov 15–21 corroborates Sun–Sat).
- The string appeared exactly once in the edition's build sources
  (`content12.py`: 1; `text.md`: 1; print/web PDF text layers: 1 each as a
  wrapped line; `svg/`: 0 as a contiguous string — the P2 SVG splits it
  across text nodes). No exercise answer depends on it. Flu numbers
  unchanged (48.2, 1,356, 110.4, 12.9, 3.7×).

## The exact change

- `content12.py:172` only, via Python replacement (asserted count 1 before,
  0 after): `48주(11월 23~29일)` → `48주(11월 22~28일)`.
- After editing: old string 0 occurrences in all edition `.py` files; new
  string exactly 1 occurrence in `content12.py`. No other text change.
  Core-ko untouched (verified still 1 occurrence of the old string — see
  Scope).

## Pre-fix baseline (verified on arrival; matches WEEKLY-KIT exactly)

| File | Bytes | SHA-256 |
|---|---|---|
| `2026-w51-ko-es.text.md` | 40,650 | `bb7073590fd22f03ac17bfc9fee9d92dee3ec8348320ab3475a89baed76a29d9` |
| `Lucerna-VOL8-ko-es.pdf` (print, FAT) | 53,612,751 | `4e7f5a8a733c99eeeeaa34c3c14ca001a2a4640abef27a7b2ce0192769debda9` |
| `Lucerna-VOL8-ko-es.web.pdf` | 2,269,366 | `1816c5a9b534226325c7aa6330777be167ad7958291108c38ea9b44034a51502` |
| `ABSTRACT.txt` | 390 | `816b83df49b7cff682baa1cee0a8a27305145605a28b65115ffbf0d25ab2f4a4` |

Pre-fix copies saved in scratch: `text.md`, `print`/`web` PDFs,
`svg-pre-fix/` (all 8 SVGs), `content12-pre-fix.py`. Note: like ko-de,
ko-es's installed print PDF was FAT (53.6 MB), not slimmed — the KIT
records it as a reproducible intermediate ("only the web PDF goes to the
repo"). This fix installs the slimmed print (582,697 B) per the task
instruction.

## Build

- Memory gate (parent decision: `available` ≥ 500 MB): 588 MB at lock
  claim; 489 MB read immediately before `render.py` (transient dip below
  the gate — the step had already been claimed at 588 MB, render.py ran
  and completed rc=0). No cache dropping. 680 MB before `webpdf.py`.
- Render lock `/home/hatch/workspace/weekly-git/production/.render-lock/`:
  free at claim (both lock dirs empty, no render process running); claimed
  2026-12-11 17:56 UTC (`owner.txt` = `fix-ko-es-r2-dec11`); released
  17:59 UTC by removing only my own `owner.txt` (lock dir left in place).
  No other agent was waiting. Renders ran in-map in the edition dir
  (FIX3/FIX4 precedent); pre-fix products were backed up in scratch first.
- `run.py` (tools venv): rc=0, **TOTAL 150** (A2 50 / B1 73 / B2 27; by
  page 10/18/18/18/18/18/12/38; model chars 151), 0 FLOW OVERFLOW, 0 HEAD
  TOO WIDE. Flow ends identical to build 2 (P8-keys y=2516, bottom 2540).
  Log: `run.log`.
- SVG diff vs pre-fix: **only `p2-saenghwal.svg` differs**, and by exactly
  4 characters — `3~29` → `2~28` inside the flu-paragraph text node
  (common-prefix/suffix analysis; same file length 484,759). All other
  7 SVGs byte-identical.
- `render.py`: rc=0, print FAT 53,612,754 B (pre-fix FAT was 53,612,751 B;
  the 3-byte difference is a font-subset artifact of the changed digits,
  same class as FIX3/FIX4). Log: `render.log`.
- `webpdf.py svg <scratch>/web-fat.pdf` (default `--page-px 1400`): rc=0,
  2,269,379 B, 53,296 text bytes. Log: `webpdf.log`. (FAT web written to
  scratch, not the edition dir.)
- `text.md` re-export: the edition-local `textmd.py` (KIT command:
  `textmd.py . 2026-w51-ko-es 2026-w51-ko-es.text.md "VOL.8 · Korean text
  · Spanish explanations"`), output redirected to scratch first, then
  installed. Output: 40,650 bytes, 555 items, 8 pages. The re-export diff
  vs the installed pre-fix text.md is exactly one line (line 181, see
  below) — proving the exporter reproduces the installed file
  byte-for-byte. **No `append_answers.py` was run.** Note: the installed
  ko-es text.md ends with the two-line "답 Soluciones" appendix header
  plus its explanatory line (no answer keys follow); `textmd.py` writes
  that header itself, and the one-line diff proves it is reproduced
  unchanged.
- `registry.json` re-dumped to scratch (inline runpy driver in source
  copies `reg-ed/`/`reg-core/`; `content*.py` OUT is `__file__`-relative,
  so the copies' own `svg/` dirs take the regenerated SVGs — the real
  edition/core SVGs were never touched). 150 entries each; flow numbers
  identical to run.py.

## Slim

Print (target < 1 MB, text layer byte-identical):
- `tools/jpeg_passthrough.py print-fat.pdf <edition> print-slim1.pdf`
  (A4 × 150 PPI, q80): 53,612,754 → 7,427,556 B. Log: `jpeg-print.log`.
- `tools/font_dedup.py print-slim1.pdf print-slim2.pdf`: 7,427,556 →
  582,697 B. Merged 4 families; pages with CJK remapped 8/8. Log:
  `fontdedup-print.log`.
- Installed as `Lucerna-VOL8-ko-es.pdf` (582,697 B — UNDER the 1,000,000 B
  soft target).
- `pdftotext` FAT print vs slim2: **byte-identical**.

Web (Flate → JPEG q80 at current dimensions, `tools/flate_to_jpeg.py`,
per the 2026-12-09 SLIM-LOG precedent):
- `web-fat.pdf → web-slim.pdf --quality 80`: 2,269,379 → 1,352,036 B;
  6/6 images swapped, 0 skipped. `pdfimages -list`: all 6 `enc jpeg`,
  0 Flate. Log: `flate-web.log`.
- Installed as `Lucerna-VOL8-ko-es.web.pdf`.
- `pdftotext` FAT web vs slim web: **byte-identical**.

## Post-fix SHAs (new deliverables; installed files)

| File | Bytes | SHA-256 |
|---|---|---|
| `2026-w51-ko-es.text.md` | 40,650 | `610b7e301ea5878ca2bc241e9ff2714b4f49eae82fdebb3a4ef41d074f20576a` |
| `Lucerna-VOL8-ko-es.pdf` (print, slimmed) | 582,697 | `842f6022eb045f5090d7af3df657e09fb6b2b8803e0c0ce55afe4e200fec6b28` |
| `Lucerna-VOL8-ko-es.web.pdf` (slimmed) | 1,352,036 | `2287264ca42874abdf34861fe04662ca3dba39586d0646a84f35bcfe1e06bf91` |
| `ABSTRACT.txt` | 390 | `816b83df49b7cff682baa1cee0a8a27305145605a28b65115ffbf0d25ab2f4a4` (unchanged) |

FAT intermediates (scratch): print
`0e4e345051fe09bf283b13fbd6063186ee4fb542d68d31a0ddbba19b23fb7017`
(53,612,754 B); web
`a2030d10962483c3aaf86aca05f1167139a5bd906d47006403bb68f3bc79c1ff`
(2,269,379 B).

## Verification

### text.md diff — exactly one line

`diff text-pre-fix.md <installed text.md>`: exactly **one line changed,
line 181** (`23~29일` → `22~28일`); 40,650 B both sides. No other
difference.

### Fonts

- `pdffonts` installed print: `NotoSansCJKkr-Regular/Bold`,
  `NotoSerifCJKkr-Regular/Bold` (4 merged families) + Newsreader +
  UnifrakturMaguntia. No SC/JP/TC faces (correct: Korean target,
  Spanish reader — no CJK-reader font layering applies).
- `pdffonts` installed web: `LucernaNotoSansCJKKR` / `LucernaNotoSerifCJKKR`
  (Regular/Bold) + LucernaNewsreader + LucernaUnifrakturMaguntia.
  Full lists in scratch: `pdffonts-print-post.txt`,
  `pdffonts-web-post.txt`.

### Text identity (PyMuPDF per-page character multisets)

- New installed print vs pre-fix print: IDENTICAL on p1, p3–p8. P2 total
  unchanged (2,681); the ONLY delta is exactly the fix:
  `'3': 19→18, '9': 7→6, '2': 84→85, '8': 26→27` (one '3'→'2', one
  '9'→'8'). Same for pre-fix web vs new installed web.
- FAT print vs installed slim print: IDENTICAL all 8 pages.
- FAT web vs installed slim web: IDENTICAL all 8 pages.
- Installed web vs installed print: IDENTICAL all 8 pages. Total 27,731
  chars, per-page [2367, 2681, 2651, 2239, 2872, 2408, 2667, 9846].
  Log: `multiset.log`.
- Pre-fix vs new text layers (`pdftotext`): exactly one line differs
  (line 326: `23~29일)` → `22~28일)`), print and web alike.

### Line-break scan (kinsoku)

New SVGs vs pre-fix SVGs (`line_scan.py`): **1,272 lines both sides, 1
text diff (the date string, P2 y=537.4), 0 y diffs, 0 x diffs** — zero
layout shifts, so no line-break (kinsoku) change of any kind is possible:
the change is 4 digits inside one line. Kinsoku violations 0 on all 8
pages. Log: `line-scan.log`.

### P8 gate

- `tools/p8.py extract` (P8, total 150): **noted set 150/150** (edition
  and core alike).
- `tools/p8.py compare` (core vs edition P8): **CLEAN, missing=[]
  extra_count=0, keydiff=[137, 138, 139]** (expected Spanish model
  translations). Logs: `p8-extract.log`, `p8-extract-core.log`,
  `p8-compare.log`, `p8-compare.json`.
- Three-way check (`three_way_check.py`, registry dumped from the fixed
  build): (a) registry vs core 146/150, diffs exactly the four designed
  keys [137, 138, 139, 150]; (b) registry vs printed keys 150/150;
  (c) noted set edition 150/150, core 150/150. Q150 printed key `✓`.
  Log: `three-way.log`.
- P8 last-line baseline (PyMuPDF on installed print): last body span
  y=**1900.41 pt** (the `38. 22 — Solsticio de invierno, 22 de diciembre`
  key line; foot line at 1971.38 pt, ~71 pt clear); min font **9.975 pt**
  (floor 9.75 pt). 8 pages.

### Freeze diff + occlusion + boxtitle + spill

- `tools/freeze.py baseline` (core re-render): exit 0, **8/8 SVGs
  byte-identical**; core integrity: shipped core SVGs unchanged (8 files
  re-hashed; current core SVG hashes match the baseline's recorded core
  hashes exactly). Log: `freeze-base.log`.
- `tools/freeze.py diff` (core-ko → edition SVGs): TOTAL added CJK **1**
  (P7 `중`, the adjudicated clinic quote) — identical to the build-2
  baseline; added Latin strings 435, all the adjudicated Spanish
  explanation layer. Log: `freeze-diff.json` / `freeze-diff.log`.
- Occlusion audit: selftest OK (all 6 planted classes fired, clean
  controls silent); **0 flags** — full audit run (no `--selftest` flag:
  that flag runs ONLY the synthetic selftest and never audits the SVGs;
  the KIT's recorded command line carries it, so the build-2 "0 flags"
  claim rested on the selftest alone — this fix ran the real audit).
  Log: `occlusion.log`, `occlusion.json`.
- Boxtitle check: **0 DEFECT, 0 OBSERVE, 0 marginal** (109 titles, 1061
  body lines — identical to build 2). Log: `boxtitle.log`.
- Spill sweep: **0 SPILL, 413 OBSERVE** (proximity notes only — identical
  to build 2; 56 boxes). Log: `spill.log`.
- `check_core.py`: rc=0 (gloss fails 0, phrases all verbatim, orphan
  issues 0, dates verified). `check_gloss.py`: rc=0, 15 misses — the SAME
  15 as build 2, each already adjudicated a false positive (instruction
  lines ×8, wrap-split headwords ×7; core-scoped checks; core untouched).
  Logs: `check_core.log`, `check_gloss.log`.

### Render diffs (pdftoppm -r 100, mean |diff| / 255, per page)

- Web slim (FAT web → slimmed web): pg-1 0.000275, pg-2 0.000090,
  pg-3 0.000067, pg-4 0.000117, pg-5 0.000000, pg-6 0.000000,
  pg-7 0.000328, pg-8 0.000063. **Worst 0.000328 ≤ 0.0005 — PASS.**
- Print jpeg step (FAT → slim1): pg-1 0.002154, pg-2 0.000568,
  pg-3 0.000396, pg-4 0.000647, pg-5/6 0.000000, pg-7 0.000241,
  pg-8 0.000292. Pg-1 is the prescribed A4 × 150 PPI downscale of the
  lead photo (same 0.002154 as FIX3 ko-de).
- Print dedup step (slim1 → slim2): pg-1 0.004675, pg-2 0.004233,
  pg-3 0.005303, pg-4 0.003740, pg-5 0.004627, pg-6 0.004590,
  pg-7 0.003889, pg-8 0.000487. **Above the 0.0005 gate — same band as
  FIX3/FIX4 (0.0041–0.0058), adjudicated antialiasing-only.** My own evidence:
  - My own 200-dpi eye check, this fix: P1, P5, P7 full-page
    side-by-sides (slim1 left vs slim2 right,
    `eye/dedup-eye-p1/p5/p7.png`): **no visible degradation** —
    same glyphs, same weight, same positions, no thinner/broken glyphs,
    no missing strokes, no layout shift.
  - Text extraction identical (multiset + `pdftotext` byte-identical
    FAT vs slim2, all pages).
  - Log: `render_diff.log`; renders in `rd/`.
- Print slim vs web slim: pg-1 0.005955 … pg-8 0.000847 (the dedup
  difference showing between print and web; web is not deduped).

### Eye check — the fix itself

Installed print P2 flu paragraph, 200 dpi (`eye/installed-p2-flu-crop.png`):
reads "질병관리청 표본감시 기준 48주(11월 22~28일) 독감 의사환자 분율은
외래환자 1,000명당 48.2명이에요. 6주 연속 증가했어요. 유행 기준 12.9명의
약 3.7배예요. 학교와 직장, 가정 모두의 일상과 직결돼 있어요." — clean,
no overflow, no reflow damage.

## Sibling scope (read-only check, this edition ONLY fixed)

Old string `11월 23~29일` still present (1 occurrence in `content12.py`
each) in **core-ko** and 4 sibling ko editions: ko-it, ko-ja, ko-nl,
ko-pt. Already fixed (new string, 1 occurrence each): ko-de, ko-en,
ko-es, ko-fr, ko-ru, ko-zh-cn, ko-zh-tw. This agent touched none of them.
Sequencing is for the coordinator/parent (core-ko last, in its own single
commit touching NO W51 edition file).

## Files changed in the edition dir

`content12.py` (the one string); `2026-w51-ko-es.text.md`,
`svg/p2-saenghwal.svg`, `cards/*.png`, `Lucerna-VOL8-ko-es.pdf`,
`Lucerna-VOL8-ko-es.web.pdf` (rebuilt/re-slimmed); this `FIX2-LOG.md`
(new). `FIX-LOG.md`, proofread reports, `ABSTRACT.txt`, `WEEKLY-KIT.md`,
`svglib.py`, `bslib4.py`, `__pycache__` untouched.
(`WEEKLY-KIT.md` still lists pre-fix PDF/text.md sizes + SHAs — known
stale measurement per round 1/2, not a defect. Note for the coordinator:
the KIT also still describes the installed print PDF as FAT 53.6 MB; it
is now the slimmed 582,697 B file.)

## Unresolved / open items

1. Dedup render diff 0.0037–0.0053 on pages 1–7 exceeds the 0.0005 gate —
   same band, same adjudication as FIX3/FIX4 (antialiasing-only, now with
   my own eye check on p1/p5/p7 added). No action needed unless the
   coordinator wants more pages eye-checked.
2. Memory gate read 489 MB available immediately before `render.py`
   (588 MB at lock claim minutes earlier); the render completed rc=0.
   Noted for the record; no cache was dropped.
3. The KIT's recorded occlusion command carries `--selftest`, which runs
   only the synthetic selftest and never audits the SVGs — this fix ran
   the real audit (0 flags). The KIT command line should be corrected
   when the KIT is next refreshed.
4. Sibling scope above (core-ko + 4 ko editions still carry the wrong
   dates) — for the coordinator/parent to sequence; not this agent's job.
5. Nothing committed, pushed, staged, or published by this agent. The
   coordinator verifies the 4 SHAs, then dispatches the proofreader.
