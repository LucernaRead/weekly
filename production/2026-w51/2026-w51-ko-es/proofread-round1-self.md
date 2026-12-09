# Self-proofread round 1 — 2026-w51-ko-es (2026-12-08)

**Status: CLEAN after F1. NOT FINAL — independent proofread is separate.**

Method: full read-through of all 8 rendered cards (PNG, 1950×2700),
plus the gate outputs. Checked: overflow, overlap, truncation, orphan
lines, wrong image, footer intrusion, Spanish wording, numbers and dates
against the Korean core text. The Korean core layer was already FINAL
(round 3, 0 issues); this round checks the Spanish explanation layer and
the layout it produces.

## Page-by-page

- **P1**: Masthead + `VOL.8` + `Un número cada semana` + dates
  2026-12-14–12-20. Headline `LG 공장이 멈췄어요`, numbers box
  `En cifras` (15 / 7 / 48.2 / 3.7 / 16), quiz strip 7–10, battery photo
  + caption, footer `SEMANARIO COREANO VOL.8` / `Página 1 de 8`.
  No overflow; gloss box `Nota — 공격 = ataque …` fits.
- **P2**: Flu numbers box, `Calendario de fin de año`, `Prevenir la
  gripe` (fits after F1). Date strip: all four Spanish lines on one
  line each (`18 dic.: fin de la vista previa`, `19 dic.: acto del
  Dongji`, `20 de diciembre: concurso de dormir`,
  `22 de diciembre: solsticio de invierno`). `¿Y tú?` box with
  Spanish question. Exercises 11–28 clean; no orphan.
- **P3**: Festival photo + caption, `Calendario cultural`,
  `¿Y tú?` box. Exercises 29–46 clean. No overflow.
- **P4**: Team photo + caption, `K리그 달력`, football schedule strip
  (4 boxes), exercises 47–64 clean. The `glossline()` task
  instructions stay in Korean — same as W50 ko-es.
- **P5**: `Juventud en cifras` (fits after F1), `다음 주 미리보기`
  with Spanish line `SBS Gayo Daejeon, 24–25 de diciembre; los
  resultados, la semana que viene.` Exercises 65–82 clean.
- **P6**: `Economía` (fits after F1), factories table, exercises
  83–100 clean.
- **P7**: Three grammar columns (A2/B1/B2) with Spanish glosses;
  clinic box — `«중» se escribe separado.` renders correctly;
  letters box with the Spanish disclosure
  (`Sin cartas reales ni mejores textos de la página 8 al cierre;
  el ejemplo queda, la promesa pasa al VOL.9.`); `Frases de la
  semana` with Spanish translations + page refs; photo + caption;
  `La semana que viene (VOL.9)` teaser. No overflow.
- **P8**: All 150 keys present, 4 columns, last line
  `150. ✓ Texto modelo en la sección H de esta página
  (151 caracteres)` ends at baseline 2530.35/2540, above the footer.
  Q137 `El 6 de diciembre es domingo.`, Q138 `La tasa de gripe es
  de 48.2.`, Q139 `Las dos películas se estrenan el mismo día.`,
  Q140 key stays Korean. Section H model text (151 chars) + ski
  photo. No truncation.

## Numbers spot-checked against the Korean text

- 48.2 / 1,000, 1,356, 110.4, 27,477, 825, 708, 74, 150 min, 300 —
  unchanged wherever they appear.
- Q30 `22:00` = 10 PM (`밤 10시`); Q56/Q63 `2.500 millones` = 25억;
  Q90 `121.600 millones` = 1,216억. All values preserved.
- Dates: 12월 6/7/11/14/15/16/18/19/20/22/24/25 → Spanish dates match
  (6/7/11/14/15/16/18/19/20/22/24/25 de diciembre; 29 de noviembre;
  30 de abril de 2027).

## Issues found

- None in this round. Round 1 gates found 3 boxtitle defects + 1
  marginal + 2 spills; all fixed in F1 (see FIX-LOG.md) and re-gated
  green before this read-through.
