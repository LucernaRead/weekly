# proofread-round1-self — 2026-w51-nl-es (target=nl, native=es, VOL.8)

Self-proofread round (builder's own round) on the FINAL render
(build 5, RENDER-CHAIN-OK 2026-12-09T01:05:04Z). All 8 cards read in
top + bottom halves, plus D2 junction crops. This round does NOT
self-certify FINAL — an independent proofreader follows.

## Method

- Read all 8 cards (`cards/*.png`, 1950×2700) as top/bottom halves.
- D2 junction crops: P1 kicker, P1 masthead + moth, P1 box title
  `DE WEEK IN CIJFERS　CIFRAS`, P2 box title, P7 `HET WOORD
  PALABRA DE LA SEMANA`, P8 title band, P8 photo + caption.
- Checked: overflow / overlap / truncation / orphan lines / wrong
  image / footer intrusion / P7 attribution in-column / P1 masthead
  vs moth emblem / P8 photo caption vs answers rule.
- Cross-checked against the gate numbers (see WEEKLY-KIT.md §6 and
  FIX-LOG.md): all 150 answers present (p8 extract 150/150),
  three-way PASS, print/web text byte-identical.

## Per-page findings

- **P1 — CLEAN.** Kicker `ELKE WEEK IN HET NEDERLANDS　CADA SEMANA`
  + week line; masthead `De Lucerna` / `SEMANARIO NEERLANDÉS　VOL.8
  BUMA　TOP 2000`; moth emblem centred on the rule, no collision
  (masthead ink bottom ~341 vs moth top 384.5; kicker y=92 vs moth
  y=384.5 — measured from the SVG, confirmed on the card). Headline
  band `BUMA HAALT 17 DECEMBER NIET!` + Spanish `El jueves no llega
  el consejo`. Lead, `DE WEEK IN CIJFERS　CIFRAS` box (4 rows, 2
  lines each), agenda `DEZE WEEK　ESTA SEMANA`, `NU JIJ　TE TOCA`
  Q1–6, `IN DEZE EDITIE　SUMARIO`, `HET WOORD VAN DE WEEK`,
  Binnenhof photo (1934) with caption, `WAT IS DE RAAD VAN STATE?`,
  `IN HET KORT　EN BREVE`, `BLIKSEMQUIZ　QUIZ RELÁMPAGO` Q7–10.
  Footer `De Lucerna　VOL.8　Texto en neerlandés　Explicaciones en
  español　LUCERNA DUTCH WEEKLY` + `Página 1 de 8`. No overflow,
  no overlap, no truncation.
- **P2 — CLEAN except the inherited spill (see below).** Band
  `LEVEN　LA VIDA`; feature `De kerstvakantie begint — en de trein
  krijgt een nummer`; Westertoren photo with caption; `DRIE DINGEN
  VOOR KERST`; `ZO ONTHOUD JE HET　RECUERDA`; `WIST JE DAT?` box;
  `EN JIJ?　¿Y TÚ?`; `KERSTVAKANTIE IN VIER WOORDEN　Cuatro palabras
  clave` (title gap to the right-anchored question is clear — O1
  fix confirmed); four word cards; `OEFENINGEN　EJERCICIOS DE LA
  PÁGINA 2` Q11–28. Footer `Página 2 de 8`.
- **P3 — CLEAN.** Band `CULTUUR　CULTURA`; feature `Maandag: de
  hele Top 2000-lijst`; gracht photo; `TOP 2000 IN CIJFERS` box;
  `MEER LICHT IN DECEMBER`; `LEZEN EN LUISTEREN`; `DICKENS IN
  DECEMBER`; `OEFENINGEN　EJERCICIOS DE LA PÁGINA 3` Q29–46.
  Footer `Página 3 de 8`.
- **P4 — CLEAN except the inherited boxtitle OBSERVE (see below).**
  Band `SPORT　DEPORTE`; feature `Speelronde 17: de laatste vóór de
  winterstop`; elftal 1912 photo; `SPEELRONDE 16: NOG ONBEKEND` box
  (title reaches the box edge but stays inside — same as core);
  `OEFENINGEN　EJERCICIOS DE LA PÁGINA 4` Q47–64, incl. Q59
  `Tolu Arokodare ___ (scoren) twee keer tegen FC Utrecht.`
  (CORE_DESIGN — see §10 of the KIT). Footer `Página 4 de 8`.
- **P5 — CLEAN.** Band `JONGEREN　LOS JÓVENES`; feature `Radio,
  muziek en overleven`; `ZO DOE JE MEE`; `JONGEREN IN CIJFERS`;
  `EN JIJ?　¿Y TÚ?`; strand photo; `JONGEREN EN DE MUZIEK`;
  `OEFENINGEN　EJERCICIOS DE LA PÁGINA 5` Q65–82. Footer
  `Página 5 de 8`.
- **P6 — CLEAN.** Band `VERDIEPING　EN PROFUNDIDAD`; feature
  `Fatbike vanaf 14 — en de cadeaukaart ligt plat`; `DE GRAFIEK
  GRÁFICO` box with bars; fietsen photo; `DE FATBIKE IN DRIE
  KENMERKEN`; gloss box `Nota — de minimumleeftijd mínima · de
  identificatieplicht identificarse · de helmplicht casco · de
  cyberaanval ciberataque · de leverancier proveedor.` (4 lines,
  fits — F3 fix confirmed); `OEFENINGEN　EJERCICIOS DE LA PÁGINA 6`
  Q83–100. Footer `Página 6 de 8`.
- **P7 — CLEAN.** Band `TAAL　LA LENGUA`; A2 DECEMBERWOORDEN, B1
  ZULLEN + INFINITIEF, B2 ALS-ZINNEN; `PAS OP!　¡CUIDADO!` box;
  `HET WOORD　PALABRA DE LA SEMANA` (18pt, inside the column — O2
  fix confirmed); `BRIEVEN VAN LEZERS` (Joris example letter +
  disclosure, Spanish `Sin cartas reales al cierre…`); boeken
  photo; `ZINNEN VAN DE WEEK　Las frases de la semana` — all 8
  golden sentences + Spanish translations fully visible, no overlap
  with the `VOLGENDE WEEK　LA PRÓXIMA SEMANA (VOL.9)` box (the
  core's occlusion-audit blind spot, visually verified clean).
  Footer `Página 7 de 8`.
- **P8 — CLEAN.** Band `TOETS EN ANTWOORDEN　PRUEBA Y RESPUESTAS`;
  sections A–H, Q113–150; E `Traducir al español` (Q137, Q138) and
  `Traducir al neerlandés` (Q139, Q140) as designed; Q150
  `Escribir` with model essay; pen photo with caption
  (`Een vulpen op een schrift…` + `Foto: Aaron Burden / Unsplash –
  CC0`) — caption ends 10.2px above the answers rule, no collision;
  `ANTWOORDEN　RESPUESTAS — ordenadas por página: busca tu número`
  with all 150 answers (1–150, separators `— PÁGINA 1 —` … `—
  PÁGINA 8 —`). Footer `Página 8 de 8`.

## Inherited core items (not fan-out defects — also in the round-3 FINAL core)

1. P2 `WIST JE DAT?` box: last line `lijnnummers IC, ICD en S.`
   sits 7.77px below the box bottom (spill_sweep 1 SPILL;
   spill_sweep on core-nl gives the identical SPILL).
2. P4 box title `SPEELRONDE 16: NOG ONBEKEND`: boxtitle OBSERVE,
   over=+40.5px, exactly as in core.

Both were left as is — they are core design, present in the FINAL
core, and outside the fan-out's scope (only the explanation layer
was touched).

## Spanish-layer spot-check (read, not just counted)

- All 8 golden Spanish sentences verbatim, each 1× (checks.py).
- Section instructions read correctly in Spanish throughout
  (`Completar`, `Formar frases` / `Forma la frase`, `Traducción` /
  `Traducir al español` / `Traducir al neerlandés`, `Escritura` /
  `Escribir`, `¿Verdadero o falso?`, `Respuestas en la página 8`).
- No Chinese characters remain except U+3000 separators (16×, 2 per
  page — freeze-diff adjudication PASS).
- No internal labels / week codes / language codes in the edition
  (forbidden-label scan OK; the Dutch article word `covers` on P3
  is core text, not an internal label).

## Conclusion

**CLEAN.** No new findings. The two anomalies are inherited from
the round-3 FINAL core and are not fan-out defects. Independent
proofread still required; this round does not certify FINAL.
