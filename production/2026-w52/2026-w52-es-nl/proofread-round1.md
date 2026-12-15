# Self-proof round 1 — W52 es-nl (builder, 2026-12-14)

Scope: full read of the exported text (2,047 lines) against the frozen Spanish
core; every Dutch explanation string (283 mapped strings + furniture) checked
for meaning, tense, number format and date/weekday; 150 answer notes checked
against stems; TO-FILL slots counted; golden sentences verified verbatim.

Findings fixed during the build (source changed, rebuilt, gates re-run):
1. P1 headline flow overflow: Dutch bridge/box glosses shortened
   (prize amounts now carried by the Spanish line itself).
2. P4 main flow overflow: CORRER EN NAVIDAD box glosses shortened.
3. P8 answer keys overflow: 28 Dutch notes shortened to one printed line
   where possible; modal/deadline wording kept explicit (see below).
4. Box-title defects (6): Dutch title glosses shortened
   (Cijfers / Hoogtepunten / Inhoud / Lopen / Veel fouten).
5. P7 golden-sentence translation 7 wrapped onto the next quote row:
   shortened to one line. P8 ANTWOORDEN title overlapped the right-hand
   note: both shortened.
6. Vallecana registration deadline had no Dutch rendering; the exercise
   note now reads: inschrijven kan tot en met wo 23 dec. 23.00 uur.

Defect-class sweep (counts in the printed text / text.md):
- Modal not weakened: Spanish "se plantea" x3 (P5 body, box, stem);
  Dutch "overweegt" x4 (box + notes 65, 79, 126). Never rendered as
  a definite future.
- Inclusive deadlines explicit: "tot en met" x6 (Plaza Mayor 31 dec.,
  Santa Llúcia wo 23 dec., lunes 21–domingo 27, jornada 17 19–21 dec.,
  parón 22 dec.–1 jan., Vallecana inschrijven tot en met wo 23 dec.
  23.00 uur); prize claim "uiterlijk op ma 22 maart 2027" x1.
- "en cinco días": Dutch note "binnen vijf dagen na de constituering" x1
  (within five days, not "in vijf dagen" as a point in time).
- Dutch number format: decimal comma (8,6 / 42,7 / 70,4 / 24,6),
  thousands dot (400.000 / 328.000 / 15.304); zero "8.6%" or "328,000"
  forms in Dutch text (checks.py).
- Dates/weekdays verified with date -d (Europe/Madrid): 21 Mon, 22 Tue,
  23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 31 Thu; 5 Jan Tue, 6 Jan Wed;
  22 Mar 2027 Mon. Every Dutch weekday matches.
- Tense: past premiere "ging op 6 november in première", future
  "zal kleding of accessoires geven" (regalará), "wordt getrokken"
  for the scheduled draw; no tense shifts found.
- P7 B1 title "COMPARTIR Y PEDIR" is frozen Spanish; the Dutch bridge
  covers both halves: compartir con + persoon and me gustaría +
  zelfstandig naamwoord (condicional de cortesía). (No booking/exam
  content exists in this core; that defect class does not apply here.)
- 29-N: no party seat counts printed as official results; Dutch note
  states the proclamatie was not yet complete at copy deadline (14 dec.).
- TO-FILL: 10 slots, identical positions to core.
- Golden sentences: 8/8 appear twice (body + P7), Spanish verbatim;
  Dutch translations one line each.
- CJK ideographs in edition text: 0. Footer/badge/page line in Dutch x8.

Conclusion: builder self-proof clean after the fixes above; all mechanical
gates green (see WEEKLY-KIT.md). Not a FINAL certification — independent
proofreading still required.

Takeover addendum (2026-12-14, builder resumed after drain):
- décimo qualifier restored: P1 gloss now "el décimo tiende lot" and
  answer 145 "un décimo = een tiende lot" (a tenth ticket, not a whole
  lot); a longer "tiende deel van een lot" overflowed P1-headline and
  was shortened without dropping the qualifier. Rebuilt, zero overflow.
- Shorten sweep: modal/deadline qualifiers re-checked in printed text
  (overweegt x4, tot en met x6, uiterlijk op ma 22 maart 2027, binnen
  vijf dagen na de constituering, alleen Catalonië en Balearen); no
  shortened note drops its limiting qualifier.
- Instruction person: Dutch instructions consistently jij/imperative
  (Lees/Vul in/Kies/Schrijf, "Nu jij", "En jij?"); zero formal u/uw.
- Masthead/badge/footer checked against core: La Lucerna, SPAANS
  WEEKBLAD VOL.9, TEKSTEN IN HET SPAANS / UITLEG IN HET NEDERLANDS
  on all 8 pages; Pagina n van 8 x8.

Takeover4 addendum (2026-12-15, builder resumed after drain):
- Full re-read of exported text (2,047 lines) against frozen core:
  Dutch explanation layer native and consistent (jij/imperative,
  decimal comma, thousands dot); modal overweegt, inclusive
  tot en met / uiterlijk / binnen vijf dagen qualifiers intact;
  dates/weekdays re-verified with date -d (Europe/Madrid);
  TO-FILL 10 verbatim, 29-N not filled, no party seats as official.
- 8 cards viewed: no overflow/overlap, furniture/badge/footer Dutch
  on all pages. No new findings; no source changes this round.
  Not a FINAL certification — independent proofreading required.
