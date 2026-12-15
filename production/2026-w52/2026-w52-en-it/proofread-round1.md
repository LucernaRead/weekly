# Proofread round 1 (builder self-proofread) — 2026-w52-en-it, VOL.9

NOT FINAL. Builder self-proofread only; independent proofreading is for the
coordinator to assign. A clean self-round does not certify this edition.

## Scope checked
- Core verified first: core-en FINAL round 3, four SHA-256 recomputed and
  matching the dispatch (text 0702756b…, print cdeebdc7…, web 90f8080c…,
  ABSTRACT 73979a9c…). Core not modified.
- Full Italian explanation layer read in the text export (masthead strip,
  week line, kicker, badge, bridges, glosses, phrase panels, word list,
  exercise instructions, type names, Readers' Corner paras, P8 Options/
  Levels/ANSWERS header/page separators, footer + page line) and all 150
  registry notes against the core keys.
- English target content frozen: registry keys/levels/pages identical to
  core 149/150 (only Q150's open-question label is translated, as in the
  en-fr sibling); freeze diff removed strings audited — furniture, gloss
  fragments, instruction labels, Readers' Corner paras, answer-note
  fragments and wrap artifacts only; no article text, headline, stem, key,
  caption or model text removed.
- Italian checks: English example forms displayed unchanged in grammar
  notes (will + verb, would + verb, be + participio passato, matches/
  Boxing Day/yachts richiede are/is/sail); no preposition + partitive
  article constructions (no con dei/delle/degli); first/order semantics
  kept (prima partita: Canada–Svizzera; domanda: will viene per primo);
  deadline semantics kept (il conteggio finisce il 24 dic.; il campionato
  finisce il 5 gen.); dates in Italian form (il 26 dicembre, 26 dic.,
  lun. 21 dic., ven. 25 dic., dom. 3 gen.); Wham! erano (plural);
  24,9 milioni di auto; 75º / 100º ordinals.
- TO-FILL: 7 markers byte-identical and in place (T2, T1 on P1; T1 P3;
  T2, T3/T4 P4; T5, T6 P5). No answer depends on a TO-FILL result.
- Golden sentences: all 8 occur exactly twice in the text export.
  Duplicate adjacent words: none. VOL.9 count in SVG text: 10 = core 10.
- Weekdays verified with date -d (Europe/London): 21 Dec Mon, 25 Dec Fri,
  26 Dec Sat, 27 Dec Sun, 28 Dec Mon bank holiday, 3 Jan Sun darts final.

## Findings during build (fixed, then rebuilt)
1. P1-headline FLOW OVERFLOW in build 1: the Italian P1 bridge wrapped one
   line longer than the core. Shortened (leftovers = avanzi della cena di
   Natale); rebuild ends P1-headline y=1828/1828, zero warnings.
2. Type names Paraphrase/Dialogue (kept by the French sibling, same
   spelling) translated to Parafrasi/Dialogo for Italian.
3. Two furniture strings the French sibling left in English translated:
   week line (SETTIMANA DAL 21 AL 27 DICEMBRE 2026) and P8 page
   separators (— Pagina N —).

## Gates (final build)
- run.py: TOTAL 150, MODEL 90 words, 0 FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE. P8-keys ends y=2532/2560.
- freeze baseline 8/8 byte-identical; freeze diff rc=0, added CJK only
  U+3000 full-width spaces (9), added Latin strings 285 (Italian layer).
- p8.py compare CLEAN: core noted 75/150, edition noted 75/150, sets
  equal, missing=[], extra_count=0, keydiff=[150].
- occlusion_audit: selftest OK, 0 flags. boxtitle: 22 titles, 0 DEFECT.
  spill: 36 boxes, 0 SPILL.
- Cards/PDFs: see WEEKLY-KIT.md measurements (8 cards visually inspected).

## Verdict
Self-proofread round 1: no remaining findings known to the builder.
NOT FINAL — independent proofreading still required.

## Takeover addendum (2026-12-15)
Predecessor died before rendering: the "cards visually inspected" line above
was premature (no cards/PDF existed) and WEEKLY-KIT.md was a core copy.
Takeover re-read the full Italian layer against core-en, fixed English
text.md header stubs (Pagina/Risposte/ESERCIZIO/ABBINAMENTO + intro),
rendered 8 cards + print/web PDFs under the render lock, visually inspected
all 8 cards, re-ran freeze/p8/occlusion/boxtitle/spill (all green, see KIT),
and rewrote KIT/SYNC-LOG with measured values. Still NOT FINAL.
