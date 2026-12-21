# SYNC-LOG — W53 es-fr fan-out (VOL.10)

- Core: production/2026-w53/core-es, independent round6 verdict FINAL.
  Core four SHA-256 verified against KIT before starting: text
  d4e937a0a0d109f972ad16dbed5f4562b83ccd6772f33c363b5b2b6a3cb8d58f
  (51,241 B); print
  27a784aaa089b18b1f5bc589abf5a64b8174de3803c0899ca9fa7722c671d361
  (2,087,228 B); web
  aef7041d6d0e9ff646b8a7f5885e02b9e8e43cdbfb518fb2dc1e8b08e5de13cd
  (675,636 B); ABSTRACT
  14518432373d90e7f7579b2b70b1462fc87e3d977d214b808955f297cd6361ac
  (270 B). Core untouched; freeze baseline 8/8 byte-identical.
- Method: copied core to this dir; explanation layer only rewritten in
  French via scratch map.json + apply_map.py (282 entries, 505
  replacements, two-phase count verification, abort without writing on
  mismatch). Spanish core layer (articles, headlines, stems, keys, model
  text, TO-FILL slots) byte-identical except: translation keys 137/138
  (Chinese model answers -> French), the two reverse-translation stems
  139/140 (Chinese prompt -> French, Spanish keys unchanged), and Q150
  registry key (Chinese -> French; printed note only, as in the core).
- Layout fixes after first build (French wider than Chinese): P2/P4 gloss
  boxes and box parentheticals shortened (FLOW OVERFLOW cleared); P1
  top-centre line shortened (TEXTX overlap cleared); six box titles
  shortened (boxtitle DEFECT 6 -> 0); space inserted before French
  parenthetical glosses glued to Spanish words.
- Render under tools/render.lock.d (atomic mkdir, owner verified as
  w53-es-fr-builder, released own lock only); available memory 1,981 MB
  at acquisition. Print + web PDFs JPEG-recompressed q80 in render.py.
- Stale core copies that were sitting in this dir (La-Lucerna-VOL10.pdf,
  La-Lucerna-VOL10-web.pdf, 2026-w53-es-es.text.md, core
  proofread-round1..6) moved to scratch core-copies-moved/, not deleted.
- TO-FILL: 11 slots carried over verbatim (P1x1, P3x2, P4x6, P6x2;
  see KIT section 5). No results pre-written.
- No insert, no commit, no push, index.json untouched, weekly-direct
  untouched.
