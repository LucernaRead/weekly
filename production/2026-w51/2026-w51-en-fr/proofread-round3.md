# Self-proofread — round 3 — 2026-w51-en-fr (builder side)

Builder-side self-proofread of the re-rendered edition, after the P7
8th-attribution spacing fix. A fresh INDEPENDENT round-2 will still
follow per SOP §8 — this round-3 is the builder-side check, not the gate.
The independent round-2 (2026-12-07) returned FINAL — 0 issues on the
pre-fix build; this round re-verifies that build plus the single P7
render-only change. Gate logs are in
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-en-fr-p7-dec07/`.

## 1. Scope of the change — nothing but P7 spacing

- `content7.py:60-61` only: golden-quote line height 1.42 → 1.32,
  attribution line height 1.40 → 1.30. No text changed anywhere.
- SVG text-node diff, old vs new `p7-lang.svg`: 247/247 nodes, order and
  content byte-identical — only y positions moved.
- The other 7 SVGs are byte-identical to the round-2 build
  (p1 `68d49bdf95560c3d`, p2 `96b3fb947916092b`,
  p3 `a7c78965e7756b09`, p4 `a26144c4f49d3bf6`,
  p5 `b029ddd095d507ba`, p6 `09e3de671f62de7a`,
  p8 `dc810ffb978f07f0` — all match the FIX-LOG claims).
- `2026-w51-en-fr.text.md` (52,734 bytes,
  sha256 `96dc9fefba25651f35a6d4769929a45cfe0b677a5e4989114952feec498bdc30`)
  and `ABSTRACT.txt` (493 bytes,
  sha256 `b0cf8e1852a5754e4f97c2bb47775cfe897e1bc98d51188c9e653a369cc38e1d`)
  are unchanged — SHAs identical to the round-2 verification.
- Rebuild from the edition sources (updated `content7.py` included)
  reproduces all 8 shipped SVGs byte-identically, so the shipped
  sources and the shipped SVGs agree.

## 2. The P7 fix — verified in the SVG and by eye

Old (round-2 build): 8th quote whole in the middle column
(x=538.5, y=2503.92/2537.29) but its attribution
`—— From page 3 of this issue.` orphaned at the top of the drills
column (x=989.0, y=219.00). P7-main flow end 1919.

New (this fix, prescribed 1.32/1.30 values — sufficient on the first
try; no further tightening needed, unlike en-de which needed 1.22):

| item | position |
|---|---|
| 8th quote, line 1 | x=538.5, y=2457.72 |
| 8th quote, line 2 | x=538.5, y=2488.74 |
| 8th attribution | x=538.5, y=2540.76 — directly under its quote, same column, 19.24 inside the 2560 guide |
| THE DRILLS (drills column top) | x=989.0, y=228.00 — first element in the column, no stray line above it |

All 8 attributions are in the middle column (x=538.5), one-to-one
under their quotes (y=1608.08, 1741.32, 1874.56, 2007.80, 2141.05,
2274.29, 2407.52, 2540.76). P7-main flow end 1919 → 1871, now equal
to the core. The golden block reads normally at 1.32 — quote-to-
attribution gaps ~52 px, attribution-to-next-quote ~50 px, no
cramping, no overlap. Verified by eye on the re-rendered P7 card:
8 quotes + 8 attributions, one-to-one, drills column top clean.

## 3. Gates — all re-run after the fix, all green

| gate | result |
|---|---|
| run.py (scratch copy) | rc=0, TOTAL 150, MODEL 99 words, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE |
| freeze.py diff (core-en vs fr) | rc=0, output byte-identical to the cascade run: added CJK 9 (all U+3000), added Latin 261 |
| p8.py extract | 150/150, noted set 74/150 (same as core) |
| p8.py compare | CLEAN, missing=[], extra_count=0, keydiff=[150] (translated label) |
| occlusion_audit.py | selftest OK (all 6 planted classes fired), 0 flags |
| boxtitle_check.py | 22 titles, 193 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal |
| spill_sweep.py | 36 boxes, 155 candidates, 0 SPILL, 155 OBSERVE (candidates 153 → 155 from the P7 re-wrap; all OBSERVE, same adjacent-column pattern as core) |
| print vs web pdftotext | byte-identical, raw 47,111 B and -layout 101,758 B |
| web PDF text layer | real text layer: 47,111 text bytes extracted |
| pages / size | 8 pages, 1462.5 × 2025 pts; web PDF 1,844,031 B (< 7 MB) |

## 4. P8 keys — last baseline measured on the rendered print PDF

Last answers-zone baseline (PyMuPDF span origin on page 8, NOT the
flow cursor): pdf-y 1919.09 → **2558.78 SVG units** — 1.22 inside
the 2560 guide, unchanged from the cascade measurement. Footer rule
at 2596 (37.2 clear); footer text at 2624. Visually confirmed on the
P8 card: the answers zone ends cleanly above the footer rule.

## 5. Visual check — all 8 cards viewed

`cards/p1-front.png` … `p8-test.png` viewed in full. No overflow,
overlap, cut-off, footer intrusion or stray fragments on any page.
- P1: clean; TO-FILL T1/T2 boxed; Word of the Week last French line clean.
- P2: clean; section-B instruction split identical to the core.
- P3: "open two days apart" twice, TO-FILL T3 boxed, clean.
- P4: new E2 sentence and daylight E3 box both visible and clean;
  TO-FILL T4/T5 boxed.
- P5: "more than double the 750,000" visible and clean.
- P6: TO-FILL T6 boxed, clean.
- P7: the fix — 8 quotes + 8 attributions one-to-one, 8th
  attribution directly under its quote; drills column top clean;
  Readers' Corner, example letter + disclosure, NEXT WEEK all clean.
- P8: answers zone ends cleanly above the footer rule; Q150 French
  label visible in full; MODEL box clean.

## 6. E1–E4 still present; checklist re-verified

- Old wording 0× in both PDF text layers (raw and -layout):
  "three days", "trois jours", "comes in, and Mark Wood is out",
  "under lights", "evening session is the hardest",
  "That is double the 750".
- New wording present in the re-rendered product: "two days apart",
  "Two films, two days" (×2), "more than double the 750,000";
  E2 ("Josh Tongue comes in for Gus Atkinson. Mark Wood is already
  out of the rest of the series…") and E3 ("…played in daylight,
  with a red ball…") confirmed in the P4 SVG text nodes and by eye
  on the P4 card (both wrap across text nodes, so a flat-string grep
  misses them — the nodes themselves were read).
- TO-FILL ×6, verbatim, boxed, unfilled: T1–T6 all present in the
  print text layer.
- No internal labels on reader-facing pages: "2026-w51" / "w51" 0×
  in the print text layer.
- ABSTRACT.txt unchanged (493 bytes, French, single line, practice
  framing, VOL.8, correct dates 14–20 décembre 2026).
- P7 attribution count in the print layer: 8 ("From page N of this
  issue"), all in the golden-sentences block.

## 7. Observations (non-blocking, not counted as issues)

- The two round-2 observations carry over unchanged (P8 section C
  "Thursday" line; "Fifty thousand fans" unverified): both live in
  content the fix did not touch, and neither is an issue.
- Render-lock incident: driver 1 (pid 102149) claimed the lock at
  21:59:02Z and was killed by a service restart before rendering;
  its owner.txt named a dead PID. Driver 2 (pid 2688, started
  22:01:04Z) kept polling; the stale lock was cleared before the
  30-minute window opened (not by me — I removed nothing) and
  driver 2 claimed the free lock at 22:22:49Z with 1,061 MB
  available, render.py rc=0, webpdf.py rc=0, lock released cleanly
  22:24:04Z. No other agent's lock was touched.

**Verdict: FINAL — 0 issues.**
