# Proofread round 1 (builder self-check) — 2027-w01-pt-fr

Not FINAL; independent round follows.

- Read all 8 cards (p1–p8) after final render: no overflow, overlap,
  footer intrusion or clipped caption seen; French furniture, glosses,
  bridges, captions and P8 notes render in place; Portuguese core
  unchanged visually.
- Text export read for the explanation layer: furniture, 5 Note glosses
  + P1 bridge, instruction bridges/labels, And-you prompts, captions,
  reader-letter disclosure, answers head and all 150 answer notes are
  French; no Portuguese explanation residue found (fact boxes, error
  clinic, quotes, matching definitions stay Portuguese per scope).
- Answers: p8.py compare CLEAN 150/150 vs core (missing/extra/keydiff
  empty); AST stems/keys identical except Q150 printed key.
- Dates/weekdays: `date -d` Mon 2027-01-04 … Sun 2027-01-10 matches
  furniture and French notes (lundi 4 … samedi 9).
- Issues found and fixed during build, then full gates re-run:
  1. P8 instruction label too long (occlusion TEXTX ×2) -> Associer.
  2. Two fact-box strings translated via note-string collision
     (P2 discount rule, P5 ENEM dates) -> reverted to Portuguese.
- TO-FILL: 14 placeholders verbatim from core, by design; not a defect.
- Remaining: independent proofreading round; TO-FILL fill at close.
