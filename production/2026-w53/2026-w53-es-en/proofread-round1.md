# Proofread round 1 (builder self-pass) — La Lucerna VOL.10 es-en (W53)

Scope: full visible text read page by page (2026-w53-es-en.text.md,
1,982 lines), all 8 cards viewed, 150 answers checked against stems,
articles and charts, dates/weekdays verified with `date -d`
(Europe/Madrid), mechanical gates run by the builder. This is a
builder self-pass, NOT a FINAL verdict; independent proofreading is
still required.

## Findings and fixes (all fixed, rebuilt, gates re-run, re-rendered)

1. P2 feature flow overflow: English gloss box 8px over the column
   bottom (FLOW OVERFLOW). Gloss shortened one line; flow now ends
   y=1519/1540, zero warnings.
2. P1 masthead middle line overlapped the date line (occlusion TEXTX
   27px), then after shortening still touched it ink-to-ink on the
   rendered card ("WEEKSEMANA"). Shortened to
   "REAL SPANISH, EVERY WEEK"; card re-checked clean.
3. P1 box title "LA SEMANA EN CIFRAS / In numbers" overran the box
   (boxtitle DEFECT +36.5px). English shortened to "Data"; 0 DEFECT.
4. P7 quote gloss "Monday 28 December is joke day" -> "is the day
   of jokes".

## Checked, no change

- Spanish core layer frozen: freeze baseline 8/8 byte-identical;
  freeze diff added CJK = 8 chars, all U+3000 furniture separators;
  removed no-CJK strings are re-wrapped Spanish fragments and the
  replaced masthead/footer furniture. No CJK ideographs in visible
  text (style_check 0).
- Registry vs core: level/page/type counts identical; key diffs only
  137/138 (translation model answers in English), stems 139/140 in
  English with Spanish keys unchanged, Q150 registry key in English
  (printed note only). p8 compare CLEAN, keydiff=[137, 138].
- Answers 1-150 each agree with stem/article/chart, including
  48=A (40,000 popular cap), 49=C (elite women 19:55), chart items
  83-88 (1,286 / 65 = 5.3% / 18,004 / 28.67 / 3.99 / farmer price),
  93-96 (CPI 4.0 / core 2.6 / flash 30 Dec 9:00 / 0.1 point).
- Sentences of the week: each of the 8 quoted sentences occurs
  exactly twice in the exported text (article + P7), verbatim.
- TO-FILL: 11 slots verbatim from the core (P1x1, P3x2, P4x6, P6x2),
  no results pre-written. Core KIT groups P4 as five; the printed
  count on P4 is six (two in the article, two sidebar boxes, results
  row, table note).
- Dates/weekdays: 28 Dec Mon, 30 Dec Wed, 31 Dec Thu, 1 Jan Fri,
  2 Jan Sat, 3 Jan Sun, 5 Jan Tue, 6 Jan Wed, 7 Jan Thu,
  14 Jan Thu, 25 Jul 2027 Sun — all match the printed text.
- Explanation layer is English throughout (glosses, bridges, box
  glosses, furniture, instructions, answer notes); Spanish captions
  and credits kept as core text, as in W52 es-en. Pairing badge on
  the masthead and footer on all 8 pages. No internal labels on
  reader-facing pages.
- Cards P1-P8 viewed: no overflow, overlap, footer intrusion or
  caption/image mismatch; P6 chart bars match values; P8 answers
  end well above the footer rule (lowest baseline y=2550.4,
  clearance 45.6px).

## Verdict

Builder self-pass complete, zero remaining findings after the fixes
above. Not self-certified FINAL — independent full proofread required
before publication.
