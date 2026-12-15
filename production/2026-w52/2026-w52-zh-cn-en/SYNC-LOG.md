# SYNC-LOG — W52 zh-cn-en (VOL.9)

- 2026-12-14 first builder: copied core-zh-cn (core-form edition:
  Simplified Chinese text, English explanations), repointed output
  paths only, built 8 SVGs (TOTAL 150), ran gates (freeze baseline
  8/8 + diff --strict-cjk +0/-0, p8 CLEAN keydiff=[], occlusion 0,
  boxtitle 0 DEFECT, spill 0), exported text.md (byte-identical to
  core text) + English ABSTRACT.txt, wrote proofread-round1.md
  (0 findings). Killed by restart drain while waiting for the render
  lock; no cards/PDFs/KIT produced.
- 2026-12-14/15 takeover builder: re-verified core four SHA (round-4
  FINAL); audited existing edition state (kept, zero text changes —
  source diff vs core is path repointing only); re-ran run.py
  (TOTAL 150, zero warnings), dump_reg --textmd, freeze diff
  --strict-cjk (+0/-0, added CJK 0), p8 CLEAN keydiff=[], occlusion 0,
  boxtitle 0/0/0, spill 0, defect sweep (TO-FILL 9x1, keys
  Q2=16 Q4=328 Q7=C Q9=B Q113=A Q116=A Q121=A Q122=B, red-line scan
  0); rendered cards + print/web PDFs under render lock (Python
  0.005s tight poll, claimed 2026-12-15 00:53 UTC, MemAvailable
  1193 MB, own lock only released 01:02 UTC), flate_to_jpeg q80 +
  font_dedup both; pdftotext print=web 44,372 B byte-identical;
  web-vs-print render diff mean 0.000426 ≤0.0005 (P1 0.001861,
  core q80 adjudicated; q85 not used); 8 cards visually checked
  incl. CJK-Latin seams.
- Final four SHA recorded in WEEKLY-KIT.md. No insert/commit/push
  performed by builders.
