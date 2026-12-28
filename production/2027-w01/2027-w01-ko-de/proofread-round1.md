# Builder self-proofread round 1 — 2027-w01-ko-de (VOL.11), 2026-12-28

Not FINAL. Independent full proofreading still required.

## Scope checked

- Core: round-3 independent FINAL verdict read; four SHA recomputed and
  matched dispatch (text 18286ecc…, print 71892fa6…, web 296d4a5d…,
  ABSTRACT 2ecbed05…). No new core problem found; core untouched.
- German layer read in full (glosses, furniture, band/box heads,
  And-you prompts, P7 clinic/pattern/letter notes, 8 quote translations,
  all 150 answer notes against stems/facts, ABSTRACT). Korean core
  lines in text.md compared against core text.md: all present,
  562 items = core 562, 0 Han ideographs, 0 U+FFFD, TO-FILL 11.
- Dates/weekdays re-verified `TZ='Asia/Seoul' date -d` (Jan 4 Mon –
  Jan 10 Sun; Jan 15 Fri; Jan 16 Sat; Jan 20 Wed; Feb 1 Mon; Feb 5 Fri;
  Feb 7 Sun; Feb 9 Tue) — as printed.
- Arithmetic spot-recomputed: car-tax 4.58/3.77/2.50/1.25, Jan−Mar
  0.81 points, weather 40+40+20=100, 22 = 11+11, model 154 chars
  (printed range 150–200).
- All 8 cards viewed; changed pages P1/P2/P6 re-viewed after fixes.
  No overflow, overlap, truncation, wrong image, footer intrusion.
  D2 CJK↔Latin boundaries intact ((DDP)의, KBL 경기, V리그, CES 2027).

## Findings and fixes (all applied, rebuilt, re-rendered, gates re-run)

1. P2 date-card German `Hongcheon/Pyeongchang: 8. Jan.` was dropped
   from text.md by textmd.py path-slash guard (items 561 vs core 562).
   → `Hongcheon + Pyeongchang: 8. Jan.`; items back to 562.
2. 소한 gloss gave only romanisation `Sohan` (P1/P2) — no meaning.
   → `kleine Kälte`.
3. 대상 gloss `Ziel` misleads in the Seollal-ticket context (P6).
   → `betroffen`.

## Gates (final build)

run.py TOTAL 150 zero warnings; freeze baseline 8/8, diff added CJK 5
(P7 quoted Korean in German notes, adjudicated); p8 extract 150/150,
compare CLEAN keydiff [137,138,139]; occlusion 0 flags; boxtitle
97 titles 0 DEFECT; spill 53 boxes 0 SPILL; check_core/check_gloss
fails 0, P7 quotes 8/8 verbatim, orphan 0; pdftotext print = web
51,164 B byte-identical; raster raw-vs-slim max print 0.000081 /
web 0.000303 (≤0.0005); P8 last answer baseline 1887.41 pt, min font
9.975 pt; fonts Newsreader + Noto Serif/Sans CJK KR +
UnifrakturMaguntia only, no SC face.

## Retained / flagged

- Q140 DE→KO, Q137–139 KO→DE with German keys (parallel to W53 ko-de).
- Answer notes are telegraphic by design (W53 ko-de style).
- TO-FILL 11 printed markers carried from core, wording unchanged.

## Conclusion

Builder self-proofread round 1 complete, zero remaining findings after
the three fixes above. Not self-certified FINAL; ready for independent
proofreading.
