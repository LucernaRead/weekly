# FIX2-LOG — W51 ko-zh-tw per-layer CJK font correction (Method A, target TC) + KDCA week-48 date fix, COMBINED (2026-12-10/11)

Fix agent: fix-ko-zh-tw-dec10. Applies the PROVEN Method A per-layer font
method from the Phase 2 ko-ja proof
(`scratch-phase2-ko-ja-proof-dec10/METHOD.md`) to this edition: Korean core
text stays in KR fonts, the Traditional Chinese reader layer moves to TC
fonts (TTC index 3). AND fixes the KDCA week-48 date error in the same pass
(one-string in-map change, ko-fr / ko-zh-cn FIX4 pattern). Single correction
commit later; the two fixes are not split. No commit / push / staging /
`insert.py` / `index.json` / `weekly-direct` contact by this agent. No
proofreader dispatched (coordinator does that after verifying the SHAs and
font evidence in this log). Scratch:
`hidden_files/w51/scratch-correction-ko-zh-tw-dec10/`.

## Pre-fix verification (2026-12-11 ~01:2x UTC, before any edit)

Four SHAs + sizes from the edition dir, all matching the brief exactly:

| File | SHA-256 | Size |
|---|---|---|
| `2026-w51-ko-zh-tw.text.md` | `7dacb6823b56b0af593e55c9b1e55d33bb9a90395d3f8d110d0fae916397ec17` | 39,859 B |
| `Lucerna-VOL8.pdf` (print, FAT) | `5ea418cb3aa0a6af6b4fc5b3c3f9c3aeb33632808e20d0d4aab066057b4b9265` | 55,119,113 B |
| `Lucerna-VOL8-web.pdf` (slimmed 2026-12-09) | `0c8b0c939782b2d8f1280ce43299db0a961eb75729c7bc9e2cb0c6f3cf85b0c5` | 2,695,507 B |
| `ABSTRACT.txt` | `abd5ea3285fe8a3b5452a92ceb3298f22d73173a0139512a695d15cafffae69e` | 377 B |

Pre-fix `pdffonts` on both published PDFs: KR-only CJK faces (31 faces each:
`NotoSansCJKkr` / `NotoSerifCJKkr`, Regular+Bold; web:
`LucernaNotoSansCJKKR` / `LucernaNotoSerifCJKKR`). 0 TC / 0 JP / 0 SC faces.
Full listings saved in scratch: `pdffonts-print-pre.txt`,
`pdffonts-web-pre.txt`.

Sweep count reproduced exactly (same logic as
`scratch-cjk-font-sweep-dec09/final_counts.py`, ko-zh-tw only):
**335 wrong-glyph occurrences / 107 distinct chars** in the reader layer
(KR→TC differing set), top chars 處 16、電 16、產 13、結 12、號 12、說 11、
級 10、週 10、詞 9、寫 8、譯 8、復 8. Script: `repro_sweep.py`, log
`repro_sweep.log`, `repro_sweep.json`. The sweep's "core layer" residual
(1,902 occ / 381 distinct) is its lower-bound estimator's remainder, NOT
evidence of Korean Hanja — see the census below (same caveat as METHOD.md
§2(c) for ko-ja).

Pre-fix text baseline (PyMuPDF per-page non-whitespace character
multisets, published print): 19,040 chars total, per page
[2030, 2032, 2105, 1785, 2194, 1935, 1911, 5048] — identical counts for
the published web PDF. Saved as `published-print.pdf.multiset.json` /
`published-web.pdf.multiset.json` in scratch.

## Census gate (PASSED — Method A applies)

Dynamic rendered-text census (`census.py`, original svglib, scratch build;
`census.json`, `census_per_file.json`, `han_lines` in `census.log`):

- **2,439 Han occurrences / 508 distinct chars rendered**; kana 0,
  Hangul 9,647.
