# SYNC-LOG — 2027-w01 fr-it fan-out (VOL.11)

- Core: production/2027-w01/core-fr, FINAL proofread-round3-independent
  (full round, zero findings). Core four SHA-256 verified before
  starting and matched the dispatch values:
  text 6eb8493913524116ccc57fabbe1cb657e86cc1b7fa3c4f67c5a034a3d42fdd11 (48,680 B);
  print 5bec136b64c9dce1351b05314d74de9782f3bed73c7cfd5dbaf8f24f7d011097 (642,056 B);
  web d7a7541ae9730b755bdd2e22803f231223a51cf5687484eb5f5191f50dfba78a (364,929 B);
  ABSTRACT ac3da384158ef8a936cb29698e84cb953857d8813ef9e8a7d31a1131c8327f79 (435 B).
  Core untouched (freeze baseline re-hash confirmed).
- Trend: hidden_files/w01/trend-fr.md (researched 2026-12-28 for
  2027-01-04–01-10 by the core builder, reused as-is). Weekdays
  re-verified Europe/Paris `date -d`: Fri 2027-01-01, Mon 01-04,
  Wed 01-06, Sun 01-10, Tue 02-09, Sun 04-11, Sun 04-25.
- Method: copied core sources/assets to this dir; explanation layer
  only rewritten in Italian via scratch map.json (298 entries, 319
  replacements) + apply_map.py (two-phase count verification, abort
  without writing on mismatch). Only expl.py differs in content, plus
  svglib.py _D5_READER "cjk" -> "latin" and render.py print PDF name.
  content*.py byte-identical to core; French core layer (articles,
  headlines, stems, keys, model text, captions/credits, TO-FILL slots)
  unchanged. Answer key 150 note is Italian (p8 keydiff=[150]).
- Continuation note: first builder was killed by a restart after SVG
  build + gates, before PDF render. Continuation verified the disk
  state (SVG, text.md, ABSTRACT, gate logs), re-ran run.py (8 SVGs
  byte-identical), rendered cards/print/web under the render lock,
  compressed (print q80, web q90), re-ran all gates, viewed 8 cards,
  wrote KIT/SYNC-LOG/proofread-round1.
- TO-FILL: 9 slots carried over verbatim from core.
- No insert, no commit, no push, index.json untouched, weekly-direct
  untouched.
