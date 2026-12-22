# La Lucerna — WEEKLY KIT — 2026-w53-it-pt

- Edition: `2026-w53-it-pt` — Italian target, Portuguese reader
- Volume: VOL.10 — Issue: 2026-12-28 – 2027-01-03
- Source core: `production/2026-w53/core-it/` (round-6 independent
  proofread FINAL, 0 findings). Core four SHA verified before build and
  re-verified unchanged at the end:
  text `b1adebf286e73c7941daf43cd43a25237f9f4505dafe6c67d6769141dba2ff9a` (50,453 B);
  print `854822534111efea99811dcf87cfaf24dbffeb030595db6f3b42a2dbf24486bc` (449,679 B);
  web `a8111222f5dac4db590551f308f1c39c2d9691c3a6e25d3927216ee009282ec7` (371,943 B);
  ABSTRACT `f1ca415808d47b46749ebb68d26fcada3d843e2e0fd42e718ad0897d6f7c656f` (314 B).
- Fan-out build: 2026-12-22, single build. Not published; awaiting
  independent proofread.
- Pages: 8 — Exercises: 150
- By page: P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38
- By level: A2 46 / B1 71 / B2 33
- By type (Portuguese): Completa a frase 62, Escolha múltipla 61,
  Associa as palavras 12, Forma frases 7, Verdadeiro ou falso 3,
  Encontra o erro 4, Escrita 1
- Model text (P8 H): 88 words (counted)
- P8 minimum answer font: 9.75 pt (same floor as core)
- Excerpt for insert (verbatim from published donor it-de frontmatter,
  exercises=150): "Giovedì 31 dicembre l'Italia festeggia il Capodanno
  in piazza. A Palermo la Rai trasmette in diretta «L'anno che
  verrà», con Marco Liorni."

## Files (final)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL10-it-pt.pdf` (print) | 459,970 | `a338529d12c42fdbca5ba34f508fec2e703a03be7e3cd6042a41b4384d94d55c` |
| `Lucerna-VOL10-it-pt.web.pdf` (web) | 382,274 | `d5883a0caaa6b6a5d6c7994df07233d6b42bee6be9f810ad1ef01de48ea81d50` |
| `2026-w53-it-pt.text.md` | 51,812 | `a819aa3429110c7e3811c0ee35d69d3a43686a6a562c43768987ced9ab529d03` |
| `ABSTRACT.txt` | 316 | `9881e9348a9f2fb8ab42b2dc15c1585ea20df8e5b6d9933b0ee12b7cfab4a1ed` |

Print PDF: fat 1,862,343 B → flate_to_jpeg q80 → 459,970 B.
Web PDF: fat 1,397,779 B → flate_to_jpeg q80 → 382,274 B, real text layer;
print/web pdftotext plain (53,016 B) + layout (112,611 B) byte-identical;
pre/post compression text byte-identical for both PDFs (plain + layout);
render mean-abs-diff at 72 dpi worst page print 0.000102, web 0.000267
(gate ≤0.0005). 7 image streams swapped in each PDF.

## Page SVGs (final)

| Page | SHA-256 (first 16) |
|---|---|
| p1-prima | `fc9529f3eed87363` |
| p2-vita | `130cfaa903a279c7` |
| p3-cultura | `a3512ef0688e78e1` |
| p4-sport | `fcd6083db8674a2a` |
| p5-giovani | `52c78676d4341071` |
| p6-approfondimento | `44e5418cae7859a0` |
| p7-lingua | `037cf02be714e86f` |
| p8-valutazione | `fdb3a154f7c0b5d5` |

Cards (`cards/*.png`, 1950×2700): p1 `28ab10ff…`, p2 `d166495d…`,
p3 `6836a586…`, p4 `288c5d77…`, p5 `d89498e0…`, p6 `06035e1a…`,
p7 `4c21cd71…`, p8 `b119c762…`. All 8 visually inspected, no
overflow/overlap/footer intrusion.

## Build / repro commands

    cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-it-pt
    /home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
    # render under tools/render.lock.d + memory gate (available >= 500 MB;
    # claimed after 16 tries at 5 s polling, available 2765 MB)
    /home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
    /home/hatch/workspace/weekly-git/tools/venv/bin/python \
      /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 \
      Lucerna-VOL10-it-pt.pdf <out>   # and likewise the web PDF
    /home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
    # translation map: scratch-fanout-it-pt/{make_map.py,map.json,apply_map.py}

## Gates (all PASS; logs in scratch-fanout-it-pt/)

