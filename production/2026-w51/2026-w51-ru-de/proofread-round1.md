# Proofread round 1 — 2026-w51-ru-de (self-proofread, 2026-12-07)

Builder's own full read of the rendered product (SOP §8): all 8 cards viewed
on the final render (print PDF `3d3f4de2…`, 19,709,539 B; web PDF
`43611718…`, 2,789,686 B), plus the text layer and the registries. Russian
target text is frozen from core-ru; this round checks the German explanation
layer, the layout, and the facts as rendered.

## P1 — Front page

- Masthead badge visible: `КАЖДУЮ НЕДЕЛЮ ПО-РУССКИ　TEXT AUF RUSSISCH　ERKLÄRUNGEN AUF DEUTSCH`;
  footer `Lucerna　RUSSISCHE WOCHENZEITUNG VOL.8　TEXT AUF RUSSISCH　ERKLÄRUNGEN AUF DEUTSCH`;
  page line `Seite 1 von 8`. Lead `Чемпионат России: фигурное катание в
  Челябинске`, banner `17 ДЕКАБРЯ — ДЕНЬ БОЛЬШОГО КИНО И БАЛЕТА!`
  (`ЧЕТВЕРГ, 17 ДЕКАБРЯ` — 17 Dec 2026 is a Thursday, re-checked with
  `date -d`, Europe/Berlin).
- German furniture all fits: `ГЛАВНАЯ ТЕМА　HAUPTTHEMA`,
  `СЕЙЧАС ВЫ　JETZT SIE DRAN`, `НЕДЕЛЯ В ЦИФРАХ　DIE WOCHE`,
  `О ЧЁМ ПИШУТ　DIE PRESSE`, `В ЭТОМ НОМЕРЕ　AUSGABE`,
  `СЛОВО НЕДЕЛИ　DAS WORT DER WOCHE`, `КОРОТКО　KURZ GEMELDET`,
  `БЛИЦ-ВИКТОРИНА　BLITZQUIZ`, instruction `Lesen Sie Seite 1 und wählen
  Sie die richtige Antwort`. No overflow, no overlap.
- TO-FILL carried verbatim: Grand Prix final results (P1 para 2) and the
  weather box `ПОГОДА НА НЕДЕЛЕ?` — no invented temperatures or scores.
- `КОРОТКО`: `ПОНЕДЕЛЬНИК 14 декабря` (Monday ✓), `ЧЕТВЕРГ 17 декабря`
  (Thursday ✓), `ВОСКРЕСЕНЬЕ 20 декабря` (Sunday ✓).
- Red Square image + credit clean. Quiz 7–10 clean. No issues.

## P2 — Life

- `ЖИЗНЬ　LEBEN`. Word cards: `открытка — поздравление по почте —
  Gratis-Postkarte auf dem Manegenplatz` (one line, spill fixed),
  `поезд-экспресс — праздничный поезд — der Zug von Väterchen Frost`,
  `каникулы — дни без уроков — Ferien ab dem 31. Dezember`,
  `сугроб — большая куча снега — Schneewehen im Hof`. All inside their boxes.
- HINWEIS boxes fit: `бронируйте – im Voraus buchen · заранее – vor der
  Reise`; `паспорт путешественника – ein Dokument für die Suche · печать –
  ein Stempel für den Besuch · обратный отсчёт – wir zählen die Tage bis zum
  Ereignis`.
- `А ВЫ?　UND SIE?` box, `РОЖДЕСТВО: ДАТЫ` box, rink pavilion image +
  credit clean. Exercises 11–28 with German instructions (`Lesen Sie den
  Text auf Seite 2 …`, `Setzen Sie Wörter von Seite 2 ein.`,
  `Setzen Sie Zahlen und Daten von den Seiten 1–2 ein.`,
  `Daten zuordnen`, `Antworten auf Seite 8 – suchen Sie die Aufgabe nach
  ihrer Nummer`).
- Weekdays: `среда, 30 декабря` (Wednesday ✓), `понедельник, 11 января
  2027` (Monday ✓). No issues.

## P3 — Culture

- `КУЛЬТУРА　KULTUR`. HINWEIS boxes fit: `постановка – wie ein Stück
  inszeniert wird · смотреть по телевизору – zu Hause auf dem Bildschirm`;
  `именной билет – eine Eintrittskarte auf Ihren Namen · ансамбль – eine
  Gruppe von Musikern · телеверсия – ein Film fürs Fernsehen`.
- `ГЛАВНОЕ – КОРОТКО` and `КАК ПРОВЕСТИ ВЕЧЕР` boxes clean. Exercises
  29–46 with German instructions. TO-FILL (ice-show reviews/box office)
  carried verbatim. `18 декабря, в пятницу` (Friday ✓). No issues.

## P4 — Sport

- `СПОРТ　SPORT`. `КУБОК ПЕРВОГО КАНАЛА: 9–13 ДЕКАБРЯ　ERSTER-KANAL-POKAL:
  9.–13. DEZEMBER` and `КХЛ: 15–17 ДЕКАБРЯ　KHL: 15.–17. DEZEMBER` fit.
  HINWEIS box fits (`короткая вода – ein 25-Meter-Becken · серия без
  голов – Spiele ohne erzielte Tore · антирекорд – das schlechteste
  Ergebnis`).
