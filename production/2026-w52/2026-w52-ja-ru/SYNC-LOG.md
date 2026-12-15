# SYNC-LOG — W52 ja-ru (VOL.9)

- 2026-12-14 first builder: copied core-ja, translated explanation
  layer SC→RU via map.json/apply_map.py (scratch-fanout-ja-ru),
  patched svglib.py/bslib4.py for Russian serif/sans routing
  (Noto Serif Medium measurement, JP face for Japanese), built
  8 SVGs, ran gates (freeze baseline 8/8, p8 CLEAN, occlusion 0,
  boxtitle 0 DEFECT, spill 0), exported text.md + ABSTRACT.txt.
  Killed by restart drain while waiting for the render lock;
  cards were still core copies, no PDFs/KIT/proofread produced.
- 2026-12-14 resumed builder (takeover): re-verified core four SHA
  and FINAL round 4; audited existing state (kept, not rebuilt);
  re-ran run.py (TOTAL 150, 8/8 SVG byte-identical); full
  Russian-layer self-proofread found 2 defects (P1 truncated
  source line «…; неточно», P7 «в ночь на 24-е»), fixed in source,
  rebuilt, re-exported text.md, re-ran all gates fresh
  (proofread-round1.md); claimed render lock by atomic mkdir +
  owner.txt after 735,779 tight-poll waits (MemAvailable 967 MB),
  rendered 8 cards + print raw + web-raw, released only own lock;
  print jpeg-passthrough + font-dedup (878,187 B), web flate q80
  (1,519,585 B, diff mean 0.000076 ≤ 0.0005, q85 not needed);
  pdftotext print=web 60,211 B byte-identical; 8 cards visually
  inspected clean.
- Final four SHA recorded in WEEKLY-KIT.md. No insert/commit/push
  performed by builders; weekly-direct untouched.
- 2026-12-15 fix takeover (independent round 1 NOT FINAL, 3 Russian-
  layer findings; predecessor fixer killed by restart drain after
  applying the 3 fixes, rebuilding SVG, passing fix1 gates and
  re-exporting text.md, while waiting for the render lock):
  verified existing state (fixes present in content7.py/content56.py,
  PDFs/cards still pre-fix), same-class sweep clean (disclosure
  completeness, announced scope, numeral government), re-ran run.py
  (TOTAL 150, zero warnings) + text.md export (byte-identical to
  predecessor's) + all gates fresh; claimed render lock by atomic
  mkdir + owner.txt (avail 1,235 MB ≥ 500), rendered 8 cards + print
  raw + web-raw; at release the lock owner had been changed by
  another agent, so it was left untouched (only own lock is ever
  released); print jpeg-passthrough + font-dedup (878,120 B), web
  flate q80 (1,519,537 B, diff mean 0.000076 / max 0.000213
  ≤ 0.0005); pdftotext print = web = raw 60,203 B; JP faces only;
  P7/P8 cards visually clean. New four SHA in WEEKLY-KIT.md.
  No insert/commit/push; weekly-direct untouched.
