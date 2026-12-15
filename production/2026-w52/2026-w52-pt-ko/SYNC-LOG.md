# SYNC-LOG — 2026-w52-pt-ko

- Built 2026-12-14 by the pt-ko fan-out builder from
  `/home/hatch/workspace/weekly-git/production/2026-w52/core-pt/`
  (round-3 independent FINAL). No insert, no commit, no push, no
  index.json change; `/home/hatch/workspace/weekly-direct` untouched.
- Core four SHA re-verified before work, exact match with dispatch:
  text `9becced3ab6fad5d721184995cbdb2eb24cf06545864113dd6c4624e951138d0`
  (51,695 B), print
  `ee624410e9011675b0d3207d9fcb9e3c23f7cc6589af3fb8f125ff01394d6f06`
  (960,965 B), web
  `19e2a5495686fea6424cc32dfd27bb1aec6be214659307aff836eae4d2f4c1a0`
  (400,870 B), ABSTRACT
  `76ad746eb882d9a8f3d1ba0b51ab599c25804ebe9404e5a8315cf6b9a148725d`
  (407 B).
- Method: copied core sources/assets; translated only the explanation
  layer to Korean via scratch `map-ko.json` (200 entries, 427
  replacements, two-phase apply with count verification; old-string
  inventory from the pt-ja fan-out map plus the `Vamos praticar` head
  its takeover fix caught). Portuguese target content byte-identical:
  registry keys 150/150 same strings as core, P8 keydiff=[].
- `svglib.py`: CJK face SC → KR (`_kr_index`, Noto Serif/Sans CJK KR),
  CJK `-kern` measurement and closing-punctuation wrap guard ported
  from pt-ja. `bslib4.py` furniture Korean (footer pairing
  본문은 포르투갈어 / 해설은 한국어, page line 제 n 면 / 총 8 면,
  gloss prefix 해설 —), following W51 pt-ko.
- `feriado prolongado` = 연휴 throughout the Korean layer: P1 gloss,
  P7 B1 bridge, P2 Q13 search note, P8 Q116 answer note, ABSTRACT
  (text.md 연휴 ×4 + ABSTRACT ×1; 긴 주말 ×0). Core Portuguese
  occurrences (articles, P7 A2 paragraph, Q116 stem) frozen verbatim.
- TO-FILL ×2 carried verbatim from core (P4 Intercontinental final
  result; P4 Liga Portugal results 21/22/27 December).
- Scratch:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-pt-ko/`
  (gen_map.py, map-ko.json, apply_map.py, export_text.py,
  render_locked.py, junction_scan.py, gate/render logs, registry.tsv).
- Takeover 2026-12-15: first builder drained on render lock (no PDFs/
  KIT/proofread, stale cards). Takeover fixed 9 Korean-layer items
  (FIX-LOG.md), rebuilt TOTAL 150, all gates green, rendered print+web
  (q80, worst diff 0.000469) + 8 cards under shared lock, wrote
  WEEKLY-KIT.md + proofread-round1.md (self-check, NOT FINAL).
  Four SHA: text fe58fd60c9f73a397934b919af2397725699208cdc8378def1f90bca078dbfa2
  (54,348 B), print ca72522c4c152ff05a5890c4a1f4d08c1111e10f65d6fe82f89f171a762203a6
  (1,026,923 B), web 131493744f6b5943ca67b97127de23da8bab444dc1996e95853155ddc87a0166
  (777,538 B), ABSTRACT 1cfc7d844f0cea217b5d89d1235cf7add436b93e107736fc13ff11ddec09b5b4
  (560 B). Still no insert/commit/push/index.json.