- Han by (file, kind): P1–P7 (`content12/34/56/7.py`) — **all sans**
  (265+249+271+228 = 1,013), **0 serif Han**; P8 (`content8.py`) — sans 80
  + **serif 1,346** (Chinese answer keys). So the Korean core (P1–P7
  serif) has **0 Han**; all Han is reader-layer Chinese.
- TC cmap coverage: **0 missing** in all 4 TC cmaps (serif/sans,
  regular+bold, TTC index 3). 301 distinct rendered Han chars are in the
  KR–TC differing set (1,359 occurrences).
- Source-literal scan (AST, all 465 Han-containing literals in
  `content*.py` + `bslib4.py`; `source_literal_scan.txt`): 82 mixed
  literals are all Korean-word + Traditional-Chinese-gloss pairs
  (separated by U+3000 / `·` / `＝` / `=`); 4 "suspicious" are Chinese
  grammar notes quoting Korean verb forms (e.g.
  `이기다的過去式이겼어요` — the 的 is a Chinese particle, not Korean
  Hanja; same class as ko-zh-cn FIX3); the other 379 are pure Chinese
  reader strings; `bslib4.py`'s 5 are Chinese masthead/labels.
  **Zero Korean Hanja.** (`content56.py:32` `운세 運勢` reads correctly in
  source; an earlier log display showed replacement chars — display
  artifact only, bytes verified U+904B U+52E2.)

Gate verdict: core Han = 0, all Han is reader-layer Chinese — Method A
(per-character Han → TC) is correct; no Method C territory.

## The KDCA date fix (one string, in-map, applied first)

- Shipped text (`2026-w51-ko-zh-tw.text.md:181`, `content12.py:172`,
  printed P2 text layer): "질병관리청 표본감시 기준 48주(11월 23~29일)
  독감 의사환자 분율은 외래환자 1,000명당 48.2명이에요."
- Correct: KDCA surveillance weeks run Sunday–Saturday; week 48 of 2026
  is **11월 22~28일**. Verified before editing: `date -d` (Asia/Seoul):
  2026-11-22 Sunday, 2026-11-28 Saturday; 2026-11-23 Monday,
  2026-11-29 Sunday. (Same sources as ko-zh-cn FIX4: Busan Institute
  "2026년 48주차(2026.11.22. ~ 2026.11.28.)"; KDCA week-48 report Dec 3;
  week 47 = Nov 15–21.)
- `content12.py:172` only, via Python replacement (asserted count 1
  before, 0 after): `48주(11월 23~29일)` → `48주(11월 22~28일)`.
- After editing: old string 0 occurrences in all `.py`, `text.md`, both
  PDF text layers, and `svg/`; new string exactly 1 occurrence in each.
  No exercise answer depends on it. This edition ONLY; core-ko and
  siblings untouched (old string still present in core-ko + 8 ko
  siblings; ko-fr and ko-zh-cn already fixed — sequencing is for the
  coordinator).

## The exact svglib.py change

