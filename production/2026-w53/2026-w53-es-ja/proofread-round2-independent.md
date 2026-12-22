NOT FINAL

# Proofread round 2 — independent (2026-w53-es-ja, VOL.10)

Independent full proofread (fresh, sceptical). No files changed except this
report; not inserted, not published. Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-proof-es-ja/`
(gate logs, registry TSVs, diffs, `qc/` crops; `run.py`/`dump_reg.py` run
only in scratch copies).

## Problems (4, in 2 classes)

### 1. P8 answer note 148 explains the wrong noun
- Location: P8 answers, no. 148 (stem P8 G: «—¿Dónde está la ___ del Sol?
  (A. Puerta · B. Liga)», key A).
- Printed: `148. A — ¿dónde está la plaza? 広場はどこですか`
- Should be: `¿dónde está la Puerta del Sol? 太陽の門はどこですか`
  (or equivalent naming Puerta del Sol).
- Evidence: the stem's blank is filled by «Puerta» («la Puerta del Sol»,
  P1 headline place); «plaza/広場» appears nowhere in the stem and teaches
  the wrong phrase. The core-es note carries the same «plaza» error, but
  the Japanese layer reproduces and translates it, so this edition's
  explanation is wrong regardless of the core.

### 2. 「時刻」 used for weekdays in notes 43, 133, 135
- Location: P8 answers, nos. 43, 133, 135.
- Printed: 43 `主語が先、時刻は文末` (answer «La Puerta Santa se abre el
  jueves.»); 133 `時刻が先、動詞は2番目` («El jueves se abre la Puerta
  Santa.»); 135 `時刻が先` («El sábado vuelve la Liga.»).
- Should be: 「曜日（日付）は文末」「曜日が先、動詞は2番目」「曜日が先」
  (or 「時間表現」).
- Evidence: 「時刻」 in Japanese is clock time; «el jueves»/«el sábado» are
  weekdays, not times. The edition itself uses 「時刻」 correctly for
  clock time in note 45 («serは時刻を表す», «a medianoche») and note 80
  (opening time), so 43/133/135 are mistranslations of the core's broader
  时间, not a house term.

No other problems found. Fixing the above requires a rebuild and a fresh
full proofread round; this round is therefore NOT FINAL.

## Four SHA-256 (recomputed, match builder/KIT exactly)
- text `2026-w53-es-ja.text.md` 55,672 B
  `9269f740c48e46dcf5df3b2067a716ae7ea57581820ab9052e9ccf7ea6ab7ba4`
- print `La-Lucerna-VOL10-es-ja.pdf` 809,669 B
  `7c55cfd662029fd82f453d09ff65eee1c3910ef43f7a3fd8257b7efaec1c9b76`
- web `La-Lucerna-VOL10-es-ja-web.pdf` 838,982 B
  `fe625c44ba4ec8215dee607ef2c950f5798133de5f5c96123152a13967e2d920`
- ABSTRACT `ABSTRACT.txt` 353 B
  `24879eec71021efa98db16b6a403a6fc828e8c86f2f37fa68c1853a6c93d6e41`

## Scope verified
- All visible text read page by page (text.md in full + 8 cards viewed in
  full + enlarged crops `qc/qc-p1-gloss.png`, `qc/qc-p2-gloss.png`,
  `qc/qc-p8-notes109.png`, `qc/qc-p8-left.png`, `qc/qc-p8-right.png`).
  Japanese layer natural, particles/keigo consistent (instructions in
  〜なさい form, reader prompts in です・ます), no Spanish explanation
  residue (Spanish strings are target text, quoted terms, or the P8
  formula notes below), no Chinese residue (non-euc_jp kanji: none).
- Furniture vs W52 es-ja: `bslib4.py` diff is only VOL.9 → VOL.10;
  masthead pairing 「スペイン語の本文・日本語の解説」, footer
  「本文はスペイン語　解説は日本語」+「{n} ページ（全8 ページ）」, gloss
  prefix 「解説 — 」, exercise type/instruction label set identical to W52,
  writing form verbatim 「作文問題（正解は一つではない）。モデル文は下記。」
  (P8 H, confirmed on card).
- Spanish freeze: source diff core-es → edition, every added line in
  content12/34/56/7/8 contains CJK (explanation layer only); no added
  non-CJK line. `freeze.py diff`: added CJK 3,179 chars (Japanese layer),
  added Latin 157 strings (run fragments/digits/reflow at CJK boundaries,
  consistent with the source-level diff). Scratch-copy rebuild
  (`dump_reg.py`) reproduces all 8 shipped SVGs byte-identically,
  TOTAL 150, MODELO 83 words, no FLOW OVERFLOW/HEAD TOO WIDE in log.
- Registry (own dump, both editions): 150/150, sequence continuous,
  page/level diffs none (P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12,
  P8 38; A2 43 / B1 79 / B2 28), key diffs exactly 137/138/150
  (reader-language: 137 «鐘1回にブドウ1粒。», 138 «木曜日に聖なる扉が
  開きます。», 150 «（自由作文、モデル文は下記）»). All 150 keys rechecked
  against stems/body/charts incl. 1,286×14=18,004; 65/1,221=5.32%→5.3%;
  1.29/0.045=28.67 €/kg; 40,000+2,000=hasta 42,000; elite women 19:55 /
  rest 19:56. Keys themselves are all correct; only notes 43/133/135/148
  above are wrong.
- `p8.py compare`: CLEAN, core 150 noted / edition 150 noted, missing=[],
  extra=0, keydiff=[137,138] — expected: the two ES→JA translation keys
  (150's key is the writing-form label, not a printed P8 key diff).
- 9 P8 notes identical to core — adjudicated acceptable, all pure
  verb-form formulas with no explanation prose: 60 cerrarse → se ha
  cerrado; 61 volver → han vuelto; 62 preparar → ha preparado;
  63 elegir → ha elegido; 64 presentar → ha presentado;
  75 esperar → esperando; 76 ver → viendo; 77 escribir → escribiendo;
  78 reír → riendo.
- 25 P8 notes without kana — adjudicated acceptable as term=kanji-gloss or
  formula, each verified: 26 monigote=紙人形 d; 35 peregrino = 巡礼者;
  38 Obradoiro広場; 55 jornada=節 a; 60–64, 75–78 (formulas above);
  71 propósito = 抱負; 85 年額18,004（1,286×14）; 97/139 salario mínimo
  = 最低賃金; 98 pensión = 年金; 99 jubilación = 退職; 100 convalidación
  = 追認; 109 cuando + 接続法suenen; 110 cuando + 接続法vuelva;
  111 es probable que + 接続法toque; 143 propósito=抱負 d;
  144 rebaja=割引 a. (Trailing option letters in matching notes
  25–28/52–55/141–144 are the core/W52 format, consistent throughout.)
- CJK: pdffonts print and web show Newsreader + UnifrakturMaguntia +
  Noto Serif/Sans CJK **JP only** (NotoSansCJKjp/NotoSerifCJKjp;
  web Lucerna…CJKJP), no SC/TC/KR faces; JP glyph forms on cards
  (解説/聖/扉/週刊 etc. read as Japanese forms, no wrong-form kanji
  spotted in full-card reading); kinsoku run-start scan: 9 hits, all
  mid-line run boundaries (x not at column left: P4 1280.7, P5 775.9,
  P7 481.1/221.1/370.9/1685.3/1804.2, P8 704.3/1181.4), no line-start
  violations on cards.
- Seams CJK↔Latin/digit, whole book: SVG run geometry scanned both
  directions. Source-space joins render as a tight quarter-space
  (e.g. P1 gloss «— la campanada » run ends and 「鐘」 starts at x=738.6,
  ≈4 px gap at 20.5 pt; enlarged crop `qc/qc-p1-gloss.png` shows a small
  but real gap, same tight style as shipped W52 es-ja). No-space joins
  (e.g. Nocheviejaは, 接続法suenen, 最低賃金は1,286ユーロ) are zero-gap
  by Japanese typesetting convention and pervasive/consistent across the
  edition (58 はpeor, 59 はmejor, 104 でtendré same form, as in W52);
  no glued words that change reading, no excess spaces found. P8 all
  notes read on card + crops.
- TO-FILL: 11 markers, 5 groups, same order and same text as core
  (whitespace-normalised comparison equal, list in scratch analyze log),
  nothing pre-written, no answer depends on a TO-FILL value (all 150 keys
  derive from printed text/charts).
- Insert seed: exercises=150 (registry count); excerpt «El jueves 31 de
  diciembre, España come doce uvas a medianoche. Una uva por cada
  campanada, un deseo por cada mes.» verbatim in core and edition P1
  (whitespace-normalised match).
- Gates re-run by proofreader: occlusion_audit selftest OK, 0 flags,
  NEW vs core 0; boxtitle_check 49 titles / 453 body lines, 0 DEFECT;
  spill_sweep 38 boxes, 0 SPILL (168 OBSERVE, same-flow test);
  style_check badges 141, mismatches none, P8 min font 10.12 pt;
  pdf_edge_scan 8 pages, 0 TOUCH / 0 NEAR; pdftotext print vs web
  byte-identical (56,323 B each), TO-FILL 11 in each; both PDFs 8 pages,
  1462.5×2025 pt.
- Dates/weekdays rechecked with `date -d` Europe/Madrid: 2026-12-28 Mon,
  12-30 Wed, 12-31 Thu, 2027-01-01 Fri, 01-02 Sat, 01-03 Sun, 01-04 Mon,
  01-05 Tue, 01-06 Wed, 01-07 Thu, 01-14 Thu, 2027-07-25 Sun — all match
  printed weekdays (incl. ABSTRACT 12月31日（木）).
- ABSTRACT: single line, no ASCII double quotes, frame
  「今週の話題を素材にした150問の練習」; facts checked item by item
  (VOL.10, 12/31 Thu grapes + Puerta Santa opening, Inocentes, year-end
  run + two derbis, 1/1 minimum wage/pension figures, ES text/JA
  explanation, A2–B2, 150 exercises with answers) — all true to the issue.
- Images/captions/credits as core (Paret 1773 dominio público, Puerta
  Santa CC0, redacción illustration labelled not a photograph, medieval
  manuscript dominio público, swan pen dominio público); captions match
  images. Reader-facing pages carry no internal-structure semantics
  (no SOP/proofread/lint/cover/scratch wording; TO-FILL markers are the
  sanctioned pre-fill placeholders, same as core).
- Gloss headwords: 28 checked headwords (campanada…convalidar) all occur
  in core Spanish text.
