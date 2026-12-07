# Proofread — round 1 (builder self-pass, 2026-12-07)

Edition 2026-w51-en-es (target en, reader es), VOL.8, week Dec 14–20, 2026.
Self-proofread on the RENDERED product: all 8 cards viewed, print PDF
text read, registry + gates run. Status: CLEAN — 1 finding, fixed
pre-render (see F1 below). No findings outstanding.

## Method

- Read all 8 rendered cards (cards/p1-front.png … p8-test.png) end to end.
- Verified all 150 keys: registry vs core keys (149/150, only Q150's
  translated label differs), registry vs P8 printed keys (p8.py SVG
  parse: all 150 present, missing=[]; print-PDF column-aware parse:
  142/150 with the same missing set and artifact pattern as the core's
  own print PDF parsed the same way — method-limited, not content),
  key-in-article check 150 checked, 0 missing.
- Spot-checked facts against the core KIT on the cards: 114 of 115
  charges, 958 pages, £830.69m, 1,536,000 accounts (1,059,000 IG +
  477,000 FB), 81%, GTA VI $3.79bn / 32.5m units, ~14m records,
  Bank Rate 4%, £2,166 / £1,723, Buffett died Tue 1 Dec aged 96,
  Ashes 3rd Test Thu Dec 17, Strictly final Sat Dec 19, SPOTY Sun
  Dec 13. All match the core.
- Target-language text diff (core text.md vs edition text.md): 203
  removed / 205 added lines; every removed line is explanation-layer
  (headers, taglines, glosses, bridges, instructions, P8 notes) or
  export header metadata; all 150 answer-line keys byte-identical
  except Q150 (translated label). No article text, headline, stem,
  or key changed.
- Gates (all on final build-2 artifacts): run.py TOTAL 150, zero
  warnings; freeze 8/8; p8 EXTRA_ONLY, missing=[], extra=[38, 41],
  keydiff=[150]; occlusion 0 flags; boxtitle 0 DEFECT; spill 0 SPILL;
  font minima 11.25pt (≥ 9.75pt floor); print/web text byte-identical.

## Findings

- F1 (fixed pre-render, build 2): p8.py first compare was SHORT,
  missing=[74]. Q74 note "prohibición c" is 13 chars, over the 12-char
  print threshold, while core "ban c" prints. Fixed in content56.py:
  "prohibición c" → "prohibir c" (10 chars). Rebuilt, re-exported,
  re-ran p8: EXTRA_ONLY, missing=[], extra=[38, 41]. Confirmed in the
  final P8 card: "74. c (prohibir c)" prints.
- Extra [38, 41] adjudicated acceptance, not defects: Spanish notes
  "taquillazo b" / "latiguillo c" are 12 chars so print; the core's
  English notes ("blockbuster b" / "catchphrase c") are 13 chars so
  do not. Same precedent as W50 en-es (EXTRA_ONLY, extra=[95]).

## Page-by-page visual notes

- P1: kicker "SEMANARIO INGLÉS · VOL.8 · CITY · SPOTY · THE JUNGLE"
  fits; "Nota: a verdict = …" gloss correct; IN BRIEF box clean, last
  line inside the box; word-of-week tail ("…el recurso.") ends above
  the rule; footer "Página 1 de 8". TO-FILL T1/T2 boxed.
- P2: gloss box "Nota — to break up = …" fits; AND YOU? in Spanish;
  SAY IT strip "Tres formas de decir la fecha"; bridges Spanish.
- P3: gloss box "Nota — a blockbuster = …" fits; "Nota: cinco frases…"
  fits; TO-FILL T3 boxed.
- P4: gloss box "Nota — the urn = …" fits; TO-FILL T4/T5 boxed;
  "Nota: las frases cortas son inglés vivo…" fits.
- P5: gloss box "Nota — a ban = …" fits; "Nota: treble 20 = 60
  puntos…" fits. The photo's two-letter edge sliver is the known
  core non-defect (part of the PD source photo) — not fixed.
- P6: gloss box "Nota — a breach = …" fits; both "Nota:" lines fit;
  TO-FILL T6 boxed. "about 75%" figure kept as in core (known
  non-defect; Q84 key unaffected).
- P7: all gloss boxes "Nota — …" fit; Readers' Corner in Spanish;
  example-letter disclosure in Spanish, letter text verbatim English;
  "Frases de oro…" bridge in Spanish. P7-main flow 1977/2560 (+106
  vs core from the Spanish Readers' Corner/glosses) — the last golden
  sentence wraps across columns 2→3 ("The race is open — and the
  songs are" / "already playing.") in correct reading order; nothing
  touches the footer.
- P8: "Opciones:" label; ANSWERS header "Todas las respuestas con
  notas breves (páginas 1–8)"; "— PÁGINA N —" separators; H WRITING
  [B1] + MODEL box (99 words). Keys flow ends 2512/2560, last baseline
  y=2558.78, footer rule at 2596 — 37.2 units clear, confirmed on the
  card: the last key line "150. pregunta abierta: texto modelo en el
  cuadro (se valora por el contenido)" sits well above the footer.
  No clip, no footer intrusion (unlike the sibling en-zh-cn build,
  which ended 11 over).

## Translation spot-checks (Spanish explanation layer)

- Kicker / sub-kicker / "THE BIG STORY Titular" / "Nota — " gloss
  prefix / "Nota: " bridge prefix / footer "Página N de 8" — all per
  W50 en-es precedent, verified on the cards.
- Type names: Completar la frase / Opción múltiple / Reescribir /
  Relacionar las palabras / Lectura de gráfico / Completar la frase
  de oro / Condicional / Pasiva / Corregir el error / Texto con
  huecos / Paráfrasis / Diálogo / Redacción; instr: Completa /
  Reescribir / Corrige.
- P8 notes kept short to protect the keys flow end (e.g. "ganador de
  SPOTY: dom. 13 de dic.", "filtración: unos 14 millones",
  "64 de 65: no cambia", "pregunta abierta: texto modelo en el
  cuadro").

## TO-FILL carried over (6, all boxed, no invented values)

T1 I'm a Celebrity winner; T2 SPOTY winner; T3 Strictly winner;
T4 Ashes 3rd Test result; T5 PL Matchweek 16 results; T6 Bank of
England decision. All present in the rendered cards, verbatim from
the core.

## F-MAIL

Editor's example + disclosure carried over exactly (disclosure in
Spanish, letter text verbatim English); no reader letter invented.
Promise rolled to VOL.9 as in the core.
