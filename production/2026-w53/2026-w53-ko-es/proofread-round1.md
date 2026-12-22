# Proofread round 1 (builder self-proofread) — 2026-w53-ko-es

Builder self-check only; NOT FINAL. A fresh full independent
proofreading round is still required before insert.

## Method
Read all visible text via 2026-w53-ko-es.text.md (564 items, pages
1–8) and the 8 rendered cards individually (plus qc/ crops of the
P1 badge/top line and the P7 quote sources, non-f-prefixed names in
scratch-fanout-ko-es/qc/); checked the Spanish layer against the
Korean core and the core Chinese explanation; verified dates with
check_core.py date arithmetic (2026-12-28 Mon … 2027-01-03 Sun,
2027-01-09 Sat, 01-10 Sun, 01-15 Fri, 01-19 Tue, 02-04 Thu,
02-07 Sun); ran all mechanical gates (see WEEKLY-KIT.md).

## Findings and fixes (all rebuilt + re-rendered + gates re-run)
1. P5 feature flow overflowed: ended y=1703 (bottom 1560) with the
   first Spanish glosses. Shortened P5 glosses (공연/다이어리/띠/
   계획/투표) and, for margin, two P2 glosses and one P6 gloss.
   Final P5 feature y=1550/1560; P2 feature y=1535/1540 (tight,
   inside); P6 feature y=1168/1180.
2. P8 answer keys overflowed: ended y=2548 (bottom 2540). Shortened
   the longest Spanish answer notes (qualifiers retained, see
   below). Final P8 keys y=2533/2540; last answer baseline
   1888.63 pt, footer baseline 1968 pt.
3. P7 quote page sources rendered digit/면 abutting in the Latin
   layer ((1면) with the digit partly covered; same in core-ko and
   ko-en cards). Spaced the sources (1 면 … 7 면) in the Spanish
   edition; quote text and translations unchanged. Rebuilt,
   re-rendered, P7 card re-inspected.

## Qualifier audit (source-limiting half-sentences kept in Spanish)
- Suspected patients: every Spanish rate carries the denominator —
  «48,6 sospechosos por 1.000 pacientes ambulatorios» (Q90/Q95/Q127)
  and «65+: sube a 20,1 por 1.000 pacientes ambulatorios» (Q91).
- Ticket prices as announced: «Entrada según lo anunciado: 59.000
  wones» (Q72), «Entradas según lo anunciado desde 132.000 wones»
  (Q78); Korean prose 안내됐어요 untouched.
- Alpha Sheep as outlook: ««Oveja alfa» es la perspectiva de los
  autores» (Q69); gloss 전망 perspectiva.
- Crowd estimates attributed: chart title «Multitudes previstas,
  previsión del Ministerio del Interior y de Seguridad» and notes
  «… previstos por el Ministerio» (Q83–Q85); Q86/Q87 keep
  «previstos».

## Checked clean
- Korean headlines/articles/stems/options/matching+cloze stems/P7
  quotes/model/keys byte-identical to core except translation keys
  Q137–Q139 (Spanish) and Q140 stem (Spanish → Korean key);
  p8 compare keydiff=[137,138,139] only, noted set 150/150.
- Spanish layer: furniture from tables (badge TEXTOS EN COREANO
  EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA LOS LECTORES
  HISPANOHABLANTES split around the moth; footer SEMANARIO COREANO
  VOL.10; Página {n} de 8; Nota — prefix), W52 ko-es type/instr
  names (Completar, Opción múltiple, Relacionar, Texto con huecos,
  Formar frases, Transformar, Verdadero o falso, Traducir,
  Escribir; Une palabra y nota/significado, Reformular).
- Han ideographs 0 in source, SVG text, PDF text and text.md;
  pdffonts KR faces + Newsreader + UnifrakturMaguntia only, no SC.
- text.md internal-semantics grep 0 (standalone serif/sans, hex
  colours, font names, saved,/exercises so far/TOTAL exercises/
  MODEL words, FLOW/occlusion/proofread/core-ko/VOL.9/2026-w52);
  exercise stems, P7 quote sources (1 면–7 면) and TOC page numbers
  (2면–8면) all present; 14 TO-FILL occurrences.
- ABSTRACT.txt Spanish, single line, no ASCII double quotes,
  framework «150 ejercicios hechos a partir de los temas de esta
  semana», thousands separator 10.700.
- Cards p1–p8: no overflow, overlap, truncation, wrong image or
  footer intrusion; badge clear of the moth; TO-FILL markers sit
  cleanly in flow. P1 톱 뉴스 sits tight under the green band
  (core-inherited geometry, occlusion audit 0 flags) — retained.

## Retained / adjudicated
- freeze diff added CJK = 5 chars on P7 (날/에/기/번/전), Korean
  forms quoted inside Spanish clinic/pattern notes; intentional.
- spill_sweep 388 OBSERVE, 0 SPILL; neighbouring-column candidates,
  adjudicated non-spill by card inspection.
- assets/flu.jpg copied from core, not printed (as in core);
  deletion not authorised, coordinator to decide.
- Q140 is an ES→KO exercise (Spanish stem, Korean key), parallel to
  ko-en Q140; Q137–Q139 KO→ES with Spanish keys. Flagged.
