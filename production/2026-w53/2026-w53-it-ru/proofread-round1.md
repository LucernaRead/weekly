# Builder self-proofread round 1 — 2026-w53-it-ru (NOT FINAL)

Date: 2026-12-21. Scope: full visible text P1–P8 (text export +
8 cards visually inspected), all 150 answers rechecked against
the core registry/articles/chart, Russian layer read in full,
dates/weekdays verified with `date -d` Europe/Rome, mechanical
gates re-run (see WEEKLY-KIT §7).

## Answers
- Registry keys identical to core for 1–149; ex. 150 open-task
  label translated (not printed as a key). Level/page identical
  for all 150. Match sets P2 (25b/26a/27d/28c), P4
  (52b/53d/54a/55c), P8 (141b/142d/143a/144c) correct against
  the printed Russian definitions. Arithmetic 57,78−33,27=24,51
  and 582+679=1 261 correct. Model text 88 words (80–100).
  Numbering 1–150 continuous in questions and P8 key, page
  separators «— СТРАНИЦА n —» correct.
- Notes: 124/150 in Russian, 26 verb-formula notes kept Italian
  (W52 it-ru precedent). «единственно верного ответа нет» in the
  P8 writing bridge. Russian date/time forms throughout the
  explanation layer (31 декабря, 11:15, по 31 декабря
  включительно, с 16 по 20 февраля включительно).

## Findings found and fixed during the round
1. P6-main FLOW OVERFLOW + P7 Manzoni image dropped (NOSPACE):
   Russian bridges too long. Shortened P6 bridge and P7 B1/B2
   bridges; flows back inside bottoms, image restored.
2. Occlusion 6× LINEX on P1: IN BREVE briefs wrapped past the
   quiz rule. Shortened SCI and MANOVRA briefs; audit 0 flags.
3. P4 match definition (d) touched the neighbouring column:
   shortened (a) and (d) definitions.
4. P8 match/dialogue notes: space after «—» before Cyrillic
   collapsed in rendering (Latin run drawn wider than measured);
   added compensating space in the 16 note strings, crop-verified
   on the final card. Same tight-spacing class as shipped W52
   it-ru, now visibly separated.
5. render.py final print used os.getsize (transcription error in
   the map): fixed to os.path.getsize; PDFs themselves were
   already written correctly before the error.

## Verified with no further findings
- Italian core text frozen: freeze diff removed strings are
  explanation layer only (plus the P6 ≠ line re-split); added
  CJK only U+3000 ×35. Golden FRASI quotes verbatim (checks.py
  counts [1,1,2,2,1,1,1,1]). Every gloss word occurs in its
  article. TO-FILL 11, same order as core, nothing pre-written.
  No internal labels (week code/TODO/cover) on reader pages.
- ABSTRACT.txt: single line, Russian, no ASCII double quotes,
  practice framing, A2–B2, 150 exercises.
- All 8 cards inspected: no overflow/overlap/footer intrusion;
  captions match pictures with printed credits.

This is a builder self-check only — NOT a FINAL certification.
Independent proofreading is assigned separately.
