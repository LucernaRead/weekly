# FIX LOG — W51 en-ja cascade fixes (core build 7)

Edition `2026-w51-en-ja` (English target × Japanese reader, VOL.8).
Core `core-en` build 7 (round-4 independent proofread FINAL, 0 issues).
Cascade agent: 2026-12-07.

## What was wrong

The core's build-5/6/7 fixes had not yet been ported to this edition:

- **E1** — "three days" for the Dec 16 → Dec 18 film openings (two days apart).
- **E2** — Ashes team news: the old sentence said Tongue replaced Wood;
  in fact Tongue replaced Gus Atkinson, and Wood was already out of the
  rest of the series (core build-5 F2, plus build-7 "already").
- **E3** — The third Test is a day Test with a red ball, not under lights.
- **E4** — Meta's 1,536,000 removed accounts are more than double 750,000.
- **P7** — Checked, NOT broken: the 8th golden sentence's attribution
  `—— From page 3 of this issue.` sits directly below its motto in the
  same middle column (quote y=2379.03/2412.40, attribution y=2466.77,
  x=538.5), and the drills column top is clean (ERROR CLINIC starts
  there). No render-only spacing fix applied; content7.py:60-61 line
  heights unchanged (1.42 / 1.40). P7-main flow end was already 1871
  pre-cascade (KIT §3), same as en-it post-fix.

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
- `ABSTRACT.txt`: `2本の大作映画が3日間で公開` → `2本の大作映画が2日間で公開`.

### E2 — Ashes paragraph, whole-sentence replacement (content34.py:106)

- Old: `England have made one change: Josh Tongue comes in, and Mark Wood
  is out with a knee injury.`
- New: `England have made one change: Josh Tongue comes in for Gus
  Atkinson. Mark Wood is already out of the rest of the series with a
  knee injury.`
- Core build-7 wording verbatim (build-5 F2 attribution fix + build-7
  "already" + "of the rest of the series").

### E3 — WHY ADELAIDE? box (content34.py:117)

- Old: `The third Test is played under lights — and the evening session
  is the hardest time to bat.`
- New: `The third Test is played in daylight, with a red ball — and the
  first session, in the Adelaide heat, is the hardest time to bat.`

### E4 — Woolworths paragraph (content56.py:17)

- Old: `That is double the 750,000 it reported at the end of June.`
- New: `That is more than double the 750,000 it reported at the end of
  June.`

## Dependency check (before editing)

No exercise key or stem depends on the four fixed passages: the only
other "750,000" hits are quiz options (`content56.py:32,125`,
`content8.py:52` — option figures, untouched); no exercise mentions
Wood, Atkinson, "under lights", or "double the". Q102 key `films`
unchanged. The "lights" in `content12.py:171` is Christmas-market
lights, unrelated.

## Verification

- Old wording grep across all `.py` + `ABSTRACT.txt`: 0 occurrences
  (`three days`, `comes in, and Mark Wood`, `under lights`,
  `evening session is the hardest`, `That is double the 750,000`,
  `3日間で公開`).
- Target text vs core build 7 (AST comparison of article paragraphs,
  box text, exercise stems and keys): identical. Remaining diffs are
  only the Japanese explanation layer (glosses, bridges, exercise
  type/instr labels, registry notes, letters-page prose).
- `run.py` (scratch copy only): rc=0, zero warnings, TOTAL 150,
  MODEL 99 words. Flow ends unchanged from pre-cascade
  (P3-main 1694, P4-main 1375, P5-main 1375, P7-main 1871,
  P8-keys 2454).
- SVG changes vs pre-cascade baseline: p3, p4, p5, p7 only; p1, p2, p6,
  p8 byte-identical.
- `freeze.py baseline` (core self-reproduction): 8/8 SVGs
  byte-identical; core SVGs re-hashed unchanged after the run.
- `freeze.py diff` core vs edition: TOTAL added CJK 2095, added Latin
  142 — identical to the pre-cascade baseline.
