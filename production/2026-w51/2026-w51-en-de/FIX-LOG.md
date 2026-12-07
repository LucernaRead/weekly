# FIX LOG — W51 en-de cascade fixes (build 3)

Edition `2026-w51-en-de` (English target × German reader, VOL.8).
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
- **P7** — The 8th golden sentence straddled the column break: its first
  line sat at the very bottom of the middle column (y=2539.64) while its
  second line ("already playing.") and its attribution
  `—— From page 3 of this issue.` sat at the top of the drills column
  (x=989.0, y=223.50 / 277.87). The core keeps all 8 quotes whole in the
  middle column. (Pre-existing in the round-1-independent FINAL build,
  not caused by this cascade.)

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
- `ABSTRACT.txt`: `zwei Blockbuster in drei Tagen` → `zwei Blockbuster
  in zwei Tagen`.

### E2 — Ashes paragraph, whole-sentence replacement (content34.py:106)

- Old: `England have made one change: Josh Tongue comes in, and Mark Wood
  is out with a knee injury.`
- New: `England have made one change: Josh Tongue comes in for Gus
  Atkinson. Mark Wood is already out of the rest of the series with a
  knee injury.`
- Byte-identical to core build-7 line 106 (verified with `cmp`).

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

### P7 — 8th golden-sentence straddle (rendering only)

- `content7.py:60-61`: golden-quote line height 1.42 → **1.22**,
  attribution line height 1.40 → 1.30. No text changed anywhere on P7.
- **Deviation from the prescribed 1.32, documented:** the prescribed
  1.42→1.32 / 1.40→1.30 values (calibrated on en-it, whose golden block
  runs ~65 px longer than the core's) were tried first in the scratch
  build and verified empirically insufficient for en-de: they gain only
  ~46 px (q8 line 1: 2539.64 → 2493.44, line 2: 2524.46) and the
  attribution still flowed to the drills column (x=989.0, y=219.00) —
  the exact en-it orphan defect. En-de's golden block runs ~95 px
  longer than the core's (q1 at y=1560.77 vs core 1465.60: longer German
  bridge/glosses above the block), so ~68 px of gain were needed.
  Motto 1.22 (attribution kept at the prescribed 1.30) gains ~79 px
  and meets the stated criterion with margin.
- Effect: the 8th quote is now whole in the middle column
  (y=2460.54 / 2489.21) and its attribution `—— From page 3 of this
  issue.` sits directly below it at y=2538.88, same column, 21 px
  inside the 2560 guide; 8/8 attributions are in the middle column;
  the drills column top is clean (THE DRILLS heading first, y=228.00).
  P7-main flow end 1948 → 1841. Verified in the SVG and by eye on the
  P7 card (the 1.22 quotes still read normally).

## Dependency check (before editing)

No exercise key or stem depends on the four fixed passages: the only
other "750,000" hits are quiz options (`content56.py:32,125`,
`content8.py:52` — option figures, untouched); no exercise mentions
Wood, Atkinson, "under lights", or "double the". Q102 key `films`
unchanged.

## Verification

- Old wording grep across all `.py` + `ABSTRACT.txt`: 0 occurrences
  (`three days`, `drei Tagen`, `comes in, and Mark Wood`,
  `under lights`, `evening session`, `That is double the 750`).
  Same 0× in both PDF text layers (raw and -layout).
- Fixed lines byte-identical to core build 7: content34.py:17, :106,
  :117; content56.py:17; content7.py:52 (all verified with `cmp`).
  Source diff edition vs core after the fixes: 524 changed lines, all
  German explanation layer (glosses, bridges, type/instr labels,
  captions, P8 notes); no article text, stem, headline or key differs.
- `run.py` (scratch copy only): rc=0, zero warnings, TOTAL 150,
  MODEL 99 words. Flow ends identical to build 2 except P7-main
  1948 → 1841 (the spacing fix).
- SVG changes vs pre-fix baseline: p3, p4, p5, p7 only; p1, p2, p6, p8
  byte-identical. Text-node diff of the changed SVGs: exactly the four
  fixes plus re-wrapping, nothing else.
- `freeze.py baseline` (core self-reproduction): 8/8 SVGs
  byte-identical; core integrity intact.
- `freeze.py diff` core vs edition: **byte-identical to the builder's
  build-2 freeze-diff.json** — TOTAL added Latin strings 306, added
  CJK 20 (all U+3000), per-page counts exactly the build-2 numbers.
  ADJUDICATED PASS — the four fixes restored the build-2 freeze state.
