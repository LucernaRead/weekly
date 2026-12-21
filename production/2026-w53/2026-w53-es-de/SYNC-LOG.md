# SYNC-LOG — 2026-w53-es-de (fan-out from core-es FINAL)

- Core: production/2026-w53/core-es, verdict FINAL
  (proofread-round6-independent.md, zero findings).
- Core four SHA-256 re-verified before copying: text
  d4e937a0a0d109f972ad16dbed5f4562b83ccd6772f33c363b5b2b6a3cb8d58f
  (51,241 B), print
  27a784aaa089b18b1f5bc589abf5a64b8174de3803c0899ca9fa7722c671d361
  (2,087,228 B), web
  aef7041d6d0e9ff646b8a7f5885e02b9e8e43cdbfb518fb2dc1e8b08e5de13cd
  (675,636 B), ABSTRACT
  14518432373d90e7f7579b2b70b1462fc87e3d977d214b808955f297cd6361ac
  (270 B) — all matched the core KIT.
- Method: copied core to 2026-w53-es-de; translation map
  (map.json, 281 entries / 507 occurrences, two-phase count check
  in apply_map.py) replaced the Chinese explanation layer with
  native German; Spanish core literals untouched (source-level
  check: 0 core non-CJK literals missing). Badge line added on
  P1, German footer/gloss prefix, masthead letter-spacing 1.0,
  PDF names La-Lucerna-VOL10-es-de{,-web}.pdf.
- Build fixes after first render/gates: P2 gloss shortened
  (flow overflow), P1 top line shortened (overlap), three box
  titles shortened (boxtitle). Each fix re-ran run.py; final
  render under render lock, own lock released.
- Gates: freeze baseline 8/8; freeze diff added Latin 456,
  added CJK 13 (all U+3000); p8 extract 150/150, compare CLEAN
  keydiff=[137,138] (translation keys); occlusion 0 flags
  (NEW vs core 0); boxtitle 0 DEFECT; spill 0 SPILL;
  style_check rc=0, CJK visible 0, badges 141 mismatch 0;
  pdf_edge_scan 0 TOUCH/0 NEAR; pdftotext print=web 53,470 B
  byte-identical.
- Edition four SHA-256: text
  a124ba6dbc9778170b5a40d6c3adaa9d9a7366ab07f879d40db6047b6465d2e6
  (52,446 B), print
  df897e8cdb121be82684ad72b87eced30b226c93bb6c85fddb5fd033da4fd197
  (552,669 B), web
  2e60d76836b98e6defa8a5ff1a5f237e9612c19f07a7f186bfbd917ca1104f76
  (304,961 B), ABSTRACT
  b8b5a5b133161332819b8b666b5a830830eb27157ede7d2c228ccafcdd45e99a
  (400 B).
- TO-FILL 11 spots verbatim from core; fill later in the same
  content*.py slots, re-run all gates, TO-FILL residue must be 0.
- No git, no insert, no publish. Builder self-pass only
  (proofread-round1.md); independent proofread still required.
