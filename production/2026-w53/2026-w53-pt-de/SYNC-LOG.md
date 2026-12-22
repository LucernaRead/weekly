# SYNC-LOG — 2026-w53-pt-de

2026-12-22 builder log. No git operations, no insert/commit/push, index.json untouched, core and other editions untouched.

- Copied core-pt assets/, svg/, cards/ and all *.py into the edition directory; core PDF/text/ABSTRACT/KIT/proofread not copied.
- Explanation-layer scope taken from W53 pt-en vs core line diff; German furniture/type names from W52 pt-de.
- Translation map (scratch gen_map.py/apply_map.py): 193 entries, 421 replacements final. Three string collisions found and fixed with context-scoped entries (P5 fact box ENEM/Portugal sentences, P8 Marina reading opening, Q134 answer key vs Q146 note); reproducibility verified by re-applying the map to fresh core sources byte-identically.
- German strings shortened in two passes after FLOW OVERFLOW on P2/P4/P5 gloss boxes and P8 answer columns; qualifiers preserved throughout (expected ~2.5 million; estimated over R$ 1 billion; searches, not bookings).
- Renders under shared lock /home/hatch/workspace/weekly-git/tools/render.lock.d (atomic mkdir, owner.txt self-check, only own lock released): claimed 13:45:19Z (MemAvailable 618MB), 14:19:55Z (2266MB), 14:37:22Z (953MB), 14:57:05Z (1643MB); final release 14:59:36Z. flate_to_jpeg q80 both PDFs each render.
- Final gates: zero overflow/head/box-title warnings; freeze baseline rc=0; freeze diff added CJK 7 (U+3000 only); p8 CLEAN note-set 150/150 keydiff []; occlusion 0; boxtitle 0; spill 0; three-way keydiff 0 stemdiff 0; pdftotext print=web byte-identical; .text.md internal grep 0.
- TO-FILL 14 markers / 13 items carried verbatim.
- Final outputs: text 52,019 B e2910181…; print 882,307 B 5b1cb03b…; web 383,899 B f39fde4c…; ABSTRACT 613 B 2c81b241… (full SHA in WEEKLY-KIT.md).
