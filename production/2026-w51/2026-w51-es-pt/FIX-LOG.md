# FIX-LOG — 2026-w51-es-pt (fan-out of core-es, Chinese → Portuguese explanations)

All fixes are in the explanation layer or layout only. Spanish target
content is byte-identical to core-es (verified by freeze diff).

## Build 1 (2026-12-08 ~08:02 UTC) — first full build

- 255-entry translation map applied (468 replacements); masthead
  spacing 3.0; footer/gloss prefix per `tables.json` pt column.
- Gates: TOTAL 150; p8 150/150 CLEAN (keydiff [137, 138]);
  occlusion 9 flags; spill 1 SPILL; boxtitle 0 DEFECT (1 OBSERVE).

## Build 2–3 — geometry fixes (occlusion 9 → 3 → 0)

- P1 word-of-week gloss 2 lines → 1 line
  (`décimo = bilhete (um décimo), 20 euros.`): was striking the row-B
  rule (LINEX).
- P7 clinic note `cuando…` 2 lines → 1 line
  (`cuando + futuro = subjuntivo.`); corazonada gloss 4 → 3 lines
  (dropped `deste ano`); letters-box note 4 → 2 lines
  (`Sem cartas reais: este é um exemplo. A promessa passa para o
  VOL.9.`). Together these returned P7 col3 to the core's 1963.89 and
  the LA PRÓXIMA SEMANA band clear of the footer.
- P7 golden-sentence translations shortened to one line each (4 items:
  San Ildefonso, Goya gala, jornada 17, Benidorm Fest) so no
  `(Página N)` tail overlaps the next row's quote.
- P1 BREVES rect 416 → 434 (core-inherited spill of `bajo la lluvia.`,
  confirmed identical in core-es): last brief line back inside the box,
  4 px clear of the quiz rule.

## Build 4–6 — proofread fix (round 1)

- **40万 numeral**: `头奖每张 40 万欧元` (= 400,000 euros) had been
  rendered as `40.000 euros` in two places — P1 word bank
  `(40.000 euros por décimo)` and P8 key 3 note
  (`3. 400.000 — 40.000 euros por décimo`). Both contradicted the
  article (`El Gordo deja 400.000 euros por décimo`). Fixed to
  `400.000` in `content12.py` and in `map.json`; all other 万/亿
  numerals in the map audited correct. Only P1/P8 SVG hashes changed.

## Final gates (build 6)

- run.py TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE; deterministic
  (build4 == build5 SVG hashes; dump_reg rebuild changes nothing).
- freeze baseline 8/8; freeze diff adjudicated (added CJK 6, all U+3000;
  only flagged removed string is the core footer tagline
  `LUCERNA SPANISH WEEKLY`, replaced per tables.json).
- p8 extract 150/150; compare CLEAN (keydiff [137, 138], by design).
- occlusion 0 flags; boxtitle 0 DEFECT (1 OBSERVE, P2 title overhang
  adjudicated); spill 0 SPILL.
- print/web PDF text byte-identical; three-way key check (see KIT §7).

## Build 7–8 — proofread fix (round 2, 2026-12-08)

Round-2 verdict on build 6 was NOT FINAL — 3 issues, all P7 golden
translations dropping content words (see
`proofread-round2-independent.md` §8). All fixes in `content7.py`
`quotes` (Portuguese strings only; Spanish source sentences untouched)
plus a per-line size mechanism in the quotes loop
(`for i, (q, cn, pg, *sz)`, size override as 4th tuple element).

- **Issue 1 — San Ildefonso** (`content7.py:120`):
  `As crianças de San Ildefonso cantam os números e os prémios, na televisão e na rádio.`
  → `Crianças de San Ildefonso cantam números e prémios um a um em direto na TV e rádio.`
  Restores "uno a uno, en directo" (one by one, live on TV and radio).
  Rendered at 19.0 pt (see root cause below).
- **Issue 2 — Jornada 17** (`content7.py:124`):
  `A jornada 17, a última antes da pausa de Natal, joga-se a 19 e 20 de dezembro.`
  → `Jornada 17, última antes da pausa de Natal, joga-se no fim de semana de 19-20 de dezembro.`
  Restores "el fin de semana" (the weekend). Rendered at 18.0 pt.
