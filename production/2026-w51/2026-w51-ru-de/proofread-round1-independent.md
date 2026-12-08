# Proofread round 1 (independent) — 2026-w51-ru-de, 2026-12-07

Independent round (SOP §8) by a fresh proofreader, on the RENDERED product:
all 8 cards viewed in full, print + web PDFs, text export, and all gates
re-run from scratch. Artifacts verified by my own measurement (hashes below);
the builder's self-proofread (`proofread-round1.md`, FINAL — 0 issues) was
treated as a claim, not as evidence.

## Artifacts (measured by me, 2026-12-07)

- Print PDF `Lucerna-VOL8-ru-de.pdf` — 19,709,539 B, 8 pages,
  SHA-256 `3d3f4de2729361a6c3922813bf78855cdd437425a2404ec88e5c569dbb76343f` ✓
- Web PDF `Lucerna-VOL8-ru-de.web.pdf` — 2,789,686 B (< 7 MB), 8 pages,
  SHA-256 `436117184ec88c5da9e47369311da9e607374f60a05857342f5c4fbd4deeb2fc` ✓
- Text `2026-w51-ru-de.text.md` — 65,399 B,
  SHA-256 `32dc3656eefc489c95e3126b28fcb0ec6f70ae22a62a283402ac175778495fb8` ✓
- `ABSTRACT.txt` — 364 B, single line, no ASCII double quotes,
  SHA-256 `240842d037650921eca1aea3d1ea6ff81575456ac55b7fee7d486ab90c285dfe` ✓
- SVG hashes match WEEKLY-KIT.md §5 exactly (first 12 hex):
  p1 `cd7cb0e0476c`, p2 `69a33f0a0ced`, p3 `7efa3c95e975`, p4 `7fcc30d527f3`,
  p5 `51771dae0b79`, p6 `f4569db8d0ef3`, p7 `832459465472`, p8 `85a4ad1ef73d`.

## Gates re-run (scratch copy only; edition SVGs re-hashed after — unchanged)

Scratch: `hidden_files/w51/scratch-proof-ru-de-dec07/` (`build-copy/`,
`build-run.log`, `freeze-baseline.log`, `freeze-diff.json`,
`adjudicate.log`, `p8-extract.json`, `p8-compare.json`,
`occlusion.log`, `boxtitle.log`, `boxtitle-core.log`, `spill.log`,
`checks.log`, `check-core.log`, `print.txt`, `web.txt`).
`run.py` was run ONLY in the scratch copy, never in the edition dir.

- `run.py`: **TOTAL 150** (A2 41 / B1 84 / B2 25; by page 10/18/18/18/18/18/12/38),
  **0 FLOW OVERFLOW / 0 HEAD TOO WIDE**. Model essay 86 words.
- `freeze.py baseline`: **8/8 SVGs byte-identical**; edition SVGs unchanged by
  the run (hashes before = after).
- `freeze.py diff` core vs edition + my own adjudication (builder's
  `adjudicate_diff.py` re-run against MY fresh diff): removed 683 / added 351
  unique strings; **bad_removed = 5, bad_added = 2 — all six are the known
  palladium delta on P6** (see separate section below). Excluding that delta,
  bad_removed = 0, bad_added = 0: no body-text change. Added CJK 58 chars,
  all U+3000 ideographic spaces only; added Latin 389 strings, all German
  explanation layer.
- `p8.py extract`: **150/150**. `p8.py compare --total 150` vs core: **CLEAN**
  (missing=[], extra_count=0, keydiff=[]). (Without `--total 150` the tool
  exits rc=2 — tool quirk, not a gate failure.)
- `occlusion_audit.py`: selftest OK (6 planted classes fired, clean controls
  silent); **0 flags**.
- `boxtitle_check.py`: 1 DEFECT + 1 OBSERVE — both inherited from the core,
  verified by running the tool on core-ru directly (see §Boxtitle below).
  0 new defects. `spill_sweep.py`: **0 SPILL** (35 boxes, 200 candidates).
- `check_core.py`: golden BAD 0, gloss fails 0, orphans [], same-baseline
  collisions 0, P8 SVG text chars 9404.
- `checks.py`: **CHECKS PASS** — footer 8, TO-FILL 10, forbidden strings 0,
  page lines 1 each.
- Print vs web text layer: layout extraction 111,357 B each and plain
  extraction 59,754 B each, **byte-identical** in both modes.
- P8 min font 9.75 pt (print-PDF spans on p. 8: min 9.75, max 34.50, 965 spans;
  SOP §1.1 let-down ladder step 4). P8 max text bottom 1971.4 pt — footer
  band clear.

## P8 last baseline (measured, not bbox-bottom)

