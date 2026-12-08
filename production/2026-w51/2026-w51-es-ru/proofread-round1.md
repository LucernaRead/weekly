# Proofread round 1 — 2026-w51-es-ru (self, 2026-12-08)

Scope: full read of `2026-w51-es-ru.text.md` (all 8 pages, 150 exercises
plus the P8 answers block), line by line, against the core facts. The
Spanish target layer was verified separately and mechanically (freeze diff:
no Spanish target word lost; three-way check: registry vs printed keys
150/150). This round judges the Russian explanation layer: grammar,
correctness of every note/gloss/key explanation, dates, numbers, names,
and consistency.

## What was checked

- P1: masthead, kicker, El Gordo lead (2.870M / 98M more / 400k / 20€ /
  125k / 50k / 205 series / 100.000 numbers / 1.807 prizes), LOS PREMIOS
  and EN CIFRAS boxes, Cinco Claves, EN ESTA EDICIÓN, LA PALABRA, UNA
  SEMANA CINCO CITAS, BREVES (RAE / Granada / Valencia), QUIZ RELÁMPAGO.
- P2: Christmas markets article (dates, 104 casetas, 1786, 22 Dec, 7 Jan),
  glosses (belén / caseta / tió / caganer / alumbrado), ¿SABÍAS QUE…?
  (90M tourists, 127.524M €), LOS DÍAS, exercises A–D.
- P3: cinema article (Goya nominations Tue 15 Dec 11:00, 232 films, gala
  6 Feb 2027 Pamplona; Forqué Sat 19 IFEMA; Vengadores Thu 17, Dune Fri
  18), Granada 2031, EL CINE EN TRES DATOS, TO-FILL boxes present and
  unfilled, exercises A–D.
- P4: Liga/Copa/Champions article (J16 11–14 Dec, J17 19–20 Dec, Copa
  15–17 Dec, Champions J6 8–9 Dec), fixture table, TO-FILL boxes present
  and unfilled, exercises A–D.
- P5: Benidorm Fest (18 songs Thu 17, 896 received, semifinals 26/28 Jan,
  final Sat 30 Jan) + Stranger Things (vol. 2 Fri 25 Dec, vol. 1 26 Nov,
  final Thu 31 Dec), EN CIFRAS box, exercises A–D.
- P6: investidura article (Feijóo/Abascal, Cortes 23 Dec, investidura
  15–20 Jan, absolute majority 176/350, second vote simple majority),
  EL RESULTADO box — all 10 TO-FILL places present and unfilled,
  pensions TO-FILL present and unfilled, timeline (24 days / 47–52 days),
  cesta +8.6% / inflation 4.1% / 588.365 contracts / retirement 67 from
  1 Jan 2027, exercises A–D.
- P7: future simple / lottery words / words of the year (slopaganda,
  human, mogging/maxxing, arancel 2025), ERRORES TÍPICOS (4 items),
  LA PALABRA (corazonada), CARTAS (Marta example letter, full-width
  parens kept verbatim as core target content), FRASES DE LA SEMANA
  (8 quotes, Russian glosses), LA PRÓXIMA SEMANA.
- P8: exercises A–H (all 38) + the full answers block, keys 1–150:
  every key against its stem, every Russian note for grammar and fact.
  Spot-verified: pretérito perfecto forms (ha sumado/ha ganado/
  ha empezado/ha enfrentado/ha terminado), future forms (sorteará/
  compraré/escucharemos, tendré), gerunds (escuchando/viendo/cantando/
  esperando), comparatives (peor/mejor), match glosses, translate items
  (137/138 Russian keys correct; 139/140 Spanish keys with Russian word
  glosses correct).

## Findings

**Zero findings.** No Russian grammar error, no wrong date/number/name,
no mistranslated gloss, no missing explanation, no invented fact, no
TO-FILL filled.

## Observations (non-blocking, no fix)

- Q133/Q134 state the same "time first" rule in different words
  ("Время — в начале" vs "Сначала время"). This mirrors the core's own
  distinct phrasings ("时间在前，动词第二" vs "时间在前"); both are
  correct Russian. Left as is.
- Q82's note is a single "Пока неизвестно". Minimal but complete in
  context: the stem states the full proposition ("Ya se sabe que el
  ganador irá a Eurovisión"), so the note only needs the negation.
- Fix-pass shortenings (Q15/Q32/Q69/Q82/Q85/Q89/Q92/Q95/Q96/Q127/Q132/
  Q133/Q139, P7 quotes 1/4/7, P4 ¿Y TÚ?) drop details that remain visible
  in the adjacent Spanish stem/article (closed-door detail, film subtitle,
  fair name, venue). Each is documented in FIX-LOG.md; all answers stay
  identifiable and correct.
- Transliteration choices are consistent: "белен" (belén), "Навиденья"
  (Navideña), "Фейхоо/Абаскаль" (Feijóo/Abascal), "Мстители: Судный
  день", "Дюна: Часть третья", "Очень странные дела".

## Verdict

**PASS — proofread round 1, zero findings.** The edition is ready to
ship pending the render + PDF gates (style_check, print/web text identity,
P8 measured baseline, slimming).
