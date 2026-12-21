# Builder self-proofread round 1 — 2026-w53-it-fr (VOL.10)

Date: 2026-12-21. Builder self-check only — NOT FINAL, not
self-certified. A fresh full independent proofread round is required
before FINAL (SOP §8), after the TO-FILL fill.

Scope: full French explanation layer read (masthead badge, furniture,
band heads, bridge notes, gloss prefixes, captions + photo credits,
exercise instructions and type labels, E TU? boxes, P7 frasi
descriptions, reader-letters disclosure, all 150 P8 answer notes in
the registry); Italian core layer checked frozen against core-it
(freeze diff + registry keys); dates/weekdays re-verified with
`date -d` Europe/Rome; all 8 cards visually inspected; mechanical
gates re-run (see WEEKLY-KIT §6).

Findings during the round, all fixed in source and the whole issue
re-rendered:
1. P7 B1 bridge note lengthened the column so the Manzoni image was
   dropped (NOSPACE) — note shortened, image restored; the avessi
   answer note, left Italian in the it-en reference, put in French.
2. P7 frasi page refs still Italian `Pagina` — now `Page`.
3. P7 box title ERRORI TIPICI　ERREURS FRÉQUENTES crossed the page
   edge (occlusion EDGE + boxtitle DEFECT) — shortened to
   ERRORI TIPICI　ERREURS; both gates back to zero.
4. P1 top centre line overlapped the right-hand date line — French
   half shortened to CHAQUE SEMAINE.
5. P4 match-set right-hand definitions overflowed into the next
   column — two definitions shortened.
6. P8 answer separators still `— PAGINA n —` — now `— PAGE n —`
   (tables.json fr furniture).

Final state rechecked: run.py TOTAL 150 zero warnings; checks PASS;
freeze baseline 8/8, diff adjudicated (added CJK only U+3000 ×45);
p8 extract 150/150, compare CLEAN keydiff=[]; occlusion 0 flags;
boxtitle 0 DEFECT; spill 0 SPILL; pdftotext print/web byte-identical
plain (52,840 B) and -layout (113,793 B); TO-FILL 11 preserved, none
pre-written; P1/P4/P8 cards re-inspected clean after the fixes.

Retained by design (reference-edition convention, for the
independent proofreader to adjudicate): Italian section headings and
bylines with French bilingual heads; gloss word lists in Italian;
verb-form answer-note examples in Italian; exercise bodies/options
in Italian (core layer).
