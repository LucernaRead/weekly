# proofread-round2-independent — 2026-w52-en-zh-tw

NOT FINAL — 5 項（4 處 CJK 行首標點 + 1 處講解加字）。其餘全量零發現。

## 問題清單（位置 / 原文 / 應為 / 證據）

1. P2 B WILL 說明末行（svg/p2-life.svg x=88.0 y=2537.3）：「用 will + 動詞改寫（承諾，以及將會發生的事」下一行只有「）。」——右括號與句號孤懸行首，kinsoku 違規；應把「事）。」同行收尾（縮短說明或調行寬）。
2. P3 譯註框第3行（svg/p3-culture.svg x=556.5 y=1752.4）：行首「；a pantomime = 聖誕節的搞笑家庭劇。」——全形分號在行首；應讓「；」隨前行「…被播放一次」收尾。
3. P3 里阿爾托劇院圖注第3行（svg/p3-culture.svg x=1439.5 y=745.3）：整行只有「。」——句號孤行；應縮圖注一字或調寬使「熱鬧起來了。」同行。
4. P7 詹森圖注第2行（svg/p7-lang.svg x=1439.5 y=539.65）：行首「。詹森編了第一部偉大的英語詞典——這一版正好」——句號在行首；應讓「所繪。」同行收尾。
5. Q132 答案註（text.md 第1073、1339行，P8 印刷註同）：「Tom 的班級在讀冬至的故事」——核心註 "Tom's class is reading about the solstice"，P8 正文 Tom 班級讀的是冬至日照、第二個故事講節禮日；「冬至的故事」是核心外加字。應改「Tom 的班級在讀關於冬至的內容」（長度仍 >12，P8 note-set 不受影響）。

## 已核零發現

- 四 SHA/位元組與派單、KIT 逐一相符：text 55,300 ffe071c3…、print 1,918,503 ee751543…、web q80 744,393 154190ed…、ABSTRACT 399 32f3df96…。
- 機械門自跑：occlusion selftest OK、0 flags；p8 compare CLEAN 75=75、missing=[]、extra=0、keydiff=[150]；freeze diff added CJK 2,018、added Latin 109，與 KIT 相符；boxtitle 22 titles/247 body/0 DEFECT；pdftotext print=web=45,141 B 逐位元組一致；pdffonts 僅 Noto Serif/Sans CJK TC、無 SC（SVG TC 741 處、SC 0）。
- 全量對照核心 text.md 逐行 diff（1,375 行）：英語正文/盒標題/金句/TO-FILL 盒文凍結未動；講解層繁中台灣用語（搜尋、串流、計畫、雪梨、荷巴特、節禮日、足總盃），無簡體字、無大陸用語命中；人稱（你）一致；縮寫短註（fixture c 等）為語言中立保留，長註限定未丟（Q22 英國無火車、Q29 聖誕早上、Q48/Q89 轉播禁令目的皆有核心正文依據）。
- 150 題編號連續、答案逐題對核心 key 僅 Q150 譯標籤；TO-FILL 7 標記與 KIT 清單一致；Boxing Day 英/澳/新/加四國四運動、無美國 lead、2026 無 Ashes、Test 對手紐西蘭，講解未改口徑。
- 日期星期 date -d（Europe/London）核：12/14 Mon、12/18 Fri、12/21 Mon、12/22 Tue、12/25 Fri、12/26 Sat、12/27 Sun、12/28 Mon、12/31 Thu、2027-01-03 Sun 全符。
- 8 卡逐版看圖：徽章「英語正文　繁體中文講解 — 給繁體中文讀者的版本」、頁腳 VOL.9 齊全，不壓圖框、右緣不觸邊、無溢出重疊；P7 讀者來信披露（VOL.8 承諾、無來信、編輯示範信非讀者來信、VOL.10 起刊）完整且 VOL.10 不斷行；text 首行標題與 ABSTRACT 主題/150 題/A2–B2 相符，ABSTRACT 單行無 ASCII 雙引號。

修上述 5 項後須整輪重校；本輪不認證 FINAL。未改任何其他文件，未 insert/commit/push。