- Tables: weekday abbreviations all consistent with `date -d` — Чт 10.12.
  (Thu), Пт 11.12. (Fri), Сб 12.12. (Sat), Вс 13.12. (Sun), Вт 15.12.
  (Tue), Ср 16.12. (Wed), Чт 17.12. (Thu). TO-FILL scores carried verbatim.
- Exercises 47–64 with German instructions (`Setzen Sie Zahlen und Zeiten
  von Seite 4 ein.`). No issues.

## P5 — Young people

- `МОЛОДЁЖЬ　JUGEND`. `«ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО` — the boxtitle
  +40.3 px flag is inherited from the core (identical coordinates in the
  core-only run); visually the title fits its box, no overflow on the card.
- HINWEIS boxes fit: `трилогия – drei Filme über eine Welt · смекалка –
  Klugheit und Einfallsreichtum · хит – ein sehr beliebter Film`;
  `кассовый – hat im Kino viel Geld eingebracht · пустыня – ein Ort ohne
  Wasser, nur mit Sand`.
- `КИНО 17 ДЕКАБРЯ`, `ИГРЫ И «АЛИСА»` boxes clean. Exercises 65–82.
  Ex. 71 `«Дюна» – это __.` — key `трилогия`, unchanged (registry +
  print verified). TO-FILL `Ёлки 13` box office carried verbatim.
  `В четверг, 17 декабря` (Thursday ✓). No issues.

## P6 — In depth

- `БОЛЬШОЙ РАЗБОР　VERTIEFUNG`. `ЗА И ПРОТИВ　Dafür & dagegen` fits.
  HINWEIS box fits (`масс-спектрометрия – eine Methode zur Analyse der
  Zusammensetzung · геном – die gesamte Erbinformation · летопись – ein
  altes Buch über Geschichte`).
- Calendar `НЕДЕЛЯ ДЕНЬ ЗА ДНЁМ　DIE WOCHE TAG FÜR TAG`: 14 пн / 15 вт /
  16 ср / 17 чт / 18 пт / 19 сб / 20 вс — all weekdays verified against
  `date -d` (Mon–Sun ✓).
- Practice-data chart labelled as editorial practice data, not real
  statistics (`Dies ist eine Übungsumfrage der Redaktion – keine echte
  Statistik.`). Exercises 83–100 with German instructions. No issues.

## P7 — Language

- `ЯЗЫК　SPRACHE`. `ОШИБКИ　FEHLERKLINIK` with German notes (`Daten
  stehen im Genitiv: «17 декабря».`, `«На каток» – wohin? «На катке» –
  wo?`, `«На коньках», nicht «на коньки».`, `«Чемпионат» ist das Subjekt
  und steht am Anfang.`).
- `СЛОВО　DAS WORT DER WOCHE` fits. `ПИСЬМА ЧИТАТЕЛЕЙ`: editor's examples
  + disclosure in German — `Es sind keine echten Briefe eingegangen – das
  hier sind Beispiele der Redaktion. Das Versprechen gilt für VOL.9.` No
  invented reader letter.
- `ФРАЗЫ НЕДЕЛИ (дословно из статей этого номера)　SÄTZE DER WOCHE
  (WÖRTLICH AUS DIESER AUSGABE)` fits. `СЛЕДУЮЩАЯ НЕДЕЛЯ (VOL.9)
  NÄCHSTE AUSGABE (VOL.9)` fits. Pushkin image + credit clean.
  Exercises 101–112. No issues.

## P8 — Test and answers

- `ТЕСТ И ОТВЕТЫ　TEST UND ANTWORTEN`. All 150 keys present in four
  columns; last key baseline measured on the rendered card: key 119
  `119. A — 11. Januar`, bbox-bottom 1913.04 pt = 2550.72 px (baseline
  ≈2547 px), inside the 2560 guide. P8 min font 9.75 pt.
- Model essay (86 words) + `150. ✓ Siehe den Mustertext in Abschnitt H
  dieser Seite (86 Wörter)` clean. Morozko image + Bilibin caption
  bottom-right, no overlap with the keys. Footer + `Seite 8 von 8` clean.
  No issues.

## Cross-checks done in this round

- Weekday/date re-check with `date -d` (Europe/Berlin): 10 Dec Thu,
  11 Dec Fri, 12 Dec Sat, 13 Dec Sun, 14 Dec Mon, 15 Dec Tue, 16 Dec Wed,
  17 Dec Thu, 18 Dec Fri, 19 Dec Sat, 20 Dec Sun, 30 Dec Wed, 11 Jan 2027
  Mon — every pairing in the edition is consistent.
- TO-FILL: 10 occurrences in the text layer, all verbatim from the core.
- Ex. 71 key `трилогия` unchanged (registry vs core + print).
- D2 junctions: 24 inter-script space chars (min 2.64 pt) and 4,882 space
  chars overall (min inter-ink gap 2.26 pt) on the rendered print PDF —
  0 collapsed spaces; visual read confirms normal spacing at every
  Russian/German junction.
- Print vs web text layer: byte-identical (59,754 B each, plain and layout).
- No internal labels, week/language codes, or process language on any
  reader-facing page; abstract is practice framing.

**Verdict: FINAL — 0 issues.**
