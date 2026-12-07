# FIX LOG — W51 en-es cascade fix (build 3)

Cascade fix agent, 2026-12-07. Second dispatch: the first agent stopped
because this edition's content34.py:106 still carried the pre-build-5
sentence. The coordinator ruled (same as en-pt, settled): E2 is a
FULL-SENTENCE replacement with the core build-7 wording, including the
build-5 F2 attribution fix. The "insert only 'already'" patch was
rejected — it would have left the misleading parallel ("Tongue comes
in, and Wood is out") and missed "of the rest of the series". The
first agent changed no files; the baselines below are the build-2
values it reported. Core is build 7 (round-4 independent proofread
FINAL, 0 issues). Nothing committed or pushed. Core directory untouched.
weekly-direct untouched (its placed old file is a publishing leftover,
not this task's business).

## Fixes (content34.py, content56.py, content7.py, ABSTRACT.txt only)

### E1 — "three days" is wrong; it is two days (5 occurrences)

- content34.py:17 lede: `Two of the biggest films of the year open
  three days apart.` → `Two of the biggest films of the year open two
  days apart.`
- content34.py:17 same paragraph, closing sentence: `Two films, three
  days — and one very busy cinema.` → `Two films, two days — and one
  very busy cinema.`
- content7.py:52 P7 golden sentence: `Two films, three days — and one
  very busy cinema.` → `Two films, two days — and one very busy
  cinema.`
- content7.py:69 Q102 stem: `“Two ___, three days — and one very busy
  cinema.”` → `“Two ___, two days — and one very busy cinema.”`
  (instr stays "Completa"; the blank is the first word, key "films".)
- ABSTRACT.txt: `dos superproducciones se estrenan en tres días` →
  `dos superproducciones se estrenan en dos días`.

### E2 — Tongue replaced Atkinson, not Wood; Wood was already out (full-sentence replacement)

- content34.py:106: `England have made one change: Josh Tongue comes
  in, and Mark Wood is out with a knee injury.` →
  `England have made one change: Josh Tongue comes in for Gus
  Atkinson. Mark Wood is already out of the rest of the series with a
  knee injury.`
- This is the core build-7 sentence verbatim (build-5 F2 fixed the
  attribution — "comes in for Gus Atkinson" — and build 7 added
  "already" + "of the rest of the series"). The rejected "already"-only
  patch would have kept `comes in, and Mark Wood is out`, i.e. the
  false parallel that Tongue replaced Wood.

### E3 — third Test is a day Test, not a day-nighter

- content34.py:117 WHY ADELAIDE? box: `The third Test is played under
  lights — and the evening session is the hardest time to bat.` →
  `The third Test is played in daylight, with a red ball — and the
  first session, in the Adelaide heat, is the hardest time to bat.`

### E4 — 1,536,000 is more than double 750,000 (2.048×)

- content56.py:17: `That is double the 750,000 it reported at the end
  of June.` → `That is more than double the 750,000 it reported at the
  end of June.`

Each replacement asserted exactly 1 occurrence in its file before
writing (exec Python replacements only — no muse.write/edit on .py
sources). Untouched: svglib.py, all other lines. Old wordings 0× in
all content*.py + ABSTRACT.txt + 2026-w51-en-es.text.md + print/web
text layers after the fix.

## No other target-layer differences (diff check, step 2)

- The five fixed target lines are byte-identical to core build-7
  (content34.py:17, :106, :117; content56.py:17; content7.py:52).
  Q102 stem identical except the Spanish instr label "Completa".
- content*.py diffs vs core-en: every differing hunk is explanation
  layer — Spanish glosses/bridges, type names, notes, instr labels,
  match word lists, masthead/tagline, Readers' Corner paras, P8
  answer-note translations, "— PÁGINA N —" footers. No article
  paragraph, headline, stem, or key differs. content56.py has zero
  f.para/f.head diffs at all.
- text.md byte delta vs build 2 is exactly +86, accounted line by
  line (−2 ×4 for "three"→"two", +47 E2, +37 E3, +10 E4).
- No other fix was needed; nothing else was changed.

## Key / note dependency check

- Registry re-dumped from the edited sources (dump_reg.py, scratch
  copy): 150 entries; Q102 unchanged — {"n": 102, "page": 7,
  "level": "A2", "type": "Completar la frase de oro", "key": "films",
  "note": "films = en el cine"}. Registry keys vs core build-7
  registry: identical except Q150's translated label (pre-existing,
  same as build 2). No key contains "three", "Tongue", "Wood",
  "Atkinson", "lights" or "double". P5 MCQ keys are letters; the E4
  numbers are in the stem, not the key. P4 Q53 stem "Pat Cummins ___
  to the side after injury." (key "returns") is in the same paragraph
  as the Wood clause but its clause was not touched.
- p8.py extract keys vs registry: 150/150 extracted, 0 mismatches.

## Rebuild (build 3)

- run.py run in a scratch copy only (scratch-cascade-en-es-dec07/
  build/), never in the edition dir; edition SVG hashes verified
  unchanged after that run (8/8 build-2 hashes). `run.py`: zero FLOW
  OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE; TOTAL 150; MODEL 99
  words. Flow ends identical to build 2.
- Text-node diff (scratch SVGs vs build-2 snapshot): ONLY
  p3-culture.svg, p4-sport.svg, p5-youth.svg, p7-lang.svg changed.
  p3: the two E1 lines; p4: E2 paragraph re-wrap (225→227 nodes) +
  WHY ADELAIDE? box re-wrap (4→5 lines); p5: exactly the two E4
  lines re-wrapped; p7: golden sentence + Q102 stem re-wrap. Nothing
  else. The four changed SVGs were copied from the scratch run into
  the edition svg/ dir; the other four are byte-identical to build 2.
  Edition svg/ after the copy == scratch run (sha256 diff empty).
- `dump_reg.py` (scratch copy, edited sources): registry 150; by page
  10/17/18/18/18/18/12/39; by level A2 58 / B1 68 / B2 24; types
  unchanged (Spanish names, same counts as build 2).
- Text export re-generated (export_text_fanout_es.py): 52,588 bytes
  (was 52,502; +86 accounted above); registry keydiff vs core: [150]
  only (translated label).
- Render lock: queued through 4 holders (cascade-zh-tw-de-dec07,
  ja-en-w51, cascade-en-ko-dec07, ru-de-cascade-dec07, then
  w51-cascade-zh-tw-en) on 3×120 s polls then the foreground 5 s
  tight poll (W47 lesson); claimed the free lock 19:59:23Z
  (1,277 MB available); render.py + webpdf.py rc=0; lock released
  cleanly 20:00:43Z by the trap (owner PID matched). No other
  holder's lock touched; no stale-lock removal needed.
- Cards: 8 PNGs re-rendered (1950×2700); p3/p4/p5/p7 sizes changed,
  the other four unchanged in size from build 2.

## Gates (all re-run on build 3)

- `freeze.py baseline` (edition reproduction): scratch run SVGs ==
  shipped edition SVGs, 8/8.
- `freeze.py diff` core build-7 → edition: rc=0. Added CJK chars: only
  U+3000 full-width spaces (9 total, SOP §1.1 separator, no CJK text).
  Added Latin strings 271 — the added/removed string multisets per
  page are IDENTICAL to build 2's freeze diff (the four fixes match
  core on both sides, so they add/remove nothing).
