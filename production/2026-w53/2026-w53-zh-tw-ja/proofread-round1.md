# proofread-round1 — 2026-w53-zh-tw-ja builder self-proofread

Builder self-check only. NOT FINAL. Independent proofread round required.

Scope: full Japanese explanation layer (glosses, heads, rails, captions,
P7 boxes, P8 answer notes 1-150), masthead badge, abstract, against frozen
Traditional Chinese core text and core answer keys.

Findings fixed during build:
1. P7 B1 head too wide (HEAD TOO WIDE) — Japanese tail shortened to
   帰路・試験語彙; rerun zero warnings.
2. Kinsoku: P3 harbour gloss line began with small って — sentence reworded;
   kinsoku scan 0 violations after.
3. Japanese punctuation 《》/―― routed to TC face — svglib _is_jp extended
   (0x2015, 0x3008-0x300B, 0x30FB); TC-face node diff then furniture-only.
4. P4 follow-up gloss HBLの順位 was imprecise vs core (男子八強・女子進度,
   plus 完賽人數) — corrected to HBL男子ベスト8と女子の進み具合 and
   マラソン優勝者と完走者数.

Checked, no change:
- 本薪 glossed 基本給, kept distinct from 最低工資 (name-change gloss).
- 躉船と浮船あわせて23隻; 八大推薦觀賞位置 = おすすめ観覧場所は両岸に8か所.
- 叱咤/即場投票/學測 kept as Traditional Chinese terms with Japanese explanation.
- NT$ kept throughout, never 円. Dates/times in Japanese form, weekdays
  verified with date -d (Asia/Taipei).
- Writing task: key （正解は一つではありません。モデル文は下記。),
  note 自由課題。モデル文は上記、136字 (precedent form).
- All 150 answer keys identical to core (p8 compare CLEAN, keydiff=[]);
  all 150 notes Japanese.
- TO-FILL 24 markers identical to core per page; no results pre-written.

Remaining: independent proofread (Japanese naturalness + key/note audit).
