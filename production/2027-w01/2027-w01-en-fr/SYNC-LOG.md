# SYNC-LOG — 2027-w01-en-fr (VOL.11)

- Core: `/home/hatch/workspace/weekly-git/production/2027-w01/core-en/`
  FINAL (independent proofread round 3, zero findings).
  Core text sha256 d0be91a1877c145b50a1af28c7b248ebcaee46c74a5a05c2741fe4ed0318b2d5
  (51,788 B); print a219efdab8801e999d39a2233fbf51b2a2269f55de3d8189eae9aa9ba70e4647
  (733,808 B); web a9995ea4d542fbdc1a25cc1cbc36461ad37349f848da12e3b91c462459d06d26
  (340,602 B); ABSTRACT 55cab0d70f67337aed5df2cf4ca067efeaf0f655782e767246a7d1ae466a482b
  (425 B). All four re-hashed 2026-12-28, match core KIT / round 3.
- Method: core copied to edition dir; explanation layer translated to
  French via map.json (171 entries, [old, new, count] literal replaces)
  + apply_map.py (count-asserted, two-phase). Core layer byte-untouched:
  freeze baseline 8/8 core SVGs byte-identical; freeze diff removed
  strings are explanation/furniture/captions only, added strings are
  French explanation plus re-wrapped core lines.
- TO-FILL carried over unchanged: T1 (P1+P4), T2 (P4), T3 (P5), T4 (P6),
  T5 (P6) — 6 markers in text export, same as core.
- No core defect found during fan-out; nothing in the core was changed.
- Continuation note: first builder left build + gates + text export +
  ABSTRACT, no PDFs/cards/KIT; continuation agent verified the disk
  state, self-proofread the French layer, re-ran the render under the
  render lock, inspected all 8 cards, and wrote KIT / SYNC-LOG /
  proofread-round1. No source changes by continuation agent.
- Not published: no insert, no commit, no push, index.json untouched.
