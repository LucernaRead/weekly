# SYNC-LOG — 2026-w52-nl-es

Fan-out of W52 core-nl (round-3 FINAL, zero findings) into Spanish
explanation layer. Built 2026-12-14. Not published: no insert, no
commit, no push, index.json untouched.

## Core verification (recomputed before building and at the end, match dispatch)
- text `2026-w52-nl-nl.text.md` 49,537 B,
  sha256 `0d6a19436e56e4ec1042705b0ae423cb1ae6df8e2c8864d61865f72c108c0e40`
- print `De-Lucerna-VOL9.pdf` 2,245,521 B,
  sha256 `bcfa72d20dd3d09723cecc3f84f6c3c2f420d36112d1c714bba4b4f0bd31ccbe`
- web `De-Lucerna-VOL9-web.pdf` 833,579 B,
  sha256 `fcbff0771a7318386887cf22a387ffd8977b57659f56061439651f5b42c8a507`
- ABSTRACT 506 B,
  sha256 `93bce39772fb265a945aa330058d9385d1b5e5ea5c17c452d844e8fbaca93176`

## Translation method
- Copied core-nl to the edition dir (core copies of KIT/proofreads/
  FIX-LOG/core text/PDFs/ABSTRACT/cards/svg moved to scratch
  `core-copies/`, nothing deleted).
- Literal map `scratch-fanout-nl-es/map.json`: 260 entries, 499
  replacements, longest-first, applied by `apply_map.py` (two-phase:
  simulate + count-verify on copies, abort without writing on any
  mismatch, then write). Inventory of explanation strings taken from
  the W52 nl-fr map keys (same core) plus Spanish furniture entries
  (masthead, footer pairing, PÁGINA separator). Only the Chinese
  explanation layer was replaced: furniture, band subtitles, glosses
  (`译注｜` / `讲解｜` → `Nota — `), bridges, exercise types/
  instructions, all 150 registry notes, TO-FILL surroundings
  unchanged, photo-box gloss parts, chart caption gloss, P7 clinic/
  word/letters disclosure, quote glosses (`Pagina N` kept Dutch,
  W51 nl-es precedent), P8 keys heading.
- Furniture follows W51 nl-es: masthead `SEMANARIO NEERLANDÉS
  VOL.9　RADIO　TOP 2000`, kicker `ELKE WEEK IN HET NEDERLANDS
  CADA SEMANA`, footer `De Lucerna　VOL.9　Texto en neerlandés
  Explicaciones en español　LUCERNA DUTCH WEEKLY`, page line
  `Página {n} de 8`, gloss prefix `Nota — `, P8 separator
  `— PÁGINA {pg} —`; types Completar frases / Opción única /
  Relacionar palabras / Verdadero o falso / Formar frases / Texto
  con huecos / Traducción / Escritura; instructions Completar /
  Verdadero o falso / Forma la frase / Traducir al español /
  Traducir al neerlandés / Escribir / Relaciona cada palabra.
  PDF naming follows W51 nl-es: `Lucerna-VOL9.pdf` /
  `Lucerna-VOL9.web.pdf` (render.py output name changed accordingly).
- Translation exercises 137/138: keys are now Spanish sentences;
  139/140: stems are now Spanish, Dutch keys unchanged. Registry
  keydiff vs core is exactly [137, 138] (p8.py compare).
- `svglib.py`: `_D5_READER = "cjk"` → `"latin"` (Spanish reader;
  Latin explanation in Newsreader; TO-FILL brackets and U+3000
  spaces still route to the CJK SC face), plus the D2 trailing-space
  fix ported verbatim from W52 nl-fr svglib.py. No CJK↔Latin ink
  junction remains in visible text (no Han in the edition).
- Layout shortening rounds (Spanish runs longer than Chinese):
  fix1 P1 bridge/word-of-week gloss (P1-headline overflow), P8
  answer notes, P7 letters Spanish; fix2 P8 note shortenings
  (keys over bottom); fix3 boxtitle DEFECTs (EN CIFRAS → CIFRAS via
  RESUMEN, Véanse… shortened, RECUÉRDALO → TRUCO); fix4 leading
  space before Spanish halfwidth parentheses in P1/P5/P6 boxes +
  P6 F1 gloss shortened. Dutch core text untouched in all rounds.
- TO-FILL: 9 printed markers kept verbatim (T1×1 P1, T2×2 P1+P6,
  T3×2 P2+P7, T4 P3, T5/T6/T7 P4), byte-identical to core sources
  (verified by regex extraction, sorted lists equal).

## Build result
- run.py TOTAL 150, zero warnings; dump_reg 150; text export 51,615 B.
- Render + webpdf under one render-lock hold each time
  (MemAvailable 2,361 MB first, 1,396 MB final after 1463 tries at
  2 s poll); print raw 3,991,165 B -> q80 845,939 B; web raw
  1,826,821 B -> q80 506,310 B; pdftotext print==web 52,713 B,
  q80==raw both; render diff print 0.000083 / web 0.000140
  (<= 0.0005).
- Gates: freeze baseline 8/8; freeze diff added CJK 16 (all U+3000);
  p8 CLEAN keydiff [137, 138]; occlusion 0; boxtitle 0 DEFECT;
  spill 0 SPILL. 8 cards viewed. Self-proofread round 1 done,
  NOT FINAL.
