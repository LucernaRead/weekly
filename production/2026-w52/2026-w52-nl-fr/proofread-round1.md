# Self-proofread round 1 — 2026-w52-nl-fr (builder, NOT FINAL)

Full read of the French explanation layer against the frozen Dutch core
(source literals + exported text), all 150 registry notes, furniture,
dates/weekdays (Europe/Amsterdam `date -d`: 21 Mon, 24 Thu, 25 Fri,
26 Sat, 27 Sun, 14 Mon, 15 Tue, 20 Sun, 23 Wed — all match print),
TO-FILL markers, and the 8 rendered cards. Independent proofreading
still required; this round does not certify FINAL.

## Findings fixed during build
1. P1 headline flow overflow (bridge + cijfers box French longer than
Chinese): shortened bridge gloss and box parentheticals. Dutch core
untouched. Flow back to col 2 y=1465/1828, zero warnings.
2. P7 col 3 boxes ended y=2006.5, over the golden-sentences rule
(1937): shortened clinic notes, word gloss and letters disclosure.
Col 3 now ends y=1860.0.
3. P8 keys flow ended y=2565 (bottom 2560): shortened long French
answer notes across pages. Keys now end y=2474/2560.
4. Occlusion COVER/TEXTX on P1 word-of-week gloss (3rd line under the
IN HET KORT box) + boxtitle DEFECT on the cijfers box title:
shortened gloss to two lines; box gloss EN CHIFFRES -> RÉSUMÉ.
Occlusion 0 flags, boxtitle 0 DEFECT after fix.
5. French halfwidth parentheses after Dutch words lacked a leading
space (core fullwidth （） convention): added spaces in P1/P5/P6
boxes; code spacing outside string literals restored and verified
by tokenize + py_compile.

## Checked, retained
- Furniture follows W51 nl-fr: footer keeps 荷兰语周报 + LUCERNA —
HEBDOMADAIRE NÉERLANDAIS, Page {n} sur {total}, gloss prefix
"Note — ", À LA UNE / QUIZ ÉCLAIR / SOMMAIRE / EN BREF, PDF names
Lucerna-VOL9.pdf / Lucerna-VOL9.web.pdf. Remaining Han characters in
the edition are only 荷兰语周报 ×9 (8 footers + masthead) plus the
9 TO-FILL brackets.
- Exercise types/instructions use W51 nl-fr French labels; translation
section re-aimed: 137/138 Dutch stem -> French key, 139/140 French
stem -> Dutch key. Registry keydiff vs core exactly [137, 138].
- Apostrophes: French layer mostly ASCII ', a few typographic’
(l’œuvre, jusqu’au, l’an, s’est, l’Openingsshow); both render with
the D2 trailing-space fix, no eaten spaces observed. Retained.
- "— PAGINA {n} —" separators and "Pagina N" quote refs kept Dutch
(W51 nl-fr precedent). "Tekstmodel: " kept Dutch.
- TO-FILL: 9 printed markers verbatim (T1×1 P1, T2×2 P1+P6, T3×2
P2+P7, T4 P3, T5/T6/T7 P4); nothing invented in their place.
- Answer notes checked against stems/keys; levels/pages/types match
core (A2 47 / B1 71 / B2 32; 10/18/18/18/18/18/12/38; model 92
words).

## Mechanical gates (builder run)
- run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE warnings.
- freeze baseline 8/8 byte-identical; freeze diff added CJK 0.
- p8 compare CLEAN 150/150, keydiff [137, 138].
- occlusion_audit 0 flags (selftest OK); boxtitle 0 DEFECT/0 OBSERVE;
  spill 0 SPILL (70 OBSERVE).
- pdftotext print == web 51,829 B, q80 == raw both; render diff
  print 0.000083 / web 0.000140 (<= 0.0005, q80).
- Both PDFs 8 pages, 1462.5x2025 pts, text layer present; P8 answers
  13.5 SVG units (10.125 pt), last baseline y_svg=2537.3, clearance
  58.7 px to footer rule.

## Cards
All 8 cards viewed full-page after final render: no overflow,
overlap, footer intrusion or caption/photo mismatch; French
explanation layer visually separated (grey sans, Note — prefix);
TO-FILL brackets visible at T1–T7 positions.
