# Self-proofread round 3 — 2026-w51-ja-en (cascade rebuild)

Cascade fix agent: re-fan-out from the FIXED core-ja (round-7 FINAL),
re-render, re-gate, and self-proofread. Read on the rendered cards
(1950×2700 PNGs), all 8 pages, from scratch. The two cascade fixes
were verified in the rendered output, not trusted from the source diff.

## The cascade fixes, verified in print

1. **P1 caption — `映画館の外観。` (was `映画館の客席。`).**
   Read on the rendered P1 card: the caption under the cinema photo
   reads 「映画館の外観。『VIVANT』は、全国443館で公開されました。
   （1面）」. The photo is the ornate pink facade of the Opéra cinema,
   Reims (arched windows, balconies) — an exterior, so 外観 is right
   and 客席 (auditorium seats) was wrong. `客席` occurs 0 times in
   all 8 SVGs and in both rendered PDFs; `映画館の外観` 1× in each.
   No layout shift: the caption is character-count neutral, and the
   P1 card is otherwise identical to build 4 (only p1-hyoushi.svg
   changed; its text layout is unchanged).
2. **P3 Kiyomizu watermark — GONE.**
   The placed P3 photo was viewed at 2× (full photo 844×580 and the
   bottom strip 844×180, the strip where the watermark band sat):
   clean vermilion temple gate — roof, pillars, gate interior — with
   no "REDMI NOTE 13 PRO", no "2026.06.18 06:49", no text anywhere.
   The embedded JPEG in `svg/p3-bunka.svg` hashes to the cropped
   asset SHA-256 `4c0b0ace…b7e6` (960×668), placement unchanged
   (x=1439.5 y=200 w=422.5 h=290). The crop does not cut the subject.

## Full read — all 8 cards

- **P1:** masthead (VOL.8 第8号, 14–20 December 2026), lead
  『VIVANT』 ¥5.8B, "Week in numbers", "Word of the week" one-line
  para with a clean gap above the section rule, theatre photo +
  corrected caption + credit line, quiz 7–10, footer "Lucerna
  JAPANESE WEEKLY VOL.8 Japanese text English explanations" +
  "Page 1 of 8". Clean.
- **P2:** band "Year-end money and the lottery", 数字 box
  ("25日 — 宝くじは12月25日までです" on one line), "December words"
  with English glosses, "Your turn" with English, exercises 11–28.
  Clean.
- **P3:** band "Kanji of the year and Kōhaku", both TO-FILL bridges,
  culture calendar 14 Mon / 17 Thu / 18 Fri / 19 Sat / 20 Sun /
  23 Wed, Kiyomizu photo (watermark gone, see above), caption
  「清水寺の朝の風景。」 correct, exercises 29–46. The P3
  "CUTIE / STREET" break falls between the two words of the group
  name (normal line breaking, per the core round-2 note). Clean.
- **P4:** band "The high-school ekiden and the J1", TO-FILL,
  "20日（日）は、駅伝とM-1" strip, table-tennis note, exercises
  47–64. Clean.
- **P5:** band "The M-1 final and young people's words", TO-FILL,
  microphone photo with correct caption
  「マイク。M-1の決勝は、12月20日です。」, exercises 65–82,
  ex. 71 key unchanged. Clean.
- **P6:** band "The Bank of Japan and film records", TO-FILL,
  『VIVANT』 whole mid-line in the middle column ("…の助走です。
  『VIVANT』の記録更新の続報が出続ける見込みです。"), chart
  (58億円 vs 55.2億円 with the Chiikawa caveat), clear gap between
  the feature end and the 「グラフを読もう」 heading, exercises
  83–100. Clean.
- **P7:** A2/B1/B2 columns, error clinic with English, frame
  ("Pattern: go and see …."), readers' corner with the shortened
  English letter note ("An editor's example letter, not a real one.
  Nothing arrived; both in VOL.9. New theme: "My kanji of the
  year"."), 8 golden phrases all with "(p. N)" refs — phrases 7–8
  read "(p. 7)" (Fix 4 holds), VOL.9 teaser clear of the footer
  (teaser ends 2553.94, exactly the core value). Exercises 101–112.
  Clean.
- **P8:** 150 answers with English notes; E-section keys 137–140
  match the P7 quotes verbatim; model text (166 characters);
  Tokyo Tower photo with correct caption; last content baseline
  2514.92 (true SVG `<text y>`, footer at 2624 excluded), inside
  the 2560 guide. Exercises 113–150. Clean.

Exercise numbering spot-checked end to end: P1 7–10, P2 11–28,
P3 29–46, P4 47–64, P5 65–82, P6 83–100, P7 101–112, P8 113–150 —
all present, in order, no gaps or duplicates. Weekday/date pairings
re-checked with `date -d` (Asia/Tokyo): 14 December Monday,
17 Thursday, 18 Friday, 19 Saturday, 20 Sunday, 23 Wednesday,
24 Thursday, 31 Thursday — all as printed.

## Gates (re-run after the cascade render, `cascade-gates.log`)

17/17 PASS: run log clean (TOTAL 150, 0 warnings); freeze repro
8/8; freeze diff CJK 22 / Latin 422 (identical to the adjudicated
build-4 baseline); p8 extract 150/150, compare CLEAN (keydiff
[137–140], expected E-section stems); key distribution 64
(A24/B23/C17); print/web text 8/8 pages posdiff=0 msdiff=0;
pdftotext print = web (51,331 B each); P8 answer-zone min font
9.98 pt; P8 last baseline 2514.92 (SVG `<text y>`); P8 chips
A2 9 / B1 24 / B2 2 = core; §1.1 SVG audit clean; spill 0 SPILL;
occlusion 0 flags (0 new vs core); boxtitle 0 DEFECT;
ja-core-checks PASS; ja-core-bandscan PASS.

## Issues

None.

**Verdict: FINAL — 0 issues.**
