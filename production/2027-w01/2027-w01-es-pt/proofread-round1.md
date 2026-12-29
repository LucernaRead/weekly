# Proofread round 1 (builder self-pass) — 2027-w01 es-pt, VOL.11

Builder self-check only; NOT self-certified FINAL. A fresh full
independent proofread is required before publication.

## Scope checked

- Core FINAL verdict + four SHA re-verified (see SYNC-LOG.md); core
  untouched. Spanish core layer unchanged: freeze.py diff added CJK
  8 chars, all U+3000; added Latin strings are the Portuguese
  explanation layer plus re-wrapped Spanish fragments. Registry vs
  core: level/page identical for 150/150; key diffs only 137/138
  (translation model answers) and 150 (open-task key); type names
  translated.
- Portuguese explanation layer read in full in the exported text
  (glosses, bridges, box parentheticals, furniture, instructions,
  ¿Y tú? prompts, P7 bridges/error notes/quote glosses, all 150 answer
  notes). Every glossed word occurs in its article (cabalgata, carroza,
  paje, víspera, caramelos, roscón, haba, figurita, corona, tique,
  bando, belén, escalera, balcón, octavos, sorteo, en abierto, jornada,
  carta, plazo, vale, cuesta de enero, décimo, reintegro, exento,
  gravamen, precio anterior).
- Answers re-checked against stems/text: dates (Tue 5 parade 18:00
  Cibeles; Wed 6 Reyes/El Niño 12:00; Thu 7 sales; back to school
  7/8/11), Alcoy 1866 documented / 1885 continuous / 1914 snow,
  Copa 5–7 one match at the smaller club, Europa–Madrid Wed 21:00
  free to air, Sporting–Barça Thu 21:00, matchday 19 last of the
  first half, El Niño 20 / 200.000 / 168.000 net / 40.000 exempt /
  20% / 37.922 / three money-back prizes / three months, previous
  price = lowest in 30 days (practice example 64), grammar keys
  (ir a, future, comparatives, present perfect, gerund, aunque /
  para que subjunctive). Q148 note names the plaza de Cibeles
  specifically.
- Sentences of the week: each quoted sentence occurs in the body and
  on P7 (8/8; the carta sentence also as the Q138 stem).
- TO-FILL: 11 slots verbatim from the core (P1x1, P3x1, P4x6, P6x3);
  no result invented. Dates/weekdays verified with `date -d`
  (Europe/Madrid): Mon 2027-01-04 … Sun 01-10, Mon 01-11.
- Mechanical gates: run.py zero FLOW OVERFLOW / HEAD TOO WIDE,
  TOTAL 150, MODELO 83; freeze baseline 8/8; p8 extract 150/150,
  compare CLEAN keydiff [137, 138]; occlusion 0 flags (NEW vs core 0);
  boxtitle 48 titles 0 DEFECT; spill 38 boxes 0 SPILL; checks PASS
  (badge x1, footer x8, TO-FILL 11, CJK ideographs 0).

## Findings and fixes

1. P2-feature FLOW OVERFLOW (Portuguese box parentheticals wrapped
   extra lines, ended y=1698/1540). Shortened six P2 strings
   (fix1.py); flow back to core values (1535/1540), rebuilt, gates
   re-run.
2. boxtitle_check 2 DEFECT: P3 "Trilogia" over by 1.8px, P5
   "Semana jovem" over by 19.6px. Shortened to "Trio" / "Jovens"
   (fix2.py); 0 DEFECT after rebuild.
3. "Loteria" in the P6 band subtitle corrected to European Portuguese
   "Lotaria" before render.
4. Cards/PDF after render: all 8 cards viewed in full. Masthead badge
   and footer pairing visible; no overlap, no footer invasion, images
   and credits in place; P4 PARA SEGUIR box sits in column 4 under
   Q64; P7 next-week strip clears the footer; P8 key column legible,
   note 139 wraps without touching its neighbours. No new findings.

## Retained as in the core

- P7 example letter still says Marta studies in Pekín and keeps the
  fullwidth-parenthesis Spanish disclosure, exactly as the core and
  the W53 es-pt edition; the Portuguese disclosure line follows it.
- Answer note 139 wraps to two lines in the P8 key column (long key);
  flow ends y=2411/2560, no overlap.
