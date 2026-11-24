# WEEKLY-KIT — 2026-W49 · German fan-out, Russian reader edition

**Edition:** `2026-w49-de-ru` (German target text, Russian explanations).
**Source core:** `production/2026-w49/core-de/` (= the `de-zh-cn` edition).
**Week:** Monday 2026-11-30 – Sunday 2026-12-06. **VOL.6.** 8 pages, 150 exercises.
**Status:** COMPLETE — build + all gates green + visual card check 8/8 zero findings.
Rendered 2026-11-24 02:08–02:10 UTC (lock acquired 02:08:15 after ~16 min
polling behind other lines; run.py / render.py / webpdf.py all rc=0;
lock released correctly, owner.txt removed, lock dir kept).
Three earlier renders: 01:06–01:17 UTC killed by an environment restart
(SIGTERM) while still polling for the lock (no PDFs produced); 01:19–01:20
UTC passed every gate except one occlusion COVER flag (§7.13); 01:47 UTC
passed every gate except one occlusion EDGE flag (§7.14). The 02:10 render
is the shipped one.

**Fix round 2026-11-24 (independent proofreader F-0 / F-ru-1):** the P6 chart
caption opening `(` was hidden — the German run ends `…). (` and the Russian
run (wide first glyph О) was placed ~9.5px too early, covering it. Root cause:
`Page.text()` placed each run at the PIL-measured (kerned) width of the
previous run, while CairoSVG lays glyphs out by raw advance. Fix, once in the
shared caption builder (`svglib.py`): run width as the sum of per-character
advances (unkerned) for placement, plus a 1.5px ink-clearance gap between
runs. No string changed. Re-rendered 07:38–07:56 UTC (lock 07:38:54 after
~7 min polling behind nl-fix2-es; run.py rc=0 TOTAL 150; render.py rc=0;
webpdf.py rc=0). New hashes in §6; all gates re-run green (`gates-ru.log`
in `scratch-de-fix/`, FAILURES: none). The `(` is now visible in the rendered
P6 caption (1.4px clearance, zoom-verified); caption ends 1828.7px.

## §1 Contents

| Page | Section | Level | Ex. |
|---|---|---|---|
| P1 | Nikolaus und zweiter Advent — ein Sonntag, zwei Feste (lead, 45 chars) | A2 | 10 |
| P2 | Das erste Türchen: Adventskalender, Barbaratag und kalte Tage | A2 | 18 |
| P3 | Wer war der Nikolaus? Vom Bischof zum Schoko-Nikolaus | A2→B1 | 18 |
| P4 | Bundesliga MD12: Ruhr derby; DFB-Pokal R16; Handball-EM der Frauen | B1 | 18 |
| P5 | Spotify Wrapped; Wichteln; 1903 Advent calendar | B1 | 18 |
| P6 | 2027 federal budget €560.92bn; electricity-tax row; Hanukkah | B2 | 18 |
| P7 | Sprache: Komparativ, weil-Sätze, Sätze der Woche, Fehlerklinik | A2/B1/B2 | 12 |
| P8 | Schluss test + Schreiben (MUSTER 100 words) + all answers | mixed | 38 |

Levels A2 69 / B1 67 / B2 14. Types: as core (see core KIT §1).
TO-FILL 6 slots carried over as-is (filled in the 29 Nov fill round).

## §2 Source core fingerprint (verified before any work, re-verified 2026-11-23)

- Print `Die-Lucerna-VOL6-de.pdf`: 18,637,935 bytes,
  SHA-256 `aee92a712c6a4db081bef09e6b46b7a8e09aee63eb3047dcb9c728b5f5eb3009`
- Web `Die-Lucerna-VOL6-de-web.pdf`: 2,371,962 bytes,
  SHA-256 `47258943c58b8bbafa1d1d3dda81dcaa4bbf826dac3c98f5e259df88d0d06bcd`
- Text `2026-w49-de-zh-cn.text.md`: 51,040 bytes,
  SHA-256 `47fb3b4737ce0191a39abf3afb9475208f80cf4f7288eabd4dfd9f810ab46c11`
- Text layers print/web both 51,771 bytes, byte-identical.
- Core KIT: three proofread rounds done (D1–D5, defects 1–7 + 2 follow-ons,
  N1 Handball-EM row). P8 min font 10.125pt (core).

