結論：定稿 (FINAL)

# W50 zh-tw-pt 獨立全量校對報告 — round 3（post-sync #2 確認輪）

- **版次：** 2026-w50-zh-tw-pt（繁體中文正文 × 葡萄牙語講解，VOL.7）
- **產品：** core build-12 sync #2，2026-12-07 06:05–06:06 UTC 渲染
- **校對員：** 獨立校對（round 3；與 syncer 不同人；round 2 為 build-11 sync 定稿，見 `proofread-round2.md`）
- **校對日期：** 2026-12-07（UTC）
- **標準：** SOP §8 獨立全量校對 + 本輪 sync #2 驗證。只做校對：未改產品、未渲染、未 commit、未 push、未跑 `lint --write`、未碰渲染鎖與推循環。
- **工作日誌 / 腳本：** `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-zh-tw-pt-round3-dec06/`（`run_gates_r3.py`、`reg_vs_p8_r3.py`、`gates-round3.log` / `gates-round3.json`、`run-py-r3.log`、`reg-vs-p8-r3.json`、`freeze-diff-pt-r3.json`、`p8-extract-pt-r3.json`、`p8-compare-pt-r3.json`、`occlusion-pt-r3.json`、`print-layout.txt` / `web-layout.txt`、`textmd-repro.md`）
- **範圍（本輪）：** 驗證 build-12 sync #2——三處填空（P2 天氣精修、P4 12月6日賽果 + 壁球冠軍、P5 AAA Day 2 + 阿信）與票務更正（門票還在賣）及 Q8/Q106/Q114 由 Stray Kids 改指 AAA；round-2 已確認項以全量重讀 + 門禁重跑復核，不復用舊輪結論。

## §1 產品與 SHA-256（校對首尾兩次實測一致）

| 產品 | 字節 | SHA-256 |
|---|---|---|
| print `Lucerna-VOL7-zh-tw-pt.pdf` | 9,039,824 | `e567cda8faa33e06f1a33290867bdf2b0271be873bb57cd2b11ced980a669521` |
| web `Lucerna-VOL7-zh-tw-pt-web.pdf` | 1,737,923 | `29bc813fcf3bf43de10934898fe2f46ddfbf57711abc89ae9e4706592376866f` |
| text `2026-w50-zh-tw-pt.text.md` | 55,813 | `cd13682887f367732b0335a7ada137851a7e34e051ee3b711238429e4ef4ed8d` |

三者與任務給定值逐字一致；校對開始與結束時各實測一次，完全相同，產品在校對前後未變。同步源 core build 12 亦實測確認：print 9,685,731 B `dcf10a21…932c5b`、web 2,034,907 B `144bd1a2…87e494`，與 KIT 一致。8 張 SVG 與 KIT build-12 列表逐項相同（見 §7 觀察 1 的標籤注記）。

## §2 門禁獨立重跑（31 項，全綠）

腳本 `run_gates_r3.py`（日誌 `gates-round3.log` / `gates-round3.json`）。以下逐項為獨立重跑實測：

- **checks.py：PASS。run.py：TOTAL 150**（scratch build-copy 實跑，rc=0；A2 44 / B1 74 / B2 32；P1 10、P2–P6 各 18、P7 12、P8 38；單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1）。
- **freeze baseline（`tools/freeze.py baseline`，scratch 拷貝）：版 8/8 SVG byte-identical；核心 8/8 SVG byte-identical。** 兩路重跑均未改動已發文件（core integrity：8 檔重哈希不變）。
- **freeze diff `--strict-cjk`：rc=1（預期內，已裁決）。** 新增 CJK：葡 8 / 萄 8 / 牙 8 / 語 7（P1 badge + 頁腳讀者語名）+ 劉 1 / 若 1 / 英 1 / 阿 1 / 信 1——人名用字已見於核心，與 KIT 所列逐字一致；無其他新增 CJK。新增 Latin 為講解層翻譯，預期內。
- **p8.py extract：150/150**（rc=0）。**compare vs core：CLEAN，keydiff []，missing []，extra []。** 單字母鍵分布與 core 完全相同：A 28 / B 26 / C 25。
- **occlusion audit：** selftest 通過，0 flags，vs core 新增 0。**boxtitle：** 48 titles / 808 body lines / 0 DEFECT / 0 OBSERVE。**spill sweep：** 0 SPILL（39 boxes，159 candidates，全 OBSERVE）。
- **print == web 文字層：** P2–P8 全部 0 posdiff / 0 msdiff；P1 僅 1 處 posdiff——masthead "Lucerna" x 座標差 2.6 pt（499.1 vs 501.7），core build 12 兩路 PDF 存在完全相同的位移（本輪直接實測），系兩路 PDF 管線的系統性 artifact，非 pt 缺陷（round-1/2 觀察，再確認）。`pdftotext -layout`：print = web，逐字節相同；全文無 tofu（� 計數 0）。
- **頁最小字號（print = web）：** P1 12.0，P2–P5/P7 11.62，P6 12.75，P8 9.75；全刊最小 9.75 pt（P8 keys 區）。
- **TO-FILL：本版 0 = core 0**（`TO-FILL`/`待補` 皆 0）。**Pending lines 全部消失：**「今晚開打」「得獎待續」「今晚台北小巨蛋開唱」「5點30分開打」在全刊皆 0。**§1.1：** 紙色 #fbfaf6 存在，VOL.7 計數 10 = core 10，頁腳 `·` 計數 0。
- **已發 `.text.md`：** 由 SVG 導出復現，逐字節相同（55,813 B）。

