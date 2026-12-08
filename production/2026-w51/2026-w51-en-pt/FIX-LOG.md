# FIX LOG — W51 en-pt cascade to core build 7 (2026-12-07)

Cascade fix agent, 2026-12-07 (second dispatch — corrected E2 brief).
Source: coordinator brief; core-en build 7 FINAL (round-4 independent
proofread, 0 findings). Goal: bring this edition to the core build-7
wording. Nothing committed or pushed. No other content changed.
Core directory untouched; weekly-direct untouched; svglib.py untouched.

## Baseline (before this fix)

- Print PDF sha256
  `f49b02dfc31840f20e8d8e75b2f5198bddd55d6e95dfd26a5a97abaa1dbf052e`
  (16,620,301 bytes)
- Web PDF sha256
  `37d830334360347a595ca29d9a6203b68fa3744f8884cfc887ef0f9f66595e61`
  (1,846,825 bytes)
- text.md sha256
  `10dee51844fcd1cf410960d552946daef093fd197e5b4544a4b30cd66f144775`
  (52,146 bytes)
- ABSTRACT.txt sha256
  `615c418e65dd27b22af22511cdb1574b9a6e3dd8a9e13c399559d64dc1be5266`
  (446 bytes)
- SVG sha256 (first 16): p1 8d0a5fbfaf7c3d6e, p2 ee212683a68813cc,
  p3 43f9ffcb4ba74e39, p4 eef9d191e6c85e70, p5 0f866288a08a592b,
  p6 e4af0bc0bf678a19, p7 5c053dfcf5b9a62b, p8 e8bc1c7d3bb4986d

## The four fixes

All replacements asserted exactly 1 occurrence per file before writing
(exec Python replacements only — no muse.write/edit on .py sources).
The four changed source lines are now byte-identical to core-en build 7
(verified by per-line diff against core-en).

### E1 — "three days" → "two days" (5 occurrences)

- content34.py:17 lede: `Two of the biggest films of the year open
  three days apart.` → `... open two days apart.`
- content34.py:17 same paragraph, closing sentence: `Two films, three
  days — and one very busy cinema.` → `Two films, two days — and one
  very busy cinema.`
- content7.py:52 P7 golden sentence: `Two films, three days — and one
  very busy cinema.` → `Two films, two days — and one very busy cinema.`
- content7.py:69 Q102 stem: `“Two ___, three days — and one very busy
  cinema.”` → `“Two ___, two days — and one very busy cinema.”`
- ABSTRACT.txt: `dois êxitos de bilheteira em três dias` →
  `dois êxitos de bilheteira em dois dias`

### E2 — "one change" paragraph (content34.py:106, WHOLE-SENTENCE replace)

Old (build-5-era wording, the brief's E2 old text does not exist in
this edition — the first dispatch stopped here):
`England have made one change: Josh Tongue comes in, and Mark Wood is
out with a knee injury.`
New (core build-7 wording):
`England have made one change: Josh Tongue comes in for Gus Atkinson.
Mark Wood is already out of the rest of the series with a knee injury.`
This is a whole-sentence replacement: it carries the build-5 F2
attribution fix (`for Gus Atkinson` + `of the rest of the series`)
together with the build-7 `already` (Wood was ruled out after Perth
and missed Brisbane, so his absence predates the one change).

### E3 — WHY ADELAIDE? box (content34.py:117)

`The third Test is played under lights — and the evening session is
the hardest time to bat.` →
`The third Test is played in daylight, with a red ball — and the first
session, in the Adelaide heat, is the hardest time to bat.`

### E4 — ban paragraph (content56.py:17)

`That is double the 750,000 it reported at the end of June.` →
`That is more than double the 750,000 it reported at the end of June.`

## Key / note dependency check

- Registry re-dumped from the edited sources (dump_reg.py in a scratch
  copy): 150 entries; by page 10/17/18/18/18/18/12/39; by level
  A2 58 / B1 68 / B2 24; types unchanged. Registry diff vs the fan-out
  baseline registry: 0 entries differ. No key or note contains
  "three", "Tongue", "Wood", "Atkinson", "under lights" or "double".
