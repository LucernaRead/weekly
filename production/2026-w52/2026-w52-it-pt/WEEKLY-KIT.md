# La Lucerna — WEEKLY KIT — 2026-w52-it-pt

- Edition: `2026-w52-it-pt` — Italian target, Portuguese reader
- Volume: VOL.9 — Issue: 2026-12-21 – 2026-12-27
- Source core: `production/2026-w52/core-it/` (round-3 independent proofread
  FINAL, 0 issues). Core four SHA verified before build:
  text `ea4a36942ae634ad2b442d0d15a8a26e2c95fb589307e03daf3531b82a97332b` (47,151 B);
  print `83c8c4cae54be971976a5b1046be33df8517908ad6e1e517acbc2e14ff1440c4` (428,296 B);
  web `59f8a14f653346fd7db5ae845ee3247192fb099557a2f8818fde989a9be2d32f` (358,207 B);
  ABSTRACT `1e8f85c09390575be82e24333fce366715d6af0dec6cf3f1f0833a2de79aed07` (263 B).
- Fan-out build: 2026-12-14, build 2 (build 1 + P8 separator PAGINA→PÁGINA fix,
  see SYNC-LOG.md). Not published; awaiting independent proofread.
- Pages: 8 — Exercises: 150
- By page: P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38
- By level: A2 46 / B1 71 / B2 33
- By type (Portuguese): Completa a frase 62, Escolha múltipla 61,
  Associa as palavras 12, Forma frases 7, Verdadeiro ou falso 3,
  Encontra o erro 4, Escrita 1
- Model text (P8 H): 95 words (counted)
- P8 minimum answer font: 9.75 pt (same floor as core)

## Files (final)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL9-it-pt.pdf` (print) | 437,727 | `a6ea696b0d33ffb96dbb71f32ee2e99a11a3f4d09d8cea4c8a3935ed4eee6e35` |
| `Lucerna-VOL9-it-pt.web.pdf` (web) | 367,702 | `78648635c7f8bf939b3b2a92667abce2fb536307b2a34ed9b5db5f4594276b02` |
| `2026-w52-it-pt.text.md` | 48,524 | `254557dd8c4dacd1f2211943debdee4ae407e7ab8aab34e260cef6571f1da3ee` |
| `ABSTRACT.txt` | 267 | `404566a1202a85e8a5d4703cda37279694c9595682ade1b21756abcbc00d8502` |

Print PDF: fat 1,388,301 B → flate_to_jpeg q80 → 437,727 B.
Web PDF: fat 1,070,367 B → flate_to_jpeg q80 → 367,702 B, real text layer;
print/web pdftotext plain (49,652 B) + layout (106,472 B) byte-identical;
pre/post compression layout text byte-identical for both PDFs.

## Page SVGs (final, build 2)

| Page | SHA-256 (first 16) |
|---|---|
| p1-prima | `c1f9540930bac427` |
| p2-vita | `61e334c84399df6c` |
| p3-cultura | `96a4474e7e5decc6` |
| p4-sport | `2fb00ea2a87e7d78` |
| p5-giovani | `859d21a49f0ae502` |
| p6-approfondimento | `2f9709d962506048` |
| p7-lingua | `e43e1d65f86a1e22` |
| p8-valutazione | `5e1f05269588bca2` |

Cards (`cards/*.png`, 1950×2700): p1 `50393d03…`, p2 `40ba2578…`,
p3 `6d63d24e…`, p4 `eabdf183…`, p5 `63d63ce9…`, p6 `90009ceb…`,
p7 `34f1690a…`, p8 `1414d951…`.

## Build / repro commands

    cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-it-pt
    /home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
    # render under tools/render.lock.d + memory gate (available >= 500 MB;
    # measured 2636 MB build 1, 1943 MB build 2)
    /home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
    /home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
    /home/hatch/workspace/weekly-git/tools/venv/bin/python \
      /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 \
      Lucerna-VOL9-it-pt.pdf <out>   # and likewise the web PDF
    # translation map: scratch-fanout-it-pt/{make_map.py,map.json,apply_map.py}

## Gates (all PASS, final build 2; logs in scratch-fanout-it-pt/)

- `run.py`: TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE, 0 NOSPACE (`build2.log`)
- `head_check.py`: PASS, 0 defects
- Freeze baseline: 8/8 OK (core hashes reproduced exactly; core untouched)
- Freeze diff: rc=0 — added CJK 36 (all U+3000 furniture separators),
  added Latin 414; adjudicated: all added strings are Portuguese explanations,
  all removed strings are Italian explanations
- Registry vs core: keys identical except ex. 150 (parenthetical translated,
  never printed as a key); levels/pages identical; notes changed in 126/150,
  24 unchanged (grammar notes + arithmetic)
- `p8.py` compare vs core: CLEAN — missing=[], extra_count=0, uncertain=[],
  keydiff=[] (150/150 noted both sides)
- Occlusion audit: 0 flags (selftest OK, all 6 planted classes fired)
- Spill sweep: 0 SPILL (29 boxes, 78 candidates, 78 OBSERVE)
- Boxtitle check: 0 DEFECT, 0 OBSERVE, 0 marginal (24 titles, 201 body lines)
- Text layers: print == web (plain + layout), slim == fat (layout), byte-identical
- P8 last answer baseline (rendered print PDF): 1910.68 pt =
  **2547.58 SVG units**, inside the 2560 guide (margin 12.42 units).
  Min answer font 9.75 pt. Both PDFs 8 pages, 1462.5×2025 pt.
- Dates/weekdays verified `date -d` Europe/Rome: 21 Mon … 27 Sun Dec 2026;
  31 Thu Dec; 2 Sat, 6 Wed Jan 2027 — all Portuguese date strings match.

## Translation scope

- Translated to Portuguese (European, per W51 it-pt): exercise type names and
  instruction labels, bridges, glosses, ex notes (Italian key terms kept),
  band subtitles (Italian kept + Portuguese appended), box titles with appended
  Portuguese, E TU? instruction tails, P7 error explanations, FRASI DELLA
  SETTIMANA glosses + Página refs, P7 LA PAROLA second paragraph, LETTERE
  disclosure, captions + credits, RISPOSTE headers + — PÁGINA N — separators,
  P8 writing bridge, footer, top strip, kicker, `Página {N} de 8`.
- Kept byte-identical to core: articles, headlines, stems, keys, bylines,
  P7 language-column paragraphs, P7 example letter, FRASI quotes, MODEL text,
  schedule/classifica tables, facts boxes, TO-FILL text (11 markers).
- Kept Italian (W51 precedent): verb-form grammar notes.
- `svglib.py`: `_D5_READER = "latin"` (only diff vs core svglib).

## TO-FILL (stay boxed and unfilled — 11 markers, 7 items)

1. Supercoppa result/scorers/winner — P1 (after 22 Dec)
2. Dunesday bilancio — P1 + P3 (after 16 Dec opening)
3. Serie A MD15 Monday results + standings — P4 (after 14 Dec)
4. Serie A MD16 results 18–20 Dec — P4 (after 20 Dec)
5. Alta Badia (21 Dec) and 3Tre (23 Dec) slalom results — P4
6. Manovra committee + Camera vote outcomes; Senate schedule — P6
7. Ballando con le Stelle winner (final 19 Dec) — P5

## Proofread

- Round 1 (self, 2026-12-14): `proofread-round1.md` — self-check only,
  not FINAL; independent proofread still required.
