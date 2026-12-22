# SYNC-LOG — 2026-w53-de-ru

- 2026-12-21: copied core-de (FINAL-track core, four SHA verified
  against core KIT §8) to 2026-w53-de-ru; stale core PDFs/text and
  core proofread rounds moved to scratch stale-core/ (not deleted).
- Explanation layer rewritten natively in Russian via scratch
  map.json (106 rules / 306 replacements, two-phase count-verified
  apply). German core layer frozen byte-identical.
- Geometry fixes during build: P4 gloss shortened (FLOW OVERFLOW),
  P7 defer/tb/word-of-week shortened (occlusion LINEX/TEXTX 7→0),
  P2 facts-box map collision reverted to frozen German; map.json
  updated to final strings. Full rebuild + all gates re-run after
  the collision fix.
- Rendered under render.lock.d (own lock, memory gate passed,
  released). Web PDF via tools/webpdf.py; both PDFs flate_to_jpeg q80.
- Gates: run TOTAL 150 zero warnings; verify rc=0; freeze baseline
  8/8, diff added CJK 6 (all U+3000); p8 compare CLEAN keydiff=[];
  occlusion 0; boxtitle 0 DEFECT; spill 0; style rc=0; edge 0 TOUCH;
  pdftotext print=web byte-identical 50,087 B; 8 cards viewed.
- TO-FILL: 10 markers carried verbatim from core, same order.
- Not published: no insert/commit/push, index.json untouched.
  Awaiting independent proofread (builder round 1 only, not FINAL).
