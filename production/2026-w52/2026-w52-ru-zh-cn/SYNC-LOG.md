# SYNC-LOG — 2026-w52-ru-zh-cn

- Core: production/2026-w52/core-ru (FINAL). Core four SHA verified
  at start, match core KIT: text f8295e32…09f5 (74,591 B), print
  4c965ecf…ae2 (596,250 B), web 15ea7954…ba (569,015 B), ABSTRACT
  72a2bceb…dc (700 B).
- Edition dir was absent; created fresh from core copy (sources +
  assets only, no __pycache__/core PDFs).
- Translation: scratch map.json 330 entries / 516 replacements,
  two-phase apply_map.py (verify counts on copies, abort on mismatch).
  Post-build fixes: 6 over-wide heads shortened, match-note expression
  replaced with plain string, orphan-punctuation shortening,
  boxtitle P3 head shortened. Russian body frozen throughout.
- No insert/commit/push; weekly-direct untouched; index.json untouched.
- Takeover 2026-12-15: svglib.py CJK -kern + kinsoku port, rebuild
  (p5/p7 SVG only), gates re-run RC 0, rendered under lock, 8 cards
  viewed, WEEKLY-KIT.md written with measured SHA. Four SHA:
  text 7cfdc6f0…7282 (68,941 B), print 88502e76…93d (1,044,674 B),
  web 60752bfd…e7 (957,003 B), ABSTRACT 18664fa2…80 (511 B).
