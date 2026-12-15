# SYNC-LOG — W52 nl-ru fan-out (2026-12-14)

- Core copied from production/2026-w52/core-nl (FINAL round 3, four
  SHA verified before copying; see WEEKLY-KIT). Core copies of its
  proofread reports / FIX-LOG / nl-nl text moved to builder scratch
  core-copies/, not deleted.
- Translation: scratch map.json (254 entries [old, new, count]) +
  apply_map.py (two-phase: all counts verified on in-memory copies,
  abort without writing on mismatch; longest-first). Only explanation
  layer changed; Dutch articles, stems, keys, captions, TO-FILL
  markers untouched. Exceptions: keys 137/138 Russian, stems 139/140
  Russian, key 150 Russian (registry keydiff [137, 138, 150]).
- svglib.py: _D5_READER "cjk" → "ru" (Latin+Cyrillic sans in Noto
  Sans, serif Cyrillic in Noto Serif class; space run measured
  5.23 px at 21.5 px); D2 trailing-space fix ported as in nl-en.
- Layout shortening rounds (Russian runs longer than Chinese;
  qualifiers retained, never deleted to fit): P1 bridge «итог
  сборов», figures dates abbreviated «24 дек.»; P2 gloss «жарка в
  малых сковородках за столом … солнцестояние зимой»; P3 gloss
  «инсталляция света»; P8 answer notes (NK/ЧМ abbreviations,
  «Подл. + глагол»); P1 word-of-week gloss to two lines; P7
  clinic/word/letter Russian shortened; instruction «Сопоставьте
  слова»; boxtitle sub «В цифрах». Band subs measured one by one,
  right edge x=1832 (see WEEKLY-KIT).
- Parenthetical gloss spacing: space before «(» (P1 figures, P5
  box, P6 vuurwerk box), «) —» spacing.
- Render: lock + memory gate (available ≥500 MB, 1 s tight poll).
  Print/web raw → flate_to_jpeg (q80, or q85 if render diff
  >0.0005, recorded in WEEKLY-KIT); pdftotext identical.
- Gates all re-run on final build: freeze baseline 8/8 + diff,
  p8 CLEAN, occlusion 0, boxtitle 0 DEFECT, spill 0 SPILL.
- Not published: no insert, no commit, no push, index.json untouched.
