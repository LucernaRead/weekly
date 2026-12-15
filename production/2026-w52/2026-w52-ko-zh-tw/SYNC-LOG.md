# SYNC-LOG — 2026-w52-ko-zh-tw

- Source: core-ko round-3 FINAL (2026-12-14). Core four SHA recomputed
  before and after work and matched dispatch exactly (text 39,888 B
  cd5d8747…; print 725,160 B 13fff154…; web 1,494,217 B ac66fdc6…;
  ABSTRACT 320 B 491789d0…).
- Korean core layer frozen verbatim: Hangul multiset per page in SVG
  text identical core vs edition (P1 1292, P2 1362, P3 1328, P4 1080,
  P5 1287, P6 1069, P7 1023, P8 1293; diff empty every page).
- Explanation layer rewritten natively in Traditional Chinese (Taiwan
  usage: 國定假日, 哨點監測, 艾蜜莉在巴黎, 滑冰場, 候補預約, 第N頁),
  not converted from the Simplified edition; ko-zh-cn was referenced
  for structure and the defect-class list only. Map: 261 entries /
  357 replacements, count-verified two-phase (scratch `build_map.py`,
  `map.json`, `apply_map.py`), defect-class fixes incorporated in the
  Traditional wording (see WEEKLY-KIT.md). ABSTRACT.txt rewritten
  natively. P7 B1 head is 기간　期間 (period column), per coordinator
  correction 2026-12-14; no 預訂與考試 in any column head.
- svglib.py: dual CJK layering — Korean runs Noto Serif/Sans CJK KR,
  Han explanation runs Noto Serif/Sans CJK TC (TTC KR=1, TC=3); plus
  the unkerned per-char advance fix (CairoSVG draws unkerned; kerned
  measurement under-advances at CJK boundaries). Boundary ink scan:
  worst ink gap -0.17pt over 3,068 boundaries.
- TO-FILL: 7 markers carried verbatim, same dates/order as core.
- Render: lock claimed atomically (MemAvailable 1,354MB at claim),
  own lock released; a service restart killed the first render
  mid-cards, so the full render was re-run under a second claim.
- No insert / commit / push; weekly-direct untouched.
