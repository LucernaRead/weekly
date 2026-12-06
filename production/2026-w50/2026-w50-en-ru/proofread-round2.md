# W50 en-ru 第 2 輪獨立校對報告（proofread-round2）

**結論：定稿。**

- 硬缺陷：**0**
- 次要問題：**0**
- fix1 的 9 處改動全部獨立復核通過；150 題全部重推無誤；全部日期星期核實無誤；事實於 2026-12-01 以公開來源新鮮核實無誤；8 頁逐版目視無溢出/遮擋；機械門禁全部通過。
- 已知非缺陷（不阻塞）：core-en 繼承的 P1 spill 1（`Palace. (p. 5)` +10.4px，屬填數輪項）；TO-FILL T1–T4 4/4 在位、已標記，為壓前填數項，不是缺陷。

---

## 1. 校對對象（fix1 成品，SHA 已核）

| 文件 | SHA-256 | 大小 |
|---|---|---|
| print PDF | `6c6ff18c9b44fa7184e1e0ec9103537f7b945d6797cc1ede94d999d08cc1b536` | 17,131,182 B，8 頁 |
| web PDF | `76ef9e80300e3752209ae4c18919c0048f1c2e3dba0d8c1bfefa81198d2534bd` | 1,836,935 B |
| `.text.md` | `4ef001e6073518ff8416f23a09c88382a0306d1379f0b1fe0ff330c110acef55` | 59,403 B，1,333 行 |

- 校對日期：2026-12-01。SOP 本地版 commit 1462daca（git fetch 失敗、隧道斷，以本地 SOP 為準）。
- print/web 文字層逐字節相同（`pdftotext -layout` 各 106,656 B，`cmp` 相等；原始文字層各 52,030 B）。web PDF 字節 SHA 跨次運行不穩定為已知字體子集流差異，不以 SHA 判內容變化。
- 本輪未修改任何版文件，未 commit/push，未跑 `lint --write`、`insert.py`，未取渲染鎖，未 import 任何 `content*.py`。

## 2. fix1 九處改動點名復核（全部通過）

| # | round-1 缺陷 | fix1 改動 | 本輪獨立復核結果 |
|---|---|---|---|
| 1 | P1 頂欄 `английскомWEEK` 連字 | 頂欄重排，WEEK 分離 | 通過。獨立像素實測：接縫間隙 **127 px**（fix1 報 126 px；tagline 止於 x=1262，`WEEK` 起於 x=1390）。P1 頂欄裁圖目視確認分開。 |
| 2 | P1 副 kicker `АНГЛИЙСКИЙТЕКСТ` 連字 | 以 U+3000 替代 ASCII 空格 | 通過，做法可接受。獨立像素實測：`АНГЛИЙСКИЙ`→`ТЕКСТ` 間隙 **17 px**，同行其餘 U+3000 間隙 19 px，字母間隙僅 3–6 px（fix1 報 16 vs 19）。round-1「U+3000 約 0 寬」的說法被像素證據推翻——U+3000 在此字體/字號下渲染為完整詞間距，與行內其他分隔符一致，目視為正常空格。 |
| 3 | P8 Q38 `Диаграмма b` | → `Чарт b` | 通過。`.text.md` L1109、print P8 均為 `Чарт b`；全版無 `Диаграмма` 殘留。 |
| 4 | P8 Q148 `stamps = письма` | → `stamps = марки` | 通過。`.text.md` L1329、print P8 均為 `stamps = марки`。print 內僅有的 `письма` 命中均為合法（Readers' Corner「настоящие письма」×2、「см. блок письма」引用）。 |
| 5 | 附錄 Q31 `Мойин выиграла` | → `Мойин выиграл` | 通過。`.text.md` L1095 為 `Мойин выиграл`。事實亦新鮮確認：Bake Off 冠軍 Moyin Odeniran 為男性（22 歲，Loughton，series 17，決賽 2026-11-24 擊敗 Tom Whittaker 與 Mo Mahir），故陽性正確。 |
| 6 | P2 gloss `список времени поездов` | → `расписание поездов` | 通過。`.text.md` L213、print P2 均為 `расписание поездов`；全版無舊詞殘留。 |
| 7 | Q40/41/75/76/77 注記俄譯 | `Стрим`/`Шоустоппер`/`Требл`/`Чекаут`/`Глиттербол` | 通過。`Стрим a`、`Шоустоппер c`、`Требл b`、`Чекаут d`、`Глиттербол a` 全部在位。 |
| 8 | Q106 注記 | 改寫為 `не знаем, будет ли…` | 通過。`.text.md` L1245 在位。 |
| 9 | Q74 注記補字母 | `защищать c` | 通過。print P8 與 `.text.md` 均為 `защищать c`。 |

