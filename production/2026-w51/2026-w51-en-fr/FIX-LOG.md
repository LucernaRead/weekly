# FIX-LOG — W51 en-fr cascade fix (2026-12-07, second dispatch)

Core en build 7 (round-4 independent proofread FINAL, 0 issues) cascaded into
this edition. The first dispatch stopped without changing any file: this
edition's content34.py:106 still held the pre-build-5 sentence. The
coordinator ruled (same as en-pt / en-it / en-es): E2 becomes a whole-sentence
replacement with the core build-7 wording, plus the build-5 F2 port.

No commit, no push, no change to the core directory, weekly-direct untouched.

## Changes (4 fixes, 8 edited spots)

### E1 — "three days" → "two days" (5 spots)
- content34.py:17 lede — "Two of the biggest films of the year open three
  days apart." → "open two days apart."
- content34.py:17 lede closing — "Two films, three days — and one very busy
  cinema." → "Two films, two days — and one very busy cinema."
- content7.py:52 golden sentence — "Two films, three days — and one very
  busy cinema." → "Two films, two days — and one very busy cinema."
- content7.py:69 Q102 stem — "“Two ___, three days — and one very busy
  cinema.”" → "“Two ___, two days — and one very busy cinema.”"
  (key "films" unchanged; verified no exercise key/stem depends on the
  "three days" wording.)
- ABSTRACT.txt (French) — "deux films à grand spectacle en trois jours"
  → "deux films à grand spectacle en deux jours"

### E2 — whole-sentence replacement (content34.py:106) — build-7 wording + build-5 F2 port
- Old (pre-build-5): "England have made one change: Josh Tongue comes in,
  and Mark Wood is out with a knee injury."
- New (core build-7): "England have made one change: Josh Tongue comes in
  for Gus Atkinson. Mark Wood is already out of the rest of the series with
  a knee injury."
- Verified: no exercise key/stem mentions Tongue / Wood / Atkinson.

### E3 — WHY ADELAIDE? box (content34.py:117)
- Old: "The third Test is played under lights — and the evening session is
  the hardest time to bat."
- New: "The third Test is played in daylight, with a red ball — and the
  first session, in the Adelaide heat, is the hardest time to bat."

### E4 — content56.py:17
- Old: "That is double the 750,000 it reported at the end of June."
- New: "That is more than double the 750,000 it reported at the end of June."
- The MCQ option "750,000 accounts" (Q65 distractor) is unchanged.

