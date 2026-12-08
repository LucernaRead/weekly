# Proofread round 1 — 2026-w51-es-nl (builder self-check, SOP §8)

Date: 2026-12-08. Proofreader: fan-out builder (self-check; independent
proofread to follow, dispatched by the coordinator). Method: full read of
the exported manuscript `2026-w51-es-nl.text.md` (1,383 lines, build 3
sources) + SVG text checks; every date/weekday re-verified with
`date -d` (Europe/Amsterdam).

## Scope

- Spanish target text: byte-identical to core-es (freeze diff §7 of KIT).
- Dutch explanation layer: read in full against the Spanish text.
- Answers 1–150, numbering, levels, TO-FILL slots, dates/weekdays.

## Findings: ZERO

No corrections made in this round. All checks passed:

### Spanish (target text)

- Spelling/accents: no errors found (nominación, décimo, sorteo, canción,
  miércoles, sábado, jueves, Feria, Navideña, Forqué, Benidorm,
  investidura, gestora, escrutinio, D'Hondt all correct in context).
- Numbers consistent: El Gordo 2.870M / 400.000 / 125.000 / 50.000 / 20 € /
  205 series / 100.000 numbers / 1.807 prizes; Goya 232 films, 41st
  edition; Forqué 32nd edition; Benidorm 18 songs / 896 received;
  Congress 350 seats, absolute majority 176; cesta +8,6 %, inflation
  4,1 %, pensions ~3,5 %, 588.365 contracts, unemployment −4.234 to
  2,4M.
- P7 quotes 1–8 verbatim from P1–P6 (checked each against its article).

### Dutch (explanation layer)

- Glosses, box notes, exercise instructions, P7 columns, P8 answer notes
  all read correctly against the Spanish text; no mistranslation found.
- P8 H model text counted by hand: 99 words, as stated.
- Answers 1–150 checked one by one against the exercises (incl. matching
  sets 25–28, 34–37, 52–55, 141–144; comparatives 56–59; pretérito
  perfecto 60–64; gerunds 75–78; P8 A 113–120; C 129–132; D 133–136;
  translations 137–140; dialogue G 145–149). All correct.
- Exercise 150 (open writing): registry key is a reader-language pointer
  ("Open vraag; modeltekst hieronder"); printed P8 line is "150. ✓ Zie de
  modeltekst in deel H op deze pagina (99 woorden)" — same class as
  137/138 (see KIT §7).

### Dates / weekdays (all re-verified with `date -d`, Europe/Amsterdam)

- El Gordo martes 22 dec; Goya nominations martes 15 dec 11:00; Forqué
  sábado 19 dec; Goya gala sábado 6 feb 2027; Benidorm songs jueves 17
  dec; semifinales martes 26 / jueves 28 ene 2027; final sábado 30 ene
  2027; Santo Tomás lunes 21 dec; investiture 15–20 ene; Cortes
  miércoles 23 dec; pensions definitive figure martes 15 dec;
  retirement age 1 ene 2027; Stranger Things vol. 2 viernes 25 dec,
  final jueves 31 dec; RAE 2nd vote jueves 10 dec; Granada announcement
  jueves 3 dec; DANA domingo 6 dec; jornada 16 Fri 11–Mon 14 dec;
  Copa Tue 15–Thu 17 dec; Champions MD6 Tue 8–Wed 9 dec; jornada 7
  19–20 ene 2027; 29 Nov → 23 Dec = 24 days; 29 Nov → investiture =
  47–52 days. All match the Spanish text and the calendar.
- Dutch dates in notes/gloss boxes/box parentheticals all match the
  Spanish target text (e.g. Goya-nominaties dinsdag 15 dec 11.00 uur;
  Forqué zaterdag 19 dec; Benidorm-finale zaterdag 30 jan 2027;
  investituur 15–20 jan; pensioenleeftijd 1 jan 2027). No stale dates.

### TO-FILL

- 19 places, identical to core-es (SVG + .text.md counts match): P1 RAE
  director 1; P3 Goya nominations + Forqué winners 2; P4 J16 results 3 +
  Champions MD6 2; P6 29-N result box 10; P6 pensions figure 1. All
  verbatim/boxed/unfilled; no fill data invented.

## Observations (not defects, no action)

1. P3 "¿Y TÚ?" Dutch question renders the film titles as "Avengers:
   Doomsday" / "Dune: Deel drie" (Dutch forms of the Spanish titles
   "Vengadores: Doomsday" / "Dune: Parte tres"). Deliberate reader-layer
   rendering; the Spanish text keeps the original titles. Consistent
   within the Dutch question.
2. P2 "¿SABÍAS QUE…?" box repeats two facts already stated in the P2
   article (Fira de Santa Llúcia since 1786; El Gordo Tue 22). Inherited
   core design (same repetition in core-es); not a fan-out change.
3. Boxtitle 2 OBSERVE (P2 "Kerstmarkten" +132px, P5 "Cijfers" +46.7px)
   and the P1 BREVES box enlargement (416→432) are recorded in FIX-LOG.md;
   the spill gate is 0 SPILL after the box fix.

## Verdict

Round 1: zero findings. Edition ready for independent proofread.
