結論：定稿 (FINAL)

# W50 zh-tw-nl ROUND 4 校對報告（VOL.7，2026-12-07–2026-12-13）

校對員：ROUND 4 校對（與同步員不同人）。本輪為 POST-SYNC #2 確認輪：Round 3 已對同步前（core build 11）成品定稿（FINAL，零問題）；本版已同步至 core-zh-tw build 12 並重渲。本輪獨立驗證同步 #2 結果與 fix1 存活，並以新來源重驗全部 12/6 填入事實。

## 範圍聲明（Scope）

- 本輪範圍：(1) build-12 填充內容就位且與 core 一致（P2 氣象 12/7–12/13；P4 TPBL 12/6 兩場 + 壁球決賽冠軍；P5 現場報導 + AAA Day 2；P1/P5/P6/P7/P8 門票「還在賣」修正與 Q8/Q114 題幹修正）；(2) fix1 六項復原內容存活；(3) Round 3 已確認項目未變；(4)《雙囍》3 項與現行 core 一致。
- 問題數：**0**（阻塞問題）。非阻塞觀察 1 項（見末節，與 Round 3 觀察 #2 同類）。以下為驗證記錄。

## 產品 SHA（自測，與任務基線全數一致）

| 產品 | 大小 | SHA-256 |
|---|---|---|
| 印刷版 `Lucerna-VOL7-zh-tw-nl.pdf` | 9,057,658 B | `51b3660fdcfba44259c9ea5e16b62760e288a5b71c91892edd57b8bc317819b4` |
| 網頁版 `Lucerna-VOL7-zh-tw-nl-web.pdf` | 1,761,088 B | `bef691302ce7a53a46f15a41076ffea7eb3cdfda2389cb04c9c85df10ceaecd5` |
| 文字版 `2026-w50-zh-tw-nl.text.md` | 55,620 B | `bf1df039454259f2546b06c48bf6bd10c545e628cad80c07bd7548cfd8522ccf` |

Core build 12 自測一致：印刷版 9,685,731 B `dcf10a2112735762ce6c47563374e62b4342e3e26fa63ccff41c15d8bd932c5b`。SVG SHA 與 Round 3 相比：p3 逐字節相同（`95e93a41…`）；p1/p2/p4/p5/p6/p7/p8 變動——文字層比對證實變動僅為本次同步內容（門票修正、12/6 填入、Q114 題幹修正），其餘文字與 Round 3 相同。

## 門禁結果（全部由我以 tools/venv/bin/python 重新跑過，唯讀，未重建）

- `checks.py`：PASS（rc=0）；P4/P6 圖表圓點精確。
- `run.py`：TOTAL 150。
- `tools/p8.py extract --total 150`：150/150，題號 1–150 連續；與 Round 3 抽取檔 keys **逐字節相等**。
- `tools/p8.py compare` vs core：CLEAN，missing=[]、extra_count=0、keydiff=[]。
- `tools/freeze.py diff --strict-cjk`：rc=1，**裁定 PASS**——新增 CJK 共 28 字 = 家具字 23 字 `荷蘭語講解`（P1–P6/P8 各 3、P7 2）+ 人名字 5 字｛劉，若，英，阿，信｝各 1，5 字皆已見於 core SVG（實測次數：劉 13、若 13、英 13、阿 40、信 21）。Round 3 的王/海/神 3 字本輪不再新增——core build 12 的 P4 賽果框已含「國王/海神」中文正文。新增拉丁字 603 字為荷蘭語講解層，與 Round 3 相同。
- `tools/occlusion_audit.py`：rc=0，0 旗標；自檢 6 類植入缺陷全部觸發。
- `tools/boxtitle_check.py`：rc=0，48 標題 / 824 正文行（Round 3 為 794，+30 行為填入內容）/ 0 DEFECT / 0 OBSERVE。
- `tools/spill_sweep.py`：rc=0，0 SPILL / 169 OBSERVE。與 Round 3 日誌逐條比對：變動皆為填入導致的重排（P2 氣象框 h 492→532、P4 賽果框 h 896→958、P5 框位移）與門票文案修正；其餘皆為已知模式（標籤/標題刻意置於裝飾框相對位置）。P4 HBL BELOW +38px 仍為假陽性（HBL 備註刻意置於「你呢？」框下方）。
- 印刷版 vs 網頁版文字層（PyMuPDF，兩種提取法）：8 頁全同，兩法皆同；總字元各 32,762。逐頁 get_text：P1 2448、P2 3624、P3 3034、P4 2875、P5 3834、P6 2335、P7 3577、P8 11035。最小字號（印刷版與網頁版相同）：P1 12.0、P2–P5/P7 11.62、P6 12.75、P8 9.75。pdftotext：印刷版 50,982 B、網頁版 50,983 B（差 1 字節，與 Round 2/3 相同模式）。

