# FIX-LOG — 2026-w51-es-en (Spanish target, English explanations)

Fan-out of core-es. Translation map: scratch map.json (261 entries) +
apply_map.py. Builds: build 1 (map v1) → build 2 (P7 fix) → build 3
(P1 gloss + P2 title) → build 4 (BREVES box height, final) → build 5
(P8 notes 135/45) → build 6 (Stranger Things anniversary reframe,
see F7).

## F1 — P7 col3 overflow (build 1 → build 2)

- Found: build 1 P7 col3 ended 2019.41 vs core 1963.89 (+55.52px); the
  "next week" band would have been pushed over the footer.
- Cause (measured): errores note 4 (+26.52px, 1→2 lines) + lectores
  disclosure (+29px, 2→3 lines). English runs longer than the Chinese
  originals.
- Fix (map only): note 4 → "“entre” = between, for a range.";
  disclosure → "No real letters arrived by press time; this sample
  stands in. See VOL.9." Edition sources restored from core, map
  rebuilt, re-applied.
- Verified: build 2 P7 col3 ends 1963.89 exactly = core.

## F2 — P1 word-of-week gloss crossed the row-B rule (build 2 → build 3)

- Found: occlusion_audit 1 NEW [LINEX] flag on P1: the second line of
  the "décimo" gloss ("euros each.") sat on the hline at y=1844.
- Cause: the English gloss ("décimo = lottery ticket (a tenth of a
  ticket), 20 euros each.") wrapped to 2 lines; the Chinese original
  was 1 line.
- Fix (map only): gloss → "décimo = lottery ticket (a tenth), 20
  euros." (1 line at 19pt in 422.5px; the "tenth" meaning is also in
  the Spanish definition above and in the P1 bridge). Edition sources
  restored from core, map rebuilt, re-applied.
- Verified: build 3 occlusion 0 flags.

## F3 — P2 box title overhang (build 2 → build 3)

- Found: boxtitle_check [TITLE] observe over +311.0px (right) for
  "LA NAVIDAD EN LAS CALLES　Christmas markets at a glance" (core
  +112.0px). The box is single-column (422.5px, inner 386.5px); the
  English gloss is far longer than the Chinese one.
- Fix (map only): title → "LA NAVIDAD EN LAS CALLES　Markets".
  Measured: bare title 355.5px (fits); "Markets" 473.5px, over +69.0px
  — smaller than the core's +112.0px, landing in empty next-column
  space at that y (verified on the card).
- Verified: build 3 boxtitle 0 DEFECT, P2 observe +69.0px.

## F4 — P1 BREVES box shortfall, inherited from the core (build 3 → build 4)

- Found: spill_sweep 1 SPILL on P1: the last BREVES line ("bajo la
  lluvia.") sat 10.40px below the box bottom (box 1874 + 416 = 2290;
  ink bottom 2300.4). The core carries the identical SPILL at the
  identical coordinates (same hardcoded height, same Spanish text) —
  verified by running spill_sweep on core-es.
- Fix (layout, edition copy only — NOT the core): content12.py BREVES
  rect height 416 → 432 (box bottom 2306; 5.6px below the ink, 6px
  above the quiz hline at y=2312). The map does not touch this line.
- Verified: build 4 spill 0 SPILL, 75 OBSERVE; P1 card shows the last
  line inside the box.

## F5 — P8 note 135 wrong grammar analysis, core-inherited (build 4 → build 5)

- Found: independent proofread of sibling es-nl found a core-inherited
  error this edition also carries (coordinator-verified by grep): P8
  note 135 read "El sábado es la gala de los Forqué. (S + V +
  object)". A copular sentence has no direct object: "el sábado" is a
  time adverbial, "la gala" is the subject/predicative complement.
  The same error sits in core-es/content8.py:65 ("主语 + 动词 + 宾语")
  — per the settled rule ("inherited from core does not excuse a
  defect") fixed IN THIS EDITION. The core was NOT touched
  (core-es/content8.py:65 still reads "主语 + 动词 + 宾语"; freeze
  baseline 8/8 byte-identical confirms core SVGs intact).
- Fix (edition sources only): content8.py:65 note → "Time first,
  verb, then subject" (same word-order style as sibling notes 133/134
  "Time first, verb second" / "Time first"). The note is one line in
  the source; it renders wrapped to 2 lines in the P8 answers
  ("… — Time first, verb, then" / "subject"). A correct replacement
  cannot be as short as the 14-char original — "if possible" does not
  apply; the P8-keys flow absorbs the extra line (2486 → 2502/2560).
