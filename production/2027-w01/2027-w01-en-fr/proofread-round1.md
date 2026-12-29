# Proofread round 1 (builder self-check) — 2027-w01-en-fr (VOL.11)

Not FINAL, not self-certified. Independent proofread still required.

## Scope done in full

- Core verified first: core-en FINAL (independent round 3, zero
  findings); four core SHA re-hashed and matching KIT/round 3
  (text d0be91a1… 51,788 B; print a219efda… 733,808 B;
  web a9995ea4… 340,602 B; ABSTRACT 55cab0d7… 425 B).
- All French explanation strings read in full via text-export diff
  vs core (furniture, notes, glosses, exercise instructions,
  captions, Readers' Corner, example-letter disclosure, P8 answer
  notes 1–150): meaning preserved, French grammar/spelling/accents
  clean, glossed words occur in the body. No English explanation
  furniture remains (scan for Note:/Answers/Complete the/Multiple
  choice/Reading level: only core article sentences and the core
  byline hit, same as en-de reference).
- Core layer untouched: freeze baseline 8/8 core SVGs byte-identical;
  freeze-diff removed strings are explanation/furniture/captions
  only; added English fragments are re-wrapped core lines.
  Added CJK = 8, all U+3000 ideographic space (furniture separator,
  SOP §1.1), no CJK text added.
- All 150 answers: registry-generated (dump_reg 150; by page
  10/17/18/18/18/18/12/39; A2 60 / B1 68 / B2 22); p8.py compare
  CLEAN, noted set 76 = core 76, missing=[] extra=0,
  keydiff=[150] only (writing note translated to French).
  Answer notes checked against articles (dates, 32 ties, 7-3,
  118 runs, 1,157 honours, model 92 words).
- 8 cards inspected visually (p1–p8 PNG): no overflow, overlap,
  footer intrusion or clipped text; French captions match images;
  credits present (SCG unknown author PD; Edinburgh George
  Washington Wilson PD; Sydney Dinkum CC0; Alexandra Palace
  Robert-brook CC0; Sky Tower August Dominus CC0; Johnson
  Reynolds PD).
- Weekdays verified with `date -d` (Europe/London): Jan 3 Sun,
  Jan 4 Mon – Jan 10 Sun, Jan 11 Mon, Jan 25 Mon 2027;
  Dec 28 Mon 2026 — all printed weekday/date pairs agree,
  incl. French furniture dates.
- TO-FILL markers match core exactly: T1 ×2 (P1+P4), T2 P4, T3 P5,
  T4 P6, T5 P6 (6 in text export). No answer depends on a TO-FILL.
- Golden sentences: 8, each with French "De la page N de ce numéro"
  attribution, core wording unchanged.
- ABSTRACT.txt: French, single line, 535 B, no ASCII double quotes,
  VOL.11 / dates / 150 exercices / A2–B2 present.
- PDFs: pdftotext print = web byte-identical 49,649 B; flate q80
  text identical to raws; 8 pages both; fonts embedded.

## Retained unchanged (by design)

- Core English teaching text on P7/P8 (grammar explanations in the
  target language, as in core), English matching options, section
  titles and byline: core layer, byte-untouched.
- "Epiphany = la fête des rois mages" mirrors core wording
  ("feast of the wise men").

## Findings

Zero defects found in this self-check round; no source changes made
by the continuation agent (build was complete; continuation
rendered, verified and documented only).

Verdict: builder self-check clean — ready for independent proofread.
Not FINAL.