## 同步驗證——build-12 填充內容逐字與 core 一致

框體幾何（版面 vs core）：P2 氣象框 h=532（core 480），底 1962；P4 賽果框 h=958（core 932），底 2156；P5 現場框 h=731（core 705），底 2572.6（頁尾閾值 y>2580，餘 7.4px）。框內 CJK 比對（`box_text_compare.py`，y 範圍按本輪幾何更新）：表面差異皆為提取假象——P2 版面少 `本週天氣`（框標題已譯為荷蘭語 `Weer`）；P4 版面少 `本週賽果`（標題譯為 `Uitslagen`）；P5 版面少 `現場與得獎`（標題譯為 `Live en prijzen`）且多 `劉若英阿信`（荷蘭語註解內保留中文人名，既定慣例）；正文 CJK 相同。最後基線餘量與 core 相同：P2 38.8px、P4 44.6px、P5 41.6px。

填充內容（版面 = core，經欄位轉儲核對）：
- P2 氣象：`12月7日、8日還是暖熱，台北白天30°C左右；12月8日鋒面接近，12月9日鋒面通過，東北季風增強，北部轉涼。12月10日到12日台北白天21到23°C，早晚19到20°C，北部、東半部有短暫雨。13日季風減弱、氣溫回升，台北19到25°C，多雲短暫雨。`（早晚 19–20°C，非 17°C。）
- P4 賽果：12/2 國王 104–99 戰神；12/4 國王 98–79 特攻；12/5 海神 143–102 雲豹（半場 84，聯盟紀錄）；12/5 攻城獅 OT 96–92 戰神（例行賽第 100 勝）；**12/6 海神 109–107 夢想家，蘇文儒 0.2 秒準絕殺，海神 4 連勝；12/6 攻城獅 87–78 特攻，陳力生 20 分，攻城獅主場二連勝**；女單冠軍 艾舒比妮 3–2 勝艾哈瑪美；男單冠軍 阿薩爾 3–0 勝柯爾。開季排名標明「到 11 月 28 日」：海神 4 勝 2 敗第 1、國王 3 勝 2 敗第 2。
- P5 現場：劉若英 3 小時/27 首、4 年 53 城 112 場；JANNABI 亞巡最終站唱《淚橋》；Stray Kids 香港 30 首、兩次安可、8 人全員；RubberBand 3 小時/29 首、兩次安可、6 號唱《夢之延續》；AAA 第一天：ATEEZ、RIIZE、ITZY，影帝金宣虎、影后高允真，告五人得獎，高允真一人三獎；**第二天：TXT、CORTIS、NMIXX；第二天演員大賞：朴志訓、邊佑錫、金裕貞；阿信 33 首歌，安可兩次。**荷蘭語註解：`5 dec.: 劉若英 27 nummers; JANNABI; Stray Kids 30; RubberBand 29. AAA: ATEEZ, RIIZE, ITZY, TXT, CORTIS, NMIXX. 阿信: 33.`
- 門票修正（全版一致）：`門票還在賣` 3×（P1 標題/正文/檔案框、P5 檔案框及荷蘭語註解 `er zijn nog kaartjes te koop`）；`門票賣完了` 0×。P1 快問 Q8 與 P8 Q114 題幹同步由 Stray Kids 改為 AAA（見下節）。
- text.md 與 SVG 內 TO-FILL/待補計數：0（唯一命中為 `content12.py:7` 的原始碼註解，非渲染內容）。

## Fix1 存活——從頭驗證

