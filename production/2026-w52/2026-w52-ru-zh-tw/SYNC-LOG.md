# SYNC-LOG — 2026-w52-ru-zh-tw

- Core: production/2026-w52/core-ru (FINAL, round4 independent). Core four
  SHA verified at takeover, match core KIT: text f8295e32…09f5 (74,591B),
  print 4c965ecf…ae2 (596,250B), web 15ea7954…ba (569,015B),
  ABSTRACT 72a2bceb…dc (700B).
- Predecessor builder killed by restart drain with sources, 8 SVG, text.md,
  ABSTRACT and gate logs on disk; no cards/PDF/KIT/proof. Takeover verified
  progress (source diff symmetric, explanation-only), rebuilt SVG/text from
  source, re-ran all gates, rendered, viewed 8 cards, wrote KIT/proof/this log.
- Translation (predecessor): scratch map.json + two-phase apply_map.py
  (exact-count verify on copies, abort on mismatch). Takeover change:
  ABSTRACT qualifier restored （裝飾將於12月22日完成； 只能記名購票）.
  Russian body frozen throughout.
- Render lock: atomic mkdir claim 2026-12-15T06:33:32Z after 1162s wait,
  MemAvailable 718,100kB (≥500MB gate), own lock released; others' locks
  never touched.
- No insert/commit/push; weekly-direct untouched; index.json untouched.
- Takeover2 (2026-12-15): predecessor's build/cards/PDFs/proof verified
  on disk, only WEEKLY-KIT.md missing. Re-verified core four SHA, edition
  four SHA, pdftotext print=web 63,545B, TO-FILL 19, TC faces, viewed
  8 cards. Measured web q80 render diff under render lock
  (MemAvailable 1,601,228kB, own lock released): max p1 0.000363
  ≤0.0005; P8 min font 9.75pt, last baseline 1918.1pt. Wrote KIT.
  No source/print-surface change; SHA unchanged.

- Round2 fix (2026-12-15): 5 findings + same-class (P1 Q2, 《Ёлки》 gloss)
  fixed in explanation layer only, Russian frozen; full re-render
  print+web q80+8 cards under own render lock (wait 838s, released own),
  gates green (see KIT). New four SHA in KIT. Not FINAL, no
  insert/commit/push.
