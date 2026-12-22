# SYNC-LOG — W53 zh-tw-ru

- Core: `core-zh-tw` FINAL (independent round 4), four SHA
  re-verified at start and matched KIT (text c9fc505a 48,810 B;
  print ff50ce79 1,193,368 B; web 77853000 957,561 B;
  ABSTRACT c087605b 494 B). Core untouched.
- Method: copied core sources/assets; count-verified map
  (299 entries, 359 replacements, two-phase apply, longest-first;
  scratch `map.json`/`make_map.py`/`apply_map.py`) rewrote only
  the English explanation layer natively in Russian. Traditional
  Chinese target text, 150 exercises, keys, numbers, dates and
  24 TO-FILL markers identical to core (per page 2/2/1/13/6/0/0/0).
- Furniture verbatim from W52 zh-tw-ru (VOL.9→VOL.10): badge
  繁體中文正文　俄語講解　Текст на традиционном китайском,
  пояснения на русском; gloss prefix Прим.｜; Заполните /
  Сопоставьте; вы-address throughout; export headings
  Обложка/Жизнь/Культура/Спорт/Молодёжь/Глубокое чтение/
  Фокус на языке/Тест и ключи. `tools/tables.py` has no `ru`
  column (known). Russian date forms (31 декабря), 24-hour
  colon times (20:27, 6:28), inclusive deadlines
  по 5 января включительно.
- Fixes during build (count-asserted): P7 B1 head shortened
  (HEAD TOO WIDE), P3/P4 box titles shortened (boxtitle DEFECT /
  occlusion EDGE), Q71 note given Russian frame.
- Fonts: `_D5_READER="ru"` (sans Latin+Cyrillic → Noto Sans
  Medium/Bold), CJK TC faces only, no SC/JP; pdffonts verified
  print + web.
- No insert/commit/push; weekly-direct untouched.
