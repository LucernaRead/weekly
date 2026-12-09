# WEEKLY-KIT — 2026-w51-de-ru (German core + Russian explanations)

- Edition: `2026-w51-de-ru`. Week: 14–20 December 2026. VOL.8.
- Target: German. Reader language: Russian (ru). Levels A2–B2. 150 exercises.
- Donor reference: `2026-w51-de-en` (FINAL). Translation-memory precedent:
  W50 `2026-w50-de-ru` (same pair, FINAL, furniture + P8 note rule);
  W51 `2026-w51-en-ru` (Russian type-label vocabulary);
  W51 `2026-w51-de-ko` (D2 fix + verify-check precedents).
- Status: FINAL candidate — one full self-proofread round with zero issues
  (`proofread-round1.md`). NOT published (no insert/commit/push by this build).

## §1 Frozen core (core-de, proofread round 5, 0 issues)

- 150 exercises: A2 69 / B1 68 / B2 13; by page 10/18/18/18/18/18/12/38.
- MUSTER 100 words. Lead «Vier Kerzen, ein Finale».
- Core SHAs (frozen, do not modify `core-de/`):
  - print `Die-Lucerna-VOL8-de.pdf`: 7,428,649 B,
    `cc4747e5988dfa8b6ecc26e4349ecdf1dba219245d0360e4e3276b90b2839b5d`
  - web `Die-Lucerna-VOL8-de-web.pdf`: 1,193,560 B,
    `1a85075675f315d10bbee968f27be59456519e09f94b08020b844c8856b88bd0`
  - ABSTRACT: 269 B,
    `3becb811480a21d25c63363243f0f7c7afdd5735b3fdd75f4a124548549a7306`
- This edition's SHAs:
  - `2026-w51-de-ru.text.md`: 55,805 B,
    `e2a8c4189a3bd392901ed36fe72fd5c4cc96812794f3e5d504d5f3fe77cfc3b8`
  - print `Die-Lucerna-VOL8-de-ru.pdf`: 7,620,854 B,
    `dba7947046a57d64cd53d157d53c626ae3ab10662dd6b26f639c071a3240c61e`
  - web `Die-Lucerna-VOL8-de-ru.web.pdf`: 458,404 B (slimmed, see SLIM-LOG.md),
    `a1cab27984fd1c86d9ed356b4e1cbe4bce184ef8ecf09fe75fadfb9bbe23d420`
  - ABSTRACT: 659 B,
    `5a289966563e21eeef0509f6f0130cc3e8c27ec658325be5ef726658d79803bc`

## §2 Translation scope (fan-out only)

- Translated ONLY the explanation layer into Russian: bridges/glosses, vocab
  `words` lists, P7 `tb` explanations after `=`, clinic notes (3rd element),
  P7 intro at y=262, `defer`, word-of-week explanation, phrases 2nd elements,
  masthead/tagline/top strip, "More on page 3", BLITZQUIZ caption,
  "Answers on page 8", "The data of the week", etvous, instr + type labels,
  P8 key notes (4th arg) and match_set note lists.
- FROZEN (German, untouched): articles, headlines, exercise stems/options/
  matching words, keys (3rd arg), MUSTER text, captions, heads, box titles/
  items, chart labels, table rows, P7 lesson paras/examples, clinic wrong/
  right sentences, `label`/`invite`/reader letter, teaser, P8 writing prompt,
  `— SEITE n —` separators.
- P8 note rule (W50 de-ru precedent): translate German explanatory words;
  keep bare dates, arithmetic, scores, money amounts, times, verb forms,
  compound splits, and notes identical to the key; counts with German unit
  words ARE translated (e.g. `42 Stimmen`→`42 голоса`).
- 84 of 150 notes translated; registry freeze: page/level/key identical
  150/150, notes differing exactly 84 (all intended translations).

## §3 Russian furniture (W50 de-ru verbatim, VOL.7→8)

