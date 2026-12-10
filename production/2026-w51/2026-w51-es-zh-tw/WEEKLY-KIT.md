# WEEKLY-KIT — 2026-w51-es-zh-tw（西班牙語目標，繁體中文講解）

VOL.8 · 2026 年 12 月 14–20 日刊期 · 150 題 · 2026-12-08 建置。
W51 西班牙語核心（`production/2026-w51/core-es`，FINAL）的 fan-out。
僅寫繁體中文講解層；西班牙語目標內容與核心逐字節相同（§5 的版式修正除外）。

## 1. 規格

- 目標語：西班牙語；讀者母語：繁體中文（臺灣／香港讀者）。
- 8 頁；150 題；A2 48 / B1 74 / B2 28。
- 題型：完成句子 47、單選 52、詞語配對 16、造句 7、句型轉換 6、
  判斷對錯 4、克漏字單選 13、翻譯 4、寫作 1。
- 頁尾：`La Lucerna　西班牙語週報 VOL.8　正文西班牙語　講解繁體中文`；
  頁碼行 `第{n}頁／共8頁`；P8 分隔線 `— 第{pg}頁 —`；譯註前綴 `譯註｜`。
- 來源：`production/2026-w51/core-es`（VOL.8，150 題；核心門禁
  2026-12-07：run.py 0 警告 TOTAL 150，freeze 8/8，p8 extract 150/150
  compare CLEAN，occlusion 0，keycheck 150/150，golden 8/8）。
- 風格前例：W50 es-zh-tw（`production/2026-w50/2026-w50-es-zh-tw`）
  同語對前例；W51 es-ko 的建置腳本／匯出／三方檢查作法。
- 建置 scratch（翻譯表、日誌、門禁 JSON）：
  `hidden_files/w51/scratch-fanout-es-zh-tw-dec08/`（`translations.py`、
  `build_map.py`、`map.json`、`apply_map.py`、`fix_coordinator.py`、
  `fix_coordinator2.py`、`apply_d2.py`、`apply_d2c.py`、
  `export_text_fanout.py`、`three_way_check.py`、`measure_junctions.py`、
  `adjudicate_freeze.py`、`measure_p8_baseline.py`、`render_driver5.sh`、
  `build1–4.log`、`render5.log`、`freeze*.log/json`、`p8-*.json`、
  `occlusion*.json/log`、`boxtitle.log`、`spill.log`、`registry.json`、
  `edition-svg-build1–4.sha256`、`fat-print-b4.pdf`、`fat-web-b4.pdf`、
  `slim-print.pdf`、`slim-print-dedup.pdf`、`slim-web.pdf`）。
- 工具：僅 `tools/venv/bin/python`。本次建置無 git 操作、無 commit／push、
  無 Discord。

## 2. 逐版內容（與核心一致，只列講解層語言）

- P1 頭版：El Gordo（12 月 22 日週二開獎）、CINCO CLAVES、BREVES、
  QUIZ RELÁMPAGO。
- P2 生活：La Navidad toma las calles（聖誕市集）、LOS DÍAS DE LA
  SEMANA。
- P3 文化：El cine cierra el año（哥雅獎、福爾奎獎、兩部大片）、
  GRANADA, CAPITAL EN 2031。
- P4 體育：La Liga cierra el año、國王盃十六強、歐冠第 6 輪。
- P5 青年：Benidorm Fest（12 月 17 日週四公布 18 首參賽歌曲）、
  《怪奇物語》第二卷。
- P6 深讀：Cómo se elige un presidente（就職談判）、聖誕籃子與退休金。
- P7 語言：未來式、樂透用語、年度詞彙；FRASES DE LA SEMANA（8 句金句）。
- P8 練習與答案：A–H 區，150 題答案全數刊出；寫作範文 99 詞。

## 3. 本週金句（P7，逐字摘自本期 P1–P6；繁體中文譯文見 P7 印版）

1. «El Gordo deja 400.000 euros por décimo.»（Página 1）
2. «Los niños de San Ildefonso cantan los números y los premios, uno a
   uno, en directo por televisión y por radio.»（Página 1）
