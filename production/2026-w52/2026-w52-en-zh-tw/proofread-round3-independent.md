# proofread-round3-independent — 2026-w52-en-zh-tw

NOT FINAL — 1 項（講解層人名音譯誤譯）。其餘整輪全量零發現；前輪 5 項（kinsoku 4 + Q132）已修並驗訖。

## 問題清單（位置 / 原文 / 應為 / 證據）

1. Q50 答案註（text.md 第1175行；content34.py:128；P8 印刷答案不含此註，僅 text.md 登記表）：「拉森打他的第100場測試賽」——核心人名 Tom Latham（P1/P4 正文、Q50 題面），標準漢譯拉瑟姆／萊瑟姆；「拉森」對應 Larsen/Larson，與 Latham 音形皆不符，讀者按此檢索不到本人。應改「拉瑟姆打他的第100場測試賽」（字數不變，P8 note-set 不受影響）。

## 已核零發現（整輪，非僅前輪項）

- 四 SHA/位元組與派單、KIT 逐一相符：text 3d590312… 55,276B、print q80 02528837… 1,917,602B、web q80 f9bc65cc… 742,902B、ABSTRACT 32f3df96… 399B；print/web 各 8 頁。
- 機械門自跑：occlusion selftest OK、0 flags；p8 compare CLEAN 75=75、missing=[]、extra=0、keydiff=[150]；freeze diff added CJK 2,008、added Latin 106，與 KIT 相符；boxtitle 22 titles/247 body/0 DEFECT/0 OBSERVE/0 marginal；spill 36 boxes/151 candidates/0 SPILL；pdftotext print=web=45,114B 逐位元組一致；pdffonts 僅 Noto Serif/Sans CJK TC、無 SC（SVG TC 742 處、SC 0）。
- 全量對照核心 text.md 逐行 diff（1,375 行、247 行變更）：英語正文/盒標題/金句/TO-FILL 盒文/P8 閱讀（Tom/Maya）/範文凍結未動，無同串替換漏入；TO-FILL 7 行與核心逐字相同（T1×2、T2×2、T3/T4、T5、T6）；Boxing Day 英/澳/紐/加四國四運動、無美國 lead、2026 無 Ashes、Test 對手紐西蘭，講解未改口徑。
- 講解層繁中台灣用語（搜尋、串流、計畫、雪梨、荷巴特、節禮日、聖誕童話劇、足總盃），簡體探針零命中、無大陸用語；人稱「你」全版一致（您 0 處，含指令/框題/ABSTRACT/金句）；縮寫短註限定未丟，長註擴展均有核心正文依據（Q5 愛德蒙頓、Q22 英國無火車、Q29 聖誕早上兩集、Q31 銷售與串流計數、Q48/Q89 轉播禁令目的、Q83 車上路、Q93 截稿後新消息）。
- 150 題編號連續、登記表 150/150、A2 60/B1 68/B2 22 與 KIT 相符；答案逐題對核心 key 僅 Q150 譯標籤；Q132 已改「Tom 的班級在讀關於冬至的內容」。
- 日期星期 date -d（Europe/London）核：12/14 Mon、12/18 Fri、12/21 Mon、12/22 Tue、12/25 Fri、12/26 Sat、12/27 Sun、12/28 Mon、12/31 Thu、2027-01-03 Sun 全符。
- kinsoku：SVG 行首標點掃查僅 P1 TO-FILL 盒「】」孤行（與 core-en 凍結版逐字相同，非講解層，不算問題）；其餘標點 run 皆行中/行尾分段（P2 VOL.10 後「。」、P5 圖注「」。飛鏢賽在」右緣在欄內），前輪 4 處已消除；VOL.9/VOL.10 不斷行。
- 8 卡逐張目檢：徽章「英語正文　繁體中文講解 — 給繁體中文讀者的版本」、頁腳「The Lucerna　英語週報 VOL.9　正文英語　講解繁體中文」齊全，不壓圖、右緣不觸邊、無溢出重疊、CJK↔Latin 交界無墨迹重叠；圖注與圖相符、出處齊全（雪梨港/巨石陣/里阿爾托/溫布利/亞歷山德拉宮/詹森1772年繪）。
- P7 讀者來信披露完整：VOL.8 承諾、截稿無來信、編輯示範信非讀者來信（不署名不寫城市）、真實來信 VOL.10 起刊、最佳五句短評/最佳作文 VOL.10 刊出、下期新主題（跨年夜/飛鏢決賽/節禮日結果/來信）。
- text.md 首行標題含刊名/VOL.9/主題，header/框題/練習標籤（選項/級別/填空/改寫/詞語配對）皆繁中非英文 stub；ABSTRACT 單行繁中、無 ASCII 雙引號、主題/150題/A2–B2 相符。

修上述 1 項後須整輪重校；本輪不認證 FINAL。未改任何其他文件，未 insert/commit/push。
