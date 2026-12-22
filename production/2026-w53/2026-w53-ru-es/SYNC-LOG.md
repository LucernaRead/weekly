# SYNC-LOG — 2026-w53-ru-es

- 2026-12-22 builder: copied core-ru sources (FINAL round4, four SHA
  re-verified) to 2026-w53-ru-es/; Russian core layer frozen.
- Translation map 301 entries applied two-phase (scratch
  scratch-fanout-ru-es/map_entries.py + apply_map.py, apply.log);
  explanation layer native Spanish, W52 ru-es furniture/type labels.
- Fixes during self-check: P1 badge shortened (same-baseline
  collision), box titles SUMARIO/ERRORES/LA PALABRA (boxtitle
  DEFECTs), P2 word-box example shortened (spill), P7 clinic note
  shortened one line (LINEX disclosure vs rule), Q1 note grammar
  «la medianoche, once veces». Gates re-run green after each fix.
- Render under shared render lock claimed 2026-12-22T14:33:30Z
  (MemAvailable 986,776 kB), own lock released: print 571,327 B,
  web 596,994 B (flate q80, render diff max 0.000363).
- Final four SHA in WEEKLY-KIT.md. TO-FILL ×10 carried verbatim.
- Not published: no insert/commit/push, index.json untouched.
  Ready for independent proofread.
