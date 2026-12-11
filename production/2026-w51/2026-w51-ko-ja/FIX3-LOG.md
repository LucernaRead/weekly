# FIX3-LOG — W51 ko-ja fix: KDCA week-48 dates (in-map, one string) (2026-12-11)

Fix agent: fix-ko-ja-r1-dec11. Source: the ko-zh-cn round-4 proofread
(2026-12-11) — the SAME genuine factual error found in the ko-zh-cn
edition. Precedent: ko-fr `FIX2-LOG.md` Fix 1, ko-zh-cn `FIX4-LOG.md`,
ko-de `FIX3-LOG.md`, ko-en `FIX3-LOG.md`, ko-es `FIX2-LOG.md`, ko-it
`FIX2-LOG.md` — the SAME error, fixed the SAME way (in-map
`content12.py:172`, same string). This edition ONLY, in-map; core-ko
untouched; no sibling edition touched. No commit / push / staging /
`insert.py` / `index.json` / `weekly-direct` contact. No proofreader
dispatched (coordinator does that after verifying this log). Scratch:
`hidden_files/w51/scratch-fix-ko-ja-r1-dec11/` (pre-fix copies, run/render/
webpdf/slim logs, gates, eye checks).

## The error + independent verification (before any edit)

- Shipped text (`2026-w51-ko-ja.text.md:181`, `content12.py:172`, printed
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
  (`content12.py`: 1; `text.md`: 1; print/web PDF text layers: 1 each,
  whitespace-insensitive — the date wraps across lines in the PDF text
  layer; `svg/`: 0 as a contiguous string — the P2 SVG splits it across
  text nodes). No exercise answer depends on it. Flu numbers unchanged
  (48.2, 1,356, 110.4, 12.9, 3.7×).

## The exact change

- `content12.py:172` only, via Python replacement (asserted count 1 before,
  0 after): `48주(11월 23~29일)` → `48주(11월 22~28일)`.
- After editing: old string 0 occurrences in all edition `.py` files; new
  string exactly 1 occurrence in `content12.py`. No other text change.
  Core-ko untouched (verified still 1 occurrence of the old string — see
  Scope).

## Pre-fix baseline (verified on arrival)

| File | Bytes | SHA-256 |
|---|---|---|
| `2026-w51-ko-ja.text.md` | 53,073 | `7f2115482e9940ee804e1992182a92dfec9ccab24f9419105318aeae45e95033` |
| `Lucerna-VOL8.pdf` (print, slimmed Method A) | 901,858 | `c973dec77d98362df53784ad2621b8c838d7f3dff43d9970dcb1ce06748b2692` |
| `Lucerna-VOL8-web.pdf` (slimmed 2026-12-09) | 1,807,021 | `d17841a9684a7ddca2fe09e27aec99783d864e20be4467adef6edb7bfd7a3ed6` |
| `ABSTRACT.txt` | 397 | `79694d28b8fb5f5ae981820f2960c6364414532cabce9ab9c24fa55a6113306a` |

All four match the `FIX2-LOG.md` (Method A) record exactly. The published
text.md was additionally verified against remote HEAD
`cb56bc2230107cbec2fc6a6c7978835412b109a0` via the GitHub API (read-only):
same SHA `7f211548…`, 53,073 B, line 181 carries the wrong date. (Local
clone HEAD is stale and its SSH fetch fails in this shell; the API read is
the verification.) Pre-fix copies saved in scratch: `text.md`,
`print-pre-fix-slimmed.pdf` / `web-pre-fix-slimmed.pdf`, `svg-pre-fix/`
(all 8 SVGs), `content12.py`, `text-published-remote.md`.

Note: this edition already carries the Method A font correction (commit
5ac11faa). This flu-date fix is a SEPARATE correction; nothing font-related
was touched — `svglib.py` is byte-identical to the Method A version
(verified: no diff; the rebuild reproduces the Method A SVGs except p2).

## Build

- Memory gate (parent decision: `available` ≥ 500 MB): 801 MB at lock
  claim (20:19:09 UTC), 769 MB before `run.py`, 687 MB before `render.py`,
  826 MB after `webpdf.py` — never below the gate, no polling needed, no
  cache dropping.
- Render lock `/home/hatch/workspace/weekly-git/production/.render-lock/`:
  free at claim (both lock dirs empty, no render process running); claimed
  2026-12-11 20:19:09 UTC (`owner.txt` = `fix-ko-ja-r1-dec11`); released
  20:23:25 UTC by removing only my own `owner.txt` (lock dir left in
  place). `tools/render.lock.d/` was empty throughout. No other agent was
  waiting. (One self-inflicted slip: my first claim command ran `mkdir`
  on `owner.txt` and created it as a directory; I removed that directory
  immediately and wrote the proper owner file — no other agent's lock was
  touched.)
- `run.py` (tools venv): rc=0, **TOTAL 150** (A2 50 / B1 73 / B2 27; by
  page 10/18/18/18/18/18/12/38; model chars 151), 0 FLOW OVERFLOW, 0 HEAD
  TOO WIDE. Flow ends identical to build 4 (P8-keys y=2457, bottom 2540).
  Log: `run.log`.
- SVG diff vs pre-fix: **only `p2-saenghwal.svg` differs**, and by exactly
  4 characters — `3~29` → `2~28` inside the flu-paragraph text node
  (common-prefix/suffix analysis; same file length 497,991). All other
  7 SVGs byte-identical.
- `render.py`: rc=0, print FAT 55,956,138 B. Log: `render.log`.
- `webpdf.py svg <scratch>/web-fat.pdf` (default `--page-px 1400`): rc=0,
  2,724,367 B, 54,684 text bytes. Log: `webpdf.log`.
  (FAT web written to scratch, not the edition dir.)
- FAT size notes (nondeterminism, not content): the new FAT print is 2 B
  smaller than the FIX2 FAT (55,956,140 B) and the FAT web 3 B larger than
  the FIX2 web (2,724,364 B) — same cause as FIX2's 4-byte web difference:
  font-subset compression bytes. Text layers are byte-identical except the
  one date line (see Verification).
- `text.md`: the edition-local `textmd.py` does NOT reproduce the installed
  file — it emits a different format (`## Page N` headings, `Slug:` header,
  no `EXERCISE:` prefixes, no Answers appendix). The installed 53,073 B
  text.md was produced by the fanout exporter (`export_text_fanout.py`),
  whose scratch dir has since been cleaned and which no longer exists
  anywhere findable. So instead of a re-export, the identical one-string
  replacement was applied directly to the installed text.md (Python,
  asserted count 1 before / 0 after): this is exactly what the exporter
  would emit, because (a) the installed text.md IS the published export
  (SHA matches remote HEAD), (b) this rebuild reproduces build 4 exactly
  except the date string (TOTAL 150, same flow ends, SVG diff = 4 chars),
  and (c) the text.md flu line is verbatim the `content12.py:172` f.para
  text. The one-line diff below is the proof.
  **No `append_answers.py` was run.** The installed text.md HAS a 150-item
  Answers appendix; it was preserved byte-for-byte (verified: appendix
  region from the `## Answers` heading to EOF identical pre/post fix).
- `dump_reg.py` (repointed copy in scratch; out path changed to my scratch
  only — the resume scratch's `registry.json` was NOT overwritten): 150
  entries; flow numbers identical to run.py. Log: `dump-reg.log`.

## Slim

Print (target < 1 MB, text layer byte-identical):
- `tools/jpeg_passthrough.py print-fat.pdf <edition> print-slim1.pdf`
  (A4 × 150 PPI, q80): 55,956,138 → 9,770,940 B. Log: `jpeg-print.log`.
- `tools/font_dedup.py print-slim1.pdf print-slim2.pdf`: 9,770,940 →
  901,857 B. Merged 7 families; pages with CJK remapped 8/8. Log:
  `fontdedup-print.log`.
- Installed as `Lucerna-VOL8.pdf` (901,857 B — UNDER the 1,000,000 B
  soft target).
- `pdftotext` FAT print vs slim2: **byte-identical** (plain and -layout).

Web (Flate → JPEG q80 at current dimensions, `tools/flate_to_jpeg.py`,
per the 2026-12-09 SLIM-LOG precedent — same per-image sizes):
- `web-fat.pdf → web-slim.pdf --quality 80`: 2,724,367 → 1,807,024 B;
  6/6 images swapped, 0 skipped. `pdfimages -list`: all 6 `enc jpeg`,
  0 Flate. Log: `flate-web.log`.
- Installed as `Lucerna-VOL8-web.pdf`.
- `pdftotext` FAT web vs slim web: **byte-identical**.

## Post-fix SHAs (new deliverables; installed files)

| File | Bytes | SHA-256 |
|---|---|---|
| `2026-w51-ko-ja.text.md` | 53,073 | `5f2a85fb3100e3843932e9eb546d11aec3a846624272da27b605e76a1718db43` |
| `Lucerna-VOL8.pdf` (print, slimmed) | 901,857 | `08c36e708aa9275b9f8df4f2480c4067f515f043f501983ec460acbe8e4460d4` |
| `Lucerna-VOL8-web.pdf` (slimmed) | 1,807,024 | `63047d698e792bab85362ec5f06fa7891cd6c4ba8190fc85c2884a50e170be8b` |
| `ABSTRACT.txt` | 397 | `79694d28b8fb5f5ae981820f2960c6364414532cabce9ab9c24fa55a6113306a` (unchanged) |

FAT intermediates (scratch): print
`d84e73e7a84a4cc6b019c9563fbe97babe05e6da339de36207c585fdc467b8b2`
(55,956,138 B); web
`be0134a0e5fed9d2675b3e57662a0c02ae5c1961f5724c0e6f6c98b1c6f01352`
(2,724,367 B).

## Verification

### text.md diff — exactly one line

`diff text-published-remote.md <installed text.md>`: exactly **one line
changed, line 181** (`23~29일` → `22~28일`); 53,073 B both sides. No other
difference. Answers appendix byte-identical (verified separately from the
`## Answers` heading to EOF).

### Fonts

- `pdffonts` installed print: `NotoSansCJKjp-Regular/Bold`,
  `NotoSerifCJKjp-Regular` (Method A JP layer intact),
  `NotoSansCJKkr-Regular/Bold`, `NotoSerifCJKkr-Regular/Bold` (merged
  families) + Newsreader + UnifrakturMaguntia. No `NotoSerifCJKjp-Bold`
  — 0 glyphs, same as the FIX2 proof (no bold serif Han in this edition).
- `pdffonts` installed web: `LucernaNotoSansCJKJP` / `LucernaNotoSansCJKKR`
  (Regular/Bold) + `LucernaNotoSerifCJKJP` / `LucernaNotoSerifCJKKR` +
  LucernaNewsreader + LucernaUnifrakturMaguntia (per-page subsets).
  Full lists in scratch: `pdffonts-print-post.txt`,
  `pdffonts-web-post.txt`.

### Text identity (PyMuPDF per-page character multisets)

- New installed print vs pre-fix print: IDENTICAL on p1, p3–p8. P2 total
  unchanged (2,145); the ONLY delta is exactly the fix:
  `'3': -1, '2': +1, '9': -1, '8': +1` (one '3'→'2', one '9'→'8'). Same
  for pre-fix web vs new installed web.
- FAT print vs installed slim print: IDENTICAL all 8 pages.
- FAT web vs installed slim web: IDENTICAL all 8 pages.
- Installed web vs installed print: IDENTICAL all 8 pages. Total 20,262
  chars, per-page [2054, 2145, 2189, 1848, 2291, 1988, 2087, 5660] —
  identical to the FIX2 baseline.
  Log: `multiset.log`, script `multiset.py`.
- Whitespace-insensitive search on installed PDFs: old string 0, new
  string 1 (print and web alike); pre-fix PDFs: old 1, new 0. (Plain
  `grep` on `pdftotext` reads 0/0 for both — the date wraps across lines
  in the text layer; the whitespace-insensitive count is the real check.)
- Pre-fix vs new text layers (`pdftotext -layout`): exactly one line
  differs (line 132: `23~29일)` → `22~28일)`), print and web alike.

### Line-break scan (kinsoku)

New SVGs vs pre-fix SVGs (`line_scan.py`): **10,752 lines both sides, 1
text diff (the date string, P2 y=537.38), 0 y diffs, 0 x diffs** — zero
layout shifts. Visual-line kinsoku check (fragments grouped by y; first
char of each visual line): **0 violations pre-fix, 0 post-fix**. Only one
visual line differs (the flu-date fragment). No line-break change of any
kind is possible: the change is 4 digits inside one line. Log:
`line-scan.log`.

### P8 gate

- `tools/p8.py extract` (P8, total 150): **noted set 150/150** (edition
  and core alike).
- `tools/p8.py compare` (core vs edition P8): **CLEAN, missing=[]
  extra_count=0, keydiff=[137, 138, 139]** (expected Japanese model
  translations). Logs: `p8-extract.log`, `p8-extract-core.log`,
  `p8-compare.log`, `p8-compare.json`.
- Three-way check (`three_way_check.py`, registry dumped from the fixed
  build): (a) registry vs core 146/150, diffs exactly the four designed
  keys [137, 138, 139, 150]; (b) registry vs printed keys 150/150;
  (c) noted set edition 150/150, core 150/150. Q150 printed key `✓`.
  Log: `three-way.log`.
- P8 last-line baseline (PyMuPDF on installed print): last body span
  y=**1887.41 pt** (2516.55 px; foot line at 1935.0 pt, 47.6 pt clear);
  min font **9.975 pt** (n=1465 spans). Identical to build 4. Log:
  `p8last.log`.

### Freeze diff + occlusion + boxtitle + spill

- `tools/freeze.py baseline` (core re-render): exit 0, **8/8 SVGs
  byte-identical**; core integrity: shipped core SVGs unchanged (8 files
  re-hashed). Log: `freeze-base.log`.
- `tools/freeze.py diff` (core-ko → edition SVGs): TOTAL added CJK **2,953**
  (identical to build 4); added Latin strings 15 — the same adjudicated
  set as build 4 (p5 `SBS`, p6 `LG`, p7 `FC` re-flow splits; p8 the 12 P8
  key fragments). Removed-string lists compared against build 4's
  `freeze-diff.json`: p1 identical; p2–p8 deltas are exactly the flu-date
  fragment `23~29` plus Method A run-split fragments (`연습　第`,
  `문화　文化`, `以上。`, `供述。`, `区（`, `字）`, etc.) — no content
  loss. **UNEXPLAINED ADDED 0, UNEXPLAINED REMOVED 0.**
  Note: the "+" string counts are higher than build 4's log (e.g. p2 +146
  vs +49, p8 +1001 vs +356) while every per-page CJK char total is
  identical — the Method A font routing (Dec 10) splits SVG text runs by
  font, so the diff sees more strings; build 4's freeze diff predates
  Method A. Same cause for the boxtitle/spill count differences below.
  Log: `freeze-diff.json` / `freeze-diff.log`.
- Occlusion audit: selftest OK (all 6 planted classes fired, clean
  controls silent); **0 flags** — full audit run (no `--selftest` flag:
  that flag runs ONLY the synthetic selftest and never audits the SVGs;
  the KIT's recorded command line carries it, so the build-4 "0 flags"
  claim rested on the selftest alone — this fix ran the real audit).
  Log: `occlusion.log`, `occlusion.json`, `occlusion-selftest.log`.
- Boxtitle check: **0 DEFECT, 0 OBSERVE, 0 marginal** (131 titles, 1,244
  body lines — vs build 4's 101/1,088; the increase is the Method A
  run-splitting, see above). Log: `boxtitle.log`, `boxtitle/`.
- Spill sweep: **0 SPILL, 486 OBSERVE** (proximity notes only — vs build
  4's 418; same run-splitting cause; 56 boxes). Log: `spill.log`,
  `spill/`.
- `check_core.py` (edition-local): rc=0 (gloss fails 0, P7 phrases 8/8
  verbatim, orphan scan 0 issues, dates verified). `check_gloss.py`
  (edition-local, md5-identical to core-ko's copy): rc=0, 16 fails — the
  core's own 16, same classes. `check_gloss_ko_ja.py` (adapted, repointed
  copy): rc=0, **15 fails — identical to build 4** (all adjudicated false
  positives: instruction lines ×10, wrap-split headwords ×5, P7 grammar
  patterns ×3; core-scoped checks; core untouched).
  `checks_ko_ja.py`: rc=0, dates verified. `key_in_article.py`: 84
  checked, 2 misses — Q137/Q138, the adjudicated translation keys (same
  as build 4).
  Logs: `check_core.log`, `check_gloss.log`, `check_gloss_ko_ja.log`,
  `checks.log`, `key-in-article.log`.

### Render diffs (pdftoppm -r 100, mean |diff| / 255, per page)

- Web slim (FAT web → slimmed web): pg-1 0.000275, pg-2 0.000090,
  pg-3 0.000067, pg-4 0.000117, pg-5 0.000000, pg-6 0.000000,
  pg-7 0.000328, pg-8 0.000063. **Worst 0.000328 ≤ 0.0005 — PASS.**
- Print jpeg step (FAT → slim1): pg-1 0.002154, pg-2 0.000568,
  pg-3 0.000396, pg-4 0.000647, pg-5/6 0.000000, pg-7 0.000241,
  pg-8 0.000292. Pg-1 is the prescribed A4 × 150 PPI downscale of the
  lead photo (same 0.002154 as FIX2 / FIX3 ko-de / FIX2 ko-es).
- Print dedup step (slim1 → slim2): pg-1 0.004867, pg-2 0.004930,
  pg-3 0.005833, pg-4 0.004147, pg-5 0.005255, pg-6 0.005143,
  pg-7 0.004930, pg-8 0.000757. **Above the 0.0005 gate — the same band
  as FIX2 (identical numbers, page for page), adjudicated
  antialiasing-only.** My own evidence, this fix:
  - My own 200-dpi eye check, this fix: P1, P5, P7 text-band
    side-by-sides (slim1 vs slim2, `eye/dedup-eye-p1/p5/p7-*-band.png`):
    **no visible degradation** — same glyphs, same weight, same
    positions, no thinner/broken glyphs, no missing strokes, no layout
    shift; JP glyphs (訳注, 観覧申込, 四柱推命) intact in JP forms.
  - Text extraction identical (multiset + `pdftotext` byte-identical
    FAT vs slim2, all pages).
  - Log: `render_diff.log`; renders in `rd-fat/`, `rd-slim1/`,
    `rd-slim2/`, `rd-wfat/`, `rd-wslim/`.
- Print slim vs web slim: pg-1 0.006147 … pg-8 0.001057 (the dedup
  difference showing between print and web; web is not deduped).

### Eye check — the fix itself

Installed print P2 flu paragraph, 200 dpi (`eye/installed-p2-flu-crop.png`):
reads "질병관리청 표본감시 기준 48주(11월 22~28일) 독감 의사환자 분율은
외래환자 1,000명당 48.2명이에요. 6주 연속 증가했어요. 유행 기준 12.9명의
약 3.7배예요. 학교와 직장, 가정 모두의 일상과 직결돼 있어요." — clean,
no overflow, no reflow damage.

## Sibling scope (read-only check, this edition ONLY fixed)

Old string `11월 23~29일` still present (1 occurrence in `content12.py`
each) in **core-ko** and 2 sibling ko editions: ko-nl, ko-pt.
Already fixed (new string, 1 occurrence each): ko-de, ko-en, ko-es,
ko-fr, ko-it, ko-ja (this fix), ko-ru, ko-zh-cn, ko-zh-tw. This agent
touched none of them. Sequencing is for the coordinator/parent (core-ko
last, in its own single commit touching NO W51 edition file).

## Files changed in the edition dir

`content12.py` (the one string); `2026-w51-ko-ja.text.md`,
`svg/p2-saenghwal.svg`, `cards/*.png`, `Lucerna-VOL8.pdf`,
`Lucerna-VOL8-web.pdf` (rebuilt/re-slimmed); this `FIX3-LOG.md`
(new). `FIX-LOG.md`, `FIX2-LOG.md`, proofread reports, `ABSTRACT.txt`,
`WEEKLY-KIT.md`, `svglib.py`, `bslib4.py`, `__pycache__` untouched
(except `__pycache__` regenerated by the builds, content-identical).
(`WEEKLY-KIT.md` still lists pre-fix PDF/text.md sizes + SHAs — known
stale measurement per round 1/2, not a defect. Note for the coordinator:
the KIT also still describes the installed print PDF as FAT 55.9 MB; it
is now the slimmed 901,857 B file. The KIT's recorded occlusion command
carries `--selftest`, which runs only the synthetic selftest and never
audits the SVGs — this fix ran the real audit (0 flags).)

## Unresolved / open items

1. Dedup render diff 0.0041–0.0058 on pages 1–7 exceeds the 0.0005 gate —
   same band, same adjudication as FIX2 (antialiasing-only, now with my
   own eye check on p1/p5/p7 added; numbers identical to FIX2 page for
   page). No action needed unless the coordinator wants more pages
   eye-checked.
2. The edition-local `textmd.py` does NOT reproduce the installed text.md
   format (see Build) — the fanout exporter that produced it is gone
   (scratch cleaned). The one-line text.md diff is the proof the installed
   file is correct; if a future fix needs a full re-export, the exporter
   must be recovered first (or the one-string method reused).
3. FAT print/web differ from the FIX2 FATs by −2 B / +3 B (font-subset
   compression nondeterminism); text layers are byte-identical except the
   one date line. No action needed.
4. Sibling scope above (core-ko + ko-nl + ko-pt still carry the wrong
   dates) — for the coordinator/parent to sequence; not this agent's job.
5. Nothing committed, pushed, staged, or published by this agent. The
   coordinator verifies the 4 SHAs, then dispatches the proofreader.
