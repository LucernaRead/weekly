# SYNC-LOG — 2027-w01-ja-ko

- Core: `core-ja` (VOL.11), text SHA
  `1848326c40886be3561bbbfce7aaac926a919a437b09ba22e19cbae69d8cc804`
  verified at start; core untouched (freeze baseline 8/8 identical).
- Method: copy core → apply_map (217 entries / 468 replacements,
  two-phase count-verified) replacing only the Chinese explanation
  layer with native Korean (해요체); Japanese core byte-identical.
- Font layer: W53 ja-ko `svglib.py` verbatim — JP face (TTC 0) for
  core Japanese, KR face (TTC 1) for Hangul + reader-layer Han;
  D2 trailing-space fix, D2c KR advance, D2d junction guard kept.
  pdffonts: JP+KR only, no SC/TC, both PDFs.
- Furniture from W53 ja-ko, VOL.10 → VOL.11: footer
  `Lucerna　일본어 주간지 VOL.11　텍스트는 일본어　해설은 한국어`,
  `제 {n} 면 / 총 8 면`, gloss `해설 — `, `정답은 8면에 있어요`,
  P8 `— 제 {N} 면 —`. Exercise types as W53 ja-ko (빈칸 채우기 /
  객관식 / 연결하기 / 문장 만들기 / 참/거짓 / 빈칸 객관식 / 번역 /
  작문).
- TO-FILL 7 carried verbatim from core, nothing pre-written.
- Gates: run TOTAL 150 zero warnings; freeze diff added CJK 3,171
  (Korean layer, adjudicated); p8 CLEAN 150/150 keydiff
  [137–140]; occlusion 0; boxtitle 0 DEFECT; spill 0; seam min gap
  0.85 pt; pdftotext print=web 54,730 B; web render diff worst
  0.000377, print worst 0.000479 (≤0.0005).
- Not inserted/committed/pushed; index.json untouched. Independent
  proofread + TO-FILL fill still required before FINAL/publication.
