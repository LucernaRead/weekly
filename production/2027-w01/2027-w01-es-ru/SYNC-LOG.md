# SYNC-LOG — 2027-w01 es-ru

- Ядро `core-es` FINAL (proofread-round3-independent, ноль находок).
  Четыре SHA ядра 2026-12-28 проверены sha256sum, точно как в задании/KIT:
  text `be1c71f8238f647d14d6280e35878346d98a4b89a6fa9029b3920a7cbfe05976` (51 131 B);
  print `7d568f062ac854a046e6f0ce35e160c4200fa408951fe53d80b711de6c41b89c` (2 474 576 B);
  web `ae987e3ee205de049491b3068f9194dc4b92853603321b744eade2a43e8639d7` (702 615 B);
  ABSTRACT `e0fb7a23968bf71b0fec0801b5ee0614e6a7089e4d9b0f52843b6093cd8a2783` (244 B).
- Метод: ядро скопировано в `2027-w01-es-ru/` (без __pycache__);
  пояснительный слой переведён на русский нативно через `map.json`
  281 запись/511 вхождений, `apply_map.py` с двухфазной проверкой чисел
  до записи. После этого во всех `.py` 0 CJK-идеограмм. Испанское ядро
  неизменно (AST-мультимножества: отсутствуют только `latin`, докстринг
  render и 2 имени PDF ядра как намеренные не-ядерные куски).
  `svglib.py` — версия 2026-w53 es-ru (serif-кириллица + швы + D2),
  `_D5_READER = "ru"`. Устаревшие скопированные файлы ядра перемещены в
  scratch `core-copy-stale/`, не удалены.
- Правки только пояснительного слоя: скобки/глосса P2 и скобка P3
  сокращены (FLOW OVERFLOW). Детали в WEEKLY-KIT.md.
- Render под lock + memory-gate ≥500 MB: claim попытка 842, доступно
  1 922 MB, owner `fanout-es-ru-37531-1798479868`, render rc 0, свой
  lock снят. Print сырой 2 489 388 → 858 438 B; web сырой 1 026 261 →
  619 705 B (flate_to_jpeg q80 на месте).
- Ворота все rc=0: run.py TOTAL 150/MODELO 83/ноль предупреждений;
  p8 extract 150/150, compare CLEAN keydiff=[137, 138]; occlusion
  0 флагов/NEW 0; boxtitle 0 DEFECT/0 OBSERVE; spill 0 SPILL;
  freeze diff +8 U+3000; freeze baseline ядра 8/8 SVG байт-в-байт;
  style_check 8 страниц/видимых CJK 0/бейджи без несоответствий;
  pdf_edge_scan 0 TOUCH/0 NEAR; pdftotext print=web по 59 845 B
  cmp-идентичны; pdffonts Newsreader/UnifrakturMaguntia/Noto Sans/
  Noto Serif + Noto CJK только U+3000, web Lucerna*.
- Четыре SHA выпуска:
  text `33c4e07f7381728992f167ad61cdd6a400b469631586129199998641ea59f1bd` (58 798 B);
  print `9bd7ef72ba652a1d3f36a1c87d43affa1a8a4603c818aa3fa9a684c8d98bad90` (858 438 B);
  web `0767cbf37c1cdcb14814a9ed5d55a07a8fb4ee7baa819554e34cc60d683085fc` (619 705 B);
  ABSTRACT `a2f050b682919bbc6d895fc262a0d72d51d69ae4c7198595a881bc2e9d41c2f2` (535 B).
- TO-FILL 11 мест без изменений из ядра (P1 1, P3 1, P4 6, P6 3);
  заполнение после сроков в те же слоты, затем build/render/ворота заново.
- Без git, insert, commit, push; index.json не тронут; другие
  выпуски/ядро/другие недели/weekly-direct не тронуты.
- Нужна независимая корректура; строитель не сертифицирует FINAL.