`svglib-tc.py` in scratch, built from the proof's `build/svglib.py` by a
mechanical JP→TC transform (`_jp_index` → `_tc_index` returning 3,
`serif_jp`/`sans_jp` → `serif_tc`/`sans_tc`, `Noto…CJK JP` →
`Noto…CJK TC`, comments reworded to Traditional Chinese with this
edition's census numbers 2,439/508 and P8-keys note). The transform was
reviewed line by line: `diff` vs the pre-fix original is exactly the ~35
-line routing change described in METHOD.md §4 — nothing else. Saved in
scratch: `svglib-diff.txt` (reviewed), `svglib-orig.py` (pre-fix copy),
`svglib-applied-diff.txt`.

What the change does (METHOD.md §4, target TC): `_tc_index()` mirrors
`_kr_index` (TTC index 3 = TC; fallback 3, `_kr_index` fallback verified
still `return 0`); TC cmaps `serif_tc`/`serif_tc_b`/`sans_tc`/`sans_tc_b`;
`_is_han(cp)` (U+3400–U+4DBF, U+4E00–U+9FFF, U+20000–U+2A6DF);
`_FAMILY` / `_PATH` / `_IDX2` rows for the TC classes; two `_char_font`
insertions (serif branch after the Newsreader check, sans branch before
the final KR check) routing Han to the TC face when present in the TC
cmap, falling through to KR otherwise. Hangul / Latin routing unchanged.
No other source file changed. `ABSTRACT.txt` was NEVER re-exported (no
`append_answers.py` anywhere — the installed text.md has NO Answers
appendix; the textmd.py-only export was used, see below); its mtime is
still 2026-12-08.

Import probe (tools venv, PIL; `probe.log`, `probe2.log`) after applying:
語 / 版 / 欄 / 月 → `serif_tc` / `sans_tc` in both kinds and both
weights; 한 / 서 stay KR; `A` / `1` stay Newsreader; 。 stays KR; Han
width 28.0 at 28pt (= 1em, same as KR); Hangul pixel-identical TC vs KR
(sum|diff| = 0 for 한 서 울 가, both families). `_TC` indices all 3,
`_IDX` all 1.

## Build

- Memory gate (parent decision: `available` ≥ 500 MB): 1,145 MB at
  start; 1,093 MB at lock claim; 1,064 MB before `render.py`; 1,020 MB
  after render; 861 MB before `webpdf.py` — never below the gate, no
  polling needed, no cache dropping.
- Render lock `/home/hatch/workspace/weekly-git/production/.render-lock/`:
  free at claim; claimed 2026-12-11T01:30:00Z (`owner.txt` =
  `fix-ko-zh-tw-dec10 2026-12-11T01:30:00Z`); released ~01:33 UTC by
  removing only my own `owner.txt` (lock dir left in place). No fr agent
  was waiting.
- `run.py` (tools venv): rc=0, **TOTAL 150** (A2 50 / B1 73 / B2 27; by
  page 10/18/18/18/18/18/12/38), 0 FLOW OVERFLOW, 0 HEAD TOO WIDE. Log:
  `run.log`.
- `render.py`: rc=0, print FAT 55,180,934 B. Log: `render.log`.
- `webpdf.py svg <scratch>/web-fat.pdf` (default `--page-px 1400`;
  FAT web written to scratch, not the edition dir, per the
  "tmp web PDFs only in scratch" rule): rc=0, 2,750,527 B, 51,149 text
  bytes; TC subsets built alongside KR (`LucernaNotoSansCJKTC` /
  `LucernaNotoSerifCJKTC`). Log: `webpdf.log`.
- FAT print SHA `410d7005f69fbc9f6cbc7ce23a4f876a3cc311cb3354732673c5640149bd880b`
  (55,180,934 B). FAT web SHA
  `98d3b053256521f1872e56f47686373e2937c0f5f27ea10b8aab404c2eaca890`
  (2,750,527 B). Saved in scratch as `print-fat.pdf` / `web-fat.pdf`.
- `text.md` re-export: `textmd.py <edition> 2026-w51-ko-zh-tw
  <scratch>/text-new.md "<title>"` (title WITHOUT the leading `# ` —
  the first attempt passed `# ...` and produced a doubled `##` on line 1;
  that file was discarded, the bare-title export installed). Then
  installed. `diff` vs pre-fix: exactly **one line changed, line 181**
  (`23~29일` → `22~28일`); 39,859 B both sides; 0 "Answers" lines; ends
  with the 「每題附一句中文簡析」 line. No `append_answers.py` run.

## Slim

Print (target < 1 MB, text layer byte-identical):
- `tools/jpeg_passthrough.py print-fat.pdf <edition> print-slim1.pdf`
  (A4 × 150 PPI, q80): 55,180,934 → 8,995,736 B; 6 images swapped, 0
  skipped. Log: `jpeg-print.log`.
- `tools/font_dedup.py print-slim1.pdf print-slim2.pdf`: 8,995,736 →
  962,633 B. Merged 7 families (Sans KR Reg+Bold, Sans TC Reg+Bold, Serif
  KR Reg+Bold, Serif TC Regular); Serif TC Bold has 0 subsets — there is
  no bold serif Han in this edition (same as the ko-ja proof FAT). Pages
  with CJK remapped: 8/8. Log: `fontdedup-print.log`.
- Installed as `Lucerna-VOL8.pdf`.

Web (Flate → JPEG q80 at current dimensions, per the 2026-12-09 published
SLIM-LOG precedent — `flate_to_jpeg.py`, not `jpeg_passthrough.py`, so web
images keep their dimensions):
- `tools/flate_to_jpeg.py web-fat.pdf web-slim.pdf --quality 80`:
  2,750,527 → 1,833,184 B; 6/6 images swapped, 0 skipped. `pdfimages
  -list`: all 6 `enc jpeg`, 0 Flate. Log: `flate-web.log`.
- Installed as `Lucerna-VOL8-web.pdf`.

## Post-fix verification

### Four SHAs + sizes (installed files; scratch copies hash identically)

| File | SHA-256 | Size |
|---|---|---|
| `2026-w51-ko-zh-tw.text.md` | `6878cab1ee0612f4fc9718d4f6d4c3531ea0061696c9872c4c8d02635e19d338` | 39,859 B |
| `Lucerna-VOL8.pdf` (print, slimmed) | `3fc12cdee779fe40aa3f65f0d345af02e2cef0dd1c1f623de4493f7d31fb6bd5` | 962,633 B |
| `Lucerna-VOL8-web.pdf` (slimmed) | `78ae3199d87ad2554b37d57b86ed922def5d19bc91db8834c73eff2a46296209` | 1,833,184 B |
| `ABSTRACT.txt` | `abd5ea3285fe8a3b5452a92ceb3298f22d73173a0139512a695d15cafffae69e` | 377 B (unchanged) |

### pdffonts — BOTH TC and KR faces on both PDFs

FAT face counts (identical on print and web FAT): Sans TC Regular 8,
Sans TC Bold 8, Serif TC Regular 1, Serif TC Bold 0, Sans KR Regular 8,
Sans KR Bold 8, Serif KR Regular 8, Serif KR Bold 7. **0 JP, 0 SC faces**
on either PDF.

Installed print (merged subsets, all embedded+subset): `NotoSansCJKtc-
Regular`, `NotoSansCJKtc-Bold`, `NotoSerifCJKtc-Regular`,
`NotoSansCJKkr-Regular`, `NotoSansCJKkr-Bold`, `NotoSerifCJKkr-Regular`,
`NotoSerifCJKkr-Bold` (+ Newsreader, UnifrakturMaguntia). Full list:
`pdffonts-print-post.txt`. No `NotoSerifCJKtc-Bold` — 0 glyphs, same as
the ko-ja proof.

Installed web (per-page subsets, all embedded+subset):
`LucernaNotoSansCJKTC` ×16, `LucernaNotoSerifCJKTC` ×1,
`LucernaNotoSansCJKKR` ×16, `LucernaNotoSerifCJKKR` ×15 — counts
identical to the FAT web. Full list: `pdffonts-web-post.txt`.

### Pixel / glyph check (authoritative method, `pixel_check_authoritative.py`)

Reused the proof's script, repointed to TC (index 3) vs KR (index 1):
PUB = saved published print, PROOF = installed slimmed print. Targets:
20 KR–TC differing chars ranked by 100pt pixel diff (serif+sans;
`pixel_select.py`, `pixel_targets.json` — rendered Han 508 distinct,
301 in the differing set). Final table: **20 rows, 20/20 vote TC in the
fixed print, 20/20 vote KR in the published print** (e.g. 譯 sans 23/23
TC; 感 serif 14/14 TC; 週 serif 8/8 TC; 繁 sans 8/8 TC; 區 serif 2/2
TC). Full table: `pixel_check.json`, `pixel_check.log`. ("PROOF all TC:
True | PUBLISHED all KR: True".) Two rows have a single dissenting
instance on the per-instance vote (譯 sans proof 22/23, 翻 sans pub
1/4) — the verdict uses the mean, per the authoritative method, and
both means are decisive.

Span-font census on the FAT print and the installed slim print
(`span_census.py`, PyMuPDF): **all 2,439 Han chars sit in TC spans, 0
in KR spans** (Sans TC Regular 921, Sans TC Bold 172, Serif TC Regular
1,346). KR faces now carry only Hangul/punctuation.

SVG font-family census: new SVGs — Newsreader 5,115 (= published),
Sans TC 361, Serif TC 370, Sans KR 719, Serif KR 3,286 (published: Sans
KR 834, Serif KR 3,596; element counts grew only by run-splitting).

### Text identity (PyMuPDF per-page character multisets)

- New FAT print vs published: IDENTICAL on p1, p3–p8. P2 total
  unchanged (2,032); the ONLY delta is exactly the fix:
  `'9': 8→7, '8': 27→28, '3': 19→18, '2': 92→93` (one '3'→'2', one
  '9'→'8'). Log: `multiset.log` (via `compare_multiset.py`).
- Slimmed print vs FAT print: IDENTICAL all 8 pages.
- Installed web vs installed print: IDENTICAL all 8 pages.
- `pdftotext` FAT print vs slimmed print: **byte-identical**; FAT web
  vs slimmed web: **byte-identical**.

### Line-break scan

New SVGs vs published SVGs (`line_scan.py`, `line-scan.json`): **1,202
lines both sides, 1 text diff (the date string, P2 y=537.4:
`23~29일) 독감 의사환자 분율은` → `22~28일) 독감 의사환자 분율은`),
0 y diffs, 0 x diffs** — zero layout shifts (expected: Han advances
are 1em in both faces). **No new layout violations, no moved lines.**
Element counts differ only by run-splitting (e.g. P8 1,913 → 1,985 text
elements).

### P8 gate

`tools/p8.py extract` (150/150 noted) + `compare` vs core-ko:
**CLEAN, missing=[] extra_count=0, keydiff=[138, 139]** — identical to
the fanout FIX-LOG reference (legitimate SC→TC script diffs). Logs:
`p8-extract.log`, `p8-compare.log`, `p8-compare.json`. P8 last body span
y=**1889.04 pt** (footer hline 1935 pt, ~46 pt clear); min answer font
**9.975 pt** (floor 9.75 pt). 8 pages. Log: `p8-lastline.log`.

### Freeze diff + three-way + occlusion + boxtitle (re-run, all green)

- `tools/freeze.py diff` (core-ko → edition SVGs): TOTAL added CJK
  **838** (per-page 40/66/61/47/55/48/69/452), added Latin 0 — the
  per-char added set is **byte-identical to the pre-fix published
  build's freeze diff** (`freeze-diff-pref.json` vs `freeze-diff.json`:
  same `cjk_added_total` dict, same totals; only the per-page string
  chunking differs, from run-splitting). The added chars are all
  Traditional forms the core's Simplified glosses lack (週 譯 註 語 頁
  韓 電 兩 場 處 …), including 延:1 from the deliberate P6 fix
  (「延期、暫緩」 vs core 「猝期、暫缓」). Logs: `freeze-diff.json` /
  `freeze-diff.log`.
