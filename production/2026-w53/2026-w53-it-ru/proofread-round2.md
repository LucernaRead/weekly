# Independent proofread round 2 — 2026-w53-it-ru

Verdict: NOT FINAL

Independent full round (SOP + proofreader brief): all visible text
P1–P8 read on the rendered cards and text export, all 150 answers
rechecked against stems/articles/chart, Russian layer read in full,
8 cards visually inspected, mechanical gates re-run by the
proofreader. One defect class found (below); everything else passed.

## Problems (1 class, 7 confirmed instances, all P8 answer notes)

Serif Cyrillic seam spacing collapses to zero at certain
Latin/Cyrillic run boundaries in the rendered P8 answers, although
the source strings contain the space. Confirmed by enlarged crops
(scratch-proof-it-ru/qc/crop-p8-59.png, crop-p8-135.png,
crop-p8-83.png, crop-p8-99.png):

1. Ex. 55: «ripresa — возобновляется(c)» — no space before «(c)»
   (cf. ex. 52–54, where « (b)/(d)/(a)» are correctly spaced).
   Source: content34.py «ripresa —  возобновляется (c)».
2. Ex. 59: «meglio — bene:неправильная сравнительная степень —
   meglio» — no space after the colon.
   Source: content34.py «bene: неправильная …».
3. Ex. 86: «1 261 (суммадвух разных средних)» — «сумма» and
   «двух» run together (space collapsed).
4. Ex. 90: «Без одобрениявступает esercizio provvisorio» —
   «одобрения» and «вступает» run together.
5. Ex. 103: «A mezzanotte,без «alle»» — no space after the comma.
6. Ex. 133/135/136: dash glued to the following Russian word —
   «…dicembre. –День недели…», «…brindisi? –Вопросначинается с
   «a che ora»» (also «Вопрос»/«начинается» run together),
   «…sabato. –Подлежащее + глагол + день».

This is the same seam class the builder compensated in the 16
match/dialogue notes (round-1 finding 4); the compensation did not
cover these notes. Suggested fix: apply the same compensating-space
treatment (or fix the serif run-advance in svglib.py) to the
affected note strings, re-render the whole issue, then a fresh full
independent proofread round. Do not patch only the 7 instances
without re-checking all P8 seams at enlargement — several other
seams are tight (e.g. ex. 101 «Для дат: il», ex. 138 «род: la»)
though not collapsed.

## Four SHA recomputed — all match builder/KIT

- text 2026-w53-it-ru.text.md: 58,754 B
  195016e61f62e7302095a9415ffe2db5d6d47a6f262e1188c5e7d44e910bcb83
- print Lucerna-VOL10-it-ru.pdf: 740,669 B
  f2f1f5f2ab312cd1679226e9d3aaece8f5f716bd2012e7305cdf3b946c16dce4
- web Lucerna-VOL10-it-ru.web.pdf: 659,954 B
  e519c006ba0b9b3bc6007eca276ed7112349f72b93cf4a67c50740bea629f763
- ABSTRACT.txt: 621 B
  74ae8c33ab58fef23b89775bd873e5fed5fdf8a2640c7a2bc0e2243b4cc6c525

## Mechanical gates re-run by proofreader (all pass)

- occlusion_audit.py svg: 0 flags (selftest OK).
- boxtitle_check.py: 24 titles, 279 body lines, 0 DEFECT/OBSERVE.
- spill_sweep.py: 29 boxes, 0 SPILL (101 OBSERVE, as builder).
- style_check.py: rc=0, P8 min font 9.75 pt, paper #fbfaf6,
  badges 141 (A2 43/B1 68/B2 30), mismatches none, CJK visible 0.
- pdf_edge_scan.py: 8 pages, 0 TOUCH, 0 NEAR.
- p8.py extract: noted set 150/150. p8.py compare vs core:
  CLEAN, missing=[] extra=0 uncertain=[] keydiff=[] — keys 1–149
  identical to core, ex. 150 open-task label in Russian.
- freeze.py diff core-vs-edition: added CJK only U+3000 ×35;
  removed strings are the explanation layer only (plus P6 ≠ line
  re-split); no Italian article/headline/stem/key removed.
- pdftotext print vs web: plain byte-identical (59,903 B),
  -layout byte-identical (124,088 B); 8 pages, 1462.5×2025 pt;
  web fonts embedded/subset/ToUnicode.

## Verified with no findings

- Russian layer: read in full; case/aspect/prepositions correct;
  Russian date/time/number forms («31 декабря», «11:15»,
  «по 31 декабря включительно», «с 16 по 20 февраля включительно»,
  «20 000», «1 388»); «единственно верного ответа нет» present
  (P8 H). No Italian explanation residue: the 26 Italian answer
  notes are verb-formula notes (e.g. «mangiare: noi mangiamo le
  lenticchie»), W52 precedent; remaining Italian is core text,
  quoted terms and gloss word lists, each gloss word occurring in
  its article. Furniture matches shipped W52 it-ru verbatim
  (VOL.9→VOL.10), spot-checked phrase by phrase.
- Answers 1–150 all rechecked: numbering continuous in questions
  and P8 key, page separators «— СТРАНИЦА n —» correct; match sets
  P2 25b/26a/27d/28c, P4 52b/53d/54a/55c, P8 141b/142d/143a/144c
  correct against the Russian definitions; arithmetic
  57,78−33,27=24,51 and 582+679=1 261 correct; model text
  88 words (80–100).
- TO-FILL: 11 occurrences, same order/contexts as core, nothing
  pre-written, no answer depends on a TO-FILL value.
- ABSTRACT.txt: single line, Russian, no ASCII double quotes,
  practice framing («150 упражнений по темам этой недели»),
  A2–B2, facts true to the issue. Excerpt seed verbatim in P1:
  «Giovedì 31 dicembre l'Italia festeggia il Capodanno in piazza.
  A Palermo la Rai trasmette in diretta «L'anno che verrà», con
  Marco Liorni.» exercises=150. No internal semantics on reader
  pages (no week code/TODO/cover).
- Dates/weekdays re-verified with date -d Europe/Rome:
  28 Mon, 29 Tue, 30 Wed, 31 Thu Dec 2026; 1 Fri, 2 Sat, 3 Sun,
  5 Tue, 6 Wed Jan 2027; 16 Tue, 20 Sat Feb 2027 — all as printed.
- 8 cards visually inspected: no overflow, overlap, footer
  intrusion, badge or caption/credit mismatch; P1 IN BREVE, P4
  match, P6/P7 (builder-fixed areas) clean; captions match
  pictures with printed credits. The only visual defects are the
  P8 seam collapses above.

Fix the seam class, re-render, and re-proofread the whole issue;
this round is not a FINAL certification.
