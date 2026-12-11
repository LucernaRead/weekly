# FIX3-LOG — W51 ko-de round-4 fix: KDCA week-48 dates (in-map, one string) (2026-12-11)

Fix agent: fix-ko-de-r4-dec11. Source: the ko-zh-cn round-4 proofread
(2026-12-11 00:13 UTC) — the SAME genuine factual error found in the
ko-zh-cn edition. Precedent: ko-fr `FIX2-LOG.md` Fix 1 and ko-zh-cn
`FIX4-LOG.md` — the SAME error, fixed the SAME way (in-map
`content12.py:172`, same string). This edition ONLY, in-map; core-ko
untouched; no sibling edition touched. No commit / push / staging /
`insert.py` / `index.json` / `weekly-direct` contact. No proofreader
dispatched (coordinator does that after verifying this log). Scratch:
`hidden_files/w51/scratch-fix-ko-de-r4-dec11/` (pre-fix copies, run/render/
webpdf/slim logs, gates, eye checks).

## The error + independent verification (before any edit)

- Shipped text (`2026-w51-ko-de.text.md:197`, `content12.py:172`, printed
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

## Pre-fix baseline (verified on arrival; matches FIX2-LOG exactly)

| File | Bytes | SHA-256 |
|---|---|---|
| `2026-w51-ko-de.text.md` | 55,093 | `4147513dfdb45dbbbed6dc4609a1bade0248a00c70c81d6cf69e49e31a84b133` |
| `Lucerna-VOL8.pdf` (print, FAT) | 54,000,066 | `6679311df72374dc2ce4caf0ba8dcbdbc6e0f6cbca838be12490cbe91097723d` |
| `Lucerna-VOL8-web.pdf` | 2,260,918 | `0bf621f968be37937fa51c81f9831dc989a1fd33a3913d8371c4d383cc02860c` |
| `ABSTRACT.txt` | 500 | `20f2ad6a78956bb18158dfa23cc2b431bde9fc34a4895698f6882cc810f1bb27` |

Pre-fix copies saved in scratch: `text.md`, `print`/`web` PDFs,
`svg-pre-fix/` (all 8 SVGs), `content12-pre-fix.py`. Note: unlike ko-zh-cn,
ko-de's installed print PDF was FAT (54 MB), not slimmed — the KIT records
it as a reproducible intermediate ("only the web PDF goes to the repo").
This fix installs the slimmed print (585,111 B) per the task instruction.

## Build

- Memory gate (parent decision: `available` ≥ 500 MB): 903 MB before
  `run.py`, 786 MB before `render.py`, 1,654 MB before `webpdf.py`,
  1,526–1,560 MB through the slim steps. No cache dropping.
- Render lock `/home/hatch/workspace/weekly-git/production/.render-lock/`:
  free at claim (both lock dirs empty, no render process running); claimed
  2026-12-11 09:55 EST (`owner.txt` = `fix-ko-de-r4-dec11
  2026-12-11T09:55:00Z` — label in EST, cosmetic only); released 10:08 EST
  by removing only my own `owner.txt` (lock dir left in place). No other
  agent was waiting. Renders ran in-map in the edition dir (FIX4 precedent);
  pre-fix products were backed up in scratch first.
- `run.py` (tools venv): rc=0, **TOTAL 150** (A2 50 / B1 73 / B2 27; by
  page 10/18/18/18/18/18/12/38; model chars 151), 0 FLOW OVERFLOW, 0 HEAD
  TOO WIDE. Flow ends identical to build 4 (P8-keys 2351, P7 col3
  1718.32, teaser 2460.32). Log: `run.log`.
- SVG diff vs pre-fix: **only `p2-saenghwal.svg` differs**, and by exactly
  4 characters — `3~29` → `2~28` inside the flu-paragraph text node
  (common-prefix/suffix analysis; same file length 482,295). All other
  7 SVGs byte-identical.
- `render.py`: rc=0, print FAT 54,000,068 B (pre-fix FAT was 54,000,066 B;
  the 2-byte difference is a font-subset artifact of the changed digits,
  same as FIX4). Log: `render.log`.
- `webpdf.py svg <scratch>/web-fat.pdf` (default `--page-px 1400`): rc=0,
  2,260,919 B, 51,931 text bytes. Log: `webpdf.log`. (FAT web written to
  scratch, not the edition dir.)
- `text.md` re-export: the ko-de fan-out stub `export_text_fanout.py`
  (FIX2-fixed version, incl. the `match_set head=` fix). The original
  scratch dir was cleaned after Dec 8, so I used the preserved copy at
  `goals/.../hidden_files/w51/preserved-cleanup-2026-12-08-evening/
  scratch-fanout-ko-de-dec08/export_text_fanout.py`, copied to my scratch
  with ONLY its output destination redirected to `scratch/text-new.md`.
  Output: 55,093 bytes, 150 exercises; registry keydiff vs core
  `[137, 138, 139, 150]` as designed. The re-export diff vs the installed
  pre-fix text.md is exactly one line (line 197, see below) — proving the
  stub reproduces the installed file byte-for-byte. The file was then
  installed. **No `append_answers.py` was run** — the stub writes the
  Answers appendix itself from the registry (the installed ko-de text.md
  HAS an Answers appendix, unlike the CJK editions' textmd.py exports).
- `registry.json` re-dumped to scratch (inline runpy driver; the
  edition-local `dump_reg.py` hardcodes the deleted fanout scratch path,
  so it was not run as-is). 150 entries; flow numbers identical to run.py.

## Slim

Print (target < 1 MB, text layer byte-identical):
- `tools/jpeg_passthrough.py print-fat.pdf <edition> print-slim1.pdf`
  (A4 × 150 PPI, q80): 54,000,068 → 7,814,870 B. Log: `jpeg-print.log`.
- `tools/font_dedup.py print-slim1.pdf print-slim2.pdf`: 7,814,870 →
  585,111 B. Merged 4 families; pages with CJK remapped 8/8. Log:
  `fontdedup-print.log`.
- Installed as `Lucerna-VOL8.pdf` (585,111 B — UNDER the 1,000,000 B soft
  target).
- `pdftotext` FAT print vs slim2: **byte-identical**.

Web (Flate → JPEG q80 at current dimensions, `tools/flate_to_jpeg.py`,
per the 2026-12-09 SLIM-LOG precedent):
- `web-fat.pdf → web-slim.pdf --quality 80`: 2,260,919 → 1,343,576 B;
  6/6 images swapped, 0 skipped. `pdfimages -list`: all 6 `enc jpeg`,
  0 Flate. Log: `flate-web.log`.
- Installed as `Lucerna-VOL8-web.pdf`.
- `pdftotext` FAT web vs slim web: **byte-identical**.

## Post-fix SHAs (new deliverables; installed files)

| File | Bytes | SHA-256 |
|---|---|---|
| `2026-w51-ko-de.text.md` | 55,093 | `73a4bbfa68eb812700a02b6dc5f369d04886b4dc5f204628337b143a6a13d1b1` |
| `Lucerna-VOL8.pdf` (print, slimmed) | 585,111 | `bb2e992702291311c648ec9ab6c13c65abcc706554637db4ff86a2382cc71a5f` |
| `Lucerna-VOL8-web.pdf` (slimmed) | 1,343,576 | `bf8facbe5dc340d0d64d25b2ca6c3043d14abc9bbf459dba878ff3486c571c8f` |
| `ABSTRACT.txt` | 500 | `20f2ad6a78956bb18158dfa23cc2b431bde9fc34a4895698f6882cc810f1bb27` (unchanged) |

FAT intermediates (scratch): print
`6bf78d0801df5a948497223da8669bfa4af02ad598a45700e05a9c72f0ee345d`
(54,000,068 B); web
`5889fe349466a1d08de4d345ef0c7ce606e3c2d02ad0f7c63710b768a95cbde5`
(2,260,919 B).

## Verification

### text.md diff — exactly one line

`diff text-pre-fix.md <installed text.md>`: exactly **one line changed,
line 197** (`23~29일` → `22~28일`); 55,093 B both sides. No other
difference.

### Fonts

- `pdffonts` installed print: `NotoSansCJKkr-Regular/Bold`,
  `NotoSerifCJKkr-Regular/Bold` (4 merged families) + Newsreader +
  UnifrakturMaguntia. No SC/JP/TC faces (correct: Korean target,
  German reader — no CJK-reader font layering applies).
- `pdffonts` installed web: `LucernaNotoSansCJKKR` / `LucernaNotoSerifCJKKR`
  (Regular/Bold) + LucernaNewsreader + LucernaUnifrakturMaguntia.
  Full lists in scratch: `pdffonts-print-post.txt`,
  `pdffonts-web-post.txt`.

### Text identity (PyMuPDF per-page character multisets)

- New installed print vs pre-fix print: IDENTICAL on p1, p3–p8. P2 total
  unchanged (2,662); the ONLY delta is exactly the fix:
  `'3': 19→18, '9': 7→6, '2': 84→85, '8': 26→27` (one '3'→'2', one
  '9'→'8'). Same for pre-fix web vs new installed web.
- FAT print vs installed slim print: IDENTICAL all 8 pages.
- FAT web vs installed slim web: IDENTICAL all 8 pages.
- Installed web vs installed print: IDENTICAL all 8 pages. Total 25,714
  chars, per-page [2545, 2662, 2652, 2260, 2785, 2353, 2671, 9086].
  Log: `multiset.log`.
- Pre-fix vs new text layers (`pdftotext`): exactly one line differs
  (line 410: `23~29일)` → `22~28일)`).

### Line-break scan (kinsoku)

New SVGs vs pre-fix SVGs (`line_scan.py`): **1,208 lines both sides, 1
text diff (the date string, P2 y=537.4), 0 y diffs, 0 x diffs** — zero
layout shifts, so no line-break (kinsoku) change of any kind is possible:
the change is 4 digits inside one line. Log: `line-scan.log` /
`line-scan.json`.

### P8 gate

- `tools/p8.py extract` (P8, total 150): **noted set 150/150**.
- `tools/p8.py compare` (core vs edition P8): **CLEAN, missing=[]
  extra_count=0, keydiff=[137, 138, 139]** (expected German model
  translations). Logs: `p8-extract.log`, `p8-compare.log`,
  `p8-compare.json`.
- Three-way check (`three_way_check.py`, registry dumped from the fixed
  build): (a) registry vs core 146/150, diffs exactly the four designed
  keys [137, 138, 139, 150]; (b) registry vs printed keys 150/150;
  (c) noted set edition 150/150, core 150/150. Q150 printed key `✓`.
  Log: `three-way.log`.
- P8 last-line baseline (PyMuPDF on installed print): last body span
  y=**1886.19 pt** (= 2514.9 SVG units, identical to the KIT/core
  baseline; footer rule ~1935 pt, ~49 pt clear); min font **9.975 pt**
  (floor 9.75 pt). 8 pages.

### Freeze diff + occlusion + boxtitle + spill

- `tools/freeze.py baseline` (core re-render): exit 0, **8/8 SVGs
  byte-identical**; core integrity: shipped core SVGs unchanged (8 files
  re-hashed; current core SVG hashes match the baseline's recorded core
  hashes exactly). Log: `freeze-base.log`.
- `tools/freeze.py diff` (core-ko → edition SVGs): TOTAL added CJK **37**
  — identical to the build-4 baseline (U+3000 furniture separators;
  P7 clinic quotes 열/중; P8 Korean match left terms); added Latin
  strings 463, all the adjudicated German explanation layer. Log:
  `freeze-diff.json` / `freeze-diff.log`.
- Occlusion audit: selftest OK (all 6 planted classes fired, clean
  controls silent); **0 flags**. Log: `occlusion.log`.
- Boxtitle check: **0 DEFECT, 0 OBSERVE, 0 marginal** (109 titles, 1048
  body lines — identical to build 4). Log: `boxtitle.log`.
- Spill sweep: **0 SPILL, 411 OBSERVE** (proximity notes only — identical
  to build 4). Log: `spill.log`.
- `check_core.py`: rc=0 (gloss fails 0, phrases all verbatim, orphan
  issues 0). `check_gloss.py`: rc=0, 16 misses — the SAME 16 as FIX4
  rounds 3/4, each already adjudicated a false positive (core-scoped
  checks; core untouched). Logs: `check_core.log`, `check_gloss.log`.

### Render diffs (pdftoppm -r 100, mean |diff| / 255, per page)

- Web slim (FAT web → slimmed web): pg-1 0.000275, pg-2 0.000090,
  pg-3 0.000067, pg-4 0.000117, pg-5 0.000000, pg-6 0.000000,
  pg-7 0.000328, pg-8 0.000063. **Worst 0.000328 ≤ 0.0005 — PASS.**
- Print jpeg step (FAT → slim1): pg-1 0.002154, pg-2 0.000568,
  pg-3 0.000396, pg-4 0.000647, pg-5/6 0.000000, pg-7 0.000241,
  pg-8 0.000292. Pg-1 is the prescribed A4 × 150 PPI downscale of the
  lead photo (same 0.002154 as FIX4).
- Print dedup step (slim1 → slim2): pg-1 0.004496, pg-2 0.004182,
  pg-3 0.005232, pg-4 0.003730, pg-5 0.004635, pg-6 0.004653,
  pg-7 0.003816, pg-8 0.000421. **Above the 0.0005 gate — same band as
  FIX4 (0.0041–0.0058), adjudicated antialiasing-only.** My own evidence:
  - My own 200-dpi eye check, this fix: P1, P5, P7 full-page
    side-by-sides (slim1 left vs slim2 right,
    `eye/dedup-eye-p1/p5/p7-small.png`): **no visible degradation** —
    same glyphs, same weight, same positions, no thinner/broken glyphs,
    no missing strokes, no layout shift.
  - Text extraction identical (multiset + `pdftotext` byte-identical
    FAT vs slim2, all pages).
  - Log: `render_diff.log`; renders in `rd-jpeg/`, `rd-dedup/`,
    `rd-web/`.

### Eye check — the fix itself

Installed print P2 flu paragraph, 200 dpi (`eye/installed-p2-flu-crop.png`):
reads "질병관리청 표본감시 기준 48주(11월 22~28일) 독감 의사환자 분율은
외래환자 1,000명당 48.2명이에요. 6주 연속 증가했어요. 유행 기준 12.9명의
약 3.7배예요." — clean, no overflow, no reflow damage.

## Sibling scope (read-only check, this edition ONLY fixed)

Old string `11월 23~29일` still present (1 occurrence in `content12.py`
each) in **core-ko** and 6 sibling ko editions: ko-en, ko-es, ko-it,
ko-ja, ko-nl, ko-pt. Already fixed (new string, 1 occurrence each):
ko-fr, ko-ru, ko-zh-cn, ko-zh-tw. This agent touched none of them.
Sequencing is for the coordinator/parent (core-ko last, in its own single
commit touching NO W51 edition file).

## Files changed in the edition dir

`content12.py` (the one string); `2026-w51-ko-de.text.md`,
`svg/p2-saenghwal.svg`, `cards/*.png`, `Lucerna-VOL8.pdf`,
`Lucerna-VOL8-web.pdf` (rebuilt/re-slimmed); this `FIX3-LOG.md` (new).
`FIX-LOG.md`, `FIX2-LOG.md`, proofread reports, `ABSTRACT.txt`,
`WEEKLY-KIT.md`, `svglib.py`, `bslib4.py`, `__pycache__` untouched.
(`WEEKLY-KIT.md` still lists pre-fix PDF/text.md sizes + SHAs — known
stale measurement per round 3/4, not a defect. Note for the coordinator:
the KIT also still describes the installed print PDF as FAT 54 MB; it is
now the slimmed 585,111 B file.)

## Unresolved / open items

1. Dedup render diff 0.0037–0.0052 on pages 1–7 exceeds the 0.0005 gate —
   same band, same adjudication as FIX4 (antialiasing-only, now with my
   own eye check on p1/p5/p7 added). No action needed unless the
   coordinator wants more pages eye-checked.
2. Sibling scope above (core-ko + 6 ko editions still carry the wrong
   dates) — for the coordinator/parent to sequence; not this agent's job.
3. Nothing committed, pushed, staged, or published by this agent. The
   coordinator verifies the 4 SHAs, then dispatches the proofreader.