- Checked first, NOT changed: P8 note 14 "La Navideña open until
  7 January" (content12.py:264) names no square and is not wrong.
- Verified: run.py TOTAL 150, 0 overflow; P8-keys 2502/2560; only
  p8-ejercicios.svg changed (p1–p7 hashes identical to build 4);
  fix visible on the rendered P8 card (crop-135.png); printed-keys
  149/149; text.md 52,259 B.

## F6 — P8 note 45 imprecise copular analysis (build 5a → build 5b)

- Found: whole-edition grep for "(S + V + object)"-style analyses on
  copular sentences (coordinator scope addition, from the es-pt
  round-3 all-"objeto" sweep): content34.py:106 read "Granada será
  Capital Europea de la Cultura en 2031. (S + V + object + time)".
  "Será" is copular (ser); "Capital Europea de la Cultura" is the
  predicative complement (Spanish "atributo"), not an object. First
  fixed to "(S + V + complement + time)" (build 5a), then adjudicated:
  bare "complement" is the correct hypernym (a predicative complement
  IS a complement; SVC is a standard pattern label), so it is NOT
  wrong the way "object" was — but for an English-speaking B1 reader
  it is imprecise/misleading: it does not distinguish a
  subject/predicative complement from an object complement, and in
  learner materials "complement" is routinely misread as the
  object-like element after the verb. This fix round exists to
  eliminate exactly that misreading of copular structure, so the
  precise term is used (Quirk et al. / Huddleston & Pullum:
  the element after a copular verb is a predicative complement).
- Fix (edition sources only): content34.py:106 note → "S + V +
  predicative complement + time". Keeps the established S+V pattern-
  label style of the P3 notes (102/104 "S + V + time"). The note is
  one line in the source; it renders wrapped to 2 lines exactly as
  before ("… — S + V +" / "predicative complement + time") — P8-keys
  flow unchanged at 2502/2560, entry 46 unmoved (y=1564.78).
- Verified: run.py TOTAL 150, 0 overflow; only p8-ejercicios.svg
  changed vs build 5a; fix visible on the rendered P8 card
  (crop-45.png); printed-keys 149/149; freeze diff vs build 4 shows
  ONLY the two fixed notes changed (added: 135 new line, "subject",
  "predicative complement + time"; removed: none).
- Sweep result: no other "(S + V + object)"-style analysis on a
  copular sentence remains in the edition (grep over content*.py:
  102/104 "S + V + time" are non-copular — passive "se anuncian" and
  intransitive "llega" — and correct as written). Zero "object"
  strings remain in the shipped text.md.

## F7 — P5 «Stranger Things» anniversary reframe (build 5 → build 6)

