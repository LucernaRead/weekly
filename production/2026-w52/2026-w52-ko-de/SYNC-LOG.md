# SYNC-LOG — 2026-w52-ko-de

2026-12-14 fan-out build from core-ko FINAL (proofread round 3, zero
findings; four core SHA recomputed, all match — see WEEKLY-KIT.md).

- Copied core-ko to 2026-w52-ko-de (no .git/__pycache__); core untouched
  (freeze baseline re-hashed core SVGs unchanged, 8/8 byte-identical).
- Translation via scratch map.json (253 literal pairs) + apply_map.py
  two-phase count verification. Build 1 overflowed P2-feature and P7
  teaser; German gloss/clinic/letter lines shortened in gen_map.py,
  sources restored from pristine core, map regenerated and re-applied.
  Build 2: TOTAL 150, zero warnings.
- Render under render.lock.d (5s polling, memory gate >=500MB; lock
  claimed after queue, released after). Print/web PDFs slimmed with
  flate_to_jpeg q80 (+ font_dedup for print); text layers identical.
- Gates: freeze baseline 8/8, freeze diff added-CJK adjudicated,
  p8 CLEAN 150/150, occlusion 0, boxtitle 0, spill 0, pdftotext
  print=web 50,513 B, 8 cards viewed.
- TO-FILL 7 markers carried verbatim. No git operations, no publish.
- Copied core documents (FIX-LOG.md, proofread-round*.md from core,
  2026-w52-ko-zh-cn.text.md, check_core.py, check_gloss.py) remain in
  the directory as copied; edition deliverables are WEEKLY-KIT.md,
  ABSTRACT.txt, 2026-w52-ko-de.text.md, SYNC-LOG.md,
  proofread-round1.md (builder self-check, overwritten), PDFs, svg/,
  cards/, assets/, content*.py, bslib4.py, svglib.py, run.py,
  render.py, dump_reg.py, textmd.py.
