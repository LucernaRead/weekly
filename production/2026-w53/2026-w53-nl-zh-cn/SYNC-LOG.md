# SYNC-LOG — W53 nl-zh-cn

- 2026-12-22: built from FINAL core-nl (round-6 independent, zero
  findings; core four SHA verified at start/end, core unmodified).
  Core explanation layer already Simplified Chinese; changes vs core:
  P1 subtitle + 8 footers furniture pairing (map.json 2 rules), D2
  trailing-space fix ported to svglib.py (1 rule), 3 Chinese gloss
  shortenings for kinsoku wraps (P1 bridge, P1 cijfers, P7 inversion
  bridge) via exec Python replace with count asserts. Zero Dutch text
  change (source diff verified).
- Gates: freeze baseline 8/8 identical; freeze diff added CJK 118
  furniture, added Latin 4 rewrap fragments adjudicated; p8 CLEAN
  150/150 keydiff=[]; occlusion 0; boxtitle 0/0; spill 0 SPILL;
  Chinese kinsoku 0; registry TSV identical to core.
- Render under render.lock.d (MemAvailable 1096 MB), own lock released.
  Print 1,108,969 B (flate q80 + font_dedup), web 832,910 B (q80);
  pdftotext print=web 52,162 B byte-identical; 8 pages both.
- Not published. No git operations; index.json untouched.
