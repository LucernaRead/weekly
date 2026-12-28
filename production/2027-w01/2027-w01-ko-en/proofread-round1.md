# Builder self-proofread round 1 — 2027-w01-ko-en (not FINAL)

2026-12-28. Full pass over the final build; independent proofread still
required before FINAL.

## What was checked

- All 8 cards viewed page by page: no overflow, overlap, truncation,
  wrong image, footer intrusion, or tofu; English furniture, band/box
  glosses, Note boxes, And-you prompts and answer notes sit cleanly;
  TO-FILL markers (11) in flow; CJK↔Latin boundaries intact
  (`(DDP)의`, `KBL`, `CES는`, `25,000원`).
- All 150 answer keys recomputed against stems/articles/chart:
  P1 dates/prices (8/9/25,000/22/10/7; quiz B/C/A/B); P2 Sohan, lights,
  Seollal, four-day break, matching b/d/c/a; P3 Golden Disc dates,
  Hanoi, 22/11/8/41/3/6, matching c/d/b/a; P4 KBL/V-League matchups,
  past-tense rewrites 열렸어요/모였어요/늦어졌어요/마감됐어요, matching
  b/d/c/a; P5 jeongsi Jan 4–7, three choices, Samsung noon, LG 01:00,
  CLOiD, sentence building; P6 chart 4.58/3.77/1.25, gap 0.81 points,
  prepay Jan 16–Feb 1, saving 23,790 won, true/false 틀리다/맞다/맞다/
  틀리다; P7 -에/-부터/-까지/-회/-팀 (Q110 A unique: 22팀이 나와요);
  P8 timeline/general/reading/sentence-building/translation/matching
  b/c/d/a/dialogue/writing model 154 chars in printed 150–200 range.
  Keys identical to core except Q137–139 (English) per p8 compare
  keydiff=[137,138,139], CLEAN, noted 150/150.
- English explanation layer read in full (glosses, notes, furniture,
  quote translations, clinic/pattern/letter notes, ABSTRACT): no
  mistranslation found; proper names romanised consistently
  (Hongcheon/Pyeongchang/Hwacheon/Gwanghwamun/Cheonggyecheon/Seollal/
  Sohan/Daehan/Golden Disc/jeongsi).
- Dates/weekdays verified `date -d` Asia/Seoul: Jan 4 Mon – Jan 10 Sun,
  Jan 15 Fri, Jan 16 Sat, Jan 20 Wed, Jan 31 Sun, Feb 1 Mon, Feb 5 Fri,
  Feb 7 Sun, Feb 9 Tue.
- Mechanical gates re-run on final build: run.py TOTAL 150 zero
  warnings; freeze baseline 8/8, diff added CJK 5 (P7 quoted Korean in
  English notes, legitimate); occlusion 0 flags; boxtitle 0 DEFECT;
  spill 0 SPILL; check_core/check_gloss gloss fails 0, P7 quotes 8/8
  verbatim, orphan 0; pdftotext print=web byte-identical 50,386 B;
  raster diff print max 0.000081, web max 0.000303 (≤0.0005);
  Han ideographs 0, leakage scan 0 hits, TO-FILL 11.

## Fixes applied during build

- None after first full build: zero warnings and zero gate flags on the
  first complete run; no gloss shortening needed.

## Remaining

- Independent full proofread (fresh round) required for FINAL.
- Q140 EN→KO direction change flagged for coordinator (parallel to
  W53 ko-en).
- TO-FILL items (10) to be filled at their due dates by the sweep.
