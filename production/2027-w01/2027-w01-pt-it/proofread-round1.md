# Proofread round 1 (builder self-check) — 2027-w01-pt-it

Not FINAL; independent round follows.

- Read all 8 cards (p1–p8) after final render: no overflow, overlap,
  footer intrusion or clipped caption seen; Italian furniture, badge,
  glosses, bridges, captions and P8 notes render in place; Portuguese
  core unchanged visually.
- Explanation layer checked on the cards and in the text export:
  furniture, 5 Note glosses + P1 bridge, instruction bridges/labels,
  And-you prompts, captions, reader-letter disclosure, answers head and
  all 150 answer notes are Italian; no Portuguese explanation residue
  found (fact boxes, error clinic, quotes, matching definitions stay
  Portuguese per scope; gloss prefix `Nota — ` is identical in Italian).
- Answers: p8.py compare CLEAN 150/150 vs core (missing/extra/keydiff
  empty); AST stems/keys identical except Q150 printed key.
- Dates/weekdays: `date -d` Mon 2027-01-04 … Sun 2027-01-10 matches
  furniture and Italian notes (lunedì 4 … sabato 9).
- Issue found and fixed during build, then gates run on final files:
  two fact-box strings translated via note-string collision (P2
  discount rule, P5 ENEM dates) -> reverted to Portuguese before build.
- TO-FILL: 14 placeholders verbatim from core, by design; not a defect.
- Remaining: independent proofreading round; TO-FILL fill at close.
