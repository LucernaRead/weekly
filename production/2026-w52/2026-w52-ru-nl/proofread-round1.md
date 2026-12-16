# Proofread round 1 (builder self-check, takeover) — 2026-w52-ru-nl

Not independent, NOT FINAL. Independent proofreader still required.

## Scope read in full

- `2026-w52-ru-nl.text.md` all 910 lines (P1–P8, 150 exercises,
  answers 1–150) against core-ru text and core KIT.
- ABSTRACT.txt (Dutch, single line, no ASCII double quote).
- Dates/weekdays verified with `date -d` (Europe/Moscow): 21 Dec Mon,
  22 Tue, 25 Fri, 28 Mon, 30 Wed, 31 Thu, 10 Jan Sun, 11 Jan Mon —
  all match the printed Russian text.

## Checks

- Russian core layer unchanged: freeze diff added CJK = 51 chars, all
  U+3000 separators; added Latin strings are the Dutch explanation
  layer; p8 compare CLEAN (150 noted both sides, keydiff=[]).
- TO-FILL 19, verbatim and list-identical to core (P1 x2, P2 x2,
  P3 x4, P4 x10, P5 x1); none filled, none translated.
- Dutch layer: glosses, bridges, instructions, types
  (Aanvullen/Meerkeuze/Koppelen/Zinnen maken/Herschrijven/Anders
  zeggen/Opstel), answer notes, captions (credits retained:
  Retired electrician CC0 x2, Bilibin 1932), footer
  `RUSSISCH WEEKBLAD VOL.9 / TEKSTEN IN HET RUSSISCH / UITLEG IN HET
  NEDERLANDS`, page line `Pagina N van 8`. Qualifiers kept in short
  strings: golden-phrase notes keep dates/places (20 januari,
  Tsjeljabinsk, 65 steden in twee maanden); chart note keeps both
  methodologies (officiële statistiek vs lage prijzen van grote
  ketens); calendar strip keeps werkdagen 21–25 / vrije dagen 26–27;
  P2 word note keeps 31 december as verplaatste rustdag, geen
  feestdag. Person consistent (je/jij in instructions, u nowhere in
  the Dutch layer; Russian вы-forms untouched in core text).
- Reader letters: no real letters; two editorial examples labelled
  `(пример от редакции)` plus Dutch disclosure
  `Er zijn geen echte brieven binnengekomen: dit zijn voorbeelden van
  de redactie. De belofte geldt voor VOL.10.` — VOL.10 intact.
  Calls renewed P2 (skating) and P5 (games/«Алиса») for VOL.10.
- Answers re-derived spot-to-full against stems: keys match core
  registry (p8 keydiff empty); arithmetic 610-357=253, 11 days
  31 Dec–10 Jan, model essay 84 words.
- Defect found by takeover and fixed: svglib `_D5_READER` cjk->latin
  (see SYNC-LOG.md). No other defect found in this self-check round.

## Gates (takeover5, scratch logs)

run.py TOTAL 150 / 0 overflow; check_core golden 8 BAD 0, gloss
fails 0, orphan [], collisions 0; occlusion 0 flags; boxtitle
80 titles 0/0/0; spill 0 SPILL (174 OBSERVE); p8 CLEAN.
Card visual check and PDF measurements: see WEEKLY-KIT.md.