## §3 Method (W49 de fan-out pipeline, `scratch-de-fanout/`)

Core copied whole, then rewritten by a translation map (`map-ru.json`, 424 keys:
reuse 294 from W48 de-ru via v5 difflib line-alignment mining, fresh-filled 132
from `fresh-ru.json`, still-missing 65 no-CJK frozen/structural keys).
Trims: `trim-ru.json`, 33 entries, 37 replacements (value-keyed; trim wins over
reuse/fresh). Explanations written natively in Russian, never translated from
Simplified Chinese. German text frozen: body, stems, answers, golden sentences,
model text byte-identical to the core (see §6 freeze diff).
Furniture from W48 de-ru (`furn.json`, VOL.5→VOL.6): footer
`Die Lucerna　НЕМЕЦКИЙ ЕЖЕНЕДЕЛЬНИК VOL.6　Немецкий текст　Пояснения на русском`,
page line `Страница {n} из {total}`, gloss prefix `Прим. — ` (shortened from
`Примечание — `, §7.5). E-section instr positional: Q137–139 forward
`Переведите на русский`, Q140 reverse `Переведите на немецкий` (W48 ru
pattern). P8 keys flow W48 geometry: join `·`, size 13.25, lh 1.08, gap 4,
separator 16. P1 quiz gap 6→3 (f.ex only). P5 image height 313→280.
Edition-line spacing 0.5. P1 subtitle: `ТЕКСТ НА НЕМЕЦКОМ · ПОЯСНЕНИЯ НА
РУССКОМ — ВЫПУСК ДЛЯ РУССКОЯЗЫЧНЫХ ЧИТАТЕЛЕЙ`. MUSTER label
`MUSTER　Образец текста (100 слов)`. Topband middle:
`WÖCHENTLICH AUF DEUTSCH　РАЗ В НЕДЕЛЮ` (trimmed, §7.11). P1 kicker:
`НЕМЕЦКИЙ ЕЖЕНЕДЕЛЬНИК　VOL.6　ДЕНЬ СВ. НИКОЛАЯ · 2-Е ВОСКРЕСЕНЬЕ АДВЕНТА`
(trimmed, §7.14).

## §4 Images (all public domain; core-de `WEEKLY-KIT.md` §4 / `assets/CREDITS.md`)

Same 8 images as the core (p1-front, p2-leben, p3-kultur, p4-sport, p5-jugend,
p6-vertiefung, p7-sprache, p8-uebungen). P5 Advent-calendar image height
313→280 (slice crop, ~10% vertical; see §7.7). No other image change.

## §5 Build / reproduction

`run.py` rc=0, zero OVERFLOW / HEAD TOO WIDE / NOSPACE (run-ru-5.log).
Flow ends (bottom): P1-headline 1815/1828, P1-nikolaus 2226/2300,
P1-quiz 2518/2560, P2-feature 1351/1540, P2 col3 box1 527.18, box2 880.36,
box3 1197.48, box4 1550.66 (rule 1554), P2-ex 2463/2560, P3-main 1026/1560,
P3 col3 facts 527.18, vocab 979.36, undsie 1383.48, col3 1579.07,
P3-ex 1920/2560, P4-main 1076/1080 (4px margin), P4 col3 1154.49,
P4-ex 2533/2560, P5-main 1069/1080, P5 col3 facts 527.18, vocab 979.36,
undsie 1325.48, image 1728.93, P5-ex 2543/2560, P6-main 1060/1080,
P6 col3 numbers 717.71, col3 1196.82, P6-ex 2523/2560, P7-A2 1274/1480,
P7-B1 1342/1480, P7-B2 1367/1480, P7 col3 1539.5, P8-battery 1520/1555,
P8-keys 2504/2560.
`freeze.py baseline` on the edition build: **8/8 SVGs byte-identical**
(freeze re-run by the fix builder in gates-ru.log, `scratch-de-fix/`); the core build reproduces 8/8 too.

## §6 Gates (all green, `gates-ru.log` in `scratch-de-fix/`; FAILURES: none)

