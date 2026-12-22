# SYNC-LOG — 2026-w53-es-nl

- Source core: production/2026-w53/core-es (FINAL, independent
  proofread round 6). Core four SHA re-verified against core
  KIT before copying (see WEEKLY-KIT.md).
- Method: copied core to this directory (no .git/__pycache__,
  core proofreads/KIT/PDFs/text/ABSTRACT dropped), then applied
  a counted substring map (map.json, 271 entries, 495
  replacements, two-phase count check in apply_map.py) that
  replaces only the Chinese explanation layer and furniture
  with Dutch; Spanish literals untouched (0 missing at source
  level). Pairing badge line inserted after the Spanish
  subtitle line (anchor asserted unique).
- Furniture: tools/tables.py furniture nl --target es
  --week 2026-w53 (badge/footer/page line/gloss prefix verbatim
  from the tool).
- Fix scripts fix1.py–fix3.py in scratch (count-asserted
  replaces): P2 gloss 3 lines; P1 side line + P7 errors title
  (boxtitle); P2 bridge + P7 word title (orphan/edge).
- No git, no insert, no index.json change, no publish.