- Three-way check (`three_way_check.py`, registry dumped from the fixed
  build): (a) registry vs core 147/150, diff=[138, 139, 150] (legitimate
  SC→TC script diffs — same as the fanout FIX-LOG); (b) registry vs
  printed keys 150/150; (c) noted set edition 150/150, core 150/150.
  Q150 printed key `✓`. Log: `three-way.log`.
- Occlusion audit: selftest OK (all 6 planted classes fired, clean
  controls silent); **0 flags** on the edition SVGs. Logs:
  `occlusion.json` / `occlusion.log`.
- Boxtitle check: **0 DEFECT, 0 OBSERVE, 0 marginal** (111 titles, 1181
  body lines — identical counts to ko-zh-cn FIX3). Log: `boxtitle.log`.
- `check_core.py`: rc=0. `check_gloss.py`: 16 misses — the SAME 16 as
  ko-zh-cn rounds 3/4, each already adjudicated a false positive
  (wrap-split / instruction strings). Logs: `check_core.log`,
  `check_gloss.log`.

### Render diffs (pdftoppm -r 100, mean |diff| / 255, per page)

- Web slim (FAT web → slimmed web): pg-1 0.000275, pg-2 0.000090,
  pg-3 0.000067, pg-4 0.000117, pg-5 0.000000, pg-6 0.000000,
  pg-7 0.000328, pg-8 0.000063. **Worst 0.000328 ≤ 0.0005 — PASS.**