- `verify_blocks.py`：rc=0。6 項復原中文 core 區塊在 core 與版面 SVG 內皆以原始子串與純 CJK 子串存在：P2 L1 `天氣變冷了…`、P3 L1 `你最想去哪一個聖誕小鎮…`、P4 L1 `本週四場比賽…`、P4 HBL 提醒、P5 L1 `12月12日兩場大秀…`、P7 lt2 長篇延期披露 + lt3 短句 `編輯範例，不是真實來信。承諾順延至VOL.8。`
- HBL 標點：逗號版 `也在新竹，本週` 在合併 text.md 內 1×（SVG 元素文字 y=2514 `竹，本週還沒開打，下週見。`；較 Round 3 的 y=2452 下移 +62，因賽果框長大——布局位移，非凍結問題）；句號版 `也在新竹。本週` 全處 0×。
- P7 框高 +30 修正存活：P7 lt2/lt3 y 座標與 Round 3 相同（1566.41 / 1749.06）。
- `cjk_pure_diff.py`：P4 L1 區段 1 個重疊操作 = 已知對齊假象（core 的中文回音行在版面正確為荷蘭語）；P4 HBL 區段 0 操作；P7 lt2/lt3 區段 0 操作。

## 時態一致性通讀（M1 課題，本輪新增檢查）

- text.md 全文檢索 `今晚/待續/即將/將在/將於/預計`：0 命中。無任何「已印賽果後仍稱即將開打」的表述。
- 12/6 結果全部過去式；12/12–13 賽程/演唱會/市集全部未來式；開季排名標明「到 11 月 28 日」，與 12/6 賽果無衝突；P5 主文「12月5日…四場大秀」以「現場情況請見右邊的現場框」指向已印結果；阿信 12/6 演唱會時間/票價為事實陳述，結果（33 首、兩次安可）在現場框內。
- P7 荷蘭語註解本輪修正：Round 3 誤寫 `kaartjes voor Stray Kids in Taipei zijn uitverkocht`，現為 `100.000 kaartjes voor twee dagen AAA zijn uitverkocht`——售罄主體正確歸於 AAA。

## 習題 150 題重驗（全量 keys 與 Round 3 FINAL 逐字節相等；改動相關題逐題重解）

重點重解（題幹→重算→key）：Q13 B（12/2 起白天高溫 30°C，荷蘭語註解 `met maxima tot 30 °C`）；Q23 B（白天 31°C、早晚 17°C 取自主文「12月6日這一週，西半部白天高溫 27 到 31°C，早晚 17 到 21°C」，31−17=14；與氣象框 12/10–12 日的 19–20°C 為不同日期區間，無矛盾）；Q24 A（9:10→9:00，10 分鐘）；Q47 C（12/12 14:30 特攻–雲豹）、Q48 A（2 場）、Q49 C（海神 #1，11/28 快照）、Q50 B（4 勝 2 敗，11/28 快照）、Q51 C（壁球 12/6 收尾）、Q52 A（西貢）、Q53 特攻、Q54 國王、Q55 戰神、Q56 1、Q57 6、Q58 西貢、Q59 C（時間軸 12/12 兩場）、Q60 B（12/11→12/13 中間 2 天）；Q65 A（12/12）、Q66 B（18:00）、Q67 C（台北小巨蛋，劉若英）、Q68 B（JANNABI 最低 1,980）、Q69 A（高雄國家體育場）、Q70 C（阿信最高 4,500）、Q75 10（AAA 兩天 10 萬張售罄）、Q76 246；Q113 A 錯（12/12 由 GENBLUE 開場）、**Q114 B 對（題幹本輪由「Stray Kids 台北演唱會門票已經賣完了」改為「AAA 兩天的門票已經賣完了」；AAA 兩天 10 萬張售罄為真，key 不變）**、Q115 B 錯（週日到 21:00 為誤，實為 20:00）、Q116 A 對（大雪第 21 個）、Q117 A 錯（12/12 只有一場為誤，實為兩場）、Q118 B 對（阿凡達典藏版 12/8）；Q119 A（《雙囍》3 項）、Q120 A（菊展 17 天）、Q121 B（22 米）、Q122 C（9 點）、Q123 C（十萬張）、Q124 A（晚上 8 點）、Q125 C（特攻對雲豹）、Q126 C（6 天）、Q127 C（6,880；VIP 7,880 為套票，非最高票價）、Q128 B（玖壹壹）；Q29 A（《雙囍》3 項）、Q38 3、Q8 賣完（AAA 門票）。其餘題目所在頁（P3/P6/P7/P8 除上述外）與 Round 3 FINAL 相同，keys 逐字節相等，不再逐題重列。

