# FIX-LOG — 2026-w51-pt-ko

Build date: 2026-12-08. Builder: fan-out pt-ko (target pt, reader ko).
Core: core-pt, FINAL (independent round 3, 0 issues).

## Fixes applied

### 1. D2 (render path only, edition's `svglib.py` copy)

- Core-pt's `svglib.py` has no D2 fix. Plain D2 ported verbatim from
  core-ko's `svglib.py` via map entry 0 (trailing-space runs advance by
  unkerned per-char width sum).
- Evidence (final render cards): 164 junctions measured, 0 at ≤1 px,
  0 unmeasured; min gap 4 px (p8 `«Pai Natal», ` → `브라질에서는`).
- D2b (per-glyph rounded sum) was adapted and kept in scratch
  (`apply_d2b.py`) but NOT applied — the plain-D2 evidence does not call
  for it. No rebuild/re-render was needed after the junction measurement.

### 2. None — no content fixes

- The self round-1 proofread (full text read + all 8 cards viewed) found
  no article, exercise, key or note error. No target-content line was
  changed from the core: `check_target_identity.py` reports 0 uncovered
  differing core lines; registry keydiff vs core is empty.

## Observations (not fixes — reported to the coordinator)

### A. On-disk core P8 SVG is stale (core-pt, not modified)

- `core-pt/svg/p8-avaliacao.svg` on disk (sha256 `2e39c005…`, mtime
  2026-12-07 15:18) holds only 38 locally-numbered answers. It does NOT
  match the core KIT's recorded FINAL hash `aba91276…`, and it does NOT
  match the shipped core PDFs (pdftotext on `A-Lucerna-VOL8.pdf`: all 8
  `— Página N —` separators + answers 1–150 present).
- The core's own fix2 gate log (15:05, before the 15:16–15:18 regeneration)
  shows p8 extract 150/150, so the good SVG existed at 15:05; p1–p7 on
  disk still match the KIT hashes exactly — only p8 was overwritten.
- The core's sources are unaffected: this build, from the core sources,
  yields all 150 answers. The shipped core PDFs are the correct FINAL
  artifacts.
- Workaround used (same as pt-en): p8 compare ran against the
  freeze-baseline regenerated core P8 in scratch
  (`freeze-core/build-copy/svg/p8-avaliacao.svg`, sha256 `aba91276…`,
  exactly the KIT hash) — result CLEAN. The freeze diff's P8 numbers were
  computed against the stale on-disk core P8; the adjudication (removed =
  PT explanation strings only) is unaffected.
- The stale file was left untouched (core is read-only). Coordinator to
  decide whether to restore it (re-run core run.py) or treat the shipped
  PDFs as canonical.
