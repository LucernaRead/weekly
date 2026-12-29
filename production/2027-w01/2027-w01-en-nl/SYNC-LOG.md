# SYNC-LOG — 2027-w01-en-nl (VOL.11)

- Core: `/home/hatch/workspace/weekly-git/production/2027-w01/core-en/`
  FINAL. Core text sha256
  22b450cb2ebce7147e8920351ee3bb312ab2d621d8f2c7a4c528c4a9b882ff6e
  (51,796 B); print 6c9148c3f089cff5af8caccdf9efe6b146ef4012e0afef43a56d5776210843a7
  (733,808 B); web 6fc15350ce3cf3c4963ef914c82c0fc777f0b5d0cdaeaf4bdf845790d3368f46
  (340,613 B); ABSTRACT 55cab0d70f67337aed5df2cf4ca067efeaf0f655782e767246a7d1ae466a482b
  (425 B). All four re-hashed 2026-12-28, match core KIT.
  Q115 key wears, Dutch note "wears = derde persoon".
- Method: core copied to edition dir; explanation layer translated to
  Dutch via map.json (173 entries, [old, new, count] literal replaces)
  + apply_map.py (count-asserted, two-phase), reference edition en-de.
  Core layer byte-untouched: freeze baseline 8/8 core SVGs
  byte-identical; freeze diff removed strings are
  explanation/furniture/captions only, added strings are Dutch
  explanation plus re-wrapped core lines.
- TO-FILL carried over unchanged: T1 (P1+P4), T2 (P4), T3 (P5), T4 (P6),
  T5 (P6) — 6 markers in text export, same as core.
- No core defect found during fan-out; nothing in the core was changed.
- Builder fix during gates: P8 Q48 answer note "32 bekerwedstr."
  wrapped across the answer-column break and p8.py compare reported
  SHORT missing=[48]; shortened to "32 duels" (4 places, explanation
  layer only), rebuilt, p8 CLEAN 76=76, all gates green.
- Not published: no insert, no commit, no push, index.json untouched.
