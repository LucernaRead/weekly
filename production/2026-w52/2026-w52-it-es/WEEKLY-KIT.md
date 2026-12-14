# La Lucerna — WEEKLY KIT — 2026-w52-it-es

- Edition: `2026-w52-it-es` — Italian target, Spanish reader
- Volume: VOL.9 — Issue: 2026-12-21 – 2026-12-27
- Source core: `production/2026-w52/core-it/` (round-3 independent proofread FINAL, 0 issues)
- Core four SHA-256 verified before building (all match dispatch):
  text `ea4a36942ae634ad2b442d0d15a8a26e2c95fb589307e03daf3531b82a97332b` (47,151 B);
  print `83c8c4cae54be971976a5b1046be33df8517908ad6e1e517acbc2e14ff1440c4` (428,296 B);
  web `59f8a14f653346fd7db5ae845ee3247192fb099557a2f8818fde989a9be2d32f` (358,207 B);
  ABSTRACT `1e8f85c09390575be82e24333fce366715d6af0dec6cf3f1f0833a2de79aed07` (263 B)
- Fan-out build: 2026-12-14, build 1; fix build 2 same day
  (proofread round 2, 4 Spanish-layer findings — see FIX-LOG.md)
- Pages: 8 — Exercises: 150
- By page: P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38
- By level: A2 46 / B1 71 / B2 33
- By type (Spanish): Completa la frase 62, Opción múltiple 61,
  Relaciona las palabras 12, Forma frases 7, Verdadero o falso 3,
  Encuentra el error 4, Escritura 1
- Model text (P8 H): 95 words (counted)
- P8 minimum answer font: 9.75 pt (same floor as core)

## Files (final)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL9-it-es.pdf` (print) | 435,599 | `4acddaa76b5fe34e55a917b272a372953a237878c1133d45f470d4f800a215fa` |
| `Lucerna-VOL9-it-es.web.pdf` (web) | 365,566 | `467fb8a30e608debf38a194ba958898a9d90af5d67933d4faba42a2be24eab49` |
| `2026-w52-it-es.text.md` | 48,891 | `d287a841ecafa8167a5453b2c3ab7b5bdc1c7b7fb2e8431bcb01e20778b0d655` |
| `ABSTRACT.txt` | 282 | `25bd5d089d1578df46db1d6b3ff713717d62404aae17eb6586ea7a422891084c` |

Print PDF: fat 1,386,225 B → flate_to_jpeg q80 → 435,599 B (31.4%).
Web PDF: fat 1,068,231 B → flate_to_jpeg q80 → 365,566 B (34.2%).
Web PDF carries a real text layer; print/web pdftotext plain (50,032 B)
+ layout (105,423 B) byte-identical; slim vs fat print and web plain
byte-identical. Render mean-abs-diff fat vs slim (72 dpi): print worst
page 0.000017, web worst page 0.000311 (gate ≤ 0.0005).
Both PDFs 8 pages, 1462.5 × 2025 pt. pdffonts (web): Newsreader +
UnifrakturMaguntia + Noto Sans/Serif CJK SC (U+3000 separators only),
all embedded/subset/unicode.

## Build / repro commands

    cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-it-es
    /home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
    /home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
    # render under tools/render.lock.d + memory gate (available >= 500 MB;
    # this build: 1580 MB at acquire after lock wait)
    /home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
    /home/hatch/workspace/weekly-git/tools/venv/bin/python \
      /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-fat.pdf>
    /home/hatch/workspace/weekly-git/tools/venv/bin/python \
      /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 \
      <fat.pdf> <slim.pdf>   # both print and web

Translation applied via scratch `map.json` + `apply_map.py`
(two-phase: counts verified before any write; quoted-literal
replacements only, so core paragraphs were never touched).

## Page SVGs (final, fix build 2; only p8 changed vs build 1)

| Page | SHA-256 (first 16) |
|---|---|
| p1-prima | `3f73451a8acef09f` |
| p2-vita | `d4a0b89e5c39f56e` |
| p3-cultura | `50881f8205ae4987` |
| p4-sport | `d1119c3ecc4eadf3` |
| p5-giovani | `24a875093599442b` |
| p6-approfondimento | `f66e404a2bc00819` |
| p7-lingua | `93359a536ef1726b` |
| p8-valutazione | `8d29735b95594d4a` |

Cards (`cards/*.png`, 1950×2700): p1 `968d1cbc…`, p2 `c8f04b4b…`,
p3 `3e924613…`, p4 `c8aa7de0…`, p5 `6dcfd070…`, p6 `e536d753…`,
p7 `cf62a54d…`, p8 `2c8d879d…` (only p8 changed). All 8 visually
inspected, clean (build 1 and fix build 2).

