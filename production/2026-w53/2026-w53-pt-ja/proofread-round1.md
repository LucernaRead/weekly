# Proofread round 1 (builder self-check) — 2026-w53-pt-ja

NOT FINAL. Builder self-check only; an independent proofreading round
is still required (SOP §8). No self-certification.

## Method
- Read all 8 cards one by one on the final build; P8 answers zoom-checked
  (qc/p8-answers-zoom.png in scratch); P5 re-viewed after fix.
- Registry vs core: keys 150/150 identical, page/level identical;
  p8.py compare CLEAN (note set 150 = core, keydiff=[]).
- Explanation layer read against the Portuguese: furniture (W52 pt-ja
  VOL.9 -> 10), glosses 25 + P1 bridge, bridges, captions, «あなたは？»
  prompts, letter label/disclosure, 150 answer notes, ABSTRACT.
- Dates/weekdays with `date -d` (America/Sao_Paulo): 28 Mon – 3 Sun,
  4 Mon, 5 Tue, 11 Mon, 18 Mon — all Japanese weekday forms match.
- Facts in Japanese layer checked against this issue only: silent
  fireworks = Fortaleza + São Paulo (Salvador not included, incl.
  ABSTRACT); Copacabana 13 palcos / 70+ shows; Mega > R$ 1 bilhão,
  draw 1 Jan 11h; wage R$ 1.743; 42-hour week; derby 29 Dec 20h45.
- Mechanical gates: run.py TOTAL 150 zero warnings; freeze baseline 8/8,
  diff rc 0; occlusion 0; boxtitle 0 DEFECT; spill 0 SPILL; pdftotext
  print/web byte-identical 55,406 B; render diff worst print 0.000102 /
  web 0.000470 (<=0.0005); pdffonts JP only; junction scan both
  directions min gap 0.0 pt, kinsoku 0; .text.md internal semantics 0,
  standalone serif/sans lines 0; TO-FILL 14 markers verbatim, same order.

## Findings fixed during self-check
1. Q134 key had been translated (same string as Q146 note) — restored
   to Portuguese «O feriado é na sexta, 1º.» context-scoped; p8 keydiff
   back to [].
2. P5 «JANEIRO EM NÚMEROS» two fact lines had been translated (same
   strings as Q67/Q68 notes) — restored to Portuguese; changed-line set
   vs core now matches pt-en exactly. Full re-render + gates re-run.

## Retained as-is
- Language-neutral grammar-formula notes (e.g. `eu vou + ver: vou ver`)
  unchanged, as in pt-en.
- Portuguese section/box heads, stems, options, matching definitions,
  error clinic, quotes, model text: frozen core layer.
- TO-FILL placeholders verbatim (14 markers / 13 items); nothing
  pre-written; no answer depends on them.

Conclusion: builder self-pass; ready for independent proofreading.
