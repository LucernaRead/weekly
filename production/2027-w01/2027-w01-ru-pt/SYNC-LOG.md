# SYNC-LOG — 2027-w01-ru-pt

- 2026-12-28 builder: copied core-ru sources (FINAL round2-independent,
  four SHA re-verified) to 2027-w01-ru-pt/; Russian core layer frozen.
  Copied core artifacts (core text/PDFs/proofread-round2) moved to
  scratch copied-core/, not deleted.
- Translation map 278 entries / 485 replacements applied two-phase
  (scratch gen_map_pt.py + apply_map.py; inventory/order from ru-de,
  Portuguese written natively), then fix1.py self-check fixes
  (overflowed bilingual titles, P1 LINEX note, P8 note shortening so
  Morozko fits, caption/credit shortening).
- Render under shared render lock (claimed 2026-12-28T18:01:10Z,
  MemAvailable 1,706,980 kB), own lock released: print 571,806 B,
  web 636,936 B (flate q90; q80 render diff 0.000533 over gate,
  q90 0.000308, text byte-identical).
- Final four SHA in WEEKLY-KIT.md. TO-FILL ×6 carried verbatim.
- Not published: no insert/commit/push, index.json untouched.
  Ready for independent proofread.