- `.text.md` regenerated from the sources: diff vs pre-fix is exactly
  6 lines (E1 lede, E2, E3, E4, golden sentence, Q102 stem). Registry
  keydiff vs core [].
- `p8.py extract`: noted set 74/150 (same set as core and as the
  pre-cascade baseline). `p8.py compare`: CLEAN, missing=[],
  extra_count=0, keydiff=[] — identical to the pre-cascade baseline.
  p8-test.svg byte-identical to pre-fix.
- `occlusion_audit.py`: selftest OK, 0 flags.
- `boxtitle_check.py`: 22 titles, 207 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal (body lines 206 → 207 from the E2 re-wrap).
- `spill_sweep.py`: 36 boxes, 158 candidates, 0 SPILL, 158 OBSERVE
  (candidates 156 → 158 from the re-wraps).
- `pdftotext` print vs web: byte-identical, 47,014 bytes (raw) and
  100,022 bytes (-layout) byte-identical too. Web PDF carries a real
  text layer. Sorted-multiset diff of print text pre → post: only the
  four fixes (plus re-wrapped line fragments and blank lines from the
  re-flow); no other content changed. New wording present in both text
  layers (E2 sentence split across pdftotext line fragments, as
  expected; verified in the raw text and on the P4 card).
- P8 last key baseline measured in the rendered SVG (NOT flow cursor):
  y=2558.78 (cols 1–2) / 2556.02 (col 3) — identical to the independent
  proofreader's 2558.8 / 2556.0; inside the 2560 guide, 37.2 clear of
  the footer rule (2596). P8 min font 11.25pt (unchanged).
- 8 cards visually inspected one by one: P3 shows "two days" twice;
  P4 shows the new E2 sentence and the daylight E3 box; P5 shows
  "more than double the 750,000"; P7 shows the golden sentence and
  Q102 with "two days" plus the fixed 8th-quote attribution; P1/P2/P6
  unchanged and clean; P8 keys end above the footer. Final cards in
  `cards/` are byte-identical to the scratch renders inspected here.

## Files

- Print PDF: `The-Lucerna-VOL8-en-de.pdf` — 16,617,999 B, sha256
  `04ae335558402d30a826a87483d1a407c2cff23526ca3adccb0b828730bb51d5`
  → 16,618,039 B, sha256
  `d92465ae6628f2bfd92b434ab3b25660022ce27978e756eb002e4af23ff50bc1`.
- Web PDF: `The-Lucerna-VOL8-en-de.web.pdf` — 1,844,537 B (< 7 MB),
  sha256 `bae6193f6181c79450707e49f605eed65ac4847f622e7c1fd16d0da6f6c4d086`
  → 1,844,593 B (< 7 MB), sha256
  `4259655d27b46f10f7e2b8b55faba577bb73660fa0f532a1d2182228fe17245d`.
- Text export: `2026-w51-en-de.text.md` — 52,023 B, sha256
  `1fa104ad8973f9940220076abeff6e5202037bb709a9a05bc1cf92886e02c0e5`
  → 52,109 B, sha256
  `5258b9725da58394bb13b38684e5847c16b343c0b986440132a6e2b329c3dc3b`.
- ABSTRACT.txt: 451 B, sha256
  `ee92628b6ce79889db5880000ce1df80ad2f6e5c417240496600332e2a33ddb0`
  → 451 B, sha256
  `b91049b80b6df599fe5aa1c58ee34591455ebb884bc29fada6555754ae7c9ad3`.
- SVG sha256 (first 16 chars): p1 2ea35a159c366ba5, p2 555b7b9ce9c66f8a,
  p3 3aadc317a9af7130, p4 b9ff329b0e3c1960, p5 d2e64c2a17e0ebdc,
  p6 63cd468bc2f00ff1, p7 49ec81e273257d79, p8 4bda49ec8f786ae4.

## Status

All gates green. Rendered 2026-12-07 21:39–21:42Z (render lock
`cascade-en-de-dec07`, claimed 21:39:41Z, released 21:42:25Z;
render.py rc=0, webpdf.py rc=0). No commit, no push, no change to the
core — handoff to the coordinator.

## Note for the coordinator (out of scope, observed while checking)

The sibling en-fr cascade's P7 has the en-it orphan defect right now:
its 8th golden sentence is whole in the middle column (y=2503.92 /
2537.29) but its attribution `—— From page 3 of this issue.` sits
alone at the top of the drills column (x=989.0, y=219.00). Its FIX-LOG
does not mention a P7 fix. En-fr needs the same render-only spacing
treatment (its block runs ~60 px longer than the core's, so the
prescribed 1.32/1.30 values will likely suffice there).