The builder's report quoted a bbox-bottom (1913.04 pt = 2550.72 px) as a
baseline. I measured the true baseline from the SVG text elements and
confirmed it against the rendered card:

- Edition P8: last key baseline is key 119 `119. A — 11. Januar`,
  **y = 2547.28 px (1910.46 pt)**, inside the 2560 guide (12.72 px margin).
  It is the lowest of all 93 key text elements on the page; the next-lowest
  is key 40 at 2531.40 px. The flow cursor (2246 px) is not the measure.
  On the rendered card the line sits visibly clear of the footer rule.
- Core P8: last key baseline is key 117 `117. A — 20 …`, y = 2533.78 px.
  The edition's last baseline is 13.50 px lower than the core's (German
  answer notes reflow the keys) and still inside the guide. No defect.

## D2 watch (Cyrillic↔Latin junctions, rendered print PDF)

My own PyMuPDF scan of the rendered print PDF (rawdict char bboxes):

- 24 inter-script space chars, min width **2.64 pt**, 0 zero-width.
- 4,882 space chars overall, min inter-ink gap across a space **2.26 pt**,
  **0 zero-gap spaces**.
- These reproduce the builder's figures exactly. No glyph-touching, no
  collapsed space anywhere. 0 defects. (Visual read of all 8 cards agrees:
  normal spacing at every Russian/German junction, including glosses,
  HINWEIS boxes and P8 key notes.)

## Boxtitle — inherited core geometry, verified identical

Ran `boxtitle_check.py` on core-ru directly:

- Core: P1 `[BODY] DEFECT over=+16.7 px '2026 '`; P5 `[TITLE] DEFECT
  over=+40.3 px 'КТО'` — byte-identical values to the edition.
- Edition: P1 `[BODY] OBSERVE over=+16.7 px '2026 '`; P5 `[TITLE] DEFECT
  over=+40.3 px 'КТО'`. (The tool's edition-run label "regression vs core
  (core −78.0 px)" is its baseline-matching miss, as the FIX-LOG says; the
  core-only run proves the ink is identical.)
- Visually on the rendered cards both titles fit their boxes; the +40.3 px
  is ink past the cream box edge, not past the page or into another element.
  Inherited core geometry, observed not fixed (W50 precedent). NOT edition
  defects.

## Card-by-card visual read (all 8 cards viewed)

- **P1**: Masthead badge, banner `17 ДЕКАБРЯ — ДЕНЬ БОЛЬШОГО КИНО И БАЛЕТА!`
  (`ЧЕТВЕРГ, 17 ДЕКАБРЯ` — 17 Dec 2026 is a Thursday, `date -d` ✓), lead,
  numbers box, `КОРОТКО` (Пн 14 / Чт 17 / Вс 20 Dec ✓), Red Square image +
  credit, quiz 7–10, footer + `Seite 1 von 8`. No overflow/overlap.
- **P2**: Word cards (incl. `Gratis-Postkarte auf dem Manegenplatz`, one
  line), HINWEIS boxes, `РОЖДЕСТВО: ДАТЫ`, `А ВЫ?` box, rink image + credit,
  exercises 11–28. `среда, 30 декабря` (Wed ✓), `понедельник, 11 января
  2027` (Mon ✓). No issues.
- **P3**: HINWEIS boxes, `ГЛАВНОЕ – КОРОТКО`, `КАК ПРОВЕСТИ ВЕЧЕР`,
  exercises 29–46, TO-FILL ice-show reviews carried verbatim.
  `18 декабря, в пятницу` (Fri ✓). No issues.
- **P4**: Cup/KHL tables, weekday abbreviations all consistent
  (Чт 10.12 / Пт 11.12 / Сб 12.12 / Вс 13.12 / Вт 15.12 / Ср 16.12 /
  Чт 17.12 ✓), HINWEIS box, exercises 47–64, TO-FILL scores verbatim.
  No issues.
- **P5**: `«ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО` (see Boxtitle), HINWEIS boxes,
  `КИНО 17 ДЕКАБРЯ`, `ИГРЫ И «АЛИСА»`, exercises 65–82. Ex. 71
  `«Дюна» – это __.` — key `трилогия` unchanged (registry, print and
  text.md all agree; German note `drei Filme` is the explanation layer).
  `В четверг, 17 декабря` (Thu ✓). No issues.
- **P6**: `ЗА И ПРОТИВ Dafür & dagegen`, HINWEIS box, calendar 14 пн–20 вс
  (Mon–Sun ✓), practice-data chart labelled as editorial practice data
  (`Dies ist eine Übungsumfrage der Redaktion – keine echte Statistik.`),
  exercises 83–100. Apart from the known palladium date (separate section),
  no issues.