- Print `Die-Lucerna-VOL6-de-ru.pdf`: 17,480,729 bytes,
  SHA-256 `3cec1f0acf14f382ffe2607c9fe973869664a8dc46354997f8e8a32b81c2cbbd`
  (was 17,480,863 B `cc02cbf4fb47…` before the 2026-11-24 F-0 fix re-render)
- Web `Die-Lucerna-VOL6-de-ru-web.pdf`: 2,162,130 bytes (<7MB),
  SHA-256 `47b90cfd248ec963f7f2a36663fdc40c958ff225ba523ac1a65ca7ea1a4ec474`
  (was 2,162,296 B `9c777030ed49…`)
- Text layers print/web: 60,321 bytes each, byte-identical, 8,052 words each.
- Text `2026-w49-de-ru.text.md`: 58,573 bytes, 1,197 lines,
  SHA-256 `703dc821068753563647f79816b574e74f98589192d9cfd25da8febca4a8dbfb`,
  entries 597, exercises 150, header slug `2026-w49-de-ru` correct.
  (unchanged — no string changed in this fix; only `svglib.py` placement.)
- Fix verification (`verify_fix.py ru`, RC=0): P1 masthead 91.5–1858.7px;
  P6 caption line 88.0–1828.7px; `(` visible with 1.4px clearance;
  P6 chart heading 88.0–1138.3px (limit 1351.5); P7 col3 flow ends 1539.5
  (unchanged; max span bottom 1531.6px); P8 keys 2563.6px, 32px clear of the
  2596 footer rule; web PDF <7MB; text layers byte-identical.
- `verify.py` (in gates-ru.log, `scratch-de-fix/`): rc=0, TOTAL 150, by page {1:10, 2:18, 3:18,
  4:18, 5:18, 6:18, 7:12, 8:38}, by level A2 69 / B1 67 / B2 14, numbering
  continuous, SVGs byte-identical after verify run True, verbatim OK True,
  MUSTER label `MUSTER　Образец текста (100 слов)`, MUSTER words 100 / strict 100,
  P8 answers floor ≥9.75pt True, footers + pagelines True on all 8 pages,
  subtitle slot True, top band no overlap.
- `check_core.py` (in gates-ru.log, `scratch-de-fix/`): rc=0, gloss fails 0,
  orphan line-starts 0, same-baseline collisions 0.
- `tools/p8.py` (in gates-ru.log, `scratch-de-fix/`): extract 150/150;
  compare vs core: `status: CLEAN missing=[] extra_count=0 uncertain=[]
  keydiff=[137, 138, 139, 150]` (exactly the translation-exempt set:
  Q137–139 forward-translation model sentences, Q140 reverse, Q150 open task).
  150 keys identical to `core-p8.json` except those four.
- `tools/occlusion_audit.py` (in gates-ru.log, `scratch-de-fix/`): **0 flags**
  (selftest OK: all 6 planted classes fired, clean controls silent).
- `tools/freeze.py diff` (in gates-ru.log, `scratch-de-fix/`): added CJK characters 0;
  added Latin strings 234 (the Russian explanations, expected).
- P8 min font via PyMuPDF: **9.94pt** (≥9.75pt floor).
- §1.1 audit: paper #fbfaf6, no #f7f1e2, VOL.6 in footer, no VOL.5.
- Residual-language scan: zero CJK in `<text>` (0 hits); no other-language
  fresh value (0 hits).
- Visual card check: all 8 `cards/*.png` viewed one by one — **zero findings**
  (zero overlap, zero overflow, zero footer pressure). P1 kicker fits inside
  the page (see §7.14); teaser `СВ. НИКОЛАЙ · ВЕЧЕР ДЕРБИ` clear of the
  German headline; P2 `DAS PERFEKT` bridge 1 line; P4 gloss 4 lines, Und Sie
  box ends inside its box clear of the fixture table (§7.13); P5
  1903-calendar caption + credit clear of the exercises; P7 col3 ends
  1539.5, 8.5px clear of the 1548 Sätze divider; P8 keys end above the
  footer rule.

## §7 Defects fixed (build rounds, 2026-11-23/24)