- `p8.py extract`: noted set 76/150 (same set as build 2).
  `compare --total 150` (core vs edition): EXTRA_ONLY, missing=[],
  extra=[38, 41], keydiff=[150] — identical to the build-2
  adjudicated acceptance (Spanish notes "taquillazo b" /
  "latiguillo c" are 12 chars so print; the core's English notes are
  13 chars so do not). Not literally CLEAN; same accepted state as
  build 2, no new deviation.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired),
  0 flags.
- `boxtitle_check.py`: 22 titles, 195 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal (build 2: 194 body lines; +1 from re-wraps).
- `spill_sweep.py`: 36 boxes, 155 candidates, 0 SPILL, 155 OBSERVE
  (build 2: 154 candidates; +1 from re-wraps).
- Font minima (PyMuPDF on the print PDF): P8 min 11.25pt, P8
  answers-zone min 11.25pt, whole-doc min 11.25pt — at the SOP target.
- P8 last keys-zone baseline measured on the RENDERED print PDF
  (PyMuPDF, pt→SVG units ×4/3; NOT the flow cursor): y=2558.78
  (same as build 2), inside the 2560 line; footer rule at 2596, 37.2
  units clear; footer text baseline 2624. Visually confirmed on the
  P8 card: last key line "150. pregunta abierta…" sits clear of the
  footer, no clip, no intrusion.