3. «El mercado de la Plaza Mayor abre del 27 de noviembre al 31 de
   diciembre.»（Página 2）
4. «La Fira de Santa Llúcia se celebra desde 1786.»（Página 2）
5. «La gala será el sábado 6 de febrero de 2027 en el Navarra Arena de
   Pamplona.»（Página 3）
6. «La jornada 17, la última antes del parón de Navidad, se juega el fin
   de semana del 19 y el 20 de diciembre.»（Página 4）
7. «El jueves 17 de diciembre se dan a conocer las 18 canciones
   candidatas del Benidorm Fest 2027.»（Página 5）
8. «En la primera votación, el candidato necesita la mayoría absoluta:
   176 escaños de 350.»（Página 6）

## 4. 趨勢／事實來源

- 核心 es FINAL（2026-12-07 定稿）；本版未改任何西班牙語事實。
- 臺灣片名經查證（2026-12-08，網頁搜尋）：《復仇者聯盟：末日崛起》
  （臺灣 12 月 16 日上映）；《沙丘：第三部》。
- 協調員提供的兩項事實均已對核心來源自行核實（見 FIX-LOG.md
  Pass 1–2）：La Navideña 在西班牙廣場（非馬約爾廣場）；Q45、Q135
  均為繫動詞句，無直接受詞。

## 5. 圖片（只用明確 PD／CC0，逐張核許可）

- 與核心相同：1890 年 Teatro Real 版畫（Wikimedia Commons，公共領域）、
  中世紀祈禱書手稿（公共領域）、天鵝羽毛筆（Wikimedia Commons，
  公共領域）。本版未新增圖片。

## 6. TO-FILL（待補填清單）

19 處標記，原文照錄、未填寫，與核心同一組：RAE 理事長選舉結果；
哥雅獎提名（12 月 15 日週二 11:00）與福爾奎獎得獎名單（12 月 19 日
週六）；第 16 輪賽果（12 月 11–14 日）、歐冠第 6 輪賽果（12 月 8–9 日）
與國王盃表頁尾；P6 成績框（10 處：29-N 官方結果、投票率、PP／PSOE／
Vox 得票與席次、絕對多數？）與退休金最終數字（12 月 15 日週二）。
勝方一致性：PP／Feijóo（依核心 KIT §6）。

## 7. 構建命令與門禁輸出（2026-12-08，build 4 終版；build 5 渲染）

Build 4（最終內容版；Pass 0–3 見 FIX-LOG.md）：

```
run.py: exit 0, TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE
  by page: 10/18/18/18/18/18/12/38; A2 48 / B1 74 / B2 28
  MODELO 99 words; P7 col3 1934.89; P8-keys flow cursor 2471/2560
freeze baseline: 8/8 byte-identical (core SVGs untouched)
freeze diff adjudicated PASS (adjudicate_freeze.py):
  s2t identity over 40,940 edition SVG chars: 0 Simplified leaks;
  10 s2t-changed chars are Taiwan-allowlist forms 布×8 / 托×1 / 里×1
  (OpenCC s2t maps them to 佈/託/裏, Taiwan standard keeps 布/托/里;
  precedent W51 en-zh-tw KIT "裡 not 裏"); t2s-0-diffs NOT used as a test
  Latin-word multiset diff: exactly 7 expected words
  (PÁGINA/SPANISH/WEEKLY/LUCERNA 8→0 furniture; Oxford 5→3,
  Cambridge 3→2, Forqué 17→14 — proper names in TC gloss literals)
  25 added + 23 removed strings: all P8 re-wrap fragments, verified
  present in edition/core full text when stripped
p8 extract: 150/150, compare CLEAN, keydiff=[137, 138]
  (137/138 are A2 翻譯 keys legitimately in Traditional Chinese)
occlusion_audit: selftest OK + 0 flags
boxtitle: 0 DEFECT, 2 OBSERVE (P2 +112.0 px, P5 +17.7 px — both
  inherited, identical to core)
spill sweep: 0 SPILL (101 OBSERVE)
export: 2026-w51-es-zh-tw.text.md, 50,980 bytes, 1,383 lines, 150 exercises
  registry keydiff vs core: [137, 138, 150] (expected)
three_way_check (separator parser adapted for TC "— 第 {pg} 頁 —",
  drop-after-grouping as es-ko did for Korean):
  (a) registry vs core 147/150 — diffs only 137, 138 (TC 翻譯 keys)
      + 150 (explanation label "（開放題，範文如下）")
  (b) printed keys from P8 SVG 150/150, registry vs printed 150/150;
      Q150 prints "✓ 範文見本頁 H 區（99詞）"
  (c) key-in-article 150 checked, 0 missing
```

