# SYNC-LOG — W52 zh-cn-es (VOL.9)

- 2026-12-15 first builder: copied core-zh-cn, translated explanation
  layer EN→ES via map.json (301 entries / 443 replacements) +
  apply_map.py (verify-first, scratch-fanout-zh-cn-es), built 8 SVGs
  (TOTAL 150), ran gates (p8 CLEAN, occlusion 0, boxtitle F1 fix,
  spill 0), exported text.md + Spanish ABSTRACT.txt. Killed by restart
  drain before rendering; render attempts released on memory gate
  (available 463–468 MB <500 MB); no cards/PDFs/KIT produced.
- 2026-12-15 takeover builder: re-verified core four SHA (round-4
  FINAL); audited existing state — predecessor p3–p6 SVGs came from a
  partial content34/56 rerun (exercise numbers restarting), discarded;
  full run.py rebuild (TOTAL 150, zero warnings), text.md re-exported,
  F2 Spanish qualifier fixes; gates re-run: freeze baseline 8/8 + diff
  (added CJK badge only), p8 CLEAN keydiff=[], occlusion 0,
  boxtitle 0/0/0, spill 0, checks ENGSCAN 0. Killed by restart drain
  before rendering (render logs empty).
- 2026-12-15 takeover builder 3: re-verified core four SHA, registry
  keys (Q2=16 Q4=328 Q7=C Q9=B Q113=A Q116=A Q121=A Q122=B),
  svglib/assets byte-identical to core; render lock tight-polled
  ~2h47m (several driver timeouts/restarts, never touched others'
  locks), claimed 16:05:48 UTC, MemAvailable 743 MB; rendered
  cards + print/web PDFs, flate_to_jpeg q80 + font_dedup both;
  pdftotext print=web 46,016 B byte-identical; web-vs-print render
  diff mean 0.000426 ≤0.0005 (q80 kept, no q85); 8 cards visually
  checked incl. CJK↔Latin seams; WEEKLY-KIT.md written with measured
  numbers. Own lock released; leftover spinner processes killed.
- Final four SHA recorded in WEEKLY-KIT.md. No insert/commit/push
  performed by builders. Not self-certified FINAL; awaiting
  independent proofread.