- Q102 unchanged: {"n": 102, "page": 7, "level": "A2",
  "type": "Completar a frase de ouro", "key": "films",
  "note": "films = no cinema"}. P4 Q53 stem ("Pat Cummins ___ to the
  side after injury.", key "returns") is in the same paragraph as the
  Wood clause but its clause was not touched. P5 MCQ keys are letters;
  the E4 keys use the number, not the word "double". No key changed,
  so no key work was needed.
- Old wordings 0× across all content*.py + ABSTRACT.txt +
  2026-w51-en-pt.text.md + print/web raw and -layout text layers
  (remaining mentions live only in proofread-round1*.md, the
  historical record of the fix itself, and in this FIX-LOG.md).

## Rebuild

- run.py run in a scratch copy only
  (hidden_files/w51/scratch-cascade-en-pt-dec07/build/), never in the
  edition dir. `run.py`: zero FLOW OVERFLOW / HEAD TOO WIDE / BOX
  TITLE TOO WIDE; TOTAL 150; MODEL 99 words. Flow ends identical to
  the fan-out build (P1-countries 2264/2300; P3-main 1694; P4-main
  1375; P7-main 1977; P8-keys 2493/2560).
- Text export re-generated (export_text_fanout_pt.py): text.md
  52,232 bytes (was 52,146; +86 = E1 −6, E2 +52, E3 +28, E4 +12);
  registry keydiff vs core: [150] only (the pre-existing translated
  writing key, see Gates). Diff vs the old text.md shows exactly the
  six fixed lines (E1 lede, E2, E3, E4, golden sentence, Q102 stem).
- SVG hashes vs baseline: ONLY p3-culture.svg (43f9ffcb… →
  e964eed0…), p4-sport.svg (eef9d191… → cfb0559f…), p5-youth.svg
  (0f866288… → 81f86c4d…), p7-lang.svg (5c053dfc… → 5c289041…)
  changed; p1/p2/p6/p8 byte-identical. The four changed SVGs were
  copied from the scratch run into the edition svg/ dir (the render
  step reads svg/ only). Text-node diff of the new SVGs vs baseline
  shows exactly the intended lines: p3 +2/−2 (lede + closing
  sentence), p4 +9/−7 (Wood paragraph + WHY ADELAIDE? box re-wraps),
  p5 +2/−2 ("more than double" re-wrap), p7 +3/−3 (golden sentence +
  Q102 stem re-wrap). Nothing else.
- Render lock: driver queued on the foreground 5 s tight poll (W47
  lesson); claimed the free lock 19:53:45Z at poll 92 (1,849 MB
  available); render.py + webpdf.py rc=0; lock released cleanly
  19:55:23Z. No other holder's lock touched; no stale-lock removal
  needed. (The next holder, ru-de-cascade-dec07, claimed the lock 3 s
  after my release — that is their lock, not mine.)
- Cards: 8 PNGs re-rendered; p3/p4/p5/p7 sizes changed vs baseline,
  the other four byte-identical in size (p8 1,230,792 B, same as
  baseline).

## Gates (all re-run on the cascade build)

- `freeze.py baseline` (core self-reproduction): 8/8 SVGs
  byte-identical (core build-7 hashes reproduced: p3 7518525c…,
  p4 069f589f…, p7 4c28eab5…); core integrity intact — shipped core
  SVGs unchanged by the run.
- `p8.py extract`: noted set 76/150 (same set as the fan-out build;
  core 74). `compare --total 150` core vs edition: EXTRA_ONLY,
  missing=[], extra=[38, 41], keydiff=[150] — identical to the
  fan-out baseline adjudication (Portuguese notes "êxito b" /
  "bordão c"; Q150 translated writing label). Self-compare
  (edition vs itself): CLEAN, missing=[], extra=0, keydiff=[].
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired),
  0 flags.
- `boxtitle_check.py`: 22 titles, 195 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal (195 vs 194 baseline = one re-wrapped line).
- `spill_sweep.py`: 36 boxes, 155 candidates, 0 SPILL, 155 OBSERVE
  (155 vs 154 baseline = one re-wrap observe).