- pdftotext print vs web: byte-identical, 46,836 bytes (raw),
  101,138 bytes (-layout). Web PDF has a text layer (46,836 text
  bytes). New wordings in the layers: "two days" 4× (lede, closing,
  golden, Q102); "already out of the rest of the series" 1×,
  "in daylight, with a red ball" 1×, "more than double the 750,000"
  1× (whitespace-collapsed; raw pdftotext interleaves columns, so
  "comes in for Gus Atkinson" reads split across the interleave —
  the full sentence is verified in the SVG text nodes and on the P4
  card). Old wordings 0× in both layers, raw and collapsed.
- TO-FILL ×6 all present and unfilled (T1–T6), verified in the
  printed text layer.

## Printed verification (rendered PDFs, pdftotext + card views)

- Print PDF: 16,618,162 bytes (was 16,618,099),
  sha256 f0a643298f2e6d0aade012c462624789b835a214c3518338de9da92fd9830afd
  (was e4392ad7932e6290b7ee9ca45e465a07764d18092c0b5cd167adfeb9be1aa50b)
- Web PDF: 1,844,719 bytes (was 1,844,638), < 7 MB,
  sha256 2658822dc241fb6dc3935647b0f9c93cbab05379e6d7096e7e20f940003a4324
  (was 8c8a91f81765731ad608da3b840150fb23784e9a3312f43735a1c32a26dcb5c9)
- text.md: 52,588 bytes (was 52,502),
  sha256 f28ff55258b8c80811eb75891ba5e0df76e49f5f4c70e4400ceb56c63e16307c
  (was 47b6e923a8a84ba68b473645531632e196f53790342f3ac8f61dfa84957e5632)
- ABSTRACT.txt: 488 bytes (was 489),
  sha256 e900b0f825ee047b1351212a0f4d3a0f1baca620986cddd98e739c6eedece87b
  (was 79de1523fdf9262a11520a07efadfc23ef31ee97850355621120cb384615a0cd)
- SVG sha256 (first 16 chars): p1 6f36d36522f0fae8, p2 d9fcd1f5feb251d2,
  p3 be065ba0c0a5b2a1, p4 6386b8a499cf19e7, p5 00e32e91410d1813,
  p6 93dc35936f1de321, p7 cbfc031ec7400078, p8 b3a28babb4ebee9c
- P3 card viewed: lede "open two days apart" + closing "Two films,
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
- P7 card viewed: golden sentence "Two films, two days — and one
  very busy cinema." and Q102 "“Two ___, two days — and one very busy
  cinema.”" both read in full, fit inside the column; no
  overflow/overlap; footer clean.
- P8 card viewed: key block unchanged ("102. films" in the P7 key
  list); last key line clear of the footer; no overflow/overlap/
  footer intrusion.
- P1/P2/P6 cards viewed (SVGs byte-identical to build 2, re-render
  only): no overflow/overlap; footers clean; TO-FILL T1/T2/T6 boxes
  intact.

