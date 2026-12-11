# FIX3-LOG — W51 ko-en round-4 fix: KDCA week-48 dates (in-map, one string) (2026-12-11)

Fix agent: fix-ko-en-r4-dec11. Source: the KDCA flu-date correction
campaign — the SAME genuine factual error as ko-fr FIX2-LOG Fix 1,
ko-zh-cn FIX4-LOG, ko-de FIX3-LOG. Precedent followed exactly (in-map
`content12.py:172`, same string). This edition ONLY, in-map; core-ko
untouched; no sibling edition touched. No commit / push / staging /
`insert.py` / `index.json` / `weekly-direct` contact. No proofreader
dispatched (coordinator does that after verifying this log). Scratch:
`hidden_files/w51/scratch-fix-ko-en-r4-dec11/` (pre-fix copies, run/render/
webpdf/slim logs, gates, eye checks).

## The error + independent verification (before any edit)

- Shipped text (`2026-w51-ko-en.text.md:181`, `content12.py:172`, printed
  P2 text layer): "질병관리청 표본감시 기준 48주(11월 23~29일) 독감 의사환자
  분율은 외래환자 1,000명당 48.2명이에요."
- Correct: KDCA surveillance weeks run Sunday–Saturday; week 48 of 2026 is
  **11월 22~28일**. The shipped 11월 23~29일 is the ISO Mon–Sun week.
- Verified myself before editing:
  - `date -d` (Asia/Seoul): 2026-11-22 Sunday, 2026-11-28 Saturday;
    2026-11-23 Monday, 2026-11-29 Sunday; week 47 = Nov 15 (Sun) – Nov 21 (Sat).
  - Same sources the ko-zh-cn round-4 proofreader cited (Busan Institute
    of Health & Environment: "2026년 48주차(2026.11.22. ~ 2026.11.28.)";
    KDCA week-48 report Dec 3; week 47 = Nov 15–21 corroborates Sun–Sat).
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
| `2026-w51-ko-en.text.md` | 40,198 | `9e5f09b5fcec2204185bbd657d5f41331a7f927db650804b8c51e06298ea4592` |
| `Lucerna-VOL8.pdf` (print, slimmed) | 575,602 | `6cd75ac02e7ef80e0694c4027e836bec429221f2a3189652d4da78db99fb0190` |
| `Lucerna-VOL8-web.pdf` (slimmed) | 1,328,401 | `686d5e190b0032c58ca4cf9c759a0c1722d67bde86b465e1c38122e97e1f7837` |
| `ABSTRACT.txt` | 340 | `9251d8ae5d522c214cd437e17c6f02a55161b2845414de83664ce826bcc16356` |

Pre-fix copies saved in scratch: `text.md`, `print`/`web` PDFs,
`svg-pre-fix/` (all 8 SVGs), `content12-pre-fix.py`, `ABSTRACT.txt`.
Unlike ko-de, ko-en's installed print PDF was already slimmed (575,602 B),
so this fix re-slims from the fresh FAT render per the same procedure.

## Build

- Memory gate (parent decision: `available` ≥ 500 MB): 252 MB at first
  check, 326 MB at a re-check — I waited for recovery (no build step ran
  while below the gate); 963 MB at lock claim, 895 MB before `run.py`,
  854 MB after `run.py`, 652–673 MB through the registry dumps,
  776–1,010 MB through render/webpdf, 948 MB at slim. No cache dropping.
- Render lock `/home/hatch/workspace/weekly-git/production/.render-lock/`:
  both lock dirs (`production/.render-lock/` and `tools/render.lock.d/`)
  free at claim, no render process running; claimed 2026-12-11 16:54 UTC
  (`owner.txt` = `fix-ko-en-r4-dec11 2026-12-11T16:54:00Z`); released
  16:58 UTC by removing only my own `owner.txt` (lock dir left in place).
  No other agent was waiting. Renders ran in-map in the edition dir
  (FIX3/FIX4 precedent); pre-fix products were backed up in scratch first.
- `run.py` (tools venv): rc=0, **TOTAL 150** (A2 50 / B1 73 / B2 27; by
  page 10/18/18/18/18/18/12/38; model chars 151), 0 FLOW OVERFLOW, 0 HEAD
  TOO WIDE. Flow ends identical to build 4 (P8-keys 2531, P7 col3
  1776.32, teaser 2518.32). Log: `run.log`.
- SVG diff vs pre-fix: **only `p2-saenghwal.svg` differs**, and by exactly
  4 characters — `3~29` → `2~28` (common-prefix/suffix analysis; same
  file length 481,212). All other 7 SVGs byte-identical.
- `render.py`: rc=0, print FAT 53,642,863 B (build-4 FAT was 53,642,864 B;
  the 1-byte difference is a font-subset artifact of the changed digits,
  same class as FIX3/FIX4). Log: `render.log`.
