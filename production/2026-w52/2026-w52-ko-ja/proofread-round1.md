# Self-proofread round 1 — 2026-w52-ko-ja (builder, 2026-12-14)

Scope: full Japanese explanation layer against Korean core (glosses,
instructions, box titles/bands, furniture, And-you prompts, P7 quotes and
clinic/pattern/letter notes, all 150 answer notes, Q137–140, ABSTRACT),
all 8 cards viewed, mechanical gates re-run. Not FINAL; independent
proofread follows.

## Findings during build (all fixed, gates re-run green)

1. P6 banner lacked the hospitalization subject
   (インフルエンザ、7年で最多 -> インフルエンザ入院、7年で最多）.
2. ABSTRACT opening stiff and flu figure without caliber; rewritten
   (natural opening; 入院患者1,738人（2020年1月第2週の1,956人以来の多さ）,
   no record claim).
3. boxtitle_check 2 DEFECTs (P2 +31.2px, P3 +1.6px); titles shortened,
   rebuilt, 0 DEFECT.

## Count sweeps (defect classes)

- 연휴: 48 Korean occurrences in source; every glossed/note occurrence
  rendered 連続した休み / 休みが続く期間 / 休みは…続きます (16 lines incl.
  ABSTRACT, P7 quote, Q140 stem, match note). 連休 0 occurrences;
  祝日 only in 공휴일 = 公式の祝日.
- 처음/처음으로: 初めて in all first-time notes (Q31, Q43, Q74, Q109,
  Q112, Q139, Q144, glossline, quote); order sense only 첫날 = 1日目
  (Q3, Q114). Jisoo notes (Q74/Q112) keep 年末の歌謡祭（歌謡大戦） scope;
  An Yu-jin notes keep 5年目の歌謡大戦の司会.
- 마감/예약대기: Q15 note states 締切日は12月23日（出発の2日前まで）;
  match note 出発の2日前までに申し込む (inclusive bound).
- 의사환자 분율: every note carries 外来患者1,000人あたり (Q89, Q90,
  Q95, Q127); 접종률 notes carry 対象者全体の割合 (Q92, Q100);
  68.4% note carries 入院患者全体の.
- 연장 전반 3분: 延長前半3分 in Q48 note and match note; 전반 not dropped.
- 고위험군 = 高リスク群 (P6 gloss). 생방송 = 生放送 (Q30, Q44, gloss).
- P3 confirmation box: future tense + two nights
  (歌謡大戦の2夜のステージについては、公演のあとでお伝えします).
- Tense: past 公開されました/開場しました/発売されました vs future
  公開予定です/配信開始されます checked per note. Market hours 13時～21時
  (match note), 22時まで (Q107). Number format Japanese throughout.
- Same-string consistency: single map entry per source string; repeated
  notes identical (e.g. 疑似患者の割合… x3, ジス… x2).
- Leakage: 0 simplified-Chinese explanation strings; TO-FILL 7 in core
  order; dates/weekdays verified with date -d (Asia/Seoul).

## Visual

All 8 cards read in full: no overflow, overlap, truncation, footer
intrusion, or wrong image. P8 answer block ends 37.2pt above footer rule;
min answer font 9.98pt. Japanese kana/kanji in JP face, Hangul in KR face.

## Conclusion

0 remaining findings in this round. Ready for independent proofread.