## Gates (all PASS, fix build 2; logs in scratch-fix-it-es-r2/,
build-1 logs in scratch-fanout-it-es/)

- `run.py`: TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE, 0 NOSPACE (`run2.log`)
- `head_check.py`: PASS, 0 defects (`headcheck2.log`)
- Freeze baseline: 8/8 OK (core hashes reproduced exactly; core untouched)
- Freeze diff: rc=0 — added CJK 44 (all U+3000 furniture separators),
  added Latin 377 (Spanish explanation layer; 378 in build 1, answer
  41 note now core-identical); adjudicated: every removed string is
  an Italian explanation/furniture string, no core
  article/headline/stem/key string removed (`freeze-diff2.log/json`)
- Registry three-way check vs core: keys identical except ex. 150
  (parenthetical translated, never printed as a key); types match
  rename map exactly; notes changed in 125/150, 25 unchanged
  (verb-form grammar notes + arithmetic, W51 precedent; + answer 41,
  core-identical after fix);
  level/page counts match core exactly
- `p8.py` compare vs core: CLEAN — missing=[], extra_count=0,
  uncertain=[], keydiff=[] (150/150 noted both sides)
- Occlusion audit: 0 flags (selftest OK, all 6 planted classes fired;
  clean controls silent) (`occlusion2.log`)
- Spill sweep: 0 SPILL (29 boxes, 77 candidates, 77 OBSERVE) (`spill2.log`)
- Boxtitle check: 0 DEFECT, 0 OBSERVE, 0 marginal (24 titles, 201 body lines)
- Text layers: print == web (plain + layout), slim == fat (plain +
  layout), all byte-identical
- P8 last key baseline (rendered print PDF): 1902.30 pt =
  **2536.40 SVG units**, inside the 2560 guide (margin 17.70 pt /
  23.60 units). Last key: 37. presenze.
- D2 cross-script junctions: 116 U+3000 separators; minimum font
  17 pt, minimum ink gap 17.00 SVG units (U+3000 advances a full em);
  0 zero-width gaps.
- Weekdays re-verified with `date -d` Europe/Rome: 21 Mon … 27 Sun
  Dec 2026; 28 Mon, 31 Thu Dec; 1 Fri, 2 Sat, 6 Wed, 7 Thu Jan 2027.

## Translation scope

- Translated to Spanish (native-written): exercise type names and
  instruction labels, bridges, ex notes (Italian key terms kept),
  band titles/subtitles (Italian kept + Spanish appended), IN BREVE
  briefs, quiz/exercise headers, E TU? instruction tails, P7 error
  explanations, FRASI DELLA SETTIMANA glosses, P7 LA PAROLA pointer
  line, LETTERE disclosure, RISPOSTE headers, P8 writing bridge,
  footer, top strip, kicker, `— PÁGINA {N} —`, ABSTRACT.
- Kept byte-identical to core: articles, headlines, stems, keys,
  captions + credits, bylines, gloss word lists, P7 language-column
  paragraphs, P7 example letter, FRASI quotes, MODEL text,
  schedule/classifica/chart tables, facts boxes, TO-FILL text.
- Kept Italian (W51 precedent): verb-form grammar notes
  (e.g. «scegliere: noi scegliamo…»), «Soggetto + verbo» notes,
  P6 congiuntivo trigger notes, arithmetic notes.
- `svglib.py`: `_D5_READER = "latin"`.
- Key 150 prints the core ✓ form
  (`150. ✓ Texto modelo en el recuadro H (95 palabras)`); p8 compare CLEAN.

## TO-FILL (stay boxed and unfilled — 11 markers, 7 items)

1. Supercoppa result/scorers/winner — P1 «CHI VINCE?» (after 22 Dec)
2. Dunesday bilancio (presenze/incassi) — P1 + P3 (after 16 Dec opening)
3. Serie A MD15 Monday results + standings — P4 main + classifica note
4. Serie A MD16 results 18–20 Dec — P4
5. Alta Badia (21 Dec) and 3Tre (23 Dec) slalom results — P4
6. Manovra committee + Camera Aula vote outcomes; Senate schedule — P6
7. Ballando con le Stelle winner (final 19 Dec) — P5

## Proofread

- Round 1 (self, 2026-12-14): `proofread-round1.md` — 0 issues found
  in self-check; NOT a FINAL certification.
- Round 2 (independent, 2026-12-14): `proofread-round2-independent.md`
  — NOT FINAL, 4 findings (Spanish layer: «entro il» deadline ×4,
  answer 58 «el mejor partido», answer 41 «ha svelato a los»,
  answer 100 «entra el esercizio provvisorio»). All 4 fixed in fix
  build 2, all gates rerun green — see `FIX-LOG.md`. Awaiting a
  fresh full independent round (SOP §8.4); not FINAL.
