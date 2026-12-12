# Proofread round 1 (independent) — W51 core-ko KDCA flu-date fix

Proofreader: independent, 2026-12-11/12. Audited against `FIX1-LOG.md`.
Scratch: `hidden_files/w51/scratch-core-ko-flu-proof-dec11/` (all logs/scripts/
renders there). No commit, no staging, no edition file touched, no
`run.py` in a scratch copy, no `append_answers.py`. Core content verified
only via `tools/freeze.py baseline`; the three-way check ran against the
freeze build-copy in scratch (repointed), never regenerating installed
outputs. Installed SHAs re-verified byte-for-byte at the end.

**Verdict: FINAL — 0 issues.**

## Installed files (re-measured, all match FIX1-LOG exactly)

| File | Bytes | SHA-256 |
|---|---|---|
| `2026-w51-ko-zh-cn.text.md` | 39,859 | `1ce5fd8ea6543c37fa52962a020c29ad82eb0c6e895acaf54e5aa78f51e1217f` |
| `Lucerna-VOL8.pdf` (print FAT) | 55,071,967 | `2bc346dc93f0d339caa58c346f860770b79e924b0087bc7278ed332587b8bbc5` |
| `Lucerna-VOL8-web.pdf` (slimmed) | 1,670,116 | `79c2f13669e0b41ecf769e97ebde544020546b1433f1feec71ad9994f0aa5314` |
| `ABSTRACT.txt` | 348 | `d49197cf824d75839722d3456cd048278e5e1ab13c7897375dd176658159b633` |
| `content12.py` | 20,678 | `bf866c3eb75aead9a8412364b77dcd5a7618fc6f78c34eff8e6832d12bc54dd2` |

Pre-fix copies in fix scratch re-hashed: text.md `25270e7a…` 39,859 B;
print `2ad68b31…` 55,071,970 B; web `d9a8c8c4…` 2,587,465 B;
content12.py `a77ab3c8…` 20,678 B — all match FIX1-LOG and WEEKLY-KIT.
FAT web intermediate `7ad8ed24…` 2,587,459 B; slim web in scratch is
byte-identical to installed web.

## The one change

- `content12.py` diff vs pre-fix: exactly line 172,
  `48주(11월 23~29일)` → `48주(11월 22~28일)`. Nothing else.
- text.md diff vs pre-fix: exactly one line (181), same substitution;
  39,859 B and 1,129 lines both sides. No `## Answers` heading;
  answers header tail (lines 1127–EOF) SHA-256
  `59672f808654c18b8dd4427466235f5eed0f1bae8a94337d02297cda52b60120`
  identical pre/post.
- Old string: 0 occurrences in build sources (`content*.py`, text.md,
  `svg/`, ABSTRACT). New string: exactly 1 in content12.py, 1 in text.md.
  (FIX1-LOG.md itself quotes the old string 5 times — see Discrepancies.)
- SVGs vs pre-fix: only `p2-saenghwal.svg` differs; 489,441 B both sides;
  exactly 2 differing bytes (offsets 5714, 5717), common-prefix/suffix
  middle `3~29` → `2~28`. Other 7 SVGs byte-identical. Cards: only p2
  differs (1,131,763 → 1,131,322 B); other 7 identical.
- Leakage scan (TO-FILL/TODO/FIXME in text.md + content sources): 0.

## Gates (independently re-derived)

- Freeze baseline post-fix: rc=0, **8/8** byte-identical
  (p1 `4e7d08a03c43cd75`, p2 `ce87560d20c190d9`, p3 `cbecb01837d50171`,
  p4 `be58f05faf13ba1e`, p5 `2f6c09f4b6779949`, p6 `b9587b1add706ce9`,
  p7 `c93ea30aab69b5f3`, p8 `383464e8d6210b96`); shipped SVGs unchanged
  by the run. Pre-fix 8/8 cannot be re-run now (source changed), but the
  saved pre-fix SVGs hash to the KIT record exactly (p2 `f5cf1c3c…`),
  consistent with the claimed pre-fix baseline.
- Build numbers from the three-way in-process rebuild (freeze copy):
  **TOTAL 150** (A2 50 / B1 73 / B2 27; by page 10/18/18/18/18/18/12/38;
  model 151 chars), **0 FLOW OVERFLOW, 0 HEAD TOO WIDE**; flow ends
  P1-headline 1761, P2-feature 716, P8-keys 2351 — as claimed.
- P8: `p8.py extract` **noted set 150/150 raw** — this is the correct
  count HERE: Q150's extracted key is the frozen `✓` marker
  (`keys["150"] == "✓"`), so it counts in the raw noted set; no
  adjudication-out is needed for this core (unlike sibling editions
  reading 149/150 raw). `compare` core-vs-itself: **CLEAN**,
  missing=[], extra_count=0, uncertain=[], keydiff=[].
- Three-way (registry vs P8 printed lines vs p8.py extract, run on the
  freeze build-copy): REG 150; P8 printed entries 150 (1–150);
  **keycheck missing=[] extra=[] mismatches=0**; p8.py-vs-REG key
  diffs 0. F5: 193 option segments, 24 compounds, **0 splits**.
  Build-copy SVGs byte-identical to installed afterwards.
- Occlusion: REAL audit on `core-ko/svg` (no `--selftest`): selftest OK
  (6 planted classes fired, controls silent), **0 flags**, rc=0.
- Boxtitle: **0 DEFECT / 0 OBSERVE / 0 marginal** (101 titles,
  1,073 body lines), rc=0.
