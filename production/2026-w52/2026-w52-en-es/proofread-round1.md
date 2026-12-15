# Proofread round 1 (builder self-pass) — 2026-w52-en-es, 2026-12-14

Scope: full Spanish explanation layer read in text export + freeze added/
removed audit; English target identity vs core; all 150 answer lines vs core
text.md; TO-FILL; dates; all 8 cards visually inspected; all gates.

Findings during build (fixed before final render):
- F1 P1-headline FLOW OVERFLOW: Spanish bridge wrapped one line longer than
  core (flow ended 1909/1828). Bridge shortened ("leftovers = sobras de
  Navidad"), rebuilt: 1828/1828, zero warnings.
- F2 Exercise type "Paraphrase" left in English (not in sibling string set);
  changed to "Paráfrasis" in source and map, rebuilt.

Final round checks:
- Spanish layer: masthead badge/kicker, footer pairing, glosses (English
  headwords and examples in original form, e.g. "Seven fixtures fill Boxing
  Day.", "The score is 1–0."), captions, instructions, type names, Readers'
  Corner promise/disclosure (desde VOL.9 / desde VOL.10 order and press-time
  deadline semantics preserved), P8 header 75 count in Spanish. No mistranslation
  of English examples found; accents (á é í ó ú ñ ¿ ¡) render correctly.
- Target identity: 150/150 answer lines (level/key/note) identical to core;
  freeze removed strings are explanation layer only; added CJK = 9×U+3000.
- P8 noted set 75/150 = core, compare CLEAN, keydiff=[].
- TO-FILL: 7 markers verbatim (T1×2 P1/P3, T2×2 P1/P4, T3/T4 P4, T5 P5, T6 P5);
  no answer depends on them.
- Dates/weekdays verified with date -d (Europe/London): Dec 21 Mon, 22 Tue,
  25 Fri, 26 Sat, 27 Sun, 28 Mon, Jan 3 Sun.
- Gates: run.py TOTAL 150 zero warnings; freeze baseline 8/8; occlusion 0
  flags; boxtitle 0 DEFECT; spill 0 SPILL; pdftotext print/web byte-identical
  45,879 B; render diff q80 print 0.000187 / web 0.000293 (≤0.0005);
  P8 min font 11.25pt; both PDFs 8 pages.
- Cards p1–p8 opened and looked at: no overflow, overlap, footer intrusion or
  wrong glyphs; images correct (Sydney, Stonehenge, Rialto Montreal, Wembley
  1923, Alexandra Palace, Johnson).

Conclusion: clean in this self-pass. This is NOT a FINAL certification;
independent proofreading still required per SOP §8.
