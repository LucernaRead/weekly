# SYNC-LOG — 2026-w52-en-ru (builder + takeover)

- Predecessor builder: Russian explanation layer via map.json (165 entries,
  count-verified apply), ABSTRACT.txt Russian single line, text export,
  proofread-round1.md, gates green, first render 2026-12-14.
- Serif Cyrillic routing fix in svglib.py (Noto Serif Medium measurement)
  landed after that render; its re-render driver was killed by restart
  drain before claiming the lock. PDFs/cards on disk were pre-fix.
- Takeover: re-ran run.py (TOTAL 150, zero warnings, P8-keys 2552/2560),
  occlusion 0, p8 compare CLEAN 75=75 keydiff=[], boxtitle 0/0,
  spill 0 SPILL, freeze diff added CJK 9 all U+3000. Rendered under lock
  (claimed 2026-12-15T00:43:40Z avail 1071MB, released own lock).
- Card inspection found residual Cyrillic word-spacing collapse
  ("Boxing Dayяхты" P1 caption, tight "начинается третий" P5,
  "будут появляться" P7): leading-space branch reset the D2 unkerned
  advance to kerned width. Fixed in svglib.py (unkerned advance for any
  run followed by another run; lead branch preserves it), rebuilt,
  gates re-run green.
- Re-render polling drivers SIGTERM-killed several times by runtime
  restarts before claiming (no lock touched); final driver claimed
  2026-12-15T17:57:48Z avail 1376MB, rendered cards/print/web,
  flate_to_jpeg q80 (web diff worst 0.000293 <=0.0005, q85 not needed),
  font_dedup print 977,216 B, released own lock 18:04:32Z.
- pdftotext print/web byte-identical 50,523 B; both PDFs 8 pages;
  all 8 final cards viewed clean incl. spacing crops.
- No insert/commit/push; core, index.json, weekly-direct untouched.
