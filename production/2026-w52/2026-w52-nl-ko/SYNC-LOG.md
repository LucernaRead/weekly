# SYNC-LOG — W52 nl-ko

- Core: production/2026-w52/core-nl FINAL (proofread-round3-independent,
  zero findings). Four SHA recomputed and matched KIT/dispatch.
- Edition dir did not exist; created fresh by copying core, removing
  core proofread/KIT/PDF/text/ABSTRACT, then applying map.json
  (253 entries, 497 replacements, two-phase count-verified; edition
  sources verified == core sources + map exactly, except svglib).
- svglib: nl-ja build's _measure (kern off), D2 trailing-space fix and
  kinsoku wrap ported, face changed JP -> KR (Noto Serif/Sans CJK KR,
  _kr_index); _D5_READER=cjk kept. No SC/TC/JP face.
- Build fixes: P1 box title shortened (boxtitle +35.7px -> 0);
  P7 col3 glosses shortened (ends 1948 -> 1890, rule at 1937);
  P6 chart caption one line; Q69 note title restored.
- No git operations; index.json untouched; weekly-direct untouched.
- Fix round 2026-12-15 (independent round 1 NOT FINAL x4): text head
  theme, P6 caption anchor 지난해와 비교한, answer-50 note rewrite,
  KIT freeze counts re-measured 2,884/119; clean re-render + all gates
  re-run (FIX-LOG.md). No git operations; weekly-direct untouched.
