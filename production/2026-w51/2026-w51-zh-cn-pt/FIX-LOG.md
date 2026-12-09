# FIX-LOG — 2026-w51-zh-cn-pt

All fixes applied to the fan-out edition only. Core `core-zh-cn` untouched
(verified: core SHAs unchanged after every build).

## fix1 — head + P8-note shortening (build 1 → build 2)

Build 1: 8 HEAD TOO WIDE warnings + P8 keys FLOW OVERFLOW (flow end 2604.2 > 2560).
19 replacements, each re-measured to 1 wrap line at 13.3pt / 422.5px:

- 8 box heads shortened (PT wording kept, English half kept).
- 11 P8 notes shortened.

Result: build 2 zero warnings, TOTAL 150, P8 keys flow ends 2506.4.

## fix2 — box-title / occlusion regressions (build 2 → build 3)

Gates 1: occlusion 8 flags (5 EDGE + 3 LINEX), boxtitle 11 DEFECT.
Core baseline: 0 flags / 0 DEFECT — all regressions were fan-out.

Root causes:
- 15 PT box titles too long (11 boxtitle defects + 5 EDGE; P3 "Culture dates" in both).
- P1 LINEX: fixed rule at y=1844 (`content12.py:125`); the PT gloss of the
  预售 para wrapped to a 2nd line ("chama-se 预售." y=1846.2) crossing it.

17 replacements:
- 14 box titles shortened, each measured with `boxtitle_check.ink_bbox`
  (same values as the gate, 0.1px); chosen candidates with real slack
  (e.g. "Números　This week in numbers" +33.5, "Datas culturais　Culture
  dates" +41.5, "A preencher　TO-FILL" ×3 +128.3, "Estrutura　Sentence
  frame" +92.5 — zh-tw-pt's exact choice, "Leitores　Readers' corner"
  +111.3). Rejected as too marginal: "Os números" (+2.0), "Canto dos
  leitores" (+1.8), "Calendário cultural" (−8.4), "Calendário desportivo"
  (−30.3), "Calendário dos exames" (−25.5), "Palavras da semana" (−45.2).
- 3 content reverts (map had wrongly translated target-language
  practice/definition lines; English→PT frame kept, Chinese body restored
  byte-identical to core):
  - P1 预售 example sentence.
  - P7 content7.py:27 "One more to practise" line （手搓）.
  - P7 content7.py:43 "Two more words" line （不烧心 / 大结果）.

Result: build 3 gates 2 — occlusion 0 flags, boxtitle 0 DEFECT (56 titles,
563 body lines), spill 0 SPILL, p8 compare CLEAN.

## fix3 — two English strings the map missed (build 3 → build 4)

Found by self-proofread: a systematic scan of SVG text common to core and
edition (plus registry-note comparison) found exactly two untranslated
English sentences. All other common English strings are kept furniture
(bilingual English halves, TO-FILL press lines, photo credits, pinyin
fragments, numbers/proper nouns).

1. Q71 P8 note (content56.py:96): "3.47 million people signed up."
   → "3,47 milhões inscreveram-se." (mirrors the sibling line-86
   translation "3,47 milhões inscreveram-se."). The note prints only in
   the P8 keys list; the P8 line stays one line, flow end unchanged.
2. P1 calendar "Press time" note (content12.py:96): the reader-facing
   English para under the calendar box
   → "Fecho: 7 de dezembro. Finais de esports até 13 de dezembro;
   abertura do Mundo de Gelo e Neve por confirmar — resultados antes do
   fecho. Horas de Pequim."
   Wrap simulated with the builder's own font metrics (simulation
   reproduces the English line breaks exactly): 4 lines, line 1 369.0px
   of 378.5px budget. The calendar box is fixed-height (770, bottom
   1358); the PT note stays 4 lines, last baseline 1339.3, same as core.

Result: build 4 — zero warnings, TOTAL 150, P8 keys flow ends 2506.4;
gates 3 — occlusion 0 flags, boxtitle 0 DEFECT, spill 0 SPILL, p8
compare CLEAN, freeze-diff rc=1 (76 added CJK, same adjudicated pattern
as build 3: footer furniture + re-segmentation; Latin added 516 vs 511
in build 3, +5 = the 4 Press-time lines + the Q71 note line).