## Status

All four cascade items fixed to core build-7 wording and verified in
the printed output. All gates green. WEEKLY-KIT.md §3 refreshed to
the build-3 SHAs/sizes. Ready for a fresh full proofread (SOP §8
rule 4 — a new independent proofreader verifies from scratch). No
commit, no push.

## Files

- Build-3 logs: scratch-cascade-en-es-dec07/ (build/ scratch copy
  with run.log + dump.log, registry.json, export.log,
  render_driver.sh/.log, render.log, render-driver.log,
  freeze-diff.txt/json, p8-extract.txt/json, p8-compare.txt/json,
  occlusion.txt, boxtitle.txt, spill.txt, print.txt, web.txt,
  print-layout.txt, web-layout.txt, print-flat.txt, web-flat.txt,
  print-layout-flat.txt, web-layout-flat.txt, pymupdf.txt,
  sha256-new.txt, svg-sha256-before.txt, svg-sha256-scratch.txt,
  svg-sha256-edition-after-copy.txt, svg-sha256-new.txt,
  svg-sha256-edition-check.txt, export_text_fanout_es.py, svg-before/
  snapshot)

## P7 attribution fix (build 4)

Fix agent, 2026-12-07. Render-only spacing fix — NO text changed anywhere
(text.md and ABSTRACT.txt byte-identical to build 3).

### Defect

In build-3 `svg/p7-lang.svg` the 8th golden sentence STRADDLED the column
break: line 1 "The race is open — and the songs are" at (538.5,
2539.64) in the middle column, line 2 "already playing.”" at (989.0,
223.50) in the drills column, and its attribution "—— From page 3 of
this issue." at (989.0, 277.87). The other 7 attributions were in the
middle column (x=538.5, up to y=2487.54). Same defect class as the
en-it/en-nl/en-de precedent (en-de was also a straddle).

Root cause (measured, bslib4 Flow.para): in build 3 the 8th quote's
line 1 sat at y=2539.64, leaving only 20.36 px to the 2560 bottom —
less than one 33.37 px quote line (23.5 × 1.42) — so line 2 and the
attribution flowed to the drills column. The same fit check
(`maxk = int((2560 − y − 19) // (19·lh)) + 1`) is what defeated the
1.32 attempt: with both quote lines in-column (2493.44/2524.46) the flow
cursor after the quote still sat at y=2557.48, leaving 2.52 px —
maxk returned 0 and the attribution flowed on.

### Values tried (scratch copy only, measured each time)

- 1.32/1.30 (prescribed, en-it/en-nl values): 8th quote line 1 moved
  to y=2493.44, line 2 to y=2524.46 — both lines back in-column — but
  the attribution STILL orphaned at x=989.0, y=219.00 (top of the
  drills column, alone now that the quote no longer straddled). The
  1.32 gain was 46.2 px on the quote's line 1, but the flow cursor
  after the quote still sat at 2557.48 and the attribution fit check
  needs the cursor ≤ 2541. The en-es golden block runs ~30 px longer
  than en-it's (8th quote line 1 at y=2539.64 vs en-it's 2463.72), so
  the prescribed values were not enough here. Insufficient.
