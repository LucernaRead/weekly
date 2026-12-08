# La Lucerna — WEEKLY KIT — 2026-w51-it-es

- Edition: `2026-w51-it-es` — Italian target, Spanish reader
- Volume: VOL.8 — Issue: 2026-12-14 – 2026-12-20
- Source core: `production/2026-w51/core-it/` (round-3 independent proofread FINAL, 0 issues; build 4)
- Fan-out build: 2026-12-07, build 2 (final; build 1 + one header fix, see FIX-LOG.md)
- Pages: 8 — Exercises: 150
- By page: P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38
- By level: A2 46 / B1 71 / B2 33
- By type (Spanish): Completa la frase 62, Opción múltiple 61, Relaciona las palabras 12,
  Forma frases 7, Verdadero o falso 3, Encuentra el error 4, Escritura 1
- Model text (P8 H): 87 words (counted)
- P8 minimum answer font: 9.75 pt (same floor as core)

## Files (final)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-it-es.pdf` (print) | 334,497 | `5b6191db50511bccd21388bd294340da712d9eac8ca081776f7b3921e832b622` |
| `Lucerna-VOL8-it-es.web.pdf` (web) | 961,990 | `e938dadd44ee355377b7233ed89f259c5d4bf40ad037f7a292a6af12f6d41e9d` |
| `2026-w51-it-es.text.md` | 50,770 | `b0129bdb06a35c09271a166cf2b4780966fb6cf34a7132475777d118993cc0d4` |
| `ABSTRACT.txt` | 252 | `a54398b7481a7d68600aca1559bbbb956f8c1ad06a45d2ac536ac01392a3d523` |

Print PDF: fat 10,980,521 B → JPEG passthrough + A4×150 q80 → 334,497 B (3.0%).
Web PDF carries a real text layer; print/web pdftotext plain + layout byte-identical;
slim print vs fat print plain + layout byte-identical.

## Page SVGs (final, build 2)

| Page | SHA-256 (first 16) |
|---|---|
| p1-prima | `10e898a66595e645` |
| p2-vita | `555d83ccb57b1672` |
| p3-cultura | `7983c226c7b2804f` |
| p4-sport | `a33a5556b2c780b9` |
| p5-giovani | `fcda812a90bafa63` |
| p6-approfondimento | `09e6c5d24b457f2c` |
| p7-lingua | `b2a330734d4bd588` |
| p8-valutazione | `4b8591179e6858bd` |

Cards (`cards/*.png`, 1950×2700): p1 `2b8b2804…`, p2 `ed60cb1a…`,
p3 `dcad44a4…`, p4 `f98773b8…`, p5 `bff9fc3c…`, p6 `00a7c803…`,
p7 `07267123…`, p8 `dbbb8d86…`.

## Gates (all PASS, final build 2)

- `run.py`: TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE (`build2.log`)
- `head_check.py`: PASS, 0 defects (`headcheck2.log`)
- `checks.py`: PASS (run via `run_build.py` — see `build2.log`)
- Freeze baseline: 8/8 OK (core hashes reproduced exactly; core untouched)
- Freeze diff: rc=0 — added CJK 43 (all U+3000 furniture separators), added Latin 367
  (Spanish explanation layer); adjudicated: all added strings are Spanish explanations,
  all removed strings are Italian explanations (`freeze-diff2.log/json`)
- Registry three-way check: keys identical to core except ex. 150 (parenthetical
  translated, never printed as a key); types match rename map; notes changed in 117/150
  (translated set), 33 unchanged (grammar notes + arithmetic); counts match core exactly
- `p8.py` extract: 150/150; compare vs core: CLEAN — missing=[], extra_count=0,
  uncertain=[], keydiff=[] (`p8-compare2.log`)
- Occlusion audit: 0 flags (selftest OK, all 6 planted classes fired; clean controls silent)
  (`occlusion2.log`)
- Spill sweep: 0 SPILL (29 boxes, 72 candidates, 72 OBSERVE) (`spill2.log`)
- Boxtitle check: 0 DEFECT, 0 OBSERVE, 0 marginal (24 titles, 207 body lines) (`boxtitle2.log`)
- Text layers: print == web (plain + layout), slim == fat (plain + layout), all byte-identical
- P8 last key baseline (rendered print PDF): 1911.68 pt = **2548.91 SVG units**,
  inside the 2560 guide (margin 8.32 pt / 11.09 units). Last key: 73. tesoretti.
  (SVG measurement agrees: 2548.90.)
- D2 cross-script junctions: 117 text elements with U+3000 separators measured;
  **minimum ink gap 17.00 SVG units** (at 17 pt footer text; U+3000 advances a full em);
  **0 zero-width gaps**.

## Translation scope

- Translated to Spanish: exercise type names and instruction labels, bridges, glosses,
  ex notes (Italian key terms kept), band subtitles (Italian kept + Spanish appended),
  box titles with appended Spanish (except width-forced bare boxes, per W50 precedent),
  E TU? instruction tails, P7 error explanations, FRASI DELLA SETTIMANA glosses,
  P7 LA PAROLA second paragraph, LETTERE disclosure, RISPOSTE headers, P8 writing bridge,
  footer, top strip, kicker, `— PÁGINA {N} —`.
- Kept byte-identical to core: articles, headlines, stems, keys, captions + credits,
  bylines, P7 language-column paragraphs, P7 example letter, FRASI quotes, MODEL text,
  schedule/classifica tables, facts boxes, TO-FILL text.
- Kept Italian (W50 precedent): verb-form grammar notes.
- `svglib.py`: `_D5_READER = "latin"`.
- Deliberate deviation from W50 it-es: the P8 key-150 check is `== "Escritura"`,
  so key 150 prints the core ✓ form (`150. ✓ Texto modelo en el recuadro H (87 palabras)`)
  instead of W50's long form. p8 compare still CLEAN.

## TO-FILL (stay boxed and unfilled — 8 markers, 5 items)

1. Sanremo 2027: 23 Big + Giovani winner (P3)
2. Serie A MD14 Monday 7 Dec games (P4)
3. Champions League MD6 8–9 Dec (P4)
4. Serie A MD15 results 11–14 Dec (P4)
5. Manovra commission votes 16 Dec (P6)

## Proofread

- Round 1 (self, 2026-12-07): `proofread-round1.md` — **FINAL — 0 issues.**
  1 issue found during visual inspection (missing page numbers on P3–P6 exercise headers),
  fixed in build 2, all gates re-run green, cards re-inspected, text.md re-exported.
  See FIX-LOG.md.
