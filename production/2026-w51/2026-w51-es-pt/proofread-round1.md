# Self-proofread round 1 — 2026-w51-es-pt (builder)

Date: 2026-12-08. Method: full read of all visible text extracted from the
8 built SVGs (`scratch-fanout-es-pt-dec08/all-text.txt`), answer-by-answer
check of all 150 P8 keys against the articles, dates/weekdays re-checked
with `date -d` (Europe/Lisbon), plus crop目视 of the five geometry regions
the gates flagged (`qc/*.png`). Spanish target text was verified
byte-identical to core-es via the freeze diff (adjudicated; see KIT §7).

## Findings (all fixed, gates re-run green)

- **D1 — numeral mistranslation (40万 → 40.000).** The core's Chinese
  gloss/note `头奖每张 40 万欧元` means 400,000 euros (40 × 10,000), but
  the translation map rendered it as `40.000 euros`. Two places:
  P1 word bank `(40.000 euros por décimo)` and P8 key 3 note
  `3. 400.000 — 40.000 euros por décimo`. Both contradicted the article
  itself (`El Gordo deja 400.000 euros por décimo`). Fixed to `400.000`
  in `content12.py` (2 spots) and in `map.json` (2 entries); the rest of
  the map's 万/亿 numerals were audited and are correct
  (28.7亿 → 2.870 milhões; 9800万 → 98 milhões; 12.5万 → 125.000;
  5万 → 50.000; 10万 → 100.000). Rebuilt; only P1/P8 SVG hashes changed.
- **D2 — P1 word-of-week gloss wrapped to 2 lines and struck the row-B
  rule** (occlusion LINEX). Shortened to one line:
  `décimo = bilhete (um décimo), 20 euros.` Crop-verified clear of the
  rule.
- **D3 — P7 golden-sentence translations wrapped to 2 lines** (3 TEXTX
  overlaps where a translation's `(Página N)` tail sat on the next row's
  quote). Shortened 4 translations to one line each (San Ildefonso,
  Goya gala, jornada 17, Benidorm Fest). Crop-verified clean rows.
- **D4 — P7 col-3 boxes grew 113.52 px and pushed the LA PRÓXIMA SEMANA
  band into the footer** (5 TEXTX flags). Causes, all Portuguese text
  wrapping to more lines than the Chinese original: clinic note
  `cuando…` 1→2 lines (+26.52), corazonada gloss 3→4 lines (+29),
  letters-box note 2→4 lines (+58). Shortened each back to the core's
  line count (`cuando + futuro = subjuntivo.`; corazonada gloss without
  `deste ano`; `Sem cartas reais: este é um exemplo. A promessa passa
  para o VOL.9.`). P7 col3 now ends 1963.89, exactly the core's value;
  band/footer crop-verified clean.
- **D5 — P1 BREVES box spill** (`bajo la lluvia.` 10.40 px below the box).
  Inherited from core-es (core `spill_sweep` reports the identical
  SPILL). Fixed in this edition only by extending the BREVES rect
  416 → 434 (bottom 2308, 4 px clear of the quiz rule at 2312);
  no content changed. Crop-verified: last line inside the box.
  Spill sweep now 0 SPILL.

## Adjudicated, no change

- **P2 box title OBSERVE** (`LA NAVIDAD EN LAS CALLES　Os mercados de
  Natal`, over +215 px vs core +112 px). Crop-verified: the title is a
  section head that overhangs its tinted box into the empty gutter; it
  ends well before the `¿SABÍAS QUE…?` box, hits nothing, is not
  clipped. Same layout pattern as the core; not a defect.
- **Freeze diff**: only remaining flagged removed string is
  `LUCERNA SPANISH WEEKLY` — the core footer's English tagline,
  correctly replaced by the Portuguese footer per `tables.json`
  (`SEMANÁRIO ESPANHOL VOL.8　TEXTOS EM ESPANHOL　EXPLICAÇÕES EM
  PORTUGUÊS`). Every other removed Latin string is a re-split fragment
  whose words all survive in the edition. No Spanish target text lost.
- **P8-keys flow cursor 2 px past nominal bottom** (ends y=2562 vs
  bottom 2560, same as the core's flow). No ink past y=2580; footer
  rule at 2596 clear; occlusion 0 flags. Not a defect.
- **P8 compare keydiff [137, 138]**: the two ES→PT translation
  exercises; their keys are Portuguese sentences by design (same as
  W50 es-pt). Informational only.

## Checks done, no findings

- All 150 P8 keys checked against the articles/options: all correct
  (spot list in KIT §8). Q150 redação note (99-word modelo) verified.
- Dates/weekdays: Dec 14 Mon, 15 Tue, 17 Thu, 19 Sat, 20 Sun, 22 Tue,
  23 Wed, 25 Fri, 31 Thu; Jan 26 Tue / Jan 28 Thu / Jan 30 Sat 2027;
  Feb 6 Sat 2027 — all match the text.
- Day counts: Nov 29 → Dec 23 = 24 days; Nov 29 → Jan 15–20 = 47–52
  days — match the P6 text.
- TO-FILL: 19 occurrences in the SVGs, all verbatim/boxed, none filled.
- No Chinese ideographs in `.py` sources (except svglib.py comments)
  or in `2026-w51-es-pt.text.md` (98 U+3000 furniture separators only).
- Levels A2 48 / B1 74 / B2 28; pages 10/18/18/18/18/18/12/38;
  MODELO 99 words — match the core KIT.
- Gates (final build): run.py TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO
  WIDE; freeze baseline 8/8 + diff adjudicated; p8 extract 150/150 +
  compare CLEAN; occlusion 0 flags; boxtitle 0 DEFECT (1 OBSERVE, see
  above); spill 0 SPILL; print/web PDF text byte-identical (see KIT §7).