- Three-way check (registry vs P8 printed keys, three_way_check.py):
  (a) registry keys vs core: 149/150 (only Q150's translated label
  differs — pre-existing); (b) printed keys parsed: 141/150,
  missing=[1, 11, 28, 46, 64, 82, 92, 100, 112] — identical to the
  fan-out baseline (known parser limitation: page-separator joins);
  (c) key-in-article: 150 checked, 0 missing.
- pdftotext print vs web: byte-identical, 46,688 bytes (raw),
  100,223 bytes (-layout). Web PDF carries a real text layer
  (46,688 text bytes). "two days" 4× in both layers (lede, closing
  sentence, golden sentence, Q102 stem). Each new wording present in
  both layers (whitespace-collapsed): "in daylight, with a red ball",
  "more than double the 750,000", "Josh Tongue comes in for Gus
  Atkinson. Mark Wood is already out of the rest of the series with
  a knee injury" (split across pdftotext column blocks in raw order;
  reads in full on the P4 card). TO-FILL ×6 all present and unfilled
  (T1–T6), verified in the printed text layer.
- P8 last baseline MEASURED on the rendered P8 card (NOT the flow
  cursor): last key baseline y=2558.8 (SVG text nodes; SVG is
  1950×2700 units, card is 1950×2700 px, so 1 unit = 1 card px) —
  inside the 2560 line by 1.2. Descender ink reaches y=2561; then
  33 clear rows to the footer rule at y=2595–2596; footer text from
  y=2608. No clip, no footer intrusion. NOTE: the fan-out build's
  "last baseline y≈2493" was the flow cursor, not a measurement;
  p8-test.svg is byte-identical to the fan-out build, so this
  measurement is the pre-existing state, unchanged by the cascade.

## Printed verification (rendered PDFs, pdftotext + card views)

- Print PDF: 16,620,368 bytes,
  sha256 291c71882a8ac8297c308b8472ad6f8fd3938d2f6358308a29cf547cde2ccdef
- Web PDF: 1,846,908 bytes (< 7 MB),
  sha256 7969b0d55e59ff6c308d3bc73ee8264e1103ad17b2bfb2956ff77e6ab40a9804
- text.md: 52,232 bytes,
  sha256 5f0a1ebc5cdb4452f5961300ce5e38c022fac4c6b00b862e6e945f5d21ba790c
- ABSTRACT.txt: 445 bytes,
  sha256 4ff9569c6f9674306596c11b9f6cb6d8fe84661f572c0a1ed6d1ce508526691d
- P3 card viewed: lede "open two days apart" and closing "Two films,
  two days — and one very busy cinema." read in full; TO-FILL T3 box
  intact; no overflow/overlap; footer clean.
