# La Lucerna — WEEKLY KIT — 2026-w51-it-pt

- Edition: `2026-w51-it-pt` — Italian target, Portuguese reader
- Volume: VOL.8 — Issue: 2026-12-14 – 2026-12-20
- Source core: `production/2026-w51/core-it/` (round-3 independent proofread FINAL, 0 issues; build 4)
- Fan-out build: 2026-12-08, build 2 (final; build 1 + one P8 keys-flow fix, see FIX-LOG.md)
- Pages: 8 — Exercises: 150
- By page: P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38
- By level: A2 46 / B1 71 / B2 33
- By type (Portuguese): Completa a frase 62, Escolha múltipla 61, Associa as palavras 12,
  Forma frases 7, Verdadeiro ou falso 3, Encontra o erro 4, Escrita 1
- Model text (P8 H): 87 words (counted)
- P8 minimum answer font: 9.75 pt (same floor as core)

## Files (final)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-it-pt.pdf` (print) | 337,039 | `1d2c3c7bd1cd4d36ec6c6d370c128dcd40cb083f9e2d36f961397ffbb11367c0` |
| `Lucerna-VOL8-it-pt.web.pdf` (web) | 964,523 | `40bed3ca4a2f79da7c40c8b97ef2e2133d7f52229885c250f0bc490c0eb76841` |
| `2026-w51-it-pt.text.md` | 50,396 | `ef3f8eeb806d03d3e4ab0dfe9d57c39330f3cac45a3c9ce28d48c83ab9911ca3` |
| `ABSTRACT.txt` | 267 | `5deb8bb71ee693106b00c183a0af93002b4beabc339abf3aad67f69fda1a5264` |

Print PDF: fat 10,983,075 B → JPEG passthrough + A4×150 q80 → 337,039 B (3.1%).
Web PDF carries a real text layer; print/web pdftotext plain + layout byte-identical;
slim print vs fat print plain + layout byte-identical.

## Page SVGs (final, build 2)

| Page | SHA-256 (first 16) |
|---|---|
| p1-prima | `a28d5f5f39b11489` |
| p2-vita | `fef7246f90415be8` |
| p3-cultura | `a7bd8e710dd14918` |
| p4-sport | `3faa67fbbc123ab3` |
| p5-giovani | `803f80a956f8ff02` |
| p6-approfondimento | `03fc2e403ecaee3f` |
| p7-lingua | `14485edaeaef9255` |
| p8-valutazione | `764f645b358edae6` |

Cards (`cards/*.png`, 1950×2700): p1 `8d83c12c…`, p2 `5f72fc1a…`,
p3 `de26c997…`, p4 `ecffc93a…`, p5 `b200fff2…`, p6 `cc00326f…`,
p7 `e5d8a111…`, p8 `44b92d29…`.

## Gates (all PASS, final build 2)

- `run.py`: TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE (`build2.log`)
- `head_check.py`: PASS, 0 defects (`headcheck.log`)
- `checks.py`: no such tool exists in `tools/` (the it-es KIT's `checks.py` line
  refers to nothing runnable; the runnable gates below are the complete set —
  freeze, p8, occlusion, spill, boxtitle, head check, D2, text layers)
- Freeze baseline: 8/8 OK (core hashes reproduced exactly; core untouched)
- Freeze diff: rc=0 — added CJK 35 (all U+3000 furniture separators), added Latin 347
  (Portuguese explanation layer); adjudicated: all added strings are Portuguese explanations,
  all removed strings are Italian explanations (`freeze-diff.log/json`)
- Registry three-way check: keys identical to core except ex. 150 (parenthetical
  translated, never printed as a key); types match rename map; notes changed in 112/150
  (translated set), 38 unchanged (grammar notes + arithmetic); counts match core exactly
- `p8.py` extract: 150/150; compare vs core: CLEAN — missing=[], extra_count=0,
  uncertain=[], keydiff=[] (`p8-compare.log`)
- Occlusion audit: 0 flags (selftest OK, all 6 planted classes fired; clean controls silent)
  (`occlusion.log`)
- Spill sweep: 0 SPILL (29 boxes, 72 candidates, 72 OBSERVE) (`spill.log`)
- Boxtitle check: 0 DEFECT, 0 OBSERVE, 0 marginal (24 titles, 209 body lines) (`boxtitle.log`)
- Text layers: print == web (plain + layout), slim == fat (plain + layout), all byte-identical
- P8 last key baseline (rendered print PDF): 1902.3 pt = **2536.40 SVG units**,
  inside the 2560 guide (margin 17.70 pt / 23.60 units). Last key: 37. indiscrezioni.
  (SVG measurement agrees exactly: 2536.40.)
- D2 cross-script junctions: 109 text elements with U+3000 separators measured;
  **minimum separator advance 17.00 SVG units** (at 17 pt footer text; U+3000 advances a full em);
  **0 swallowed junctions** — no ko D2 pattern needed (`d2-scan.log`).

## Translation scope

- Translated to Portuguese: exercise type names and instruction labels, bridges, glosses,
  ex notes (Italian key terms kept), band subtitles (Italian kept + Portuguese appended),
  box titles with appended Portuguese (except width-forced bare boxes, per W50 precedent),
  E TU? instruction tails, P7 error explanations, FRASI DELLA SETTIMANA glosses,
  P7 LA PAROLA second paragraph, LETTERE disclosure, RISPOSTE headers, P8 writing bridge,
  footer, top strip, kicker, `— Página {N} —`.
- Kept byte-identical to core: articles, headlines, stems, keys, captions + credits,
  bylines, P7 language-column paragraphs, P7 example letter, FRASI quotes, MODEL text,
  schedule/classifica tables, facts boxes, TO-FILL text.
- Kept Italian (W50 precedent): verb-form grammar notes.
- `svglib.py`: `_D5_READER = "latin"` (only diff vs core svglib).
- Build-2 deviation from the plain fan-out (see FIX-LOG.md §1): six P8 answer-key
  notes shortened so the keys flow fits (ex 2, 65, 80, 121, 130, 137, 139) — notes
  only, no key/fact changed. The P8 key-150 check is `== "Escrita"`, so key 150
  prints the core ✓ form (`150. ✓ Modelo no quadro H (87 palavras)`) instead of
  W50's long form. p8 compare still CLEAN.

## TO-FILL (stay boxed and unfilled — 8 markers, 5 items)

1. Sanremo 2027: 23 Big + Giovani winner (P3)
2. Serie A MD14 Monday 7 Dec games (P4)
3. Champions League MD6 8–9 Dec (P4)
4. Serie A MD15 results 11–14 Dec (P4)
5. Manovra commission votes 16 Dec (P6)

## Proofread

- Round 1 (self, 2026-12-08): `proofread-round1.md` — **FINAL — 0 issues.**
  Facts re-checked against fresh web sources (Dunesday dates, Sanremo 2027,
  X Factor winner); all 150 keys read; all 8 cards visually inspected; red-line
  and internal-label scans 0; all 35 Portuguese date strings checked against core
  facts (coordinator's P5 cascade-date check: the three zh-tw-fr dates do not
  occur in this edition — see FIX-LOG.md §2). No issue found; the build-1 P8
  overflow was caught by the mechanical gate before this round and is recorded
  in FIX-LOG.md.
