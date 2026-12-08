# FIX LOG — W51 en-zh-cn E1–E4 cascade fix + stale KIT:81 deletion (build 4)

Edition `2026-w51-en-zh-cn` (English target × Simplified Chinese reader,
VOL.8). This edition was already PUBLISHED with the old E1–E4 wording;
this is a CORRECTION build. Cascade fix agent, 2026-12-08. Source:
core-en build 7 (FIX-LOG.md builds 5–7) + the already-cascaded
published sibling `2026-w51-en-de` (FIX-LOG.md, build 3). Every fixed
line was verified byte-identical to BOTH core build 7 and en-de before
rebuilding; core and en-de agreed on all four fixes. Nothing committed
or pushed. No other content changed. P7 untouched except the two E1
text changes (golden sentence + Q102 stem); no orphan fix needed or
applied — P7 was clean.

## Pre-fix state (verified on disk before editing)

- Print PDF 17,480,798 B, sha256
  `f24b71fca918de41cfba69cde67fc4695db5c73e8120e7d33760376ffffd3049`
  (the published build); web PDF 2,065,294 B, sha256
  `21505834fc9954650caa0942a948caba339560a231d42a2ed1df1fd03f64c328`;
  text.md 50,369 B, sha256
  `98589a629291025033cce064f12f5f25b6dc95398a16227a4afb9d3f973e7c3a`;
  ABSTRACT.txt 331 B, sha256
  `6304d299fb8eb7d0fddbe4d1eeae99e7beed68581012e0f949c007fe6b755a5a`.
- Old wording present: "three days apart" + "Two films, three days"
  (content34.py:17 ×2, content7.py:52, content7.py:69), "三天内上映"
  (ABSTRACT.txt), "Josh Tongue comes in, and Mark Wood is out with a
  knee injury." (content34.py:106), "played under lights — and the
  evening session" (content34.py:117), "That is double the 750,000"
  (content56.py:17).
- Published FINAL (proofread-round1-independent.md, 0 issues) predates
  this cascade; a FRESH full independent proofread (round 3) is
  required after this fix — the coordinator dispatches it separately.

## The four fixes (content files only; exec Python replacements, 1 occurrence asserted each)

### E1 — "three days" → "two days" (5 places, incl. ABSTRACT)

- `content34.py:17` lede: `Two of the biggest films of the year open
  three days apart.` → `... open two days apart.`
- `content34.py:17` same-paragraph closing sentence: `Two films, three
  days — and one very busy cinema.` → `Two films, two days — and one
  very busy cinema.`
- `content7.py:52` golden sentence: `Two films, three days — and one
  very busy cinema.` → `Two films, two days — and one very busy
  cinema.`
- `content7.py:69` Q102 stem: `“Two ___, three days — and one very busy
  cinema.”` → `“Two ___, two days — and one very busy cinema.”`
  (Q102 key `films` unchanged; `instr="填空"` unchanged.)
- `ABSTRACT.txt`: `两部大片三天内上映` → `两部大片两天内上映`.
- All five fixed lines byte-identical to core build 7 / en-de
  (content34.py:17, content7.py:52 verified with `diff` line by line;
  content7.py:69 stem text identical, `instr` differs legitimately:
  填空 vs Fill in / Einsetzen).

### E2 — Ashes paragraph, whole-sentence replacement (content34.py:106)

- Old: `England have made one change: Josh Tongue comes in, and Mark
  Wood is out with a knee injury.`
- New: `England have made one change: Josh Tongue comes in for Gus
  Atkinson. Mark Wood is already out of the rest of the series with a
  knee injury.`
- Byte-identical to core build-7 line 106 and to en-de line 106
  (verified with `diff`). Full-sentence replacement per the
  coordinator ruling 2026-12-07 19:41–19:43 UTC — no partial edit.

### E3 — WHY ADELAIDE? box (content34.py:117)

- Old: `The third Test is played under lights — and the evening session
  is the hardest time to bat.`
- New: `The third Test is played in daylight, with a red ball — and the
  first session, in the Adelaide heat, is the hardest time to bat.`
- Byte-identical to core build-7 line 117 and to en-de line 117.

### E4 — ban paragraph (content56.py:17)

- Old: `That is double the 750,000 it reported at the end of June.`
- New: `That is more than double the 750,000 it reported at the end of
  June.`
- Byte-identical to core build-7 line 17 and to en-de line 17.

### Old wording sweep after the fix

- `three days` / `under lights` / `evening session` /
  `That is double the` / `comes in, and Mark Wood` / `三天`: 0× across
  all content*.py + ABSTRACT.txt + the rebuilt .text.md + both PDF
  text layers (raw and -layout).

