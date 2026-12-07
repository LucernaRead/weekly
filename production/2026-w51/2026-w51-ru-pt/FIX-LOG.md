# FIX-LOG — 2026-w51-ru-pt (Russian target × Portuguese reader, VOL.8)

Build date: 2026-12-07. Builder: fan-out agent (ru-pt). No commit, no push.
Basis: FINAL core-ru sources as copied (see §Core state below). All fixes are
to this edition's Portuguese explanation layer only; no Russian target
content was changed by the builder.

## FIX 1 — P1 numbers-box title overflow (found by boxtitle_check, round 0)

- Change (`content12.py`, P1 «НЕДЕЛЯ В ЦИФРАХ» box title): gloss
  `EM NÚMEROS` → `EM CIFRAS`.
- Why: `boxtitle_check.py` flagged `[TITLE] DEFECT over=+17.4px` on the
  box title — new in this edition (the core title fits; the es sibling's
  shorter `EN CIFRAS` fits). At tsize 23 the full title ink is ~429px wide
  against a ~430px box starting at +18px pad. `EM CIFRAS` (~391px) fits
  with ~21px spare and keeps the bilingual-head pattern (`em cifras` =
  "in figures").
- Verification: re-ran run.py + `boxtitle_check.py` — the build now shows
  only the 2 inherited core defects (P1 `2026 ` +16.7px, P5 `КТО` +40.3px),
  identical to the core run.
- Map kept consistent: `pt_fragments.json` `EN CIFRAS` → `EM CIFRAS`, so
  `apply_map.py` reproduces the fix.

## FIX 2 — Spanish residue «tiempo» in grammar notes (found by word scan)

- Change: `Sujeito + verbo + tiempo` → `Sujeito + verbo + tempo`, 4×
  (`content34.py:101,103` ex. 45/46; `content56.py:109,115` ex. 79/82).
- Why: the NOTES map value for «подлежащее + глагол + время» was carried
  from the es map as `Sujeto + verbo + tiempo`; the word-level fragment
  `Sujeto`→`Sujeito` was applied but `tiempo` (Spanish for "tempo") was
  missed. Found by a Spanish-only word scan over all PT map values.
- Verification: re-ran run.py (TOTAL 150) + re-exported the text.md;
  `tiempo` count is 0 in all edition sources and in the text.md.
  Only the P8 SVG hash changed (notes print only in the P8 answers
  appendix, not on the exercise pages — verified: 0 `Sujeito` hits in
  the P3 SVG, 4 in the P8 SVG).
- Map kept consistent: `pt_fragments.json` `tiempo` → `tempo`.

## FIX 3 — Spanish residue «en Calgary» (found by the same scan)

- Change: `en Calgary` → `em Calgary`, 1× (`content34.py` ex. 50 note;
  also in the P8 answers appendix and the text.md).
- Why: the NOTES map value for «в Калгари» was the es `en Calgary`;
  Portuguese needs `em Calgary`. The scan's first pass missed it because
  `en` was not in the Spanish-only word list; the expanded list caught it.
- Verification: re-ran run.py (TOTAL 150) + re-exported the text.md;
  `en Calgary` count is 0, `em Calgary` count is 2 (ex. 50 + answer 50).
  Only the P8 SVG hash changed (same reason as FIX 2).
- Map kept consistent: `pt_fragments.json` `en Calgary` → `em Calgary`.

## Render incident (no edition impact)

- The first render attempt (lock acquired 19:01:55Z) failed with
  `can't open file 'render.py'`: the build dir had been recreated
  (`rm -rf build`) while the waiting render shell still held the old
  directory as its cwd. The lock left behind was the builder's own
  (agent `fanout-ru-pt-dec07`, pid 38092, verified dead) and was removed
  by the builder; the render was relaunched from the current build dir.
  Lesson recorded: never recreate the build dir while a render waiter is
  cwd'd into it — update files in place instead.

## Core state observed (not a fix by this builder)

- The task brief described a known core error in the P6 palladium
  paragraph (paper dated 2 December 2026 in Nature Communications).
  The core as copied on 2026-12-07 already carries the corrected text
  (`content56.py:130`, modified 18:37 UTC, after the ru-es sibling was
  built): «О работе сообщили 2 декабря: она вышла в журнале Nature
  Communications 11 сентября.» — reported 2 Dec, published 11 Sept.
  This edition therefore prints the CORRECT paragraph, byte-identical to
  the current core. The cascade fix landed before this build started;
  no separate section in the proofread is needed beyond this note.
  Consequence to flag to the parent: the core's shipped PDFs
  (`Lucerna-VOL8.pdf`, rendered 13:33 UTC) and the ru-es sibling still
  carry the OLD sentence; the core KIT §2 P6 line («опубликовано
  2 Dec 2026») is likewise stale.
