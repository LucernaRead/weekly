# Proofread round 1 — 2026-w51-ja-de (self-proofread, 2026-12-07)

Skeptical fresh-eyes read of the rendered product (build 2: print PDF +
web PDF + 8 cards + exported .text.md), by the fan-out builder. Japanese
target content is byte-identical to core-ja (round-3 FINAL); this round
checks the German explanation layer, the layout, and the facts the
German layer states.

## Method

- Full read of the German layer: all 966 German lines of the exported
  `.text.md` (`scratch-fanout-ja-de-dec07/german-lines.txt`), plus the
  German strings in the SVGs.
- All 150 keys: `tools/p8.py` extract 150/150 + compare CLEAN
  (keydiff [137, 138, 139, 140] = P8 E-section translation keys,
  expected, same as W50 ja-de / W51 ja-en).
- Dates verified with `TZ='Asia/Tokyo' date -d`: 2026-12-14 Mon, 12-16
  Wed, 12-17 Thu, 12-18 Fri, 12-19 Sat, 12-20 Sun, 12-23 Wed, 12-24
  Thu — all match the notes (incl. "17日（木）・18日（金）",
  "20日（日）", "23日（水）", "24日（木）").
- Facts re-checked against fresh sources (2026-12-07):
  - VIVANT: opened 4 Dec, 443 screens (65 IMAX); 3-day ¥5.8 bn,
    3.58 m admissions; day-one ¥1.9 bn; all-time opening records
    (Toho via toy-people.com / Kyodo / FilmBunch, 2026-12-07).
    Demon Slayer 3-day ¥5.524 bn (Asia Daily) — "VIVANT beat it by
    ¥280 m" is exact (5.8 − 5.52 = 0.28).
  - Geminids: IMO maximum 14 Dec 14:00 UTC = 23:00 JST on the 14th;
    best night for Asia the night of 14→15; Moon a thin crescent
    setting ~21:00 that evening (AMS, timeanddate, IMO via
    littleastronomy). Core's "14日の夜、23時ごろピーク" is exact.
  - BoJ: meeting Dec 17–18, rate 1.25% → 1.5% (25 bp, third hike of
    the year, decision out Dec 18; "31-year high / highest since
    1995" — 1995→2026 is 31 years), Kyodo report Dec 6 (Reuters /
    Kyodo via TradingView, 2026-12-07). Core's "12月6日に報道" and
    "約31年ぶり" check out.
- Visual: all 8 rendered cards inspected (half-scale overviews +
  full-res crops of P1 masthead / P1 word-of-week / P7 phrases+teaser /
  P8 answer bottom). See "Visual inspection" below.
- Gates re-run after the render (`gates-run3.log`): OVERALL ALL PASS.

## Issues found — 5, all fixed in build 2 and verified in the render

1. "in der Nacht zum 14. Dezember" (P8 answers 6 and 9) — wrong night:
   German "die Nacht zum 14." is the night leading INTO the 14th
   (13→14); the Japanese is the night OF the 14th. Fixed to "in der
   Nacht des 14. Dezember". Verified in the rendered P8 (answers 6
   and 9 both read "…in der Nacht des 14. Dezember ihr Maximum").
2. P7 golden phrase 2 — same error: "Die Geminiden erreichen in der
   Nacht zum Montag, 14. Dezember, ihr Maximum." → "Die Geminiden
   erreichen am Montag, 14. Dezember, nachts ihr Maximum." Verified
   on the rendered P7: one line, correct.
3. Moonlight note (P8 answers 103 and 147) — same error: "Kein
   Mondlicht in der Nacht zum 14." → "Kein Mondlicht in der Nacht
   des 14." Verified on the rendered P8 (147 visible in the bottom
   crop).
4. P8 answer 109 — wrong verb frame: "Mashle spielt Mackenyu Maeda
   in der Hauptrolle" (the film as subject of "spielen") → "In Mashle
   spielt Mackenyu Maeda die Hauptrolle". Verified on the rendered P8.
5. P8 answer 128 — elliptical fragment: "Im Realfilm zu Mashle spielt
   Mackenyu Maeda" → "Der Realfilm zu Mashle: Mackenyu Maeda in der
   Hauptrolle". Verified on the rendered P8.
   ("bis zum" constructions — "bis zum 25. Dezember", "bis zum
   31. Dezember", "Bis 27. Dezember posten" — checked, correct,
   untouched. 0 remaining "in der Nacht zum 14" in the .text.md.)