## Stale KIT:81 line — deleted

- Deleted line (WEEKLY-KIT.md:81, the only line removed):
  `("获奖者将于付印前补填"), P7 glosses/bridges/drills/clinic notes,`
- Why stale: the line sits inside the "Translated into Simplified
  Chinese" list and claims the TO-FILL-adjacent furniture line was
  translated as "获奖者将于付印前补填". That string exists NOWHERE on
  disk except in that KIT line itself — 0× in every content*.py, in
  the .text.md, in ABSTRACT.txt, and 0× in the fan-out translation
  map (`scratch-fanout-en-zh-cn-dec07/map.json`). The actual TO-FILL
  box bodies in this edition are byte-identical English to the core
  ("The winner will be filled in here before printing."), as the
  KIT's own "Kept English" section states ("TO-FILL box bodies"). The
  sibling en-de KIT carries no equivalent line. The claim was never
  true; deleting the line removes a false record, nothing else.
- Consequence (flagged, not silently fixed): deleting only that line
  leaves the preceding line 80 ending with the dangling phrase
  "the TO-FILL-adjacent furniture line" before the "Readers' Corner
  promise" item. Only line 81 was deleted, per the brief; trimming
  the dangling phrase on line 80 is left for the coordinator to
  decide.

## Dependency check (before editing)

No exercise key or stem depends on the four fixed passages: the
registry (150 entries, re-dumped from the edited sources) contains no
"three days", "Tongue", "Wood", "Atkinson", "under lights" or
"double"; Q102 unchanged —
`{"n": 102, "page": 7, "level": "A2", "type": "补全金句",
"key": "films", "note": "films = 在电影院"}`. The only other
"750,000" hits are quiz options (option figures, untouched). P5 MCQ
keys are letters; the E4 key uses the number, not the word "double".

## Rebuild (build 4)

- `run.py` run in a scratch copy only (`scratch-fix-en-zh-cn-e14/
  build/`), never in the edition dir; edition SVG hashes verified
  unchanged after that run (8/8 pre-fix hashes) before copying.
- `run.py`: rc=0, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO
  WIDE; TOTAL 150; MODEL 99 words. Flow ends identical to build 3
  (P1-headline 1756/1828; P1-countries 2264/2300; P1-quiz 2487/2560;
  P2-feature 358/1540; P2-ex 2231/2560; P3-main 1665/2560; P3-col3
  1594/2560; P4-main 1345/2560; P4-col3 1535/2560; P5-main 1345/2560;
  P5-col3 1656/2560; P6-main 2287/2560; P6-col3 1199/2560; P7-main
  1787/2560; P7-col3 1877/2560; P8-battery 1269/1555; P8-keys
  2571/2560).
- `dump_reg.py` (scratch copy): registry 150; by page
  10/17/18/18/18/18/12/39; by level A2 58 / B1 68 / B2 24; types
  unchanged. NOTE: `dump_reg.py` hardcodes its output path to the
  fan-out scratch `registry.json`, so this run overwrote that file
  with the post-fix registry. The post-fix registry is verified
  identical in counts and keys (no key or note contains any fixed
  string; Q102 key `films` unchanged), so no pre-fix record was
  lost — but the overwrite is recorded here for the record.
- Text export re-generated from the edited sources: 50,455 bytes
  (was 50,369; +86 = E2 +47, E3 +37, E4 +10, E1 −8 across the four
  "three"→"two" sites). Diff vs pre-fix text.md is exactly 6 lines
  (E1 lede, E2, E3, E4, golden sentence, Q102 stem), nothing else.
  Registry keydiff vs core [150] (translated Q150 label, as before).
- SVG hashes vs pre-fix: ONLY p3-culture.svg (e0430512… →
  77747ca8…), p4-sport.svg (88203522… → dc922f6d…), p5-youth.svg
  (2ffd5599… → 0a0b009e…) and p7-lang.svg (4947e14f… → c1e0012b…)
  changed; p1/p2/p6/p8 byte-identical. The four changed SVGs were
  copied from the scratch run into the edition `svg/` dir (the
  render step reads `svg/` only). Text-node diff of the changed
  SVGs vs pre-fix shows exactly the four fixes plus re-wrapping,
  nothing else.
- P7 geometry (from the new SVG, verified pre/post identical): the
  8th golden sentence is whole in the middle column (lines
  y=2349.30 / 2382.67, attribution y=2437.04, THE DRILLS y=2493.64).
  No orphan, no spacing fix needed or applied.