- **Issue 3 — Benidorm Fest** (`content7.py:125`):
  `Na quinta-feira, 17 de dezembro, conhecem-se as 18 canções do Benidorm Fest 2027.`
  → `Quinta, 17 de dezembro, revelam-se as 18 canções candidatas do Benidorm Fest 2027.`
  Restores "candidatas" (candidate). Rendered at 19.5 pt (unchanged).
- `bslib4.py:12`: fixed the stale `RIGHT` comment `# 1885` → `# 1862`
  (comment only; re-verified all 8 SVGs byte-identical after the change).

### Root cause — true column width is 873, not 884 (found in build 7)

The previous fix agent measured with `COLW = (1885-88-28)//2 = 884`,
taking 1885 from the stale `bslib4.py` comment. The code computes
`RIGHT = MX + 4*CW + 3*GUT = 88 + 1690 + 84 = 1862` (page 1950 −
right margin 88), so the real quotes column is
`(1862-88-28)//2 = 873`. Build 7's San Ildefonso (877.9 px) and
Jornada 17 (874.0 px at 18.5 pt) lines therefore wrapped: the
`(Página N)` tail fell to a second `<text>` line (`1)` at y=2278.56,
`4)` at y=2277.21) overlapping the next row's Spanish line —
occlusion 2 TEXTX flags, build 7 rejected. Lesson: the gate is
`svglib.wrap()` itself at `max_w=873`, never a `text_w` total vs an
assumed width. Build 8 sizes (19.0 / 18.0 / 19.5 pt) were verified
1 line each by `wrap()` at 873 with margins 17.5 / 22.3 / 7.3 px, and
the render confirms 8/8 single `<text>` lines.

### Build 7 (superseded — occlusion failure)

- Render lock claimed 09:57:26 UTC (pid 8209, 1,676 MB available),
  released 09:59:19 UTC. run.py TOTAL 150; export 53,423 B.
- Print PDF 1,559,036 B,
  sha256 `20948de5913338906888b22e31d498627f28ad0c022ef2a715afb46af5414be9`;
  web PDF 412,802 B,
  sha256 `3b2f61f4af5c95e2596ba0d310e4dcdc98d1cae2116b641e850e445aec80564b`,
  text layer 50,438 B; text.md sha256
  `578ba79018e5dd287f59b7b99115afd3e566dc0111b90420edfa229e0b37152d`.
- Gates: all green EXCEPT occlusion_audit 2 TEXTX flags
  (`1)`/`4)` tails vs next-row Spanish lines, p7). Everything else
  identical to build 8 (freeze 8/8, p8 CLEAN, keycheck 0, print==web
  identical, P8 baseline 2555.36, D5 rect 434).

### Build 8 (final)

- Render lock claimed 10:12:07 UTC (pid 17736, 1,283 MB available),
  released 10:14:54 UTC. run.py TOTAL 150, 0 FLOW OVERFLOW /
  HEAD TOO WIDE; deterministic (runcopy rebuild 8/8 identical).
- Print PDF `La-Lucerna-VOL8-es-pt.pdf` 1,559,020 bytes,
  sha256 `79d01c178d2074669a7b4936c731d80a903531fec7b98682aef15e235e451aff`.
- Web PDF `La-Lucerna-VOL8-es-pt-web.pdf` 412,789 bytes,
  sha256 `8afb46566ae2a878a57cc81806b11fb8ed563170859e702e1bd94dc7d6e47e24`,
  text layer 50,440 bytes.
- Text export `2026-w51-es-pt.text.md` 53,423 bytes, 1,383 lines,
  sha256 `578ba79018e5dd287f59b7b99115afd3e566dc0111b90420edfa229e0b37152d`
  (same as build 7 — only P7 font sizes changed).
- SVG p7 sha256
  `0bb604718f53d45a2b87c13f6d69c2fab962ffbc3ebb4c70b55249402bb3aaaa`;
  p1–p6/p8 byte-identical to build 6.
- Gates (all fresh, logs in
  `hidden_files/w51/scratch-fix-es-pt-r2-dec08/gates8.log`):
  run.py TOTAL 150; freeze baseline 8/8; freeze diff canonical rc=0
  (added CJK 6, all U+3000; added Latin 451; removed 1,116 adjudicated
  as build 6); p8 extract 150/150, compare CLEAN, keydiff [137, 138];
  occlusion 0 flags; boxtitle 0 DEFECT (1 OBSERVE, P2 title, as
  build 6); spill 0 SPILL; style_check rc=0; keycheck KEY DIFFS 0,
  quotes 8/8; three-way (a) 147/150 diff [137, 138, 150] by design,
  (b) 150/150, (c) 32 checked 0 missing; pdftotext print vs web
  byte-identical (50,440 B raw; 114,651 B layout).
