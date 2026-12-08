# Proofread round 1 — 2026-w51-ja-es (self-proofread, 2026-12-07)

Builder's own round 1 on the rendered product (cards PNG + print/web PDFs).
Core `core-ja` is round-3 independent proofread FINAL, 0 issues; this round
checks the fan-out layer (Spanish explanations, keys, layout) with fresh eyes.

## Method

- Read all 8 rendered cards visually (1950×2700 PNGs), top to bottom.
- Re-checked every date with `TZ='Asia/Tokyo' date -d` (see §2).
- Extracted all 150 answer lines from the web PDF text layer and checked each
  key against its question stem + options and the article facts.
- Verified the 5 TO-FILL slots are boxed and unfilled.
- Checked the D2 cross-script junctions on the SVG + visually in the gloss boxes.

## 1. Dates (all verified with `date -d`, Asia/Tokyo)

| Date | Weekday claimed | Verified |
|---|---|---|
| 2026-12-14 | 月 (Mon) — Geminids peak, kanji announcement | Monday ✓ |
| 2026-12-16 | 水 (Wed) — J1 postponed matches | Wednesday ✓ |
| 2026-12-17 | 木 (Thu) — BOJ meeting starts | Thursday ✓ |
| 2026-12-18 | 金 (Fri) — BOJ decision out | Friday ✓ |
| 2026-12-19 | 土 (Sat) — J1 matchday 20 | Saturday ✓ |
| 2026-12-20 | 日 (Sun) — ekiden + M-1 final | Sunday ✓ |
| 2026-12-23 | 水 (Wed) — Emperor's Cup QF | Wednesday ✓ |
| 2026-12-24 | 木 (Thu) — Japan Figure Skating opens | Thursday ✓ |
| 2026-12-25 | 金 (Fri) — year-end jumbo ends | Friday ✓ |
| 2026-12-27 | 日 (Sun) — nengajo deadline (no weekday claimed) | Sunday ✓ |
| 2026-12-31 | 木 (Thu) — Kōhaku, jumbo draw | Thursday ✓ |
| 2027-03-19 | 金 (Fri) — Mashle live-action release | Friday ✓ |

## 2. Facts re-checked (against the core KIT §2 sources, not copied blindly)

- 『VIVANT』: ¥5.8B in 3 days, 443 cinemas, day 1 1.18M / ¥1.9B, 3-day 3.58M;
  beat 2025 『鬼滅の刃 無限城編』 ¥5.52B; drama S2 finale 21.8% Kanto.
  All numbers appear consistently on P1, P6 chart (58 vs 55.2) and Q7–8, Q88–90.
- Geminids: peak ~23:00 Mon Dec 14, moon sets ~21:00, 35–40/hr ~21:00,
  ~60/hr 00:00–02:00 Tue Dec 15. P1/P7 consistent.
- BOJ: meeting Dec 17–18, rate 1.25% → 1.5% policy communicated to government
  (Kyodo Dec 6); Ueda Nov 30 Nagoya speech. P6 consistent; Q98 correctly
  marked × (the hike is not decided, only the policy communicated).
