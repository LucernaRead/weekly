# FIX3-LOG — W51 pt-it, Q150 text.md export defect (found AFTER round-2 FINAL, 2026-12-08)

## Defect (found by the coordinator on the published queue, 2026-12-08)

- `2026-w51-pt-it.text.md:1333` (Answers zone, Q150) printed
  `150. [B1] Scrittura — Texto modelo abaixo (Testo modello sotto (100 parole))` —
  the raw Portuguese registry key `Texto modelo abaixo` exposed to Italian
  readers, and no ✓ mark. Expected:
  `150. ✓ Testo modello sotto (100 parole)`.
- Same class of defect as pt-ja round-2; all 7 pt-family editions had it
  (de/es/fr/it/ko/en/nl text.md:1333 verified); each edition fixed separately.
- The PDF itself was correct: P8 answers render `150. ✓ Testo modello sotto
  (100 parole)` via the `content8.py:139-140` open-question branch, and the
  core text.md:1984 is `150. ✓ Texto modelo abaixo (100 palavras)`.
  Only the text.md export was wrong. No PDF re-render was done or needed.

## Root cause

- The fan-out export script `export_text_fanout.py` printed every one of the
  150 answers with the single format `{n}. [{level}] {type} — {key}` plus
  ` ({note})`, with no open-question branch. For Q150 (type `Scrittura`,
  the only open question) that leaked the raw PT registry key into the
  reader-facing text.md and dropped the ✓.

## Fix (export script only; no core, no content, no PDF touched)

- In `export_text_fanout.py` (working copy in
  `hidden_files/w51/scratch-fix-pt-it-q150-export-dec08/export_text_fanout.py`;
  pristine pre-fix copy kept alongside as `export_text_fanout.py.before`):
  added the open-question branch, mirroring `content8.py:139-140` and the
  pt-es FIX2 patch — when `type == "Scrittura"`, the Answers line is
  `{n}. ✓ {note}`; all other 149 lines use the unchanged format.
- Re-exported `2026-w51-pt-it.text.md` with the patched script
  (`tools/venv/bin/python export_text_fanout.py`, run log in the scratch dir
  as `run.log`): 150 exercises, registry keydiff vs core = [].

## Verification

- `diff` old vs new text.md: exactly ONE line changed — line 1333:
  - `150. [B1] Scrittura — Texto modelo abaixo (Testo modello sotto (100 parole))`
  + `150. ✓ Testo modello sotto (100 parole)`
  All other 149 answer lines byte-identical; no other `Texto modelo` raw key
  remains in the text.md.
- SHA-256 / byte counts after the fix (full re-check, `sha-after.txt` in scratch):
  - `2026-w51-pt-it.text.md`: `bc224ea3fd04e331d0b51fcbd39b454173e9b069e252e00796e0bfdf1c0adb83`, 50,999 bytes (was `0baf1396…`, 51,036 bytes; −37 bytes, the one line only)
  - `Lucerna-VOL8.pdf` (print): `c2f6643cdae4002c8a6faf380165b71eb004d5f6cb10bb508a05cbd7109710f9`, 9,426,714 bytes — UNCHANGED
  - `Lucerna-VOL8.web.pdf`: `7d81f36b58cbf514925a47ac4c54cad2e7fd326f292f6c8bf9d21c71418f4a80`, 934,257 bytes — UNCHANGED
  - `ABSTRACT.txt`: `b7cc01931b22880da7c29920037baeef818683f4472ea09fbb7a2d8738bd3dac`, 332 bytes — UNCHANGED
- Pre-fix SHAs recorded in scratch as `sha-before.txt`; pre-fix text.md kept
  as `text-before-fix.md` in the same scratch dir.

## Status

- Fix complete. Edition NOT re-published by this fix (no git, no publish,
  no weekly-direct touched). A fresh full proofreading round (SOP §8.4) is
  still required before this edition may publish.
