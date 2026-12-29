# Proofread round 1 (builder self-proofread) — 2027-w01-pt-ru
NOT FINAL. Independent proofreading round still required.

- Read all 8 cards visually (P1–P8) and the full text export.
- Findings fixed during build: (1) P4-main + P8-keys FLOW OVERFLOW —
  Russian gloss/notes shortened, re-rendered, zero warnings;
  (2) Latin↔Cyrillic space collapse on cards (masthead, captions,
  answers) — svglib Cyrillic seam fix ported from en-ru, 10 P8 notes
  rewritten; spaces verified on re-rendered cards;
  (3) 2 fact-box strings caught by answer-note collisions reverted to
  Portuguese (P2 discount fact, P5 ENEM fact).
- Checked: badge pairing visible on P1 (ТЕКСТЫ ПО-ПОРТУГАЛЬСКИ /
  ПОЯСНЕНИЯ ПО-РУССКИ); footer/page line Russian on all pages;
  14 TO-FILL verbatim, no answer depends on them; weekdays Mon
  2027-01-04 … Sun 2027-01-10 via date -d; no Portuguese explanation
  remnants (grep); answers 150/150 vs core (p8 CLEAN).
- Remaining: independent full proofread (Russian style/grammar,
  answer-by-answer) before any FINAL verdict.
