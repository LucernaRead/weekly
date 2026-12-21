# Proofread round 1 (builder self-proofread) — W53 ja-de VOL.10

Scope: full German explanation layer (glosses, furniture, exercise
type/instruction labels, all 150 answer notes, P7 clinic/frame/
letter notes, golden-phrase translations, ABSTRACT), registry dump
(150 keys re-checked against stems), dates/weekdays (`date -d`
Asia/Tokyo), all 8 rendered cards viewed page by page, mechanical
gates (see WEEKLY-KIT.md Measurements).

Findings and fixes during the round:

1. spill_sweep first run: 2 SPILL on P2 — German word-box glosses
   „Erster Schrein- oder Tempelbesuch im neuen Jahr“ and „Tüte mit
   unbekanntem Inhalt beim Neujahrsverkauf“ wrapped to a second
   line below their fixed-height (150 px) boxes. Shortened to
   „Erster Schreinbesuch im neuen Jahr“ / „Glückstüte mit
   unbekanntem Inhalt“ (map.json updated to match), rebuilt,
   spill_sweep re-run 0 SPILL.
2. freeze diff --strict-cjk adjudication: added CJK is only
   6 × U+3000 (German furniture separators, W52 ja-de precedent)
   plus 予/測 once — the Japanese term 予測 cited in P8 match
   note 143, where the core note's right side was simplified
   预测. No new target-language text; core layer byte-identical
   (freeze baseline 8/8).
3. German notes checked for fact agreement with stems/articles:
   numbers, dates and weekdays all match the Japanese core
   (Hakone 21/336, Kohaku 42/Dec 18/19.20, Record Taisho Dec 30,
   bell 108, otoshidama Ø 24.039 Yen, JTB 38,89 Mio. Prognose,
   chart 69,9/64,7/61,7/49,5/39,9/68,5, weekday cloze
   113–120 Mon–Mon). Translation keys 137–140 are the German
   renderings of the quoted core sentences.
4. Cards P1–P8: no overflow, overlap, footer intrusion or clipped
   German line; band subtitles, gloss boxes, P8 answer columns
   (max baseline y=2528.85, min font 13.3 px) all clean.
   Band titles スポーツ　体育 / 若者・エンタメ　青年 retained per
   core + W52 ja-de precedent.
5. TO-FILL bridges: 6, byte-identical to core, none filled.

Conclusion: zero remaining issues in this round. Not
self-certified FINAL — independent full round required (SOP §8),
after the post-event TO-FILL fill.
