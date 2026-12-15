# SYNC-LOG — 2026-w52-ja-es

- 2026-12-14: core-ja four SHA verified on disk against dispatch
  (text 2350bdcd…, print 26867896…, web 74f12d2b…, ABSTRACT 6552c768…).
- Copied core sources/assets/cards/svg; Spanish layer applied by
  count-verified string map (scratch-fanout-ja-es/map.json,
  254 entries / 495 replacements). Japanese target text untouched.
- Band titles スポーツ/若者・エンタメ translated (Deporte / Jóvenes);
  sibling ja-en had left these untranslated.
- Fix cycles during self-proofread (each re-applied from core sources
  through the map, never hand-edited in place):
  1. P1 word-of-week Spanish note shortened to one line
     (occlusion LINEX across the rule).
  2. P7 box titles shortened (boxtitle headroom).
  3. Q88 note left in kanji form and Q126 note glued "M-1Premio…"
     fixed; Q31/Q84 wording.
  4. Japanese terms quoted in Spanish changed from «…» to 「…」
     (22 strings): « + CJK ink overlapped in render (verified by
     enlarged crop). Latin «Touch» / «Rikuryū» / «Mi kanji de este
     año» kept. Two gloss entries shortened.
- Rendered twice under the shared render lock (memory gate
  available ≥500 MB both times); final render 2026-12-14T18:08:09Z,
  available 758 MB, lock released 18:27:47Z.
- TO-FILL 5 preserved verbatim; no facts invented.
- No insert/commit/push performed by the builder.
- 2026-12-14 fix cycle (proofread-round2 NOT FINAL, 6 issues +
  Q96 ambiguity + 2 observations): P1 trend footnote "Fuentes y
  fechas en cada artículo; cifras no exactas." (16.5px to fit box);
  P4 gloss 優勝 título; P3 gloss 風物詩 escena típica de la
  estación (aligned Q45; rewrap keeps 風物詩/投票/値上げ whole,
  司会 still splits, adjudicated); P7 "La mejor redacción anterior
  no se recibió: irá en el VOL.10."; Q92 "「嵐」 equivale a unas
  2.7 veces los votos de 「高」"; Q147 "Si se envía tarde, no
  llega para Año Nuevo"; Q96 "4,144 subidas ya anunciadas para
  enero–abril de 2027"; P2 "la Navidad es día festivo";
  「…」+Latin closing punctuation junction: svglib squeezes 」
  to 55% width and pulls punctuation back 0.45em (true ink gap
  positive; occlusion 0). Japanese frozen, keydiff [137-140].
  New SHA: text fc1f2709ea156fa291a682061e51bbcc8e7c147fa2935466e13ac89ce6d5e1ec
  38,751 B; print 96183af2de83be1fa22c71eff0802698541095aaf747152f1deb5aa5812cb18b
  708,543 B; web 80789d84710d71f3f818254e8c7845b6263d60d979b02cd80095adb37b6b8be2
  1,350,846 B; ABSTRACT unchanged f7ca2fc4… 369 B.
  Gates: TOTAL 150 zero warnings; occlusion 0; boxtitle 0
  DEFECT/OBSERVE/marginal (35/449); p8 CLEAN keydiff [137-140];
  freeze added CJK = 1xU+3000 only (adjudicated); spill 0;
  ja-checks PHRASE 1x8 kinsoku 0 TO-FILL 5; style badges 141;
  pdftotext print=web 53,358 B identical; both 8 pp
  1462.5x2025; JP faces only; web q80 diff overall 0.000076
  max 0.000213; print diff overall 0.000162 max 0.000522;
  8 cards viewed. Render lock claimed 2026-12-14T19:42:59Z
  available 1721 MB, released 19:56:54Z. Not self-certified
  FINAL; awaiting fresh independent proofread.
