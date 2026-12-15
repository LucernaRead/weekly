# WEEKLY-KIT — 2026-w52-en-zh-tw

The Lucerna 英語週報 VOL.9（2026-12-21–27）en 目標 × zh-tw 讀者：英語正文凍結逐字照 core-en（FINAL），講解層繁體中文原生重寫（台灣用語，未由簡體版轉換）。8 版、150 題（P1 10/P2 17/P3 18/P4 18/P5 18/P6 18/P7 12/P8 39；A2 60/B1 68/B2 22），MODEL 90 詞。

## 核心（core-en，已核實與核心 KIT 一致）

- text.md `0702756b7cf4418dfeab9ecb0c56eaefc08895d8bf378987cf8bc659cd68b92b` 55,236 B
- print `cdeebdc794403d52300f8b0656f23dc3b3ef601694216250f323bf26bd1196de` 802,322 B
- web `90f8080cc02392cb4fd13b3d2f36fd5057a5e6d59241170b0b2a6353d803af8c` 352,405 B
- ABSTRACT `73979a9c80d230695a3e69ac2bb3b2b5415763cab523e45122f11e238a434ff3` 439 B

## 本版四 SHA（實測）

- `2026-w52-en-zh-tw.text.md` `1f9792899cdaa0291efad8be5bdea43e3fd8e2235383bdd4828107225ebc4f43` 55,279 B
- `The-Lucerna-VOL9-en-zh-tw.pdf`（print，q80 壓圖）`02528837c1986e7385dc06a42cfdb0f65d367602a2c314f917e21617c9e18d13` 1,917,602 B，8 頁
- `The-Lucerna-VOL9-en-zh-tw.web.pdf`（web，q80 壓圖）`f9bc65cc77f0184cf9306cc8a6e5ccb2aa68ce8a4b308f336ab8c5755874805a` 742,902 B，8 頁，文字層 45,114 B
- `ABSTRACT.txt` `32f3df96852fcef61940a7c23d81d898999960790a47f8234e6b649a5d113f6f` 399 B（繁中單行，無 ASCII 雙引號）

原始未壓：print 5,514,441 B、web 1,659,544 B（留 scratch）。壓圖 `tools/flate_to_jpeg.py --quality 80`；pdftotext 壓前壓後、print=web 逐位元組一致（45,114 B）；72dpi 渲染平均絕對差 print max 0.000181、web max 0.000279（門 ≤0.0005，q80 過，未用 q85）。

## 構建與重現

- 翻譯表 168 條、345 處替換（scratch `make_map.py`→`map.json`，`apply_map.py` 兩階段核次數全過）；欄頭/盒標題/正文/金句/範例信/範文/TO-FILL 盒文保留英文逐字，圖注與講解層繁中。
- svglib TC 面分層：`_tc_index`（endswith "TC"），Noto Serif/Sans CJK TC；8 SVG TC 計數 >0、CJK SC = 0；pdffonts 僅 TC 子集、無 SC。
- `run.py` rc=0，TOTAL 150、MODEL 90、零 FLOW OVERFLOW/HEAD TOO WIDE/BOX TITLE TOO WIDE；P1-headline flow 1828/1828，P8-keys y=2512/2560。
- 渲染鎖：2026-12-15T16:19:00Z claim（avail 1339MB，owner fanout-en-zh-tw-2045）；服務重啟殺掉驅動後在自有鎖內續跑 `render.py`（8 cards + print 原始）與 `tools/webpdf.py svg/ The-Lucerna-VOL9-en-zh-tw.web.pdf`，16:24:23Z 釋放自有鎖。
- 8 張 cards 全看圖：無溢出/重疊/壓頁腳，徽章「英語正文　繁體中文講解 — 給繁體中文讀者的版本」與頁腳「The Lucerna　英語週報 VOL.9　正文英語　講解繁體中文」齊全，圖與出處齊全，右緣乾淨。

## 門（實測）