- Found: build 5's round-3 FINAL verdict does not stand in substance —
  the edition dated the season-5 release to December 2026. It aired in
  2025: Vol. 1 Wed Nov 26, 2025; Vol. 2 Thu Dec 25, 2025; finale Wed Dec
  31, 2025 (`date -d` verified: Thu 2025-12-25, Wed 2025-12-31, Fri
  2026-12-25, Thu 2026-12-31). Core-inherited — fixed IN THIS EDITION
  ONLY; the core was not touched. Pattern proven by sibling es-pt
  build 11 (round-6 independent proofread FINAL, 0 issues, with exactly
  this reframe: es-pt build 10 did items 1–5, build 11 items 6–7).
  Spanish source strings are VERBATIM identical to the es-pt pattern
  (checked string-by-string, including the full article para); English
  glosses reworded in-edition style. Seven items, all in
  `content56.py` only:
  1. Article para: "el viernes 25 de diciembre llega" → "hace un año,
     el jueves 25 de diciembre de 2025, llegó"; "se estrenó" → "se
     había estrenado"; "el jueves 31 de diciembre" → "el miércoles 31
     de diciembre"; "¿qué pasará" → "¿qué pasó".
  2. Fact box: "25 — de diciembre, viernes: «Stranger Things», volumen
     2 (Fri 25 December: Stranger Things, volume 2)" → "25 — de
     diciembre, jueves: «Stranger Things», volumen 2, hace un año (Thu
     25 December 2025: Stranger Things, volume 2, one year ago)".
  3. shb line 1: "el viernes 25 llega «Stranger Things»." → "el
     viernes 25 vuelve «Stranger Things», un año después." ("viernes
     25" stays — Dec 25, 2026 IS a Friday; this line is the present-day
     rewatch.)
  4. etvous: "¿Ves «Stranger Things» el 25 o esperas al final?" →
     "¿Vuelves a ver «Stranger Things» el 25 o esperas al final?";
     English gloss "Will you watch Stranger Things on the 25th" →
     "Will you watch Stranger Things again on the 25th".
  5. Q68 stem: "El volumen 2 de «Stranger Things» llega el..." → "…
     se estrenó el..."; key stays B; note gloss "Stranger Things vol.
     2 on 25 Dec" → "Stranger Things vol. 2 premiered 25 Dec 2025".
  6. Q69 answer note: "Finale Thu 31 Dec, also in US cinemas" →
     "Finale Wed 31 Dec 2025, also in US cinemas" (the finale aired
     Wednesday). Key C (31 de diciembre) unchanged. Whole-edition
     sweep of English notes tied to Dec 25/31 weekdays: this was the
     only wrong weekday (the other Thursday mentions are Dec 17,
     Benidorm songs — Thu 2026-12-17, correct).
  7. Q78 stem: "Todos están ___ el capítulo final. (esperar)" →
     "Todos estaban ___ el capítulo final. (esperar)" (past
     progressive — present-tense waiting for a finale that aired a year
     ago is incoherent). Key "esperando" unchanged; note gloss
     "esperar → esperando" states nothing about the finale and needs no
     change.
- Deliberately NOT changed (verified in the final text.md): Q69
  options/key C; Q76 gerund "El 25 estaremos ___ «Stranger Things».
  (ver)" key "viendo" (a Dec 25, 2026 rewatch); D V/F "El volumen 1 se
  estrenó el 26 de noviembre." key Verdadero; P8 Q120 "«Stranger
  Things» ___ el 25 de diciembre. (A. duerme · B. vuelve)" key B;
  notes 14/45/135 untouched (note 45 "(S + V + predicative complement
  + time)", note 135 "(Time first, verb, then subject)").
- Old strings occur 0× in source, text.md, registry, SVGs and both PDF
  text layers ("el viernes 25 de diciembre llega", "el jueves 31 de
  diciembre", "Todos están ___ el capítulo final", "¿qué pasará con
  Once", "Finale Thu 31 Dec", "Fri 25 December", "vol. 2 on 25 Dec",
  "llega el... A. 26"). Registry diff vs build 5 is exactly two
  entries (Q68, Q69 notes); all keys equal; Q78's stem is not in the
  registry. text.md diff vs build 5 is exactly the seven items
  (9 changed lines, +124 bytes).