Post-edit grep over content34.py / content56.py / content7.py / ABSTRACT.txt:
0 residual old copy ("three days", "trois jours", "comes in, and Mark Wood
is out", "under lights", "evening session is the hardest", "That is double
the 750").

Target-layer diff vs core re-checked after the edits: the only remaining
differences are the French explanation layer (glosses, bridges, exercise
type/instr labels, registry notes). No other target-content difference.

## Build
- run.py run in the scratch copy only
  (hidden_files/w51/scratch-cascade-en-fr-dec07/build/); rc=0, TOTAL 150,
  MODEL 99 words, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
  Flow ends unchanged from build 3 (P3-main 1694, P4-main 1375, P5-main
  1375, P7-main 1919, P8-keys 2532).
- Only the 4 changed SVGs copied back to the edition svg/ (text-node diff
  verified: exactly the four fixes plus re-wrapping): p3-culture, p4-sport,
  p5-youth, p7-lang. p1/p2/p6/p8 SVG SHA unchanged.
- text.md re-exported from the fixed sources (export_text_fanout_fr.py):
  52,734 bytes, 150 exercises, registry keydiff vs core [150] only.
- render.py + webpdf.py in the edition dir under the render lock
  (claimed 2026-12-07T20:14:56Z, memory available 1,185 MB, released
  cleanly 20:16:49Z); both rc=0.

## Gates (all green)
- run.py: TOTAL 150; MODEL 99 words.
- freeze.py diff (core vs edition SVG): rc=0, output byte-identical to
  build 3 — added CJK 9 (all U+3000), added Latin strings 261.
- p8.py extract: 150/150, noted set 74/150 (same as core). p8.py compare:
  CLEAN, missing=[], extra_count=0, keydiff=[150] (translated label).
- occlusion_audit.py: selftest OK, 0 flags.
- boxtitle_check.py: 22 titles, 193 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal (body lines 192 → 193 from the E2 re-wrap).
- spill_sweep.py: 36 boxes, 153 candidates, 0 SPILL, 153 OBSERVE
  (candidates 152 → 153 from the re-wrap).
- pdftotext print vs web: byte-identical, 47,106 bytes raw, 102,325 bytes
  (-layout).
- P8 last key baseline measured from the rendered print PDF (PyMuPDF span
  origin, NOT the flow cursor): 2558.8 SVG units — 1.2 inside the 2560
  guide; footer rule at 2596, 37.2 clear; descender bottom 2562.8.
  P8 min font 11.25pt.
- 8 cards visually checked one by one: P3 shows "two days" twice; P4
  shows the new E2 sentence and the daylight E3 box; P5 shows "more than
  double the 750,000"; P7 shows the golden sentence and Q102 with
  "two days"; P1/P2/P6/P8 unchanged and clean, no overflow, no clip.

## SHA — old (build 3) → new (this fix)
- Print PDF: 16,617,449 bytes,
  sha256 9903d29006148a967a8f3279679aeab8d2f07cde66506b680ce899da3696d036
  → 16,617,525 bytes,
  sha256 f2626d43e46cc74abc5fe25e60de65ae597575f11ac31c2efa919c35f71f8926
- Web PDF: 1,843,981 bytes (< 7 MB),
  sha256 3770ddfbd2ea3ce6b77b499c849b0a4d720efd7329b5b02569f5831363453f8d
  → 1,844,056 bytes (< 7 MB),
  sha256 ee23efced2f1de4501dfe82dde0cd06ff68216f9a79910febbbfe7b6f2f55bb3
- text.md: 52,648 bytes,
  sha256 e272bc0b6fd43badecd86d3e9ba5338dfbc148c87a30d60fe34b896b087e7887
  → 52,734 bytes,
  sha256 96dc9fefba25651f35a6d4769929a45cfe0b677a5e4989114952feec498bdc30
- ABSTRACT.txt: 494 bytes,
  sha256 b309df40a845bdc0a2eab69fe9937e57107f8d2a8e18573589e68e6d534e6b2f
  → 493 bytes,
  sha256 b0cf8e1852a5754e4f97c2bb47775cfe897e1bc98d51188c9e653a369cc38e1d
- SVG sha256 (first 16 chars): p1 68d49bdf95560c3d, p2 96b3fb947916092b,
  p3 a7c78965e7756b09, p4 a26144c4f49d3bf6, p5 b029ddd095d507ba,
  p6 09e3de671f62de7a, p7 7881ce105878d9ed, p8 dc810ffb978f07f0

## Files
- Edition dir: /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-en-fr/
- Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-cascade-en-fr-dec07/
  (build/, run-cascade.log, export-cascade.log, render_driver.sh,
  render.log, render-driver.out, freeze.log, p8-extract.log,
  p8-compare.log, occlusion.log, boxtitle.log, spill.log, print.txt,
  web.txt, print-layout.txt, web-layout.txt, diff2-*.txt)

---

# P7 fix — orphaned 8th golden-sentence attribution (2026-12-07, third dispatch)

Coordinator-confirmed defect, same class as the en-it / en-nl / en-de
precedent: in `svg/p7-lang.svg` the 8th golden-sentence attribution
"—— From page 3 of this issue." sat ALONE at the top of the drills
column (x=989.0, y=219.00) while the other 7 attributions were in the
middle column (x=538.5) and the 8th quote was whole in the middle
column (y=2503.92/2537.29). The E1–E4 cascade above was already done;
only the P7 spacing was broken. Render-only fix — NO text changes.

## Fix (same treatment as the en-it/en-nl precedent)

- `content7.py:60-61`: golden-quote line height 1.42 → **1.32**,
  attribution line height 1.40 → **1.30**. The prescribed values
  sufficed on the first try — no further tightening needed (unlike
  en-de, which needed 1.22 because its block runs ~95 px longer than
  the core's; en-fr's block runs only ~60 px longer).
- The edition's `content7.py` was updated to the same values, as in
  the en-it/en-nl/en-de precedents, so the shipped sources reproduce
  the shipped SVG: a rebuild from the edition sources reproduces all
  8 SVGs byte-identically.
- Effect: P7-main flow end 1919 → 1871 (now equal to the core). The
  8th quote sits whole in the middle column (y=2457.72/2488.74) and
  its attribution is back directly under it at y=2540.76, same
  column, 19.24 inside the 2560 guide; the drills column top is clean
  (THE DRILLS first, y=228.00). 8 quotes + 8 attributions,
  one-to-one, verified in the SVG and by eye on the P7 card. The
  quotes still read normally at 1.32 (quote→attribution ~52 px,
  attribution→next quote ~50 px).
- Only `p7-lang.svg` changed; p1/p2/p3/p4/p5/p6/p8 byte-identical.
  SVG text-node diff old vs new p7: 247/247 nodes, order and content
  byte-identical — only y positions moved.

## Build

- run.py run in the scratch copy only
  (hidden_files/w51/scratch-fix-en-fr-p7-dec07/build/); rc=0, TOTAL
  150, MODEL 99 words, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX
  TITLE TOO WIDE. Flow ends unchanged from the cascade except
  P7-main 1919 → 1871.
- Only the changed SVG copied back to the edition svg/ (p7-lang;
  copy verified by cmp). `content7.py` in the edition dir updated
  to the same 1.32/1.30 values (see above).
- render.py + webpdf.py in the edition dir under the render lock.
  Lock incident: driver 1 (pid 102149) claimed the lock at
  21:59:02Z and was killed by a service restart before rendering;
  driver 2 (pid 2688) kept polling; the stale lock was cleared
  before the 30-minute window opened (not removed by this agent)
  and driver 2 claimed the free lock at 22:22:49Z (memory available
  1,061 MB), render.py rc=0, webpdf.py rc=0, lock released cleanly
  22:24:04Z. No other agent's lock touched.
- No commit, no push, no change to the core directory, weekly-direct
  untouched.

## Gates (all green, re-run after the fix)

- run.py: TOTAL 150; MODEL 99 words.
- freeze.py diff (core vs edition SVG): rc=0, output byte-identical
  to the cascade run — added CJK 9 (all U+3000), added Latin strings 261.
- p8.py extract: 150/150, noted set 74/150 (same as core). p8.py compare:
  CLEAN, missing=[], extra_count=0, keydiff=[150] (translated label).
- occlusion_audit.py: selftest OK, 0 flags.
- boxtitle_check.py: 22 titles, 193 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal.
- spill_sweep.py: 36 boxes, 155 candidates, 0 SPILL, 155 OBSERVE
  (candidates 153 → 155 from the P7 re-wrap).
- pdftotext print vs web: byte-identical, 47,111 bytes raw, 101,758
  bytes (-layout). Web PDF real text layer (47,111 text bytes).
- P8 last key baseline measured from the rendered print PDF (PyMuPDF
  span origin, NOT the flow cursor): 2558.78 SVG units — 1.22 inside
  the 2560 guide; footer rule at 2596, 37.2 clear; descender bottom
  2562.8. P8 min font 11.25pt (unchanged).
- 8 cards visually checked one by one: P7 shows all 8 quotes with
  attributions one-to-one, drills column top clean; P1/P2/P6/P8
  unchanged and clean; P3/P4/P5 still show the E1–E4 fixes.

## Self-proofread round 3

- `proofread-round3.md` (builder-side fresh self-proofread of the
  re-rendered edition): **Verdict: FINAL — 0 issues.** A fresh
  INDEPENDENT round-2 still follows per SOP §8.

## SHA — old (cascade fix) → new (this P7 fix)

- Print PDF: 16,617,525 bytes,
  sha256 f2626d43e46cc74abc5fe25e60de65ae597575f11ac31c2efa919c35f71f8926
  → 16,617,508 bytes,
  sha256 c776b7e5c0a401dc19e6489420ae78ada8da004962d027d3fb12d17c00ce10ab
- Web PDF: 1,844,056 bytes (< 7 MB),
  sha256 ee23efced2f1de4501dfe82dde0cd06ff68216f9a79910febbbfe7b6f2f55bb3
  → 1,844,031 bytes (< 7 MB),
  sha256 3f23f47bc1aa4ee71df4e9e93ada7898ac31ee244c95c61d009949d653f3a2de
- text.md: 52,734 bytes, UNCHANGED,
  sha256 96dc9fefba25651f35a6d4769929a45cfe0b677a5e4989114952feec498bdc30
- ABSTRACT.txt: 493 bytes, UNCHANGED,
  sha256 b0cf8e1852a5754e4f97c2bb47775cfe897e1bc98d51188c9e653a369cc38e1d
- SVG sha256 (first 16 chars): p1 68d49bdf95560c3d, p2 96b3fb947916092b,
  p3 a7c78965e7756b09, p4 a26144c4f49d3bf6, p5 b029ddd095d507ba,
  p6 09e3de671f62de7a, p7 0a320a0ee061d8a4, p8 dc810ffb978f07f0

## Files

- Edition dir: /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-en-fr/
- Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-en-fr-p7-dec07/
  (build/, rebuild/, shipped-svg/, run-p7fix.log, run-rebuild.log,
  render_driver.sh, render.log, render-driver.out,
  render-driver2.out, freeze.log, p8-extract.log, p8-compare.log,
  occlusion.log, boxtitle.log, spill.log, print.txt, web.txt,
  print-layout.txt, web-layout.txt, old-sha.txt)
