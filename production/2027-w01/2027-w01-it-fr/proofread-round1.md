# Proofread round 1 (builder self-check) — 2027-w01-it-fr

NOT FINAL. Builder self-check only; needs a fresh independent
zero-finding round before any publication.

- Core verified before copying: core-it FINAL (round3 independent,
  zero findings), four SHA match dispatch/KIT.
- Explanation layer translated to French (native-written) via
  map.json + apply_map.py (270 entries, 517 replacements, two-phase
  count-verified), plus length fixes: P4 gloss/caption (FLOW
  OVERFLOW), P3 gloss shortened (TEXTX/LINEX vs exercise header),
  four box titles kept Italian-only (IN QUESTO NUMERO, IL PROGRAMMA,
  I GIOVANI IN NUMERI, ERRORI TIPICI — bilingual forms crossed the
  page edge). Whole issue rebuilt after each fix; final build
  TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO
  WIDE / NOSPACE.
- Full read of the French layer in 2027-w01-it-fr.text.md (bridges,
  glosses, captions, instructions, furniture, answer notes):
  no leftover Italian explanation strings except core furniture kept
  by precedent (contents list, band subtitles' Italian half,
  exercise/article headings, week calendar and fact boxes).
  French checks: accents, « guillemets », espace avant ?/:/!,
  Niveau/Page furniture, answer notes agree with keys (p8 CLEAN).
- Dates/weekdays: TZ=Europe/Rome date -d — 2027-01-04 Monday,
  01-06 Wednesday, 01-10 Sunday; matches core.
- TO-FILL: 8 markers, same places as core, by design.
- Gates: freeze baseline 8/8; freeze diff added CJK 32 (all U+3000
  separators), added Latin 490 = French layer; p8 compare CLEAN
  150=150; occlusion 0 flags; boxtitle 24 titles 0 DEFECT/OBSERVE;
  spill 29 boxes 0 SPILL.