All from Russian text running longer than the Chinese it replaced.
Round history: run-ru-1: P1-headline +120, P2-ex +551, P4-main +217,
P5-main +247, P6-main +277, P2 box4 1608.66, P7 col3 1623.5, P8-keys 2592,
P8-battery HEAD TOO WIDE ×3; run-ru-2 (23 trims): all fixed except P4-main
+217 and P8-keys +32 (trims applied but the two flows did not move — see
§7.5, §7.9); run-ru-3 (prefix + 8 more note trims): zero overflow, verify
RC=0, render 01:19 → gates failed on one COVER flag (§7.13); run-ru-4
(Und Sie box 4→3 lines): render 01:47 → gates failed on one EDGE flag
(§7.14); run-ru-5 (kicker trim): render 02:10 → gates RC=0.

1. **P1 headline +120px**: numbers-box parentheticals trimmed
   (`(Св. Николай и 2-е воскресенье)`,
   `(«Боруссия»: 24 очка)`, `(бюджет 2027: 560,92 млрд евро)`)
   + P1 quiz gap 6→3 → ends 1815/1828. (Same ex6 `_fit` clamp mechanism
   as pt §7.1: the 55px numbers-box saving lets ex 6 fit naturally.)
2. **P2-ex +551px**: Russian section subtitles (bridges) wrapped to 2 lines
   vs 1 in it/pt/nl, pushing section heads to the next column top and
   compounding (+30 col 0, +110 col 1, +140 col 2, ex 24 spilling to col 3).
   Fix: shorten ONLY the P2 bridges to 1 line — A →
   `Прочитайте с. 2 и вставьте даты.`, C →
   `Прочитайте с. 2 и выберите ответ.` (B already 1 line). P3-A/D and P4-C
   bridges are also 2 lines but their flows fit — left alone. P2-ex
   3111→2463/2560.
3. **P2 box4 1608.66**: Und Sie gloss 4 lines made box4 end 1608.66 (same
   class as en/es/fr/it/pt/nl round 1). Trim: P2 Und Sie gloss →
   `Есть адвент-календарь? Что за окошком 1? Напиши 2 предложения!`
   (4 lines → 2, saves 58px). Box3 ends 1197.48, box4 1550.66 —
   core-identical.
4. **P5-main +247px**: main-flow gloss was 6 lines (247px box, clamped past
   the 1080 bottom). Trim: `das Wrapped = итоги · das Wichteln =
   «тайный Санта» · das Schrottwichteln = шуточный обмен ·
   der Top-Künstler = топ-артист · das Thanksgiving = День благодарения.`
   (6 lines → 5, box 247→217px, fits at y=852) → P5-main 1069/1080.
5. **P4-main +217px — the gloss prefix was the blocker** (new class vs
   it/pt/nl): P4 gloss trimmed to 4 lines by wrap() still measured 5 lines
   in the build, because `Flow.box` measures the gloss WITH its prefix and
   the Russian prefix `Примечание — ` (12 wide Cyrillic chars) eats the
   whole first line (`Примечание — das Revierderby =` fills it, orphaning
   `капитан.` on line 5). No gloss-only trim could fix it (tried
   `Рурдерби`, `дерби Рура` — both still 5 lines). Fix: shorten the global
   gloss prefix in `furn.json` ru `Примечание — ` → `Прим. — ` (applies to
   all four glosses; P3/P5/P6 still fit) + gloss trim
   `das Revierderby = Рурдерби · das Achtelfinale = 1/8 финала ·
   die Vizeweltmeisterin = вице-чемпионка · die Kapitänin = капитан.`
   (4 lines [36,35,36,24] with the new prefix) → P4-main 1076/1080.
   Lesson: always wrap-test glosses WITH the prefix — the prefix is part
   of the measured string.
6. **P6-main +277px**: main-flow gloss was 7 lines. Trim:
   `der Bundeshaushalt = фед. бюджет · die Gesamtneuverschuldung =
   новый долг · das Sondervermögen = спецфонд · die kalte Progression =
   холодная прогрессия · das Netzentgelt = тариф.` (7 lines → 6, box
   277→247px) → P6-main 1060/1080. (Fixed already in run-ru-2; the
   prefix change in run-ru-3 left it at 6 lines.)
7. **P5 col3 image past the exercises hline**: vocab
   `der Top-Künstler — самый прослушиваемый артист` (2 lines) →
   `der Top-Künstler — топ-артист` (1 line); Und Sie gloss (6 lines) →
   `Кто был твоим топ-артистом в 2026? Устраиваете «тайного Санту»?
   Напиши два предложения!` (3 lines); image height 313→280.
   Vocab ends 979.36, Und Sie 1325.48, image 1728.93 (core 1732.93).
