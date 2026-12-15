# Proofread round 1 (builder self-check) — 2026-w52-es-ja

Not FINAL. Independent proofread still required.

## Scope checked
- Core-es FINAL four SHA recomputed and matched dispatch (text 57d9c792…,
  print b0b9ba23…, web be76b5d6…, ABSTRACT 4d55d5eb…); core not modified
  (freeze baseline 8/8 byte-identical, core integrity re-hash unchanged).
- Spanish core layer frozen: only explanation-layer strings replaced via
  map.json (280 entries, 495 replacements, counts verified two-phase);
  registry keys identical to core except reader-language translation keys
  137/138 and writing label 150. Notes changed 141/150 (9 Spanish-only
  verb-form notes unchanged).
- Japanese layer read in full against Spanish stems/articles: qualifiers,
  scope, denominators and modality preserved — e.g. 56% is 検討 (se plantea,
  not decided), 42.7% denominator is 18–24歳, 31% is 買い物のどこかの段階,
  73% 今も実店舗 (OBS), OCU box keeps 17品目・7都市・11月末・全国一律ではない,
  proclamación note keeps 12月14日の締め切り時点で未完了 (no party seats
  printed as official), tax notes keep 税引き後 and per-décimo scope,
  décimo glossed as 宝くじの10分の1券 (P1 bridge, P7 quote, Q145).
- Shorten-layer sweep: P1 bridge/box glosses and three box titles shortened
  for width (FLOW OVERFLOW / boxtitle DEFECT fixes); no qualifier, source,
  denominator or date dropped — amounts/sources remain in the Spanish side
  or the shortened Japanese (205シリーズ、番号10万個 keeps series+numbers;
  1,807 prize balls remain in Spanish).
- instr uniform 〜なさい (空所を埋めなさい 41, 書き換えなさい 6,
  文を作りなさい 7, 正誤を判断しなさい 4, 単語と意味を合わせなさい 3;
  翻訳/作文 as type labels, W51 es-ja precedent).
- ja-family checks: no 優勝/風物詩 misuse (no such content this week);
  P7 reader letter complete with editor-example disclosure in Spanish +
  Japanese (締め切りまでに実際の手紙は届かなかった…VOL.10へ延期);
  Q96 note scope = 2等賞税引き後 with 125,000−17,000 shown.
- Dates/weekdays verified with date -d (Europe/Madrid): 21 Mon – 27 Sun,
  28 Mon, 31 Thu, 2027-01-05 Tue, 01-06 Wed, 2027-03-22 Mon.
- TO-FILL 10 markers preserved verbatim (SVG 10, text.md 10; P1×1 P2×2
  P3×1 P4×4 P6×2). 29-N proclamation not completed; no official party
  seat results printed.
- Mechanical gates: run.py TOTAL 150 zero warnings; p8 compare CLEAN
  (150/150, keydiff 137/138); occlusion 0 flags; boxtitle 47 titles
  0 DEFECT; spill 38 boxes 0 SPILL; freeze diff added CJK 3,772 =
  Japanese layer, added Latin 107 adjudicated as gloss-term fragments /
  P8 reflow (SNS in Japanese layer); non-euc_jp kanji 0; kinsoku
  line-start scan clean (remaining hits are same-line x-gap artifacts,
  incl. core Marta letter).
- Cards/PDFs: see WEEKLY-KIT Measurements (render under lock, 8 cards
  viewed, badge/footer pairing, right edge and CJK↔Latin seams checked).