- Spill: **0 SPILL, 406 OBSERVE** (56 boxes), rc=0.
- Line scan (own script, prefix vs installed SVGs): node counts
  1182/1038/1164/990/1126/1091/1042/1913 both sides; **1 text diff**
  (p2 node 43, y=537.38, `23~29` → `22~28`), **0 x diffs, 0 y diffs**.
  Kinsoku (visual lines grouped by y, structural `·`/`—` leaders
  excluded): **0 start / 0 end violations**, pre-fix and post-fix.
- Text identity (PyMuPDF): pre-fix vs new print and pre-fix web vs FAT
  web — identical except P2, delta exactly `'2':+1, '8':+1, '3':-1,
  '9':-1`. FAT web vs slim web identical all 8 pages; installed print
  vs installed web identical all 8 pages. Non-whitespace totals
  [2030, 2032, 2105, 1785, 2194, 1935, 1911, 5048] = 19,040, as claimed
  (with whitespace: 22,189 — same deltas).
- pdftotext: all five extractions 51,185 B; pre/post diff exactly one
  line (plain line 339, `-layout` line 132: `23~29일)` → `22~28일)`);
  FAT-vs-slim and print-vs-web byte-identical.
- P8 baseline: 8 pages, 1,339 spans, min font 9.975 pt, max body span
  y (excl. footer) 1889.04 pt — identical pre/post.
- Fonts: print = NotoSansCJKkr / NotoSerifCJKkr (Regular/Bold) +
  Newsreader16pt-Regular + UnifrakturMaguntia, no JP fonts. Web =
  LucernaNotoSansCJKKR / LucernaNotoSerifCJKKR (Regular/Bold) +
  LucernaNewsreader-Regular **and -Bold** + LucernaUnifrakturMaguntia.
  Web images: 6/6 JPEG, 0 Flate.
- check_core.py rc=0: gloss fails 0, P7 phrases 8/8 verbatim, orphans 0
  (log byte-identical to fix agent's). check_gloss.py: 16 misses,
  log byte-identical to fix agent's — the KIT-adjudicated false
  positives (instruction ×8, dictionary-vs-inflected ×1, wrap-split ×7).
- Web slim render diff (pdftoppm 100 dpi, FAT → slim): grayscale L
  (fix agent's method) pg-1..8 = 0.000275 / 0.000090 / 0.000067 /
  0.000117 / 0 / 0 / 0.000328 / 0.000063, **worst 0.000328 ≤ 0.0005
  PASS** — exact match to FIX1-LOG. Stricter RGB recomputation:
  worst 0.000391 (pg-1), also PASS.
- Eye check (own 150-dpi renders from installed print): P2 flu crop
  reads "질병관리청 표본감시 기준 48주(11월 22~28일) 독감 의사환자
  분율은 외래환자 1,000명당 48.2명이에요…" — correct dates, same wrap,
  no overflow; numbers intact (48.2 / 1,356 / 110.4). P1, P5, P7 clean,
  no overflow/occlusion/degradation. PASS.
- Scope: ko-nl untouched — text.md `eeb5e9e0…` 40,424 B, print
  `d17a97b2…` 577,739 B, web `a5b3d6ef…` 1,347,404 B, all matching
  FIX4-LOG; ko-nl freeze spot-check rc=0, **8/8** (p1 `4a86273a…`,
  p2 `0968a872…`, p3 `effff8f8…`, p4 `3d5f5075…`, p5 `50fcf6ae…`,
  p6 `20cdb4ff…`, p7 `41b93018…`, p8 `0ac40926…`), shipped SVGs
  unchanged by the run.

## Memory gate / render lock (this proofread)

Render-class steps were run through a gated wrapper: wait until
`free -m` available ≥ 500 MB AND both lock dirs empty, claim
`production/.render-lock/owner.txt`, run, remove only my own owner file.
Available-MB before/after: freeze-core 542/910; freeze-ko-nl 826/788;
checks-threeway 788/829; renderdiff-fat 776/752; renderdiff-slim
698/721; eye-render 790/644. All ≥ 500 at start; locks empty at end.
Read-only checks ran at lower available (219–532 MB recorded) — not
render steps. No cache dropping.

Fix agent's 2 disclosed memory-gate breaches (ko-nl freeze at 485 MB,
checks.py at 325 MB): process breaches only. Both outputs re-verified
clean here under clean gates (ko-nl freeze 8/8 at 826 MB; three-way
0 mismatches / 0 splits at 788 MB), so no product impact. FAT print/web
−3 B / −6 B vs build-3: text layers byte-identical except the date
line; font-subset nondeterminism, no action. Print PDF size accepted
as-is per task (excluded from commit).

## Discrepancies vs FIX1-LOG (all non-blocking, log wording only)

1. **p2 SVG length typo**: FIX1-LOG says "same file length 486,524";
   actual length is **489,441 B** on both sides. The 4-char middle
   (`3~29` → `2~28`) and 2-byte diff are correct.
2. **"0 occurrences anywhere" scope**: FIX1-LOG's "Old string
   `11월 23~29일`: 0 occurrences anywhere in core-ko (.py/.md/.svg)"
   is true for build sources but not literally for the directory —
   FIX1-LOG.md itself contains the old string 5 times (quoting the
   error). No shipped/build file contains it.
3. **Web font list incomplete**: FIX1-LOG lists "LucernaNewsreader"
   without weights; pdffonts shows both LucernaNewsreader-Regular and
   LucernaNewsreader-Bold. Print Newsreader is Newsreader16pt-Regular.
4. **Render-diff method unstated**: FIX1-LOG's per-page numbers are
   grayscale-L means; under RGB the worst page is pg-1 at 0.000391
   (not pg-7 0.000328). Both pass the 0.0005 gate.

No other discrepancies. The week-49 restatement (1,356 → 1,361) was not
flagged, per task — open item for the parent.

## Verdict

**Verdict: FINAL — 0 issues.**
