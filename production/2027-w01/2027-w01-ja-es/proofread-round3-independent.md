FINAL — zero findings in this full round (7 TO-FILL preserved by design, not counted as findings per dispatch adjudication)

# Independent proofread round 3 — 2027-w01-ja-es (VOL.11)

Scope: SOP + brief + KIT + FIX-LOG + round-2 report + trend-ja read;
full visible text (text.md 39,251 B) read page by page, all 8 cards
viewed (no overflow/overlap/footer strike; images match captions/
credits Syced/Ocdp/HAGAT hOMSZE/Kelly Sikkema CC0); Spanish layer
checked against the Japanese core (glossed words occur in text, no
non-Spanish explanation residue); ABSTRACT checked (single line,
reader Spanish, vóley/Hanazono placement now correct).

Round-2 fixes 1–8 all verified in extracted PDF text (Higashiyama,
periodo de los adornos, frío menor, títulos seguidos / aspirar a,
tomadas de este número, a más tardar, lengua japonesa, 4.000,
informática); old strings absent (Tōyama, citadas de este, antes de
la fecha, Lengua Japonesa, 4,000 por, 情報 Informática: 0 hits each).

Answers: all 150 rechecked against stems/text/chart (7+2+1=10,
8+2=10, 52+52=104; model text 154 chars as printed; numbering
1–150 continuous, page refs and level badges match). AST ex() key
diff vs core-ja: only translation keys #137–140 + writing key #150
differ (Spanish, expected); levels identical.
Dates/weekdays verified `date -d` Asia/Tokyo: Jan 4 Mon – Jan 11
Mon, Jan 16 Sat, Jan 17 Sun, Jan 23–24 Sat–Sun — all match print.
Promises: 仕事始め lead; 紅白/箱根 TO-FILL bridges present;
reader-letter/best-writing disclosure + deferral to VOL.12 present.
TO-FILL 7 in text.md and PDF, matching KIT list verbatim.

## Mechanical gates (re-run by proofreader)
- freeze.py diff --strict-cjk RC=0, TOTAL added CJK = 0.
- p8.py compare --total 150 RC=0, CLEAN, 150/150 noted,
  missing=[], extra_count=0, keydiff=[137,138,139,140].
- occlusion_audit.py RC=0, selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check.py RC=0, 35 titles, 480 body lines, 0 DEFECT.
- spill_sweep.py RC=0, 35 boxes, 0 SPILL, 121 OBSERVE.
- ja-core-checks.py RC=0, kinsoku [], TO-FILL 7, VOL.11×10,
  VOL.10×0.
- pdftotext print/web byte-identical, 52,706 B each (>0); both
  PDFs 8 pages, 1462.5×2025 pt.
- pdffonts: JP faces only (Noto Sans/Serif CJK JP) + Newsreader +
  UnifrakturMaguntia; no SC face.

## Four SHA (recomputed, match dispatch/KIT exactly)
- text ed395d8e4574aeaca2ed8c142b1eeceb5b176650382377bb40f62e77c19f13b2 (39,251 B)
- print 65126af4f790ba44e0075ef99d5efec15d631bc7b77598db56cb3fa5eb034cb0 (747,530 B)
- web 026a6a640a137f1f33f56f065dd507e1f360c417c5b3f9abcb5e383f306984ce (1,374,430 B)
- ABSTRACT ca89aeac3d58c890e770b74c6d24d4ac67b9fefc7ad72636418bc4c37688beba (346 B)
- core-ja text 1848326c40886be3561bbbfce7aaac926a919a437b09ba22e19cbae69d8cc804 (match)

Not published, no git. Publication still waits on the post-event
TO-FILL fill sweep + re-proofread of the filled text (SOP §8).