- P7: 8/8 translations single `<text>` lines; new strings 1× each in
  SVG, text.md, print and web text layers; old strings 0× in all four.
  Fixed lines at y=2252.23 (19.0 pt), y=2252.23 (18.0 pt), y=2360.23
  (19.5 pt). P8 last baseline y=2555.36, 40.64 px clear of footer rule
  2596. D5 rect 434 (bottom 2308, quiz rule 2312, 4 px clear).
- Self-proofread: all 8 cards viewed + crops (P7 quotes band, P1
  BREVES, P1 D2 junction, P2 title overhang, P7 col-3, P8 bottom) —
  no overflow, overlap, or footer intrusion. The two reduced-size
  lines are visually indistinguishable from the 19.5 pt lines.
- No edition-local `checks.py` exists; the gates above are the ones
  actually run. No index.json touched, no commit, no publish.

## Build 11 — proofread fix (round 5, 2026-12-08)

Independent proofread round 5 (`proofread-round5-independent.md`)
returned NOT FINAL with 2 issues — both reframe items the build-10
fix deliberately left unchanged (a brief gap, not a builder error).
Fixed IN THIS EDITION only; the core was not touched.

- **Issue 1 — Q69 answer note still gives the wrong weekday for the
  finale** (`content56.py:77`, text.md:1221): note read "O capítulo
  final é na **quinta-feira**, 31 de dezembro, também nos cinemas dos
  EUA". The finale aired Wednesday, Dec 31, 2025 (`date -d 2025-12-31`
  = Wednesday; the reframed article in this same edition says "el
  miércoles 31 de diciembre"). Fixed to "…é na **quarta-feira**, 31 de
  dezembro…". Key C (31 de diciembre) is correct and unchanged.
- **Issue 2 — Q78 stem still presupposes the finale is upcoming**
  (`content56.py:101`, text.md:679): "Todos **están** ___ el capítulo
  final. (esperar)" — present-tense waiting for a finale that aired a
  year ago. Fixed to "Todos **estaban** ___ el capítulo final.
  (esperar)" (past progressive). Key "esperando" is the correct gerund
  and unchanged; the PT key gloss "esperar → esperando" states nothing
  about the finale being upcoming and needs no change. Section-C
  grammar point still works (estar + gerund, now in the imperfect —
  same construction, past tense).