- Print jpeg step (FAT → slim1): pg-1 0.002154, pg-2 0.000568,
  pg-3 0.000396, pg-4 0.000647, pg-5 0.000000, pg-6 0.000000,
  pg-7 0.000241, pg-8 0.000292. The pg-1 diff is entirely in the
  bottom-left quadrant (the lead photo, 0.008615 there, 0.0000 in the
  other three quadrants) — the prescribed A4 × 150 PPI downscale of the
  lead photo; text untouched (0.0000 outside the photo). Identical
  numbers to ko-ja FIX2 / ko-zh-cn FIX3.
- Print dedup step (slim1 → slim2): pg-1 0.004914, pg-2 0.004848,
  pg-3 0.005786, pg-4 0.004088, pg-5 0.005151, pg-6 0.005088,
  pg-7 0.004607, pg-8 0.000734. **These exceed the 0.0005 gate, in the
  same range as ko-ja FIX2 (0.0041–0.0058) and ko-zh-cn FIX3 (same
  numbers to ~4 decimals).** Adjudication, with my own evidence (not
  asserted):
  - No positional shift: ±1px shift tests all score worse (pg-3:
    0.0119–0.0236 vs 0.0058 unshifted; pg-5: 0.0124–0.0235 vs 0.0052).
    Log: `dedup-adjudicate.log`.
  - Total ink conserved: pg-3 mean gray 231.4838 (slim1) vs 231.4832
    (slim2) — a 0.0006-gray-level difference; pg-5 233.3584 vs 233.3579
    (0.0005); pg-1 226.8751 vs 226.8752 (0.0001); pg-7 216.3491 vs
    216.3489 (0.0002).
  - Diff is edge antialiasing only: 2.1–2.5% of pixels differ by >10,
    max 155, only ~2.9–3.6% of pixels differ at all; text extraction
    identical (multiset + `pdftotext` byte-identical).
  - Eye check at 200 dpi (`eye/slim1-p2-2.png` vs `eye/slim2-p2-2.png`,
    `eye/slim1-p3-3.png` vs `eye/slim2-p3-3.png`): identical — same
    text, same TC glyphs (譯註 boxes visible), no missing/blank glyphs,
    no visible change. P3 is the worst-diff page.
  - **Open item for the coordinator:** the dedup render diff is above
    the gate, in the same range as ko-ja FIX2 and ko-zh-cn FIX3; the
    evidence says antialiasing-only, but the coordinator may want an
    independent eye check on more pages before publishing.