- `freeze.py diff` pre → post (`--strict-latin`, rc=1 as expected):
  p1/p2/p6/p8 +0/−0; p3 +2/−2 (E1 lede + closing lines); p4 +9/−7
  (E2 sentence re-wrap + E3 box re-wrap); p5 +2/−2 (E4 re-wrap);
  p7 +3/−3 (golden quote + Q102 stem re-wrap); added CJK 0.
  ADJUDICATED PASS — every added/removed string is exactly one of the
  four fixes, nothing else.
- `.text.md` regenerated from the sources: diff vs pre-cascade is
  exactly 6 lines (E1 lede, E2, E3, E4, golden sentence, Q102 stem).
  Registry keydiff vs core [] (page/level/key identical for all 150).
- `occlusion_audit.py`: selftest OK, 0 flags.
- `p8.py extract`: noted set 76/150 (same set as baseline).
- `p8.py compare` vs core: EXTRA_ONLY, missing=[], extra=[38, 41]
  (adjudicated acceptance per DECISION.md), keydiff=[] — identical to
  the pre-cascade baseline; p8-test.svg byte-identical.
- `boxtitle_check.py`: 22 titles, 240 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal.
- `spill_sweep.py`: 36 boxes, 160 candidates, 0 SPILL, 160 OBSERVE.
- `pdftotext` print vs web: byte-identical, 47,816 bytes (raw) and
  -layout byte-identical too (101,547 bytes). Web PDF carries a real
  text layer.
- Old wording in both PDF text layers (whitespace-insensitive): 0× for
  every old phrase. New wording present in both layers (E1 4× "two
  days" in print incl. lede ×2, golden, Q102; E2/E3/E4 1× each).
- P8 last key baseline measured on the rendered print PDF (PyMuPDF
  span origin, NOT the flow cursor): 2558.8 SVG units — 1.2 inside the
  2560 guide; footer rule at 2596, 37.2 clear; P8 min font 11.25pt.
- 8 cards viewed one by one: P3 shows "two days" twice; P4 shows the
  new E2 sentence and the daylight E3 box; P5 shows "more than double
  the 750,000"; P7 shows the golden sentence and Q102 with "two days"
  and the 8th attribution directly under its motto; P1/P2/P6/P8
  unchanged and clean, no overflow, no clip.

## Files

- Print PDF: `The-Lucerna-VOL8-en-ja.pdf` — 23,335,594 B, sha256
  `fba6d021fda55e9893dadf48fddc303be73ac87b980a889b7dbbca9b5e2511f5` (was 23,335,535 B,
  `4ef8a93fac30614eb3d5fb53c4606ddd4a6b14a34805f022d5b395323c596f2f`).
- Web PDF: `The-Lucerna-VOL8-en-ja.web.pdf` — 2,139,768 B, sha256
  `ecdac8dd30f6ded66a310a0c765ab1b34e4f75e4a75f180b7a40bbda71daea15` (was 2,139,700 B,
  `9cf38c9304c0b7cdcb8048190b31abd3aa3a28695bc6bd9bea4c362d60ea39ac`).
- Text export: `2026-w51-en-ja.text.md` — 53,231 B, sha256
  `d0c7c25188ca13086ab3546f75d53db883c6a9aefcc28900e75227df5e47b86b` (was 53,145 B,
  `ac4201c2c171408827f1acd864891677b58723e12025081fff372f710e0a9c4b`).
- ABSTRACT.txt: 441 B, sha256
  `e730b0d9a4159afade6792c60423dcba19fd324049ebecd0d03e476d67034b15` (was 441 B,
  `52dc87d5f187f2b4e905821b0700099152e3ee1d6a85ea38869941713f11d1f1`).
- SVG sha256 (first 16 chars): p1 0254c4aab9dd6069, p2 4f080f6ee6d23451f,
  p3 781f9db14970f009, p4 4aa1b1f023b57a0b, p5 0ab81687ea6fc49d,
  p6 8f946fc3aee2abbd, p7 6263ec7593db5210, p8 38b63764e3280835.

## Status

All gates green. Rendered 2026-12-07 21:48–21:51Z (render lock
`cascade-en-ja-dec07`, claimed 21:48:07Z, released 21:51:31Z; memory
available 1,215 MB at claim). No commit, no push, core untouched —
handoff to the coordinator.