Build 5（渲染，2026-12-08 10:37–10:56 UTC）：

```
render driver render_driver5.sh, long-lived shell pid 33076, 5 s foreground poll
  attempt 1: FAILED to claim lock after 180 attempts (15 min, heavy contention)
  restarted as pid 44691; lock claimed 2026-12-08T10:54:04Z
  (memory 1,926 MB available, ≥500 MB gate passed)
  render.py (print + web) rc=0 at 2026-12-08T10:56:44Z; lock released
  fat print PDF 3,046,489 B; fat web PDF 896,736 B; 8 cards rendered
  (driver log cosmetic bug: its `ls` lines name La-Lucerna-VOL8-es-ko.pdf;
  the edition PDFs were written with the correct es-zh-tw names)
post-render: SVG hashes unchanged vs build 4 (post-render sha256 = build 4)
  fat print/web pdftotext byte-identical (111,127 B each)
D2 junction scan (measure_junctions.py, rendered cards):
  141 junctions, 0 at ≤1 px (min gap 4 px) — D2+D2b+D2c holds
edge scan (fat print PDF): 8 pages, 0 TOUCH, 0 NEAR
style_check (fat print PDF): rc=0; P8 min font 10.12 pt (floor 9.75 pt);
  badges 138, no mismatches; CJK 496 chars in visible text
slimming:
  print: jpeg_passthrough.py 3,046,489 → 1,787,663 B
         font_dedup.py → 678,013 B (< 1 MB)
  web:   flate_to_jpeg.py q80 896,736 → 760,062 B (NO font_dedup on web PDF)
  text layer byte-identical to the fat build at every step (pdftotext cmp)
re-gates on the SHIPPED slimmed files:
  style_check rc=0 (P8 min font 10.12 pt)
  edge scan 0 TOUCH / 0 NEAR
  print-vs-web text byte-identical (111,127 B) and identical to the fat build
  fat builds kept in scratch (fat-print-b4.pdf, fat-web-b4.pdf)
```

Build 6（Stranger Things 一週年重寫，2026-12-08 11:17–11:30 UTC；見
FIX-LOG.md Pass 7；scratch
`hidden_files/w51/scratch-fix-es-zh-tw-stranger-dec08/`）：