- **P7**: `ОШИБКИ FEHLERKLINIK` (German notes grammatically correct:
  `Daten stehen im Genitiv`, `«На каток» – wohin? «На катке» – wo?`,
  `«На коньках», nicht «на коньки».`, `«Чемпионат» ist das Subjekt …`),
  `СЛОВО DAS WORT DER WOCHE` (`Metel kommt vom Verb «мести» (kehren):
  Der Schnee fegt wie mit einem Besen.` — correct), `ПИСЬМА ЧИТАТЕЛЕЙ`
  (editor's examples + German disclosure, carried over — see below),
  `ФРАЗЫ НЕДЕЛИ` — all 8 phrases verbatim from this issue's articles
  (checked against P1/P2/P3/P4/P5/P6), `СЛЕДУЮЩАЯ НЕДЕЛЯ (VOL.9)`,
  Pushkin image + credit, exercises 101–112. No issues.
- **P8**: All 150 keys present in four columns; model essay 86 words,
  byte-identical to the core; Morozko image + Bilibin caption bottom-right,
  no overlap with the keys (image ends y=2587.56 px, above the footer band);
  footer + `Seite 8 von 8`. No issues.

## Cross-checks

- **Weekdays** (`date -d`, Europe/Berlin): 10 Dec Thu, 11 Dec Fri, 12 Dec
  Sat, 13 Dec Sun, 14 Dec Mon, 15 Dec Tue, 16 Dec Wed, 17 Dec Thu,
  18 Dec Fri, 19 Dec Sat, 20 Dec Sun, 30 Dec Wed, 11 Jan 2027 Mon — every
  pairing in the edition is consistent.
- **TO-FILL ×10**: 10 occurrences in the print text layer and in
  `2026-w51-ru-de.text.md`, identical as a multiset to the core's 10
  (verified from the text exports, not the column-interleaved layout dump).
  All unfilled placeholders; the three bare `[TO-FILL: счёт]` table cells
  are verbatim from the core. P2 weather box verbatim:
  `[TO-FILL: прогноз погоды в Москве на 14–20 декабря — проверить перед
  печатью.]` + `Одевайтесь тепло: шапка, шарф и зимняя куртка. …`
- **Ex. 71 key** `трилогия` unchanged (see P5 above).
- **F-MAIL / reader letters**: editor's examples verbatim from the core
  (`«Я катаюсь на коньках на ВДНХ!» — А. (пример от редакции)`,
  `«Я играю в GTA VI и спрашиваю у «Алисы» рецепт борща.» — Б. (пример от
  редакции)`); disclosure faithfully translated — core Russian
  `Настоящих писем не поступило: здесь примеры от редакции. Обещание — на
  VOL.9.` → edition German `Es sind keine echten Briefe eingegangen — das
  hier sind Beispiele der Redaktion. Das Versprechen gilt für VOL.9.`
  No invented reader letter.
- **German footer + `Seite N von 8`** on all 8 pages (each exactly once in
  the print text layer).
- **Model essay** byte-identical to the core (86 words).
- **ABSTRACT.txt** is German practice framing: names the real topics
  (Eiskunstlauf-Meisterschaft in Tscheljabinsk, 17. Dezember, Kornew,
  Owetschkin), levels A2/B1/B2, 150 Übungen, Erklärungen auf Deutsch.
- **All 150 keys** present in the answers section of the text export
  (1–150, none missing) and in the P8 print (150/150 extract, CLEAN compare).
- **German explanation layer spot-checked** (glosses, instructions, P8 key
  notes): correct German throughout; every gloss headword occurs in the
  article text (`check_core.py` gloss fails 0). No internal labels,
  week/language codes or process language on any reader-facing page.

## Fresh fact-check (2026-12-07 sources; target facts, not just translation)

Checked against live sources, independently of the builder's and core
proofreaders' checks:

- **Figure skating**: Chelyabinsk 16–21 Dec, competition days 17–20 Dec;
  18 women incl. Ignatova (Trusova) + Petrosyan, 18 men incl. Gumennik,
  Kondratyuk, Semenenko, 12 pairs, 15 dance duets (FFKKR preliminary list
  enumerates 15 incl. Tyutyunina/Grachev); Valieva not on the list, plays
  the Mouse Queen in Navka's «Щелкунчик» ice show from 10 Dec. ✓
- **Kornev / Beijing**: World short-course championships 1–6 Dec; Russia
  16 medals (3 gold, 9 silver, 4 bronze); Kornev 3 golds — 50 m butterfly
  21.31 (2 Dec), 100 m freestyle 44.66 (3 Dec, European record),
  100 m medley 49.96 (championship record), 7 medals total (3-3-1),
  22, from St Petersburg; anthem first time in 7 years (since 2019);
  Ministry of Sport named him best athlete of the year; Dressel is a
  nine-time Olympic champion. ✓
- **Ovechkin**: 41, 22nd (final) NHL season; goal 5 Dec in Calgary,
  Washington 10:3, his 1600th NHL game, 21-game goalless streak ended;
  tied Gretzky's 21-game drought (30 Dec 1996–21 Feb 1997); first goal of
  the season vs Seattle. The box line `Гол — 12 октября, «Сиэтлу».` uses
  Moscow-time dating (game played the evening of 11 Oct in Washington =
  12 Oct in Moscow); the core round-3 proofreaders verified 12 Oct on the
  same convention. Checked and cleared, not an error.
- **Dune**: world/US release 18 Dec, both Dune and Avengers: Doomsday
  opening the same US weekend — the date fans dubbed "Dunesday"
  («Днём Дюны»); Russian release 17 Dec, as the paper says for the
  Russian premieres. Checked and cleared.
- **Nutcracker**: Bolshoi from 17 Dec to 11 Jan, Grigorovich 1966,
  tickets 5,000–50,000 rubles, part by auction, named tickets only
  (bolshoi.ru, passport checked at the door). ✓
- **December Evenings**: 45th festival, 1–24 Dec, Pushkin Museum,
  Pompadour theme, Bashmet artistic director, 18 Dec concert. ✓
- **Ploshchad Iskusstv**: XXVI festival, 10–25 Dec, Shostakovich
  Philharmonia, opened by Matsuev + Rachmaninoff Symphony No. 3. ✓
- **Pesnya Goda**: recorded 5 Dec at Megasport, 55 years, TV version
  1–2 Jan on «Россия 1». ✓
- **Journey to Christmas**: 11 Dec–10 Jan, quest on 34 venues (mos.ru),
  traveller's passport, free postcards; VDNKh skating day 20 Dec
  11:00–20:30, night sessions 12/26 Dec, 6/23 Jan; North River Terminal
  rink >9,000 m²; holidays 31 Dec–10 Jan (11 days); Rosa Khutor season
  opening planned 18 Dec; Moroz-Express Moscow departures 22–28 Dec. ✓
- **Cinema**: «Зима в Простоквашино» 17 Dec — Pankov (Uncle Fyodor),
  Moryak (Mama), Priluchny (Papa), Okhlobystin (Pechkin), Matroskin voiced
  by Anton Tabakov; first film 1 Jan 2026, 2.46 bn rubles; «Чебурашка 2»
  6.24 bn; «Три богатыря и Гуси-лебеди» 17 Dec; «Чебурашка 3» 1 Jan;
  «Ёлки 13» 10 Dec; GTA VI launched 19 Nov 2026. ✓
- **Palladium science (not the date)**: graph algorithm + deep-learning
  classifiers, detection down to 10 nmol/L (10⁻⁸ mol/L), ~8× faster,
  Skoltech + Zelinsky Institute, DOI 10.1038/s41467-026-77431-1. ✓
- **Ancient genomes**: 260+ genomes from ancient Russian burials,
  announced by Sirius University / Gamaleya (Logunov). ✓

## Palladium date (known, cascade pending) — NOT counted in the verdict

- The edition's P6 palladium paragraph (`content56.py:130`, P6 card,
  first column) reads: `Работа вышла 2 декабря в журнале Nature
  Communications.`
