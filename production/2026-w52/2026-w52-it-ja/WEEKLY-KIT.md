# La Lucerna — WEEKLY KIT — 2026-w52-it-ja

- Edition: `2026-w52-it-ja` — Italian target, Japanese reader
- Volume: VOL.9 — Issue: 2026-12-21 – 2026-12-27
- Source core: `production/2026-w52/core-it/` (round-3 independent proofread
  FINAL, 0 issues). Core four SHA verified before build:
  text `ea4a36942ae634ad2b442d0d15a8a26e2c95fb589307e03daf3531b82a97332b` (47,151 B);
  print `83c8c4cae54be971976a5b1046be33df8517908ad6e1e517acbc2e14ff1440c4` (428,296 B);
  web `59f8a14f653346fd7db5ae845ee3247192fb099557a2f8818fde989a9be2d32f` (358,207 B);
  ABSTRACT `1e8f85c09390575be82e24333fce366715d6af0dec6cf3f1f0833a2de79aed07` (263 B).
- Fan-out build: 2026-12-14, build 2 (build 1 + P7 LETTERE DEI LETTORI title
  revert after boxtitle DEFECT, see SYNC-LOG.md); build 3 = D-1 fix after
  round-2 independent proofread NOT FINAL (CJK kern measurement, see
  FIX-LOG.md). Not published; awaiting a fresh full independent
  proofread. Self-proofread is round 1 only, not FINAL.
- Pages: 8 — Exercises: 150
- By page: P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38
- By level: A2 46 / B1 71 / B2 33
- By type (Japanese, W51 it-ja labels): 文を完成させなさい 62, 選択問題 61,
  語彙の組み合わせ 12, 文を作りなさい 7, 正誤問題 3, 誤りを見つけなさい 4, 作文 1;
  instr labels 穴埋め / 単語と意味を合わせなさい / 文を作りなさい / 正誤判定 /
  直しなさい / 作文.
- Model text (P8 H): 95 words (counted)
- P8 minimum answer font: 9.75 pt (same floor as core)

## Files (final)

| File | Bytes | SHA-256 |
|---|---|---|
| `La-Lucerna-VOL9-it-ja.pdf` (print) | 669,248 | `9c9abf3d24a6651eac8ee18188320eea3957733f41c64505511c85ffa216f5d8` |
| `La-Lucerna-VOL9-it-ja.web.pdf` (web) | 809,533 | `fb83f42c7b47d1fa6747052e8d1f420f12f92325f420c50744e71b4e9e9916bb` |
| `2026-w52-it-ja.text.md` | 50,837 | `74488a60cad191aee749b6535a2e8370d3e4ebd85d9e0eb981026c4c05d86d80` |
| `ABSTRACT.txt` | 399 | `b8a80ea15ff737f4629d0ea3fd7f2a6d3b3f498a428159f009b3b862ccd80396` |

Print PDF: fat 5,037,576 B → flate_to_jpeg q80 4,086,951 B → font_dedup
(4 CJKjp families merged) 669,248 B (< 1 MB).
Web PDF: fat 1,512,198 B → flate_to_jpeg q80 → 809,533 B, real text layer;
print/web pdftotext plain + layout byte-identical; pre/post compression
layout text byte-identical for both PDFs. Render mean-abs-diff worst page:
print fat vs slim 0.000044, web fat vs q80 0.000311 (gate ≤0.0005; q80 used,
no q85 needed).

## Page SVGs (final, build 3)

| Page | SHA-256 (first 16) |
|---|---|
| p1-prima | `f76cf9f4e80a5988` |
| p2-vita | `e25642699dffe892` |
| p3-cultura | `f41ab5e86842f939` |
| p4-sport | `dc6ff197d6bde9b7` |
| p5-giovani | `5173bdc4e65aba37` |
| p6-approfondimento | `0d538ffb8a24b396` |
| p7-lingua | `be2f8301450f9bef` |
| p8-valutazione | `338cf66f142c44ab` |

Cards (`cards/*.png`, 1950×2700): p1 `1b166e9f…`, p2 `f04ff45b…`,
p3 `5078f26f…`, p4 `0430e68c…`, p5 `f93b47cf…`, p6 `ba863bd8…`,
p7 `4c94c866…`, p8 `25eb06d1…`. P1 IN BREVE crop inspected at 3x
(build 3); other pages' text sequence unchanged from build 2.

## Build / repro commands

    cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-it-ja
    /home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
    # render under tools/render.lock.d + memory gate (available >= 500 MB;
    # build 3 claimed 2026-12-14T15:25:30Z, available 1569 MB,
    # released 15:27:52Z)
    /home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
    /home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
    /home/hatch/workspace/weekly-git/tools/venv/bin/python \
      /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 \
      La-Lucerna-VOL9-it-ja.pdf <out>   # and likewise the web PDF
    /home/hatch/workspace/weekly-git/tools/venv/bin/python \
      /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> <out>
    # translation map: scratch-fanout-it-ja/{make_map.py,map.json,apply_map.py}

## Gates (all PASS, final build 3; logs in scratch-fanout-it-ja/ +
scratch-fix-it-ja-d1/)

