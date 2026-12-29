# SYNC-LOG — 2027-w01 es-pt fan-out (VOL.11)

- Core: production/2027-w01/core-es, FINAL proofread-round3-independent
  (full round, zero findings). Core four SHA-256 verified before starting
  and again after the build, all matched:
  text be1c71f8238f647d14d6280e35878346d98a4b89a6fa9029b3920a7cbfe05976 (51,131 B);
  print 7d568f062ac854a046e6f0ce35e160c4200fa408951fe53d80b711de6c41b89c (2,474,576 B);
  web ae987e3ee205de049491b3068f9194dc4b92853603321b744eade2a43e8639d7 (702,615 B);
  ABSTRACT e0fb7a23968bf71b0fec0801b5ee0614e6a7089e4d9b0f52843b6093cd8a2783 (244 B).
  Core untouched.
- Trend: hidden_files/w01/trend-es.md (researched 2026-12-28 for
  2027-01-04–01-10; already written by the core builder, reused as-is).
  Weekdays verified Europe/Madrid `date -d`: Mon 2027-01-04 … Sun 01-10,
  Mon 01-11.
- Method: copied core sources/assets to this dir; explanation layer only
  rewritten in Portuguese via scratch map.json (280 entries, 522
  replacements, longest-first; old strings/counts from the es-en map,
  Portuguese written natively) + apply_map.py (two-phase count
  verification, abort without writing on mismatch). Spanish core layer
  (articles, headlines, stems, keys, model text, captions/credits,
  TO-FILL slots) unchanged except: translation keys 137/138 (Chinese
  model answers -> Portuguese), the two reverse-translation stems
  139/140 (Chinese prompt -> Portuguese, Spanish keys unchanged), and
  Q150 registry key (Chinese -> Portuguese; printed note only, as in
  the core). Exercise type names and instruction labels are Portuguese
  in the registry and on the page (W53 es-pt precedent).
- Layout fixes after first builds (fix1.py/fix2.py, count-asserted):
  P2-feature overflowed (Portuguese box parentheticals wrapped extra
  lines) — shortened six P2 strings, flow back to core 1535/1540;
  boxtitle defects on P3/P5 box titles — "Trilogia" -> "Trio",
  "Semana jovem" -> "Jovens"; "Loteria" -> "Lotaria" (European
  Portuguese) in the P6 band subtitle.
- TO-FILL: 11 slots carried over verbatim (P1x1, P3x1, P4x6, P6x3).
- No insert, no commit, no push, index.json untouched, weekly-direct
  untouched.
- Render: claimed the lock 2026-12-28T15:56:38Z (avail 1,411 MB),
  rc=0, own lock released; print 537,536 B, web 302,356 B after
  flate_to_jpeg q80; pdftotext print/web byte-identical 52,628 B.
  Core-named copies and core proof files moved to scratch
  core-copies-backup/ (not deleted).
