# Proofread — round 1 (self) — 2026-w51-zh-cn-pt

Self proofread by the fan-out builder, 2026-12-08. This is a full self
read, **not** a FINAL certification — an independent proofreading round is
the coordinator's job.

## What was read

- All 8 cards viewed as rendered PNGs (build 3: P1–P8; build 4: P1 + P8
  re-viewed — the only pages fix3 changed; P2–P7 inputs byte-identical
  to build 3).
- Registry vs core registry (150/150 keys).
- Printed P8 keys parsed from the rendered print PDF (150/150).
- Key-in-article check for all 69 完成句子 items.
- Systematic scan for untranslated English: every SVG text string common
  to core and edition, plus every registry note identical to core.
- P8 true last-line baseline (SVG + PDF cross-check), font minima,
  D2 junction-gap measurement.

## Findings

Two findings, both fixed in fix3 and re-verified on build 4:

1. **Q71 P8 note left in English** (content56.py:96): "3.47 million people
   signed up." → "3,47 milhões inscreveram-se." The map had translated
   the sibling notes (lines 86, 211, 237) but missed this one. Fixed;
   the P8 line stays one line, flow end unchanged (2506.4).
2. **P1 calendar "Press time" note left in English** (content12.py:96):
   reader-facing para → "Fecho: 7 de dezembro. Finais de esports até 13
   de dezembro; abertura do Mundo de Gelo e Neve por confirmar —
   resultados antes do fecho. Horas de Pequim." Wrap simulated with the
   builder's own font metrics (simulation reproduces the English breaks
   exactly): 4 lines, inside the fixed 770px box, last baseline 1339.3.
   Re-viewed on the build-4 card: clean.

No other untranslated English sentences exist: all other English strings
common to core and edition are kept furniture (bilingual English halves,
TO-FILL press lines, photo credits, pinyin fragments, numbers/proper
nouns), per the translation scope in WEEKLY-KIT.md.

## Spot checks (visual, all 8 cards)

- P1: masthead/kicker/badge, 预售 sentence one line clear of the rule,
  PT calendar note inside its box, photo + caption, quiz Q7–Q10,
  footer "Página 1 de 8". Clean.
- P2: band, notes box, photo, "Sabias? Did you know?", "Fala de ti And
  you?", 4 word cards with PT glosses, Q11–Q28. Clean.
- P3: "Datas culturais Culture dates" and "A preencher TO-FILL" fit;
  English TO-FILL instruction kept byte-identical; photo; Q29–Q46. Clean.
- P4: "Datas desportivas Sports dates", "A preencher TO-FILL", "Palavras
  dos jogos Match words" fit; CBA fixtures table; Q47–Q64. Photo
  right-edge crop is core-identical. Clean.
- P5: "Palavras Words of the week", "Datas dos exames Exam dates",
  "A preencher TO-FILL" fit; photo; Q65–Q82. Clean.
- P6: "Pontos da leitura Key points", "Três perguntas Three questions"
  fit; bar chart correct; Q83–Q100. Clean.
- P7: reverted Chinese practice lines present （手搓 / 不烧心 / 大结果）;
  "Estrutura Sentence frame", "Leitores Readers' corner" fit; error
  clinic quotes + corrections in-column; photo attribution in-column,
  tight to the photo; Q101–Q112. Clean.
- P8: exercises A–F (Q113–Q150) with PT instr; model essay + photo;
  answers block with "— Página N —" separators, all 150 keys with PT
  notes, ending "150. ✓Tarefa aberta — modelo acima, na secção F."
  clear of the footer. Clean.

## Numbers (final build 4)

- run.py: TOTAL 150, zero warnings; P8 keys flow ends 2506.4.
- Gates: occlusion 0 flags; boxtitle 0 DEFECT; spill 0 SPILL;
  p8 compare CLEAN; freeze-diff rc=1 (76 added CJK, adjudicated —
  footer furniture + re-segmentation).
- Text layer print vs web: byte-identical, 97,674 B.
- P8 last baseline y=2537.12 (PDF cross-check 2537.07); footer 2624.0.
- Font minima: 9.98pt whole-doc and P8.
- Three-way: (a) 150/150; (b) 150/150 printed keys present (Q150
  open-task pattern explained); (c) 68/69 key-in-article (Q112 split
  across SVG runs in the export; present in the article).
- D2 gaps: 562 spaced junctions, 1 below 4px (0px, core-identical
  artifact, not an eaten space); D3 not needed.

## Conclusion

**CLEAN after fix3.** Two findings found and fixed; all gates green on
the final build; all 8 cards visually checked. Ready for the coordinator's
independent proofreading round. Not self-certified FINAL.
