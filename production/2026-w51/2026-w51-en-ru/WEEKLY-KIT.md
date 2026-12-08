# WEEKLY-KIT — 2026-w51-en-ru

English target content, Russian reader explanations. VOL.8, week Dec 14–20, 2026.
Source: FINAL core `core-en` (independent round 3, 0 issues). 8 pages, 150 exercises
(A2 58 / B1 68 / B2 24), model text 99 words. Lead: "THREE FINALS, TWELVE DAYS".
6 TO-FILL (T1–T6), carried verbatim from the core. No commit, no push (task rule).

## Build

1. Copy the FINAL core sources into `2026-w51-en-ru/` (`.py` build sources + `assets/`).
2. Translation map: `scratch-fanout-en-ru-dec07/map.json` (170 entries, explanation layer
   only — articles, exercises, keys, model text byte-identical to the core). Apply with
   `apply_map_ru.py` (169 entries + 1 targeted entry for `Paraphrase`).
3. Russian furniture (W50 en-ru precedent): footer
   `The Lucerna　АНГЛИЙСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.8　Английский текст　Пояснения на русском`;
   `Страница {n} из {total}`; gloss prefix `Прим. — `; bridge prefix `Прим.: `;
   P8 separator `— Страница {pg} —`; `Варианты:`; type/instruction names in Russian.
   Top strip shortened to the W50 form
   `WEEKLY IN ENGLISH　Настоящая жизнь — на английском` (the full version left only a
   10.1 px gap to the date block). Kicker
   `АНГЛИЙСКИЙ ЕЖЕНЕДЕЛЬНИК · VOL.8 · CITY · SPOTY · THE JUNGLE` at spacing 5.5.
4. Build ONLY in a scratch copy (`scratch-fanout-en-ru-dec07/build-copy/`): run
   `run.py` + `dump_reg.py` with `tools/venv/bin/python`. Never run in the edition dir.
5. Render under the shared lock (`tools/render.lock.d/`, single &&-chained claim;
   5-second foreground tight poll allowed after repeated 2-minute misses).
   `render_driver_tight.sh` in the scratch dir (filenames fixed to en-ru).
6. Export text with `export_text_fanout.py` → `2026-w51-en-ru.text.md`.

## Fixes during the build

- P1 SEARCHES caption overflowed the page edge (occlusion EDGE ×2, boxtitle +15.5 px):
  caption shortened to the W50 form `Относительный интерес, не цифры.` (342.5 px, fits
  the 378.5 px box). Rebuilt (build 2: only `p1-front.svg` changed), re-rendered,
  occlusion + boxtitle re-run clean.

## Cascade fixes (2026-12-07, core-en build 7 E1–E4 + P7; see FIX-LOG.md)

- E1 `three days` → `two days` (4×: lede, closing, golden sentence, Q102 stem);
  E2 `Josh Tongue comes in for Gus Atkinson. Mark Wood is already out of the rest of
  the series with a knee injury.`; E3 daylight/red-ball WHY ADELAIDE? box; E4 `more
  than double the 750,000`. ABSTRACT unchanged (no films-gap mention).
- P7: golden-quote line-height 1.42 → 1.32, attribution 1.40 → 1.30 (prescribed values
  sufficient on first try; 1.22 not needed). 8th attribution now in-column at
  x=538.5, y=2540.76; 8/8 attributions in the middle column; drills column top clean.
- `.text.md` re-export also corrected one stale line (P1 caption, pre-build-2 wording).
- Self-proofread round 2: FINAL — 0 issues (`proofread-round2.md`); a fresh independent
  round still follows per SOP §8. All gates re-green (see Gates above).

## Gates (all green, 2026-12-07 UTC)