- Footer: `Die Lucerna　НЕМЕЦКИЙ ЕЖЕНЕДЕЛЬНИК VOL.8　Немецкий текст　Пояснения на русском`;
  page line `Страница {n} из {total}`; gloss prefix `Прим. — `;
  P8 separator `— Страница {pg} —`; `Варианты:`; top strip
  `WÖCHENTLICH AUF DEUTSCH　РАЗ В НЕДЕЛЮ`; subtitle
  `НЕМЕЦКИЙ ЕЖЕНЕДЕЛЬНИК　VOL.8　ЧЕТВЁРТЫЙ АДВЕНТ И ФИНАЛ ПО ГАНДБОЛУ`
  (spacing 5; measured width 1563.5 < 1774 limit); tagline
  `ТЕКСТ НА НЕМЕЦКОМ　ПОЯСНЕНИЯ НА РУССКОМ — ВЫПУСК ДЛЯ РУССКОЯЗЫЧНЫХ ЧИТАТЕЛЕЙ`;
  P8 band `ÜBUNGEN & ANTWORTEN　Упражнения и ответы` /
  `SCHLUSSTEST　Итоговый тест　Alle Antworten unten auf dieser Seite　Ответы внизу этой страницы`;
  MUSTER `MUSTER　Образец текста (100 слов)`; ANTWORTEN header
  `ANTWORTEN　Все ответы с пояснениями (стр. 1–8)`.
- Type labels ARE translated to Russian (departing from W50 de-ru, which kept
  German labels) because the W51 siblings and the task brief require the
  explanation layer fully in Russian: Lückentext→Заполнение пропусков,
  Multiple Choice→Выбор ответа, Richtig oder falsch→Верно или неверно,
  Satzbau→Построение предложений, Umschreiben→Перепишите,
  Wortpaare→Подберите слова, Dialog→Диалог, Schreiben→Письмо.
  Instr: Ergänzen→Дополните, Rechnen→Посчитайте, Entscheiden→Решите,
  Ordnen→Упорядочите, Ordnen Sie zu→Сопоставьте, Umschreiben→Перефразируйте.

## §4 Images (from core-de KIT §4 / assets/CREDITS.md, all PD/CC0, reused as-is)

- P1 `adventskranz4.jpg` (CC0, PHILIP János 2015).
- P3 `weihnachtsmarkt1930.jpg` (Wilhelm Ritter, d. 1948, PD).
- P4 `kopfball.jpg` (DVIDS, PD).
- P7 `lesesaal.jpg` (Carol M. Highsmith, PD).
- P8 `fussball1905.jpg` (unknown photographer 1905, PD).
- P5/P6 use self-made charts. `assets/` copied from core-de incl. CREDITS.md.

## §5 Build steps (all Python via tools/venv/bin/python)

1. Scratch: `goals/lucernaread-social-media-operations/hidden_files/w51/
   scratch-fanout-de-ru-dec09/` — `build/` (working copy), `build-core/`
   (core reference), `map_ru.py` (89 plain EN→RU rules + 84 note
   translations) + `apply_map.py` (two-phase, count-asserted; PAIR-fragment
   fallback for ex90 note `39 von 83`, which also occurs in frozen chart
   data) + `patch_build.py` (dy floor, svglib D2 fix, render filenames,
   verify.py adaptation). Donor: de-en (already carries the fan-out
   structure + P2 dy floor 1545).
2. `run.py` in `build/` (rc=0, TOTAL 150, 0 FLOW OVERFLOW / TOO WIDE).
   Flow ends: P1-headline 1836, P1-quiz 2486, P2-feature 1418, P2-ex 2275,
   P3-main 1374, P3-ex 2287, P4-ex 2283, P5-ex 2220, P6-ex 2315,
   P7 col3 1484.0, P8-battery 1274, P8-keys 2423 (bottom 2560).
   P8 last content baseline (measured from rendered SVG): y=2552.0,
   8 px above the 2560 content bottom; footer at 2624.
3. `verify.py` in `build/` then in the edition dir (rc=0 both; SVGs
   byte-identical after re-run; numbering continuous 1–150; P8 min font
   13.0 SVG units = 9.75 pt (floor); MUSTER 100 words; no CJK; no forbidden
   terms; footer + `Страница N из 8` on all 8 pages).
4. Render under the shared lock (`tools/render.lock.d`, 3-line owner.txt,
   memory ≥500 MB re-checked before each page): `render_serial.py` p1–p8 +
   `pdf` merge → print PDF (7,620,854 B); `tools/webpdf.py svg/
   Die-Lucerna-VOL8-de-ru.web.pdf` → fat web PDF (1,304,685 B, 52,022 text
   bytes), then slimmed by hand — see SLIM-LOG.md (458,404 B, 5/5 DCTDecode).
5. `.text.md`: `export_text_de_ru.py` (recording-stub exporter adapted from
   the preserved W51 en-ru `export_text_fanout.py`; stub mirrors svglib
   public names incl. `text_w`; Flow stub tracks the `y` cursor; ANTWORTEN
   cut; answers appended from the registry in-process — the
   `append_answers.py` fullwidth-bracket path is NOT used). Structural check
   vs de-en: EXERCISE 124/124, MATCH 24/24; registry keydiff vs core [].
   Item 150 verified: `150. [B1] Письмо — offene Aufgabe (оценивается свободно)`.

