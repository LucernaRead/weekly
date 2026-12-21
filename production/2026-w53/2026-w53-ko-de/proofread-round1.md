# Proofread round 1 — builder self-proofread, 2026-w53-ko-de (VOL.10)

Builder self-proofread only; not FINAL. A fresh full independent
proofreading round is required before any publication.

## Method
- Read the full exported text (2026-w53-ko-de.text.md, 1,143 lines,
  pages 1–8) against the core: Korean target content frozen, German
  explanation layer checked line by line (glosses, furniture, And-you
  prompts, P7 clinic/pattern/letters/quotes, answer notes).
- All 150 answer keys/notes checked against stems, articles and chart
  (registry dump + P8 printed keys; p8.py compare CLEAN, keydiff only
  the three translation keys 137–139).
- Dates/weekdays verified with `TZ='Asia/Seoul' date -d`:
  2026-12-28 Mon, 29 Tue, 30 Wed, 31 Thu, 2027-01-01 Fri, 02 Sat,
  03 Sun, 01-09 Sat, 01-10 Sun, 01-15 Fri, 02-04 Thu, 02-07 Sun —
  all printed weekdays agree.
- Numbers recomputed: chart 21 − 11.5 = 9.5, 21 + 11.5 + 10.5 = 43;
  wage 10,700 − 10,320 = 380 (3.7%), 10,700 × 209 = 2,236,300;
  flu week 50: 48.6 / 1,580 / 20.1; model essay 161 characters
  (printed range 150–200); P7 quotes 8/8 verbatim (check_core).
- TO-FILL: 14 markers printed, one-to-one with the core list and
  dates (2026-12-24 ×1, 12-25 ×1, 12-26 ×1, 12-29 ×2, 12-30 ×1,
  12-31 ×7, 2027-01-01 ×1); no result pre-written.
- Leakage scan: no Han ideographs on reader surfaces; no internal
  labels (slug/SOP/proofread/core) in printed text.
- All 8 cards viewed full size: no overflow, overlap, truncation,
  wrong image, or footer intrusion.

## Findings fixed during the build
1. P5 feature flow overflowed (ended y=1703, bottom 1560): the 띠
   gloss wrapped to 3 lines and pushed a column break. Shortened P5
   glosses (공연/다이어리/띠/투표, And-you prompt); 띠 gloss
   `Frühlingsstart` → `Frühling` brought it to 2 lines, P5 feature
   now ends y=1550, zero FLOW OVERFLOW / HEAD TOO WIDE.
2. check_gloss failed 2 on the -번/-회 gloss (`-번 -mal` parsing);
   headwords written without leading hyphens (`번 Mal (Zähler)`),
   gloss fails 0.
3. German wording fixes after the full read: `Anpfiff` (football
   term) → `Spielbeginn` for the basketball tip-off;
   `Mengenaufsicht` → `Mengenlenkung`; `Aufzeichnen macht jeder
   anders` → `Jeder zeichnet anders auf`; pattern note
   `das Zuerstgetane` → `diese Handlung zuerst`. Whole issue
   rebuilt, re-rendered, all gates re-run green.

## Retained, with reasons
- Q140 is DE→KO ("Von Freitag bis Sonntag sind drei Tage frei. → ___",
  Korean key); Q137–139 are KO→DE with German keys. Parallel to
  ko-en; flagged for the coordinator.
- 입춘 glossed `Frühling` (shortened from Frühlingsbeginn) to keep
  the P5 gloss at 2 lines; flagged for independent proof.
- Freeze diff added CJK = 5 chars on P7 (날/에/기/번/전), all Korean
  words quoted inside German clinic/pattern notes — legitimate
  explanation-layer quotation, adjudicated per brief.
- Korean exercise instructions (glosslines) stay Korean, as in the
  core and ko-en; the German layer is glosses/furniture/notes.
- assets/flu.jpg copied from the core but not printed (core KIT
  notes it is kept pending a coordinator decision); not deleted.

## Conclusion
Builder self-proofread complete, zero remaining findings known to
the builder. Not self-certified FINAL.