- Kanji of the Year: Mon Dec 14, Kiyomizu-dera, since 1995. P3 consistent.
- Kōhaku: Thu Dec 31, 19:20–23:45, 41 groups + 1 special = 42, 7 debuts,
  special Inaba Hiroshi (B'z) singing 「タッチ」. P3 consistent; Q31 key A (42) ✓.
- M-1: final Sun Dec 20 18:30, 12,663 entries, 9 finalists + 1 revival = 10,
  prize ¥10M. P5 consistent.
- Ekiden: Sun Dec 20, Kyoto, 58 schools, women 10:20 (5 legs, 21.0975 km),
  men 12:30 (7 legs, 42.195 km). P4 consistent; Q49 key B (10:20) ✓.
- Table tennis mixed team World Cup Nov 29–Dec 6 Chengdu, final Japan 1–8 China.
  P4 consistent; Q50 key C (1-8) ✓.
- Year-end jumbo Nov 24–Dec 25, ¥300/ticket, ¥1B incl. front/back,
  ¥1M prizes 1.5× last year, draw Thu Dec 31. P2 consistent.
- Chiikawa: 136 days, 13.26M viewers, ¥19.36B cumulative, 4th weekend ranking.
  P1/P3/P6 consistent; Q91–93 keys ✓.
- Lawson fukubukuro: Dec 1 (Tue) 7:00, ¥2,160 tax incl., official X preview
  1M impressions. P5 consistent; Q69 key A (2160) ✓, Q74 key 100 ✓.
- Mashle live-action: Mackenyu Maeda lead, Fukuda Yuichi director,
  16 additional cast, release Fri Mar 19, 2027. P5 consistent; Q68 key C ✓,
  Q128 key B ✓.

## 3. All 150 keys checked

Every answer line (1–150) from the P8 answer zone was read against its
question stem and options. All 150 keys are correct, including:

- Weekday cloze Q113–120 (A/B/C match the verified weekdays above).
- Q129 (Monday = watch Geminids with family): key C, note matches.
- Q145–148 verb-form cloze: A/B/B/A, each matches the required form
  (見に行く / 始まります / ありません / 見上げましょう).
- E-section translation keys Q137–140 are the Spanish sentences
  (expected: core has Chinese sentences there; keydiff [137–140]).
- Sentence-building Q39–42, Q133–136 keys match the P7 phrase list.
- Matching Q25–28 (c/b/a/d), Q43–46 (c/b/a/d), Q141–144 (c/a/b/d) all correct.
- True/false Q61–64, Q75–78, Q98–100: ×/○ marks match the articles
  (Q61 × ekiden is Dec 20 not 19; Q64 × Japan lost the table-tennis final;
  Q76 × M-1 final is Dec 20 not Dec 3; Q78 × Mashle opens in 2027 not 2026;
  Q98 × the hike is not decided).

## 4. Visual inspection (8 cards)

- P1: masthead, lead, gloss box, numbers box, quiz strip Q7–10, footer all clean.
  The P1 para gloss `興行収入 = la recaudación en taquilla.` is one line; the
  hline below it no longer cuts any glyph (occlusion fix verified by eye).
- P2: gloss boxes, word cards, `Ahora tú` box, exercises Q11–28 all clean.
- P3: Kiyomizu-dera photo + caption, culture calendar, 2 boxed TO-FILLs,
  exercises Q29–46 all clean.
- P4: ekiden/table-tennis/J1 articles, numbers box, 1 boxed TO-FILL,
  exercises Q47–64 all clean.
- P5: microphone photo, M-1/Mashle/Lawson articles, 1 boxed TO-FILL,
  exercises Q65–82 all clean.
- P6: BOJ article, chart (58 vs 55.2 bars, labels clear of bars),
  1 boxed TO-FILL, exercises Q83–100 all clean.
- P7: error clinic (4 cases + Spanish notes), `Estructura` frame title fits
  inside its box, reader letter marked as an editorial example,
  phrase list with correct Spanish translations + page refs,
  `Próximo número (VOL.9)` band, exercises Q101–112 all clean.
- P8: sections A–H, Tokyo Tower photo, answer zone 1–150 complete,
  last key baseline y=2533.9 (guide 2560), model text 166 chars, all clean.

## 5. D2 cross-script junctions

- 1915 junctions scanned; 188 spaced junctions; minimum spaced ink gap
  (mid estimate) 2.4 px — P5 y=1771.5 `___` → `時に始まります。` and
  P8 y=1870.4 `impuestos se llama` → `減税`. 0 zero-width gaps.
- Negative-mid TOUCHING rows are unspaced run-splits where the following run
  begins with U+3000 (verified in SVG: e.g. P2 `solicitar` → `　減税`,
  the full-width space itself is ~20 px of real gap the model misses);
  the same artifact classes exist in the core (42 rows). No real collisions;
  gloss boxes confirmed clean by eye on P1–P7.

## 6. TO-FILL (5, all boxed and unfilled — nothing invented)

1. P3 — 今年の漢字 winning kanji (announced Mon Dec 14).
2. P3 — 紅白曲目発表.
3. P4 — 高校駅伝 winners, men + women (races Sun Dec 20).
4. P5 — M-1 winner (final Sun Dec 20, 18:30).
5. P6 — 日銀 decision result (meeting Dec 17–18).

## 7. Spanish layer

- All glosses, instructions, answer notes, F-MAIL and section headers are in
  Spanish; no Chinese explanation strings remain (verified by grep on TR sources).
- No ASCII double quotes in any translation value or in ABSTRACT.txt.
- No internal labels / week codes / language codes on reader-facing pages.

## Issues found

None.

**Verdict: FINAL — 0 issues.**