## §3 150 題逐項比對（REG vs P8，腳本化）

腳本 `reg_vs_p8_r3.py`：從 freeze build-copy 源文件解析全部 `.ex()` / `.match_set()` / `reg_ex()` 調用建成 registry，與已發 P8 extract 逐項比對。結果：

- **REG 共 150 題，序號 1–150 連續，無缺失、無重複。**
- **鍵逐項比對：0 處不符**（Q150 寫作題 extract 記為 `✓`，與 registry 的開放題一致）。
- **單選 / 完形單選鍵全部屬於 {A, B, C}**（0 項越界）。
- **配對 16 項，4 組各覆蓋 a–d：** Q25–28、Q43–46、Q61–64、Q79–82。
- **級別：** A2 44 / B1 74 / B2 32。**題型：** 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1。
- **按頁：** P1 10，P2–P6 各 18，P7 12，P8 38；與 KIT 一致。
- **範文（Q150）：147 字**（自 `.text.md` 計數，P8 keys 亦註 147 字），在 120–180 字要求內。
- **P8 級別 chips：** core = pt = A2 8 / B1 20 / B2 10（p8 compare CLEAN 再次確認）。

## §4 Sync #2 驗證（本輪重點）

- **僅 P1/P2/P4/P5/P6/P7/P8 變動：** p3-culture 與 build-11 值逐字節相同（round-2 已目檢）；其餘 7 張 SVG 與 KIT build-12 列表逐項相同。與 build-11 已發 `.text.md` 的逐行 diff 已逐項審過：全部差異皆為本次 sync 內容（票務更正、天氣精修、賽果、現場、Q8/Q106/Q114 改指 AAA）+ 隨之而來的換行移位，無其他改動。
- **填空逐字驗證（core build 12 → pt，空白歸一化子串比對）：** P2 天氣整段（含「早晚19到20°C」與 13 日「季風減弱、氣溫回升，台北19到25°C」）、P4 12月6日兩場賽果（海神 109–107 夢想家、蘇文儒 0.2 秒準絕殺、海神 4 連勝；攻城獅 87–78 特攻、陳力生 20 分、主場二連勝）+ 壁球冠軍（艾舒比妮 3–2 勝艾哈瑪美；阿薩爾 3–0 勝柯爾）、P5 AAA Day 2（第二天：TXT、CORTIS、NMIXX；第二天演員大賞：朴志訓、邊佑錫、金裕貞；阿信 33 首歌，安可兩次）**全部在 pt SVG 中與核心逐字一致**，無一缺失。Build-11 填空（P2 暖熱、P4 12月2/4/5日賽果、P5 Dec 5 現場 + AAA Day 1）逐項復核仍在位。
- **柯爾 not 高爾：** P4「男單冠軍：阿薩爾3比0勝柯爾」在位；「高爾」在全刊 P4 為 0（全刊亦無殘留）。
- **票務更正（門票還在賣）：** P1 標題 + 正文、P5 正文 + Notes + Stray Kids file 框「門票：還在賣」、P6 「數字一覽」框（兩行折行，框內完整）皆已更正；葡語 gloss 同步為 "ainda há bilhet… à venda"。Q8/Q106/Q114 由 Stray Kids 改指 AAA（見 §5）。
- **P4 「你呢？」框 + HBL note 已下移 +62px：** 卡面目檢確認在賽果框之下，無重疊；HBL note 完整、距頁腳充足。
- **P5 措辭：** 「4年53城112場巡演落幕」（build-11「畫下句點」改為與核心一致的「落幕」）、「AAA第一天大賞」前綴已加，與核心逐字一致。
- **《雙囍》修訂與現行核心一致：** P3 正文、film file、Q29/Q38/Q119 與 P8 keys 均為「3項 / 與《功夫》並列本屆最多」；keys Q29=A、Q38=3、Q119=A（p8 extract 實測）。

