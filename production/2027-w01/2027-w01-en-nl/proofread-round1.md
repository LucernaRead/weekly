# Proofread round 1 (builder self-check) — 2027-w01-en-nl (VOL.11)

Not FINAL, not self-certified. Independent proofread still required.

## Scope done in full

- Core verified first: core-en FINAL; four core SHA re-hashed and
  matching core KIT (text 22b450cb… 51,796 B; print 6c9148c3…
  733,808 B; web 6fc15350… 340,613 B; ABSTRACT 55cab0d7… 425 B).
  Q115 key wears, note "wears = derde persoon", consistent with
  P7 Q110 "crowd staat met wears" and the model text.
- All Dutch explanation strings read in full (furniture, opmerkingen,
  glosses, exercise instructions, captions, Readers' Corner,
  example-letter disclosure, P8 answer notes) against the core
  English: meaning preserved, Dutch grammar/spelling clean, glossed
  words occur in the body. No English explanation furniture remains
  (scan for Note:/Answers on/Page … of/Fill in/Match the words/
  Correct it: only core article sentences hit; exercise type
  "Paraphrase" rendered Dutch "Parafrase").
- Core layer untouched: freeze baseline 8/8 core SVGs byte-identical;
  freeze-diff removed strings are explanation/furniture/captions
  only; added English fragments are re-wrapped core lines.
  Added CJK = 21, all U+3000 ideographic space (furniture separator,
  SOP §1.1), no CJK text added.
- All 150 answers: registry-generated (dump_reg 150; by page
  10/17/18/18/18/18/12/39; A2 60 / B1 68 / B2 22); p8.py compare
  CLEAN, noted set 76 = core 76, missing=[] extra=0,
  keydiff=[150] only (writing note translated to Dutch).
  Answer notes checked against articles (dates, 32 ties, 7-3,
  118 runs, 1.157 honours, model 92 words).
- One defect found and fixed during gates: Q48 note "32 bekerwedstr."
  wrapped across the P8 answer-column break (p8 SHORT missing=[48]);
  shortened to "32 duels" in 4 places, rebuilt, all gates re-run
  green, P8 card re-inspected.
- 8 cards inspected visually (p1–p8 PNG): no overflow, overlap,
  footer intrusion or clipped text; Dutch captions match images;
  credits present (SCG unknown author PD; Edinburgh George
  Washington Wilson PD; Sydney Dinkum CC0; Alexandra Palace
  Robert-brook CC0; Sky Tower August Dominus CC0; Johnson
  Reynolds PD). Dutch furniture on every page (ENGELS WEEKBLAD
  VOL.11, TEKSTEN IN HET ENGELS, UITLEG IN HET NEDERLANDS,
  Pagina n van 8).
- Weekdays verified with `date -d` (Europe/London): Jan 4 Mon,
  Jan 5 Tue, Jan 6 Wed, Jan 7 Thu, Jan 8 Fri, Jan 10 Sun 2027;
  Dec 28 Mon 2026 — all printed weekday/date pairs agree, incl.
  Dutch furniture dates (4 tot en met 10 januari 2027).
- TO-FILL markers match core exactly: T1 ×2 (P1+P4), T2 P4, T3 P5,
  T4 P6, T5 P6 — 6 markers in text export; no answer depends on them.
- ABSTRACT.txt: Dutch, single line, no ASCII double quotes, real
  topics named, A2–B2 and 150 oefeningen stated.
- PDFs: 8 pages both, 1462.5×2025 pt; pdftotext print = web = raws,
  49,429 bytes byte-identical; fonts embedded (pdffonts emb=yes);
  P8 answers last baseline y=2558.78, minimum answer font 15 SVG
  units = 11.25 pt.

## Conclusion

Zero defects remaining in builder self-check. Not FINAL —
independent proofread round still required (SOP §8.4).