- Render lock: driver started 11:57:56Z (pid 4103, 2,021 MB
  available), waited through two holders (`w51-cascade-zh-tw-ja-dec08`
  pid 1987, then `corr-zh-tw-en-dec08` pid 2232; 5 s foreground polls,
  never touched another holder's lock), claimed after 12:02:20Z,
  render OK 12:03:40Z, released 12:03:40Z. run.py TOTAL 150, 0 FLOW
  OVERFLOW / HEAD TOO WIDE; deterministic (dump_reg6 rebuild: SVGs
  byte-identical 8/8). Only p5 and p8 SVGs changed vs build 5: p5
  `86705c955171b8299c1361714b89242f2e8b2a5662ff24ccc2fcabeaa20afa34`
  (items 1–5, 7); p8
  `9998377cb906d74649f1a5839c82f2759e3fa90677f05e6d4e37a14ab349d98d`
  (exactly two lines: the Q68/Q69 answer notes, registry-generated).
  p1–p4, p6, p7 byte-identical to build 5.
- Flow ends: P5-main 1244/1560 (was 1179 — the longer para); P5 col3
  ends 1462.28 (unchanged); P5-ex 2406/2580 (unchanged); P8-keys
  2502/2560 (unchanged); P8 last baseline 2485.90 (entry 150,
  unchanged); lowest answer line 74 at baseline 2553.70, 42.3px clear
  of the footer rule at 2596.
- Print PDF `La-Lucerna-VOL8-es-en.pdf` 256,225 bytes (< 1 MB),
  sha256 `1f3ed5097d7be81a1c797c0f2ada5304d5130ae04bdb545d7bd78fae92c8f2e9`.
  Slimmed from the raw 1,558,277-byte render: jpeg_passthrough
  (3 swapped, 0 skipped) → 299,450 B, then font_dedup (3 CJK families
  merged) → 256,225 B. Text layer byte-identical before/after slimming
  (49,197 B raw; 112,017 B -layout).
- Web PDF `La-Lucerna-VOL8-es-en-web.pdf` 275,383 bytes,
  sha256 `0e6acfdd2d1ce9d5a5f79339f1355173d5ee7ad5a339cf2d50d84f8c4a323c36`.
  Slimmed with flate_to_jpeg only (no font_dedup on web):
  412,057 → 275,383 B (3 swapped, 0 skipped). Text layer
  byte-identical raw vs slimmed; print vs web byte-identical.
- Text export `2026-w51-es-en.text.md` 52,383 bytes, 1,383 lines,
  sha256 `40bf8deab6bf50fd5610aceb51395c7448624117a1f863c7b0e458fec00f7db2`
  (+124 bytes vs build 5 — exactly the seven fixes).
  ABSTRACT.txt unchanged (266 bytes, sha256
  `8a531d2bafbf257869030f124b7bda39f276b176f151139bbef8faa8269730be`).
- Gates (all fresh on the shipped build-6 artifacts, logs in
  `hidden_files/w51/scratch-fix-es-en-stranger-dec08/`): run.py TOTAL
  150; checks.py PASS; freeze baseline 8/8; freeze diff canonical
  rc=0 (added CJK 9, all U+3000; added Latin 454 — build 5's 435 +19,
  all p5 reflow fragments of the seven items; every other page's count
  identical to build 5; string-set diff vs the build-5 freeze JSON
  shows exactly the seven items on p5/p8 and nothing else;
  --strict-cjk exits 1 solely on the same 9 adjudicated U+3000
  separators); p8 extract 150/150, compare CLEAN, keydiff [137, 138];
  occlusion 0 flags; boxtitle 0 DEFECT (2 OBSERVE, P2 title +69.0px
  and P5 "Figures" +55.7px, as build 5; 286 body lines vs 284);
  spill 0 SPILL; style_check rc=0 (min fonts identical to build 5:
  p1 11.62, p2 12.75, p3 11.62, p4 12.75, p5 11.62, p6 12.75, p7 11.62,
  p8 10.12 pt; badges 138, 0 mismatches; CJK 0); keycheck KEY DIFFS 0,
  quotes 0 defective; three-way (a) 148/150 diff [137, 138] by design,
  (b) 149/149 printed keys, (c) 150 checked 0 missing; edge scan 8
  pages, 0 TOUCH, 0 NEAR; pdftotext print vs web byte-identical
  (49,197 B raw; 112,017 B -layout).
- Self-proofread: rendered P5 card viewed — article reflows cleanly
  across columns and ends "¿qué pasó con Once y con Vecna?"; fact-box
  Stranger entry wraps to 3 lines inside its box, no spill; shb,
  etvous + English gloss, Q68 stem (3 lines), Q78 "Todos estaban"
  (one line) all as printed; P5-ex ends 2406/2580; footer clean. P8
  crops viewed: Q68/Q69 notes on one line each ("68. B — Stranger
  Things vol. 2 premiered 25 Dec 2025", "69. C — Finale Wed 31 Dec
  2025, also in US cinemas"); entry 150 clear above the footer rule.
- No independent proofread (a fresh round follows); no commit/push/
  lint/Discord. Core untouched.

## Not fixed (inherited, documented)

- P5 box title "BENIDORM FEST, EN CIFRAS　Figures" over +55.7px
  (core +17.7px): any English gloss overflows this single-column box
  (the Spanish title alone is ~353px of the 386.5px inner width);
  "Figures" matches the other two "en cifras" boxes. Overhang lands in
  empty next-column space; verified on the card. Left as is.
- P7 frases rows 2/6/7 wrap to 2 lines (nominal row 126.7px vs 108px
  pitch); glyph ink does not collide (~4px gap) — identical to the
  core. Left as is.
- Q150 registry key stays in Chinese ("（开放题，范文如下）") by design:
  it is never printed in the PDF (Writing items print only the note in
  the P8 answers); only its note is English. p8.py lists the [137,
  138] key diffs as informational, not failures.
