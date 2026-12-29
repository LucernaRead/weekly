# Proofread round 1 (builder self-check) — 2027-w01-en-es (VOL.11)

Not FINAL, not self-certified. Independent proofread still required.

## Scope done in full

- Core verified first: core-en FINAL (independent round 3, zero
  findings); four core SHA re-hashed and matching KIT/round 3
  (text d0be91a1… 51,788 B; print a219efda… 733,808 B;
  web a9995ea4… 340,602 B; ABSTRACT 55cab0d7… 425 B).
- All Spanish explanation strings read in full via freeze diff
  (334 added strings, P1–P8: furniture, notas, glosses, exercise
  instructions, captions, Readers' Corner, example-letter disclosure,
  P8 answer notes) against the removed English strings: meaning
  preserved, Spanish grammar/spelling/accents clean, glossed words
  occur in the body. No English explanation furniture remains (scan
  for Note:/Answers on/Page … of/Fill in/Match the words/Correct it/
  English Weekly/Complete the sentence/Multiple choice: zero hits).
- Core layer untouched: freeze baseline 8/8 core SVGs byte-identical;
  freeze-diff removed strings are explanation/furniture/captions
  only; added English fragments are re-wrapped core lines.
  Added CJK = 7, all U+3000 ideographic space (furniture separator,
  SOP §1.1), no CJK text added.
- All 150 answers: registry-generated (dump_reg 150; by page
  10/17/18/18/18/18/12/39; A2 60 / B1 68 / B2 22); p8.py compare
  CLEAN, noted set 76 = core 76, missing=[] extra=0,
  keydiff=[150] only (writing note translated to Spanish).
  Answer notes checked against articles on the P8 card
  (dates, 32 ties, 7-3, 118 runs, 1,157 honours, model 92 words).
- 8 cards inspected visually (p1–p8 PNG): no overflow, overlap,
  footer intrusion or clipped text; Spanish captions match images;
  credits present (SCG unknown author PD; Edinburgh George
  Washington Wilson PD; Sydney Dinkum CC0; Alexandra Palace
  Robert-brook CC0; Sky Tower August Dominus CC0; Johnson
  Reynolds PD).
- Weekdays verified with `date -d` (Europe/London): Jan 4 Mon –
  Jan 10 Sun 2027, Jan 3 Sun, Jan 11 Mon, Jan 17 Sun, Jan 25 Mon;
  Dec 25 Fri, 26 Sat, 27 Sun, 28 Mon, 30 Wed 2026 — all printed
  weekday/date pairs agree, incl. Spanish furniture dates.
- TO-FILL markers match core exactly: T1 ×2 (P1+P4), T2 P4, T3 P5,
  T4 P6, T5 P6 (6 in text export). No answer depends on a TO-FILL.
- Duplicate-word scan: hits are export artefacts only
  (headword + gloss). Golden sentences: 8, each with Spanish
  "De la página N de este número" attribution, core wording unchanged.
- ABSTRACT.txt: Spanish, single line, 560 B, no ASCII double quotes,
  VOL.11 / dates / 150 exercises / A2–B2 present.

## Retained unchanged (by design)

- Core English teaching text on P7/P8 (grammar explanations in the
  target language, as in core), English matching options and
  section titles, bylines: core layer, byte-untouched.
- "Epiphany = la fiesta de los Reyes Magos" renders core
  "feast of the wise men" in native Spanish terms.

## Findings

Zero defects found in this self-check round; no source changes made
by the continuation agent (build was complete before the restart;
continuation rendered, verified and documented only).

Verdict: builder self-check clean — ready for independent proofread.
Not FINAL.
