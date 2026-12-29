# SYNC-LOG — 2027-w01-en-ru (VOL.11)

- Core: `/home/hatch/workspace/weekly-git/production/2027-w01/core-en/`
  (Q115 fix round applied; further independent round still required
  per core KIT).
  Core text sha256 22b450cb2ebce7147e8920351ee3bb312ab2d621d8f2c7a4c528c4a9b882ff6e
  (51,796 B); print 6c9148c3f089cff5af8caccdf9efe6b146ef4012e0afef43a56d5776210843a7
  (733,808 B); web 6fc15350ce3cf3c4963ef914c82c0fc777f0b5d0cdaeaf4bdf845790d3368f46
  (340,613 B); ABSTRACT 55cab0d70f67337aed5df2cf4ca067efeaf0f655782e767246a7d1ae466a482b
  (425 B). All four re-hashed 2026-12-28, match core KIT.
- Q115: P8 cloze key wears, Russian note "wears = третье лицо",
  consistent with P7 Q110 and P1/model "the crowd wears pink".
- Method: core copied to edition dir; explanation layer translated
  to Russian via map.json (172 entries, [old, new, count] literal
  replaces; old-string inventory from en-de fan-out, entry 155
  updated to post-Q115 core) + apply_map.py (count-asserted,
  two-phase). svglib.py: _D5_READER="ru", serif Cyrillic to
  Noto Serif with es-ru seam fixes + Latin↔Cyrillic junction pad
  (patch_svglib.py, count-asserted). Core layer byte-untouched:
  freeze baseline 8/8 core SVGs byte-identical; freeze diff removed
  strings are explanation/furniture/captions only.
- Answer keys identical to core except Q150 (open-question key in
  Russian). p8 compare EXTRA_ONLY (Q103 parser wrap artefact,
  adjudicated acceptance), missing=[].
- TO-FILL carried over unchanged: T1 (P1+P4), T2 (P4), T3 (P5),
  T4 (P6), T5 (P6) — 6 markers in text export and PDF text,
  same as core. No answer depends on them.
- No core defect found during fan-out; nothing in the core was
  changed. Builder fixes were explanation-layer only (see KIT).
- Not published: no insert, no commit, no push, index.json untouched.
- Not self-certified FINAL; independent proofread required.