- Fresh-checked 2026-12-07: the paper (DOI 10.1038/s41467-026-77431-1,
  "Automatic recognition of Pd ions in high-resolution mass spectra…")
  was **published in Nature Communications on 11 September 2026**
  (nature.com article page: "Published: 11 September 2026"). 2 December
  is the Skoltech / phys.org press-announcement date. The edition's
  "вышла 2 декабря" is therefore wrong, as briefed.
- Confirmed present in this edition (P6 card read; `content56.py:130`;
  also in the print text layer and `2026-w51-ru-de.text.md`).
- The core on disk has ALREADY been patched (core `content56.py:130`,
  modified 18:37 UTC, after this edition's build): `О работе сообщили
  2 декабря: она вышла в журнале Nature Communications 11 сентября.`
  My fresh freeze-diff adjudication flags exactly this delta (5 removed /
  2 added strings, all P6 palladium) and nothing else — which is how the
  cascade delta was independently confirmed.
- Fix (for the cascade, not for this round): replace the sentence in the
  edition's `content56.py:130` with the core's corrected wording, rebuild,
  re-render, and re-proofread from scratch. Per the task brief this item
  is excluded from the verdict count.

## Issues

None, apart from the known palladium date above, which is excluded from
the verdict per the brief and will be fixed by the pending cascade +
fresh re-proof.

**Verdict: FINAL — 0 issues.**
