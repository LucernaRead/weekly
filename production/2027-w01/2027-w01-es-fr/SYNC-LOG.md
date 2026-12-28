# SYNC-LOG — 2027-w01 es-fr fan-out (VOL.11)

- Core: production/2027-w01/core-es, independent round3 verdict FINAL.
  Core four SHA-256 verified before starting: text
  be1c71f8238f647d14d6280e35878346d98a4b89a6fa9029b3920a7cbfe05976
  (51,131 B); print
  7d568f062ac854a046e6f0ce35e160c4200fa408951fe53d80b711de6c41b89c
  (2,474,576 B); web
  ae987e3ee205de049491b3068f9194dc4b92853603321b744eade2a43e8639d7
  (702,615 B); ABSTRACT
  e0fb7a23968bf71b0fec0801b5ee0614e6a7089e4d9b0f52843b6093cd8a2783
  (244 B). Core untouched; freeze baseline 8/8 byte-identical.
- Method: copied core sources/assets to this dir; explanation layer only
  rewritten in French via scratch map.json + apply_map.py (282 entries,
  509 replacements, two-phase count verification, abort without writing
  on mismatch). Spanish core layer (articles, headlines, stems, keys,
  model text, TO-FILL slots) byte-identical except: translation keys
  137/138 (Chinese model answers -> French), the two reverse-translation
  stems 139/140 (Chinese prompt -> French, Spanish keys unchanged), and
  Q150 registry key (Chinese -> French; printed note only, as in core).
- Layout fixes after first builds (French wider than Chinese): P2 gloss
  and box parentheticals shortened (FLOW OVERFLOW cleared); P1 CINCO
  CLAVES subtitle and closing line shortened; six box titles shortened
  (boxtitle DEFECT 6 -> 0, occlusion TEXTX 1 -> 0).
- TO-FILL: 11 slots carried over verbatim (P1x1, P3x1, P4x6, P6x3;
  see KIT section 5). No results pre-written.
- No insert, no commit, no push, index.json untouched, weekly-direct
  untouched.
