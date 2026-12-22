# SYNC-LOG — 2026-w53-fr-ru

- Built 2026-12-21 from core-fr FINAL (four SHA in WEEKLY-KIT.md, recomputed
  and matching at start).
- Only expl.py (309 keys Russian), svglib.py _D5_READER cjk→ru, render.py PDF
  name differ from core; content*.py/bslib4.py/run.py/dump_reg.py byte-identical.
- 133 keys reuse W52 fr-ru Russian values (French source byte-identical to W52
  core); 176 keys newly translated. Map + apply scripts in scratch
  (hidden_files/w53/scratch-fanout-fr-ru/: map.json 316 entries, make_map.py,
  apply_map.py, translations.py, reuse.json, export_text.py, render_driver.sh,
  gate logs, raw/q80 PDFs).
- Three expl.py-only shortenings during build (P5 ×2, P3 ×1), each followed by
  rebuild + gate re-run; final render under own render lock, memory gate passed.
- Not published: no insert, no commit, no push, index.json untouched.
  Awaiting independent proofread.