```
run.py: exit 0, TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE
  by page: 10/18/18/18/18/18/12/38; A2 48 / B1 74 / B2 28
  MODELO 99 words; P7 col3 1934.89; P8-keys flow cursor 2471/2560
  P5 col3 ends 1433.28; P5-ex ends col 2/3 y=2406/2580
registry diff vs build 5: Q68 + Q69 notes only (keys B / C unchanged)
text.md diff vs build 5: exactly 8 lines (article, fact box, shb,
  etvous + gloss, Q68 stem, Q68 note, Q69 note); 51,084 bytes, 1,383 lines
three_way_check: (a) 147/150 (same expected [137, 138, 150]);
  (b) printed keys from P8 SVG 150/150; (c) key-in-article 150, 0 missing
freeze diff vs build 5: exactly the reframe strings (p5 article / fact
  box / shb / etvous / Q68 re-wrap fragments; p8 Q68/Q69 note fragments)
adjudicate_freeze: PASS — s2t identity 41,031 chars, 0 leaks
  (+10 Taiwan-allowlist 布/托/里, same as build 5); Latin-word diff =
  the 7 expected + exactly 20 reframe words, each hand-verified
  (EXPECTED_DIFF updated in adjudicate_freeze6.py); unexplained
  added 29 / removed 23 = the reframe re-wrap fragments
p8 extract: 150/150, compare CLEAN, keydiff=[137, 138]
occlusion_audit: selftest OK + 0 flags
boxtitle: 0 DEFECT, 2 OBSERVE (P2 +112.0 px, P5 +17.7 px — both
  inherited, identical to core)
spill sweep: 0 SPILL (101 OBSERVE)
P5 render check (PNG from build-6 SVG, viewed): article reflows cleanly,
  fact-box line fits, shb/etvous/Q68 print the reframe; P8 viewed:
  Q68/Q69 answer lines print the new glosses, no overflow
render driver render_driver6.sh, sleeper pid 63901, 5 s foreground poll
  lock claimed 2026-12-08T11:26:40Z after 6 polls behind
  cascade-zh-tw-it-dec08 (memory 2,179 MB available, ≥500 MB gate passed)
  render.py (print + web) rc=0 at 2026-12-08T11:27:36Z; lock released
  fat print PDF 3,047,507 B; fat web PDF 897,592 B; 8 cards rendered
post-render: SVG hashes unchanged vs build 6
  fat print/web pdftotext (-layout) byte-identical (111,439 B)
D2 junction scan (measure_junctions.py, rendered cards):
  141 junctions, 0 at ≤1 px (min gap 4 px) — D2+D2b+D2c holds
edge scan (fat print PDF): 8 pages, 0 TOUCH, 0 NEAR
style_check (fat print PDF): rc=0; P8 min font 10.12 pt (floor 9.75 pt);
  badges 138, no mismatches; CJK 496 chars in visible text
slimming:
  print: jpeg_passthrough.py 3,047,507 → 1,788,681 B
         font_dedup.py → 679,069 B (< 1 MB)
  web:   flate_to_jpeg.py q80 897,592 → 760,918 B (NO font_dedup on web PDF)
  text layer byte-identical to the fat build at every step (pdftotext
  -layout cmp, 111,439 B)
re-gates on the SHIPPED slimmed files:
  style_check rc=0 (P8 min font 10.12 pt)
  edge scan 0 TOUCH / 0 NEAR
  print-vs-web text byte-identical (111,439 B) and identical to the fat build
  fat builds kept in scratch (fat-print-b6.pdf, fat-web-b6.pdf)
P8 last baseline MEASURED from PDF span origins
  (measure_p8_baseline.py, shipped print PDF): separator
  «— 第 8 頁 —» origin 1900.17 pt = SVG y 2533.56, 62.4 px clear of the
  footer hline (SVG y 2596); last answer baseline Q74 note «大結局»
  SVG y 2538.04, 58.0 px clear; footer text SVG y 2624 — IDENTICAL to
  build 5
only p5 + p8 SVGs changed vs build 5 (p1–p4, p6, p7 byte-identical);
  p8 changed only in the Q68/Q69 RESPUESTAS lines (registry-driven)
```

Build 7（Q78 過去進行式，2026-12-08 11:31–11:37 UTC；見 FIX-LOG.md
Pass 8；同上 scratch）：