- `run.py`: TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE, 0 NOSPACE (`build-fix.log`);
  P8-keys flow ends 2516/2552
- `head_check.py`: PASS, 0 defects
- Freeze baseline: 8/8 OK (core hashes reproduced exactly; core untouched)
- Freeze diff: rc=0 — added CJK 4,059 chars (the Japanese explanation layer;
  --strict-cjk applies to zh/ja-target editions, not it×ja), added Latin 233
  strings; adjudicated: all added strings are Japanese explanations/furniture
  fragments, all removed strings are Italian explanations
- Registry vs core (via it-pt registry, keys = core except ex.150 parenthetical):
  keydiff=[150] only (translated parenthetical, never printed as a key);
  levels/pages identical; notes changed in 126/150, 24 unchanged
  (verb-form grammar notes + arithmetic, W51 precedent)
- `p8.py` compare vs core: CLEAN — missing=[], extra_count=0, uncertain=[],
  keydiff=[] (150/150 noted both sides)
- Occlusion audit: 0 flags (selftest OK, all 6 planted classes fired)
- Spill sweep: 0 SPILL (29 boxes, 99 candidates, 99 OBSERVE)
- Boxtitle check: 0 DEFECT, 0 OBSERVE, 0 marginal (25 titles, 242 body lines)
- Kinsoku scan (scratch kinsoku_scan.py, visual lines): 0 flags
- Text layers: print == web (plain + layout), slim == fat (layout), byte-identical
- Fonts: SVG families Newsreader + Noto Sans/Serif CJK JP + UnifrakturMaguntia
  only; pdffonts print/web: CJKjp subsets only, 0 CJKsc. Japanese layer on the
  JP TTC face (_jp_index), never the Simplified default. _D5_READER="cjk".
- D2 junctions, origin-advance scan incl. negative gaps (build 3,
  scratch-fix-it-ja-d1/junction_scan.py): 268 CJK->Latin junctions,
  min advance 1.000 em, 0 below 0.95 em; P1 `（`->`4` = 15.00 pt
  (pre-fix 10.50 pt = 0.70 em, ink overlap — D-1, see FIX-LOG.md).
  (Old approx scan: 234 spaced junctions, min ink gap 1.082 pt; it
  cannot see negative-gap junctions.)
- P8 last answer baseline (rendered print PDF): 1910.68 pt =
  **2547.58 SVG units**, inside the 2560 guide (margin 12.42 units).
  Min answer font 9.75 pt. Both PDFs 8 pages, 1462.5×2025 pt.
- Dates/weekdays verified `date -d` Europe/Rome: 21 Mon … 27 Sun Dec 2026;
  31 Thu Dec; 2 Sat, 6 Wed Jan 2027; 16 Tue – 20 Sat Feb 2027 — all Japanese
  date strings match.

## Translation scope

- Translated to Japanese (native rewrite, W51 it-ja furniture): footer
  `La Lucerna　イタリア語週刊 VOL.9　本文はイタリア語　解説は日本語`,
  page `{n} ページ（全{total} ページ）`, gloss prefix `解説 — `, kicker
  `イタリア語週刊　VOL.9　SUPERCOPPA　NATALE　CINEMA`, top line, exercise type
  names + instr labels, bridges, glosses, ex notes (Italian key terms kept),
  band titles/subtitles (Italian kept + Japanese appended), box titles with
  appended Japanese (LA NOTIZIA　ニュース, ADESSO TU　今度はあなた,
  IN BREVE　要点, QUIZ LAMPO　クイズ, E TU?　あなたは？,
  ESERCIZI　Nページの練習, ERRORI TIPICI　よくある間違い,
  LA PAROLA　今週のことば, FRASI DELLA SETTIMANA　今週の文…,
  LA PROSSIMA SETTIMANA　来週), E TU? instruction tails, P7 error
  explanations, FRASI glosses + Nページ refs, LETTERE disclosure,
  captions + credits, RISPOSTE header + — N ページ — separators,
  P8 writing bridge, モデル文： prefix.
- Kept byte-identical to core: articles, headlines, stems, keys, bylines,
  P7 language-column paragraphs, P7 example letter, FRASI quotes, MODEL text,
  schedule/classifica tables, facts boxes, TO-FILL text (11 markers).
- Kept Italian (W51 precedent): verb-form grammar notes (e.g.
  `spendere: noi → spendiamo`), LETTERE DEI LETTORI box title (Japanese
  append overflowed the box by 21.5 px; W51 also kept it Italian).
- `svglib.py`: JP face (_jp_index + Noto Serif/Sans CJK JP families) and the
  W51 FIX3 kinsoku wrap (_NO_START/_NO_END pull-down) ported verbatim;
  _D5_READER stays "cjk". Only diffs vs core svglib.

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
  not FINAL.
- Round 2 (independent, 2026-12-14): `proofread-round2-independent.md`
  — NOT FINAL, 1 defect (D-1 P1 `（4` ink overlap). Fixed in build 3
  (see FIX-LOG.md); a fresh full independent round is required.