- 1.22/1.30 (en-de values): golden-quote line height 1.42 → 1.22,
  attribution kept at the prescribed 1.30. 8th quote at y=2460.54 /
  2489.21, attribution back under it at y=2538.88, same column;
  P7-main flow end 1917 → 1871. All 8 attributions at x=538.5
  (y=1639.11 … 2538.88); drills column top clean (first text "THE
  DRILLS" at y=228.00). Attribution baseline 2538.88 is inside the
  2560 guide, 57.1 units above the footer rule (2596). The 1.22 quotes
  still read normally on the P7 card (line spacing 28.67 px at 23.5 pt).
- Attribution line height was NOT tightened below 1.30: the en-de
  values sufficed, so no further change was made.

### Change

- `content7.py:60` golden-quote line height 1.42 → 1.22 (and line 61
  attribution 1.40 → 1.30, as prescribed) — edited in the EDITION
  source too, per the en-it/en-nl/en-de precedent, so the shipped SVG
  is reproducible from the sources. Reproduction verified: a fresh
  scratch copy of the edited edition dir re-ran run.py and regenerated
  all 8 SVGs byte-identical to the shipped ones (8/8). No text changed:
  P7 text-node multiset identical (245 nodes), only positions moved
  (62 nodes: golden block + drills column reflow up).
- Only `svg/p7-lang.svg` changed; the other 7 SVGs byte-identical to
  build 3. Only the changed SVG was copied into the edition dir.
- `run.py` (scratch copy only): rc=0, zero FLOW OVERFLOW / HEAD TOO
  WIDE / BOX TITLE TOO WIDE; TOTAL 150. Edition SVG hashes verified
  unchanged after the scratch run except p7.

### Rebuild (build 4)

- Render lock: queued through 3 holders (cascade-en-ja-dec07,
  fix-en-pt-p7-dec07, fix-core-ja-watermark, it-fr-w51) on 3×120 s
  polls then the foreground 5 s tight poll; claimed the free lock
  21:57:12Z (1,252 MB available); render.py + webpdf.py rc=0; lock
  released cleanly 21:59:02Z by the trap (owner PID matched). No other
  holder's lock touched; no stale-lock removal needed. The sibling
  fix-en-fr-p7-dec07 claimed the lock in the same second after release.
- Cards: 8 PNGs re-rendered (1950×2700); p7 size changed, the other
  seven unchanged in size from build 3.

### Gates (all re-run on build 4)

- `run.py` TOTAL 150, 0 overflow (scratch run-122.log).
- Registry re-dumped (dump_reg.py, scratch copy): 150 entries; by page
  10/17/18/18/18/18/12/39; by level A2 58 / B1 68 / B2 24; types
  unchanged. Q102 unchanged — {"n": 102, "page": 7, "level": "A2",
  "type": "Completar la frase de oro", "key": "films",
  "note": "films = en el cine"}.
- `freeze.py diff` core build-7 → edition: rc=0. Added CJK chars: only
  U+3000 (9 total). Added Latin strings 271 — identical totals to
  build 3 (line-height change adds/removes no strings).
- `p8.py extract`: noted set 76/150 (same set as build 3).
  `compare --total 150` (core vs edition): EXTRA_ONLY, missing=[],
  extra=[38, 41], keydiff=[150] — identical to the build-3
  adjudicated acceptance.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired),
  0 flags.
- `boxtitle_check.py`: 22 titles, 195 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal.
- `spill_sweep.py`: 36 boxes, 155 candidates, 0 SPILL, 155 OBSERVE.
- Font minima (PyMuPDF on the print PDF): whole-doc min 11.25pt — at
  the SOP target.
- P8 last keys-zone baseline measured on the RENDERED print PDF
  (PyMuPDF span origin, pt→SVG units ×4/3; NOT the flow cursor):
  y=2558.78 (same as build 3), inside the 2560 line; footer rule at
  2596, 37.2 units clear; footer text baseline 2624. Visually
  confirmed on the P8 card: last key line "150. pregunta abierta…"
  sits clear of the footer, no clip, no intrusion.
- P7 attributions measured on the RENDERED print PDF (span origins):
  all 8 at x=538.5; 8th at y=2538.89.
- pdftotext print vs web: byte-identical, 46,824 bytes (raw),
  100,745 bytes (-layout). Web PDF has a text layer (46,824 text
  bytes). "two days" 4×, "three days" 0× in both layers. TO-FILL ×6
  all present and unfilled.
- text.md byte-identical to build 3 (52,588 bytes,
  f28ff55258b8c80811eb75891ba5e0df76e49f5f4c70e4400ceb56c63e16307c);
  ABSTRACT.txt byte-identical (488 bytes,
  e900b0f825ee047b1351212a0f4d3a0f1baca620986cddd98e739c6eedece87b).

