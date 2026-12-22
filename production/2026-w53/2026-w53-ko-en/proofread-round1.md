# Proofread round 1 — builder self-proofread, 2026-w53-ko-en (VOL.10)

Builder self-proofread only; not FINAL. A fresh full independent
proofreading round is required before any publication.

## Method
- Read the full exported text (2026-w53-ko-en.text.md, 1,143 lines,
  pages 1–8) against the core: Korean target content frozen, English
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

## Findings fixed during the build
1. P5 feature flow overflowed into the exercise band (ended y=1703,
   bottom 1560) because the 띠 gloss wrapped to 3 lines and pushed a
   column break. Shortened 12 glosses that wrapped one line longer
   than the core (P2 신정/전망/인파, P3 방송사/부제/약속, P4 영신,
   P5 띠/계획, P6 최저임금/연말정산/대책); rebuilt whole issue,
   P5 feature now ends y=1512, zero FLOW OVERFLOW / HEAD TOO WIDE.
2. Gloss wording tightened for accuracy after the full read
   (신정 = Jan 1, 정하다 = to decide, 예상 = estimate).

## Retained, with reasons
- Q140 is EN→KO ("From Friday to Sunday is a three-day break. → ___",
  Korean key); Q137–139 are KO→EN with English keys. Parallel to
  W52 ko-en; flagged for the coordinator.
- Freeze diff added CJK = 5 chars on P7 (날/에/기/번/전), all Korean
  words quoted inside English clinic/pattern notes — legitimate
  explanation-layer quotation, adjudicated per brief.
- Korean exercise instructions (glosslines) stay Korean, as in the
  core and W52 ko-en; the English layer is glosses/furniture/notes.
- assets/flu.jpg copied from the core but not printed (core KIT
  notes it is kept pending a coordinator decision); not deleted.

## Conclusion
Builder self-proofread complete, zero remaining findings known to
the builder. Not self-certified FINAL.
