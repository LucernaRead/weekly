# SYNC-LOG — 2026-w53-it-pt

- 2026-12-22: core-it FINAL verified (round-6 independent, 0
  findings; four SHA recomputed, all match core KIT §8, re-verified
  unchanged at the end). Core copied to edition dir.
- Translation via map.json + apply_map.py (two-phase count check,
  240 entries, 474 replacements; explanation-layer inventory taken
  from the it-es fan-out diff against the same core, Portuguese
  strings written natively, furniture per W52 it-pt / tables.json pt:
  badge TEXTOS EM ITALIANO　EXPLICAÇÕES EM PORTUGUÊS, footer SEMANÁRIO
  ITALIANO VOL.10, Página {n} de 8, — PÁGINA N — separators).
  Explanation layer only; Italian core layer byte-identical (freeze
  diff adjudicated; added CJK only U+3000 ×36). TO-FILL 11 markers
  kept, same order as core. Excerpt for insert copied verbatim from
  published donor it-de frontmatter (exercises=150).
- Build: TOTAL 150, zero warnings; rendered under render.lock.d
  (claimed after 16 tries at 5 s polling, available 2765 MB, lock
  released by owner); flate_to_jpeg q80 both PDFs (7 streams each,
  text byte-identical pre/post, render diff ≤0.0005); dump_reg
  export; all gates PASS (see WEEKLY-KIT.md). 8 cards visually
  inspected clean.
- Status: built + builder self-checked (proofread-round1.md), ready
  for independent proofread. NOT published (no
  insert/commit/push/index.json).