```
scope addition (coordinator): Q78 stem "Todos están ___ el capítulo
  final. (esperar)" was present-tense waiting for a finale that aired a
  year ago — temporally incoherent with the reframed article. Stem verb
  present → past progressive: "Todos estaban ___ el capítulo final.
  (esperar)". Key "esperando" CORRECT and unchanged; Q78 gloss
  "esperar → esperando" states no upcoming finale, unchanged. Section-C
  grammar point still works (estar + gerund, now in the imperfect).
run.py: exit 0, TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE
  by page: 10/18/18/18/18/18/12/38; A2 48 / B1 74 / B2 28
  MODELO 99 words; P7 col3 1934.89; P8-keys flow cursor 2471/2560
  P5 col3 ends 1433.28; P5-ex ends col 2/3 y=2406/2580
registry: identical to build 6 (stems are not in the registry)
text.md diff vs build 6: exactly 1 line (Q78 stem); 51,085 bytes, 1,383 lines
  verification: "Todos están ___ el capítulo final" 0× (text.md + both
  SVGs); "Todos estaban ___ el capítulo final" 1× (text.md + p5 SVG)
three_way_check: (a) 147/150 (same expected [137, 138, 150]);
  (b) printed keys from P8 SVG 150/150; (c) key-in-article 150, 0 missing
freeze diff vs build 6: exactly the Q78 stem (1 added + 1 removed string,
  p5 only); adjudicate_freeze PASS — s2t identity 41,033 chars, 0 leaks
  (+10 Taiwan-allowlist 布/托/里); Latin-word diff = the 7 expected +
  20 reframe words + están (2, 1) / estaban (0, 1) (EXPECTED_DIFF updated
  in adjudicate_freeze6.py); unexplained added 29 / removed 23 (unchanged)
p8 extract: 150/150, compare CLEAN, keydiff=[137, 138]; extract JSON
  identical to build 6 (Q78 printed key "esperando" unchanged)
occlusion_audit: selftest OK + 0 flags
boxtitle: 0 DEFECT, 2 OBSERVE (P2 +112.0 px, P5 +17.7 px — both
  inherited, identical to core)
spill sweep: 0 SPILL (101 OBSERVE)
P5 render check (PNG from build-7 SVG, viewed): Q78 prints
  "Todos estaban ___ el capítulo final. (esperar)" in section C;
  everything else identical to build 6, no overflow
render driver render_driver7.sh, sleeper pid 71833, 5 s foreground poll
  lock claimed 2026-12-08T11:35:09Z after polls behind cascade-zh-tw-nl
  (memory 1,514 MB available, ≥500 MB gate passed)
  render.py (print + web) rc=0 at 2026-12-08T11:36:37Z; lock released
  fat print PDF 3,047,509 B; fat web PDF 897,585 B; 8 cards rendered
post-render: SVG hashes unchanged vs build 7
  fat print/web pdftotext (-layout) byte-identical (111,465 B)
D2 junction scan (measure_junctions.py, rendered cards):
  141 junctions, 0 at ≤1 px (min gap 4 px) — D2+D2b+D2c holds
edge scan (fat print PDF): 8 pages, 0 TOUCH, 0 NEAR
style_check (fat print PDF): rc=0; P8 min font 10.12 pt (floor 9.75 pt);
  badges 138, no mismatches; CJK 496 chars in visible text
slimming:
  print: jpeg_passthrough.py 3,047,509 → 1,788,683 B
         font_dedup.py → 679,072 B (< 1 MB)
  web:   flate_to_jpeg.py q80 897,585 → 760,911 B (NO font_dedup on web PDF)
  text layer byte-identical to the fat build at every step (pdftotext
  -layout cmp, 111,465 B)
re-gates on the SHIPPED slimmed files:
  style_check rc=0 (P8 min font 10.12 pt)
  edge scan 0 TOUCH / 0 NEAR
  print-vs-web text byte-identical (111,465 B) and identical to the fat build
  fat builds kept in scratch (fat-print-b7.pdf, fat-web-b7.pdf)
P8 last baseline MEASURED from PDF span origins
  (measure_p8_baseline.py, shipped print PDF): separator
  «— 第 8 頁 —» origin 1900.17 pt = SVG y 2533.56, 62.4 px clear of the
  footer hline (SVG y 2596); last answer baseline Q74 note «大結局»
  SVG y 2538.04, 58.0 px clear; footer text SVG y 2624 — IDENTICAL to
  builds 5 and 6
only p5 SVG changed vs build 6 (p1–p4, p6, p7, p8 byte-identical);
  p8 is byte-identical to build 6 (Q78 key/gloss unchanged, stem lives
  only on p5)
```

## 8. 自校記錄（構建者自查，SOP §8）

- 自校 round 1（`proofread-round1.md`）：全文 1,383 行對核心逐行讀完；
  星期以 `date -d`（Europe/Madrid）重算，全數相符；數字全數核對；
  19 處 TO-FILL 原文照錄未填；金句 8/8；範文 99 詞；三項協調員修正
  已在答案中核實（Q14 西班牙廣場、Q45 繫動詞＋表語、Q135 繫動詞句）。
  8 張卡片全數目視檢查 — 無缺陷。**結論：NO OPEN FINDINGS。**