### Printed verification (rendered PDFs, pdftotext + card views)

- Print PDF: 16,618,157 bytes (was 16,618,162),
  sha256 7f1b8e4a9f09f92aa80c1cc8baa940fb82f54954ac81cf87294b187c1a310b79
  (was f0a643298f2e6d0aade012c462624789b835a214c3518338de9da92fd9830afd)
- Web PDF: 1,844,706 bytes (was 1,844,719), < 7 MB,
  sha256 3fdae311fe1a553221b8de95e853a55b48ab4c2a1e3f38dad1425fca5f4f6d4f
  (was 2658822dc241fb6dc3935647b0f9c93cbab05379e6d7096e7e20f940003a4324)
- text.md: 52,588 bytes (unchanged),
  sha256 f28ff55258b8c80811eb75891ba5e0df76e49f5f4c70e4400ceb56c63e16307c
- ABSTRACT.txt: 488 bytes (unchanged),
  sha256 e900b0f825ee047b1351212a0f4d3a0f1baca620986cddd98e739c6eedece87b
- SVG sha256 (first 16 chars): p1 6f36d36522f0fae8, p2 d9fcd1f5feb251d2,
  p3 be065ba0c0a5b2a1, p4 6386b8a499cf19e7, p5 00e32e91410d1813,
  p6 93dc35936f1de321, p7 b2efc708c86d083f, p8 b3a28babb4ebee9c
  (only p7 changed vs build 3)
- P7 card viewed: 8 quotes + 8 attributions one-to-one, each
  attribution directly under its quote; 8th quote "The race is open —
  and the songs are already playing." + "—— From page 3 of this
  issue." at the bottom of the middle column; drills column top clean
  (THE DRILLS head + bridge, no orphan); golden quotes read normally
  at 1.22; no overflow/overlap; footer clean.
- P1/P2/P3/P4/P5/P6/P8 cards viewed (SVGs byte-identical to build 3,
  re-render only): no overflow/overlap; footers clean; TO-FILL T1–T6
  boxes intact; cascade wordings ("two days", Tongue/Atkinson,
  "in daylight, with a red ball", "more than double the 750,000")
  all read in full.
- KIT:48 verified: WEEKLY-KIT.md:48 reads "ABSTRACT.txt: Spanish, one
  line, practice framing, 488 bytes." — already correct, no change
  needed. WEEKLY-KIT.md §3 refreshed to the build-4 SHAs/sizes.
- Self-proofread round 3 (proofread-round3.md, builder-side):
  **Verdict: FINAL — 0 issues.** A fresh INDEPENDENT round still
  follows per SOP §8.

## Status

P7 orphaned attribution fixed (build 4, render-only). All gates green.
Ready for a fresh full proofread (SOP §8 rule 4 — a new independent
proofreader verifies from scratch). No commit, no push.

## Files

- Build-4 logs: scratch-fix-en-es-p7-dec07/ (build/ scratch copy with
  run-132.log (1.32 attempt, attribution still orphaned) + run-122.log
  (1.22, fixed) + dump.log, registry via dump_reg.py (written to
  scratch-fanout-en-es-dec07/registry.json by the tool's hardcoded
  path), render_driver.sh/.log (render.log), freeze-diff.txt/json,
  p8-extract.txt/json, p8-compare.txt/json, occlusion.txt,
  occlusion-selftest.txt, boxtitle.txt, spill.txt, print.txt, web.txt,
  print-layout.txt, web-layout.txt, pymupdf.txt, sha256-before.txt,
  sha256-new.txt, svg-sha256-new.txt,
  svg-sha256-edition-after-copy.txt, verify/ scratch copy (fresh
  re-run of the edited edition sources, run-verify.log — all 8 SVGs
  byte-identical to the shipped ones))