8. **P7 Leserbriefe +75.5px** → col-3 ended 1623.5, past the 1548 Sätze
   divider. Trim: editor's-example note →
   `Пример от редакции: писем нет — см. VOL.7. Присылайте работы!`
   (5 lines → 2, saves 84px). Col-3 ends 1539.5 (8.5px clear).
9. **P8-keys 2592/2560 (+32px) — trims that did not move the flow**:
   the first 6 note trims (63→53, 61→49, 59→45, 54→44, 53→39, 50→46
   chars) were IN the built files but the flow end did not move at all —
   the keys paras are joined per page, so a note only saves a line when
   it tips its para's wrap. Fix: trim 7 more long notes and deepen 5 of
   the first 6 (`«Тайный Санта»: тянут имя и дарят подарок`,
   `viel → mehr («Боруссия» 24 > «Бавария» 22)`,
   `шуточный обмен: смешно и бесполезно`,
   `früh → früher (Вирц 14-я, Груда 50-я)`,
   `День св. Николая — не выходной день`,
   `Зёдер: компенсация за холодную прогрессию`,
   `Св. Николай: ночь с 5 на 6 декабря`,
   `Голосование по бюджету: 27 ноября`,
   `школьные праздники — 4 декабря`,
   `дети находят в сапогах шоколад и другое`,
   `«Эльферсберг» — «Штутгарт», вс. 17:30`,
   `Порядок слов: подлежащее–сказуемое`,
   `гандбол: Германия — Швеция, пт. 18:00`) → P8-keys 2592→2504/2560,
   56px under (no 1px accounting overrun in this edition, §8).
10. **P8-battery HEAD TOO WIDE ×3** (run.py prints HEAD TOO WIDE when
    `text_w > flow width 422.5`): `B　WISSENSFRAGEN　Викторина` (433.1) →
    `B　WISSENSFRAGEN　Вопросы` (403.5);
    `D　SÄTZE BAUEN　Предложения` (424.4) →
    `D　SÄTZE BAUEN　Фразы` (333.3);
    `F　WÖRTER PAAREN　Подбор слов` (452.5) →
    `F　WÖRTER PAAREN　Пары` (363.5).
11. **Topband overlap** (same class as it/pt/nl): middle
    `WÖCHENTLICH AUF DEUTSCH　РАЗ В НЕДЕЛЮ　НЕМЕЦКИЙ, КОТОРЫЙ ЧИТАЮТ НЕМЦЫ`
    overlapped the right date line. Trim → `WÖCHENTLICH AUF DEUTSCH　
    РАЗ В НЕДЕЛЮ` → no overlap (verify RC=0).
12. **P1 teaser TEXTX** (same class as it/pt/nl): Russian teaser
    `ДЕНЬ СВЯТОГО НИКОЛАЯ НА ЭТОЙ НЕДЕЛЕ · ВЕЧЕР ДЕРБИ` overlapped the
    German headline (ends 1337.5) by ~300px. Trim →
    `СВ. НИКОЛАЙ · ВЕЧЕР ДЕРБИ` (clears by 100.1px). Collisions 0 after
    the fix.
13. **P4 Und Sie box vs fixture table (occlusion COVER, gates-ru-1)**:
    the Und Sie box in col 3 ended 1183.49, past the full-width
    `DER SPIELPLAN` table (title y=1140, row bands from y=1156); the
    table's row-0 band, drawn later in the SVG, painted over the Russian
    para's last line (`по-немецки и пришли их.`, baseline 1160.69) —
    only its final `.` was 100% covered (the rest of the line's letters
    stick out above the band), which is why the checker flagged a single
    `.`. Fix: Russian Und Sie text 4 lines → 3:
    `Ты за «Шальке» или за «Боруссию»? Кто выиграет дерби? Напиши два
    предложения!` (drops `рурское` — the German `Revierderby` carries
    it — and `по-немецки и пришли их`). Box ends 1154.49, exactly the
    pt/nl value, clearing the 1156 band.