- freeze baseline：核心自重現 8/8 SVG byte-identical，核心 SVG 未被改動。
- freeze diff rc=0：added CJK 總計 2,008、added Latin strings 106（講解層翻譯所致；本版非 strict-cjk 適用版）。
- p8 compare CLEAN：core 75 noted = edition 75，missing=[]，extra=0，keydiff=[150]。
- boxtitle_check：22 titles / 247 body lines / 0 DEFECT / 0 OBSERVE / 0 marginal。
- spill_sweep：36 boxes / 151 candidates / 0 SPILL。
- occlusion_audit：selftest OK，0 flags。
- registry（dump_reg.py）：150 條，page/level 分布同核心；key 與核心 FINAL text.md 核對僅 Q150 不同（譯「開放題——見寫作框；範文在框內」）。註：scratch-core-en/registry.json 為舊版殘留（Q106/107/135/149 舊 key），不作準；以核心 FINAL text.md 為準，keydiff=[150]。
- 自校：見 proofread-round1.md（自校 ≠ 獨立校對，未自認證 FINAL）。

## TO-FILL（7 個標記，盒文逐字保留英文）

- T1（×2）：Christmas Number One，12/25 13:00–15:00 公布。
- T2（×2）：七場 Boxing Day 英超比分。
- T3/T4：墨爾本 Test 前兩天 / Sydney–Hobart 領先帆船。
- T5：加拿大對瑞士世青比分。
- T6：飛鏢第三輪。

核心事實口徑照核心：Boxing Day 英/澳/新/加（無美國 lead）、2026 無 Ashes、Boxing Day Test 對手紐西蘭。

## round2 獨立校對修復（2026-12-15）

修 5 項：P2 WILL 說明縮為「承諾與將發生的事」；P3 譯註「a stream = 一次線上播放」；P3 圖注去「的」；P7 圖注「1772年繪」+ 去「正好」；Q132 註改「Tom 的班級在讀關於冬至的內容」。同類掃：講解層欄首 kinsoku 0（P1 TO-FILL 盒「】」孤行與 core-en 凍結版逐字相同，非講解層）；門重跑：TOTAL 150、p8 CLEAN 75=75 keydiff=[150]、occlusion 0、boxtitle 22/247/0、spill 0、freeze rc=0、pdffonts 僅 TC、TO-FILL 7、8 卡目檢徽章/頁腳/右緣乾淨、VOL.10 不斷行。重渲鎖 claim avail=1679MB、釋自有鎖。未自封 FINAL，待整輪重校。

未 insert/commit/push；未碰 weekly-direct。

## round3 獨立校對修復（2026-12-15）

修 1 項：Q50 答案註「拉森打他的第100場測試賽」→「拉瑟姆打他的第100場測試賽」（Tom Latham；content34.py:128、text.md:1175）。同類掃：全版講解層專名漢譯對核心逐一核（雪梨 Sydney、荷巴特 Hobart、墨爾本 Melbourne、愛德蒙頓 Edmonton、威爾特郡 Wiltshire、哈利波特 Harry Potter、蒙特婁 Montreal、里阿爾托 Rialto、紐卡索 Newcastle、曼城/曼徹斯特 Manchester (City)、溫布利 Wembley、博爾頓 Bolton、西漢姆聯 West Ham United、紅鹿市 Red Deer、亞歷山德拉宮 Alexandra Palace、愛丁堡 Edinburgh、塞繆爾・詹森 Samuel Johnson、約書亞・雷諾茲 Joshua Reynolds、倫敦 London、澳洲/紐西蘭/加拿大/瑞士），音形皆符、台灣用語，無同類誤譯。此註僅在 text.md 登記表：8 SVG 無「拉森/拉瑟姆」、print/web pdftotext 無此字，故不重渲；print/web/ABSTRACT SHA 與修前逐一相同（見上），pdftotext print=web 45,114 B、各 8 頁、TO-FILL 7。text 新 SHA/位元組見上（實測）。未自封 FINAL，待整輪重校。詳見 FIX-round3.md。
