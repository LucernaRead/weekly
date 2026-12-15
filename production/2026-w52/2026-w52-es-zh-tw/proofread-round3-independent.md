# proofread-round3-independent — 2026-w52-es-zh-tw（VOL.9）

**Verdict: FINAL**（整輪全量獨立校對零問題）

## 前輪 4 處 kinsoku 復驗
- P3 ¿Y TÚ?：問句重排後「？」不再行首，décimo（十分之一份額）限定與「用西班牙語寫兩句」俱全。
- P5 PARA SEGUIR：「、」不再行首，禮物清單（新的、二手的、分享的各一）與算總價、25 日影集俱全。
- P7 A2 未來式注：「；」不再行首，tener→tendré、haber→habrá 俱全。
- P7 CARTAS：「，」不再行首，截稿無真實來信／範例信／順延 VOL.10 披露完整，VOL.10 不斷行。

## 四 SHA 復算（與派單/KIT 一致）
- text `292ff76b…2f65` 54,209 B；print `4fdceee0…312c` 2,525,964 B
- web q80 `53728ce2…aad2` 858,280 B；ABSTRACT `83901814…1440` 358 B（繁中單行、無 ASCII 雙引號、含刊名/VOL.9/主題/A2–B2/150 題/刊期）

## 整輪全量核（渲染卡/PDF 上核，非只查前輪）
- 核心錨點：El Gordo 12-22 週二、新 Cortes 12-23 週三 10:00、29-N 宣告未完成且未印官方黨派席位；TO-FILL 10 處與 core-es 逐字同（含 P4 裸標記）；日期星期 date -d 全核（12-21–27、12-28/31、1-5/6、2027-3-22）。
- 繁中講解層逐條對核心：範圍/分母/情態/總數/月份/期限限定無丟（OCU 七城市樣本、56% 對 2025 年 54%、各調查樣本不同、73% OBS、截稿時態）；décimo 每處均「每張/一張 décimo（十分之一份額）」或完整彩券十分之一份額，裸「每張彩票」0 處；presidir 限定「第一輪當選主席需要176票」P6/P7 一致。
- 金句逐字摘自本期（P1/P2/P3/P4/P5/P6 出處頁正確）；¿Y TÚ? P2–P5 均「用西班牙語寫兩句」（P2 含第7頁刊登承諾）；PARA SEGUIR P3 三詞寄編輯部、P5 清單俱全；人稱全版「你」、無「您」；簡體專用字掃 0 命中；講解未添加核心外事實，譯註詞均真出正文。
- 150 題逐題鍵核：編號連續、級別 A2 48/B1 74/B2 28，答案對題面/原文/圖表復算無誤（含 328,000、108,000、176=350 絕對多數、70/30、15,304）；137/138 繁中翻譯鍵正確；范文 89 詞在 80–100 內。
- text.md 首行含刊名/VOL.9/主題，頁眉/框題/練習標籤（填空/造句/改寫/翻譯/判斷/寫作）均繁體，英文 stub 0 處。
- 機械門自跑：freeze baseline 8/8 SVG 逐字節同、diff 新增 CJK 1,352/Latin 36（講解引詞與答案前綴，正文凍結）；p8 compare CLEAN、150/150、missing=[]、extra=0、keydiff=[137,138]，note-set 相等；occlusion 0 flags（陽性對照 OK）；boxtitle 47/491 0 DEFECT/OBSERVE；spill 38 框 0 SPILL；pdf_edge_scan 8 頁 0 TOUCH/NEAR。
- 兩 PDF 均 8 頁；pdftotext print/web 各 54,528 B 逐字節一致；pdffonts 僅 TC 面（Noto Serif/Sans CJK TC + Newsreader + UnifrakturMaguntia，web 為 Lucerna*TC 子集），無 SC 面。
- 8 卡逐張目檢：徽章/頁腳配對「正文西班牙語　講解繁體中文」+「第{n}頁／共8頁」逐頁齊，右緣無觸邊、無孤標點/kinsoku 行首、CJK 接縫斷行可讀、VOL.9/VOL.10 不斷行，圖片與出處齊（線描標非照片）。

未 insert/commit/push。
