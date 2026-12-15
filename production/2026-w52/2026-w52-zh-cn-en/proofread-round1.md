# Proofread round 1 (builder self-proof) — W52 zh-cn-en, VOL.9

Builder self-pass, 2026-12-14. Not self-certified FINAL; independent
proofread still required before insert.

## Scope read

- All eight content sources read in full (content12/34/56/7/8.py):
  Chinese body, stems, keys, and every English explanation item
  (glosses, Notes lines, exercise instructions, P7 column prose,
  error-clinic English, golden-phrase translations, P8 answer notes,
  captions, badge, footers) checked item by item against the Chinese
  text it explains — not copied unchecked.
- This edition is the core form (Simplified Chinese text, English
  explanations), so the English layer is the core's own, verified
  natively here; zero text changes were made.

## English layer checks (per page)

- P1: badge "SIMPLIFIED CHINESE TEXT / EXPLANATIONS IN ENGLISH";
  gloss 迎客/预售/数九/平安果 correct; number box dates Dec 22
  Tuesday / Dec 24 Thursday correct; Q1–Q6 notes match stems
  (28th, Dec 16 10:00, 1.25 million m², 328 from Dec 24, Dec 22,
  35 days); quick-quiz notes Q7 C / Q8 A / Q9 B (328 from Dec 24,
  298 until Dec 23) / Q10 C all match.
- P2: gloss 冬至/汤圆/错峰/祭扫 correct; word cards and "And you?"
  English match the Chinese; Q11–Q28 notes verified (04:50 Beijing,
  lunar Nov 14, matching b/d/c/a).
- P3: gloss 贺岁档/定档/压轴/票房 correct; "Over 500 million yuan by
  Dec 10", "Over 6.3 million screenings", matching b/d/c/a verified.
- P4: gloss 开板/雪道/主场/战报 correct; schedule English note
  (fixtures unconfirmed, never guessed) matches; Q47–Q64 verified
  (219 runs, Oct 20 Keketuohai, Tianjin host Shenzhen Dec 23,
  2.8 km, matching d/b/a/c).
- P5: gloss 手搓/一人公司/大结果/估分 correct; vivo S70 Dec 14 19:00
  flash portraits, 3399 yuan起 / Dec 18 sale in body and calendar;
  Q65–Q82 verified (Dec 1 Yaowen Jiaozi, S2 Dec 3 Li Bai).
- P6: gloss 规模/口径/联票/预算 correct; arithmetic in English notes
  rechecked: 358−328=30 (Q84, stem limited to 从12月24日起),
  328×3=984 (Q85, same limit), 1074−984=90 (Q90, same limit),
  125/2=62.5, 240−125=115, practice budget 984+1200+600+200+300=
  3284, smallest item transport 200; "10,053 hundred-million yuan"
  = 10053亿元, report figure not official statistics.
- P7: A2 measure words (一盘饺子/一碗汤圆/一个平安果/一张门票),
  B1 越…越… + ××友好型 (title "More and more", gloss line covers
  友好型 — the column's two topics; this core has no 预订/考试
  column), B2 手搓/大结果/一人公司/快照/夯爆了; error-clinic English
  matches corrections (Dec 22, not a public holiday, opened Dec 16 /
  328 from Dec 24, practice data not real prices); readers' corner
  disclosure + Editor's note agree (no real letters by Dec 14,
  deferred to VOL.10, TO-FILL-9); 8 golden phrases each occur in the
  issue's own articles, English translations checked.
- P8: Q113 A / Q116 A / Q121 A / Q122 B as dispatched; all 38 test
  items and 150 answer notes spot-verified against registry order;
  writing model 142 characters (120–180), English gloss states the
  count; "All notes in English" header true.

## Defect-class sweep (counts in scratch defect-sweep.log)

- 冰雪大世界: opens 2026-12-16 10:00 everywhere (12月16日10时开园
  ×4 in body/stems, English equivalents ×6); standard adult ticket
  298 yuan Dec 16–23, 328 yuan from Dec 24 inclusive (298 appears
  only in the Dec 16–23 window, the Dec-24 stem distractors, and
  notes "298 until Dec 23"); Q84/Q85/Q90 stems and notes all carry
  the 12月24日起 limit; 哈冰秀联票 358.
- vivo S70: 3399元起 ×2 (body + calendar), Dec 18 formal sale ×2,
  Dec 14 19:00 launch.
- Keys: Q2=16, Q4=328, Q7=C, Q9=B, Q113=A, Q116=A, Q121=A, Q122=B
  (printed P8 keys parsed and matched).
- Red line: no Chinese domestic politics, no international politics
  (term scan 政治/选举/政府/主席/战争/外交 all 0; content is
  festival, film, sport, youth, ice-economy only).
- Inclusive bounds: 12月16日到23日 / 12月24日起 / 截至12月10日 /
  11月27日到12月31日共35天 (Nov 27–Dec 31 inclusive = 35 days,
  verified); TO-FILL expiry dates 9, one per marker.
- Dates/weekdays verified with date -d (Asia/Shanghai): Dec 16 Wed,
  21 Mon, 22 Tue, 23 Wed, 24 Thu, 25 Fri, 27 Sun, 31 Thu,
  Jan 1 Fri, Jan 3 Sun — all match print.
- TO-FILL: 9 markers TO-FILL-1…9, exactly one occurrence each,
  verbatim from core, none invented or filled.
- ABSTRACT: English, single line, no ASCII double quote, VOL.9,
  A2–B2, 150 exercises, real topics only.

## Mechanical gates (this build)

- run.py TOTAL 150 (A2 59 / B1 65 / B2 26; pages 10/18/18/18/18/18/
  12/38; types 69/49/20/11/1), zero FLOW OVERFLOW / HEAD TOO WIDE.
- 8/8 SVGs byte-identical to core; freeze baseline 8/8 identical;
  freeze diff --strict-cjk +0/−0, added CJK 0.
- p8 extract 150/150; p8 compare CLEAN, keydiff [] (only-translation
  condition vacuous: zero changes).
- occlusion 0 flags (positive control fired); boxtitle 56 titles,
  624 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal; spill 36 boxes,
  0 SPILL, 100 OBSERVE (neighbour-box text, same as core).
- text.md byte-identical to core text, 8 box/section titles present.

## Verdict

Self-proof: 0 findings in this rebuild. NOT FINAL — independent
proofread required. Cards and PDF measurements are recorded in
WEEKLY-KIT.md after rendering.

## Takeover render check (2026-12-15)

Cards and PDFs rendered under render lock (claimed 00:53 UTC,
available 1193MB); 8/8 cards visually checked — no overflow, overlap,
footer intrusion, or CJK/Latin seam defects; captions and credits
present. Measurements and four SHA in WEEKLY-KIT.md. Still NOT FINAL.
