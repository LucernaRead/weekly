# SYNC-LOG — 2026-w51-de-zh-cn

Fan-out of FINAL core `core-de` (independent round 5). Sync checked
2026-12-09 against the core registry generated from a scratch copy of
the core sources (`scratch-fanout-de-zh-cn-dec09/core-copy/`; core-de
itself untouched).

- Registry vs core: page / level / key identical **150/150**.
- Types differ legitimately (translated labels: 完形填空 55 / 选择题 52 /
  词语配对 12 / 判断对错 8 / 造句 13 / 改写 4 / 对话 5 / 写作 1).
- Notes (4th arg): 84 of 150 translated (explanation layer); the rest
  kept verbatim. Keys never changed.
- `freeze.py diff` core-svg vs edition-svg: rc=0. Added CJK 1,793 chars;
  added Latin 203 strings, all adjudicated; removed strings are only
  German furniture/instructions. No stems, article text, or keys
  removed or altered. Traditional chars in added CJK: NONE.
- `p8.py compare`: CLEAN (missing=[], extra_count=0, uncertain=[],
  keydiff=[]). All 150 answers identical to core.
- MUSTER: 100 words, text byte-identical to core.
- TO-FILL (6) carried verbatim from core: Handball final + semi
  results, MD14 results, Darts-WM R1 results, Bundesrat Pflege
  decision result, Sachsen-Anhalt vote result, real reader letters.
- No drift: the edition build sources are the de-en donor sources with
  only the English explanation layer mapped to Simplified Chinese
  (`apply_map.py`, 122 string rules + 74 note rules, exact pre-count
  assertions). German core text untouched, one character.
- Re-verified after shipping: `verify.py` run in the edition dir,
  rc=0, registry freeze OK 150/150.
