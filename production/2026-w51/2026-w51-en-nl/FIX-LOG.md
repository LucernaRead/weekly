# FIX-LOG — W51 en-nl cascade fixes (core-en build 7)

Edition `2026-w51-en-nl` (English target × Dutch reader, VOL.8).
Core `core-en` build 7 (round-4 independent proofread FINAL, 0 issues).
Cascade agent: 2026-12-07. No commit, no push, no change to the core
directory, weekly-direct untouched.

## What was wrong

The core's build-5/6/7 fixes had not yet been ported to this edition:

- **E1** — "three days" for the Dec 16 → Dec 18 film openings (two days apart).
- **E2** — Ashes team news: the old sentence said Tongue replaced Wood;
  in fact Tongue replaced Gus Atkinson, and Wood was already out of the
  rest of the series (core build-5 F2, plus build-7 "already").
- **E3** — The third Test is a day Test with a red ball, not under lights.
- **E4** — Meta's 1,536,000 removed accounts are more than double 750,000.
- **P7** — The 8th golden sentence's attribution
  `—— From page 3 of this issue.` had strayed to the top of the drills
  column (x=989.0, y=219.0), leaving the 8th quote (middle column,
  y=2474.20) unattributed. Confirmed by eye on the pre-fix P7 card:
  the stray line sat above THE DRILLS and the 8th quote had no
  attribution under it. Root cause: the Dutch P7 golden block runs
  longer than the core's (P7-main flow end 1919 vs core 1871), so the
  attribution no longer fit under its quote in the column — the same
  defect and cause as the en-it precedent. (The `.text.md` was correct
  throughout — only the rendering was wrong.)

## Fixes (content files only; svglib.py untouched)

### E1 — "three days" → "two days" (5 places)

- `content34.py:17` lede: `Two of the biggest films of the year open
  three days apart.` → `... open two days apart.`
- `content34.py:17` same-paragraph closing sentence: `Two films, three
  days — and one very busy cinema.` → `Two films, two days — and one
  very busy cinema.`
- `content7.py:52` golden sentence: `Two films, three days — and one
  very busy cinema.` → `Two films, two days — and one very busy cinema.`
- `content7.py:69` Q102 stem: `“Two ___, three days — and one very busy
  cinema.”` → `“Two ___, two days — and one very busy cinema.”`
  (Q102 key `films` unchanged.)
- `ABSTRACT.txt`: `twee blockbusters in drie dagen` → `twee blockbusters
  in twee dagen`.

### E2 — Ashes paragraph, whole-sentence replacement (content34.py:106)

- Old: `England have made one change: Josh Tongue comes in, and Mark Wood
  is out with a knee injury.`
- New: `England have made one change: Josh Tongue comes in for Gus
  Atkinson. Mark Wood is already out of the rest of the series with a
  knee injury.`
- Byte-identical to core build-7 line 106. It carries both halves of
  the correction: the build-5 F2 attribution fix (Tongue replaced
  Atkinson, not Wood) and the build-7 "already" (Wood was already out
  before this change).

### E3 — WHY ADELAIDE? box (content34.py:117)

- Old: `The third Test is played under lights — and the evening session
  is the hardest time to bat.`
- New: `The third Test is played in daylight, with a red ball — and the
  first session, in the Adelaide heat, is the hardest time to bat.`
- Byte-identical to core build-7 line 117.

### E4 — Woolworths paragraph (content56.py:17)

- Old: `That is double the 750,000 it reported at the end of June.`
- New: `That is more than double the 750,000 it reported at the end of
  June.`
- Byte-identical to core build-7 line 17.

### P7 — 8th golden-sentence attribution (rendering only)

- `content7.py:60-61`: golden-quote line height 1.42 → 1.32, attribution
  line height 1.40 → 1.30. No text changed anywhere on P7.
- Effect: the golden block now ends ~48 px higher (P7-main flow end
  1919 → 1871, now equal to the core). The 8th quote sits at y=2428.00
  in the middle column and its attribution `—— From page 3 of this
  issue.` is back under it at y=2511.04, same column; the drills column
  top is clean (THE DRILLS header starts there). 8 quotes + 8
  attributions, one-to-one, verified in the SVG and by eye on the P7 card.

## Dependency check (before editing)

No exercise key or stem depends on the four fixed passages: the only
other "750,000" hits are quiz options (`content56.py:32,125`,
`content8.py:52` — option figures, untouched); no exercise mentions
Wood, Atkinson, "under lights", or "double the". Q102 key `films`
unchanged. `content34.py:17,106,117`, `content56.py:17`,
`content7.py:52` are byte-identical to the core after the fixes;
`content7.py:69` differs only in the Dutch instr label (`Invullen`
vs `Fill in`).

## Verification

- Old wording grep across all `.py` + `ABSTRACT.txt` + `.text.md` +
  both PDF text layers: 0 occurrences (`three days`, `drie dagen`,
  `comes in, and Mark Wood`, `under lights`, `evening session`,
  `That is double the 750,000`). New wording present in all spots
  (sources, `.text.md`, both PDF text layers; the E2 sentence is
  confirmed in the SVG text nodes and the -layout text — pdftotext
  raw interleaves the P4 columns mid-sentence, so the sentence spans
  two raw lines).
- Target-layer diff vs core (`diff -u` on all five content files):
  every differing line is Dutch explanation layer (glosses, bridges,
  exercise type/instr labels, registry notes, taglines, section
  subtitles, "— Pagina N —") plus the two P7 spacing lines. No
  article text, headline, stem, or key differs.
