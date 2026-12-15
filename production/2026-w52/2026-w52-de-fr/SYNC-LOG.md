# SYNC-LOG — 2026-w52-de-fr

- 2026-12-14: copied FINAL core-de (round 4) to edition dir; core four
  SHA recomputed and matched dispatch (see WEEKLY-KIT.md).
- Applied scratch map.json (91 rules / 286 replacements, two-phase
  count-verified) translating only the explanation layer to French
  (W51 de-fr conventions); render.py/dump_reg.py PDF/text names,
  render_serial.py stale VOL8 name fixed to VOL9-de-fr.
- verify.py adapted to French furniture + registry-freeze block.
- Fix1: P7 NOCH EIN WORT shortened (spill_sweep 1 SPILL -> 0).
- Gates: verify rc=0, freeze baseline 8/8, freeze diff added CJK only
  U+3000 x6, p8 CLEAN keydiff=[], occlusion 0 flags, boxtitle
  0 DEFECT, spill 0 SPILL, pdftotext print=web 45,706 B identical,
  flate_to_jpeg q80 render diff print 0.000049 / web 0.000293.
- Rendered under shared lock (owner w52-fanout-de-fr, available
  2460 MB at claim), released own lock only.
- Deliverables + SHA in WEEKLY-KIT.md. Self-check proofread-round1.md
  (not FINAL). No insert/commit/push; index.json untouched.
