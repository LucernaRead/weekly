# SYNC-LOG — 2026-w53-de-es

- 2026-12-21 builder: copied FINAL `core-de` (four SHA match core KIT
  §8) to `2026-w53-de-es/`; stale core outputs moved to scratch
  `stale-core/` (not deleted).
- Spanish explanation layer applied via scratch `map.json` (98 rules,
  297 replacements) + `apply_map.py` (two-phase count verification,
  clean first run). Scope/furniture per W53 de-en + W52 de-es/ja-es.
- Post-map layout fix: P7 col3 y=1572.5 → 1484.0 by shortening two
  `tb` glosses + `defer` (count-asserted exec replace).
- Build: run.py TOTAL 150 zero warnings → dump_reg → render under
  render.lock.d (owner w53-de-es-builder, MemAvailable 1,161,148 kB,
  claimed 16:42:43Z, released 16:43:50Z) → webpdf → flate_to_jpeg q80
  both PDFs.
- Gates: verify rc=0; freeze baseline 8/8 + diff (added CJK 6 = U+3000
  only); p8 compare CLEAN 150/150 keydiff=[]; occlusion 0 flags;
  boxtitle 0 DEFECT/OBSERVE; spill 0 SPILL/88 OBSERVE; pdftotext
  print=web 46,364 B byte-identical; render diff worst 0.000318.
- 8 cards viewed; weekdays date -d verified (Europe/Berlin).
- TO-FILL 10 markers carried verbatim, none filled.
- Not FINAL: independent proofread round still required. No git, no
  insert, index.json untouched.
