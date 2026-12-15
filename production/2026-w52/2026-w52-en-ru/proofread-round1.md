# Self-proofread round 1 — 2026-w52-en-ru (builder)

Not a FINAL certification. Independent proofreading is assigned separately.

## Scope read in full
- All visible text P1–P8 via the text export (534 records), the Russian
  explanation layer string by string against the English core originals
  (map.json, 165 entries), ABSTRACT.txt, and all 150 registry answers
  against the articles/chart (registry keydiff vs core = [] on
  page/level/key; printed P8 noted set 75/150 = core set, p8 compare
  CLEAN, keydiff=[]).
- Golden sentences: all 8 occur exactly twice in the text export
  (article + P7 list), each attribution in Russian
  («—— Со страницы N этого выпуска.»).
- Dates/weekdays verified with `date -d` (Europe/London): 21 Mon,
  22 Tue, 25 Fri, 26 Sat, 27 Sun, 28 Mon, 31 Thu, Jan 3 Sun,
  Jan 5 Tue, Jan 10 Sun — all match the printed text.
- TO-FILL: 7 markers verbatim (T1×2, T2×2, T3/T4, T5, T6); no answer
  depends on a TO-FILL result. No US-news lead; Boxing Day lead is
  England/Australia/New Zealand/Canada; Melbourne Test is Australia v
  New Zealand (not the Ashes).
- Box titles all present in the text export (RESULTS/NUMBER ONE/
  SCORES/TEST AND RACE/CANADA/DARTS — IN VOL.10, THE CALENDAR,
  CHRISTMAS DAY CLOCK, OH YES IT IS!, BOXING DAY FIXTURES,
  SPEAK UP AT ALLY PALLY, WHY A BLACKOUT?, THREE DECEMBER NUMBERS,
  THE TOOLBOX, WORDS FOR YOUR TEXT, MODEL).

## Defect-class sweep (every occurrence counted, incl. ABSTRACT/golden)
- Deadline/inclusive semantics: Russian layer + ABSTRACT contain
  3× «включительно» (подсчёт по 24 декабря включительно;
  перерыв в дартсе с 24 по 26 декабря включительно;
  чемпионат — по 5 января включительно), week «С 21 ПО 27 ДЕКАБРЯ»,
  answers «страницы 1–8», exclusive «после» 3× (после праздников;
  evening = после 18:00; остатки после… in lexicon sense), start
  inclusive «с VOL.9 / с VOL.10» 2×. No deadline was widened or narrowed.
- Modality (no weakening/strengthening): can → могут победить (1),
  can → может значить (1), can → сможете (1); will → будете /
  произойдёт (3); only if → только если (1); strong modals
  нужно/должен/нельзя/обязан in the Russian layer: 0. «нет прямых
  трансляций» renders "no live football", not a prohibition.
- Russian number format: decimal comma 24,9 (1, in the chart note;
  0 decimal points in the Russian layer), times 15:00/20:00/18:00
  (4 occurrences), ordinals 75-й / 100-й / 3-е лицо (5), durations
  «7 часов 49 минут» / «6 часов 58 минут», «628 морских миль»,
  «24,9 млн», dates in genitive (26 декабря etc.), ABSTRACT
  21–27 декабря 2026 года, 150, A2–B2, страница 8.
- Tense: past simple / present perfect gloss keeps the contrast
  (когда это случилось vs это случилось, и это важно сейчас);
  были первыми (2023/2024), написал (1772), обещал / не поступило
  (by press time), произойдёт (will), present scheduled
  отдыхает / начинается (27 декабря). No tense mistranslation found.
- P7 B1 titles: the en core P7 B1 heads are «WORDS B1 blackout» and
  «GRAMMAR B1 two tenses» — there is no booking/exam title in this
  core (booking words in the frozen English body: booked/book/tickets;
  exam: 0). Cricket Test is rendered Тест (2×, ABSTRACT + note),
  never экзамен (0×); no Russian booking string was introduced (0×).

## Findings during the build (fixed, then re-verified)
1. First build: FLOW OVERFLOW P1-headline (Russian bridge one line too
   long) and P8-keys end y=2625/2560 (Russian notes + Noto Sans width).
   Fixed by shortening the P1 bridge and 26 printed answer notes
   (meaning kept; print-status of every note unchanged — noted set
   stayed 75/150). Rebuild: zero FLOW OVERFLOW / HEAD TOO WIDE /
   BOX TITLE TOO WIDE; P1-headline 1828/1828, P8-keys 2552/2560
   (same end height as the core).
2. Type name Paraphrase translated (Перефразирование) — the German
   sibling could keep the cognate, Russian cannot.

## Cards
All 8 rendered cards visually inspected after the final render
(masthead/kicker/badge fit, Russian glosses/captions/notes, no
overflow/overlap/footer intrusion, P8 keys clear of the footer rule,
images correct). See WEEKLY-KIT.md measurements.

## Conclusion
Zero issues in the final self-proofread round. This is the builder's
self-check only — not FINAL.

## Takeover addendum (2026-12-15)
Re-ran build + all gates on the final SVG (run.py TOTAL 150 zero warnings;
occlusion 0; p8 compare CLEAN 75=75 keydiff=[]; boxtitle 0 DEFECT;
spill 0 SPILL; freeze diff added CJK 9 all U+3000). Card inspection of the
first takeover render found residual Cyrillic word-spacing collapse at
Latin/Cyrillic run boundaries (P1 caption "Boxing Dayяхты"); root cause:
the leading-space branch reset the D2 unkerned advance to kerned width.
Fixed in svglib.py, rebuilt, gates re-run green, re-rendered under the
shared lock. All 8 final cards visually inspected clean, spacing verified
at crop level (P1/P5 captions, P7 Readers' Corner). pdftotext print/web
byte-identical (50,523 B); render diff print worst 0.000187, web worst
0.000293 at q80 (<=0.0005, q85 fallback not needed). Still builder
self-check only — not FINAL.