- P8 最後基線以 PDF span origins 實測（`measure_p8_baseline.py`，
  出貨版印刷 PDF）：分隔線 «— 第 8 頁 —» origin 1900.17 pt =
  SVG y 2533.56，距頁尾橫線（SVG y 2596）62.4 px；最後答案基線
  Q74 註解 «大結局» SVG y 2538.04，距頁尾橫線 58.0 px；頁尾文字
  SVG y 2624。（流程游標 2471 不是最後基線 — 以實測值為準。）
- 檢查工具（本次實際執行者，皆為真實工具）：run.py、freeze baseline、
  freeze diff（adjudicate_freeze.py）、p8 extract／compare、
  occlusion_audit、boxtitle、spill sweep、export_text_fanout.py、
  three_way_check.py、measure_junctions.py、pdf_edge_scan.py、
  style_check.py、jpeg_passthrough.py、font_dedup.py、flate_to_jpeg.py。
  本版無 edition-local checks.py，亦無 tools/checks.py — KIT 不引用。

## 9. 最終文件（2026-12-10 FIX2 實測值；瘦身後文件為準）

FIX2（SC→TC 字體修正，見 §11）重建 8 個 SVG 與兩份 PDF；以下為現行
出貨值。Build 7 值已取代，保留於本節末作歷史。

```
print PDF: La-Lucerna-VOL8-es-zh-tw.pdf
  666,662 B
  sha256 05b4a9d06184a6e92e2c90983c37486feb25e0241ddda424ed51a515a691436b
web PDF:   La-Lucerna-VOL8-es-zh-tw-web.pdf
  765,856 B
  sha256 ab6bd12457e15ab76ecb0a4a898c100655c94c630a4bc722249e539f403ba854
text:      2026-w51-es-zh-tw.text.md
  51,085 B, 1,383 lines, 150 exercises
  sha256 283a51368149e7363645937dd3be165f8fd15a1e062e6dcf1c34ba873b48ad6a
ABSTRACT:  ABSTRACT.txt
  266 B, single line, 0 ASCII double quotes
  sha256 cc68e72464aca56334312dcbc01bae8ff4f17a3ccedc8b56a5b066587c1ade03
```

SVG hashes（FIX2＝現行出貨版，渲染後不變）：

```
e37679996fbf1e4a00adb92a12dcec01284a7aba4368a657f90a45364ba7bd54  svg/p1-portada.svg
13df2b0533ce2e4d7c1b0db6acb4880e4b076a058898ae667418f8137a32c63b  svg/p2-vida.svg
ca7cc0a926d7bfa923a91af46bf4d7adcf9d81aa7c91c567c8ff313392456c94  svg/p3-cultura.svg
6b0f0ad087f1fb498edd8fc2756153f750880f9d4bc21eb55f6382b843512923  svg/p4-deporte.svg
e60efc4e635b49a0d1581398db4caf34903a8ea58b2479e123ae0348ef4157e3  svg/p5-juventud.svg
8d2042b817a2f7bae0b60eeb61ed63609e4269176796079d0324058e1e2f4198  svg/p6-afondo.svg
039dd53862847164902f206f2b14a347e9cbfd2901e99f7c60e799740c142848  svg/p7-lengua.svg
f5b75593942db3a176363443d17e0d13c5b2e99525433c6c0402d100968a25bf  svg/p8-ejercicios.svg
```

Build 7 歷史值（2026-12-08 11:37 UTC 實測值，已由 FIX2 取代，僅作記錄）：