- `webpdf.py svg <scratch>/web-fat.pdf` (default `--page-px 1400`): rc=0,
  2,245,739 B, 52,901 text bytes (build-4 raw web was 2,245,744 B; text
  bytes identical). Log: `webpdf.log`. (FAT web written to scratch, not
  the edition dir. First attempt failed with `no SVGs in svg` because I
  ran it from `tools/` — re-ran from the edition dir; the failed attempt
  wrote nothing.)
- `text.md` re-export: `textmd.py . 2026-w51-ko-en <scratch>/text-new.md
  "Lucerna Korean Weekly VOL.8 — LG cyberattack · flu · The Second Signal"`.
  Output: 40,198 bytes, 1,129 lines, 555 items; the re-export diff vs the
  installed pre-fix text.md is exactly one line (line 181, see below) —
  proving the export reproduces the installed file byte-for-byte. The file
  was then installed. **No `append_answers.py` was run** — the installed
  ko-en text.md has NO Answers appendix (its 2 "Answers" hits are prose
  mentions, "Answers on page 8"), same as the CJK editions.
- `registry.json` re-dumped to scratch for edition and core (own
  `dump_reg.py` driver, run in scratch COPIES of the sources — never in
  the real edition/core dirs, since content files hardcode an absolute
  OUT path and regenerate SVGs). 150 entries each; edition flow ends
  identical to build 4, core flow ends identical to the KIT core
  reference (P8-keys 2351, P7 col3 1718.32, teaser 2460.32).

## Slim

Print (target < 1 MB, text layer byte-identical):
- `tools/jpeg_passthrough.py print-fat.pdf <edition> print-slim1.pdf`
  (A4 × 150 PPI, q80): 53,642,863 → 7,457,665 B. Log: `jpeg-print.log`.
- `tools/font_dedup.py print-slim1.pdf print-slim2.pdf`: 7,457,665 →
  575,600 B. Merged 4 families; pages with CJK remapped 8/8. Log:
  `fontdedup-print.log`.
- Installed as `Lucerna-VOL8.pdf` (575,600 B — UNDER the 1,000,000 B soft
  target).
- `pdftotext` FAT print vs slim2: **byte-identical** (52,901 B).

Web (Flate → JPEG q80 at current dimensions, `tools/flate_to_jpeg.py`,
per the 2026-12-09 SLIM-LOG precedent):
- `web-fat.pdf → web-slim.pdf --quality 80`: 2,245,739 → 1,328,396 B;
  6/6 images swapped, 0 skipped. `pdfimages -list`: all 6 `enc jpeg`,
  0 Flate; dimensions/bytes match the SLIM-LOG exactly (626x470 71.7K,
  303x260 16.2K, 303x170 13.2K, 303x221 20.0K, 950x521 80.0K, 303x94
  6169B). Log: `flate-web.log`.
- Installed as `Lucerna-VOL8-web.pdf`.
- `pdftotext` FAT web vs slim web: **byte-identical** (52,901 B).

## Post-fix SHAs (new deliverables; installed files)

| File | Bytes | SHA-256 |
|---|---|---|
| `2026-w51-ko-en.text.md` | 40,198 | `633b17c407e6d7d0814c72b325b65fb484b3a07bbb482ff88046347435055314` |
| `Lucerna-VOL8.pdf` (print, slimmed) | 575,600 | `2247856f433290caede197078b83882dd1a45fd8eb8d203a88ffde0fd15ef4eb` |
| `Lucerna-VOL8-web.pdf` (slimmed) | 1,328,396 | `c12b848eb02591e7d8489122abda24daff9fb0fc1884641fa839237f40154c72` |
| `ABSTRACT.txt` | 340 | `9251d8ae5d522c214cd437e17c6f02a55161b2845414de83664ce826bcc16356` (unchanged) |

FAT intermediates (scratch): print
`7217f059ec9cbc7d7032cf57c00d328c28c5e19b851310c755bf3319a89ee64b`
(53,642,863 B); web
`a0c161cf49b0fec4bf0f77a46fbb129ff7bc36b2f5d4d23adc317702fa8cfed0`
(2,245,739 B). Print slim1
`7ab12c8cf7994f448dad6b959e0cfe352d8ba65d3d8d7c4d082509f83fdbb4cf`
(7,457,665 B).

## Verification

### text.md diff — exactly one line

`diff text-pre-fix.md <installed text.md>`: exactly **one line changed,
line 181** (`23~29일` → `22~28일`); 40,198 B both sides. No other
difference.

### Fonts

