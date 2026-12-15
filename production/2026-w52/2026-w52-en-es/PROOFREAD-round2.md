FINAL — 2026-w52-en-es (target en, reader es), independent proofread round 2, 2026-12-14. Zero findings in one full round.

## Scope performed
- Read SOP (/home/hatch/workspace/weekly-direct/SOP.md) and brief (/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/brief-proofreader.md) in full; edition WEEKLY-KIT.md and builder proofread-round1.md read as claims to verify, not as evidence.
- P1–P8 full text read line by line (2026-w52-en-es.text.md, 1,375 lines) against core-en text.md (full diff, 1,036 diff lines, every changed line inspected): English articles, headlines, stems, options, match definitions, chart labels, TO-FILL boxes, example letter, model text and answer notes are byte-identical to core; every difference is Spanish explanation layer (masthead/kicker/badge/footer, glosses, captions, instructions, instr labels Completa/Reescribir/Corrige/Relacionar las palabras, type names, golden-sentence attributions, Readers' Corner, P8 Opciones/Niveles/ANSWERS header/PÁGINA separators) or the edition header lines.
- Spanish layer checked for mistranslation of English examples and contradiction with corrections/keys: headwords and quoted examples stay in original English ("Seven fixtures fill Boxing Day.", "The score is 1–0." "Who scored?"); glosses faithful (fixture = un partido de la lista; blackout = nada de fútbol en directo en la televisión británica el sábado por la tarde; wicket = un jugador eliminado en críquet; roster/warm-up/fancy dress, contender/stream/pantomime, solstice/daylight/bank holiday, treble 20 = 60 puntos, tres treble 20 = 180); grammar notes correct (will + verbo; past simple = cuándo pasó, present perfect = pasó y ahora importa; the passive = be + participio pasado, Úsala; second conditional = if + past simple, would + verbo, Úsalo); no hasta-type deadline error (Readers' Corner: desde VOL.9 / antes del cierre de esta edición / desde VOL.10 order and press-time semantics preserved; example-letter disclosure faithful, no name/city); first-vs-order semantics preserved (Canada play Switzerland first untouched in core text, caption/instruction layer introduces no reordering); no same-string mapping error in keys or fact boxes (answer lines verified below; P6 chart labels frozen).
- 150 exercises: numbering continuous 1–150, by page 10/17/18/18/18/18/12/39 (P1 1–10, P2 11–27, P3 28–45, P4 46–63, P5 64–81, P6 82–99, P7 100–111, P8 112–150), levels and type counts match KIT (A2 60/B1 68/B2 22; Opción múltiple 45, Completar la frase 33, Relacionar las palabras 20, Reescribir 16, Completar la frase de oro 8, Texto con huecos 8, Lectura de gráfico 6, Diálogo 5, Corregir el error 4, Paráfrasis 4, Redacción 1). Every answer rechecked against stem/article/chart (incl. match mappings P2 24–27, P3 38–41, P4 56–59, P5 74–77, P8 141–144; chart 82–87; P8 cloze/MCQ/reading 112–132): all correct. Registry answer lines vs core: 150/150 identical in level, key and note (only type names Spanish; answer notes keep core English per dispatch).
- TO-FILL: 7 markers verbatim, identical strings and positions to core (T1×2 P1/P3, T2×2 P1/P4, T3/T4 P4, T5 P5, T6 P5); no answer depends on a TO-FILL result.
- Dates/weekdays verified with date -d (Europe/London): 2026-12-21 Monday, 12-22 Tuesday, 12-25 Friday, 12-26 Saturday, 12-27 Sunday, 12-28 Monday, 12-31 Thursday, 2027-01-03 Sunday — all as printed.
- All 8 cards visually inspected (p1-front … p8-test): masthead pairing badge and footer pairing visible, Spanish accents render correctly (INGLÉS, ESPAÑOL, Sídney, práctica, búsqueda, ¿Y TÚ?, página, críquet, Úsala/Úsalo, PÁGINA), no overflow, overlap, footer intrusion or wrong glyphs; images match captions (Sydney Harbour/bridge, Stonehenge, Rialto Montreal, Wembley 1923 crowd, Alexandra Palace, Samuel Johnson); P8 answers end above footer rule.
- ABSTRACT.txt: Spanish, single line (one trailing newline), no ASCII double quote, 538 B; content matches issue (Boxing Day four countries, seven Premier League matches, Melbourne Test, Sydney–Hobart, World Junior hockey, solstice, Christmas Number One, Harry Potter, 150 exercises, A2–B2, answers page 8).

## Mechanical gates (rerun independently)
- freeze.py diff (core-en/svg vs edition svg): added Latin strings 248 (all Spanish explanation layer), added CJK 9, all U+3000 furniture separators; removed strings audited item by item per page — furniture, glosses, captions, instructions/instr labels, Readers' Corner, P8 header/separators only; no article text, headline, stem, option or key removed. Frozen English byte-identical.
- p8.py compare --total 150: CLEAN, core noted 75, edition noted 75/150 = core, missing=[], extra_count=0, uncertain=[], keydiff=[].
- occlusion_audit.py: selftest OK (6 planted classes fired), 0 flags.
- boxtitle_check.py: 22 titles, 200 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal.
- spill_sweep.py: 36 boxes, 148 candidates, 0 SPILL, 148 OBSERVE (adjacent-column observations only, visually confirmed clean).
- pdftotext print vs web: byte-identical, 45,879 B each (cmp clean). pdfinfo: both 8 pages, 1462.5 x 2025 pts.

## Four SHA (recomputed, match dispatch and KIT)
Core en (FINAL):
- text 0702756b7cf4418dfeab9ecb0c56eaefc08895d8bf378987cf8bc659cd68b92b, 55,236 B
- print cdeebdc794403d52300f8b0656f23dc3b3ef601694216250f323bf26bd1196de, 802,322 B
- web 90f8080cc02392cb4fd13b3d2f36fd5057a5e6d59241170b0b2a6353d803af8c, 352,405 B
- ABSTRACT 73979a9c80d230695a3e69ac2bb3b2b5415763cab523e45122f11e238a434ff3, 439 B

Edition en-es:
- text 291d2e1316481eea38d9c234a0b375e9710787b285de6482b7f9bfa3eb6a0b6e, 56,146 B
- print 8dab6434f8d2f030373a5f246ffc67f102635d3e7b24db65e34caf768214a3fe, 810,604 B
- web 9be301bd44873d1a031a025b612a3851c8acb5a3de49e3b345d9845fd53d47ac, 360,699 B
- ABSTRACT 2b21fdd5ee03d18e3181e8285745c4de2bbcb141b690e835c4761c73b46dd60f, 538 B

Verdict: FINAL. No file other than this report was written.
