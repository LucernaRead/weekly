# SYNC-LOG — 2027-w01 de-zh-cn fan-out (VOL.11)
- Core core-de FINAL (independent round 3); core four SHA verified before/after:
  text 1da8cb8ec410f05b2cb570114b047eb148cfd18da2f470ed91324ae9fb4e0b90 (44,951 B);
  print f4eb55d859211334d94acd662ed7ba4c1d2ea422296da7b0930b61beb44e42a8 (638,947 B);
  web 6a8c17f5b3b367e3b67c6457ef79594c3e0e71b2e02cce97a5ae8c1ca7458ad9 (352,228 B);
  ABSTRACT 71c1aab40b8de41a877f3b1d557e3ca8460a0dad325c37d6757380332c9306e4 (374 B).
  Core untouched.
- Method: copied core sources+assets; scratch map.json 178 entries, two-phase
  count-asserted apply (392 replacements) translating only the explanation layer
  (glosses with definitions, bridges, instructions, types, answer notes, toolbox,
  clinic notes, captions credits, furniture) into native Simplified Chinese;
  masthead pairing badge「德语正文　简体中文讲解 — 给简体中文读者的版本」+ footer
  pairing on all 8 pages. Core German layer byte-identical otherwise (freeze diff
  adjudicated: added Latin fragments are core terms/keys split by CJK runs, plus
  6 wrap recombinations of core keys with translated notes). Chart value labels
  8/2/5/1个州. No zh-tw consulted, no conversion; Traditional sample chars 0.
- Fonts: _D5_READER=cjk, SC faces (Noto Serif/Sans CJK SC), CJK kern-off
  measurement ported; D2 trailing-space fix already in core, CJK-Latin seams
  card-checked. pdffonts: SC only, no TC.
- TO-FILL 12 items / 18 markers verbatim. No insert/commit/push/index change.
- Build in scratch copy (run.py not run in edition dir); render lock claimed
  under memory gate >=500MB, own lock released.
