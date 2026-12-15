# Proofread round 1 (builder self-check) — 2026-w52-de-en

Date: 2026-12-14. Builder self-proofread only — **not FINAL**;
independent proofread still required.

## Scope checked

- Core FINAL verdict + four SHA recomputed at start: all match dispatch
  (see WEEKLY-KIT.md). Core not modified.
- Full visible text: text export read for the explanation layer;
  all 8 rendered cards viewed in full (P1–P8).
- All 150 answers: registry page/level/key/note identical to core
  150/150, keydiff = []; p8.py compare CLEAN, keydiff = [].
- Dates/weekdays with `date -d` (Europe/Berlin): 21 Dec Mon,
  23 Dec Wed, 24 Dec Thu, 27 Dec Sun, 29 Dec Tue, 31 Dec Thu,
  1 Jan Fri — as printed.
- Mechanical gates: run.py TOTAL 150 zero warnings; verify.py rc=0;
  freeze baseline 8/8 + diff (added CJK only 6× U+3000);
  occlusion 0 flags; boxtitle 0 DEFECT; spill 0 SPILL;
  pdftotext print = web byte-identical (45,092 B).

## English explanation layer

- Glosses/bridges: German headword kept, English explanation checked
  against the article (headwords occur in their articles, incl.
  die Arena, das Ritual, Provokantes, die Anpassung).
- Furniture: footer/tagline/subtitle/top strip English; `Note — `
  prefix on all gloss boxes; `Page N of 8` 8/8; `Answers on page 8`
  P2–P6; BLITZQUIZ caption English; P8 band/MUSTER/ANTWORTEN bilingual
  as W51 de-en.
- Leftover-German sweep over text export (HINWEIS, ERKLÄRUNGEN AUF,
  Antworten auf Seite, Ergänzen/Wählen/Entscheiden Sie, Und Sie?,
  Mehr dazu, MUSTERTEXT, Auswahl:): no hits. Remaining German is the
  frozen core layer (articles, stems, captions, heads, keys/notes).
- TO-FILL: exactly 10 literal markers, numbered 1–10 once each, in
  text.md and pdftotext; marker 10 sits verbatim inside the English
  defer line. No result invented.

## Visual

- P1: masthead/subtitle/tagline clean, top band no overlap, four
  Advent flames visible matching caption, word-of-week English,
  BLITZQUIZ caption clear of exercises.
- P2: Note box fits col 3, RECHNEN rule clears feature text,
  exercises end above footer.
- P3/P4/P5/P6: Note boxes, vocab boxes, charts (Jugendwort bars
  36,5/33,8/29,7; Mindestlohn 13,90/14,60) and tables clean;
  no overflow/overlap.
- P7: toolbox/clinic/phrases English explanations fit; defer line
  with TO-FILL 10 fits reader box; teaser intact.
- P8: Options lines, badges, MUSTER box and keys all clear of the
  footer rule; answer floor 9.75 pt (as core/W51).

## Findings

None requiring a fix in this round. Known inherited shortfalls (as
core): P8 answers 9.75 pt floor; P1 headline flow 1841 vs nominal
1828, visually clear of rule at 1844; no drop cap on P1 lead.

Conclusion: builder self-check clean; **not self-certified FINAL**.
Ready for independent proofread.
