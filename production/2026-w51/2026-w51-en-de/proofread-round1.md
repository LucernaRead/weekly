# Proofread round 1 — 2026-w51-en-de (self-pass, 2026-12-07)

Builder self-proofread on the rendered product (cards + print PDF +
.text.md), after build 2 (final). All 150 keys verified; facts
spot-checked against the core KIT's verified sources; all mechanical
gates run green.

## Method

- Read all 8 cards end to end (visual check, not file counts).
- Verified the registry against the core registry (page/level/key):
  150/150, keydiff=[].
- Verified the printed P8 keys in the rendered print PDF by direct
  prefix check: 150/150 verbatim.
- Spot-checked facts against the core KIT (Manchester City verdict
  figures, Ashes dates/scores, Strictly/Christmas No.1 dates, Woolworths
  figures, Bank of England figures, Buffett dates) — all unchanged from
  the core, which was verified at build time against BBC/ITV/Reuters.
- Ran all gates: run.py (TOTAL 150, 0 warnings), freeze baseline 8/8,
  freeze diff (adjudicated), p8 extract + compare CLEAN, occlusion 0,
  boxtitle 0 DEFECT, spill 0 SPILL, font minima 11.25pt, print/web text
  byte-identical, three-way check 150/150.

## Findings fixed during this build

1. **P8-keys overflow (build 1)** — the P8 answers block ended at
   y=2625, past the 2560 bottom and into the footer zone (footer rule
   2596, footer text 2624). Cause: German P8 notes are longer than the
   English originals (75 wrapped lines vs core's 65). Fix: shortened
   German P8 notes in two rounds (49 entries round 1, 10 more round 2);
   a simulator replicating Flow.para packing predicted the result
   (2493) before the rebuild. Build 2 confirmed: P8-keys end y=2493,
   67 units above the footer rule. Verified on the P8 card: the
   ANSWERS block ends well above the footer.
2. **P8 noted-set boundary flips (build 1)** — six match notes crossed
   the len<=12 print filter when translated (n24, n26, n39, n57, n58
   dropped from the printed notes; n41 added), which would have made
   p8.py compare SHORT/EXTRA_ONLY instead of CLEAN. Fix: reworded the
   six notes to restore the core's print status exactly (Schulende c,
   Tageswende a, Premiere a, geflügeltes Wort c, Remis a, Summe b).
   Verified: noted set 74 = core 74, compare CLEAN, keydiff=[].
3. **German quote rendering** — P4/P5 captions use „…" quotes; checked
   on the cards that they render correctly (Newsreader covers U+201E):
   „Knights of the Willow" (P4) and „Ally Pally" (P5) both display
   correctly.
4. **Masthead kicker fit** — "ENGLISCHE WOCHENZEITUNG · VOL.8 · CITY ·
   SPOTY · THE JUNGLE" measured 1621.5 ≤ 1797 available at spacing 5.5;
   verified on the P1 card: no clipping, no overlap with the logo.

## Spot-checks passed (no defect)

- TO-FILL: all 6 boxed, verbatim English, no invented values (T1–T6
  checked on P1/P3/P4/P6 cards).
- F-MAIL: editor's example letter + disclosure carried over exactly;
  no invented reader letter (P7 card).
- Q150: key kept in English; only the note is German (P8 card + p8
  compare keydiff=[]).
- "about 75%" market figure kept as in the core (known non-defect,
  Q84 key unaffected) — P6 chart + Q84.
- P5 photo two-letter sliver: part of the PD source photo (known
  non-defect) — visible on the P5 card, unchanged from the core.
- P1 IN BRIEF box: all three briefs inside the box, last line
  "million Woolworths shoppers. (p. 6)" does not spill (P1 card).
- P8 Reading Room caption on one line (P8 card).
- Footers: "Seite {n} von 8" on all 8 pages, no overlap with the left
  footer text (all cards).
- No internal labels / codes / week numbers / "cover" on reader-facing
  pages; excerpt in English; abstract in German with practice framing.
- No international politics; EN non-US news preference respected
  (unchanged from the core).

## Verdict

Round 1 status: CLEAN. Zero open findings. Independent proofreader to
verify (SOP §8 rule 4).
