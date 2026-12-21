# SYNC-LOG — W53 es-en fan-out (VOL.10)

- Core: production/2026-w53/core-es, FINAL proofread-round6-independent
  (full round, zero findings). Core four SHA-256 verified before starting:
  text d4e937a0a0d109f972ad16dbed5f4562b83ccd6772f33c363b5b2b6a3cb8d58f (51,241 B);
  print 27a784aaa089b18b1f5bc589abf5a64b8174de3803c0899ca9fa7722c671d361 (2,087,228 B);
  web aef7041d6d0e9ff646b8a7f5885e02b9e8e43cdbfb518fb2dc1e8b08e5de13cd (675,636 B);
  ABSTRACT 14518432373d90e7f7579b2b70b1462fc87e3d977d214b808955f297cd6361ac (270 B).
  All four matched on re-hash; core untouched.
- Method: copied core sources/assets to this dir; explanation layer only
  rewritten in English via scratch map.json (285 entries) + apply_map.py
  (two-phase count verification, abort without writing on mismatch).
  Spanish core layer (articles, headlines, stems, keys, model text,
  captions/credits, TO-FILL slots) byte-identical except:
  translation keys 137/138 (Chinese model answers -> English), the two
  reverse-translation stems 139/140 (Chinese prompt -> English, Spanish
  keys unchanged), and Q150 registry key (Chinese -> English; printed
  note only, as in the core).
- Layout fixes after first build (English wider than Chinese):
  P2 gloss shortened one line (FLOW OVERFLOW cleared);
  P1 masthead middle line shortened (occlusion TEXTX vs date line);
  P1 box title "LA SEMANA EN CIFRAS / Data" (boxtitle DEFECT cleared).
  Masthead label spacing 11.5 -> 6.5 (W52 es-en precedent).
- TO-FILL: 11 slots carried over verbatim (P1x1, P3x2, P4x6, P6x2;
  core KIT groups P4 as five, the printed count on P4 is six).
- No insert, no commit, no push, index.json untouched.
- Fix round after card review: P1 top middle line shortened again
  ("REAL SPANISH, EVERY WEEK"; the longer line touched the date line
  ink-to-ink on the rendered card though occlusion read 0), P7 quote
  gloss "is the day of jokes". Rebuilt, all gates re-run, re-rendered
  under the lock (two earlier render waits lost to contention/timeout
  and one driver was SIGTERMed while waiting; no other lock touched).