- `pdffonts` installed print: `NotoSansCJKkr-Regular/Bold`,
  `NotoSerifCJKkr-Regular/Bold` (4 merged families) + Newsreader +
  UnifrakturMaguntia. No SC/JP/TC faces (correct: Korean target,
  English reader — no CJK-reader font layering applies).
- `pdffonts` installed web: `LucernaNotoSansCJKKR` / `LucernaNotoSerifCJKKR`
  (Regular/Bold) + LucernaNewsreader + LucernaUnifrakturMaguntia.
  Full lists in scratch: `pdffonts-print-post.txt`,
  `pdffonts-web-post.txt`.

### Text identity (PyMuPDF per-page character multisets)

- New installed print vs pre-fix print: IDENTICAL on p1, p3–p8. P2 total
  unchanged (2,775); the ONLY delta is exactly the fix:
  `'2': +1, '9': -1, '8': +1, '3': -1` (one '3'→'2', one '9'→'8'). Same
  for pre-fix web vs new installed web.
- FAT print vs installed slim print: IDENTICAL all 8 pages.
- FAT web vs installed slim web: IDENTICAL all 8 pages.
- Installed web vs installed print: IDENTICAL all 8 pages. Total 28,043
  chars, per-page [2282, 2775, 2779, 2310, 2960, 2490, 2692, 9755].
  Log: `multiset.log`.
- Pre-fix vs new text layers (`pdftotext`): exactly one line differs
  (line 389: `23~29일)` → `22~28일)`), on print and on web; new print
  vs new web `pdftotext` byte-identical.

### Line-break scan (kinsoku)

New SVGs vs pre-fix SVGs (`line_scan.py`): **1,262 lines both sides, 1
text diff (the date string, P2 line 23, y=537.4, same y), 0 y diffs, 0 x
diffs** — zero layout shifts, so no line-break (kinsoku) change of any
kind is possible: the change is 4 digits inside one line. Kinsoku
violations 0 on all 8 pages. Log: `line-scan.log`.

### P8 gate

- `tools/p8.py extract` (P8, total 150): **noted set 150/150** (edition
  and core alike).
- `tools/p8.py compare` (core vs edition P8): **CLEAN, missing=[]
  extra_count=0, keydiff=[137, 138, 139]** (expected English model
  translations). Logs: `p8-extract.log`, `p8-extract-core.log`,
  `p8-compare.log`, `p8-compare.json`.
- Three-way check (`three_way_check.py`, registry dumped from the fixed
  build): (a) registry vs core 147/150, diffs exactly the three designed
  keys [137, 138, 139] (Q150 key stays frozen in Chinese, so it matches);
  (b) registry vs printed keys 150/150; (c) noted set edition 150/150,
  core 150/150. Q150 printed key `✓`. Log: `three-way.log`.
- P8 last-line baseline (PyMuPDF on installed print): last body span
  y=**1900.41 pt** (the `38. 22 — Dongji is December 22.` key line; foot
  line at 1971.38 pt, ~71 pt clear of the last body line, ~35 pt clear
  of the footer rule); min font **9.975 pt** (floor 9.75 pt). 8 pages.

### Freeze diff + occlusion + boxtitle + spill

- `tools/freeze.py baseline` (core re-render): exit 0, **8/8 SVGs
  byte-identical**; core integrity: shipped core SVGs unchanged (8 files
  re-hashed; current core SVG hashes match the baseline's recorded core
  hashes exactly). Log: `freeze-base.log`.
