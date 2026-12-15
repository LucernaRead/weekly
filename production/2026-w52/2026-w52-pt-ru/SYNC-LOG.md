# SYNC LOG — 2026-w52-pt-ru (fan-out from core-pt, VOL.9)

- Core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-pt/`
  (round-3 independent FINAL, whole round zero findings; core not modified).
- Core four SHA re-verified 2026-12-14 before takeover work:
  - text `9becced3ab6fad5d721184995cbdb2eb24cf06545864113dd6c4624e951138d0`
  - print `ee624410e9011675b0d3207d9fcb9e3c23f7cc6589af3fb8f125ff01394d6f06`
  - web `19e2a5495686fea6424cc32dfd27bb1aec6be214659307aff836eae4d2f4c1a0`
  - ABSTRACT `76ad746eb882d9a8f3d1ba0b51ab599c25804ebe9404e5a8315cf6b9a148725d`
  - TO-FILL: 2 (carried verbatim, see WEEKLY-KIT.md).
- Takeover: previous builder was drained while waiting for the render
  lock (scratch `render.log`/`render2.log`, attempts to 2520, never
  claimed). State inherited: Russian explanation layer complete
  (map.json 199 entries / 426 replacements, two-phase apply),
  `svglib.py` `_D5_READER="ru"` + D2 trailing-space fix, run TOTAL 150,
  p8/occlusion/boxtitle/spill gates green, ABSTRACT.txt written.
  Cards/PDFs were still core copies — re-rendered in this takeover.
- Takeover re-verification: run.py rc 0, TOTAL 150, zero warnings;
  string-multiset audit core vs edition (content*.py + bslib4.py):
  421 string replacements, every removed core string covered by
  map.json, every added string contains Cyrillic — Portuguese core
  layer byte-identical, no Portuguese explanation leakage.
- No insert, no commit, no push, no index.json change (per brief).

- Round-2 fix (2026-12-14): core four SHA re-verified before and
  after (unchanged, frozen values in WEEKLY-KIT/SYNC above);
  Portuguese core layer untouched, only Russian explanation
  strings + P8 key size 13.5->13.2 px changed. TO-FILL 2 verbatim.
  No insert, no commit, no push, no index.json change.
