# Proofread round 1 (self) — 2026-w51-de-zh-cn

German core + Simplified Chinese explanations. 8 pages, 150 exercises,
刊期 2026-12-14–2026-12-20, VOL.8. Builder: fan-out agent, 2026-12-09.

## Method

- Read the full extracted text of the print PDF (`pdftotext`, 45,941
  bytes) page by page: German spelling/accents/agreement/conjugation/
  punctuation, the Simplified Chinese explanation layer item by item
  against the German text, all answers recomputed from the article
  text, numbering continuity, cross-page references, page numbers,
  level badges, facts and date/weekday checks.
- Viewed all 8 rendered cards visually (overflow, overlap, footer
  pressure, images + credits), plus the P8 answers run cropped at 2×.
- Weekdays re-checked with `date -d` (Europe/Berlin) for every
  date/weekday pair in the issue (21 dates).
- Arithmetic re-checked by hand: P2 RECHNEN, MD12 goal sum, Bitcoin
  drop, P6 393−131, AfD seats, Advent length, MUSTER word count.

## Findings

**0 blocking issues. Round 1 passes — ready for independent proofread.**

## Checks performed (all green)

- Weekdays: all 21 pairs correct (20.12 Sunday, 13.12 Sunday, 8.12
  Tuesday, 15.12 Tuesday, 18.12 Friday, 21.12 Monday, 24.12 Thursday,
  2.12 Wednesday, 5.12 Saturday, 7.12 Monday, 11.12 Friday, 16.12
  Wednesday, 17.12 Thursday, 19.12 Saturday, 1.12 Tuesday, 9.12
  Wednesday, 29.11 Sunday, 6.12 Sunday, 4.12 Friday, 12.12 Saturday;
  4.1.2027 Monday).
- MD12: 27 goals in 9 games — recount from the results table:
  1+4+4+2+2+3+3+1+7 = 27. Table and article agree.
- Bitcoin: 58,900 → 40,800 = −30.7%, "rund 31 Prozent" correct;
  recovery 48,500 on Monday 7.12.
- P2 RECHNEN: 2×25=50, 2×33=66, 2×17=34, 2×22=44, 10+50%=15 — all
  correct, and answers 16–20 match.
- P6: 393−131=262; 393 is 3× 131 ("dreimal so viel"); AfD 39 of 83,
  39+3=42 majority; Übergangszeit to 2047; Nachhaltigkeitsfaktor 2032.
- Advent 2026: 26 days (29.11–24.12), as stated.
- All 150 answers recomputed against the article text and the printed
  exercise stems — every key matches (also confirmed mechanically:
  `p8.py compare` CLEAN, 150/150 noted, missing=[], keydiff=[]).
- MUSTER: 100 words, counted by hand and by `verify.py`.
- Numbering continuous 1–150; by page 10/18/18/18/18/18/12/38;
  A2 69 / B1 68 / B2 13. Registry page/level/key identical 150/150 vs
  core-de.
- Cross-references: "(Seite 3)", "(Seite 4)", "(Seite 6)", "详见第3版",
  "详见第3版和第7版", "答案见第8版", Sätze der Woche page/level tags
  (Seite 1–6) all point at the right pages. TOC page numbers S.2–S.8
  correct.
- Chinese layer: Simplified only — Traditional-only probe chars `{}`.
  Glosses, notes, bridges, words lists, etvous prompts, P7 clinic
  notes and golden-sentence glosses all read as natural Simplified
  Chinese; German headwords/terms kept and correct (Passiv,
  Komposita, Fehlerklinik pairs).
- Visual: no overflow, no overlap, no footer pressure on any of the 8
  cards (occlusion audit 0 flags). All 5 images present with correct
  captions and credits (adventskranz4 PHILIP János CC0;
  weihnachtsmarkt1930 Wilhelm Ritter PD; kopfball DVIDS PD; lesesaal
  Carol M. Highsmith PD; fussball1905 unbekannter Fotograf PD).
  P8 keys floor 9.75pt.
- Item 150 intact: `150. [B1] 写作 — offene Aufgabe (自由评分)`.

## Observations (not blocking, no fix)

1. **P8 answers: the "46." label is orphaned at the bottom of column 1;
   its key text opens column 2.** Same flow-break class as the donor
   de-en, where "45." is orphaned the same way (its key opens column
   2) — the donor passed independent proofread with this wart. All 150
   keys are present, correct and in order (`p8.py compare` CLEAN); the
   continuation is immediately adjacent. No fix: it is the shared
   answers-flow layout behaviour, and forcing the 45–46 tail into
   column 2 would push the answers flow (P8-keys ends 2327) toward
   overflow.
2. **Item 128 key splits across columns** ("128. B (2." / "Dezember)").
   Identical in the de-en donor. Same disposition as (1).
3. **Ex. 57/58 compare kickoff times of fixtures not printed elsewhere
   in the issue** ("Dortmund gegen Augsburg", "Hamburg gegen
   Schalke"). Core-verbatim, identical in core-de and de-en; answers
   internally consistent (später, 18.30 > 15.30; früher). Not fixable
   in a fan-out; recorded here for the independent proofreader.
4. **pdftotext artefacts, not defects:** P5 JUGENDWÖRTER spacing after
   "—" (the space is present in the SVG/source); P8 note "时间在前"
   split across lines in the text stream; P3 ex. 29–33 order in the
   pdftotext stream is column-interleaved — true order verified in
   `.text.md` (29 Richtig, 30 Falsch, 31 Richtig, 32 Falsch,
   33 Richtig) and matches the answer key.

## Verdict

Round 1: **0 issues**. Edition is self-proofread-complete and ready for
independent proofread.
