# FIX2-LOG — W51 pt-fr round-2 fix (text.md Q150 export defect)

## Defect (found in proofread round 2, 2026-12-08)

- **Location:** `2026-w51-pt-fr.text.md:1333` (Answers section, Q150).
- **Symptom:** the line read
  `150. [B1] Écriture — Texto modelo abaixo (Texte modèle ci-dessous (100 mots))`
  — the raw Portuguese registry key "Texto modelo abaixo" was exposed
  to French readers, and the open-ended marker ✓ was missing.
- **Expected:** `150. ✓ Texte modèle ci-dessous (100 mots)`.

## Root cause

- The fan-out text export script
  (`scratch-fanout-pt-fr-dec08/export_text_resume3.py`) printed every
  one of the 150 Answers lines with the same closed-question format
  `{n}. [{level}] {type} — {key}` (+ ` ({note})`), with no branch for
  open-ended exercises.
- The core does have the branch: core `text.md:1984` is
  `150. ✓ Texto modelo abaixo (100 palavras)`, and the PDF answers
  renderer (`content8.py:139-140`) likewise prints
  `{n}. ✓ {note}` when `type == "Écriture"`.
- The PDF layer of this edition was already correct (Q150 ✓ verified
  in both PDFs and the P8 card) — the defect was text.md export only.

## Fix (export script only; no PDF change, no re-render)

- New script:
  `hidden_files/w51/scratch-fix-pt-fr-q150-export-dec08/export_text_fix2.py`
  (copy of `export_text_resume3.py` with the fix; old text.md kept as
  `text-old.md` in the same scratch dir, export log `export-fix2.log`).
- Change: in the Answers loop, when `type == "Écriture"` (the only
  open-ended exercise in this edition — registry type counts:
  Écriture 1, all others closed), print `{n}. ✓ {note}`; all other
  149 lines keep the previous format byte-for-byte.
- Re-exported with the fixed script (tools venv python) and installed
  the output as `2026-w51-pt-fr.text.md`.

## Verification

- `diff text-old.md text-fix2.md`: exactly ONE line changed — line
  1333, old → `150. ✓ Texte modèle ci-dessous (100 mots)`.
  Line count unchanged (1333 lines).
- Registry cross-check in the export run: 150 exercises, registry
  keydiff vs core (page/level/key) `[]`.
- `grep "Texto modelo abaixo"` in the new text.md: no matches — the
  raw Portuguese key no longer appears anywhere in the file.
- New text.md SHA-256:
  `6f6c54c417357190097663faf631d65817262294705482ad62e4365db56a0471`,
  51,647 bytes (was `a5635b11…797`, 51,684 bytes; −37 bytes).
- The other three files were NOT touched; SHAs re-verified unchanged:
  - print PDF `Lucerna-VOL8.pdf`:
    `38f05942bf611fac223c0fccec1dbf526bb281432c197b0c0d619c3aac7c82f0`,
    9,429,135 B
  - web PDF `Lucerna-VOL8.web.pdf`:
    `333171da1ab0171406b652a81226676fd37aa24992cd5cf5e45a25ea24d90947`,
    936,691 B
  - `ABSTRACT.txt`:
    `26d03af1d97935e5d0dbeb64208c80ea5f2c93085d4957f521ea05b11266e5d4`,
    488 B
- Core (`core-pt/`) untouched; no other edition touched; no git
  operations performed; nothing deleted.
