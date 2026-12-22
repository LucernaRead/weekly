# proofread-round1 — 2026-w53 it-ja (builder self-check)

Builder self-check only. This is **not** an independent proofread and does
**not** certify FINAL. The edition is ready to send to independent
proofreading.

## Checked

- Core FINAL verified (round 6, zero findings); core four SHA recomputed
  before and after the build, unchanged.
- Italian core layer frozen: translation applied only to the explanation
  layer via map.json two-phase count verification (271 entries,
  503 replacements + 5 ESERCIZI headings) plus four count-asserted fixes.
- Registry vs core: 150/150 n/page/level; keys identical except ex. 150
  open-task label; all 150 answer notes in Japanese.
- run.py TOTAL 150, zero warnings; freeze baseline 8/8, diff rc0;
  p8 CLEAN 150/150; occlusion 0; boxtitle 0/0/0; spill 0 SPILL.
- CJK JP face layering; pdffonts no SC/TC/KR; seam scan 724 joins,
  0 flags; enlarged QC crops inspected (P1 top/bridge, P4 match,
  P8 all printed notes).
- pdftotext print == web == raws byte-identical; render diff ≤0.0005;
  `.text.md` free of internal semantics, 0 standalone serif/sans lines.
- ABSTRACT Japanese single line, no ASCII double quotes, 150-question
  practice frame, facts checked against this issue.
- TO-FILL 11 occurrences / 8 groups, same order as core, unfilled;
  no reader letters invented (disclosed editor example, promise to VOL.11).
- Dates/weekdays verified with `date -d`; all 8 cards inspected visually.

## Observations for the independent proofreader / adjudication

1. FRASI quote «il brindisi è per tutti»: its P1 source line is the
   grey explanation sub-line, translated here (as in it-de), so the exact
   phrase now occurs once (P7) instead of twice. Same as published it-de.
2. Gloss shortenings for flow: P2 drops `la calza`, P6 drops
   `entrare in vigore` from the gloss list (both words remain in the
   articles; it-de dropped more).
3. P1 word-of-week box title kept Italian-only (appending 今週のことば
   overflowed the page edge; W52 it-ja also kept it Italian-only).
4. Match instruction shortened to 意味を合わせなさい (W52 form overflowed
   the column in P4/P8).
5. P3 main flow ends y=1592 against guide bottom 1560; last baseline
   1546, exercises head 1648 — visually clear, no overlap.
6. P7 B1 head set at 23.5 pt instead of 24 (kern-off measurement).

## Status

Self-check complete. Awaiting independent proofread. Not FINAL.
Not published.
