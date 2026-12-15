# SYNC-LOG — 2026-w52-it-zh-cn

- 2026-12-14: fan-out build from core-it (round-3 independent proofread
  FINAL, 0 findings). Core four SHA-256 verified before building, all
  match dispatch: text `ea4a36942ae634ad2b442d0d15a8a26e2c95fb589307e03daf3531b82a97332b`
  (47,151 B); print `83c8c4cae54be971976a5b1046be33df8517908ad6e1e517acbc2e14ff1440c4`
  (428,296 B); web `59f8a14f653346fd7db5ae845ee3247192fb099557a2f8818fde989a9be2d32f`
  (358,207 B); ABSTRACT `1e8f85c09390575be82e24333fce366715d6af0dec6cf3f1f0833a2de79aed07`
  (263 B). TO-FILL markers in core text: 11.
- Copied core to edition dir (no .git/__pycache__/core proofreads/KIT/
  PDFs/text export). Assets byte-identical to core.
- Translation via scratch `map.json` (281 entries) + `apply_map.py`
  two-phase (all counts verified before any write). Explanation layer
  rewritten natively in Simplified Chinese; Italian core layer
  (articles, headlines, stems, keys, tables, TO-FILL text) unchanged.
- `svglib.py`: `_D5_READER = "cjk"` and SC face selection already in
  core; D2 trailing-space fix ported (per-glyph rounded advance,
  W51 it-zh-cn / W52 it-ko D2b form). `bslib4.py`: footer
  `La Lucerna　意大利语周报 VOL.9　正文意大利语　讲解简体中文`,
  page line `第{n}版／共{total}版`, gloss prefix `译注｜` (W51 pattern).
- Build 1: TOTAL 150, zero warnings. Self-check found two Chinese
  punctuation line-starts (P2 bridge `。`, P8 writing bridge `）`);
  both reworded in source + map, build 2 rerun clean, line-start
  scan zero (inherited Italian `·` option line-starts remain, as core).
- No insert/commit/push; index.json untouched. Awaiting independent
  proofread; not FINAL.
- 2026-12-14: independent proofread round 2 NOT FINAL (2 findings:
  entro inclusive deadline in P8 notes 89/91/100/125; Campioni
  mistranslated 冠军歌手 in P3 caption, P8 notes 30/38/118,
  ABSTRACT). Both fixed in explanation layer only, rebuilt and
  re-rendered under lock, all gates re-verified on takeover;
  see FIX-LOG.md. New four SHA in KIT/FIX-LOG. Awaiting fresh
  independent proofread; not FINAL. No insert/commit/push.
