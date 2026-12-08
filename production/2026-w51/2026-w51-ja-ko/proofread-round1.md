# proofread-round1.md — W51 ja-ko (Korean reader edition)

Independent self-proofread, round 1, on the rendered product.
Method: skeptical fresh-eyes pass. All 150 keys re-derived from the Japanese
sentences (not copied from the core key list). Facts re-checked against fresh
web sources on 2026-12-07. Dates verified with `date -d` (Asia/Tokyo).
All 8 rendered cards visually inspected at 100 dpi (1950×2700 PNGs),
plus 200 dpi crops of the P1 middle column and the P8 answer zone.

## 1. Scope and sources

- Source: `production/2026-w51/core-ja/` (round-3 FINAL, 0 issues).
- Edition: `production/2026-w51/2026-w51-ja-ko/`, build 3 (Fix 1 + Fix 2).
- Korean explanation layer only; all Japanese target content byte-identical
  to the core (AST multiset check: 0 residual literals lost; frozen roles
  byte-identical).

## 2. Facts re-checked against fresh sources (2026-12-07)

- **VIVANT** (Real Sound, Mynavi, Cinema Today, eiga.com, Natalie — all
  2026-12-07): opened Dec 4, 443 cinemas incl. 65 IMAX; day-1 1.18M
  admissions / ¥1.9B; 3-day 3.58M / ¥5.8B; all-time No.1 for a film
  released in Japan, beating Demon Slayer 2025 3-day ¥5.52B.
  Korean notes match: 58억, 443개, 358만, 19억, 55.2억. ✓
- **Geminids** (NAOJ, WeatherNews, tenki.jp): peak Dec 14 ~23:00; moon sets
  ~21:00 on the 14th (no moonlight after); 35–40/hr at 21:00, ~60/hr
  00:00–02:00 on the 15th. Korean notes match. ✓
- **BOJ** (Kyodo, Reuters, Jiji — Dec 6–7): meeting Dec 17–18; policy rate
  1.25% → 1.5% expected; ~31 years since 1995; 3rd rise this year, first
  3-in-a-year in 37 years; Ueda Nagoya speech Nov 30; oil/yen background.
  Korean notes match. ✓
- **M-1** (official site, ORICON, Zakzak — Dec 5–7): final Dec 20 (Sun)
  18:30–22:10; revival 15:00–18:30; 9 finalists + 1 revival = 10 acts;
  prize ¥10M; record 12,663 entries; semi-final Dec 3 (Thu), 31 acts;
  Einstein / Kūzen Meteo / Shinmi first-timers. Korean notes match. ✓
- **Ekiden** Dec 20 in Kyoto: matches the core (round-3 verified). ✓

## 3. Dates verified (`date -d`, Asia/Tokyo)

2026-12-14 Mon, 12-16 Wed, 12-17 Thu, 12-18 Fri, 12-19 Sat, 12-20 Sun,
12-23 Wed, 12-24 Thu, 12-25 Fri, 12-31 Thu, 12-03 Thu, 12-04 Fri,
12-06 Sun, 12-07 Mon, 12-01 Tue, 11-30 Mon. All match the Korean notes'
weekday claims. ✓

## 4. Number audit (digits in every TR source vs Korean value)

12 flags; 11 benign (Chinese-numeral→digit equivalents: 四→4, 两年→2년,
四分之一决赛→8강전, 头奖→1등, 1张→한 장, 每人→1인당, 前十→톱10,
elided second 12月, 头版→1면); 1 real — J1 dropped from the J-League
note (Fix 2, fixed: `J1 20라운드 빅 매치는 고베 대 요코하마 FM이에요`). ✓

## 5. Keys 1–150 re-derived

- A-section (Q1–Q60, vocabulary / fill-in): all re-derived from the
  Japanese sentences; Korean glosses match the tested words. ✓
- B-section (Q61–Q96, grammar): pattern notes verified against sentence
  structure (Q121–Q124 주어+시간+목적어+동사 etc. all match). ✓
- C-section (Q97–Q120, reading): answers follow from the articles. ✓
- D-section (Q121–Q136, sentence building): patterns match. ✓
- E-section (Q137–Q140, translation): re-derived from the Japanese
  sentences — Q137 VIVANT 3-day ¥5.8B exceeded; Q138 kanji announced
  Dec 14; Q139 ekiden Dec 20 in Kyoto; Q140 BOJ meets Dec 17–18.
  All correct Korean translations. ✓