```
print PDF: 679,072 B
  sha256 3262252ff52464b4c3d0a01bae810841e53b1ceecf0524ef9e2bd8959eda9271
web PDF:   760,911 B
  sha256 7b559bde0f333cc774979be9514a16f31722c97eafe6229244686013eacf6fbb
SVG hashes（build 7；p8 與 build 6 相同）：
7264006250d0eaada8758b47e22f6a6ae10bcd131934cc7972e96dba43f27270  svg/p1-portada.svg
249769d3d8e4b11f6c8b1818f2c41dc90e28c47e22dfb0b3c28934d850dc0e3d  svg/p2-vida.svg
84635bfac02e276e36c9b4d97a4d41295c9643a16cfef1bc7448854a922a013f  svg/p3-cultura.svg
cb707e1923279a1dcb41201559b2d81eecb395a656b99209dfc381eeb0ee05f0  svg/p4-deporte.svg
d1f0252630f6586177f22f9441f5f0f9a1f8fd79c715ecfb37f01a38fcf2b288  svg/p5-juventud.svg
740119c87e1b11555496c804f2b2e30acfd3758bde7427685e97d9c39a69192b  svg/p6-afondo.svg
9aaf5474bc56904e2ea0d9d86c32c639dfcdad715be548cb3649353a6a96a230  svg/p7-lengua.svg
da9ee0c1a748b242678dc22256dec1ae024dbc418f9e99b332f7ce067c51b4ae  svg/p8-ejercicios.svg
```

## 10. ABSTRACT.txt（繁體中文，單行）

```
La Lucerna 西班牙語週報：12月22日聖誕樂透 El Gordo 開獎、街頭聖誕市集、哥雅獎與福爾奎獎、甲級聯賽與國王盃、貝尼多姆音樂節與就職投票——用西班牙語閱讀學西班牙語，150道練習（A2–B2）附答案。
```

## 11. FIX2 — SC→TC 字體修正（2026-12-10；詳見 FIX2-LOG.md）

原因：build 7 出貨版誤用簡體 CJK 字體（Noto Serif/Sans CJK SC）；
繁體讀者版 855 處字形錯誤／166 個不同字（掃描見 FIX2-LOG.md）。
修正僅改版面字體選擇，core-es 不動，文字內容逐字節不變（text.md、
ABSTRACT.txt SHA 與 build 7 相同；pdftotext 文字層五方逐字節相同）。

- `svglib.py`（本版副本，僅此檔改動）：`_sc_index` → `_tc_index`
  （TTC index 3，經 face-name 列表核實為 TC）；`_FAMILY` 改為
  `Noto Serif CJK TC`／`Noto Sans CJK TC`；註解同步改 TC。
- 重建：`run.py` rc=0，TOTAL 150，0 overflow；8 個 SVG 文字節點多集
  與修復前相同（2,720 節點），僅 743 處 `CJK SC` → `CJK TC` 字體
  字串；8 張卡片重渲；斷行掃描 383 段 0 違規。
- 瘦身：print `jpeg_passthrough.py`（3,056,213 → 1,797,387 B）→
  `font_dedup.py`（→ 666,662 B，< 1 MB）；web `flate_to_jpeg.py`
  q80（902,530 → 765,856 B；web PDF 不做 font_dedup）。
- 驗證：pdffonts 0 CJK SC（print 4 個合併 TC 字體；web 24 個 TC
  字體）；SVG 0 `CJK SC`、743 次 `CJK TC`；web 圖片 3/3 DCTDecode；
  8 頁；text 層逐字節相同；像素證據（週／獎／第／空四字 TC 核對）
  見 FIX2-LOG.md。
- 現行出貨值（§9）：

```
print PDF: 666,662 B
  sha256 05b4a9d06184a6e92e2c90983c37486feb25e0241ddda424ed51a515a691436b
web PDF:   765,856 B
  sha256 ab6bd12457e15ab76ecb0a4a898c100655c94c630a4bc722249e539f403ba854
text.md:   51,085 B（不變）
  sha256 283a51368149e7363645937dd3be165f8fd15a1e062e6dcf1c34ba873b48ad6a
ABSTRACT:  266 B（不變）
  sha256 cc68e72464aca56334312dcbc01bae8ff4f17a3ccedc8b56a5b066587c1ade03
```

- 獨立校對第 4 輪（`proofread-round4.md`）：FIX2 落地已驗，唯一
  issue 為本 KIT §9 仍列 build 7 舊值——即本次 KIT 修正所修之處；
  其餘檢查全數通過。
