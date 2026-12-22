# Proofread round 1 — builder self-check (2026-w53-es-ja)

**Builder self-check only. Not FINAL.** Independent proofreader decides
finality. Not inserted/published.

## Scope checked
- All 8 cards viewed in full; enlarged seam crops (P1 bridge, P2 gloss) and
  all 150 P8 answer notes read on the P8 card.
- 150 answers checked one by one against stems, body text and charts
  (incl. calculations: 1,286×14=18,004; 1.29/0.045=28.67 €/kg;
  40,000+2,000=hasta 42,000; elite women 19:55 / rest 19:56).
  Registry keys identical to core except reader-language 137/138/150.
- Spanish core frozen: source diff shows every changed line is explanation
  layer (contains CJK); freeze diff adjudicated in WEEKLY-KIT.md.
- Japanese layer native; furniture from W52 es-ja verbatim (VOL.10);
  dates/times Japanese style; pairing badge + footer visible every page;
  golden sentences verbatim from P1–P6; image credits as core.
- TO-FILL 11 markers same order/text as core, nothing pre-written.
- Reader-facing pages: no internal-structure semantics; ABSTRACT frame
  「今週の話題を素材にした150問の練習」, no 「ニュースでスペイン語を学ぶ」.

## Fixes made during build
- P2 feature overflow: shortened 45 g box line and monigote/pepita gloss.
- Box-title overflows: 「LA SEMANA EN CIFRAS　数字で見る今週」→「…数字」;
  「LA SEMANA JOVEN　若者のカレンダー」→「…若者の予定」.
- Web PDF kept at flate q80 after measurement (worst diff 0.000156 ≤ 0.0005),
  not inherited q85.

## Adjudication items for independent proofreader
- Seam tightness: Japanese↔Latin joins carry one source space (≈4 px at
  20.5 pt, SVG-coordinate verified), same style as shipped W52 es-ja;
  visually tight but not glued. Proofreader to confirm acceptance.
- 9 P8 notes unchanged from core are pure formula/Spanish-term notes
  (e.g. verb-form arrows); 25 notes have no kana (term = kanji gloss or
  formula) — listed in scratch checks log.
- Freeze-diff added Latin 157 strings adjudicated as fragments/reflow;
  source-level diff is the stronger freeze proof (see WEEKLY-KIT.md).

## Mechanical gates
See WEEKLY-KIT.md (freeze, p8, occlusion, boxtitle, spill, style, edge,
pdftotext, pdffonts, render diff, kinsoku, gloss, dates) — all pass.
