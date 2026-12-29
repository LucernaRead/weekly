# Proofread round 1 (builder self-check) — 2027-w01-de-ja

Not FINAL. Independent proofreader decides.

## Scope checked
- All Japanese explanation text read in full (text.md kana lines +
  8 cards): masthead/badge, bridges, glosses, vocab boxes, UND SIE
  prompts, instr/type labels, P7 intro/toolbox/clinic/phrase captions,
  answer notes, furniture. Native 敬体, consistent with W53 de-ja.
- German core: source-level changed lines vs core = exactly the
  de-en explanation set; registry n/page/level 150/150 identical,
  key diff only [150] (自由課題), gloss headwords 30/30 in core text.
- All 150 answers spot-checked against registry/core (keys identical
  except 150); chart values P5 55/44/41, P6 8/2/5/1=16; MUSTER 100
  words; weekdays 2027-01-04 Mon … 01-10 Sun via date -d Europe/Berlin.
- TO-FILL 12 items / 18 markers verbatim in text/print/web; no answer
  depends on them.

## Findings
1. P6 chart labels printed 8州/5州 (note-rule overreach into core
   chart strings) — FIXED (fix2.py restores 8/5 Länder), rebuilt,
   gates re-run green, re-rendered under lock, P6 card re-viewed.
2. P8 answer block initially ended y=2579 (flow bottom 2560) —
   shortened 12 Japanese notes (fix1.py); final last baseline
   y=2554.18, clear of footer line 2596.
3. Retained by W53 precedent (not defects): German section heads,
   UND SIE? head, LESERBRIEFE label/invite, Seite N · level tags,
   matching right-hand German definitions, TO-FILL German due text.

## Gates (final build)
run TOTAL 150 zero warnings; verify rc=0; freeze baseline 8/8, diff
added CJK 2,403; p8 CLEAN keydiff=[150]; occlusion 0 flags;
boxtitle 0 DEFECT; spill 0 SPILL; pdftotext print=web byte-identical
46,765 B; pdffonts JP only (no SC), embedded/subset/unicode;
8 cards viewed, no overflow/overlap/footer intrusion.
