# FIX2-LOG — W51 ko-it fix: KDCA week-48 dates (in-map, one string) (2026-12-11)

Fix agent: fix-ko-it-r1-dec11. Source: the ko-zh-cn round-4 proofread
(2026-12-11) — the SAME genuine factual error found in the ko-zh-cn
edition. Precedent: ko-fr `FIX2-LOG.md` Fix 1, ko-zh-cn `FIX4-LOG.md`,
ko-de `FIX3-LOG.md`, ko-en `FIX3-LOG.md`, ko-es `FIX2-LOG.md` — the SAME
error, fixed the SAME way (in-map `content12.py:172`, same string). This
edition ONLY, in-map; core-ko untouched; no sibling edition touched. No
commit / push / staging / `insert.py` / `index.json` / `weekly-direct`
contact. No proofreader dispatched (coordinator does that after verifying
this log). Scratch:
`hidden_files/w51/scratch-fix-ko-it-r1-dec11/` (pre-fix copies, run/render/
webpdf/slim logs, gates, eye checks).

## The error + independent verification (before any edit)

- Shipped text (`2026-w51-ko-it.text.md:197`, `content12.py:172`, printed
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

## Pre-fix baseline (verified on arrival; matches WEEKLY-KIT except web)

| File | Bytes | SHA-256 |
|---|---|---|
| `2026-w51-ko-it.text.md` | 55,163 | `d1ec4760e95714661812b16f786286881dc0914011fbf8b31a0a287d5504756e` |
| `Lucerna-VOL8.pdf` (print, FAT) | 53,620,829 | `8164b8af6190263966105f2fcd9234b01dbdebb5254c216c8f63dd8dfa20333a` |
| `Lucerna-VOL8.web.pdf` (slimmed 2026-12-09) | 1,346,027 | `4a66179dc41450e520512763ca70b08e243aca37b0e64ff95b8c8ef1e8563615` |
| `ABSTRACT.txt` | 373 | `e95c8093aaf95cec319b85a7fc17d15b8e4e08a5cf027cd8e49e6160b9628928` |

Pre-fix copies saved in scratch: `text.md`, `print`/`web` PDFs,
`svg-pre-fix/` (all 8 SVGs), `content12-pre-fix.py`. Note: like ko-es,
ko-it's installed print PDF was FAT (53.6 MB), not slimmed — the KIT
records it as a reproducible intermediate ("only the web PDF goes to the
repo"). This fix installs the slimmed print (575,687 B) per the task
instruction. The installed web PDF was already the 2026-12-09 slim
(SLIM-LOG.md); the KIT's 2,263,370 B / `60504ddee…` is the pre-slim FAT.

## Build

- Memory gate (parent decision: `available` ≥ 500 MB): 556 MB at lock
  claim (19:02:49 UTC), then dipped to 289–449 MB for ~7 minutes while
  other agents worked; recovered to 533 MB before `render.py`, which ran
  at 537 MB available. `run.py` (light SVG-generation step, no rendering)
  ran during the dip and completed rc=0. No cache dropping. `webpdf.py`
  ran at ~797 MB available.
- Render lock `/home/hatch/workspace/weekly-git/production/.render-lock/`:
  free at claim (both lock dirs empty, no render process running); claimed
  2026-12-11 19:02:49 UTC (`owner.txt` = `fix-ko-it-r1-dec11`); released
  19:15:37 UTC by removing only my own `owner.txt` (lock dir left in
  place). No other agent was waiting. Renders ran in-map in the edition
  dir (FIX2/FIX3/FIX4 precedent); pre-fix products were backed up in
  scratch first.
- `run.py` (tools venv): rc=0, **TOTAL 150** (A2 50 / B1 73 / B2 27; by
  page 10/18/18/18/18/18/12/38; model chars 151), 0 FLOW OVERFLOW, 0 HEAD
  TOO WIDE. Flow ends identical to build 4 (P8-keys y=2502, bottom 2540).
  Log: `run.log`.
- SVG diff vs pre-fix: **only `p2-saenghwal.svg` differs**, and by exactly
  4 characters — `3~29` → `2~28` inside the flu-paragraph text node
  (common-prefix/suffix analysis; same file length 484,548). All other
  7 SVGs byte-identical.
- `render.py`: rc=0, print FAT 53,620,829 B (identical size to pre-fix FAT).
  Log: `render.log`.
- `webpdf.py svg <scratch>/web-fat.pdf` (default `--page-px 1400`): rc=0,
  2,263,367 B, 52,104 text bytes, 613 distinct chars. Log: `webpdf.log`.
  (FAT web written to scratch, not the edition dir.)
- `text.md`: the edition-local `textmd.py` does NOT reproduce the installed
  file — it emits a different format (40,329 B: `## Page 1` headings,
  `Slug:` header, no `EXERCISE:` prefixes, fullwidth spaces collapsed,
  no answers appendix). The installed 55,163 B text.md was produced by the
  fanout exporter (`export_text_fanout.py`), whose scratch dir has since
  been cleaned and which no longer exists anywhere findable. So instead of
  a re-export, the identical one-string replacement was applied directly
  to the installed text.md (Python, asserted count 1 before / 0 after):
  this is exactly what the exporter would emit, because (a) the installed
  text.md IS the build-4 export (KIT SHA matches), (b) this rebuild
  reproduces build 4 exactly except the date string (TOTAL 150, same flow
  ends, SVG diff = 4 chars), and (c) the text.md flu line is verbatim the
  `content12.py:172` f.para text. The one-line diff below is the proof.
  **No `append_answers.py` was run.** The stray `text-new.md` in scratch
  is the (unused) textmd.py output, kept only as evidence of the format
  mismatch — it was never installed.
- `registry.json` re-dumped to scratch (inline runpy driver in source
  copies `reg-ed/`/`reg-core/`; `content*.py` OUT is `__file__`-relative,
  so the copies' own `svg/` dirs take the regenerated SVGs — the real
  edition/core SVGs were never touched). 150 entries each; flow numbers
  identical to run.py.

## Slim

Print (target < 1 MB, text layer byte-identical):
- `tools/jpeg_passthrough.py print-fat.pdf <edition> print-slim1.pdf`
  (A4 × 150 PPI, q80): 53,620,829 → 7,435,631 B. Log: `jpeg-print.log`.
  (First invocation omitted the edition-dir argument and failed with a
  usage error — no file was written; re-run with the correct 3 args.)
- `tools/font_dedup.py print-slim1.pdf print-slim2.pdf`: 7,435,631 →
  575,687 B. Merged 4 families; pages with CJK remapped 8/8. Log:
  `fontdedup-print.log`.
- Installed as `Lucerna-VOL8.pdf` (575,687 B — UNDER the 1,000,000 B
  soft target).
- `pdftotext` FAT print vs slim2: **byte-identical** (plain and -layout).

Web (Flate → JPEG q80 at current dimensions, `tools/flate_to_jpeg.py`,
per the 2026-12-09 SLIM-LOG precedent — same per-image sizes):
- `web-fat.pdf → web-slim.pdf --quality 80`: 2,263,367 → 1,346,024 B;
  6/6 images swapped, 0 skipped. `pdfimages -list`: all 6 `enc jpeg`,
  0 Flate. Log: `flate-web.log`.
- Installed as `Lucerna-VOL8.web.pdf`.
- `pdftotext` FAT web vs slim web: **byte-identical**.

## Post-fix SHAs (new deliverables; installed files)

| File | Bytes | SHA-256 |
|---|---|---|
| `2026-w51-ko-it.text.md` | 55,163 | `11271ba1a1583abdd42dc3b3d48412d709fd0f2b17945312cd8ac8d835e46af4` |
| `Lucerna-VOL8.pdf` (print, slimmed) | 575,687 | `25d5def0bd8ceca9b32a2398ace1765934070fe82637a60b191e1be4b84a666a` |
| `Lucerna-VOL8.web.pdf` (slimmed) | 1,346,024 | `234ac416653c780aa45fd2a4643162789e9b5fda292c358b4c056cd7288938c5` |
| `ABSTRACT.txt` | 373 | `e95c8093aaf95cec319b85a7fc17d15b8e4e08a5cf027cd8e49e6160b9628928` (unchanged) |

FAT intermediates (scratch): print
`ccb89a7df4db87f36a90d5bfc815e39ead6ca6319700bc7ff7f4ee0903792150`
(53,620,829 B); web
`993a234d20d63f14c9977c804b8cd99078fcf80bf3b9a672975a282812dec0f1`
(2,263,367 B).

## Verification

### text.md diff — exactly one line

`diff text-pre-fix.md <installed text.md>`: exactly **one line changed,
line 197** (`23~29일` → `22~28일`); 55,163 B both sides. No other
difference.

### Fonts

- `pdffonts` installed print: `NotoSansCJKkr-Regular/Bold`,
  `NotoSerifCJKkr-Regular/Bold` (4 merged families) + Newsreader +
  UnifrakturMaguntia. No SC/JP/TC faces (correct: Korean target,
  Italian reader — no CJK-reader font layering applies).
- `pdffonts` installed web: `LucernaNotoSansCJKKR` / `LucernaNotoSerifCJKKR`
  (Regular/Bold) + LucernaNewsreader + LucernaUnifrakturMaguntia.
  Full lists in scratch: `pdffonts-print-post.txt`,
  `pdffonts-web-post.txt`.

### Text identity (PyMuPDF per-page character multisets)

- New installed print vs pre-fix print: IDENTICAL on p1, p3–p8. P2 total
  unchanged (2,646); the ONLY delta is exactly the fix:
  `'3': -1, '2': +1, '8': +1, '9': -1` (one '3'→'2', one '9'→'8'). Same
  for pre-fix web vs new installed web.
- FAT print vs installed slim print: IDENTICAL all 8 pages.
- FAT web vs installed slim web: IDENTICAL all 8 pages.
- Installed web vs installed print: IDENTICAL all 8 pages. Total 26,695
  chars, per-page [2386, 2646, 2599, 2212, 2787, 2399, 2689, 8977].
  Log: `multiset.log`.
- Pre-fix vs new text layers (`pdftotext -layout`): exactly one line
  differs (line 135: `23~29일)` → `22~28일)`), print and web alike.

### Line-break scan (kinsoku)

New SVGs vs pre-fix SVGs (`line_scan.py`): **1,250 lines both sides, 1
text diff (the date string, P2 y=537.4), 0 y diffs, 0 x diffs** — zero
layout shifts, so no line-break (kinsoku) change of any kind is possible:
the change is 4 digits inside one line. Kinsoku violations 0 on all 8
pages. Log: `line-scan.log`.

### P8 gate

- `tools/p8.py extract` (P8, total 150): **noted set 150/150** (edition
  and core alike).
- `tools/p8.py compare` (core vs edition P8): **CLEAN, missing=[]
  extra_count=0, keydiff=[137, 138, 139]** (expected Italian model
  translations). Logs: `p8-extract.log`, `p8-extract-core.log`,
  `p8-compare.log`, `p8-compare.json`.
- Three-way check (`three_way_check.py`, registry dumped from the fixed
  build): (a) registry vs core 146/150, diffs exactly the four designed
  keys [137, 138, 139, 150]; (b) registry vs printed keys 150/150;
  (c) noted set edition 150/150, core 150/150. Q150 printed key `✓`.
  Log: `three-way.log`.
- P8 last-line baseline (PyMuPDF on installed print): last body span
  y=**1891.28 pt** (the `113. A — Attacco informatico a LG confermato il
  6 dicembre` key line; foot line at 1971.38 pt, ~80 pt clear); min font
  **9.975 pt** (floor 9.75 pt). 8 pages. Log: `p8last.log`.

### Freeze diff + occlusion + boxtitle + spill

- `tools/freeze.py baseline` (core re-render): exit 0, **8/8 SVGs
  byte-identical**; core integrity: shipped core SVGs unchanged (8 files
  re-hashed; current core SVG hashes match the baseline's recorded core
  hashes exactly). Log: `freeze-base.log`.
- `tools/freeze.py diff` (core-ko → edition SVGs): TOTAL added CJK **25**
  (P7 `중` 1 + P8 re-wrap fragments 24) — identical to the build-4
  baseline; added Latin strings 438, all the adjudicated Italian
  explanation layer. Log: `freeze-diff.json` / `freeze-diff.log`.
- Occlusion audit: selftest OK (all 6 planted classes fired, clean
  controls silent); **0 flags** — full audit run (no `--selftest` flag:
  that flag runs ONLY the synthetic selftest and never audits the SVGs;
  the KIT's recorded command line carries it, so the build-4 "0 flags"
  claim rested on the selftest alone — this fix ran the real audit).
  Log: `occlusion.log`, `occlusion.json`.
- Boxtitle check: **0 DEFECT, 0 OBSERVE, 0 marginal** (109 titles, 1048
  body lines — identical to build 4). Log: `boxtitle.log`.
- Spill sweep: **0 SPILL, 410 OBSERVE** (proximity notes only — identical
  to build 4; 56 boxes). Log: `spill.log`.
- `check_core.py` (core-ko copy; core-scoped, core untouched): rc=0
  (gloss fails 0, phrases all verbatim, orphan issues 0, dates verified).
  `check_gloss.py`: rc=0, 16 misses — the same adjudicated false-positive
  classes as ko-es's 15 (instruction lines ×8, wrap-split headwords ×5,
  P7 grammar patterns ×3; core-scoped checks; core untouched).
  Logs: `check_core.log`, `check_gloss.log`. (ko-it has no edition-local
  copies of these two scripts; the core-ko copies were run as-is.)

### Render diffs (pdftoppm -r 100, mean |diff| / 255, per page)

- Web slim (FAT web → slimmed web): pg-1 0.000275, pg-2 0.000090,
  pg-3 0.000067, pg-4 0.000117, pg-5 0.000000, pg-6 0.000000,
  pg-7 0.000328, pg-8 0.000063. **Worst 0.000328 ≤ 0.0005 — PASS.**
- Print jpeg step (FAT → slim1): pg-1 0.002154, pg-2 0.000568,
  pg-3 0.000396, pg-4 0.000647, pg-5/6 0.000000, pg-7 0.000241,
  pg-8 0.000292. Pg-1 is the prescribed A4 × 150 PPI downscale of the
  lead photo (same 0.002154 as FIX3 ko-de / FIX2 ko-es).
- Print dedup step (slim1 → slim2): pg-1 0.004678, pg-2 0.004241,
  pg-3 0.005303, pg-4 0.003724, pg-5 0.004629, pg-6 0.004684,
  pg-7 0.003918, pg-8 0.000487. **Above the 0.0005 gate — same band as
  FIX3/FIX4 (0.0041–0.0058), adjudicated antialiasing-only.** My own evidence:
  - My own 200-dpi eye check, this fix: P1, P5, P7 text-band
    side-by-sides (slim1 vs slim2, `eye/dedup-eye-p1/p5/p7-*-band.png`):
    **no visible degradation** — same glyphs, same weight, same
    positions, no thinner/broken glyphs, no missing strokes, no layout
    shift.
  - Text extraction identical (multiset + `pdftotext` byte-identical
    FAT vs slim2, all pages).
  - Log: `render_diff.log`; renders in `rd/`.
- Print slim vs web slim: pg-1 0.005958 … pg-8 0.000818 (the dedup
  difference showing between print and web; web is not deduped).

### Eye check — the fix itself

Installed print P2 flu paragraph, 200 dpi (`eye/installed-p2-flu-crop.png`):
reads "질병관리청 표본감시 기준 48주(11월 22~28일) 독감 의사환자 분율은
외래환자 1,000명당 48.2명이에요. 6주 연속 증가했어요. 유행 기준 12.9명의
약 3.7배예요. 학교와 직장, 가정 모두의 일상과 직결돼 있어요." — clean,
no overflow, no reflow damage.

## Sibling scope (read-only check, this edition ONLY fixed)

Old string `11월 23~29일` still present (1 occurrence in `content12.py`
each) in **core-ko** and 3 sibling ko editions: ko-ja, ko-nl, ko-pt.
Already fixed (new string, 1 occurrence each): ko-de, ko-en, ko-es,
ko-fr, ko-it (this fix), ko-ru, ko-zh-cn, ko-zh-tw. This agent touched
none of them. Sequencing is for the coordinator/parent (core-ko last, in
its own single commit touching NO W51 edition file).

## Files changed in the edition dir

`content12.py` (the one string); `2026-w51-ko-it.text.md`,
`svg/p2-saenghwal.svg`, `cards/*.png`, `Lucerna-VOL8.pdf`,
`Lucerna-VOL8.web.pdf` (rebuilt/re-slimmed); this `FIX2-LOG.md`
(new). `FIX-LOG.md`, proofread reports, `ABSTRACT.txt`, `WEEKLY-KIT.md`,
`svglib.py`, `bslib4.py`, `__pycache__` untouched.
(`WEEKLY-KIT.md` still lists pre-fix PDF/text.md sizes + SHAs — known
stale measurement per round 1/2, not a defect. Note for the coordinator:
the KIT also still describes the installed print PDF as FAT 53.6 MB; it
is now the slimmed 575,687 B file. The KIT's recorded occlusion command
carries `--selftest`, which runs only the synthetic selftest and never
audits the SVGs — this fix ran the real audit (0 flags).)

## Unresolved / open items

1. Dedup render diff 0.0037–0.0053 on pages 1–7 exceeds the 0.0005 gate —
   same band, same adjudication as FIX3/FIX4 (antialiasing-only, now with
   my own eye check on p1/p5/p7 added). No action needed unless the
   coordinator wants more pages eye-checked.
2. Memory gate: available memory dipped to 289–449 MB for ~7 minutes
   after the lock claim (556 MB at claim); `run.py` ran during the dip
   (light step, rc=0); `render.py` waited for recovery and ran at
   537 MB available. No cache was dropped.
3. The edition-local `textmd.py` does NOT reproduce the installed text.md
   format (see Build) — the fanout exporter that produced it is gone
   (scratch cleaned). The one-line text.md diff is the proof the installed
   file is correct; if a future fix needs a full re-export, the exporter
   must be recovered first (or the one-string method reused).
4. Sibling scope above (core-ko + 3 ko editions still carry the wrong
   dates) — for the coordinator/parent to sequence; not this agent's job.
5. Nothing committed, pushed, staged, or published by this agent. The
   coordinator verifies the 3 SHAs, then dispatches the proofreader.
