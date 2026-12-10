# SYNC-LOG — 2026-w51-de-zh-tw

Fan-out of the FINAL de-zh-cn sibling (builder round 1: 0 issues;
independent round 2: FINAL, 0 issues, 2026-12-09), itself a fan-out of
FINAL core `core-de` (independent round 5). Sync checked 2026-12-09
against the core registry generated from a scratch copy of the core
sources (`scratch-fanout-de-zh-tw-dec09/core-copy/`; core-de itself
untouched).

- Registry vs core: page / level / key identical **150/150**.
- Types differ legitimately (translated labels: 完形填空 55 / 選擇題 52 /
  詞語配對 12 / 判斷對錯 8 / 造句 13 / 改寫 4 / 對話 5 / 寫作 1).
- Notes (4th arg): 84 of 150 translated (explanation layer); the rest
  kept verbatim. Keys never changed.
- `freeze.py diff` core-svg vs edition-svg: rc=0. Added CJK 1,793 chars;
  added Latin 203 strings (identical totals to de-zh-cn), all
  adjudicated (0 unmatched removed, 0 unmatched added); removed strings
  are only German furniture/instructions. No stems, article text, or
  keys removed or altered. Simplified chars in added CJK: NONE.
- `p8.py compare`: CLEAN (missing=[], extra_count=0, uncertain=[],
  keydiff=[]). All 150 answers identical to core.
- MUSTER: 100 words, text byte-identical to core.
- TO-FILL (6) carried verbatim from core: Handball final + semi
  results, MD14 results, Darts-WM R1 results, Bundesrat Pflege
  decision result, Sachsen-Anhalt vote result, real reader letters.
- No drift: the edition build sources are the de-zh-cn sibling sources
  with only the Chinese explanation layer mapped to Traditional
  (`build_map.py` OpenCC s2t + Taiwan post-fixes, `apply_map.py`, 162
  map entries / 244 literal replacements, exact pre-count assertions).
  German core text untouched, one character.
- Re-verified after shipping: `verify.py` run in the edition dir,
  rc=0, registry freeze OK 150/150.
- CJK-stripped diff of `.text.md` vs de-zh-cn `.text.md`: only 2 header
  lines differ (slug / language names).