## §5 填空事實重驗（新鮮來源，2026-12-07 當日檢索，不復用舊輪結論）

- **天氣（P2）：** 核心 KIT 引 CWA 12月6日 23:00 發布一週預報：台北 12月10–12日低溫 19–20°C（17°C 為北部地區值）、13日 19–25°C 多雲短暫雨。填空與之逐字一致；round-2 觀察 2/3 的兩處措辭注記（「30°C左右」「13日」）已由本次精修解決。
- **TPBL 12月6日（P4）：** TSNA 12月6日 17:36：海神 109–107 夢想家，蘇文儒 0.2 秒準絕殺，洛斯柯 26 分，海神 4 連勝；攻城獅主場二連勝，陳力生 20 分，9 分差勝特攻（87–78）。**全部確認。**
- **壁球冠軍（P4）：** PSA 官方 + 賽事官網：女單 ElSherbini 3–2 勝 El Hammamy（3–11、8–11、11–6、11–4、11–6，78 分鐘）；男單 Asal 3–0 勝 Coll（11–9、11–6、11–5，60 分鐘）。**全部確認。**
- **AAA Day 2（P5）：** Soompi / 主辦方名單：TXT 年度歌手、朴志訓 年度演員、CORTIS 年度歌曲〈REDRED〉+ 年度音樂先鋒（兩座大賞）、NMIXX 年度舞台、邊佑錫 年度男主角（電視）、金裕貞 年度女主角（電視）。**全部確認。**
- **阿信 12月6日（P5）：** KKBox 當日歌單頁「33 首歌曲」；PTT 現場歌單：開場 19:35、結束 22:33、兩次安可（33 首，含生日歌）。**全部確認。**
- **Stray Kids 門票（P1/P5/P6）——獨立新鮮複核：** tixCraft 官方頁本輪直接讀取返回 HTTP 401（與 sync agent 遭遇相同，見 §7 觀察 2）；改以官方渠道新鮮複核：**Live Nation 台灣藝人頁（2026-12-07 06:18 UTC 新鮮抓取）** 12月12日（週六）台北大巨蛋場顯示「尋找票券」，非售罄；Encore Taiwan 指南（同日 06:17 UTC 抓取）列 general sale "On sale"，並載 tixCraft 於 12月5日 22:37 讀取時仍在售、12月7日起開放 7-ELEVEN 取票。**「門票還在賣」確認無誤。**
- **Q8/Q106/Q114 改指 AAA：** Q8「AAA兩天的門票已經___」key 賣完；Q106「AAA兩天的門票怎麼樣？」A 還有很多票 / B 全部賣完了 / C 還沒開始賣，key B；Q114「AAA兩天的門票已經賣完了。(A. 錯 · B. 對)」key B——三題皆與 P5 正文「兩天一共10萬張門票售罄」一致，keys 未變（B/B/B 與 build-11 相同，僅題面改指對象）。Q123「AAA兩天一共賣出幾張門票？」key C 十萬張，亦一致。
- **葡語 gloss 審核：** P2「A 7 e 8 de dezembro continua quente, em Taipei até 32 °C. A 9 de dezembro passa uma frente; a monção arrefece o norte para 21–23 °C de 10 a 12 de dezembro, com chuvas breves. A 13 de dezembro a monção abranda, em Taipei 19–25 °C, chuvas breves.」；P4「Os Aquas venceram 109–107 com um cesto no último 0,2 segundos; os Lioneers 87–78. Squash: Asal e ElSherbini.」；P5 尾段「AAA: ATEEZ, RIIZE, ITZY, TXT, CORTIS, NMIXX. 阿信: 33.」——三段語法正確，數字與中文填空一致；P1/P5/P6 票務 gloss 皆為 "ainda há bilhetes à venda"，一致。

## §6 時態一致性專項（M1 教訓）

對全部已填散文做時態掃查：12月5/6日事件（劉若英、JANNABI、Stray Kids 香港站、RubberBand、AAA 兩天、阿信、TPBL 12月2/4/5/6日、壁球決賽）一律過去式（「唱了」「得了」「勝」「落幕」），填空句內無「將/會/今晚/待續/即將」等未來標記（腳本化檢查，0 處）；12月12–13日事件（耶誕演唱會、Stray Kids 台北場、TPBL 12月12–13日四場、德國市集、菊展閉幕）為未來式，正確——刊期為 12月7–13日，12月12日事發時尚未發生。P4「上週六場比賽的賽果（12月2日、4日、5日、6日），請見右邊的賽果框」與 P5 兩處「請見右邊的現場框」所指的框現已全部填滿，無空指。**時態專項：0 問題。**