- Render lock: driver queued through the `fix-ru-en-palladium`
  holder (owner pid 27831, claimed 06:32:09Z; that pid was dead by
  ~06:34 with no render process running, but the lock was only
  ~3 minutes old — under the 30-minute stale rule — so it was NOT
  touched). The holder released the lock itself; my driver claimed
  the free lock at attempt 42, 2026-12-08 06:35:38Z (1,182 MB
  available, ≥500 MB gate met) on the foreground 5 s tight poll,
  ran render.py + webpdf.py (both rc=0), and released cleanly
  06:36:30Z. No other holder's lock touched; no stale-lock removal
  performed. (Two other drivers were also polling: fix-ru-fr-cascade
  since 06:30, fix-en-zh-tw-e14 since 06:32.)
- Cards: 8 PNGs re-rendered; p3/p4/p5/p7 changed, the other four
  re-rendered from byte-identical SVGs.
- Print PDF slimming (per the print-PDF rule): render.py fat output
  17,480,867 B, sha256
  `b899140247ab94f7a25ad260c98aa4aa2cc3ba61e0f1a1c201ef3fb915dfb2a6`
  → `tools/jpeg_passthrough.py` (A4×150 q80) → 1,391,153 B →
  `tools/font_dedup.py` (8/8 pages CJK remapped, 4 families merged)
  → 601,904 B installed as the edition print PDF. Verification:
  slim text layer byte-identical to the fat render (raw + -layout);
  render comparison fat vs slim at 50 DPI: whole-page diff worst
  0.002183 (photo recompression only — p6, which has no photo, is
  0.000000); outside the photo rectangles the diff is 0.000000 on
  7 pages and 0.000038 on p1 (photo-boundary anti-aliasing), i.e.
  text/layout untouched. Text byte-identical + no visible difference
  at A4 is the acceptance standard.

## Gates (all re-run on build 4)

- `freeze.py baseline`: 8/8 SVGs byte-identical; shipped SVGs
  reproduce from the edited sources.
- `freeze.py diff` pre-fix → build 4 (same slug, `--strict-latin`):
  p1/p2/p6/p8 +0/−0; p3 +2/−2; p4 +9/−7; p5 +2/−2; p7 +3/−3;
  added CJK 0. rc=1 is the expected strict-latin trip on the
  intended new wording — ADJUDICATED PASS: all 16 added Latin
  strings are exactly the E1–E4 fix fragments + re-wraps, nothing
  else.
- `p8.py extract`: noted set 100/150 (same set as pre-fix).
  `p8.py compare` (core vs edition): EXTRA_ONLY, missing=[],
  extra 26, keydiff=[150] — identical to the pre-fix baseline.
  p8-test.svg byte-identical to pre-fix.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired),
  0 flags.
- `boxtitle_check.py`: 22 titles, 236 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal. `spill_sweep.py`: 36 boxes, 161
  candidates, 0 SPILL, 161 OBSERVE.
- `pdftotext` print vs web: byte-identical, 46,512 bytes (raw),
  100,250 bytes (-layout). Web PDF carries a real text layer.
- Three-way key check: (a) registry vs core 149/150 (only Q150
  translated label); (b) printed keys from the rendered print PDF —
  the parser reports 142/150 because the 8 page-group boundary keys
  (1, 11, 28, 46, 64, 82, 100, 112) glue to the "— 第N版 —"
  separators in raw pdftotext order — all 8 verified present
  verbatim by direct check (same parser artifact as the build-3
  run); Q42's key wraps across lines and is present verbatim in the
  SVG and on the P8 card; (c) key-in-article 150 checked, 0 missing.
  Authoritative SVG-level check (`p8.py compare`): CLEAN as above.
- P8 true baseline (SVG `<text y>`, NOT flow cursor, NOT PyMuPDF
  line-bbox bottom): last answer-key baseline y=2558.78 (col1;
  col2 2539.28, col3 2485.0), footer hline y=2596 — 37.2 clear.
  Identical to the independent proofreader's 2558.8.
- TO-FILL ×6 all present and unfilled (T1–T6), verified in the
  printed text layer and on the cards.

## Printed verification (rendered PDFs, pdftotext + card views)

- Print PDF (slim): 601,904 bytes,
  sha256 65add889b499d5ce1935cd5725804f428af44a286bf3e6b22436170d23dd4920
- Web PDF: 2,065,375 bytes (< 7 MB),
  sha256 1075035097f995e495f01bc981a34a4b38ada2bd1fbe597c4430a60400f6e965
- text.md: 50,455 bytes,
  sha256 98eec0b02cc1cc82108261b95fcb86b8d2fa25d7e5f723f0aa93515cc6aef789
- ABSTRACT.txt: 331 bytes,
  sha256 e24670b46cb34fb2e6cb12db5e1c8ebb182180f77c5144f372fd914a3b8dd566