- Freeze baseline 8/8 (build-2 SVGs; p1 `4a55f53b…`, p2 `f871d35d…`, p3 `1b9f9184…`,
  p4 `eb07f7bb…`, p5 `5f929f18…`, p6 `74ab7d9c…`, p7 `6c8082d8…`, p8 `77507168…`).
  Cascade (2026-12-07): only p3/p4/p5/p7 changed vs build 2 (core build-7 E1–E4 + P7
  spacing fix); p1/p2/p6/p8 byte-identical. Freeze diff core build 7 → edition:
  148 added Latin strings, added CJK 9× U+3000 — identical to the build-2 state.
  P8-keys last baseline 2558.8 (measured on the rendered card, inside the 2560 guide).
  P7 8th attribution now in-column at x=538.5, y=2540.76 (golden 1.32 / attribution
  1.30; P7-main flow end 1948 → 1841).
  Freeze diff core → edition: +9 CJK chars (all U+3000 furniture separators);
  148 added Latin strings, all Russian explanation layer; no article text removed.
- P8 extract 150/150; compare vs core CLEAN, missing=[], extra=0, keydiff=[].
  Three-way check: registry vs core 150/150; printed keys 150/150 by direct verbatim
  prefix check (script parser reports 141/150 — known parser limitation, same as en-de:
  9 page-group boundary keys glue to the `— Страница n —` separators); key-in-article
  150/150. (Cascade re-check 2026-12-07: printed keys 150/150 in the print-PDF text
  layer, no SVG fallback needed.)
- Occlusion audit 0 flags; boxtitle_check 0 DEFECT (22 titles, 356 body lines);
  spill sweep 0 SPILL (201 OBSERVE); font minima 11.25 pt (floor 9.75 pt).
  (Cascade: spill 203 OBSERVE, boxtitle 356 lines — E2 re-wrap.)
- Print vs web PDF text byte-identical (51,107 B).
- Spacing check: 155 Latin/Cyrillic junctions measured on the cards; 11 at 0–1 px are
  the `(word →` / `(word = Russian` P8-keys pattern where the 3.7-unit space advance
  is present in source + SVG and the ink gap is consumed by glyph bearings — the FINAL
  core shows the identical 0 px gaps at the same positions. Not a defect; no fix.
- Proofread round 1 (full round on the rendered cards): FINAL — 0 issues
  (`proofread-round1.md`).

## Artifacts (SHA-256)

- Print PDF `The-Lucerna-VOL8-en-ru.pdf` — 16,788,940 B —
  `9595200fe06ddfe12ae79d082a4ce088f1c653ccdf833fd1b4bd30605d58d66f`
- Web PDF `The-Lucerna-VOL8-en-ru.web.pdf` — 1,950,792 B —
  `60ed374e1f7ca4f360fce93a4dc6f7143cfdd97e8308d37bc09d481dc0cb81be`
- `2026-w51-en-ru.text.md` — 58,004 B —
  `730c20e12d44ab170db8af398d2f032bb55d30bb05f44b2df695d21019f35e50`
- `ABSTRACT.txt` — 566 B —
  `8516c63887003bc15466eda94a6ed4abb4639a9f1aeae49792de91ec57ee8491`
- Core print (reference, build 7): 16,610,833 B, SHA `645b5fea…`; core web: 1,837,355 B,
  SHA `a1b0a28c…`.
- Pre-cascade values: print 16,788,895 B `d4899806…`; web 1,950,736 B `8be07072…`;
  text 57,951 B `7cda9408…` (ABSTRACT unchanged).

## Notes

- Ex. 71 key `accounts` unchanged. Q150 key kept in English
  (`open question — see the writing box; model text in the box`) with the Russian note
  `Оценка по содержанию`.
- F-MAIL: editor's example letter + disclosure carried over; no reader letter invented.
- P2 weather box: core TO-FILL carried verbatim; no temperatures invented.
- Scratch/logs: `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-en-ru-dec07/`
  (map, drivers, gate logs, measurement scripts); cascade:
  `…/hidden_files/w51/scratch-cascade-en-ru-dec07/` (build copy, gate logs, render
  driver, three-way check).
- Precedents: W50 `2026-w50-en-ru` (furniture), W51 `2026-w51-en-de` (three-way-check
  parser note, P8 last-baseline lesson).