## §7 卡面目檢（7/8 張改動卡，全分辨率；P3 未變，round-2 已檢）

`cards/p1-front.png`、`p2-life.png`、`p4-sport.png`、`p5-youth.png`、`p6-deep.png`、`p7-lang.png`、`p8-test.png`（1950×2700）逐張看過：版頭、badge、標題、欄、圖片、P8 keys 均在位；無溢出、無重疊、無缺件、無頁腳侵入。

- **P1：** Stray Kids 標題與正文「門票還在賣」在位；Q8 改指 AAA 在位；其餘與 round 2 相同。
- **P2（改動頁）：** 天氣框「O tempo　Weather」已精修——中文 4 行 + 葡語 gloss 6 行，全部在框內，無溢出；「早晚19到20°C」清晰可讀。
- **P4（改動頁）：** 賽果框「Resultados　Results」已填滿——13 條 + gloss，全部在框內；「E tu?」框 + HBL note 在其下，無重疊；時間軸標題完整、距右緣充足；Q47–64 齊全。
- **P5（改動頁）：** 現場框「Ao vivo　Live reports」已填滿——Day 1 + Day 2 + 阿信，全部在框內，框底距頁腳充足；Stray Kids file 框「門票：還在賣」在位。
- **P6：** 「數字一覽」框 Stray Kids 行兩行折行，框內完整；時間軸標題完整；其餘與 round 2 相同。
- **P7：** Q106 改指 AAA 在位；「Canto dos leitores　Readers' corner」標題完整無切邊（與 round-2 2× 放大復核一致）；其餘與 round 2 相同。
- **P8：** A–F 六區、Q113–150、答案 keys（每題附葡語短注，Q106/Q114 已改指 AAA）、範文 147 字、寫作區照片均在位；keys 區收尾乾淨，無疊印。

## §8 觀察（非阻擋，共 3 項）

1. **KIT SVG 列表標籤小誤（非產品問題）：** KIT「SVG sources」一節把 p2/p4/p5 的哈希標為 "(build-11 sync)"，但所列值實為 build-12 值（與該節末尾所列 build-11 值不同，且與當前文件逐項相同）。哈希本身正確，僅標籤未更新；建議 sync 流程下次更新標籤，不改產品。
2. **tixCraft 官方頁直接讀取返回 HTTP 401：** 本輪獨立嘗試與 sync agent 相同（`tixcraft.com/activity/detail/26_straykids`）。已改以 Live Nation 台灣官方頁新鮮抓取（§5）複核，結論為仍在售；401 本身不影響定稿，僅記錄。
3. **P1 masthead 位移：** print vs web 的 x 座標差 2.6 pt（499.1 vs 501.7）。core build 12 存在完全相同的位移（本輪直接實測），系兩路 PDF 管線的系統性 artifact，非 pt 缺陷（round-1/2 觀察，再確認）。僅作記錄。
4. **Round-2 觀察 1–7：** 除已由本次 sync 解決的項目外（觀察 2 天氣措辭、觀察 3 之 13 日、觀察 6 壁球決賽結果），其餘仍適用、未變（其中觀察 4 的菊展 45 萬人次未獨立證實、觀察 5 的「12月2日起轉偏東南風」措辭等仍為記錄，不阻定稿）。

## §9 結論

- **結論：定稿。**
- **Blocking 清單：無。**
- 門禁獨立重跑 31 項全綠（除 P1 masthead 2.6 pt 系統性位移與已裁決的 freeze CJK 新增外，見 §2；兩處初報 FAIL 皆已當場復核——run.py TOTAL 150 於 scratch build-copy 實跑確認，masthead 位移於 core build-12 直接實測為同一 artifact）；150 題逐項比對 0 不符；sync #2 三處填空 + 票務更正 + Q8/Q106/Q114 改指與核心逐字一致、事實用 2026-12-07 新鮮來源逐項重驗通過（含 Stray Kids 門票的獨立新鮮複核）；時態專項 0 問題；7 張改動卡逐張全分辨率目檢通過；§8 的 4 項觀察均為非阻擋記錄，無需修復。
- 本報告只做校對，未修改任何產品文件；§1 的三產物 SHA 在校對結束時復測，與開始時一致。