## §6 Fixes during this build

1. **P7 NOCH EIN WORT SPILL (spill_sweep).** Russian word-of-week gloss
   wrapped to 4 lines in the fixed 150-high box (4th line `горят` +15.33 px
   below the box bottom). Fix (W50 de-ru fix1 precedent): shortened the
   gloss to 3 lines in `content7.py` —
   `«der Adventskranz» (страница 1): венок с четырьмя свечами. В четвёртый
   Адвент горят все.` — re-ran run + all gates; P7 col3 ends 1484.0 (same
   as core). No geometry change.
2. **P1 SPILL is pre-existing, verified benign.** `spill_sweep` reports 1
   SPILL on P1 (`Mittwoch, 2. Dezember. (Seite 5)`, BELOW +10.40 px,
   box bottom 2290.0) — byte-identical in core-de and de-en (same text,
   same +10.4). Visual check on the rendered card: the line sits INSIDE
   the KURZ & GUT box fill with margin; the tool's declared box rect is
   ~10 px shorter than the drawn rect. No change made.
3. **verify.py pageline/subtitle checks.** Cyrillic runs split in raw SVG,
   so both checks use joined-text matching (same fix de-ko used).
4. **Exporter gaps found while adapting the en-ru exporter:** `text_w`
   missing from the stub (content12/56/8 call it); Flow stub lacked the
   `y`/`x`/`w`/`p` cursor attributes (content34/7/8 read `flow.y`).
   Fixed in `export_text_de_ru.py` (stub mirrors svglib public names;
   Flow tracks a cursor). After fixes: EXERCISE 124/124, MATCH 24/24.

## §7 Gates (logs in scratch-fanout-de-ru-dec09/)

- `freeze.py baseline` (core re-render): **8/8 byte-identical**; core SVGs
  unchanged by the run.
- `freeze.py diff` core vs edition: added CJK 6, all U+3000 separators
  (3 on P1, 3 on P8 — same as de-en); added Latin 199 — fully adjudicated:
  P1–P7 are run-split fragments of frozen German text (gloss/vocab
  headwords, P7 tb fragments, `VOL.8` footer splits); P8's 126 are key-flow
  fragments re-split at Russian note boundaries. Removed strings are all
  German furniture/explanation strings or their run-split fragments; no
  article text, exercise stem, or key removed. **PASS.**
- `p8.py compare`: **CLEAN** — missing=[] extra_count=0 uncertain=[]
  keydiff=[] (150/150 noted).
- `occlusion_audit.py` (selftest OK): **0 flags**.
- `boxtitle_check.py`: **0 DEFECT** (32 titles, 490 body lines).
- `spill_sweep.py`: 1 SPILL — the pre-existing P1 item (§6.2, verified
  benign); the P7 item was fixed to 0. 103 OBSERVE.
- `pdftotext` print vs web (slim): **byte-identical** (109,906 B each).
- Web PDF slimming: 5/5 DCTDecode (pikepdf), render diff worst 0.000332 ≤
  0.0005 gate — see SLIM-LOG.md.
- `.text.md` structural check vs de-en: EXERCISE 124/124, MATCH 24/24;
  every remaining line difference is an English→Russian explanation
  translation (0 de-ru diff lines without Cyrillic).
- Visual proofread round 1 (`proofread-round1.md`): all 8 cards + P8 keys
  at native resolution — **0 issues**. FINAL candidate.

## §8 TO-FILL (carried verbatim from core)

Handball-EM final + semi results; Bundesliga MD14 results; Darts-WM R1
results; Bundesrat Pflege decision result (Fri 18 Dec); Sachsen-Anhalt vote
result; real reader letters. Nothing invented.

## §9 Notes

- P2 RECHNEN dy floor 1545 kept from de-en (same geometry hazard).
- svglib.py: D2 trailing-space fix ported verbatim from de-ko (16 lines);
  diff vs core-de svglib is only that block. Subtitle spacing kept at 5.
- `.py` build sources are never edited with muse.write/edit (they strip
  bracketed text / flatten indentation); all source edits via exec Python
  replacement scripts with asserted counts.
- `append_answers.py` has a fullwidth-bracket bug — not used here; the
  `.text.md` Answers appendix is written from the registry in-process.
- Render lock: `tools/render.lock.d/` did not exist; claimed with a single
  `&&`-chained command + EXIT trap, 3-line owner.txt, released by trap.
  Memory during render: 883–1019 MB available.
