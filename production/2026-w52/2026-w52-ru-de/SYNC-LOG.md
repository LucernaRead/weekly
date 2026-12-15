# SYNC-LOG — 2026-w52-ru-de (VOL.9)

Fan-out from `production/2026-w52/core-ru/` (FINAL, proofread-round4
independent, zero findings). Core four SHA re-verified before work:
text `f8295e3261b1a7f9b5f3df1f1a9f317e4e00e6bd14e494b7bdcfdde1cc9e09f5`
(74,591 B); print `4c965ecf258129daf4c1e80f4e26e9a53850d41f7a68c14021f1739b4a187ae2`
(596,250 B); web `15ea7954970013a9504dcbd29ef151a4161aaeee9d3731d6084c3e4f2c666fba`
(569,015 B); ABSTRACT `72a2bceb9ea8fed7e6fcf9909c3b4181a0bed7a4486941742bee148903c000dc`
(700 B). All match the assignment.

## What changed (explanation layer only, German)

- Translation map: `hidden_files/w52/scratch-fanout-ru-de/map_entries.py`
  + `map.json` (275 entries, 482 replacements, counts verified on a copy
  before writing, two-phase `apply_map.py`), plus `patch_code.py`
  (NOTE_RIGHT, sequential P3/P4 + P5/P6 exercise heads, head font-size
  reductions where the German append would overflow the column).
- Glosses (`HINWEIS　…`), bridge notes, exercise instructions/types
  (Ausfüllen / Ankreuzen / Zuordnen / Sätze bilden / Umschreiben /
  Umformulieren / Aufsatz), answer notes, word-card example lines,
  error-clinic explanations, golden-phrase comments, reader-letter
  disclosure, footer/page line, band/box heads (Russian head + German
  append, W51 ru-de pattern) — all German, written for German readers.
- `bslib4.py`: footer + `Seite {n} von {total}`, gloss prefix HINWEIS,
  NOTE_RIGHT anchor. `svglib.py`: `_D5_READER = "latin"`.
  `render.py`: print file `Lucerna-VOL9-ru-de.pdf`.
  `ru_textmd.py`: SEITE separator in filter + appendix.
- Russian core layer byte-identical: articles, exercise bodies/options,
  matching left/right items, keys, captions (target-language captions per
  SOP §6), TO-FILL markers (19, verbatim).
- Two map collisions caught in self-check and restored to core:
  matching left items `25 декабря` / `31 декабря` (P2), `22 декабря`
  (P5), `нишевый` (P8) had been replaced by the plain-date/word note
  entries; restored, rebuilt, gates re-run. The P8 note for ex. 124 was
  shortened to `für eine kleine Gruppe` (occlusion TEXTX, 3 flags → 0).
- ABSTRACT.txt rewritten in German (single line, no ASCII double quote).

## Not done

No insert, commit, push, or index.json change. Independent proofread
still to be assigned by the coordinator.