### Eye check — the fix itself

Installed print P2 flu paragraph, 200 dpi (`eye/slim2-p2-2.png`):
reads "질병관리청 표본감시 기준 48주(11월 22~28일) 독감 의사환자 분율은
외래환자 1,000명당 48.2명이에요." — clean, no overflow, no reflow damage.
TC glyphs visible in the 譯註 boxes (蔓延、擴散、疑似患者、標準；疫苗、
接種、通風；預覽、退稅、扣除）.

## Sibling scope (read-only check, this edition ONLY fixed)

Old string `11월 23~29일` still present (1 occurrence in `content12.py`
each) in **core-ko** and the other ko siblings (ko-de, ko-en, ko-es,
ko-it, ko-ja, ko-nl, ko-pt). ko-fr and ko-zh-cn already fixed. This agent
touched none of them. Sequencing is for the coordinator/parent.

## Files changed in the edition dir

`content12.py` (the one date string); `svglib.py` (Method A TC routing);
`2026-w51-ko-zh-tw.text.md` (re-exported, 1 line changed);
`svg/*.svg` (all 8 regenerated — font-family routing only, plus the P2
date string); `cards/*.png`, `Lucerna-VOL8.pdf`, `Lucerna-VOL8-web.pdf`
(rebuilt + slimmed); this `FIX2-LOG.md` (new). `FIX-LOG.md`,
proofread reports, `ABSTRACT.txt`, `WEEKLY-KIT.md` untouched.
(`WEEKLY-KIT.md` still lists pre-fix PDF/text.md sizes + SHAs — known
stale measurement, not a defect.)

## Scratch

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-correction-ko-zh-tw-dec10/`
— `svglib-diff.txt`, `svglib-orig.py`, `svglib-tc.py`,
`svglib-applied-diff.txt`, `text-pre-fix.md`, `print-pre-fix.pdf`,
`web-pre-fix.pdf`, `ABSTRACT-pre-fix.txt`, `svg-pre-fix/` +
`svg-pre-fix-shas.txt`, `published-*.pdf.multiset.json`,
`pdffonts-*-pre.txt`, `pdffonts-*-fat.txt`, `pdffonts-*-post.txt`,
`census.py` / `census.json` / `census.log` / `census_per_file.py` /
`census_per_file.json` / `census_per_file.log`,
`source_literal_scan.py` / `source_literal_scan.txt`,
`repro_sweep.py` / `repro_sweep.log` / `repro_sweep.json`,
`probe.log`, `probe2.log`, `run.log`, `render.log`, `webpdf.log`,
`textmd.log`, `text-new.md`, `print-fat.pdf`, `web-fat.pdf`,
`print-slim1.pdf`, `print-slim2.pdf`, `web-slim.pdf`,
`jpeg-print.log`, `fontdedup-print.log`, `flate-web.log`,
`p8-extract.json/log`, `p8-compare.json/log`, `p8-lastline.log`,
`freeze-diff.json/log`, `freeze-diff-pref.json`,
`occlusion.json/log`, `boxtitle.log`, `registry.json`, `dump_reg.py`,
`three_way_check.py` / `three_way.log`, `line_scan.py` /
`line-scan.json` / `line-scan.log`, `multiset.py`,
`compare_multiset.py`, `span_census.py` / `span-census.log` /
`span-census-fat.log`, `pixel_select.py` / `pixel_targets.json` /
`pixel_targets.log`, `pixel_check_authoritative.py`,
`pixel_check.json` / `pixel_check.log`, `render_diff.py` /
`render_diff.log`, `dedup_adjudicate.py` / `dedup-adjudicate.log`,
`rd/`, `eye/`, `check_core.log`, `check_gloss.log`, `build/` (scratch
build copy with the ORIGINAL svglib, census SVGs).

## Unresolved / open items

1. Dedup render diff 0.0041–0.0058 on pages 1–7 exceeds the 0.0005 gate —
   same numbers, same adjudication as ko-ja FIX2 and ko-zh-cn FIX3
   (antialiasing-only, now with my own shift tests + eye check on p2/p3).
   No action needed unless the coordinator wants more pages eye-checked.
2. No `NotoSerifCJKtc-Bold` face in either PDF (0 bold serif Han glyphs
   in this edition) — same as the ko-ja proof; not a defect.
3. Sibling scope above (core-ko + 7 ko editions still carry the wrong
   dates) — for the coordinator/parent to sequence; not this agent's job.
4. Nothing committed, pushed, staged, or published by this agent. The
   coordinator verifies the 4 SHAs and font evidence, then dispatches the
   proofreader.
