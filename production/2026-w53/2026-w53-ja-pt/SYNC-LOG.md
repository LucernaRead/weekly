# SYNC-LOG — 2026-w53-ja-pt

- 2026-12-22: built from core-ja (four SHA verified before build,
  see WEEKLY-KIT.md). Japanese target layer frozen byte-identical
  (freeze diff --strict-cjk added CJK = 0); explanation layer
  rewritten natively in European Portuguese via map.json
  (235 entries, 479 replacements, count-verified two-phase apply,
  re-applied from fresh core sources on every fix cycle).
- Fix cycles during self-proofread (Portuguese layer only):
  P1 gloss shortened (qualificação) and quiz instruction separator
  changed to em dash, P7 note 109 left side in Portuguese
  (previsão = estimativa do futuro) — freeze strict-cjk 3→0;
  P1 word-of-week gloss shortened — occlusion LINEX 1→0;
  P1 numbers box title shortened (Em números), P2 word-box glosses
  shortened — boxtitle DEFECT 1→0, spill SPILL 2→0.
- TO-FILL: 6 bridges byte-identical to core, same order, not
  pre-written. Fill only from official/mainstream sources after
  the events (see WEEKLY-KIT.md), then full re-proofread.
- Excerpt for publication: donor ja-de frontmatter verbatim,
  exercises=150 (recorded in WEEKLY-KIT.md).
- Not published: no insert, no commit, no push, index.json untouched.