- P4 card viewed: WHY ADELAIDE? box reads in full ("...played in
  daylight, with a red ball — and the first session, in the Adelaide
  heat, is the hardest time to bat."), fits inside the box; "one
  change" paragraph reads "...Josh Tongue comes in for Gus Atkinson.
  Mark Wood is already out of the rest of the series with a knee
  injury." in full; TO-FILL T4/T5 boxes intact; no overflow/overlap;
  footer clean.
- P5 card viewed: "That is more than double the 750,000 it reported
  at the end of June." reads in full, fits in the column; no
  overflow/overlap; footer clean.
- P7 card viewed: golden sentence "Two films, two days — and one very
  busy cinema." and Q102 "“Two ___, two days — and one very busy
  cinema.”" both read in full, fit inside the column; no
  overflow/overlap; footer clean.
- P1 card viewed: "THREE FINALS, TWELVE DAYS" intact; TO-FILL T1/T2
  intact; no overflow/overlap; footer clean. P2 card viewed: clean.
  P6 card viewed: TO-FILL T6 intact; no overflow/overlap; footer
  clean. P8 card viewed: key block unchanged ("102. films" in the
  Página 7 key list); last answer lines clear of the footer; no
  overflow/overlap/footer intrusion. P1/P2/P6/P8 SVGs are
  byte-identical to the fan-out build, so their cards are unchanged
  except for the re-render.

## Status

All four cascade items fixed and verified in the printed output. All
gates green. WEEKLY-KIT.md §3 refreshed to the cascade SHAs/sizes.
No commit, no push.

## Files

- Cascade logs: hidden_files/w51/scratch-cascade-en-pt-dec07/
  (build/ scratch copy with build.log + dump.log + registry.json,
  export.log, svg-sha256-before.txt, svg-sha256-scratch.txt,
  svg-sha256-after-copy.txt, svg-textdiff.txt, text-before.md,
  render-driver.sh/.log, freeze-baseline.log, freeze-baseline/
  (baseline build-copy), p8-extract.log/json,
  p8-compare.log/json, p8-compare-self.log/json, occlusion.log/json,
  boxtitle.log, spill.log, print.txt, web.txt, print-layout.txt,
  web-layout.txt, print-flat.txt, web-flat.txt, three_way_check.py,
  three_way.log)

## P7 fix — orphaned 8th golden-sentence attribution (2026-12-07, after the cascade)

Fix agent, 2026-12-07. Render-only spacing fix; NO text changed
anywhere in this fix.

### E1–E4 status (checked first, on disk)

The cascade was already applied: "three days" = 0 in all
content*.py, ABSTRACT.txt, 2026-w51-en-pt.text.md and all 8 SVGs;
content34.py:17 reads "open two days apart" / "Two films, two days";
content7.py:52/69 read "two days"; ABSTRACT.txt reads "em dois
dias". E2/E3/E4 wording confirmed present in the sources and in the
rendered output. **E1–E4 were NOT re-applied — P7 only.**

### The defect

In the cascade build's `svg/p7-lang.svg`, the 8th golden-sentence
attribution "—— From page 3 of this issue." sat ALONE at the top of
the drills column (x=989.0, y=277.87) while the other 7 attributions
were in the middle column (x=538.5, up to y=2487.54), leaving the 8th
quote ("The race is open — and the songs are already playing.",
y=2539.64, middle column) unattributed. Same defect class as the
en-it/en-nl/en-de precedent. Root cause: the Portuguese P7 golden
block runs longer than the core's (P7-main flow end 1977 vs core
1871), so the 8th attribution no longer fit under its quote in the
column.

### Values tried (measured in scratch, never guessed)

- **1.32/1.30 first (prescribed):** golden-quote line-height 1.42 →
  1.32, attribution 1.40 → 1.30, in scratch
  (hidden_files/w51/scratch-fix-en-pt-p7-dec07/build/). P7-main flow
  end 1977 → 1917 (−60 px), but **insufficient**: the 8th quote
  still ended at y=2524.46 and its attribution still spilled to the
  drills column (x=989.0, y=219.0). The en-pt block starts ~30 px
  lower than en-it's, so the prescribed values could not close the
  gap.
- **1.22/1.30 (shipped):** golden-quote line-height 1.42 → **1.22**,
  attribution kept at the prescribed 1.30 — the en-de treatment.
  P7-main flow end 1977 → 1871 (−106 px, = core). All 8
  attributions now in the middle column (x=538.5); the 8th quote
  sits at y=2460.54/2489.21 and its attribution "—— From page 3 of
  this issue." is directly under it at y=2538.88, same column;
  drills column top clean (THE DRILLS at y=228). The 1.22 quotes
  still read normally on the P7 card (verified by eye; no crowding).

### Change

- `content7.py:60-61` only: golden-quote line height 1.42 → 1.22,
  attribution line height 1.40 → 1.30. No text changed anywhere.
- run.py run in the scratch copy only (build-122.log): rc=0, TOTAL
  150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- SVG changes vs the cascade build: ONLY p7-lang.svg
  (5c289041adeb043d… → e90970bb67fc9f9e…); p1/p2/p3/p4/p5/p6/p8
  byte-identical. The scratch p7-lang.svg was copied into the
  edition svg/ dir (hash verified after copy).