- `tools/freeze.py diff` (core-ko → edition SVGs): TOTAL added CJK **24**
  (Hangul re-wrap fragments + P8 Korean match terms), added Latin strings
  **474** — identical to the build-4 baseline: a control diff of core vs
  the PRE-FIX SVGs gives the same totals, differing only on P2
  (+67/−114 strings pre-fix → +68/−115 post-fix, i.e. the one changed
  line's re-wrap). The KIT's "added CJK ideographs = 1 fragment ('「中」')"
  is the Han-ideograph count; the 24 are Hangul, all pre-existing.
  Logs: `freeze-diff.json` / `freeze-diff.log`,
  `freeze-diff-prefix.json` / `freeze-diff-prefix.log`.
- Occlusion audit: selftest OK (all 6 planted classes fired, clean
  controls silent); **0 flags**. Log: `occlusion.log`.
- Boxtitle check: **0 DEFECT, 0 OBSERVE, 0 marginal** (109 titles, 1050
  body lines — identical to build 4). Log: `boxtitle.log`.
- Spill sweep: **0 SPILL, 413 OBSERVE** (proximity notes only — identical
  to build 4). Log: `spill.log`.
- `check_core.py`: rc=0 (gloss fails 0, P7 phrases all verbatim, orphan
  issues 0, dates verified). `check_gloss.py`: rc=0, 8 misses — the
  edition-local script checks against **core-ko** SVGs (core-scoped; core
  untouched) and reads only `gloss()`/`glossline()` lines, so the result
  is necessarily identical to pre-fix; none of the 8 involves the flu
  paragraph (P4/P5/P6/P7 headwords: 배출하다, 방청 신청, 선제 중단,
  피해 규모, 전년 동월, -기 전에, -은 후에, -는 바람에 — same wrap-split
  false-positive class as the KIT's adjudicated 7). Logs:
  `check_core.log`, `check_gloss.log`.

### Render diffs (pdftoppm -r 100, mean |diff| / 255, per page)

- Web slim (FAT web → slimmed web): pg-1 0.000275, pg-2 0.000090,
  pg-3 0.000067, pg-4 0.000117, pg-5 0.000000, pg-6 0.000000,
  pg-7 0.000328, pg-8 0.000063. **Worst 0.000328 ≤ 0.0005 — PASS.**
- Print jpeg step (FAT → slim1): pg-1 0.002154, pg-2 0.000568,
  pg-3 0.000396, pg-4 0.000647, pg-5/6 0.000000, pg-7 0.000241,
  pg-8 0.000292. Pg-1 is the prescribed A4 × 150 PPI downscale of the
  lead photo (same 0.002154 as FIX3/FIX4).
- Print dedup step (slim1 → slim2): pg-1 0.004672, pg-2 0.004126,
  pg-3 0.005204, pg-4 0.003595, pg-5 0.004510, pg-6 0.004579,
  pg-7 0.003877, pg-8 0.000408. **Above the 0.0005 gate — same band as
  FIX3/FIX4 (0.0041–0.0058), adjudicated antialiasing-only.** My own
  evidence:
  - My own 200-dpi eye check, this fix: P1, P5, P7 full-page
    side-by-sides (slim1 left vs slim2 right,
    `eye/dedup-eye-p1/p5/p7.png`): **no visible degradation** —
    same glyphs, same weight, same positions, no thinner/broken glyphs,
    no missing strokes, no layout shift.
  - Text extraction identical (multiset + `pdftotext` byte-identical
    FAT vs slim2, all pages).
  - Log: `render_diff.log`; renders in `rd/`.
- Print slim vs web slim: 0.0041–0.0059 (the dedup delta; web has no
  dedup step) — expected, same band.

### Eye check — the fix itself

Installed print P2 flu paragraph, 200 dpi (`eye/installed-p2-flu.png`):
reads "질병관리청 표본감시 기준 48주(11월 22~28일) 독감 의사환자 분율은
외래환자 1,000명당 48.2명이에요. 6주 연속 증가했어요. 유행 기준 12.9명의
약 3.7배예요." — clean, no overflow, no reflow damage.

## Sibling scope (read-only check, this edition ONLY fixed)

Old string `11월 23~29일` still present (1 occurrence in `content12.py`
each) in **core-ko** and 5 sibling ko editions: ko-es, ko-it, ko-ja,
ko-nl, ko-pt. Already fixed (new string, 1 occurrence each): ko-fr,
ko-de, ko-ru, ko-zh-cn, ko-zh-tw, and now ko-en. This agent touched none
of them. Sequencing is for the coordinator/parent (core-ko last, in its
own single commit touching NO W51 edition file).

## Files changed in the edition dir

`content12.py` (the one string); `2026-w51-ko-en.text.md`,
`svg/p2-saenghwal.svg`, `cards/*.png`, `Lucerna-VOL8.pdf`,
`Lucerna-VOL8-web.pdf` (rebuilt/re-slimmed); this `FIX3-LOG.md` (new).
`FIX-LOG.md`, `FIX2-LOG.md`, `SLIM-LOG.md`, proofread reports,
`ABSTRACT.txt`, `WEEKLY-KIT.md`, `svglib.py`, `bslib4.py`,
`__pycache__` untouched. (`WEEKLY-KIT.md` still lists pre-fix PDF/text.md
sizes + SHAs — known stale measurement per rounds 3/4, not a defect.
`SLIM-LOG.md` still describes the pre-fix web PDF — superseded by this
log for the current files.)

## Unresolved / open items

1. Dedup render diff 0.0036–0.0052 on pages 1–7 exceeds the 0.0005 gate —
   same band, same adjudication as FIX3/FIX4 (antialiasing-only, now with
   my own eye check on p1/p5/p7 added). No action needed unless the
   coordinator wants more pages eye-checked.
2. Sibling scope above (core-ko + 5 ko editions still carry the wrong
   dates) — for the coordinator/parent to sequence; not this agent's job.
3. Nothing committed, pushed, staged, or published by this agent. The
   coordinator verifies the 4 SHAs, then dispatches the proofreader.