- Old strings occur 0× in content56.py after the fix ("quinta-feira,
  31 de dezembro" 0×, "Todos están ___ el capítulo final" 0×); the
  new strings occur exactly once each ("quarta-feira, 31 de dezembro"
  1× in the Q69 note; "Todos estaban ___ el capítulo final" 1×).
  Registry diff vs build 10 is exactly one entry (Q69 note); Q78's
  stem is not in the registry. All other Stranger Things dates /
  weekdays still correct: article "jueves 25 de diciembre de 2025"
  and "miércoles 31 de diciembre"; fact box "jueves … hace un año";
  Q68 "se estrenó el…".
- Render lock: held at start by `cascade-zh-tw-nl-dec08` (pid 61286,
  alive); driver waited (5 s polls), claimed 11:33:20 UTC (pid 69166,
  long-lived driver shell; 1,734 MB available) and released after
  render. run.py TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE;
  deterministic (dump_reg11 rebuild: SVGs byte-identical).
- Only p5 and p8 SVGs changed vs build 10: p5
  `f62d30ddd26636635e661272a8e9a029d6feb98a5497ae6acc9fc23258132684`
  (Q78 stem); p8
  `3521568d9057da98a51382e25f9b046cd37d4a9d1990ef9207cc8fdb21e685b1`
  (exactly one line: the Q69 answer note). p1–p4, p6, p7 byte-identical
  to build 10.
- Print PDF `La-Lucerna-VOL8-es-pt.pdf` 256,967 bytes (< 1 MB),
  sha256 `7d557d3520c3a9c7082f8aa5767e232c5e4d878f5714940fc7c9ef4a37737d26`.
  Slimmed from the raw 1,559,106-byte render: jpeg_passthrough
  (3 swapped, 0 skipped) → 300,279 B, then font_dedup (3 CJK families
  merged) → 256,967 B. Text layer byte-identical before/after
  slimming (50,550 B).
- Web PDF `La-Lucerna-VOL8-es-pt-web.pdf` 276,203 bytes,
  sha256 `b3ee4dd4ca2111013f6bf0d419539a182e9b26506507b51a32d6fe16912456be`.
  Slimmed with flate_to_jpeg only (no font_dedup on web):
  412,877 → 276,203 B (3 swapped, 0 skipped).
- Text export `2026-w51-es-pt.text.md` 53,534 bytes, 1,383 lines,
  sha256 `439d1a2dbdf71e7798c8afe01f9b7c4845ace9ad81ca6d246a7bc5e2d2331a9c`
  (+1 byte vs build 10 — exactly the "están" → "estaban" byte).
  ABSTRACT.txt unchanged (294 bytes, sha256 `096ad279347eb0d09ffaa5dae6d36d98f9f756b9abd1fbc87164b6ea6d12313f`).
- Gates (all fresh on the shipped build-11 artifacts, logs in
  `hidden_files/w51/scratch-fix-es-pt-stranger2-dec08/`): run.py TOTAL
  150; freeze baseline 8/8; freeze diff canonical rc=0 (added CJK 6,
  all U+3000; added Latin 470 — p5 68 vs build 10's 67, the Q78 stem
  reflow fragment; every other page identical to build 10; string-set
  diff vs the build-10 freeze JSON shows exactly the two changed
  items; --strict-cjk exits 1 solely on the same 6 adjudicated
  U+3000 separators); p8 extract 150/150, compare CLEAN, keydiff
  [137, 138]; occlusion 0 flags; boxtitle 0 DEFECT (1 OBSERVE, P2
  title, as build 10; 288 body lines); spill 0 SPILL;
  style_check rc=0 (min fonts identical to build 10; log identical
  modulo fitz warnings); edge scan 8 pages, 0 TOUCH, 0 NEAR; keycheck
  KEY DIFFS 0, quotes 8/8; three-way (a) 147/150 diff [137, 138, 150]
  by design, (b) 150/150, (c) 32 checked 0 missing; pdftotext print vs
  web byte-identical (50,550 B raw; layout also byte-identical,
  114,887 B); print text diff vs build 10 exactly 2 changed lines.
- P8 last baseline y=2555.36 (unchanged), 40.64 px clear of footer
  rule 2596; re-measured from the final print PDF spans: lowest
  non-footer word yMax → SVG y=2558.94 (descenders), footer words at
  SVG y=2628.5. D5 rect 434 still correct (bottom 2308, quiz rule
  2312, 4 px clear; last brief line `bajo la lluvia.` baseline
  y=2300.4).
- Self-proofread: rendered P5 card viewed — Q78 "Todos estaban ___
  el capítulo final. (esperar)" on one line in section C, neighbours
  unaffected; P8 crop viewed: Q69 note "69. C — O capítulo final é
  na quarta-feira, 31 de dezembro, também nos cinemas dos EUA" across
  two lines; Q68 note unchanged.
- No edition-local `checks.py` exists; the gates above are the ones
  actually run. No index.json touched, no commit, no publish.

### Build 9 (final) — round-3 fix (2026-12-08)

Independent proofread round 3 (`proofread-round3-independent.md`)
returned NOT FINAL with 3 issues, all in P8 answer notes, all
core-inherited but printed wrong in this edition — fixed IN THIS
EDITION only; the core was not touched. Round-2 P7 fixes verified
still correct, untouched.

- **Issue 1 — Q14 wrong square** (`content12.py:264`): note said
  `A Navideña da Plaza Mayor abre até 7 de janeiro`. This edition's
  own article (`:211`), stem (`:291`) and Q24 key/note (`:319`,
  `:1131`) all say Plaza de España; fresh-checked, La Navideña
  2026–27 is at Plaza de España, 21 Nov–7 Jan. Fixed to
  `A Navideña da Plaza de España abre até 7 de janeiro`. (Plaza Mayor
  is the other market, 27 Nov–31 Dec, 104 casetas — untouched; it
  still appears correctly in the article, stems and Q21 note.)
- **Issue 3 — Q45 wrong grammar analysis** (`content34.py:106`):
  `Granada será Capital Europea de la Cultura en 2031.` is copular;
  `Capital…` is the predicative complement, not a direct object.
  Fixed `sujeito + verbo + objeto + tempo` →
  `sujeito + verbo + predicativo + tempo`. Still 2 lines at the same
  baselines (y=1564.78 / 1580.44).
- **Issue 2 — Q135 wrong grammar analysis** (`content8.py:65`):
  `El sábado es la gala de los Forqué.` is copular; `el sábado` is a
  time adverbial, `la gala` the subject — no direct object. Fixed
  `sujeito + verbo + objeto` → `tempo + verbo + sujeito` (same
  character count as the original note, still 1 line at y=2085.58;
  the first candidate `tempo + verbo + sujeito/predicativo` wrapped
  to 2 lines, pushed the P8-keys flow into FLOW OVERFLOW and the last
  baseline to 2573.5 — rejected; the shorter form is the
  proofreader's own analysis and keeps the flow identical to build 8).
- Sweep: after the fixes, `objeto` occurs 0× in sources, SVGs,
  text.md and both PDF text layers; `A Navideña da Plaza Mayor`
  occurs 0× anywhere. The article, stems and keys were correct and
  unchanged.
- Render lock claimed 10:47:31 UTC (pid 34766, 1,241 MB available),
  released 10:49:16 UTC. run.py TOTAL 150, 0 FLOW OVERFLOW /
  HEAD TOO WIDE; deterministic (runcopy rebuild: p1–p7 byte-identical
  to build 8, p8 differs in exactly the 3 fixed lines).
- Print PDF `La-Lucerna-VOL8-es-pt.pdf` 256,889 bytes (< 1 MB),
  sha256 `8d5bd422bde648cd6069386c688190366254658b57d80a349dd65879d21c28cf`.
  Slimmed from the raw 1,559,027-byte render: jpeg_passthrough
  (3 swapped, 0 skipped) → 300,200 B, then font_dedup (3 CJK families
  merged) → 256,889 B. Text layer byte-identical before/after
  slimming (50,449 B).
- Web PDF `La-Lucerna-VOL8-es-pt-web.pdf` 276,119 bytes,
  sha256 `a9999e6498215cf4fe81d27bffb459e6fc8333ce739188d3584e26441ebf6850`.
  Slimmed with flate_to_jpeg only (no font_dedup on web):
  412,793 → 276,119 B (3 swapped, 0 skipped).
- Text export `2026-w51-es-pt.text.md` 53,432 bytes, 1,383 lines,
  sha256 `b66d35e931dbed0bb5d6bee2cb5a59650437d0f679ac251fcea69d49e5c59715`
  (+9 bytes vs build 8 — exactly the three fixes).
- SVG p8 sha256
  `60a3a2fd031b227b0857d9f9d610cf79cd74640e97c65009fbc4c6cf984a83aa`;
  p1–p7 byte-identical to build 8.
- Gates (all fresh on the shipped build-9 artifacts, logs in
  `hidden_files/w51/scratch-fix-es-pt-r3-dec08/`): run.py TOTAL 150;
  freeze baseline 8/8; freeze diff canonical rc=0 (added CJK 6, all
  U+3000; added Latin 451 — identical to build 8; --strict-cjk exits
  1 solely on the same 6 adjudicated U+3000 separators); p8 extract
  150/150, compare CLEAN, keydiff [137, 138]; occlusion 0 flags;
  boxtitle 0 DEFECT (1 OBSERVE, P2 title, as build 8); spill
  0 SPILL; style_check rc=0 (min fonts identical to build 8);
  keycheck KEY DIFFS 0, quotes 8/8; three-way (a) 147/150 diff
  [137, 138, 150] by design, (b) 150/150, (c) 32 checked 0 missing;
  pdftotext print vs web byte-identical (50,449 B raw; layout also
  byte-identical).
- P8 last baseline y=2555.36 (unchanged), 40.64 px clear of footer
  rule 2596; re-measured from the final print PDF spans: lowest
  non-footer word yMax → SVG y=2558.94 (descenders), footer words at
  SVG y=2628.5. D5 rect 434 still correct (bottom 2308, quiz rule
  2312, 4 px clear; last brief line `bajo la lluvia.` baseline
  y=2300.4).
- Self-proofread (`proofread-round4-self.md`): rendered P8 card
  viewed + crops of the three fixed notes and the P8 bottom — all
  three fixes present as printed, single/double lines as designed,
  no overflow, overlap, or footer intrusion.
- No edition-local `checks.py` exists; the gates above are the ones
  actually run. No index.json touched, no commit, no publish.

## Render (2026-12-08 09:03–09:08 UTC, after build 6, no source changes)

- Render lock claimed 09:03:57 UTC (pid 18322, 1256 MB free), released
  09:08:07 UTC; next holder `fanout-es-en-dec08` claimed it 09:08:09 UTC.
- Print PDF `La-Lucerna-VOL8-es-pt.pdf` 1,558,808 bytes,
  sha256 `950b23a25e8cf0e8181d0cb96414f2659a8fa698704e63e209268ff95fb1318e`.
- Web PDF `La-Lucerna-VOL8-es-pt-web.pdf` 412,572 bytes,
  sha256 `c851e9177b19a8284c89224af1c5987cf0c8840a93426e29acfdc5b7c31e2915`,
  text layer 50,430 bytes.
- pdftotext print vs web: byte-identical (raw and -layout).
- Post-render gates on the final SVGs (hashes identical to build 6):
  style_check rc=0, keycheck KEY DIFFS 0, quotes 8/8, three-way
  check clean (147/150 vs core [137, 138, 150]; 150/150 registry vs
  printed keys; 32/32 key-in-article).
- No fixes after render; SVGs unchanged by the render.

## Build 10 — proofread fix (round 4, 2026-12-08)

- **Issue 1 (independent proofread round 4, verdict NOT FINAL — the only
  issue): P5 «Stranger Things» dated the season-5 release to December
  2026.** It aired in 2025: Vol. 1 premiered Nov 26, 2025; Vol. 2 Thu
  Dec 25, 2025; finale Wed Dec 31, 2025 (`date -d` verified: Thu
  2025-12-25, Wed 2025-12-31, Fri 2026-12-25, Thu 2026-12-31). The
  edition's weekdays (viernes 25, jueves 31) matched 2026, not the real
  2025 dates. Core-inherited (core-es content56.py:24/:29/:39/:51,
  content8.py:32) — fixed IN THIS EDITION ONLY; the core was not
  touched. Anniversary reframe (the show came out a year ago; Dec 25,
  2026 is a rewatch), exactly five changes in `content56.py`, Spanish
  wording as specified (the pattern the other es editions will copy
  verbatim):
  1. Article para: "el viernes 25 de diciembre llega" → "hace un año,
     el jueves 25 de diciembre de 2025, llegó"; "se estrenó" →
     "se había estrenado"; "el jueves 31 de diciembre" → "el miércoles
     31 de diciembre"; "¿qué pasará" → "¿qué pasó".
  2. Fact box: "25 — de diciembre, viernes: «Stranger Things», volumen
     2" → "25 — de diciembre, jueves: «Stranger Things», volumen 2,
     hace un año" (PT gloss likewise: sexta-feira → quinta-feira,
     + "há um ano").
  3. shb line 1: "el viernes 25 llega «Stranger Things»." → "el
     viernes 25 vuelve «Stranger Things», un año después."
     ("viernes 25" stays — Dec 25, 2026 IS a Friday; this line is about
     the present-day rewatch.)
  4. etvous: "¿Ves «Stranger Things» el 25 o esperas al final?" →
     "¿Vuelves a ver «Stranger Things» el 25 o esperas al final?";
     PT gloss "logo no dia 25" → "outra vez no dia 25".
  5. Q68 stem: "El volumen 2 de «Stranger Things» llega el..." →
     "…se estrenó el..."; PT key gloss "chega a 25 de dezembro" →
     "estreou a 25 de dezembro". Key stays B.
- Deliberately NOT changed: Q69 (capítulo final, key C 31 de diciembre);
  Q76 gerund "El 25 estaremos ___ «Stranger Things». (ver)" key
  "viendo" (a Dec 25, 2026 rewatch); D V/F "El volumen 1 se estrenó el
  26 de noviembre." key Verdadero; P8 Q120 "«Stranger Things» ___ el 25
  de diciembre. (A. duerme · B. vuelve)" key B; "El ___ final es el 31
  de diciembre." key "capítulo"; the gloss line; title/byline; shb line
  2 ("una serie para Navidad"). All keys verified preserved in the
  final print text (68. B, 69. C, 76. viendo, 81. Verdadero, 120. B).
- Old strings occur 0× in content56.py after the fix; the five new
  strings occur exactly as specified. text.md diff vs build 9 shows
  exactly the five changed items (7 changed lines), nothing else.
- Render lock: held at start by `es-ru-fix-note14-dec08` (pid 55689,
  alive); waited until it released, verified the holder pid gone, then
  claimed 11:13:22 UTC (pid 56738, long-lived sleeper; 1,380 MB
  available) and released after render + gates. run.py TOTAL 150,
  0 FLOW OVERFLOW / HEAD TOO WIDE; deterministic (dump_reg rebuild:
  SVGs byte-identical; keycheck rebuild also left hashes unchanged).
- Only p5 and p8 SVGs changed vs build 9: p5
  `6b9d05ca04cf50f779a04105ee1ab4787ceb8504b15bf144ee2fc0c59886e036`
  (the five fixes); p8
  `a1b3076b5a57aefd52c1a034d79300c746069f4da9ebb4d9c0388489b1d442f9`
  (exactly one line: the Q68 answer note, part of fix item 5 — P8
  answers are registry-generated). p1–p4, p6, p7 byte-identical to
  build 9.
- Print PDF `La-Lucerna-VOL8-es-pt.pdf` 256,960 bytes (< 1 MB),
  sha256 `538b655a0cc1e0673bd4cd72830c23127ea6e3d85b9f07b741f02f29d1493410`.
  Slimmed from the raw 1,559,098-byte render: jpeg_passthrough
  (3 swapped, 0 skipped) → 300,271 B, then font_dedup (3 CJK families
  merged) → 256,960 B. Text layer byte-identical before/after
  slimming (50,549 B).
- Web PDF `La-Lucerna-VOL8-es-pt-web.pdf` 276,197 bytes,
  sha256 `5d4a6d82f08479cbd907a256de254fd56a37d25f16cbe0dd2cd3cb14d3dba576`.
  Slimmed with flate_to_jpeg only (no font_dedup on web):
  412,871 → 276,197 B (3 swapped, 0 skipped).
- Text export `2026-w51-es-pt.text.md` 53,533 bytes, 1,383 lines,
  sha256 `933ed943137c33ecdcc7b1c3abcd68a6ec7de8f6a78bc64af4275d61d8c868f7`
  (+101 bytes vs build 9 — exactly the five fixes).
  ABSTRACT.txt unchanged (294 bytes, sha256 `096ad279347eb0d09ffaa5dae6d36d98f9f756b9abd1fbc87164b6ea6d12313f`).
- Gates (all fresh on the shipped build-10 artifacts, logs in
  `hidden_files/w51/scratch-fix-es-pt-stranger-dec08/`): run.py TOTAL
  150; freeze baseline 8/8; freeze diff canonical rc=0 (added CJK 6,
  all U+3000; added Latin 469 — p5 67 vs build 9's 49, all reflow
  fragments of the five items; every other page's count identical to
  build 9; --strict-cjk exits 1 solely on the same 6 adjudicated
  U+3000 separators); p8 extract 150/150, compare CLEAN, keydiff
  [137, 138]; occlusion 0 flags; boxtitle 0 DEFECT (1 OBSERVE, P2
  title, as build 9; 288 body lines vs 286); spill 0 SPILL;
  style_check rc=0 (min fonts identical to build 9); D2 scan clean
  (P1 SVG byte-identical to build 9, occlusion 0 LINEX); keycheck KEY
  DIFFS 0, quotes 8/8; three-way (a) 147/150 diff [137, 138, 150] by
  design, (b) 150/150, (c) 32 checked 0 missing; pdftotext print vs
  web byte-identical (50,549 B raw; layout also byte-identical,
  114,914 B).
- P8 last baseline y=2555.36 (unchanged), 40.64 px clear of footer
  rule 2596; re-measured from the final print PDF spans: lowest
  non-footer word yMax → SVG y=2558.94 (descenders), footer words at
  SVG y=2628.5.
- Self-proofread: rendered P5 card viewed — article reflows cleanly
  and ends "¿qué pasó con Once y con Vecna?"; fact-box Stranger entry
  wraps to 5 lines inside its box (build 9: 4 lines; the box wraps
  entries by design, sibling entries wrap too), no spill; shb, etvous
  + PT gloss, Q68 stem all as printed; P5-ex ends 2406/2580; footer
  clean. P8 crop viewed: Q68 note "estreou a 25 de dezembro" on one
  line; Q69 note unchanged.
- No edition-local `checks.py` exists; the gates above are the ones
  actually run. No index.json touched, no commit, no publish.