附註（僅日誌措辭，非版缺陷）：FIX1-LOG 對 `p8.py compare` 74→76 的解釋「Q74/Q77 現在印出注記」略不準確——Q74 在 round-1 時已印出注記（`74. c (защищать)`）；74→76 的實際變化是 Q41 與 Q77 新增印出注記。版面本身無誤。

## 3. 機械門禁（獨立重跑，全部通過）

驅動腳本：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-ru-round2/gates_round2.sh`
總日誌：`scratch-en-ru-round2/logs/gates-round2-driver.log`（2026-12-01 20:00:38 UTC 完成）

| 門禁 | 結果 |
|---|---|
| `freeze.py baseline` | **8/8 SVG 字節相同**；已發 core SVG 未動 |
| `freeze.py diff` core-en → en-ru | p1 +130/−19，p2 +157/−28，p3 +110/−23，p4 +111/−24，p5 +102/−24，p6 +108/−23，p7 +284/−46，p8 +375/−75；新增 CJK 9 個（全為 U+3000），新增 Latin 字串 155 個——全部為俄語解說層；無英文正文被刪改 |
| `tools/p8.py compare` | **EXTRA_ONLY**；core 有注記 74，版有注記 76，missing=[]，extra=[41, 77]，keydiff=[150]（Q150 為開放寫作題，key 指向讀者語，屬合法 keydiff） |
| `tools/p8.py extract` | 有注記集 **76/150** |
| `tools/occlusion_audit.py` | 自檢 OK（6 類植入缺陷全部觸發，乾淨對照靜默）；本版 **0 flags**，core 0，NEW vs core 0 |
| `tools/boxtitle_check.py` | 20 個標題，351 行正文，**0 DEFECT**，0 OBSERVE，0 邊緣（round-1 為 352 行；差 1 行 plausibly 為 P1 tagline 縮短，兩輪皆 0 缺陷） |
| `tools/spill_sweep.py` | 本版 **1 SPILL**：`Palace. (p. 5)` +10.4px（P1 box 底 2290.0，文字 y=2300.4），181 OBSERVE；core-en **完全相同的 1 SPILL**，同文同位同值——core 繼承，已知非缺陷 |

## 4. 150 題逐題重推（全部正確）

- 150/150 答案由題目重新推導，全部與 key 一致，包括 5 組 matching（P2 24–27 c/a/b/d；P3 38–41 b/d/a/c；P4 56–59 b/d/c/a；P5 74–77 c/b/d/a；P8 141–144 c/d/b/a）、cloze 112–119、對話 145–149、MCQ 分佈。
- Q145 `Christmas`（"Will it arrive by Christmas?" — "Yes, by Monday"）對話連貫。
- Q150 為開放寫作題，key 指向讀者語，合法。
- 附錄編號恰為 1–150（早先 158 匹配數為 cloze 選項行 112–119 亦命中正則所致，非多題）。
- 印出答案（以 SVG 為準的 `p8.py extract`）與 registry 150/150 一致；附錄 key 與 registry 150/150 一致。先前以 `pdftotext -layout` 粗 grep 得出的「12 個附錄 key 未見於 print 文字層」為版式欄位交錯假象，非真實缺失。

## 5. 日期星期全核（`date -d`，TZ=Europe/London，2026-12-01）

全部與版面主張一致：Dec 7 Mon、Dec 13 Sun、Dec 12 Sat、Dec 6 Sun、Nov 27 Fri、Nov 24 Tue、Nov 28 Sat、Nov 30 Mon、Nov 21 Sat、Nov 23 Mon、Nov 29 Sun、Nov 25 Wed、Nov 6 Fri、Dec 18 Fri、Dec 21 Mon、Dec 23 Wed、Dec 25 Fri、Dec 24 Thu、Dec 28 Mon、Jan 4 2027 Mon、Jan 5 Tue、Jan 6 Wed、Jan 1 2027 Fri、Jan 3 2027 Sun、Dec 14 Mon、Dec 11 Fri、Dec 19 Sat、Dec 1 Tue、Dec 20 Sun、Dec 26 Sat。

## 6. 算術重算（全部正確）

- P6 練習賬單：80+63=143，×12=1,716，26% ≈ £37 → £180。
- P2：700,000/7=100,000/天。
- P3：6.0/3.6=1.667 → 67%。
- P6：£443/£1,723=25.7% ≈ 26%。
- P8 範文 97 詞（目標 80–100）。

## 7. 事實新鮮核實（2026-12-01，公開來源；round-1 於 2026-11-28–12-01 核過約 30 項，本輪對承重項全部重新核實）

- **SPOTY**：Sun Dec 13，17:45，BBC One + iPlayer，Salford；短名單 Mon Dec 7；9 人中 5 人由公眾投票；男子足球提名 Bellingham / Kane / Mbappé / Rodri / Yamal；投票於 Fri Nov 27 上午 9 點截止；Kane 贏得 2026 金球獎。
- **Bake Off**：Moyin Odeniran，22 歲，Loughton，series 17，決賽 Tue Nov 24，擊敗 Tom Whittaker 與 Mo Mahir；柑橘蛋糕 / 各九個 crème brûlée 甜甜圈 / 英國風光 showstopper；King's 政治經濟學，一等學位；男性（佐證 fix1 第 5 項）。
- **2035 女足世界盃**：Mon Nov 23 確認，FIFA 特別大會，唯一「All Together」申辦一致通過，4.3/5，48 隊，16 城 19–22 座球場，英國自 1966 年以來首屆世界盃；2031 為美國/墨西哥/哥斯大黎加/牙買加。
- **Ofgem 價格上限**：Wed Nov 25 公布，+26%，£1,723→£2,166（+£443），2027-01-01–03-31，2023 年春以來最高；£100 補貼約 2,000 萬戶（英格蘭 A–D 級），總成本 £2.6bn；Nesta 確認 A–D 級冬季賬單中位漲幅 £274。**round-1 的 £2.6bn 與 £274 兩項 caveat 本輪已閉合。**
- **Poundland**：Wed Nov 25，AlixPartners，約 600 店，10,500–11,000 崗位有風險；版面寫「more than 10,000」為保守正確；門店照常營業。
- **Zootropolis 2**：英國首週末 £6m（618 個放映點），較 2016 年 £3.6m 高 67%；Gary De'Snake 由 Ke Huy Quan 配音；全球 3 天 $497.2m / 5 天 $556m，史上最大動畫開畫。
- **Wicked: For Good**：第二週末 £7.7m（Nov 28–30），累計 £32.1m，11 月 21 日上映。
- **Royal Mail**：2nd Class Fri Dec 18，Tracked 48 Sat Dec 19，1st Class / Tracked 24 Mon Dec 21，Special Delivery Wed Dec 23。
- **Strictly**：半決賽 Sat Dec 12（S24E23），主持 Emma Willis / Josh Widdicombe / Johannes Radebe，兩支新舞/雙人舞，結果 Sun Dec 13；Musicals Week Dec 5；半決賽名單 Sun Dec 6 公布；Blackpool Sat Nov 21；決賽 Sat Dec 19。Blackpool 榜首：Cach Mercer & Maddie Ingoldsby Jive《Mambo No. 5》39/40，與 Tabby Stoecker Charleston、John Nellis 維也納華爾茲並列 39 分。
- **I'm a Celebrity**：series 26 自 Mon Nov 16 21:00 ITV1，11 名營員 + Leigh Francis 第 4 集遲到加入，AJ Odudu 回歸，首次淘汰 Mon Nov 30（Leomie Anderson），決賽列於 Mon Dec 7 21:00 但 ITV 未確認。
- **Nations 決賽週末六場比分全部確認**：法國 40–34 南非（Sun Nov 29，Twickenham，Attissogbe 第 85 分鐘 try，源自無爭議 scrum，上半場 20–3，雙方各 4 個 try，法國升世界第一）；意大利 23–21 斐濟；愛爾蘭 38–14 澳大利亞；威爾士 40–10 日本；英格蘭 8–26 新西蘭；阿根廷 34–26 蘇格蘭。
- **鐵路**：DfT 於 Nov 30 公布，新時刻表 Sun Dec 13，每週 700,000+ 額外座位、2,000+ 班次；Southeastern 每週 1,100；Northern 約 70 班（多為週日）+16,000 座（曼徹斯特–利物浦–謝菲爾德）；Chiltern 每週約 60,000 座、倫敦–西米德蘭茲每小時兩班；時刻表每年 5 月/12 月各改一次。
- **課程改革**：Mon Nov 30 公布，教育部長 Lucy Powell，十多年來首次大修；小學每日愉悅閱讀 / 中學定期閱讀；法定 Year 8 閱讀測試；2035 年前閱讀弱勢差距減半，≥80%（2026 年為 75%）；£650,000 全國閱讀年 → 永久全國閱讀運動；閱讀愉悅度 2026 年五年來首次上升；小學起必修公民課；小學末 oracy 評估；僅英格蘭。
- **聖誕 No. 1**：第 75 屆，榜單週 Fri Dec 18–Thu Dec 24 23:59，聖誕日 Fri Dec 25 於 BBC Radio 1 Official Chart 13:00–15:00 揭曉（2020 年以來首次聖誕日揭曉）；Rodrigo《take me home (4 christmas)》首登 No. 8，第 13 支英國 Top 10；Elton John & CMAT《Step Into Christmas》；Sam Fender 翻唱為 John Lewis 廣告《Gloria and Pickles》配樂；James Blunt《Another Year》11 月 27 日發行；Jamie Miller 為競爭者；Hawkstone Farmers Choir 贏得 2026 Britain's Got Talent（決賽 Sun May 31，首支獲勝合唱團）；Wham!《Last Christmas》2023、2024 年 No. 1，博彩熱門；Kylie《XMAS》贏得 2025 年，取代 Wham!。
- **飛鏢**：抽籤 Mon Nov 30，Littler 對 Kist，128 人，£5m 獎金池，冠軍 £1m，Dec 11–Jan 3，西廳 19 年後首次改用 Great Hall，每場 5,000 觀眾；Littler 2026 決賽 7–1 勝 van Veen，2025 年 7–3 勝 van Gerwen；三連冠將是 Phil Taylor 以來首人。
- **Matchweek 15 十場賽程與開球時間全部確認**：Sat Dec 12 Fulham–Brentford、Ipswich–Newcastle、Liverpool–Leeds 15:00、Man City–Chelsea 17:30；Sun Dec 13 Arsenal–Bournemouth、Brighton–Everton、Sunderland–Forest 14:00、Coventry–Villa 16:30、Palace–Man Utd 19:00；Mon Dec 14 Hull–Spurs 20:00。
- **Rodrigo 發行日期差異已解決**：Energy Radio 稱「11 月 5 日發行」；Official Charts 稱「released on 6 November 2026 via Interscope Records」，Universal Music Canada 發行日亦為 2026-11-06。Wikipedia 發行史解釋了差異：數字/流媒體於 11 月 5 日 17:00 PT 發行（= 英國時間 11 月 6 日 01:00），黑膠/卡帶為 11 月 6 日。版面 Q42 的「November 6」與 Official Charts 的英國日期一致，**不是缺陷**。
- **Josh Kerr**：英里世界紀錄 3:42.66，倫敦 Diamond League，Sat Jul 18 2026，破 El Guerrouj 1999 年 3:43.13 舊紀錄（已 ratified）。
- **McIlroy**：2026 Masters Apr 9–12，−12（276），領先 Scheffler 一桿，連續第二年綠夾克。
- **Amy Hunt**：Birmingham 2026 歐錦賽四金（100m、200m、4×100m、混合 4×100m），史上首位單屆歐錦賽四金運動員。
- **Matt Weston**：Milano-Cortina 2026 冬奧雙金（男子 skeleton + 與 Tabitha Stoecker 的混合團體），首位同屆冬奧雙金英國運動員。
- **學校聖誕假期**：英格蘭/威爾士多數學校 Fri Dec 18 放假、Mon Jan 4 2027 返校；蘇格蘭 Glasgow Tue Jan 5、Edinburgh Wed Jan 6 返校；北愛假期 Dec 21–Jan 1。
- **閱讀差距 81%/63%**：DfE KS2 2025/26 官方統計——2026 年非弱勢生 81%、弱勢生 63% 達閱讀預期標準，整體 75%，差距 18 個百分點。
- **職業 GCSE**：自 2029 年起，涵蓋機器人、AI、農業（DfE 指示性清單：工程與機器人、數字技術/數據與 AI、農業與土地產業等 11 類）。

## 8. `.text.md` 與 PDF 文字層逐行對照

- 僅有的 token-multiset 差異為導出元數據/版式件（文件頭、`## Page Pn` 標題、`EXERCISE:`/`MATCH:` 標籤 ×118/40、頁腳重複、print 逐題 `Заполните` 標籤 vs `.text.md` 逐節 `Дополните` 標題、gloss 的 `Прим. —` 前綴）。無正文/練習內容缺失。

