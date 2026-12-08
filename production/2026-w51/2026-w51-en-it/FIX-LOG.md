# FIX LOG — W51 en-it cascade fixes (build 4)

Edition `2026-w51-en-it` (English target × Italian reader, VOL.8).
Core `core-en` build 7 (round-4 independent proofread FINAL, 0 issues).
Cascade agent: second dispatch (E2 instruction corrected by the coordinator).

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
  y=2509.92–2543.29) unattributed. Root cause: the Italian P7 golden
  block runs ~65 px longer than the core's, so the attribution no longer
  fit under its quote in the column. (The `.text.md` was correct
  throughout — :865-867 — only the rendering was wrong.)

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
- `ABSTRACT.txt`: `due grandi film in tre giorni` → `due grandi film in
  due giorni`.

### E2 — Ashes paragraph, whole-sentence replacement (content34.py:106)

- Old: `England have made one change: Josh Tongue comes in, and Mark Wood
  is out with a knee injury.`
- New: `England have made one change: Josh Tongue comes in for Gus
  Atkinson. Mark Wood is already out of the rest of the series with a
  knee injury.`
- This is the core build-7 wording verbatim. It carries both halves of
  the correction: the build-5 F2 attribution fix (Tongue replaced
  Atkinson, not Wood) and the build-7 "already" (Wood was already out
  before this change). The "insert already only" variant was rejected by
  the coordinator: it would have left the misleading pairing and missed
  "of the rest of the series".

### E3 — WHY ADELAIDE? box (content34.py:117)

- Old: `The third Test is played under lights — and the evening session
  is the hardest time to bat.`
- New: `The third Test is played in daylight, with a red ball — and the
  first session, in the Adelaide heat, is the hardest time to bat.`

### E4 — Woolworths paragraph (content56.py:17)

- Old: `That is double the 750,000 it reported at the end of June.`
- New: `That is more than double the 750,000 it reported at the end of
  June.`

### P7 — 8th golden-sentence attribution (rendering only)

- `content7.py:60-61`: golden-quote line height 1.42 → 1.32, attribution
  line height 1.40 → 1.30. No text changed anywhere on P7.
- Effect: the golden block now ends ~48 px higher (P7-main flow end
  1919 → 1871). The 8th quote sits at y=2463.72/2494.74 in the middle
  column and its attribution `—— From page 3 of this issue.` is back
  under it at y=2546.76, same column; the drills column top is clean
  (ERROR CLINIC content starts there). 8 quotes + 8 attributions,
  one-to-one, verified in the SVG and by eye on the P7 card.

## Dependency check (before editing)

No exercise key or stem depends on the four fixed passages: the only
other "750,000" hits are quiz options (`content56.py:32,125`,
`content8.py:52` — option figures, untouched); no exercise mentions
Wood, Atkinson, "under lights", or "double the". Q102 key `films`
unchanged.

## Verification

- Old wording grep across all `.py` + `ABSTRACT.txt`: 0 occurrences
  (`three days`, `comes in, and Mark Wood`, `under lights`,
  `evening session is the hardest`, `That is double the 750,000`,
  `in tre giorni`).
- `run.py` (scratch copy only): rc=0, zero warnings, TOTAL 150.
- SVG changes vs pre-fix baseline: p3, p4, p5, p7 only; p1, p2, p6, p8
  byte-identical.
- `freeze.py diff` before → after (`--strict-latin`, rc=1 as expected):
  p1/p2/p6/p8 +0/−0; p3 +2/−2 (E1 lede + closing lines); p4 +9/−7
  (E2 sentence re-wrap + E3 box re-wrap); p5 +2/−2 (E4 re-wrap);
  p7 +3/−3 (golden quote + Q102 stem re-wrap); added CJK 0.
  ADJUDICATED PASS — every added/removed string is exactly one of the
  four fixes, nothing else.
- `.text.md` regenerated from the sources: diff vs pre-fix is exactly
  6 lines (E1 lede, E2, E3, E4, golden sentence, Q102 stem). Registry
  keydiff vs core still [150] only (translated Q150 label, as before).
- `occlusion_audit.py`: selftest OK, 0 flags.
- `p8.py extract`: noted set 75/150 (same set as baseline).
- `p8.py compare` vs core: EXTRA_ONLY, missing=[], extra=[41]
  (adjudicated acceptance per DECISION.md), keydiff=[150] — identical
  to the pre-fix baseline; p8-test.svg byte-identical.
- `boxtitle_check.py`: 0 DEFECT.
- `spill_sweep.py`: 0 SPILL.
- `pdftotext` print vs web: byte-identical, 46,648 bytes (raw) and -layout byte-identical too. Web PDF carries a real text layer.
- P8 lowest printed baseline y=2558.8 (footer hline 2596), inside the
  2560 line — verified in the SVG (NOT flow cursor) and on the P8 card.
- 8 cards viewed one by one; P7 attribution position confirmed by eye.

## Files

- Print PDF: `The-Lucerna-VOL8-en-it.pdf` — 16,615,083 B, sha256
  `fc02bb9a16f9e6330007b37474f59e8cc892da6bb8f7fb6030a42fb5ac016641` (was 16,615,044 B,
  `d785ad01b46793f2f5f29e4ba8da312c43c47778ea3cb205b540991091958d8e`).
- Web PDF: `The-Lucerna-VOL8-en-it.web.pdf` — 1,841,599 B, sha256
  `d05352b8bc52fb67feef4aa0a1ceca14d4614ca19c68d7ba49189548708cd8c0` (was 1,841,559 B,
  `a43874d336ddf11987223c3447173ec77fe84b973f09040c5c201ce21c75f75d`).
- Text export: `2026-w51-en-it.text.md` — 51,864 B, sha256
  `ab9b7c82c4920d51b9422f567239ed9e3ec1d8a5a4fe4a653bbdc7907cf3c8a9` (was 51,778 B,
  `b113b1e9188e608f98d5f47957597d97869fb4527667b1ca1d349405a1c356da`).

## Status

All gates green. Rendered 2026-12-07 20:12–20:14Z (render lock `en-it-cascade-w51`, claimed 20:12:47Z, released 20:14:55Z). No commit, no push — handoff to the coordinator.
