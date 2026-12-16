# Proofread round 1 (builder self-proofread) — W52 zh-tw-de, VOL.9

Builder self-check only. NOT FINAL; an independent full proofread round
is still required (SOP §8).

## Scope checked

- Core FINAL round 4 re-verified before work: text
  `be28c8dc4596a3412e03df35425f41dc463ae6da2ed066b642bb7ad84aa04bfd`
  49,446 B; print
  `392ed9bb524eb504343fc4d2444dde40cdd8f16d8b808803e1b5ac85123a972e`
  1,137,577 B; web
  `cbd344583b63339ca6161135b6f9509e621d974ad22d7da819d8043da1959114`
  905,689 B; ABSTRACT
  `b866c129fa7e759ab4df7d6e1f92310315d0a19b48df18d5ce6d3960632f9c04`
  465 B. All four match the dispatch.
- Full line-by-line diff of this edition's `.text.md` against the core
  `.text.md`: every changed line is explanation-layer (German gloss,
  furniture, badge, footer, P8 note). No Traditional Chinese target
  text, exercise stem, number, date or fact changed. German notes show
  Chinese examples in original form (pinyin glosses lianjia, tangyuan,
  dongjieyuan, zuodong, shuyun, pinjia, qimokao, shouguan, tuannianfan
  kept as in core).
- All 150 P8 key notes read against the core notes: same keys, same
  facts, German native wording; number formats German (28.000, 4,8 Mio.,
  69:66, 4:3).
- Weekdays: Dec 20 2026 Sunday, Dec 22 Tuesday, Dec 25 Friday,
  Dec 27 Sunday (core-verified with `date -d` Asia/Taipei; German
  glosses carry the same weekdays).
- TO-FILL: 19 markers, same pages as core (P2 x2, P3 x1, P4 x13,
  P5 x3), literal `[TO-FILL YYYY-MM-DD]` preserved byte-for-byte.
- ABSTRACT.txt: German, single line, no ASCII double quote; topics,
  VOL.9, A2–B2 and 150 exercises present.
- Badge `繁體中文正文　德語講解` on P1 and in every footer; footer
  pairing `Lucerna　繁體中文週報 VOL.9　繁體中文正文　德語講解` +
  `Seite n von 8` on all 8 pages.

## Findings (2, both fixed in this round, explanation layer only)

1. P4 WTT gloss said Sun Yingsha won "zum vierten Titel in Folge"
   (fourth title in a row); the core says a record fourth title, with
   no consecutive claim. Fixed to "zum vierten Titel, einem Rekord"
   (`content34.py`).
2. P3 Nutcracker gloss dropped the core's setting detail (early-1900s
   Hong Kong). Restored: "nach 22 Vorstellungen, im Hongkong der
   frühen 1900er Jahre" (`content34.py`).

Also fixed ABSTRACT capitalization: "auf traditionellem Chinesisch".

After the fixes: rebuilt, all gates re-run (see WEEKLY-KIT.md),
8 cards viewed page by page.

## Retained as-is (with reason)

- P8 note 99 "28 Spätzüge nach Neujahr" mirrors the core note
  "28 late trains after New Year" (post-countdown extra trains).
- "sieben Sätzen" for table-tennis games (notes 58/124) is the correct
  German term for TT sets.
- Freeze `--strict-cjk` rc=1 adjudicated: added CJK is only 德/語
  (badge + footer pairing name); edition CJK charset minus core CJK
  charset is empty. No new target-language text.

## Verdict

Self-proofread round 1 complete, 2 findings fixed, re-gated clean.
Not self-certified FINAL — independent proofread still required.
