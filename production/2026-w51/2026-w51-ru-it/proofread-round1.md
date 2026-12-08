# Self-proofread round 1 — 2026-w51-ru-it

Reader: fan-out builder (self-proofread, SOP §8). Read: the full
`2026-w51-ru-it.text.md` (880 lines) + all 8 rendered cards viewed at
full size (`cards/*.png`, 1950×2700). Gates re-run in the edition dir
after copying (checks PASS, gates 17/17, freeze 8/8, SVG hashes match
the build). Date: 2026-12-07.

## 1. Text read (full .text.md)

- 150 exercises, 288 blocks; counts by level A2 41 / B1 84 / B2 25,
  by page 10/18/18/18/18/18/12/38 — all match the core.
- Every key checked against its stem and the article: all consistent
  (e.g. ex. 49/126 `44,66` Europe record; ex. 56/127 `10:3`;
  ex. 113 `lunedì 14 dicembre`; ex. 125/138 Trusova the only
  Russian woman in the Grand Prix Final; the Masha reading weekdays
  17 Thu / 18 Fri / 19 Sat / 20 Sun; model essay 86 words).
- Ex. 71 key `трилогия` unchanged. TO-FILL 10 occurrences, all carried
  over verbatim (no invented results or temperatures).
- Weekday/date pairings re-checked with `date -d` (Europe/Moscow):
  14 Dec Mon, 17 Dec Thu, 18 Dec Fri, 19 Dec Sat, 20 Dec Sun,
  30 Dec Wed, 11 Jan 2027 Mon — every printed label matches,
  including the P4 table (Чт 10.12, Пт 11.12, Сб 12.12, Вс 13.12,
  Вт 15.12, Ср 16.12, Чт 17.12) and `lunedì 14 dicembre` (ex. 113).
- Italian notes: grammar notes correct (`il caso dativo`,
  `l'aspetto perfettivo`, `il processo / il risultato`,
  `«а» — contrapposizione`, `«или» — scelta`, `«поэтому» — perciò`);
  dates in Italian; proper names kept Russian. F-MAIL: editor's
  examples + Italian disclosure, no reader letter invented.
- No internal labels/codes/process language on reader-facing pages;
  the abstract is practice framing.

## 2. Cards viewed (all 8)

- **P1:** masthead, badge line `TESTI IN RUSSO　SPIEGAZIONI IN
  ITALIANO — L'EDIZIONE PER I LETTORI ITALIANI`, headline 42 chars,
  `СЕЙЧАС ВЫ ORA TOCCA A TE`, `О ЧЁМ ПИШУТ I MEDIA`, `В ЭТОМ НОМЕРЕ
  SOMMARIO`, `СЛОВО НЕДЕЛИ LA PAROLA`, `КОРОТКО IN BREVE`,
  `БЛИЦ-ВИКТОРИНА QUIZ LAMPO` + Italian note, weather TO-FILL boxed,
  photo + caption + credit, footer `Pagina 1 di 8`. Clean.
- **P2:** `ЖИЗНЬ VITA` band, gloss boxes with `Nota — ` prefix,
  word cards (the FIX1 line `cartolina gratuita in piazza Manezhnaya`
  fits on one line inside its box), `А ВЫ? E TU?`, photo + caption +
  credit, exercises 11–28 with Italian bridges. Clean.
- **P3:** `КУЛЬТУРА CULTURA` band, gloss boxes, `ГЛАВНОЕ — КОРОТКО`,
  `КАК ПРОВЕСТИ ВЕЧЕР`, exercises 29–46. Clean.
- **P4:** `СПОРТ SPORT` band, First Channel Cup table
  (`Coppa del Primo Canale: 9–13 dicembre`) and KHL table
  (`KHL: 15–17 dicembre`) with TO-FILL markers, gloss box,
  `КОРНЕВ: ТРИ ЗОЛОТА` / `ОВЕЧКИН: ЦИФРЫ` side boxes, exercises
  47–64. Clean.
- **P5:** `МОЛОДЁЖЬ GIOVANI` band, gloss boxes, `КИНО 17 ДЕКАБРЯ`,
  `«ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО`, `ИГРЫ И «АЛИСА»`, exercises
  65–82. Clean. (The `КТО` box-title +40.3px is the inherited core
  geometry, §4; visually the title sits inside its box.)
- **P6:** `БОЛЬШОЙ РАЗБОР IN PROFONDITÀ` band, calendar strip 14–20
  with weekdays пн вт ср чт пт сб вс all correct, chart bars
  34/27/21/18% with labels, practice-data disclosure in Italian,
  `ЗА И ПРОТИВ PRO E CONTRO`, exercises 83–100. Clean.
- **P7:** `ЯЗЫК LINGUA` band, three levels A2/B1/B2, `ОШИБКИ ERRORI`
  with Italian notes, `СЛОВО LA PAROLA`, `ПИСЬМА ЧИТАТЕЛЕЙ` with
  editor's examples + Italian disclosure, Pushkin portrait + caption
  + credit, `ФРАЗЫ НЕДЕЛИ FRASI DELLA SETTIMANA (CITATE ALLA
  LETTERA)` 8/8 quotes with page tags, next-week band. Clean.
- **P8:** `ТЕСТ И ОТВЕТЫ TEST E RISPOSTE` band, test 113–150
  (Italian type names: Completa, Parafrasa, Riscrivi, Tema, Collega
  le coppie, Forma la frase), Masha reading, model essay,
  `ОТВЕТЫ – RISPOSTE – IN ORDINE DI PAGINA; CERCA IL NUMERO
  DELL'ESERCIZIO` with right note, answers in 4 columns, page
  separators `— СТРАНИЦА 1 —` … `— СТРАНИЦА 8 —`. Last key baseline
  2547.28 (`119. A — 11 gennaio`, col 3), ~49px above the footer
  hline 2596; inside the 2560 guide. Clean.

## 3. Junction spacing (D2 watch)

353 spaced Cyrillic↔Latin junctions measured on the rendered cards
(PNG pixel probe at every spaced letter-letter boundary): 0 real
defects. The 17 zero-gap hits are all dark-band probe artifacts
(band titles/subtitles/next-week band, light text on dark green);
re-probed with a light-ink probe — light gaps 7–50px — and three
crops viewed. 1 marginal at 2px (the `·` separator, crop-verified
clear gap); 15 at 3–4px (visible gaps, renderer characteristic).
No D2/D3 port needed; `svglib.py` is byte-identical to the core.
Full record in FIX-LOG.md.

## 4. Inherited observations (not defects, observed not fixed)

- boxtitle_check.py: 2 flags, byte-identical to the core — P1 `[BODY]
  2026 ` +16.7px, P5 `[TITLE] КТО` +40.3px. Frozen Russian geometry;
  visually both titles sit inside their boxes.
- Flow cursors are not ink: P5-ex cursor 2594 vs bottom 2580
  (last ink row 2561, ~35px above the footer hline); P8-keys cursor
  2275.34 vs the real last key baseline 2547.28 (§2, P8).
- `ru_textmd.py` separator `— СТРАНИЦА 8 —` is the shared exporter
  template, identical in ru-es.

## 5. Fix made during the build (already fixed and re-gated)

- FIX1: P2 word-card spill — Italian example shortened to
  `cartolina gratuita in piazza Manezhnaya` (see FIX-LOG.md).
  spill_sweep after the fix: 0 SPILL. Not an open issue.

**Verdict: FINAL — 0 issues.**
