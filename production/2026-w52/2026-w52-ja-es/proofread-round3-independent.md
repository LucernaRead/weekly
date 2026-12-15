# proofread-round3-independent — 2026-w52-ja-es (VOL.9)

FINAL — one full independent round, zero issues.

Fresh dispatch, sceptical pass. Read SOP (weekly-direct), weekly-git
AGENTS.md, proofreader brief, core-ja KIT, this edition's KIT +
SYNC-LOG + proofread-round1 (builder self-proof) + proofread-round2
(independent, NOT FINAL 6 issues). Nothing was trusted; every claim
below was re-measured or re-read on the rendered product.

## Four SHA recomputed = dispatch / KIT

- text `2026-w52-ja-es.text.md` 38,751 B
  `fc1f2709ea156fa291a682061e51bbcc8e7c147fa2935466e13ac89ce6d5e1ec`
- print `Lucerna-VOL9-JA-ES.pdf` 708,543 B
  `96183af2de83be1fa22c71eff0802698541095aaf747152f1deb5aa5812cb18b`
- web `Lucerna-VOL9-JA-ES-web.pdf` 1,350,846 B
  `80789d84710d71f3f818254e8c7845b6263d60d979b02cd80095adb37b6b8be2`
- ABSTRACT.txt 369 B
  `f7ca2fc4ce389639da072751dc890290de2871a666b9971281c3af3ec66b2827`
- Core frozen text recomputed: 38,325 B
  `2350bdcd0d3aa54d62913e34a9150b75a0d6d4b07fa8a289d05dedca8e7aa81c`

## The 9 fixes from round 2, verified on the render

1. P1 trend footnote now `Fuentes y fechas en cada artículo; cifras
   no exactas.` — fits its box, no rule crossing (card P1).
2. P4 gloss 優勝 = `título` (not campeonato).
3. P3 gloss 風物詩 = `escena típica de la estación`, aligned with
   Q45 note; rewrap keeps 風物詩/投票/値上げ whole (司会 still
   splits 司/会 across lines — template character wrap, pairing
   recoverable, adjudicated observation, not a defect).
4. P7 reader letter: `La mejor redacción anterior no se recibió:
   irá en el VOL.10.` — "not received" restored.
5. Q92: `「嵐」 equivale a unas 2.7 veces los votos de 「高」`
   (45,473/17,076 = 2.663 ≈ 2.7; 45,473/218,570 = 20.8%).
6. Q147: `Si se envía tarde, no llega para Año Nuevo` — subject is
   sending, matching 遅いと、元日に届きません.
7. Q96: `4,144 subidas ya anunciadas para enero–abril de 2027` —
   まで scope unambiguous.
8. P2 you-box: `¿En tu país la Navidad es día festivo?`
9. 「…」 + Latin closing punctuation junctions tight with positive
   ink gap, no overlap: enlarged crops checked P5 `¿Quién es tu
   「推し」?`, P7 `es 「嵐」.`, `forma 「て」.`, `con 「ので」.`,
   P8 Q92/Q96 area. Occlusion TEXTX 0 confirms.

## Full-round passes

- Japanese frozen verbatim: text.md diff vs core touches only
  explanation lines; 150 exercises (P1 10 / P2–P6 18 / P7 12 /
  P8 38), stems/levels/keys identical to core except translation
  keys 137–140 and Spanish type names. 「嵐」, Kōhaku 紅21+白21
  (+2 especiales), Q31 = A = 42 all as frozen. TO-FILL 5 verbatim,
  same order (P1 M-1; P3 Kōhaku songs; P4 figure / ekiden /
  Emperor Cup). Golden PHRASE 1×8, kinsoku 0, VOL.9 ×10, VOL.8 ×0
  (ja-core-checks re-run).
- Explanation layer fully native Spanish, no residual Chinese
  explanation; glossed words occur in their page text; badges and
  footers Spanish (`SEMANARIO JAPONÉS VOL.9 / Texto en japonés /
  Explicaciones en español / Página N de 8`); までに = `a más
  tardar` at every deadline site. All 150 answer notes read against
  keys and article facts; arithmetic rechecked (20.8%, 2.7×,
  570,000 luces, 19,380 / 13.28 millones, 560 millones −25%).
- Dates/weekdays `date -d` Asia/Tokyo: Dec 20 Sun, 21 Mon, 22 Tue,
  23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 28 Mon, 31 Thu;
  Jan 2 Sat, 3 Sun, 4 Mon — all match print incl. P8 chronicle.
- 8 cards viewed full-size: no overflow, overlap, footer intrusion;
  images/credits match captions (microphone/Kelly Sikkema CC0,
  osechi/Ocdp CC0, Kiyomizu/HAGAT hOMSZE CC0, Tokyo Tower/Syced
  CC0); Spanish diacritics (á é í ó ú ñ ¡ ¿ ō) render correctly.
- Gates re-run by proofreader: occlusion_audit (selftest OK)
  0 flags, 0 new vs core; boxtitle_check 35 titles / 449 body
  lines, 0 DEFECT/OBSERVE/marginal; spill_sweep 35 boxes, 0 SPILL
  (121 OBSERVE); p8 compare CLEAN 150/150, keydiff=[137,138,139,140];
  freeze diff --strict-cjk added CJK = 1×U+3000 only (P5 gloss
  rewrap separator, adjudicated — no target text added; tool exit
  formally FAIL on that separator); freeze baseline scratch rebuild
  8/8 SVGs byte-identical, shipped SVGs unchanged; style_check
  badges 141, mismatches none, Latin-only.
- PDFs: both 8 pages, 1462.5×2025 pts; pdftotext print = web
  byte-identical, 53,358 B each (real text layer, q80 web);
  pdffonts JP faces only (Noto Sans/Serif CJK JP) + Newsreader +
  UnifrakturMaguntia in both — no SC face. P8 answer text min
  9.98 pt (the 7.4 pt spans are only the width-squeezed 」 brackets
  from fix 9).
- ABSTRACT: one Spanish line, no ASCII double quotes, names M-1,
  「嵐」, solsticio, tarjetas de Año Nuevo, patinaje, Bondoro,
  precios, Kōhaku; A2–B2 and 150 ejercicios present.
- KIT is this edition's own; builder self-proof (round1) present;
  text.md box/section titles complete (P1–P8, A–H sections).

Verdict: FINAL. Zero issues in a complete independent round (SOP §8).