## 事實核查（新來源，2026-12-07 檢索，非沿用既往報告）

- **Stray Kids 門票還在賣（獨立新讀數）**：Encore Taiwan 演唱會指南，引 tixCraft 官方頁 2026 年 12 月 5 日 22:37（台灣時間）讀數——「tixCraft showed tickets still on sale」；總售票狀態 `On sale`；12 月 12 日 18:00 台北大巨蛋；NT$2,880–6,880、VIP NT$7,880。與報紙「門票還在賣」一致。同步員的 tixCraft 直取回 HTTP 401，本輪以此獨立新讀數補驗。
- TPBL 12/6：海神 109–107 夢想家、蘇文儒 0.2 秒準絕殺、4 連勝 ✓（TSNA 12/6 17:36、d6star、Stadiro）；攻城獅 87–78 特攻、陳力生 20 分、主場二連勝 ✓（d6star 標題、Stadiro）。
- 壁球香港公開賽決賽：女單 ElSherbini 3–2 El Hammamy（3-11、8-11、11-6、11-4、11-6，78 分鐘）；男單 Asal 3–0 Coll（11-9、11-6、11-5，60 分鐘）✓（香港公開賽官網、PSA Squash Tour）。**柯爾非高爾**：`柯爾` 1×、`高爾` 0×。
- AAA 2026 Day 2（12/6，高雄國家體育場）：演員大賞 朴志訓（年度演員）、金裕貞（年度最佳女主角）、邊佑錫（年度最佳男主角）；音樂大賞 TXT（年度歌手）、CORTIS（年度音樂先鋒 + 年度歌曲《Red Red》）、NMIXX（年度表演）✓（MyDramaList、StarNews）。
- 阿信 12/6 台北小巨蛋：KKBOX 官方歌單標明「33 首歌曲」；PTT 現場歌單：一安（29–31 首）+ 二安（32–33 首）= 兩次安可 ✓。
- 《雙囍》：正文「《雙囍》得了 3 項，與《功夫》並列本屆最多」；荷蘭語註解 `《雙囍》 won 3 prijzen, evenveel als 《功夫》` ✓。

## 目視檢查（改動卡片全解析度：p1/p2/p4/p5）

`cards/p1-front.png`、`p2-life.png`、`p4-sport.png`、`p5-youth.png` 逐頁目檢：無溢出、無重疊、無頁尾侵入。重點：P1「門票還在賣」標題與檔案框、P2 氣象框（底 1962，餘量 38.8px）、P4 賽果框 +「你呢？」框 + HBL 備註（底 2156/2424）、P5 現場框（底 2572.6，餘量 41.6px）。P3/P6/P7/P8 與 Round 3 已驗成品文字相同（僅門票/Q114 修正處除外，已在上節核對）。

## 非阻塞觀察（非問題，與 Round 3 接受的模式相同）

1. P2 氣象荷蘭語註解寫 `tot 32 °C`（12 月 7–8 日台北白天高溫），中文框為「30°C 左右」——荷蘭語忠實譯自 core 英文註解 `up to 32°C`（Round 3 已驗：weather.com 台北 12/7 高溫即 32°C，屬預報發布時點/來源漂移）；Round 3 版為 `boven 30 °C`，build 12 改為具體數字 32，超出「30°C 左右」的通常範圍。摘要層級的不精確，列為觀察，不阻塞。
2. P5 荷蘭語註解以 "dollar" 譯 元（如 "2.880 tot 6.880 dollar"、Q68 "1.980 dollar"）——全版一致（Round 3 同）。
3. P5 現場荷蘭語註解略去影帝/影后姓名細節與 3 小時時長——摘要模式（Round 3 同）。

## 門禁日誌位置

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-zh-tw-nl-round4-dec06/`：checks.log、run.log、p8-extract.json/log、p8-compare.log、freeze-diff.json/log、occlusion.log、boxtitle.log、spill.log、print-web-text.log、pdf_text_check.py、verify-blocks.log、cjk-pure-diff.log、box_compare.py、box-compare.log、box_text_compare.py、box-text-compare.log、col_dump.py、col_dump_core.py、col-p*.txt、core-col-p2/p4/p5.txt、col-dump.log、col-dump-core.log。