- New wording in both PDF text layers (raw): "open two days apart"
  1×, "Two films, two days" 2× (closing + golden), "Two ___, two
  days" 1× (Q102), "in daylight, with a red ball" 1×, "more than
  double the 750,000" 1×; E2 verified by fragments in the raw layer
  ("change: Josh Tongue comes in for Gus" / "Atkinson. Mark Wood is
  already out" — the sentence spans a column break in raw
  pdftotext order) and in full in the SVG reading order and in the
  .text.md single-line sentence. Old wording 0× in both layers.
- P3 card viewed: "open two days apart" in the lede; closing "Two
  films, two days — and one very busy cinema." intact; TO-FILL T3
  intact; no overflow/overlap; footer clean.
- P4 card viewed: WHY ADELAIDE? box reads in full ("...played in
  daylight, with a red ball — and the first session, in the
  Adelaide heat, is the hardest time to bat."), fits inside the
  box; "one change" paragraph reads "...Mark Wood is already out
  of the rest of the series with a knee injury." in full; TO-FILL
  T4/T5 intact; no overflow/overlap; footer clean.
- P5 card viewed: "That is more than double the 750,000 it
  reported at the end of June." reads in full, fits in the column;
  no overflow/overlap; footer clean. (The Ally Pally photo's
  two-letter sliver at its bottom-left edge is the pre-existing PD
  source artifact, noted by the independent proofreader — not a
  defect.)
- P7 card viewed: golden sentence "Two films, two days — and one
  very busy cinema." and Q102 "“Two ___, two days — and one very
  busy cinema.”" both read in full; 8th quote whole in the middle
  column with its attribution directly below; no overflow/overlap;
  footer clean.
- P8 card viewed: unchanged (SVG byte-identical to pre-fix); keys
  end above the footer rule; Q80 "Young people are going online."
  (no "still"); last key line fully visible with a clean gap to
  the footer rule.

## Status

All four cascade fixes + the stale KIT:81 deletion applied and
verified in the printed output. All gates green. WEEKLY-KIT.md
Build + Gates + Proofread-record sections updated to the build-4
SHAs/sizes. Builder self-check: `proofread-round2.md` (NOT FINAL,
NOT independent). Ready for a fresh full independent proofread
(round 3, SOP §8 rule 4 — a new independent proofreader verifies
from scratch), followed by the correction-commit publish handled
by the coordinator. No commit, no push.

## Files

- Build-4 logs: `hidden_files/w51/scratch-fix-en-zh-cn-e14/`
  (run-fix.log, dump-fix.log, export-fix.log, export_text.py,
  render-driver.sh/.log/.out, render-fix.log, webpdf-fix.log,
  freeze-fix.log, freeze-fix/ (baseline build-copy),
  freeze-diff-fix.txt/.json, p8-extract-fix.txt,
  p8-compare-fix.txt, occlusion-fix.txt, boxtitle-fix.txt,
  spill-fix.txt, print-fix.txt, web-fix.txt,
  print-fix-layout.txt, web-fix-layout.txt, print-slim.txt,
  print-slim-layout.txt, threeway-fix.py/.txt, registry-fix.json,
  registry.json, print.txt, sha256-pre.txt, svg-sha256-pre.txt,
  svg-pre/ snapshot, text-pre.md, ABSTRACT-pre.txt,
  WEEKLY-KIT-pre.md, svg-sha256-scratch.txt,
  svg-sha256-edition-post.txt, jpeg-passthrough.log,
  font-dedup.log, print-slim.pdf, print-slim-tmp.pdf)
- NOTE: `print-fat.pdf` (the 17.4 MB pre-slim render) and the
  50-DPI fat/slim render-comparison PNGs were removed from the
  scratch dir after verification to save disk; the fat PDF is
  reproducible with `render.py` from the shipped SVGs.

## Post-round-3 KIT trim (coordinator, 2026-12-08 ~06:52 UTC)
- Round-3 verdict was NOT FINAL — 1 issue, KIT wording only: WEEKLY-KIT.md:108 dangling phrase "the TO-FILL-adjacent furniture line" (left over from the KIT:81 deletion).
- Fix applied exactly as prescribed: deleted that phrase from the line (now reads "…match-set label lists, quiz instructions, / Readers' Corner promise + disclosure paras…"). Verified "TO-FILL-adjacent" is now 0× in the KIT.
- No product file touched (no source, PDF, .text.md, or ABSTRACT change); no rebuild or re-render needed. Coordinator decision: no further proofread round — the product was verified clean in round 3 and the only open item was this KIT wording, fixed verbatim as prescribed. Edition is FINAL on the strength of round-3's product verification + this trim. Correction commit follows (published edition).
