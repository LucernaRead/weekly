NOT FINAL — 1 blocking defect (P7 B1 head), plus KIT count inaccuracies noted below.

# Independent proofread — 2026-w52-ko-zh-cn (VOL.9)
Date: 2026-12-14. Read-only; no source changed, no insert/commit/push.
Scope: SOP + repo AGENTS + proofreader brief read in full; full Chinese
explanation layer read against the frozen Korean core (glosses, band/box
titles, confirm box, P7 quote translations, all 150 answer notes/keys via
source AST + P8 printed answers, ABSTRACT, text.md); 8 cards viewed;
mechanical gates re-run by me.

## Blocking defect

1. **P7 B1 head mistitled.** Printed: `B1 '-부터 -까지' — 기간　预订与考试`
   (content7.py:29; visible on card p7 and in both PDFs). The column is
   about 기간 (periods): examples are 가요대전 12월 24일부터 25일까지,
   광화문 마켓 오후 5시 30분부터 밤 10시까지, 연휴 금요일부터
   일요일까지, 빛초롱축제 …까지; gloss `-부터 从…… · -까지 到…… ·
   기간 期间`. Nothing in the column concerns 预订 (booking) or 考试
   (exams). 应为 a period gloss, e.g. `期间` / `时间段`. This string was
   added by the builder sweep (core head had no Chinese tail); KIT/FIX-LOG/
   round-1 all record it as intentional, but it does not match the column.
   Fix requires source edit + re-render + a fresh full zero-finding round.

## Non-blocking observations (KIT accuracy, not edition text)

2. KIT "SBS歌谣大战首次连办两晚 x6 (5 with full 12月24日、25日两晚)":
   PDF actually has 首次连办两晚 in 6 places (P7 quote, Q31, Q43 match,
   Q109, Q139 key, Q143 match), of which only Q31 carries the full
   12月24日、25日 dates inside that phrase; ABSTRACT separately has
   首次于12月24日、25日连办两晚. The "5 with full dates" count is wrong.
3. Q29 answer note `歌谣大战12月24至25日两天举行` keeps 两天 where the
   sweep elsewhere standardised on 两晚; not false (이틀 동안), but
   inconsistent with the stated defect-class treatment.

## Verified clean

- Four SHA recomputed, match dispatch exactly: text 40,050 B
  8742d054…cdf7ec4; print 727,759 B 7544bbcd…1814b5a9; web 1,500,864 B
  883bb63b…dbff03; ABSTRACT 423 B e97501c0…0e0568. Core four SHA also
  recomputed and match (cd5d8747… / 13fff154… / ac66fdc6… / 491789d0…).
- Korean frozen: Hangul multiset per page identical core vs edition SVG
  (1292/1362/1328/1080/1287/1069/1023/1293), diff empty every page.
- 연휴=连休 everywhere: PDF 连休 x13 + ABSTRACT x1 (incl. Q140 stem
  从周五到周日是三天连休, P1 gloss 连休（连续休息日）, match note
  连续休息日组成的期间); 假期 0, 桥假 0.
- 首次 scope: 首次连办两晚 as above, 首次主持年末歌谣庆典 x2 (Q74, Q112),
  首次办两天 0. ABSTRACT 首次于12月24日、25日连办两晚，共44组.
- 의사환자 분율: 每1,000名门诊患者 x5 (Q89/Q95/Q127 =54.1, Q90 125.9
  age note, Q96 7-week note); 每千人 0.
- 접종률: 对象人群 x4 (gloss 接种率（对象人群占比）, Q92, Q100 x2).
- 연장 전반 = 加时上半场 x2 (Q48, Q62 match); no 加时赛/下半场.
- Flu subject/caliber: P6 banner + ABSTRACT + Q110 note all
  流感住院患者1,738人，2020年1月第2周1,956人以来最高; 七年最多/纪录 0
  in Chinese layer (Korean 7년 만의 최다 frozen). Arithmetic: 1738-441=
  1297 (Q87), 1188/1738=68.4% (Q88), 1738>2x708 (Q98).
- Deadline inclusivity: 含当日 x9; 最迟…（含当日）截止 Q15; 마감 gloss
  截止（含当日）.
- Tense/modality: confirm box 将在演出结束后报道 with full two-night
  dates; 已于 x8 (Q32/Q40 上映, Q39 播出, Q72/Q77 发行, Q118 举行,
  Q119 开放, Q120 发布); no weakening found in notes vs Korean.
- 생방송=直播 x3, 现场直播 0; 고위험군=高危人群 (gloss); Han River
  market 13:00–21:00 in Q38 note, Q46 match note, ABSTRACT (known
  13:00 vs poster 14:00 ambiguity carried, non-blocking per dispatch).
- Numbers/dates: 1,738 / 1,956 / 1,000名 formatted, no bare 1738, no
  spaced Chinese dates; weekdays verified with date -d Asia/Seoul
  (12-22 Tue, 12-24 Thu, 12-25 Fri, 12-26 Sat, 12-27 Sun, 12-12 Sat).
- ABSTRACT: single line, Simplified, no ASCII double quotes, carries
  Lucerna/韩语周报/VOL.9/A2至B2/150题/学韩语 and real topics.
- 150 exercises (P1 10, P2-P6 18 each, P7 12, P8 38; A2 50/B1 73/B2 27),
  numbering continuous on cards; all keys/notes checked against stems.
- TO-FILL 7 in text.md, source and PDF extracted text, same dates/order
  as core.
- Gates re-run by me: occlusion_audit 0 flags (selftest fired), NEW vs
  core 0; p8 compare CLEAN 150/150, missing=[], extra=0, keydiff=[139]
  (Q139 translation key SBS歌谣大战首次连办两晚。); freeze diff rc 0,
  added strings all explanation-layer, added Latin 12; boxtitle_check
  104 titles 0 DEFECT/0 OBSERVE/0 marginal; spill_sweep 52 boxes 0 SPILL.
- PDFs: 8 pages each, 1462.5x2025pt; pdftotext print = web byte-identical
  (51,336 B). pdffonts both: Noto Serif/Sans CJK KR + Noto Sans CJK SC,
  no JP/TC faces. No Traditional-only characters found in Chinese layer.
- 8 cards viewed in full: no overflow/overlap/truncation/footer intrusion;
  P6 banner and P3 confirm box fit; cards/PDF carry current text (incl.
  the P7 defect above), not stale. Images/credits as core (6 PD/CC0).
- Boundary ink gap -0.17pt is builder-measured; I did not reproduce that
  specific scan, but visual cards + occlusion 0 show no boundary overlap.

Verdict: NOT FINAL solely on item 1 (plus KIT count fix in item 2).
