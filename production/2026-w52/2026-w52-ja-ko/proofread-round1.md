# Proofread round 1 (builder self-proofread) — 2026-w52-ja-ko

Takeover builder, 2026-12-14. Not FINAL; independent proofread required
(SOP §8). Scope: full Korean explanation layer read against the frozen
Japanese core (content12/34/56/7/8 diff vs core-ja), all 150 answer
notes, furniture, ABSTRACT, text.md; dates/weekdays via `date -d`
Asia/Tokyo; 8 cards viewed.

## Findings and fixes

1. P6 Q97 answer note was untranslated Chinese
   (`贺年卡1枚85日元`) → fixed to `연하장 1장에 85엔`.
2. P6 Q88 kanji-vote answer note carried a bare Han counter
   (`「嵐」45,473票`) → fixed to `「嵐」는 45,473표예요`.
   Both fixed in source (count-verified replace), rebuilt, re-gated.

## Checked, no change

- 優勝 = 우승 (gloss P4, notes); 챔피언 used only for the M-1
  title-holder （王者）, not as a gloss of 優勝. No 타이틀 mistranslation.
- 風物詩 = 계절의 풍물 (P3 gloss + match set), not a poem.
- 冬至 = 동지 throughout (P2/P7/P8, translation key Q138).
- 男女 scope: 男女各58校 = 남녀 각 58개 학교 (each, not total);
  男女シングルス = 남녀 싱글. Q31 key A = 42 （홍팀 21＋백팀 21,
  특별 기획 2개 별도）.
- 品目 = 품목, counted 개 (167개 품목）; P7 definition
  물건 종류의 수 matches core.
- 〜までに includes the day: P7 frame gloss
  그날을 포함해 …까지 …해 주세요; clinic item correct.
- P7 reader letter complete: example letter + disclosure
  （편집부의 예시 편지이며 실제 편지가 아니에요…) + VOL.10 carry-over
  and new theme all present in Korean.
- TO-FILL bridges: 5, Japanese verbatim from core, unchanged.
- Dates: 20 Sun, 21 Mon, 22 Tue （冬至）, 23 Wed, 24 Thu, 25 Fri,
  26 Sat, 27 Sun, 28 Mon, 31 Thu; Jan 2 Sat, 3 Sun, 4 Mon — all
  match printed weekdays.
- No other Chinese explanation residue (simplified-character sweep;
  band names スポーツ　体育 / 若者・エンタメ　青年 are core section
  names, kept as in ja-en).
- ABSTRACT: Korean single line, no ASCII double quotes.

## Gates (re-run after fixes)

run.py TOTAL 150 zero warnings; freeze diff added CJK 3,290 (Hangul
explanation layer + quoted core vocab 敗者復活/値上げ/ゆず湯/満月/家計
and ideographic spaces), added Latin 8 strings adjudicated
(M-1/km segmentation inside Korean notes); p8 compare CLEAN 150/150,
keydiff [137,138,139,140] translation keys; occlusion 0 flags;
boxtitle 0 DEFECT; spill 0 SPILL; ja-core-checks kinsoku [],
TO-FILL=5, VOL.8=0. Cards/PDF measurements in WEEKLY-KIT.md.
