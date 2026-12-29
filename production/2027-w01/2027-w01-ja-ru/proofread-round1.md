# Proofread round 1 (builder self-proofread) — 2027-w01 ja-ru, VOL.11

Not FINAL. Independent proofread required (SOP §8); 7 TO-FILL
bridges pending post-event fill + full re-proofread.

## Scope checked

- Full Russian explanation layer read (glosses, furniture, band
  subtitles, instructions, error-clinic notes, reader-letter
  disclosure, golden-phrase translations, P8 answer notes) against
  the Japanese core; every gloss headword occurs in the body text.
- All 150 answer keys re-checked against the core registry:
  identical except Q137–140 translation keys, re-aimed at Russian
  (reverse-translation stems remain Japanese per W53 precedent);
  notes match core facts (dates, counts 104/51/48, 36–15, chart
  7/2/1 of 10 municipalities, born 2006-04-02–2007-04-01).
- Dates/weekdays verified `date -d` Asia/Tokyo: Jan 4 Mon, 5 Tue,
  6 Wed, 7 Thu, 8 Fri, 9 Sat, 10 Sun, 11 Mon, 16 Sat, 17 Sun,
  23 Sat, 24 Sun — all match Russian notes.
- Masthead pairing badge 日本語版 VOL.11 visible; footer pairing
  `Текст на японском — Пояснения на русском` on all 8 pages.
- 8 cards viewed full-size page by page: no overflow, overlap,
  footer intrusion, clipped box titles, or Cyrillic spacing
  collapse; images and credits as core.

## Findings and fixes

1. P4 FLOW OVERFLOW (numbers box past feature bottom) — P4 gloss
   shortened to two lines (連覇 pair dropped; explained in side
   box + note #57); re-run zero warnings. Written back into the
   translation map.
2. Transliteration normalized before build: Тоин (not Тооин),
   Сёкан, спорткомплекс «Токио тайикукан» for 東京体育館.

No other findings in this round. Gates: run TOTAL 150 zero
warnings; freeze baseline 8/8, diff --strict-cjk added CJK 0;
p8 CLEAN 150/150 keydiff [137–140]; occlusion 0; boxtitle
0 DEFECT; spill 0; pdftotext print=web 61,222 B byte-identical;
pdffonts JP only, no SC; TO-FILL=7.
