# SYNC-LOG — 2026-w53-ko-zh-tw

- 2026-12-22: built from core-ko (round-4 independent FINAL,
  four SHA recomputed and matched before/after). Korean body
  frozen (Hangul multiset per page = core; P8 −안/내 is the
  Q111 note's 안내 → 說明 in the explanation layer).
- Explanation layer authored natively in Traditional Chinese
  (Taiwan usage), not converted from Simplified: scratch
  build_map.py + map.json (291 entries / 489 replacements) +
  apply_map.py two-phase count-verified. Furniture from W52
  ko-zh-tw （韓語週報 / 譯註｜ / 第N頁／共8頁）; excerpt donor
  ko-en. ABSTRACT rewritten natively in Traditional Chinese.
- svglib: KR core + TC reader dual layering (serif_tc/sans_tc,
  TTC index 3), incl. serif Han routing (Q140 stem); D2
  trailing-space fix already in core, boundary retested
  (worst gap −0.76, = core).
- Edition-local path repoints in map (content12/34/56/7/8 OUT,
  render BASE, check_core/check_gloss ED): core-ko →
  2026-w53-ko-zh-tw. Stale core deliverables moved to scratch
  stale-core/, not deleted.
- Rebuilt run.py TOTAL 150 zero warnings; rendered under
  render.lock.d (own lock, MemAvailable 1,472,772 kB),
  webpdf + flate q80 + font_dedup. Gates all green
  (see WEEKLY-KIT.md). TO-FILL 14 carried.
- Not inserted/committed/pushed; index.json untouched.
  Awaiting independent proofread.
