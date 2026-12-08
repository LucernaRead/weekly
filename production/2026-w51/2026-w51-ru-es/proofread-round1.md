# Proofread round 1 — 2026-w51-ru-es (self, 2026-12-07)

Scope: full read of `2026-w51-ru-es.text.md` (878 lines, 150 exercises)
+ visual check of all 8 rendered cards (`cards/*.png`, 1950×2700).

## Verdict: ZERO findings — no fixes needed, no FIX-LOG.md

## Text read (all 8 pages, ex. 1–150 + answers)

- All 150 exercises present, keys and notes match the translation map;
  ex. 71 key `трилогия` unchanged.
- No untranslated Russian explanation string remains: no `Пояснение`,
  no Russian `Вставьте`/`Выберите`/`Сопоставьте`/`Составьте`/`Перепишите`/
  `Перефразируйте`/`Сочинение` type or instr strings; the only `Страница`
  hits are the intended `(Страница N)` page tags in the P7 quotes.
- Spanish notes consistent with the W50 pair precedent: verb-pair notes
  use `→` (`идти → идёт`), word-gloss notes use `=` (`каток = pista de
  hielo`), grammar notes translated (`Sujeto + verbo + lugar`), dates in
  Spanish (`17 de diciembre`), proper names kept Russian (`Челябинск`,
  `Григоровича`, `Мацуев`, `Вильнёва`, `«Мельница»`); match-set labels
  translated with the dash dropped (`«Veladas» a`, `Kornev b`,
  `campeonato b`).
- P7 language-column paras kept Russian; only bridges, ex notes, clinic
  3rd strings, word etymology, disclosure and quote notes translated.
  Clinic: wrong sentence + correction kept Russian, note translated.
- F-MAIL: two editor's examples + Spanish disclosure carried over
  (`No ha llegado ninguna carta real: aquí hay ejemplos de la
  redacción. La promesa queda para el VOL.9.`); no reader letter invented.
- TO-FILL: 10 occurrences (9 lines) carried over verbatim, boxed,
  unfilled — Grand Prix Final results; First Channel Cup results/scores;
  KHL derby result; «Ёлки 13» box office; Moscow weather 14–20 Dec;
  «Щелкунчик» Navka show reviews/box office. Nothing invented.

## Visual check (all 8 cards)

- P1: badge line fits; `О ЧЁМ ПИШУТ LOS MEDIOS` at 24pt fits its cream
  box; weather TO-FILL boxed; photo + caption + credit clean; footer
  `Página 1 de 8`.
- P2: gloss boxes with `Nota —` prefix clean; word cards with Spanish
  glosses clean; exercises 11–28, sections A–D; rink photo clean.
- P3: gloss boxes clean; `ГЛАВНОЕ — КОРОТКО` / `КАК ПРОВЕСТИ ВЕЧЕР`
  boxes clean; Navka-show TO-FILL inline; exercises 29–46.
- P4: First Channel Cup table with `[TO-FILL: счёт]` ×3 + `Итоги турнира
  [TO-FILL]`; KHL table clean; closing para carries 2 TO-FILLs;
  exercises 47–64.
- P5: exercises 65–82 all present; ex. 82 body last ink baseline
  y=2557.22, ink bottom ≈2563, footer hline 2596 — ~33px clear (the
  flow cursor 2594 is para-gap bookkeeping, not ink).
- P6: calendar strip, chart 34/27/21/18% with bilingual disclaimer
  (Russian + Spanish append) clean; exercises 83–100.
- P7: A2/B1/B2 columns + Pushkin portrait clean; clinic box with
  Spanish notes clean; letters box + Spanish disclosure clean; 8 quotes
  with Spanish translations + `(Страница N)` tags clean; next-week band
  clean.
- P8: test sections A–H (113–150) + model essay (86 words) clean;
  ANSWERS title B-style does not overlap the right note
  (`Cada respuesta con una breve nota en español　✓ = redacción`);
  all 150 keys present in the answers section (verified in the SVG:
  numbers 1–150, none missing); LAST KEY BASELINE y=2547.28
  (`119. A — 11 de enero`, col 3), footer hline 2596 — ~45px clear;
  Morozko skipped by design (no room, same as core).

## Observations (inherited core geometry — NOT defects, NOT fixed)

1. P5 box title `«ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО` ink ends x=1902.3,
   +40.3px past its cream box edge (1862) and +17px past the right text
   margin (1885). Byte-identical in the FINAL core (same x/y/size);
   `boxtitle_check.py` flags it identically on core and edition.
   W50 precedent: inherited boxtitle overflow = observe, do not fix in
   the fan-out (fixing would change frozen Russian target geometry).
   Occlusion audit: 0 flags.
2. P1 `[BODY]` `2026 ` +16.7px (top-strip date line vs the tool's 1862
   frame) — identical in the core; same handling as (1).
3. P8-keys flow cursor (2275.34) is NOT the last baseline: the real last
   key baseline is 2547.28 (core: 2546.33, same pattern). Measured from
   the rendered card, per the task rule.
4. Gloss headword `масс-спектрометрия` wraps as `масс / спектрометрия`
   — identical in the core (hyphen-split word); `gates.py` compares
   hyphen-insensitively.
5. Junction spacing (Cyrillic↔Latin, measured on the rendered cards):
   460 junctions checked; smallest pixel gaps all explained, 0 real
   defects — 9 zero-gap hits are dark-band probe artifacts (kicker /
   next-week bands: background is dark green, the probe's light-background
   test cannot see a gap; crops viewed vs core, byte-identical, clear
   visible gaps), 2 are the `·` separator element between the paired
   runs, and `?` / `»` cases are punctuation correctly attached to the
   preceding word (`России? A.`, `Мосфильм» · C.`). Reduced gaps
   (0.5–1.4pt) with a clear visible gap are renderer characteristics,
   not defects; no glyph-touching junction found.
