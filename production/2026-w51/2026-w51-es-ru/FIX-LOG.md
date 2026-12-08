# FIX-LOG — 2026-w51-es-ru (Spanish target, Russian explanations)

Fan-out from core-es (FINAL 2026-12-07). Spanish target text byte-identical
to the core; only the Russian explanation layer was written, then shortened
in the passes below where the Russian text wrapped wider than the Chinese
it replaced. No fix touches a Spanish target string, a key, or a TO-FILL —
EXCEPT Pass 8 (build 7, Stranger Things anniversary reframe), which
deliberately changes Spanish target strings in THIS EDITION ONLY per the
coordinator brief (core untouched); no key changes there either.

## Pass 1 — initial fan-out (build 1)

CJK inventory: 255 distinct literals, 468 occurrences (identical to es-it).
Translation table keyed by the es-it table's Italian values (`T = {zh:
RU[it]}`); map built (259 entries, 472 replacements) and applied cleanly.
Residual CJK: 0 in content\*.py/bslib4.py/render.py/run.py (only svglib.py
comments + one docstring remain, not rendered).

Build 1: TOTAL 150; 0 overflow except P8-keys (6 warnings, flow ended
2590, bottom 2560) and P7 col3 ending 2016.93 (core 1963.89, +53.04).

## Pass 2 — fix2.py (build 1 → build 2, 6 replacements)

P7 col3 growth was exactly the two clinic notes wrapping to 2 lines each
(2 × 19.5×1.36 = 53.04 px). Both shortened to 1 line (measured):

- Clinic note 1: `После «he» ставится причастие прошедшего времени.` →
  `После «he» ставится причастие.` (content7.py:71; 533.1 → 310.4 px)
- Clinic note 3: `«cuando» + будущее время: сослагательное наклонение.` →
  `«cuando» + будущее: сослагательное.` (content7.py:73; 548.3 → 359.3 px)

P8-keys: four notes shortened to 1 line each (verified with `wrap()` at
13.5 serif in 422.5 px):

- Q15 (content12.py:266): `Ярмарка Санто-Томас в Бильбао — в понедельник,
  21 декабря` → `Ярмарка в Бильбао — понедельник, 21 декабря`
- Q29 (content34.py:68): `Номинантов на «Гойю» объявят во вторник,
  15 декабря, в 11:00` → `Номинанты на «Гойю» — вторник, 15 декабря, 11:00`
- Q32 (content34.py:74): `«Мстители: Судный день» выходят в четверг,
  17 декабря` → `«Мстители» выходят в четверг, 17 декабря`
- Q69 (content56.py:77): `Финал — в четверг, 31 декабря, также в
  кинотеатрах США` → `Финал — в четверг, 31 декабря, и в кино США`

Build 2: P7 col3 ends 1963.89 = core exactly. P8-keys overflow warnings
byte-identical (still 6) despite the four shortenings: the flow end y is
pinned by the clamp (last entry renders at 2560 + its own height), so the
end y does not move until the overflow is fully cleared; the simulator
confirmed the warnings dropped 6 → 5 and the four entries did drop from
2 lines to 1. The remaining overflow needed more lines saved (pass 3).
Rejected as fix levers: the Corazonada note (2 lines, 741 px total, cannot
reach 1 line) and the ldcn note (all candidates stayed 3 lines).

## Pass 3 — fix3.py (build 2 → build 3, 13 replacements)

Thirteen more P8-key notes shortened to 1 line each (all verified 1 line
with `wrap()` at 13.5 serif in 422.5 px before applying):

- Q56: `(важнее товарищеского матча)` → `(важнее матча)`
- Q57: `(очень много болельщиков)` → `(много болельщиков)`
- Q81: `1-й том вышел 26 ноября и ненадолго обрушил платформу` →
  `1-й том вышел 26 ноября, платформа рухнула`
- Q82: `Пока неизвестно, поедет ли победитель на «Евровидение»` →
  `Пока неизвестно`
- Q85: `Без абсолютного большинства нужно договариваться с другими` →
  `Без абсолютного большинства — переговоры`
- Q89: `Фейхоо договаривается об инвеституре с Абаскалем за закрытыми
  дверями` → `Фейхоо договаривается с Абаскалем` (the closed-door detail
  stays in the exercise stem, "a puerta cerrada")
- Q92: `Во втором голосовании достаточно простого большинства` →
  `Во втором голосовании — простое большинство`
- Q95: `Рождественская кампания создаст 588 365 контрактов` →
  `Кампания создаст 588 365 контрактов`
- Q96: `Пенсионный возраст вырастет до 67 лет с 1 января 2027 года` →
  `Пенсионный возраст — 67 лет с 1 января 2027 года`
- Q91 + Q127 (shared note, both files): `Голосование по инвеституре
  ожидается 15–20 января` → `Инвеститура ожидается 15–20 января`
- Q132: `Заголовок объединяет два города и неделю Рождества` →
  `Заголовок: два города и неделя Рождества`
- Q133: `Сначала время, потом глагол` → `Время — в начале`
- Q139: `cesta de Navidad = рождественская корзина` → `cesta = корзина`
  (the key already contains "cesta de Navidad")

Build 3: TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE. P8-keys ends 2550
(bottom 2560). P7 col3 1963.89 = core.

## Pass 4 — fix4.py (build 3 → build 4, 7 replacements)

Gates on build 3: occlusion 5 flags, boxtitle 1 DEFECT, spill 1 SPILL.

- [TEXTX/COVER] P7 quotes sit in fixed 108 px slots; three Russian
  glosses wrapped to 2 lines and overlapped the next quote / the footer
  band. Shortened to 1 line each (measured with `wrap(..., 'sans',
  False, 19.5, 917)`):
  - Quote 1: `Дети из Сан-Ильдефонсо поют номера и призы, один за другим,
    в прямом эфире по ТВ и радио.` → `Дети Сан-Ильдефонсо поют номера и
    призы в прямом эфире.` (the "one by one / TV and radio" detail stays
    in the Spanish line above it)
  - Quote 4: `Церемония «Гойи» состоится в субботу, 6 февраля 2027 года,
    в «Наварра Арене» в Памплоне.` → `Церемония «Гойи» состоится в
    субботу, 6 февраля 2027 года, в Памплоне.` (the venue stays in the
    Spanish line above it; not flagged by the audit — 9 px clear — but
    also 2 lines in a 108 px slot, shortened for the same reason)
  - Quote 7: `В первом голосовании кандидату нужно абсолютное
    большинство: 176 мест из 350.` → `В первом голосовании нужно
    абсолютное большинство: 176 мест из 350.` (the candidate stays in
    the Spanish line above it)
- [COVER] P4: the ¿Y TÚ? Russian prompt wrapped to 5 lines; its last
  word `пришли` landed on the fixture-band top edge (baseline y=1156.72
  vs band 1156.0, 35% of ink covered). Shortened to 4 lines (measured):
  `Ты смотришь Кубок на стадионе скромной команды или дома по
  телевизору? Кто выиграет 17-й тур? Напиши два предложения по-испански
  и пришли.` → `Ты смотришь Кубок на стадионе скромной команды или по
  телевизору? Кто выиграет 17-й тур? Напиши два предложения и пришли.`
  (`дома` and `по-испански` are redundant with the Spanish prompt above
  it). P4 col3 now ends 1134.0, 22 px clear of the band.
- [BOXTITLE DEFECT] P1 title `EL SORTEO EN CIFRAS　В цифрах` over
  +11.9 px (regression vs core −18.0). W50 es-ru precedent: bare noun.
  → `EL SORTEO EN CIFRAS　Цифры` (measured width 487.4 → 456.5 px;
  now over −15.9 px). The P5 `BENIDORM FEST, EN CIFRAS　В цифрах` title
  gets the same term for consistency (over +86.5 → +58.7 px, still an
  inherited-class OBSERVE — the Spanish head alone already overflows the
  box in the core by +17.7 px).
- [SPILL] P1 BREVES box: `bajo la lluvia.` +10.40 px below the drawn box
  (bottom 2290). Verified the SAME spill exists in the core (core spill
  sweep also 1 SPILL, identical box/line) — inherited, not a fan-out
  regression. Fixed in this edition only (core untouched), same as es-it
  fix4: content12.py:144 box height 416 → 432 (bottom 2306; next text at
  y=2348, 42 px clear).

Build 4: TOTAL 150, 0 overflow; occlusion re-run 0 flags; boxtitle
re-run 0 DEFECT, 2 OBSERVE (both inherited in class from the core: P2
`Рождественские` +175.0 vs core +112.0; P5 `Цифры` +58.7 vs core +17.7;
both overhang into empty column space, no overlap, no clip); spill
re-run 0 SPILL, 136 OBSERVE. Only p1/p4/p5/p7 SVGs changed build 3 → 4.

## Pass 5 — record update (no content change)

`update_records.py`: applied the fix2/fix3/fix4 Russian string changes to
`translations.py` + `map.json` (25 pairs; no old string remains), so a
future re-application of the map reproduces the shipped edition. Neither
file is read by the build.

## Pass 6 — fix5.py (build 4 → build 5, 2 replacements; independent proofread round 2, F4/F5)

Both sentences use copular "ser", so neither has a direct object — the
inherited "дополнение" analysis was wrong in both notes
(core-inherited from the Chinese "主语 + 动词 + 宾语"). Keys (Spanish
target) untouched.

- Q45 (content34.py:106): `Подлежащее + глагол + дополнение + время` →
  `Подлежащее + глагол-связка + именная часть + время` ("será" is the
  copula; "Capital Europea de la Cultura" is the predicative, not a
  direct object).
- Q135 (content8.py:65): `Подлежащее + глагол + дополнение` →
  `Время + глагол-связка + подлежащее` ("El sábado" is a time
  adverbial; "la gala" is the subject).

Line shape measured before applying with the build's own `wrap()` at
13.5 serif in 422.5 px: both build-4 entries already wrapped to 2 lines
in the P8-keys block, and both replacements stay at 2 lines (note 45:
301.8 → 369.2 px alone; note 135: 245.9 → 252.3 px alone), so the
P8-keys flow end stays 2550/2560. The notes are longer than the
originals (45: 40 → 50 chars; 135: 32 → 34 chars) because a correct
analysis must name the copula and the predicative; no shorter correct
Russian phrasing fits the sibling notes' pattern. Both corrections
verified on the rendered P8 card (crops in the fix-5 scratch dir).
After the fix, no note in the registry contains "дополнение"
(0 hits in registry.json + text.md).

Checker fix (F2, `three_way_check.py` in the build scratch): check (c)
tested `e["type"] == "Completare frasi"` but the registry types are
Russian, so it matched 0 items while printing "150 checked,
missing=[]" — vacuous. Fixed to test "Дополнить предложения" and to
print the actual counts (47 items, 32 alpha first word, 0 missing; all
types 133 alpha, 0 missing). The note-strip fix itself (35 notes
contain " — ") was verified correct and untouched.

Record correction (F3): KIT §3 "added Latin strings 136" was a stale
build-3 number; the build-4 re-run measured 137 and the build-5
re-run confirms 137. Corrected in WEEKLY-KIT.md §3.

Record update (update_records5.py, no content change): the same 2
fix5 pairs applied to `translations.py` + `map.json` (2 entries); no
old string remains.

Build 5: TOTAL 150, 0 overflow; P8-keys ends 2550; P8 last baseline
re-measured 1904.8 pt = SVG 2539.7, 56.3 px clear (identical to build
4); all gates re-run green (see WEEKLY-KIT.md §3). Only the p8 SVG
changed build 4 → 5. Slimming now also runs `font_dedup.py` on the
print PDF (build 4 never did): 521,147 → 390,048 B; the 12 per-page
Noto CJK SC subsets are the U+3000 spaces + P7 full-width parens,
merged into 4 fonts — text layer byte-identical, P7 parens visually
verified. (This corrects the build-4 KIT claim that the print PDF
"embeds only Latin glyphs".)

## Pass 7 — fix6.py (build 5 → build 6, 1 replacement; coordinator re-check F6)

Found AFTER round 3 returned FINAL: P8 note 14 names the WRONG square.
`«Навиденья» на Пласа-Майор — до 7 января` (La Navideña at Plaza
Mayor until Jan 7) is wrong — La Navideña is at Plaza de España
(Nov 21–Jan 7, with the ice rink); the Plaza Mayor market ends Dec 31
(the edition's own lines 215/937 state that market fact correctly —
NOT touched, nor the Q on 104 casetas, content12.py:282). Core-inherited
(core-es text.md:1775 "14. 7 — 马约尔广场 Navideña 开到 1 月 7 日") —
fixed in THIS EDITION ONLY, core untouched. Keys (Spanish target)
untouched.

- Q14 (content12.py:264): `«Навиденья» на Пласа-Майор — до 7 января`
  → `«Навиденья» на Пласа-де-Эспанья — до 7 января`.

Transliteration: the edition has no Cyrillic transliteration of "Plaza
de España" elsewhere — the article (line 211) and the exercise stem
(content12.py:265) use the Latin "La Navideña de la Plaza de España";
the only Russian rendering is the translated "Каток — на площади
Испании" (ice-rink question, content12.py:289). The note follows the
edition's transliterated square-name convention ("Plaza Mayor" →
"Пласа-Майор"), so "Plaza de España" → "Пласа-де-Эспанья" by the same
rule.

Why two proofread rounds and the coordinator's family sweep all missed
it: they grepped the Latin script "Plaza Mayor" while this edition
names the square in Cyrillic ("Пласа-Майор") in the note. Consequence
recorded in KIT §8: the build-5 round-3 FINAL verdict does not stand.

Line shape measured before applying with the build's own `wrap()` at
13.5 serif in 422.5 px: the full P8-keys entry "14. 7 — «Навиденья»
на ... — до 7 января" stays 1 line (48 → 53 chars), so the P8-keys
flow end stays 2550/2560 and the P8 last baseline stays 1904.8 pt =
SVG 2539.7 (56.3 px clear). The corrected entry was verified on the
rendered P8 card (p8-note14.png in the fix-6 scratch dir).

Record update (update_records6.py, no content change): the same pair
applied to `translations.py` + `map.json` (1 entry); no old string
remains.

Build 6: TOTAL 150, 0 overflow; P8-keys ends 2550; P8 last baseline
re-measured 1904.8 pt = SVG 2539.7, 56.3 px clear (identical to build
5); all gates re-run green (see WEEKLY-KIT.md §3). Only the p8 SVG
changed build 5 → 6. Freeze diff added-Latin stays 137 (the note
change is Cyrillic-only; the 137→138 the fix brief expected did not
happen — 137 is the true measured number); p8 strings +1005 vs build
5's +1003 (the extra 2 are re-split runs of the corrected note).
Gate-script note: gates6.sh as first written omitted the `--total 150`
the p8 compare tool requires (the same omission as gates5.sh, which
also logged rc=2 in build 5); the compare was re-run with `--total
150` on the same build-6 artifacts, rc=0 CLEAN, and gates6.sh is now
fixed. Slimming as build 5: print 521,318 → 390,184 B (fat 1,780,145
B); web 429,685 B (fat 566,359 B); text layer byte-identical across
print/web and fat/slim (57,585 bytes plain, 120,574 with `-layout`).

## Pass 8 — fix7.py (build 6 → build 7, 9 replacements; independent proofread round 4, F1 + coordinator scope addition)

The P5 «Stranger Things» item presented the season-5 release as arriving
in December 2026. It aired in 2025: Volume 1 premiered Wednesday
26 November 2025, Volume 2 Thursday 25 December 2025, the finale
Wednesday 31 December 2025 (`date -d` verified; the edition's weekdays
Friday 25 / Thursday 31 match 2026, not 2025). Core-inherited (core-es
content56.py) — fixed in THIS EDITION ONLY, core untouched. The
coordinator-set pattern, identical to es-pt build 10 / es-ja build 7 /
es-zh-tw build 6; Spanish strings verbatim from the brief, Russian
glosses mine in this edition's style. The fix reframes the item as an
anniversary: the show came out a year ago; Dec 25, 2026 is a rewatch.

- Article para (content56.py:24): "el viernes 25 de diciembre llega a
  Netflix el volumen 2 ..." → "hace un año, el jueves 25 de diciembre
  de 2025, llegó a Netflix el volumen 2 ..."; "se estrenó" → "se había
  estrenado"; "el jueves 31 de diciembre" → "el miércoles 31 de
  diciembre"; "¿qué pasará con Once y con Vecna?" → "¿qué pasó con
  Once y con Vecna?"
- Fact box (content56.py:29): "25 — de diciembre, viernes:
  «Stranger Things», volumen 2 (пятница, 25 декабря: «Очень странные
  дела», 2-й том)" → "25 — de diciembre, jueves: «Stranger Things»,
  volumen 2, hace un año (четверг, 25 декабря: «Очень странные дела»,
  2-й том, год назад)". The row now wraps to 2 lines ("год назад)"
  alone on line 2, measured first with the build's own `wrap()` at 21
  serif); the box auto-sizes, and es-pt's shipped fact-box row also
  wraps to 2 lines — accepted pattern outcome.
- shb (content56.py:39): "el viernes 25 llega «Stranger Things»." →
  "el viernes 25 vuelve «Stranger Things», un año después."
  ("viernes 25" stays — Dec 25, 2026 IS a Friday; present-day rewatch.)
- etvous (content56.py:51): "¿Ves «Stranger Things» el 25 o esperas
  al final?" → "¿Vuelves a ver «Stranger Things» el 25 o esperas al
  final?"; gloss "«Очень странные дела» ты смотришь 25-го ..." →
  "«Очень странные дела» ты пересматриваешь 25-го ..." (both
  occurrences: the eh height computation and the render line).
- Q68 (content56.py:75–76): stem "El volumen 2 de «Stranger Things»
  llega el..." → "El volumen 2 de «Stranger Things» se estrenó el...";
  key stays B; note "2-й том «Очень странных дел» выходит 25 декабря"
  → "2-й том «Очень странных дел» вышел 25 декабря".
- Q69 note (content56.py:77): "Финал — в четверг, 31 декабря, и в
  кино США" → "Финал — в среду, 31 декабря, и в кино США".
- Q78 stem (content56.py:101; coordinator scope addition, found by the
  es-pt round-5 proofreader): "Todos están ___ el capítulo final.
  (esperar)" → "Todos estaban ___ el capítulo final. (esperar)"; key
  "esperando" unchanged; note "esperar → esperando" needs no change.
  Section C still teaches estar + gerund, now in the imperfect.

Weekday sweep: every Russian weekday word in the sources checked. Only
the Stranger Things dates changed. Dec 17, 2026 IS a Thursday — the
Benidorm Fest lines (Q117/Q130/Q138, Q32 note, P7 quote gloss) are
CORRECT and untouched. NOT changed, all verified: Q69 options/key C;
Q76 gerund key "viendo"; D V/F "El volumen 1 se estrenó el 26 de
noviembre." Verdadero; P8 Q120 key B + note "возвращаются 25 декабря"
(anniversary rewatch); "El ___ final es el 31 de diciembre." key
"capítulo"; note 14 "«Навиденья» на Пласа-де-Эспанья"; title/byline;
shb line 2 ("una serie para Navidad"). All keys preserved — registry
diff build 6 → build 7 shows exactly two entries differing, both notes
only (Q68, Q69).

Line shapes measured before applying with the build's own `wrap()`:
article para stays 4 lines at flow width (reflows +1 line across the 3
columns: P5-main flow end 1266 → 1302 / 1560); fact-box row 1 → 2 lines;
shb line 1 3 → 4 lines and etvous gloss 5 → 6 lines (P5 col3 ends
1460.75 → 1520.28; exercises hline at 1620, ~100 px clear); Q68/Q69
P8-keys entries stay 1 line at 13.5 serif in 422.5 px, so the P8-keys
flow end stays 2550/2560 and the P8 last baseline stays 1904.8 pt =
SVG 2539.7 (56.3 px clear). Rendered P5 card viewed (p5-build7.png in
the fix-7 scratch): article, fact box, shb, etvous, Q68/Q78 all clean,
no overflow, no clipping. P8 Q68/Q69 entries verified on the rendered
P8 card (p8-q68q69.png).

Record update (update_records7.py, no content change): the 4 Russian
pairs applied to `translations.py` + `map.json` (4 entries); no old
string remains. Spanish target changes are edition-only divergences
from the core and do not belong in the CJK→Russian map.

Build 7: TOTAL 150, 0 overflow; P8-keys ends 2550; P8 last baseline
re-measured 1904.8 pt = SVG 2539.7, 56.3 px clear (identical to builds
5–6); all gates re-run green (see WEEKLY-KIT.md §3). Only the p5 + p8
SVGs changed build 6 → 7 (p8: exactly two note words, verified by
diffing the SVG text runs against the round-4 rerun of build 6).
Freeze diff added-Latin 137 → 155, all +18 on p5 — reflow fragments of
the 7 reframed strings only (string-by-string adjudication in KIT §3);
added CJK stays 13; p8 strings +1005 unchanged. Spill 0 SPILL
(141 OBSERVE vs 136 — re-split runs of the 2-line fact-box gloss row
plus y-shifts of the same P5 items). Slimming as build 6: print
521,526 → 390,245 B (fat 1,780,353 B); web 429,890 B (fat 566,564 B);
text layer byte-identical across print/web and fat/slim (57,690 bytes
plain, 120,856 with `-layout`). Text export 62,118 bytes (build 6:
62,011; +107 = the reframed strings only).

## Not fixed (adjudicated, no action)

- P2–P5 col3 ends +58 px vs core: the four ¿Y TÚ? Russian prompts wrap
  to 5 lines vs 3 Chinese. Verified harmless (P2 LOS DÍAS box at dy=1566,
  P3/P5 exercises ey=1620 with hline 1608, P4 fixture title ty=1140 in a
  different x-range); no gate flags them.
- P4-ex flow ends 2219 vs es-it 2012: inside the bottom, no warning.
- Freeze diff added Latin strings (137 — corrected from the stale 136
  in build 5; the extra vs build 3 is p7 `'350. (Página 6)'`, a re-split
  after the quote-7 shortening): all Spanish re-splits (line
  breaks moved when the Russian gloss changed length) plus the Russian
  explanation layer; word-level check confirms no Spanish target word
  lost — the only removed-only words are the English furniture footer
  (`LUCERNA SPANISH WEEKLY`, replaced by the Russian footer) and
  `RESPUESTAS` (replaced by `ОТВЕТЫ`), plus P8-key fragments whose
  Spanish words reappear joined into the translated notes (es-it does
  the same: its Q89 key line is Italian with the Spanish proper nouns
  kept).
- P8 compare keydiff [137, 138]: the two A2 Перевести items — keys are
  legitimately Russian (translation-item answers are in the reader's
  language); informational per tools/p8.py.
- F1 — `.text.md` export header (independent proofread round 2):
  production-process sentences + "## Page PN" headings from the shared
  `export_text_fanout.py` template, byte-identical in every es/it
  sibling and already in all 53 published W51 editions; the it-zh-tw
  round-2 proofreader flagged the identical header and the coordinator
  adjudicated it a systemic template observation, not an edition
  defect. NOT fixed in this edition on purpose — rewriting this
  edition's header would diverge it from the shared template. Recorded
  for a separate template-level decision; does not block the build.
