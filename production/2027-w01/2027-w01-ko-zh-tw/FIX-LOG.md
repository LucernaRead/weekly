# FIX-LOG — 2027-w01-ko-zh-tw
- 2026-12-28 fix of independent proofread round2 (1 item): P8 answer
  note Q21 「1月4日週一複工」→「1月4日週一開工」 (content12.py:271,
  explanation layer only; Korean core verbatim, zh-cn not referred to).
  Whole-edition rescan for simplified→traditional mis-selections
  (複/復, 曆/歷, 發, 範, 後, 週, 面, 乾/髮/麵/隻/裡/鐘/錶/鬆/餘/徵/髒 etc.
  + simplified glyphs/mainland terms): no other instance; 重複 correct.
- Scratch rebuild (scratch-fix-ko-zh-tw): run.py TOTAL 150 zero
  warnings; render lock claimed avail 1074MB, own lock released;
  flate_to_jpeg q80 + font_dedup (print), flate_to_jpeg q80 (web).
  P1–P7 SVG byte-identical to previous build, only P8 differs.
- Builder full re-proofread: text.md 1145 lines P1–P8 read in full,
  150 answers vs registry/P8, numbers recomputed (23,790; 0.81pp;
  40+40+20=100; 22=11+11), dates date -d Asia/Seoul verified,
  8 cards viewed, TO-FILL 11 markers/10 items unchanged, leakage 0.
- Gates: freeze baseline 8/8, diff added CJK 921 / Hangul 0 / Latin 1;
  p8 compare CLEAN missing=[] extra=0 keydiff=[137,138,139];
  occlusion 0 flags (selftest fired, NEW vs core 0); boxtitle 98
  titles 0 DEFECT/0 OBSERVE; spill 53 boxes 0 SPILL; check_core
  gloss 0 / P7 quotes 8/8 / orphan 0; check_gloss 0; pdftotext
  print=web byte-identical 50,033 B, 8 pages; pdffonts TC+KR, no SC;
  raster raw-vs-slimmed 100dpi max print 0.000081, web 0.000303.
- SHA-256 / bytes after fix:
  - text bad0d685b47590ffffde90aa5ae7f543847d26a2757db102f01fb0479e11025d — 39,993 B (unchanged; key notes not in text.md)
  - print 2774ce4b160834c8ff08444fbc8f72f8ee58a2babcf8365231369e3d371bea63 — 865,870 B
  - web e72c0443d1a5066a62307d0fa2c17d515d2a1712cf28a5705ed3807bc620c30c — 1,583,367 B
  - ABSTRACT 6fb011e9b3d0509868f699f4d2b32a0b87b3fa83ad33f8977f63c8418d5c892b — 350 B (unchanged)
- Not published, no git, not self-certified FINAL; independent
  re-proofread required.
