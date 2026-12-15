# SYNC-LOG — 2026-w52-fr-ko

- 2026-12-14: built from core-fr FINAL round 3 (core four SHA verified
  start/end, unchanged). French content files byte-identical to core;
  explanation layer Korean native rewrite (309 keys, stem_e frozen).
- svglib: KR CJK face + D2b/D2c/D2d junction guard (it-ko port).
- Fixes during build (in-map only): 6 heads Korean-only (HEAD TOO
  WIDE), 3 heads shortened (occlusion), 5 box titles shortened
  (boxtitle), bridge_dates reworded (wrap orphan), web PDF q85
  (q80 render diff 0.000524 > 0.0005; q85 worst 0.000141).
- Render lock: two LOCK-TIMEOUT waits under contention (900s, then
  claimed at ~45min, 0.2s tight poll, owner.txt, own lock only,
  released). Memory gate available >= 500MB checked (1282MB).
- Gates: freeze baseline 8/8, freeze diff added CJK 2,943 (Hangul +
  U+3000, 0 Hanja), p8 CLEAN 121=121, occlusion 0, boxtitle 0 DEFECT,
  spill 0 SPILL, checks PASS, junction min gap 0.829pt, pdftotext
  print/web identical 49,410 B, TO-FILL 10 verbatim.
- Not published: no insert/commit/push. Awaiting independent proofread.
- 2026-12-15 takeover: round-2 NOT FINAL 2 issues fixed in expl.py
  (팀이 이겼다고; 1,884명), same-class sweep clean, full re-render
  under render lock (MemAvailable 2088MB), web q85 (q80 diff
  0.000524 > 0.0005, q85 0.000141), all gates re-run green,
  8 cards viewed. New SHA in KIT §4. Awaiting independent round 3.
  Not published: no insert/commit/push.
