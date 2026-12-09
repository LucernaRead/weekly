# Proofread round 1 (self) — 2026-w51-nl-en

- Agent: `fanout-nl-en-dec08` (builder self-pass)
- Date: 2026-12-09
- Material read: the exported `2026-w51-nl-en.text.md` in full (1,355
  lines, 55,681 B, re-exported after the F2 gate fixes) + all 8 rendered
  pages viewed as cards (72 dpi PNGs from the slimmed print PDF,
  `scratch-fanout-nl-en-dec08/cards/p1.png` … `p8.png`).
- This is a SELF-pass only. It is NOT a FINAL certification. Independent
  proofread (round 2) follows; publish is HELD until it lands FINAL.

## What was checked

- Full read of the exported text, page by page: all 8 article texts,
  boxes, captions, gloss lines, section instructions, all 150 exercise
  stems, the P8 test sections A–H, the model text (98 words) and the
  full Answers appendix (1–150).
- Every key against its stem and its article fact: multiple-choice
  options match the article numbers/dates (17 Dec deadline, 15 Jan
  advice, 19 Dec holidays, 13 Dec timetable, 35 points, 15 Dec Senate
  vote, 18 Dec Serious Request, 3 Jan darts final, 27 Dec Magisch
  Maastricht, 34th Dickens edition, 1981 = 2000 − 19, 70 = 41 + 29,
  100 = 41 + 29 + 18 + 12). Past-tense keys (won/maakte/scoorde/reed)
  match the parenthetical infinitives; present-perfect keys match
  hebben/zijn stems; the P8 chronicle cloze (Q113–120) matches the
  front-page facts.
- Translation exercises Q137–140: Q137/Q138 keys are the sanctioned
  English sentences; Q139/Q140 stems are English with Dutch keys
  frozen ("De kerstvakantie begint op zaterdag 19 december.",
  "De Eerste Kamer kan het Belastingplan alleen aannemen of verwerpen,
  niet wijzigen.").
- Golden sentences: all 8 quoted verbatim in the P7 list and in the
  articles (checks.py: quoted 1× / unquoted 2× in both core and
  edition).
- Furniture: masthead tagline, kicker, badge, footer, page lines
  ("Page N of 8"), box titles with Dutch label + English gloss,
  "Answers on page 8", TO-FILL notice (P4, English, 1×). No internal
  labels, week codes or language codes left in the edition
  (checks.py: forbidden strings 0).
- P7 letters box: Joris example letter in Dutch, dt_nl disclosure in
  Dutch, English disclosure ("No real letters had arrived by press
  time…") and closing line ("Example letter, not a real letter. Send
  us yours — in VOL.9!") present; attributions tight to the quotes.
- P8 answers: all 150 present, 1–150, Q150 shows only its note
  ("150. ✓ See the model text in section H on this page (98 words)").
- Visual check of all 8 cards: no overflow, no overlap, no truncation,
  no orphan, no wrong image, no footer intrusion. P1 boxes fit; P2
  "ZO ONTHOUD JE HET　Recall" box fits and the facts box contains its
  last line; P4 "SPEELRONDE 16: NOG ONBEKEND" title stays inside its
  box (inherited +40.5px, see below); P6 "DE GRAFIEK　Chart" fits;
  P7 three columns + letters box + sentences + VOL.9 band all fit;
  P8 keys end 8.7 units above the column bottom, 72.7 above the footer.
- English layer: glosses, notes and instructions read as natural
  English; no Chinese left in visible text (CJK in edition SVG text 0;
  the only CJK in the sources is the frozen Q150 key and the svglib
  code docstring). No invented polls, quotes or accounts: every fact
  is the core's, byte-identical.

## Issues found

None. Verdict: **CLEAN — 0 issues.**

## Adjudicated, not defects (recorded for the record)

- Three-way check (c): 60/64 sentence-completion keys found on their
  own page. The 4 missing are adjudicated: Q45 "34" (fact on P2,
  exercise on P3 — cross-page reference); Q46 "1981" (computed,
  2000 − 19); Q59 "scoorde" (grammar production, past tense of
  "scoren" on P4); Q85 "70" (computed, 41 + 29; the numeral 70 also
  occurs in the issue at P3, "Jeroen Kramer (70)").
- P4 boxtitle OBSERVE (+40.5px, "SPEELRONDE 16: NOG ONBEKEND"):
  inherited from the core (identical in the core's own boxtitle
  check); left as-is, reported as OBSERVE.
- 73 spill OBSERVEs: observations only, 0 SPILL.
- Gloss prefixes: P1 uses "Note | " (bridge string) while P2–P6 use
  "Note — " (gloss helper) — the core's own two-separator design,
  faithfully preserved, not an inconsistency introduced by translation.
