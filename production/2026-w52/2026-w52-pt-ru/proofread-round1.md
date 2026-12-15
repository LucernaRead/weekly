# Proofread round 1 (builder self-check, NOT FINAL) — 2026-w52-pt-ru

Takeover builder, 2026-12-14. Not a FINAL certification: an independent
round follows per SOP §8.4.

## Scope checked

- All 199 map.json entries read line by line (Portuguese source vs
  Russian replacement, 426 replacements): furniture, gloss prefix
  «Пояснение —», bridges, captions, «А вы?» prompts, exercise
  instructions and type names, all 150 answer-key notes.
- Portuguese core layer frozen: string-multiset audit (content*.py +
  bslib4.py) — 421 replacements, every removed core string is
  furniture/gloss/bridge/instruction/note/caption covered by map.json,
  every added string contains Cyrillic; no article, stem, option or
  key string removed or altered. Registry 150/150, keys unchanged
  (p8 compare CLEAN, keydiff=[]).
- `feriado prolongado` glossed consistently as «длинные выходные»
  (P1 bridge, P7 plan note, P2/P8 answer notes, ABSTRACT).
- Deadline/modal strings identical wherever repeated (map counts:
  «Ответы — на странице 8» ×5, instruction/type names uniform
  infinitive set, answer-note templates uniform).
- Russian number spacing: «44,6 %», «79 %», «R$ 6,00»,
  «1 из 50 063 860», «150 заданий», «86 слов», «11:00» — digit/Cyrillic
  scan of content*.py and ABSTRACT.txt: no glued digit+word pairs.
- Dates/weekdays verified with `date -d`: 21 Mon, 24 Thu, 25 Fri,
  26 Sat, 27 Sun, 31 Thu, 1 Jan 2027 Fri, 4 Jan Mon — all match print.
- TO-FILL exactly 2, verbatim from core (P4 Intercontinental final;
  P4 Liga Portugal 21/22/27 Dec). No TODO/FIXME leakage.
- ABSTRACT.txt: Russian, single line, 669 B, no ASCII double quotes.

## Findings

- Zero findings in the Russian explanation layer; no fixes needed in
  this takeover round. (Predecessor's shorten fixes fix_shorten*.py
  already applied before drain; final run zero warnings.)

## Gates (final SVG)

- run.py rc 0, TOTAL 150 (A2 48 / B1 71 / B2 31; pages
  10/18/18/18/18/18/12/38), zero FLOW OVERFLOW / HEAD TOO WIDE.
- freeze baseline (core): 8/8 byte-identical. freeze diff: added CJK
  = 1 × U+3000 (P1 head-line separator); added Latin strings 273, all
  Russian-layer re-wrap fragments / retained Portuguese terms.
- p8 compare: CLEAN, 150/150 noted, missing=[], extra=0, keydiff=[].
- occlusion_audit: 0 flags (selftest OK; NEW vs core 0).
- boxtitle_check: 0 DEFECT / 0 OBSERVE / 0 marginal (20 titles).
- spill_sweep: 0 SPILL, 64 OBSERVE (same class as core).

## Visual round (final cards)

- First takeover render: collapsed Cyrillic inter-word spaces in
  serif boxes (F1) and P1 head line (F2) — see FIX-LOG.md. Fixed,
  gates re-run green, re-rendered.
- Final render: all 8 cards viewed; spacing clean (head line, serif
  «E VOCÊ?»/word boxes, captions, P8 answer notes); no overflow,
  overlap, truncation or footer intrusion; TO-FILL ×2 visible on P4.
- pdftotext print vs web byte-identical (60,160 B plain, 118,383 B
  -layout); web q80 render diff mean 0.000156 / max 0.000469 ≤ 0.0005.