## Visual inspection (rendered cards, 2026-12-07 ~23:00 UTC)

- P1: masthead VOL.8 第8号, date range 14 (月) ～ 20 (日); banner
  『VIVANT』/ふたご座流星群/日銀; Topmeldung headline; Anm. gloss box;
  "Woche in Zahlen"; "Jetzt üben"; "In dieser Ausgabe" table;
  Wort der Woche para — 「興行収入」… + German line "興行収入 =
  Einnahmen aus dem Kartenverkauf." on ONE line with a clean gap above
  the rule; Blitzquiz 7–10; footer "Seite 1 von 8". Clean.
- P2: 年末のお金と宝くじ — glosses, "Wörter im Dezember" 4 cards,
  "Übungen Seite 2", footer "Seite 2 von 8". Clean.
- P3: 今年の漢字と紅白 — Kiyomizu-dera photo + caption, "今週の文化
  カレンダー", "Jetzt du", 2 TO-FILL boxes (kanji + Kōhaku songs),
  footer "Seite 3 von 8". Clean.
- P4: 高校駅伝とJ1 — "卓球の結果" box, "20日（日）は、駅伝とM-1"
  band, 1 TO-FILL box (ekiden winner), footer "Seite 4 von 8". Clean.
- P5: M-1決勝と若者のことば — mic photo, "M-1の数字" box, "Jetzt
  du", 1 TO-FILL box (M-1 winner), footer "Seite 5 von 8". Clean.
- P6: 日銀と映画の記録 — chart "グラフを読もう" (labels 『VIVANT』
  58億円 / 『鬼滅の刃』無限城編 55.2億円, clear of the bars),
  "今週の数字" box, 1 TO-FILL box (BoJ decision), footer
  "Seite 6 von 8". Clean.
- P7: 3 language columns (A2/B1/B2), Fehlerklinik, Satzmuster,
  Leserecke (3-line German note, fits), "Sätze der Woche" — all 8
  phrases with correct (S. N) refs, incl. the fixed Geminids phrase
  on one line; "Nächste Ausgabe (VOL.9)" teaser ends well above the
  footer hline; footer "Seite 7 von 8". Clean.
- P8: Übungen und Antworten — sections A–H, Zuordnen 141–144,
  photo (Tokyo Tower illumination), "Antworten — nach Seiten
  geordnet" complete through key 150; last baseline y=2535.7 (PDF
  measure, guide 2560), last key "37. タッチ — Hiroshi Inaba singt
  „Touch"" sits clear of the footer rule; fixes 6/9/103/109/128/147
  visible in place; footer "Seite 8 von 8". Clean.

## Not defects (checked, no action)

- P1-geminids flow ends y=2298 vs bottom 2290 — identical in the core
  (verified by running core run.py in a scratch copy); quiz hline at
  2346 leaves 48 px. Pre-existing, Japanese is byte-identical.
- `.text.md` shows answer 22 as "5000 — …": the key "2万5000" is split
  across two SVG `<text>` elements; p8.py compare is CLEAN and the key
  renders whole on the card. Export artefact only.
- D2 junction scan: 61 TOUCHING (raqm < 0) junctions, all adjudicated
  — U+3000-leading gloss runs (true gap ≈ +18 px, the full-width space
  itself is 20.5 px of blank) or frozen core junctions identical in
  the core. Spaced-junction minimum ink gap 3.4 px; 0 zero-width gaps.
- TO-FILL: 5 (P3 ×2, P4 ×1, P5 ×1, P6 ×1) — boxed, unfilled, same as
  the core. Never invented.

## Gate summary (build 2 + render, gates-run3.log)

run.py TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE; freeze repro 8/8;
freeze diff adjudicated (CJK added 12, all re-segmented Japanese);
p8 extract 150/150, compare CLEAN; keydist 64 A24/B23/C17; occlusion
0 flags (0 NEW vs core); boxtitle 0 DEFECT; spill 0; §1.1 0
off-palette; print/web pdftotext 8/8 pages posdiff=0 msdiff=0;
pdftotext plain print = web (52,194 B each, byte-identical); P8
answer-zone min font 9.98 pt; P8 last baseline 2535.7 (guide 2560);
P8 chips A2 9 / B1 24 / B2 2 = core. OVERALL: ALL PASS.

**Verdict: FINAL — 0 issues.**