14. **P1 kicker EDGE (occlusion EDGE, gates-ru-2)**: the centered P1 kicker
    `НЕМЕЦКИЙ ЕЖЕНЕДЕЛЬНИК　VOL.6　ДЕНЬ СВЯТОГО НИКОЛАЯ И ВТОРОЕ
    ВОСКРЕСЕНЬЕ АДВЕНТА` (text_w 1956.7 at 36pt serif bold) ran past the
    page edge — `АДВЕНТА` ink ended x=1969.3 vs page 1950. Fix: trim →
    `НЕМЕЦКИЙ ЕЖЕНЕДЕЛЬНИК　VOL.6　ДЕНЬ СВ. НИКОЛАЯ · 2-Е ВОСКРЕСЕНЬЕ
    АДВЕНТА` (text_w 1723.5) → kicker fits inside the page.
15. **Boxtitle**: `IN DIESER AUSGABE　Содержание` 24→21,
    `JUGENDWÖRTER　Слова молодёжи` 24→20,
    `DER WERKZEUGKASTEN　Справка` 23→21,
    `LESERBRIEFE　Письма читателей` 23→21,
    `NOCH EIN WORT　Ещё одно слово` 22→21,
    `MUSTER　Образец текста (100 слов)` 23→20.
16. **P6 chart caption `(` hidden (F-0 / F-ru-1, independent proofreader,
    2026-11-24)**: the caption's opening `(` was swallowed — the German run
    ends `…). (` and the Russian run (wide first glyph О) was placed ~9.5px
    too early, covering it. Root cause (measured, not guessed): `Page.text()`
    placed each run at the PIL-measured kerned width of the previous run,
    while CairoSVG lays glyphs out by raw advance. Fix, once in the shared
    caption builder (`svglib.py`): unkerned run placement (sum of
    per-character advances) + 1.5px ink-clearance gap. No string changed.
    Re-rendered 2026-11-24; the `(` is now visible in the rendered P6
    caption (1.4px clearance, zoom-verified) and the caption ends 1828.7px.
    All gates re-run green (`gates-ru.log`, `scratch-de-fix/`).

## §8 Honest shortfalls (inherited, not defects — do not fix in fan-out)

- MUSTER strictly 100 words (dual count: whitespace 100 / strict 100).
- P1 no drop cap; P8 cloze 14.625pt; other inherited gaps as in core KIT §8.
- Answer key C scarce (10/65); every key verified correct; SOP has no
  distribution rule — noted only, keys unchanged.
- P8-keys flow ends 2504/2560 (56px under — this edition has NO 1px
  accounting overrun, unlike en/es/fr/it/pt/nl).
- P3 col-3 ends 1579.07 (as es/it/pt, accepted — no flag, no overlap).
- P5 image 280 tall (was 313): ~10% vertical slice crop of the 1903
  calendar illustration; caption and credit fully clear of the exercises.
- P7 col-3 clearance is 8.5px (ends 1539.5 vs the 1548 divider): the
  tightest of the it/pt/nl/ru set, but gates-clean (occlusion 0 flags).
- P4 col-3 clearance is 1.5px (box ends 1154.49 vs the 1156 table band):
  the same value as pt/nl, gates-clean (occlusion 0 flags).
- The P4 gloss says `Рурдерби` (transliteration) while the P1 gloss and
  the P4 exercise notes still say `рурское дерби` — the P4 gloss alone
  needed the shorter form (§7.5); the other occurrences fit and are
  untouched.
- Cosmetic only: the P6 bar-chart caption
  `…(1. Dezember = 1, 6. Dezember = 6 …). (Окошек, открытых к этому дню.)`
  renders with a tight-looking space before `(Окошек` at card resolution;
  the space is in the source string and the SVG — not a defect.
- The `MUSTER　Образец текста (87 слов)` map entry is untouched (an
  alternate 87-word label in the map, not drawn in this edition).

## §9 VOL.6 promises

- German text frozen (freeze diff: added CJK 0; §6).
- Reader-native ABSTRACT.txt present (773 bytes, VOL.6, real topics).
- No other-language explanation text (residual scan 0 hits; §6).
- TO-FILL 6 slots carried over untouched.
- Full gates green (`gates-ru-3.log`, FAILURES: none); visual card check 8/8.
