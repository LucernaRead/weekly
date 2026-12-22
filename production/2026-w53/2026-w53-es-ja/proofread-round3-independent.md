FINAL

# Proofread round 3 — independent (2026-w53-es-ja, VOL.10)

Independent full proofread (fresh, sceptical, whole round re-done after the
round-2 fixes). No files changed except this report; not inserted, not
published. Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-reproof-es-ja/`
(gate logs, registry TSVs, analysis/seam scripts and logs, `qc/` crops with
non-f prefixes; `dump_reg.py` run only in scratch copies, since removed).

## Problems

None. Zero problems in this full round.

## Round-2 fixes verified in the rendered edition (P8 card + enlarged crops)

- Note 148: `148. A — ¿dónde está la Puerta del Sol? 太陽の門はどこですか`
  (`qc/qc-note148.png`) — names Puerta del Sol, matching stem 148
  («—¿Dónde está la ___ del Sol?», key A. Puerta).
- Note 43: `主語が先、曜日は文末`; note 133: `曜日が先、動詞は2番目`;
  note 135: `曜日が先` (`qc/qc-note43-45.png`, `qc/qc-note133-135.png`).
- Correct clock-time uses not over-corrected: note 45 `serは時刻を表す`
  («a medianoche») and note 80 `各チェーンの2027年の時刻は未発表、慣例は
  発表ではない` (rebajas announcement times) both still read 「時刻」.

## Four SHA-256 (recomputed, match dispatch/KIT exactly)

- text `2026-w53-es-ja.text.md` 55,687 B
  `47b8f6f7848020e304ea9641bf7d828421f27d1f78e9881075099d938dacaaca`
- print `La-Lucerna-VOL10-es-ja.pdf` 810,390 B
  `85c78968bb66f982b6cae3182fa27b4dd6c648b7410091e109b5298c21fe7611`
- web `La-Lucerna-VOL10-es-ja-web.pdf` 840,571 B
  `90397a1d0783162632e24d2f2f8b0378dc82a2bad0bcb9ad12e4d9adee832006`
- ABSTRACT `ABSTRACT.txt` 353 B
  `24879eec71021efa98db16b6a403a6fc828e8c86f2f37fa68c1853a6c93d6e41`

## Scope verified

- All visible text read page by page (text.md in full, 2,622 lines, + all
  8 cards viewed in full at 1950×2700 + P8 all-notes crops
  `qc/qc-p8-notes-left.png` / `qc/qc-p8-notes-right.png` + enlarged crops
  of notes 43/45, 133/135, 148). Japanese explanation layer natural and
  consistent (instructions 〜なさい, reader prompts です・ます), no
  Spanish/Chinese explanation residue (Spanish strings are target text,
  quoted terms, or the formula notes below; non-euc_jp kanji: none).
  Images/captions/credits match (Paret 1773 dominio público, Puerta Santa
  CC0, redacción illustration labelled not a photograph, medieval
  manuscript dominio público, swan pen dominio público). Reader-facing
  pages carry no internal-structure semantics (SOP/proofread/lint/scratch/
  cover/freeze/occlusion/serif/sans: 0 hits in text.md; standalone
  serif/sans lines 0; TO-FILL markers are the sanctioned placeholders).
- Furniture vs W52 es-ja: `bslib4.py` diff is only the footer VOL.9 →
  VOL.10; masthead pairing 「スペイン語の本文・日本語の解説」, footer
  「本文はスペイン語　解説は日本語」+「{n} ページ（全8 ページ）」, gloss
  prefix 「解説 — 」, exercise type/instruction label set, and writing form
  「作文問題（正解は一つではない）。モデル文は下記。」 (P8 H, confirmed on
  card) all verbatim from W52. VOL.9 remnants in text/SVG: 0; VOL.10
  throughout (VOL.11 only as next-issue preview).
- Spanish freeze: source diff core-es → edition, every added line in
  content12/34/56/7/8 + bslib4 contains CJK (explanation layer only;
  sole non-CJK added line is a closing `])`). `freeze.py baseline` core:
  8/8 SVG byte-identical, core integrity unchanged. `freeze.py diff`:
  added CJK 3,181 chars (Japanese layer), added Latin 158 strings (run
  fragments/digits/reflow at CJK boundaries, consistent with the
  source-level diff). Scratch-copy rebuild (`dump_reg.py`) reproduces all
  8 shipped edition SVGs byte-identically, TOTAL 150, MODELO 83 words,
  no FLOW OVERFLOW / HEAD TOO WIDE.
- Registry (own dump, both editions): 150/150, sequence continuous,
  page/level diffs none (P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12,
  P8 38; A2 43 / B1 79 / B2 28), key diffs exactly 137/138/150
  (reader-language: 137 «鐘1回にブドウ1粒。», 138 «木曜日に聖なる扉が
  開きます。», 150 «（自由作文、モデル文は下記）»). All 150 keys and notes
  rechecked against stems/body/charts incl. 1,286×14=18,004;
  65/1,221=5.32%→5.3%; 1.29/0.045=28.67 €/kg; 40,000+2,000=hasta 42,000;
  elite women 19:55 / rest 19:56.
- `p8.py compare`: CLEAN, core 150 noted / edition 150 noted, missing=[],
  extra=0, keydiff=[137,138] (the two ES→JA translation keys).
- 9 P8 notes identical to core — adjudicated acceptable, all pure
  verb-form formulas with no explanation prose: 60 cerrarse → se ha
  cerrado; 61 volver → han vuelto; 62 preparar → ha preparado;
  63 elegir → ha elegido; 64 presentar → ha presentado;
  75 esperar → esperando; 76 ver → viendo; 77 escribir → escribiendo;
  78 reír → riendo.
- 25 P8 notes without kana — adjudicated acceptable as term=kanji-gloss
  or formula, each verified: 26 monigote=紙人形 d; 35 peregrino = 巡礼者;
  38 Obradoiro広場; 55 jornada=節 a; 60–64, 75–78 (formulas above);
  71 propósito = 抱負; 85 年額18,004（1,286×14）; 97/139 salario mínimo
  = 最低賃金; 98 pensión = 年金; 99 jubilación = 退職; 100 convalidación
  = 追認; 109 cuando + 接続法suenen; 110 cuando + 接続法vuelva;
  111 es probable que + 接続法toque; 143 propósito=抱負 d;
  144 rebaja=割引 a. (Trailing option letters in matching notes
  25–28/52–55/141–144 are the core/W52 format, consistent throughout.)
- CJK: pdffonts print and web show Newsreader + UnifrakturMaguntia +
  Noto Serif/Sans CJK **JP only** (NotoSansCJKjp/NotoSerifCJKjp;
  web Lucerna…CJKJP), no SC/TC/KR faces; svglib resolves JP TTC faces;
  JP glyph forms on cards (解説/聖/扉/週刊 etc.), no wrong-form kanji in
  full-card reading; kinsoku run-start scan: 9 hits, all mid-line run
  boundaries (x not at column left: P4 1280.7, P5 775.9,
  P7 481.1/221.1/370.9/1685.3/1804.2, P8 704.3/1181.4), no line-start
  violations on cards.
- Seams CJK↔Latin/digit, whole book, both directions: SVG run geometry
  scanned with the edition's own svglib measurement (LAT→CJK 445+136
  with source space, CJK→LAT 250+63 with source space). No overlaps
  (no gap < −1 px); source-space joins render as the tight quarter-space
  of shipped W52 es-ja (e.g. note 148 Latin run ends, 「太陽」 starts at
  x=1684.9, gap ≈0 after the trailing-space advance; enlarged crop shows
  a small but real gap); no-space joins (Nocheviejaは, 接続法suenen,
  最低賃金は1,286ユーロ) are zero-gap by Japanese typesetting convention
  and consistent throughout. Flagged large gaps are intentional layout
  (exercise number → instruction label, TOC level column). No glued words
  that change reading, no excess spaces.
- TO-FILL: 11 markers in text/SVG/print/web, 5 groups, same order and
  same text as core (whitespace-normalised comparison equal), nothing
  pre-written, no answer depends on a TO-FILL value.
- Insert seed: exercises=150 (registry count); excerpt «El jueves 31 de
  diciembre, España come doce uvas a medianoche. Una uva por cada
  campanada, un deseo por cada mes.» verbatim in core and edition P1
  (whitespace-normalised match).
- Gates re-run by proofreader: occlusion_audit selftest OK, 0 flags,
  NEW vs core 0; boxtitle_check 49 titles / 453 body lines, 0 DEFECT;
  spill_sweep 38 boxes, 0 SPILL (168 OBSERVE, same-flow test);
  style_check badges 141 (A2 40 / B1 76 / B2 25 printed badges),
  mismatches none, P8 min font 10.12 pt; pdf_edge_scan 8 pages,
  0 TOUCH / 0 NEAR; pdftotext print vs web byte-identical (56,338 B
  each), TO-FILL 11 in each; both PDFs 8 pages, 1462.5×2025 pt.
- Dates/weekdays rechecked with `date -d` Europe/Madrid: 2026-12-23 Wed,
  12-26 Sat, 12-28 Mon, 12-30 Wed, 12-31 Thu, 2027-01-01 Fri, 01-02 Sat,
  01-03 Sun, 01-04 Mon, 01-05 Tue, 01-06 Wed, 01-07 Thu, 01-14 Thu,
  2027-07-25 Sun, 2027-12-31 Fri — all match printed weekdays
  (incl. ABSTRACT 12月31日（木）).
- ABSTRACT: single line, no ASCII double quotes, frame
  「今週の話題を素材にした150問の練習」; facts checked item by item
  (VOL.10, 12/31 Thu grapes + Puerta Santa opening, Inocentes, year-end
  run + two derbis, 1/1 minimum wage/pension figures, ES text/JA
  explanation, A2–B2, 150 exercises with answers) — all true to the issue.
- Gloss headwords: 29 checked headwords (campanada…convalidar, incl.
  Año Santo, Puerta Santa, cuesta de enero, salario mínimo) all occur in
  core Spanish text.