- Render lock: driver queued on the foreground 5 s tight poll;
  claimed the free lock 21:51:31Z at poll 31 (1,409 MB available);
  render.py rc=0, webpdf.py rc=0; lock released cleanly 21:53:10Z.
  The previous holder (cascade-en-ja-dec07) was never touched; no
  stale-lock removal needed. (The next holder,
  fix-core-ja-watermark, claimed the lock 1 s after my release —
  that is their lock, not mine.)

### Gates (all re-run on the P7-fix build)

- `run.py`: TOTAL 150, 0 overflow (scratch build-122.log).
- `p8.py extract`: noted set 76/150 (same set as the cascade
  build; p8-test.svg byte-identical). Compare vs core: EXTRA_ONLY,
  missing=[], extra=[38, 41], keydiff=[150] — identical to the
  cascade baseline adjudication. Self-compare CLEAN.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired),
  0 flags.
- `boxtitle_check.py`: 22 titles, 195 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal.
- `spill_sweep.py`: 36 boxes, 155 candidates, 0 SPILL, 155 OBSERVE.
- pdftotext print vs web: byte-identical, 46,685 bytes (raw),
  99,960 bytes (-layout). Web PDF carries a real text layer
  (46,685 text bytes). "two days" 4× in both layers. TO-FILL ×6
  all present and unfilled (T1–T6). Old wordings 0× in both layers.
- P8 last baseline MEASURED on the rendered P8 card (SVG text
  nodes, NOT flow cursor): last key baseline y=2558.78 — inside the
  2560 line by 1.2. Descender ink reaches y=2561; then 33 clear
  rows to the footer rule at y=2596; footer text from y=2608. No
  clip, no footer intrusion. (p8-test.svg is byte-identical to the
  cascade build, so this is the pre-existing state, unchanged by
  the P7 fix.)

### Printed verification (rendered PDFs + all 8 cards viewed)

- Print PDF: 16,620,366 bytes,
  sha256 3722868784e52617f1fc9ef1bedd900eb8415e16260377d90b0e5430e16d1258
  (was 16,620,368 bytes,
  291c71882a8ac8297c308b8472ad6f8fd3938d2f6358308a29cf547cde2ccdef)
- Web PDF: 1,846,896 bytes (< 7 MB),
  sha256 e6ed5f1044cbd92191eb88487dcefe5532cf7b88cb3c2163a1d9d805f251f5b1
  (was 1,846,908 bytes,
  7969b0d55e59ff6c308d3bc73ee8264e1103ad17b2bfb2956ff77e6ab40a9804)
- text.md: 52,232 bytes, sha256 UNCHANGED
  5f0a1ebc5cdb4452f5961300ce5e38c022fac4c6b00b862e6e945f5d21ba790c
- ABSTRACT.txt: 445 bytes, sha256 UNCHANGED
  4ff9569c6f9674306596c11b9f6cb6d8fe84661f572c0a1ed6d1ce508526691d
- P7 card viewed: 8 quotes + 8 attributions one-to-one, attribution
  directly under its quote; 8th attribution at the bottom of the
  middle column, clear of the footer; drills column top clean.
- P1/P2/P3/P4/P5/P6/P8 cards viewed: clean; P3 lede "open two days
  apart" and closing "Two films, two days" read in full; P4 E2/E3
  wording reads in full; P5 "more than double the 750,000" reads in
  full; P8 key block ends clear of the footer ("102. films" in the
  Página 7 key list). No overflow/overlap on any page.
- Self-proofread round 3 (builder-side): proofread-round3.md,
  **Verdict: FINAL — 0 issues.** A fresh INDEPENDENT round still
  follows per SOP §8.

## Status

P7 orphan fixed and verified in the printed output. All gates
green. WEEKLY-KIT.md measurements refreshed to the P7-fix SHAs/
sizes. No commit, no push.

## Files (P7 fix)

- Fix logs: hidden_files/w51/scratch-fix-en-pt-p7-dec07/
  (build/ scratch copy with build-132.log + build-122.log,
  sha-before.txt, render-driver.sh/.log, occlusion.log,
  p8-extract.log/json, p8-compare.log/json,
  p8-compare-self.log/json, boxtitle.log, spill.log, print.txt,
  web.txt, print-layout.txt, web-layout.txt)