- `run.py`: TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE, 0 NOSPACE (`build1.log`)
- `head_check.py`: PASS, 0 defects
- Freeze baseline: 8/8 OK (core hashes reproduced exactly; core untouched)
- Freeze diff: rc=0 — added CJK 36 (all U+3000 furniture separators),
  added Latin 420; adjudicated: all removed strings are Italian
  explanations/furniture, all added strings are Portuguese explanations
- Registry vs core: keys identical except ex. 150 (parenthetical
  translated, never printed as a key); levels/pages identical;
  notes changed in 132/150, 18 unchanged (verb-form grammar notes)
- `p8.py` compare vs core: CLEAN — missing=[], extra_count=0,
  uncertain=[], keydiff=[] (150/150 noted both sides)
- Occlusion audit: 0 flags (selftest OK, all 6 planted classes fired)
- Spill sweep: 0 SPILL (29 boxes, 99 candidates, 99 OBSERVE)
- Boxtitle check: 0 DEFECT, 0 OBSERVE, 0 marginal (24 titles, 201 body lines)
- Text layers: print == web (plain + layout), slim == fat (plain +
  layout), byte-identical; render diff ≤0.0005 (above)
- `.text.md` internal-semantics grep (standalone serif/sans lines,
  colour codes, font names, SOP/proofread/lint/scratch): 0
- P8 last answer baseline (rendered print PDF): 1910.68 pt =
  **2547.58 SVG units**, inside the 2560 guide (margin 12.42 units).
  Min answer font 9.75 pt. Both PDFs 8 pages, 1462.5×2025 pt.
  pdffonts web: embedded subset Newsreader/UnifrakturMaguntia/Noto CJK.
- Dates/weekdays verified `date -d` Europe/Rome: 28 Mon, 31 Thu Dec
  2026; 1 Fri, 2 Sat, 3 Sun, 5 Tue, 6 Wed Jan 2027 — all Portuguese
  date strings match.

## Translation scope

- Translated to Portuguese (European, per W52 it-pt): exercise type
  names and instruction labels, bridges, glosses (Nota), answer notes
  (Italian key terms kept), band titles/subtitles (Italian kept +
  Portuguese appended), box-title suffixes, E TU? instruction tails,
  P7 error explanations, FRASI DELLA SETTIMANA glosses + Página refs,
  P7 LA PAROLA second paragraph, LETTERE disclosure, captions +
  credits, IN BREVE briefs, RISPOSTE headers + — PÁGINA N —
  separators, P8 writing bridge, footer, top strip, kicker/badge,
  `Página {N} de 8`, match-set definitions.
- Kept byte-identical to core: articles, headlines, stems, keys,
  bylines, P7 language-column paragraphs, P7 example letter, FRASI
  quotes, MODEL text, schedule/classifica tables, facts boxes,
  TO-FILL text (11 markers, same order as core).
- Kept Italian (W52 precedent): verb-form grammar notes.
- `svglib.py`: `_D5_READER = "latin"` (only diff vs core svglib).
- ABSTRACT.txt: Portuguese, single line, no ASCII double quote,
  W52 it-pt frame with W53 themes.

## TO-FILL (stay boxed and unfilled — 11 markers, 8 items, = core §7)

1. Rai «L'anno che verrà» full cast/scaletta, piazza crowds, TV
   ratings — P1 (after 31 Dec night)
2. Cinema weekend box-office ranking — P3 + P5 (after 4 Jan)
3. Bormio downhill + super-G results incl. Italian placings — P4
   (after 28/29 Dec)
4. Volleyball Coppa Italia four semifinalists + 2–3 Jan SuperLega
   scores — P4 (after 30 Dec / 3 Jan)
5. Serie A MD17 ten scores + standings — P4 (after 3 Jan night)
6. Tuffo nel Tevere confirmation, jumpers, time — P4 (1 Jan)
7. Manovra Camera/Senate vote outcomes + Gazzetta Ufficiale date —
   P6 (by 31 Dec)
8. President's year-end message time/words — P6 (31 Dec evening)

## Proofread

- Round 1 (self, 2026-12-22): `proofread-round1.md` — self-check
  only, not FINAL; independent proofread still required.
- Round 2 (independent, 2026-12-22): NOT FINAL, 1 finding (P7 B1 Nota
  dropped trigger «è bello che»). Fixed + whole edition re-rendered +
  all gates rerun 2026-12-22: see `fix-round2.md` (new four SHA in
  Files table above). Fresh independent round still required.