## 9. 8 頁逐版目視

- P1–P8 全部乾淨，無溢出/重疊/頁腳侵入；頁腳 `Страница N из 8`；練習 1–150 編號正確；全部圖片在位，附 PD/CC0 圖說。
- P1 word-of-the-week 框放大後完整（`names are on it.` 於分隔線上方完全清晰）；IN BRIEF 的 `Palace. (p. 5)` 一行位於米色框邊緣下方，完全清晰（已知 spill）。
- P7 drills 詞庫跨欄換行（`whether / streams.` 落於下欄頂部）——清晰完整，core 版式，非缺陷。
- P8 答案區密集但完整；fix1 各項（Q38/Q74/Q77/Q148）在 print 中可見。

## 10. 交叉引用與編號

- P1 IN THIS ISSUE 標題/級別/頁碼與實際頁面一致；IN BRIEF (p. 4)/(p. 4)/(p. 5) 正確；「Page 5 has the darts, page 1 has the votes」正確。
- P7 NEXT WEEK VOL.8 日期一致（Strictly 決賽 Sat Dec 19，計票週 Fri Dec 18 開始，學校 Fri Dec 18 放假）。
- P7 全部 8 條 Golden Sentences 與正文逐字核對，頁碼歸屬正確。
- Readers' Corner 承諾鏈：VOL.6 承諾自 VOL.7 起刊登真實來信；本期如實說明至截稿無來信，承諾延至 VOL.8——陳述準確（round-1 已自 W49 核實承諾源頭）。
- ABSTRACT.txt：498 B，單行，無 ASCII 雙引號，俄語；內容準確（SPOTY、Strictly 半決賽、聖誕 No. 1、法國對南非 40:34、冬季賬單、150 練習、A2–B2、俄語解說、第 8 頁答案）。
- VOL.7 編號全版一致（刊頭 VOL.7、副 kicker VOL.7、VOL.8 為下期）。

