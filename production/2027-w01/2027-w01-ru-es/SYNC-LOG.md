# SYNC-LOG — 2027-w01-ru-es

- 2026-12-28 builder: copied core-ru sources (FINAL round2-independent,
  four SHA re-verified) to 2027-w01-ru-es/; Russian core layer frozen.
  Copied core artifacts (core text/PDFs/proofreads) moved to scratch
  copied-core/, not deleted.
- Translation map 288 entries applied two-phase (scratch
  scratch-fanout-ru-es/map_entries.py + apply_map.py, apply.log);
  explanation layer native Spanish, W53 ru-es furniture/type labels.
- Fix during self-check: P1 word-box note shortened (occlusion LINEX
  vs rule), map amended to match. Gates re-run green after the fix.
- Render under shared render lock (memory gate held at 358 MB,
  claimed 2026-12-28T12:50:13Z, MemAvailable 2,254 MB), own lock
  released: print 568,898 B, web 594,554 B (flate q80, render diff
  max 0.000363).
- Final four SHA in WEEKLY-KIT.md. TO-FILL ×6 carried verbatim.
- Not published: no insert/commit/push, index.json untouched.
  Ready for independent proofread.
