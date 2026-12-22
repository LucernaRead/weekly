# SYNC-LOG — 2026-w53-it-ko

- 2026-12-22: fan-out built from core-it (round-6 independent
  proofread FINAL, 0 findings; core four SHA verified against core
  KIT §8 before building: text b1adebf2…a2ff9a 50,453 B; print
  85482253…86bc 449,679 B; web a8111222…82ec7 371,943 B;
  ABSTRACT f1ca4158…56f 314 B).
- Explanation layer translated to Korean via scratch map.json +
  apply_map.py (269 entries, 512 replacements, two-phase
  count-verified). Five global-map collisions with core Italian
  text found in builder self-check and fixed with quoted-context
  entries (P1/P7 word box, P2/P4 article paragraphs, Riordina key
  #46); whole issue rebuilt and re-rendered after the last fix.
  Core Italian layer frozen (freeze baseline 8/8; freeze diff
  adjudicated, added CJK all Hangul + U+3000). TO-FILL markers
  preserved: 11. Reader-letters disclosure and VOL.11 rollover
  preserved in Korean. svglib.py from W53 de-ko (KR face only);
  furniture from W52 it-ko + W53 de-ko (no tables.py ko column).
- Build/render (atomic render lock, own lock released) /
  compress (flate q80 + font_dedup print) / export and all gates
  green (see WEEKLY-KIT §6). Deliverable four SHA in WEEKLY-KIT §5.
- Status: built + builder self-checked (proofread-round1.md),
  ready for independent proofread. NOT published (no
  insert/commit/push/index.json).