## 11. 已知非缺陷 / 壓前項（不阻塞定稿）

- **core 繼承 spill**：P1 `Palace. (p. 5)` +10.4px（core-en 同值），屬填數輪項。
- **TO-FILL T1–T4 4/4 在位已標記**：SPOTY 短名單/冠軍、Strictly 半決賽名單、叢林決賽日期/冠軍、Matchweek 15 賽果——均為壓前填數項，不得臆造。

## 12. 日誌與工作目錄

- 門禁日誌：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-ru-round2/logs/`（`gates-round2-driver.log`、`freeze-baseline-round2.log`、`freeze-diff-round2.log`、`p8-compare-round2.log`、`p8-extract-round2.log`、`occlusion-round2.log`、`boxtitle-round2.log`、`spill-round2.log`、`spill-core-round2.log`、`p1-measure-round2.log`）
- P1 像素測量腳本：`scratch-en-ru-round2/measure_p1_round2.py`；裁圖：`scratch-en-ru-round2/p1-top-crop.png`、`p1-wordbox-zoom.png`、`p1-inbrief-zoom.png`
- 門禁驅動：`scratch-en-ru-round2/gates_round2.sh`

---
*校對員：第 2 輪獨立校對，2026-12-01。定稿與否由 parent 核驗後記賬。*