- F-section (Q141–Q150, matching): letters verified — 流星群 c,
  利上げ a, 興行収入 b, 敗者復活 d (same as core). ✓
- Single-choice key distribution: 64 single-letter keys A24/B23/C17
  (3-choice A17/B17/C17 + 2-choice A7/B6). No fallback. ✓

## 6. Gates (see WEEKLY-KIT.md §3 for the full table)

- run.py TOTAL 150, 0 overflows. freeze repro 8/8. p8 extract 150/150,
  compare CLEAN (keydiff [137,138,139,140], E stems, expected).
- Occlusion audit 0 flags; spill 0; boxtitle 0 DEFECT/OBSERVE.
- D2: 2572 junctions, 283 spaced, min spaced ink gap 2.4 px
  (`___` blank → Japanese); HAN spaced 102, min 3.7 px; 0 swallowed
  spaces; 0 COLLAPSED. Unspaced min −10.2 px is a frozen Japanese stem
  (`（8` on P7, identical in the core — model artifact on the full-width
  open paren, not an overlap; visually confirmed in §7).
- P8 last baseline y: 2518.7 (guide 2560) — identical to the core value.
- Print/web pdftotext byte-identical (52,602 B each); print/web text
  8/8 pages, 0 position / 0 measurement diffs.

## 7. Visual inspection of all 8 rendered cards (100 dpi + crops)

- **P1**: masthead, band, lead, 3 columns, photo, quiz Q7–Q10, footer
  all clean. Middle-column geminids teaser verified at 200 dpi — no
  truncation (the apparent "公す" in the downscaled view was a
  misread of the Q3–Q6 exercise column). Korean notes render
  correctly (`해설 — 興行収入 = 영화 티켓 판매 수입…`). ✓
- **P2**: article, right rail, 12月のことば cards with Korean glosses,
  exercises A–D (Q11–28), footer. No overflow/overlap. ✓
- **P3**: article, Kiyomizu-dera photo, TO-FILL ×2 boxed and unfilled,
  culture calendar, exercises A–D (Q29–46). The `アナ / ウンサーです`
  split across columns is the core's own flow (byte-identical
  Japanese), not an edition defect. ✓
- **P4**: ekiden / WTT / J1 article, TO-FILL ×1, right rail, "20日は
  駅伝とM-1" band, exercises A–D (Q47–64). ✓
- **P5**: M-1 / マッシュル / 福袋 article, microphone photo, TO-FILL ×1,
  right rail, exercises A–D (Q65–82). ✓
- **P6**: BOJ / film-records article, TO-FILL ×1, chart (VIVANT 58億
  vs 鬼滅 55.2億 — labels clear of bars), exercises A–D (Q83–100). ✓
- **P7**: three language columns (Q101–112), まちがい診療所 with
  Korean notes, 今年の漢字 band, 今週のフレーズ 8 sentence pairs with
  Korean translations, 来週 (VOL.9) teaser band. The `（8` junction
  (`（8面の作文）`) renders with the paren and digit adjacent as
  designed — no overlap visible. ✓
- **P8**: sections A–H (Q113–150), Tokyo Tower photo, Answers appendix
  (답 — 면별로 묶음) 1–150 in 4 columns. 200 dpi crops confirm the
  `VIVANT는` answer lines (1, 2, 7, 121, 137) render cleanly — the
  Korean particle attaches directly to VIVANT with no collision and
  no missing space (no space is intended there). Last line
  "150. ✓ 이 면 H 부분의 모범 글(166자)" ends well above the footer;
  last baseline y=2518.7, inside the 2560 guide. ✓

## 8. TO-FILL (5, all boxed and unfilled)

P3 ×2 (올해의 한자 / 홍백 곡목), P4 ×1 (일본은행 결정 결과),
P5 ×1 (M-1 우승자), P6 ×1 (역전 우승교). None invented. ✓

## 9. Issues found

None. All gates pass; all facts, dates, numbers and keys re-verified;
all 8 cards visually inspected with no overflow, overlap, truncation
or footer crossing.

**Verdict: FINAL — 0 issues.**
