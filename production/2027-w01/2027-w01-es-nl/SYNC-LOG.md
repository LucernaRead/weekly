# SYNC-LOG — 2027-w01 es-nl fan-out (VOL.11)

- Core: production/2027-w01/core-es, FINAL proofread-round3-independent
  (full round, zero findings). Core four SHA-256 verified:
  text be1c71f8238f647d14d6280e35878346d98a4b89a6fa9029b3920a7cbfe05976 (51,131 B);
  print 7d568f062ac854a046e6f0ce35e160c4200fa408951fe53d80b711de6c41b89c (2,474,576 B);
  web ae987e3ee205de049491b3068f9194dc4b92853603321b744eade2a43e8639d7 (702,615 B);
  ABSTRACT e0fb7a23968bf71b0fec0801b5ee0614e6a7089e4d9b0f52843b6093cd8a2783 (244 B).
  Core untouched.
- Trend: hidden_files/w01/trend-es.md (core builder, reused as-is).
  Weekdays Europe/Madrid `date -d`: Mon 2027-01-04 … Sun 01-10,
  Mon 01-11, Thu 01-14.
- Method: copied core sources/assets; explanation layer only rewritten
  in Dutch via scratch map.json + apply_map.py (two-phase count
  verification). Spanish core layer unchanged except translation keys
  137/138 and reverse-translation stems 139/140 (Dutch prompt, Spanish
  keys unchanged) and Q150 registry note. Layout fixes in
  proofread-round1.md (P4 bridges lengthened; 6 box titles shortened).
- Resume (2026-12-28): Dutch SVG/text/ABSTRACT were on disk but render
  had never claimed the lock (PDFs/cards/KIT were still core copies).
  Re-ran run.py (TOTAL 150, zero warnings), text re-export identical,
  claimed render lock (avail 3,523 MB), render rc=0, own lock released;
  print 536,500 B, web 301,291 B after flate_to_jpeg q80; pdftotext
  print/web byte-identical 52,987 B. Core-named copies (core PDFs,
  es-es text, FIX-LOG, round2/3 core proof files) moved to scratch
  core-copies-backup/ (not deleted). WEEKLY-KIT.md rewritten for this
  edition; this SYNC-LOG added.
- TO-FILL: 11 slots carried over verbatim (P1x1, P3x1, P4x6, P6x3).
- No insert, no commit, no push, index.json untouched, weekly-direct
  untouched.
