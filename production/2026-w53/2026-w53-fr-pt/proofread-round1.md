# Proofread round 1 — builder self-check, W53 fr-pt (VOL.10)

Builder self-check only, NOT FINAL. Awaiting independent proofread.

## What was checked
- Full visible text read page by page (text.md + 8 cards): French core layer is
  byte-identical to the FINAL core (content*.py cmp-identical, freeze baseline 8/8,
  registry keys/stems identical except #150 writing label and 139 note fields).
- Portuguese explanation layer read against the French core layer key by key
  (309 keys): furniture, glosses, bridges, dates, grammar points, courrier
  comment/disclosure, writing instruction, all 121 printed P8 notes. European
  Portuguese forms (ecrã-free vocabulary, râguebi, saldos, equipa, inquérito,
  Bordéus, Campos Elísios); formal você imperatives as W52 fr-pt.
- Gloss headwords verified present in the same page's French text (they are the
  core's own gloss terms, unchanged; only the definitions were rewritten).
- Dates/weekdays: TZ='Europe/Paris' date -d — 2026-12-28 Mon, 12-31 Thu,
  2027-01-01 Fri, 01-02 Sat, 01-03 Sun, 01-04 Mon, 01-06 Wed, 02-01 Mon;
  Portuguese date lines match.
- TO-FILL: 14 markers, same values and order as core, in text.md, SVG and print
  PDF text; none pre-written. Chart note translated, marker kept.
- French colon spacing page by page: no space before a French colon eaten by
  wrapping; three ": …" line starts are the core's frozen wraps (P2/P5/P7),
  identical in core. Portuguese colons follow Portuguese style.
- .text.md internal-semantics grep: 0. ABSTRACT single line, no ASCII double
  quotes, framework after W52 fr-pt, topics/dates/count/levels match the issue.
- Gates: run TOTAL 150 zero warnings; freeze baseline 8/8 + diff (added CJK
  26×U+3000 only); p8 CLEAN 121/150 keydiff=[150]; occlusion 0; boxtitle
  0 DEFECT; spill 0 SPILL; pdftotext print/web byte-identical 48,958 B;
  flate q80 render diffs print 0.000023 / web 0.000240 worst page.
- 8 cards viewed: no overflow, overlap, footer intrusion or tofu; image credits
  as core.

## Fixes made during build (all re-rendered and re-gated)
1. boxtitle P4: `une journée — uma jornada do campeonato` (+23.5 px) →
   `une journée — jornada do campeonato`.
2. boxtitle P5: `un monde ouvert — imenso para explorar` (+5.5 px) →
   `un monde ouvert — imenso a explorar`.
3. P1 agenda subtitle overflowed its cream box on the card →
   `De 28 de dezembro a 3 de janeiro`; P1 card re-viewed clean.

## Retained as-is, with reasons
- P8 section heads A/B/C remain French-only (TEXTE À TROUS / CHOIX MULTIPLE /
  LECTURE is bilingual in core layout for D–H): core design, same in W52 fr-pt.
- BOÎTE À OUTILS and MICRO-DRILLS heads stay French/English as in W52 fr-pt.
- Reader-letter disclosure and VOL.11 promises translated, not altered.

Conclusion: builder self-check clean; ready for independent proofread. Not FINAL.
