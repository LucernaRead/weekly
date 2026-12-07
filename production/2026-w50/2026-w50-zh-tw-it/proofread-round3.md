結論：定稿 (FINAL) — 零問題

# Proofread round 3 — 2026-w50-zh-tw-it（POST-SYNC #2，獨立全量校對）

- **校對員：** 獨立校對（非 sync 員；未改任何構建源碼）
- **日期：** 2026-12-07（UTC）
- **結論：定稿 (FINAL)** — 本輪發現 **0 項問題**。Round 2 唯一問題（P4 壁球男單「高爾」）已在全部 5 層修正並驗證；三處 build-12 填框逐字與 core build 12 一致；全部事實新鮮外驗通過。
- **方法：** SOP §8 全量校對。三產物 SHA 先核；text.md 全文精讀（joined-text 比對 + 缺陷模式掃描）；150 題重核（REG 鍵與 P8 印刷鍵逐題對照）；8 張卡逐張目檢（P3 與 round-2 版字節一致，未變）；共享工具機械門獨立重跑一遍；新填事實全部以新鮮公開來源獨立外驗（不抄 prior 報告）。
- **工作目錄：** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-zh-tw-it-round3-dec06/`（門禁日誌 `gates/`、事實核查見本報告 §5）

## §1 實測三產物（校對前驗 SHA，與任務給定一致）

| File | Bytes | SHA-256（實測） |
|---|---|---|
| `Lucerna-VOL7-zh-tw-it.pdf`（print） | 9,495,964 | `18da5fdfa41b0c0e2785c5e242069e9d3f4f1db7374d534c9c38dba2915bd7d6` |
| `Lucerna-VOL7-zh-tw-it-web.pdf`（web） | 1,846,977 | `85548bb3dbfaf503458ad9f56754072ae1a2bea92c0421863fba579a4743766d` |
| `2026-w50-zh-tw-it.text.md` | 56,055 | `fedf82f02e9d4c78f52e0f46ae4c218964121009257ea3af5aa4036f9f225ecc` |

Core build 12 print 實測 `dcf10a2112735762ce6c47563374e62b4342e3e26fa63ccff41c15d8bd932c5b`，與任務給定一致。校對過程未改動版目錄任何文件（僅新增本報告；run.py 重跑後 8 張 SVG SHA 與跑前逐字一致，可復現）。

## §2 Round 2 問題 1 的修正驗證（五層全過）

| 層 | 柯爾 | 高爾 |
|---|---|---|
| 源碼 `content34.py:253` | 「男單冠軍：阿薩爾3比0勝柯爾」 | 0 命中 |
| SVG `svg/p4-sport.svg` | 1 | 0 |
| `2026-w50-zh-tw-it.text.md:3452` | 「勝柯爾」 | 0（全文） |
| print PDF 文字層 | 1 | 0 |
| web PDF 文字層 | 1 | 0 |

女單亦在同框：「女單冠軍：艾舒比妮3比2勝艾哈瑪美」（text.md:3434–3442、SVG、兩 PDF 皆 1 次）。Core build 12 同為「柯爾」（`core-zh-tw/2026-w50-zh-tw-en.text.md:3654`）。

## §3 Build-12 三處填框核驗（逐字與 core build 12 一致）

源碼行級比對（中文串逐字相同，僅讀者語 gloss 不同）+ SVG 文本層 + text.md joined-text 三重核對：

- **P2 天氣框 ✓：** `content12.py:210` 與 core 同行逐字相同：「12月7日、8日還是暖熱，台北白天30°C左右；……12月10日到12日台北白天21到23°C，**早晚19到20°C**，北部、東半部有短暫雨。13日季風減弱、氣溫回升，台北19到25°C，多雲短暫雨。」SVG／text.md 各 1 次「早晚19到20」；「17到20」0 次。義大利語 gloss 逐句對照無誤。
- **P4 賽果框 ✓：** `content34.py:248/250/252/253` 與 core 同行逐字相同：「12月6日：海神109比107夢想家」「12月6日：攻城獅87比78特攻」「女單冠軍：艾舒比妮3比2勝艾哈瑪美」「男單冠軍：阿薩爾3比0勝柯爾」。SVG 文本層四句各 1 次。
- **P5 現場框 ✓：** `content56.py:121–122` 與 core 同行逐字相同：「AAA第一天大賞：ATEEZ、RIIZE、ITZY；影帝金宣虎、影后高允真。告五人得獎，高允真一人拿三獎。第二天：TXT、CORTIS、NMIXX。」「第二天演員大賞：朴志訓、邊佑錫、金裕貞；阿信33首歌，安可兩次。」SVG 文本層各 1 次。
- **《雙囍》3 項 ✓：** 中文正文 5 處「3項」與 core 正文 5 處逐一對應（core 另 5 處在英文 P8 注中引中文句，本版 P8 注為意大利語「ha vinto 3 premi」，屬講解層差異）；「得了4項」0 次。Q29=A、Q38=3、Q119=A（REG 與 P8 印刷鍵雙重核對，見 §4）。

## §4 機械門（本輪獨立重跑，全部通過）

| Gate | 本輪結果 |
|---|---|
| `run.py`（登記） | PASS — TOTAL 150；按級 A2 44 · B1 74 · B2 32；按頁 P1 10 · P2 18 · P3 18 · P4 18 · P5 18 · P6 18 · P7 12 · P8 38；按型 單選 67 · 完成句子 54 · 配對 16 · 完形單選 12 · 寫作 1 |
| `checks.py`（版內） | PASS — `CHECKS PASS`；P4 時間軸點 [779.75, 1371.5]、P6 [188.0, 385.25, 977.0, 1174.25, 1371.5] 與期望一致 |
| `freeze.py baseline`（core 重建） | PASS — 8/8 SVG 字節一致；core 原 SVG 跑前跑後重 hash 無變化 |
| `freeze.py diff --strict-cjk` | 記錄（見 §4.1）：rc=1；獨立再核裁決成立 |
| `p8.py extract --total 150` | PASS — noted 150/150 |
| `p8.py compare` vs core P8 | PASS — CLEAN，missing=[]，extra_count=0，keydiff=[]（P8 注集合相等） |
| REG 鍵 vs P8 印刷鍵（獨立重算） | PASS — 150/150 對照，僅 Q150 寫作題為開放題（REG「範文如下」／P8 印「✓」），屬設計；Q29=A、Q38=3、Q119=A 雙重一致 |
| `occlusion_audit.py`（自檢先過） | PASS — selftest OK，0 flags |
| `boxtitle_check.py` | PASS — 53 titles，811 body lines，0 DEFECT，0 OBSERVE |
| `spill_sweep.py` | PASS — 0 SPILL（157 OBSERVE，皆為框內正常行距標記，卡面目檢確認無溢出） |
| print／web 文字層 | PASS — PyMuPDF 全文逐頁字節一致（8/8 頁）；pdftotext 各 118,852 B，字符多重集相同（僅行序差異，與 round 2 同類已知現象）；最小字號兩 PDF 皆 9.75pt；0 spans 低於 9.75pt |
| SVG 內 TO-FILL 數 | 0；全文「待填／TODO／FIXME」0 次 |

### §4.1 freeze `--strict-cjk` 獨立再核（裁決成立）

freeze diff rc=1，per-page added CJK 合計 35、added Latin 576——與 sync 記錄逐字一致。本輪從 SVG `<text>` 元素獨立重算**全局** CJK 字符多重集：全局淨新增 = 義 9／利 9／語 9（徽章「義大利語講解」×9 次）+ 劉 1／若 1／英 1（意大利語 Note 內引用的「劉若英」，在 core 目標語正文裡已出現 13 次）。**無任何新增目標語中文**；新增 Latin 字符串 576 條為意大利語講解層。裁決成立，rc=1 是工具對徽章＋引名的預期反應，不構成 blocker。

## §5 新填事實新鮮外驗（2026-12-07 當日，獨立來源）

- **壁球冠軍 ✓：** PSA 官方（psasquashtour.com，12 月 6 日決賽夜）：“[1] Mostafa Asal (EGY) bt [2] Paul Coll (NZL) 3-0: 11-9, 11-6, 11-5”；“[3] Nour ElSherbini (EGY) bt [2] Hania El Hammamy (EGY) 3-2: 3-11, 8-11, 11-6, 11-4, 11-6”。香港公開賽官網同步。與本版「阿薩爾3比0勝柯爾／艾舒比妮3比2勝艾哈瑪美」逐字一致。
- **TPBL 12 月 6 日 ✓：** TSNA（12 月 6 日 17:36）：「蘇文儒0.2秒的準絕殺，終場以109比107逆轉勝夢想家」「4連勝」；Stadiro：Aquas 109–107 Dreamers、Lioneers 87–78 DEA；D6star 標題「攻城獅主場二連勝！陳力生轟20分領軍 9分差擊退新北中信特攻」。與本版四句逐一一致。
- **AAA 第二天 ✓：** Soompi Day 2 名單（12 月 6 日，高雄國家體育場）：Artist of the Year TXT、Song of the Year + Music Frontier of the Year CORTIS、Performance of the Year NMIXX、Actor of the Year 朴志訓、Best Actress 金裕貞、Best Actor 邊佑錫；主持 IVE 張員瑛＋池昌旭。與本版一致。
- **阿信 ✓：** KKBOX 官方歌單「20261206 ASHIN A：LIVE」標明「33 首歌曲」，演出 2026.12.06 19:00 台北小巨蛋；PTT 現場歌單列出一安／二安（兩次安可）。與本版「阿信33首歌，安可兩次」一致。
- **天氣 ✓：** 本版「早晚19到20°C」與 weather.com 台北即時預報交叉一致（12 月 10 日低溫 19°C、11 日 20°C、12 日 20°C；12 月 9 日鋒面通過後轉涼）。CWA 12 月 6 日 23:00 一週預報為 sync 記錄來源。
- **Stray Kids 門票還在賣 ✓（附註）：** 獨立新鮮查核——Live Nation 台灣官網（2026-12-07 06:18 UTC 爬取）：12 月 12 日台北大巨蛋場顯示「尋找票券」，未標「售罄」；Encore Taiwan 指南：「tixCraft showed tickets still on sale when read on 5 Dec 2026 at 22:37 Taiwan time」。tixCraft 官方頁（`tixcraft.com/activity/detail/26_straykids`）本次 fetch 亦回 HTTP 401，與 sync 員遭遇相同，無法直接重讀——此為來源限制，非本版問題。「門票還在賣」以現有最新官方證據成立；Dcard 票券板求票／原價讓票並存，不構成反證。

## §6 時態一致性檢查（M1 課題，全文掃描）

- 「今晚／待續／將在／將於／即將開打」全文 0 次；「今晚開打」「阿信今晚」0 次。Round 2 的兩條 pending 行已全部填為過去式賽果／得獎。
- 7 次「12月6日」皆為過去式語境（賽期、比分、主持、演出日期），無一處把已發生事件寫成即將發生。
- 12 月 12–13 日事件（Stray Kids、耶誕演唱會、TPBL 四場）寫為未來式，正確（刊期 12 月 7–13 日，截稿時尚未發生）。
- HBL 男子組複賽 12 月 14–20 日、女子組第二階段 12 月 19–27 日寫「本週還沒開打，下週見」，時態正確。
- P5 導言「阿信第一次個人演唱會……12月6日（週日）晚上7點在台北小巨蛋」為中性事件列述（無未來式動詞），且緊接「現場情況請見右邊的現場框」，現場框即報 33 首歌／安可兩次的結果——不構成 M1 類缺陷。

## §7 8 卡目檢（逐張看過）

- **P1：** 「Stray Kids大巨蛋開唱，門票還在賣」標題＋正文＋意大利語 Note（i biglietti sono ancora in vendita）一致；Q8（AAA 門票）指向正確；乾淨。
- **P2：** 天氣框已填滿（12/7–8 暖熱／12/9 鋒面／12/10–12 21–23°C、早晚 19–20°C／13 日季風減弱回升），gloss 在框內；事實框、練習區無溢出；頁腳乾淨。
- **P3：** 與 round 2 一致（SVG 字節一致）；《雙囍》3 項四處一致，乾淨。
- **P4：** 賽果框 11 項＋意大利語 gloss 在框內；「男單冠軍：阿薩爾3比0勝柯爾」清晰可讀；「你呢？」框、HBL 提醒、時間軸、籃球詞卡正常；頁腳乾淨。
- **P5：** 現場框已填滿（劉若英／JANNABI／Stray Kids／RubberBand／AAA 兩天＋阿信 33 首歌安可兩次＋意大利語 gloss），在框內；Stray Kids 小檔「門票：還在賣」；「你呢？」框、開唱夜一覽正常；頁腳乾淨。
- **P6：** 數字一覽「Stray Kids：台北唯一一場，門票還在賣」折為兩行（與 core build-12 同式折行）；時間軸、練習區乾淨。
- **P7：** Q106（AAA 門票，鍵 B「全部賣完了」）與 AAA 10 萬張售罄一致；易錯診所、本週金句、下期預告條正常；乾淨。
- **P8：** 150 題答案流佔滿 4 欄無溢出；Q29 A／Q38 3／Q119 A 與「《雙囍》 ha vinto 3 premi, a pari merito con 《功夫》」在列；寫作注 147 字符在列；頁腳乾淨。

## §8 已核查、無問題的觀察項（非 blocker）

1. **P2 天氣 gloss「fino a 32 °C」vs 中文框「30°C左右」：** core 自帶（core 英文 gloss 亦為 "Taipei up to 32°C"），意大利語 gloss 為忠實翻譯，非本版 sync 錯誤；weather.com 台北 12 月 7 日高溫即為 32°C，gloss 數字本身有據。不改。
2. **pdftotext 行序差異：** 與 round 2 同類已知現象，PyMuPDF 逐頁字節一致為準。
3. **spill 157 OBSERVE：** 與 build-11 輪相同總數；抽查 P2／P4／P5／P6 填框附近項皆為框內正常行距標記，卡面目檢確認無溢出。

## §9 Blocker 清單

無。

**結論：定稿 (FINAL)。**
