# Proofread — round 1 (builder self-pass, 2026-12-08)

Edition 2026-w51-pt-es (target pt, reader es), VOL.8, week Dec 14–20, 2026.
Self-proofread on the RENDERED product: all 8 cards viewed, print PDF
text read, full .text.md read end to end, registry + gates run. Status:
CLEAN — 0 issues found. 3 build fixes (F1/F2/F3) were made pre-render
(see FIX-LOG.md). NOT FINAL — independent proofread is the coordinator's
job.

## Method

- Read all 8 rendered cards (cards/p1-capa.png … p8-avaliacao.png) end
  to end.
- Read the full exported text (2026-w51-pt-es.text.md, 1333 lines, all 8
  pages + 150 answers) end to end.
- Verified all 150 keys: registry vs core keys (150/150 byte-identical,
  keydiff []), registry vs P8 printed keys (p8.py SVG parse: all 150
  present, missing=[]), key-in-article check 64 checked, 0 missing.
- Spot-checked facts against the core KIT on the cards and in the text:
  Dunesday Wed 16 / Thu 17; 13th 2nd instalment Fri 18 (legal Sun 20);
  Mega da Virada over R$ 1 billion, draw Fri Jan 1 2027 11h; Palmeiras
  2–1 Grêmio, penta (1998, 2012, 2015, 2020, 2026); Flamengo 82 points
  (club count 10 incl. 1987, official 9); Bolsa Família minimum R$ 691,
  unified Dec 10; codfish +34%, basket € 60.22; Sandy & Junior residency
  Jul 2027, 363k queue; Multishow Wed Dec 9, Anitta 10 nominations;
  Slayer Thu 17, Roberto Carlos Fri 18, Lionel Richie Sat 19 / Sun 20;
  Advent 4th candle Sun 20 (purple), summer Mon 21 17h50; Encontro de
  Natal Sat 26; Fuvest 2nd phase Dec 6–7, ~31.7k / 8,147 places, 6.5%
  absence, 1st call Jan 26 2027; Unesp 65,706 / 5,850, final Jan 27 2027;
  Enem retake Dec 15–16, scores Jan 18 2027; covid 50.4% of SRAG deaths,
  8,193 deaths in 2026, PJ.2.1 since Nov 19; Supercopa Sun Jan 24 2027.
  All match the core.
- Target-language text diff (core text.md vs edition text.md): every
  removed line is explanation-layer (headers, taglines, glosses, bridges,
  instructions, P8 notes) or export header metadata; all 150 answer-line
  keys byte-identical. No article text, headline, stem, or key changed.
- Gates (all on final artifacts): run.py TOTAL 150, zero warnings;
  freeze 8/8 baseline; freeze diff vs true core translation-only;
  p8 CLEAN; occlusion 0; boxtitle 0; spill 0; three-way 150/150.
- Text layer: print vs web pdftotext byte-identical, 50,075 bytes.
- P8 true last baseline SVG 2554.37, clearance 31.22 PDF pt to footer
  rule; min fonts whole-doc 10.125pt, P8 10.125pt.

## Findings

None. 0 issues.

## Page-by-page visual notes

- P1: masthead + Spanish kicker/tagline correct; lead, hot list,
  contents, briefs, quiz (Q7–Q10) all inside; Washoe Theater photo with
  Spanish caption; footer "Página 1 de 8". Q7 options wrap to 3 lines,
  tight but inside the page; footer intact.
- P2: article, gloss box in Spanish, "E VOCÊ?" in Spanish, timeline,
  exercises with "Completa"/"Relaciona cada palabra" labels; match_set
  instr fits on one line; footer intact.
- P3: Roberto Carlos concert photo with Spanish caption; TO-FILL marker
  visible in the article (inherited core item, ceremony Dec 9); Advent
  box; exercises with "Construye" labels; footer intact.
- P4: timeline table, "OS NÚMEROS" box, match_set "Relaciona cada
  palabra" fits; footer intact.
- P5: library photo with Spanish caption; "E VOCÊ?" in Spanish; V/F
  exercises with "Responde" labels; footer intact.
- P6: bar chart 50.4%/49.6%, timeline box, gloss box in Spanish;
  exercises clean; footer intact. Article column 2 starts mid-sentence
  (normal flow continuation from column 1).
- P7: three language columns with Spanish bridges; Santa (Thomas Nast
  1881) image with Spanish caption; "ERROS COMUNS" with "→" corrections;
  "CARTAS DOS LEITORES" with Spanish disclosure; "FRASES DA SEMANA"
  with page attributions, in-column, tight to quotes; "A PRÓXIMA SEMANA
  (VOL.9)" band; footer intact. Mid-page white space below the image
  matches the core layout.
- P8: exercises A–H with Spanish instr labels ("Construye", "Reescribe",
  "Escribe"); model text + Copacabana photo with Spanish caption;
  answers zone 150/150 with "— Página N —" headers; last line Q150
  "Texto modelo abaixo — Texto modelo abajo (100 palabras)"; footer
  "Página 8 de 8" intact, answers end well above it.

## Translation spot-checks (Spanish explanation layer)

- Type names: Completar la frase / Opción múltiple / Relacionar las
  palabras / Construir la frase / Verdadero o falso / Reescribir /
  Redacción — consistent on all pages and in all 150 answer lines.
- Instr labels: Completa / Construye / Reescribe / Escribe / Responde /
  Relaciona cada palabra — all fit their columns.
- Glosses: all Spanish ("estreia — la primera exhibición de una
  película", "parcela — una parte del pago", "internação — quedarse en
  el hospital para recibir tratamiento", etc.); "Nota — " prefix
  everywhere.
- Bridges: "Lee el texto de la página N y elige la respuesta correcta.",
  "Usa las palabras del cuadro.", "Mira los dos cuadros de arriba y
  elige la respuesta correcta.", "¿Y tú? …" boxes — all natural Spanish.
- Answer notes: all Spanish, factually matching keys and articles.
  Spot-checked: Q13 "En la segunda cuota caen el INSS y el IR."; Q32
  "La 4.ª vela (día 20) es morada; la rosa se encendió el 13."; Q56–59
  comparatives (mais/menos) correct; Q80–82 V/F keys correct; Q104
  "«Pai Natal» en Portugal; en Brasil «Papai Noel»"; Q117 "más de R$
  1.000 millones"; Q123 "El premio no se acumula: va para la quina.";
  Q126 "La corona del Adviento tiene cuatro velas: tres moradas y una
  rosa."; Q141–144 matching keys b/a/c/d correct; Q150 "Texto modelo
  abaixo — Texto modelo abajo (100 palabras)".
- Film titles in notes are rendered in Spanish ("«Vengadores: Doctor
  Destino»", "«Dune: Parte Tres»") — explanation layer, consistent
  with the en-es precedent; the issue's own titles stay Portuguese.
- Masthead/footer furniture fully Spanish; "Página {n} de 8" on all 8
  pages; no Portuguese explanation text left in the Spanish layer
  (checked: no "Nota: " with Portuguese gloss, no untranslated bridge).
- Q150 key "Texto modelo abaixo" kept Portuguese (target content);
  note translated.

## TO-FILL carried over (1, boxed, no invented value)

1. P3 — Prêmio Multishow 2026 winners (ceremony Wed Dec 9, after Dec 7
   press time). `[TO-FILL: vencedores do Prêmio Multishow 2026, 9 de
   dezembro]` carried over byte-identical.

## F-MAIL

None — no reader mail in this task; readers' letters in P7 are the core's
example only, with the VOL.9 promise carried over.
