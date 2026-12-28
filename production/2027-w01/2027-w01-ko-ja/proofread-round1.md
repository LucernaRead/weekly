# Builder self-proofread round 1 — 2027-w01-ko-ja (VOL.11), 2026-12-28

Not FINAL. Independent full proofread still required.

## Scope checked

- Core FINAL verified before work: round-3 independent FINAL; core four
  SHA recomputed and matched dispatch (text 18286ecc… 39,915 B; print
  71892fa6… 788,312 B; web 296d4a5d… 1,502,737 B; ABSTRACT 2ecbed05…
  350 B). Core not modified.
- Full visible text read page by page (text.md 562 items + all Japanese
  lines listed and read; P8 answer notes read on card). Korean core
  unchanged except Q137–139 keys / Q140 stem (map-count-verified,
  520 replacements; freeze baseline 8/8, diff adjudicated in KIT).
- 150 answers: keys unchanged from FINAL core except Q137–139
  (Japanese, match P7 quote translations) and Q140 (JA stem, Korean
  key 축제는 금요일부터 일요일까지예요); p8 compare CLEAN,
  keydiff=[137,138,139], noted 150/150. Spot-recomputed chart values
  (4.58/3.77/2.50/1.25, 0.81pt gap, 23,790원) against P6 text.
- Dates/weekdays `date -d` Asia/Seoul: Jan 3 Sun, 4 Mon – 10 Sun,
  15 Fri, 16 Sat, 20 Wed, 31 Sun, Feb 1 Mon, 5 Fri, 7 Sun, 9 Tue —
  all match print. Facts/TO-FILL carried from core unchanged
  (11 markers / 10 items).
- 8/8 cards visually inspected: no overflow/overlap/truncation/footer
  intrusion; images correct with credits; Japanese JP-face glyphs,
  Hangul KR-face, no tofu, no SC glyphs; CJK↔Latin boundaries spaced
  ((DDP)の, KBLは, CESは, 25,000ウォン); kinsoku clean (no line-start
  small kana/closing punctuation seen).
- Gates: run.py TOTAL 150 zero warnings; occlusion 0; boxtitle 0
  DEFECT (after fix below); spill 0; check_gloss/check_core 0 fails,
  P7 quotes 8/8 verbatim; pdftotext print=web=raw byte-identical
  53,647 B; raster diff print 0.000080 / web 0.000305 ≤0.0005;
  P8 last answer baseline 1886.19pt, min font 9.975pt.

## Fixes applied during this round

1. Predecessor translations.py: mojibake `日曜��` → `日曜日`;
   redundant writing glossline shortened.
2. Boxtitle DEFECT ×2 on P2 (今週の生活カレンダー +12.7px,
   旧正月の休みを先に見る +35.7px): titles shortened to
   今週のカレンダー / 旧正月の休み, rebuilt, gate green.

## Remaining

- Zero known issues. Awaiting independent proofread for FINAL.
- Flagged for coordinator: Q140 direction JA→KO (see KIT).