- `run.py` (scratch copy only): rc=0, zero warnings, TOTAL 150,
  MODEL 99 words, 0 overflow / wide. Flow ends unchanged from build 2
  except P7-main 1919 → 1871 (= core).
- SVG changes vs pre-fix baseline: p3, p4, p5, p7 only; p1, p2, p6, p8
  byte-identical. Text-node diff: exactly the four fixes plus re-wrapping.
- `.text.md` re-exported from the fixed sources: 51,675 bytes
  (was 51,589; +86 bytes = exactly the sum of the seven replacement
  deltas, so the diff vs pre-fix is exactly the 6 fixed lines: E1 lede,
  E2, E3, E4, golden sentence, Q102 stem). Registry keydiff vs core
  still [150] only (translated Q150 label, as before).
- `freeze.py diff` (core vs edition SVG): output byte-identical to the
  pre-cascade baseline — added CJK 9 (all U+3000), added Latin strings
  274. ADJUDICATED PASS — every added/removed string is the Dutch
  explanation layer; no target-content difference.
- `p8.py extract`: 150/150, noted set 74/150 (same set as core and as
  the pre-cascade baseline).
- `p8.py compare` vs core: CLEAN, missing=[], extra_count=0,
  keydiff=[150] — identical to the pre-cascade baseline; p8-test.svg
  byte-identical.
- `occlusion_audit.py`: selftest OK, 0 flags.
- `boxtitle_check.py`: 22 titles, 194 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal (body lines 193 → 194 from the E2 re-wrap).
- `spill_sweep.py`: 36 boxes, 154 candidates, 0 SPILL, 154 OBSERVE
  (candidates 151 → 154 from the re-wraps).
- `pdftotext` print vs web: byte-identical, 46,828 bytes (raw) and
  100,270 bytes (-layout). Web PDF carries a real text layer.
- P8 last key baseline measured from the rendered print PDF (PyMuPDF
  span origin, NOT the flow cursor): 2558.8 SVG units — 1.2 inside the
  2560 guide; descender bottom 2562.8; footer rule at 2596, 37.2 clear.
  P8 min font 11.25pt.
- 8 cards viewed one by one: P3 shows "two days" twice; P4 shows the
  new E2 sentence and the daylight E3 box; P5 shows "more than double
  the 750,000" (Q65 option "750,000 accounts" unchanged); P7 shows the
  golden sentence and Q102 with "two days" and the 8th attribution back
  under its quote; P1/P2/P6/P8 unchanged and clean, no overflow, no clip.

## Files

- Print PDF: `The-Lucerna-VOL8-en-nl.pdf` — 16,613,598 B, sha256
  `4bd3ad44b287f72e8667f91039e804d575b64f7a8ece5907ba35f526e341f9d1` (was 16,613,530 B,
  `919112366421b6a2c02de230dd07b680797029cbd2027401c5bfe3192b058cdb`).
- Web PDF: `The-Lucerna-VOL8-en-nl.web.pdf` — 1,840,125 B, sha256
  `d020077def97a38e1ac2f6352ade21584142964d210b0e2c72a7ba612f67f448` (was 1,840,056 B,
  `e7fb60151dd7d3a0ecd6f17a02b8415a3bab17913090bcda47b4de5a8247521c`).
- Text export: `2026-w51-en-nl.text.md` — 51,675 B, sha256
  `c5ae926708d648db75edcb62a40f14937b883b8d208bf3f24b03a2b24ff1ca97` (was 51,589 B,
  `02be36e650a10b891693c5f45fe723ddc18b6c1a4da4c3fefb32756b23b8c5d8`).
- ABSTRACT.txt: 401 B, sha256
  `b6183c9ca87181906349d66d79ba59f3e720592e011d2af29610d1e719757bfa` (was 401 B,
  `f0911cfd075f3998551f73cbbefe562699ae6fd58a8965a90760e07ca67b4425`).
- SVG sha256 (first 16 chars): p1 80f4e6dfaf9b2dc5, p2 34195bcd6e685a48,
  p3 d318ef8a9bf5ae3a, p4 03d23aa694c90d28, p5 55016048ca2a0d24,
  p6 4fca1fb664493bce, p7 583c81c36ea90c85, p8 bfe6347e47498477
  (p1/p2/p6/p8 unchanged from build 2).
- Cards: cards/ P1–P8 PNG 1950×2700, 9,339,230 B total (8 files).

## Status

All gates green. Rendered 2026-12-07 21:15–21:19Z (render lock
`cascade-en-nl-dec07`, claimed 21:15:53Z after the lock churned through
it-fr / ja-it / it-es / it-en / it-de / ja-nl / ja-zh-tw / ja-es holders,
memory available 1360 MB, render rc=0 21:18:03Z, webpdf rc=0 21:19:29Z,
released cleanly 21:19:29Z — it-es fanout re-claimed the same second).
No commit, no push — handoff to the coordinator.

## Scratch

- /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-cascade-en-nl-dec07/
  (build/, run-cascade.log, export-cascade.log, export_text_fanout_nl.py,
  render_driver.sh, render.log, render-driver.out, freeze.log,
  p8-extract.log, p8-compare.log, occlusion.log, boxtitle.log, spill.log,
  print.txt, web.txt, print-layout.txt, web-layout.txt, print-flat.txt,
  web-flat.txt, print-layout-flat.txt, web-layout-flat.txt, diff-*.txt,
  pre-sha.txt, post-sha.txt, pre-svg-sha.txt, post-svg-sha.txt,
  post-svg-short.txt, post-copy-svg-sha.txt)
