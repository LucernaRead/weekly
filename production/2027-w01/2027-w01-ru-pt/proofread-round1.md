# Proofread round 1 (builder self-check) — 2027-w01-ru-pt

Not independent, not FINAL. Builder self-check only; a fresh
independent zero-finding round is still required before insert.

## Scope

- SOP + fan-out brief read in full; core-ru FINAL (round2-independent
  zero issues), core four SHA re-verified, TO-FILL ×6 by design.
- Explanation layer written natively in Portuguese (278-entry map,
  485 replacements + fix1.py); Russian core layer frozen (source diff
  vs core only explanation/furniture lines). Glossed Russian words
  occur in the body (check_core gloss fails 0); golden phrases 8 ×2
  verbatim with Portuguese gloss.
- All 150 answer notes read in text.md against keys; numbering
  1–150 continuous, by page 10/18/18/18/18/18/12/38, levels
  A2 41 / B1 84 / B2 25; model text 81 words.
- Dates/weekdays re-verified with `date -d` Europe/Moscow:
  4 Jan Mon, 7 Jan Thu (Рождество), 9 Jan Sat, 10 Jan Sun,
  11 Jan Mon, 14 Jan Thu.
- All 8 cards viewed in full: no overflow, overlap or footer
  intrusion; photos match captions/credits (Red Square CC0,
  Bolotnaya rink CC0, Bilibin «Morozko» 1932 public domain).
- TO-FILL exactly 6, verbatim from core, matching the KIT list.

## Findings during self-check (all fixed, gates rerun green)

1. Occlusion LINEX on P1 word-box note — shortened.
2. Boxtitle 5 DEFECT bilingual titles — suffix dropped/shortened
   (В ЭТОМ НОМЕРЕ SUMÁRIO; others Russian core title only).
3. P8 Morozko image initially skipped (keys end y 2260.65) —
   answer notes shortened/abbreviated; keys end 2231.27, image
   ends 2552.72.
4. Web flate q80 render diff 0.000533 > 0.0005 — q90, diff 0.000308,
   text layer byte-identical.

## Gates (final build)

run.py TOTAL 150, 0 warnings; check_core BAD 0 / gloss 0 / collisions
0; occlusion 0 flags; boxtitle 0 DEFECT; spill 0 SPILL; p8 compare
CLEAN 150/150; freeze baseline 8/8 byte-identical; freeze diff added
CJK only U+3000 (51); pdftotext print/web byte-identical 61,809 B.
Four SHA in WEEKLY-KIT.md. Not published; no git.
