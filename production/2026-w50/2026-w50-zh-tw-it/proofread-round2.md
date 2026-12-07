結論：未定稿 (NOT FINAL)

# Proofread round 2 — 2026-w50-zh-tw-it（獨立全量校對，POST-SYNC 確認輪）

- **校對員：** 獨立校對（非 sync 員；未改任何構建源碼）
- **日期：** 2026-12-06（UTC）
- **結論：未定稿 (NOT FINAL)** — 本輪發現 **1 項問題**（P4 賽果框壁球男單決賽選手名錯誤，見 §4 問題 1）。其餘全部通過。
- **方法：** SOP §8 全量校對。print/web/.text.md 三產物 SHA 先核；text.md 全文逐版精讀；150 題重核（鍵與題面逐題對照，P8 compare CLEAN）；8 張卡逐張目檢；共享工具機械門獨立重跑一遍（run/checks/freeze baseline+diff/p8/occlusion/boxtitle/spill/print-web 文字層）；build-11 三處填框逐字對 core build 11 核對；新填事實全部以新鮮公開來源獨立外驗（不抄 prior 報告）。
- **工作目錄：** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-zh-tw-it-round2/`（門禁日誌 `gates/`、SVG 預檢 SHA `pre-gate-svg-shas.txt`、事實核查筆記 `factcheck-notes.md`）

## 範圍（Scope）

本輪是 **POST-SYNC 確認輪**：round 1 已對 pre-sync 產物定稿（零問題）；本輪核驗 sync 到 core-zh-tw build 11 後的產物——三處填框（P2 天氣、P4 賽果、P5 現場與得獎）是否正確落位、round-1 已確認項是否未變、《雙囍》是否與現行 core 一致（3 項，與《功夫》並列最多）。

**不在本輪範圍內（按任務，不算問題）：** 12 月 6 日晚間項目（TPBL 12 月 6 日兩場賽果、壁球冠軍、阿信 12 月 6 日演唱會現場、AAA 第二天得獎）仍以待填行（pending lines）留在正文，晚間 sync 再填；填完後須再做一輪全量校對。

## §1 實測三產物（校對前驗 SHA，與任務給定一致）

| File | Bytes | SHA-256（實測） |
|---|---|---|
| `Lucerna-VOL7-zh-tw-it.pdf`（print） | 9,489,118 | `6a9e50c5e44d008e966083b636c6b6944a4da94eb6ce2fbb4a18dcae4a2d3f27` |
| `Lucerna-VOL7-zh-tw-it-web.pdf`（web） | 1,835,424 | `70e1a9f6cf1e4bcdb4704819902a1ec2b0c5fbfabc849df3cdfe797899a1a85e` |
| `2026-w50-zh-tw-it.text.md` | 55,937 | `0d471af0b79a3e4a47c302da28a4b8552c052505c7837fd83ae1408f3b59c5c9` |

三者 SHA 與大小均與任務給定一致，校對即以此三產物為準。校對過程未改動版目錄任何文件（僅新增本報告；run.py 重跑後 8 張 SVG SHA 與跑前逐字一致，可復現）。

## §2 機械門（本輪獨立重跑，全部通過）

| Gate | 本輪結果 |
|---|---|
| `run.py`（登記） | PASS — TOTAL 150；按級 A2 44 · B1 74 · B2 32；按頁 P1 10 · P2 18 · P3 18 · P4 18 · P5 18 · P6 18 · P7 12 · P8 38；按型 單選 67 · 完成句子 54 · 配對 16 · 完形單選 12 · 寫作 1 |
| `checks.py`（版內） | PASS — `CHECKS PASS`；P4 時間軸點 [779.75, 1371.5]、P6 [188.0, 385.25, 977.0, 1174.25, 1371.5] 與期望一致 |
| `freeze.py baseline`（core 重建） | PASS — 8/8 SVG 字節一致；core 原 SVG 跑前跑後重 hash 無變化 |
| `freeze.py diff --strict-cjk` | 記錄（見 §3）：rc=1；獨立再核見 §3，裁決成立 |
| `p8.py extract --total 150` | PASS — noted 150/150 |
| `p8.py compare` vs core P8 | PASS — CLEAN，missing=[]，extra_count=0，keydiff=[]（P8 注集合相等） |
| `occlusion_audit.py`（自檢先過） | PASS — selftest OK，0 flags |
| `boxtitle_check.py` | PASS — 53 titles，781 body lines，0 DEFECT，0 OBSERVE |
| `spill_sweep.py` | PASS — 0 SPILL（157 OBSERVE，見 §6 已核查項） |
| print／web 文字層 | PASS — PyMuPDF 全文逐頁字節一致（8/8 頁）；pdftotext print 51,354 B／web 51,355 B，僅 P1 刊頭行行序差異（見 §6）；最小字號 P1 12.0 · P2 11.62 · P3 11.62 · P4 11.62 · P5 11.62 · P6 12.75 · P7 11.62 · P8 9.75；0 spans 低於 9.75pt（SOP §1.1 下限） |
| SVG 內 TO-FILL 數 | 0（core build 11 亦為 0）；待填行僅為 Dec 6 晚間 pending lines，見 §5 |
| Core build 11 對照 | PASS — core print `73b69c5f…160946f`（9,679,312 B）、web `303485af…55f4415c`（2,023,427 B）、text `888f3140…adb37b72`（53,283 B），與 SYNC-LOG 所列一致 |

## §3 freeze `--strict-cjk` 獨立再核（裁決成立）

- freeze diff rc=1，cjk_added_total 多重集 {大:3, 義:9, 利:9, 語:9, 王:1, 海:1, 神:1, 劉:1, 若:1, 英:1, 阿:1, 信:1}，latin_added_total 578——與 sync 記錄逐字一致。
- 本輪從 SVG `<text>` 元素獨立重算**全局** CJK 字符多重集（不依賴 freeze 工具）：全局淨新增 = 義 9／利 9／語 9（徽章「義大利語講解」×9 次）+ 王 1／海 1／神 1／劉 1／若 1／英 1。後六字均為意大利語 Note 內引用的隊名／人名（國王、海神、劉若英），在 core 目標語正文裡已出現（國王 20 次、海神 29 次、劉若英 13 次），不是新增目標語內容；大／阿／信全局淨增為 0（逐頁會計人工產物）。**無任何新增目標語中文**；新增 Latin 字符串 578 條為意大利語講解層。裁決成立，rc=1 是工具對徽章＋引名的預期反應，不構成 blocker。

## §4 問題清單（1 項）

### 問題 1 — P4 賽果框：壁球男單決賽選手名錯誤（事實錯誤）

- **位置：** `2026-w50-zh-tw-it.text.md` 第 3402 行；`svg/p4-sport.svg`「本週賽果 Risultati」框內「男單：阿薩爾對高爾」；源碼 `content34.py` 第 252 行。同一錯誤亦在 core build 11（`core-zh-tw/content34.py` 第 252 行、`2026-w50-zh-tw-en.text.md` 第 3604 行）——本版是逐字 sync 進來的，錯誤源頭在 core 的 build-11 填數。
- **原文：** 「壁球決賽今晚 5 點 30 分開打　女單：艾舒比妮對艾哈瑪美　男單：阿薩爾對高爾」
- **證據（新鮮來源，2026-12-06 當日）：**
  - PSA 官方決賽預告（psasquashtour.com，12 月 6 日）：“Hania El Hammamy faces Nour El Sherbini in the women's final. Poll Coll takes on Mostafa Asal in the men's final.” 決賽圖：“[1] Mostafa Asal (EGY) v [2] Paul Coll (NZL)”；“[3] Nour ElSherbini (EGY) v [2] Hania El Hammamy (EGY)”。女單 ✓、時間 17:30 ✓，**男單另一位決賽選手是 Paul Coll，不是「高爾」**。
  - 「高爾」是女子選手 Nouran Gohar 的既定譯名（世界第一女將；PSA／SquashInfo 歷年報導皆然），且她根本不在本屆男單籤表裡。把「高爾」列在「男單」欄下，讀者會讀成女將打男單決賽。
  - 香港媒體對 Paul Coll 的譯名是「保高爾」（體路 Sportsroad 2026-11-29：「紐西蘭球手保高爾（Paul Coll）」；文匯報 2023-12-04：「保高爾封王」），不是單獨的「高爾」。本報其餘譯名皆用國語音譯（艾舒比妮、艾哈瑪美、阿薩爾），按同一體系 Coll 應作「柯爾」／「科爾」。
- **修正建議：** core 先改 `core-zh-tw/content34.py:252`「男單：阿薩爾對高爾」→「男單：阿薩爾對柯爾」（全名寫法「保羅·柯爾」亦可；香港寫法「保高爾」與本報國語音譯體系不合，不建議），再重新 sync 本版並重渲染、重做全量校對。意大利語 gloss 未提決賽選手名，不用改。晚間 sync 本來就要重填 P4 框（壁球冠軍），此修正可與晚間 sync 同批做，但**須先改 core 再 sync**，不能只在 fan-out 層改（否則 freeze 會報新增目標語中文）。
- **嚴重性：** 印刷事實錯誤（人名＋性別欄位雙重錯誤），按 SOP §8 須改後重校，本輪不能定稿。

## §5 Build-11 三處填框核驗（除問題 1 外全部正確）

三框中文逐字與 core build 11 一致（joined-text 比對全過；P2 指示段「請見右邊的天氣框」亦一致）；新填事實逐項新鮮外驗如下：

- **P2 天氣框 ✓：** 12/7–8 暖熱、台北白天 30°C 以上；12/8 晚上鋒面接近；12/9 鋒面通過、東北季風增強、北部轉涼；12/10–12 台北白天 21–23°C、早晚 17–20°C、北部東半部短暫雨——與中央氣象署 12 月 6 日 05:00 一週預報（W11.pdf）及當日媒體整理逐項一致。13 日「降雨機率提高」為展望寫法，與本版 P2 正文既有句「第二週中後段，鋒面或華南雲系接近，全台降雨機率提高」銜接（CWA 該份預報只到 12/12）。
- **P4 賽果框 ✓（除問題 1）：** 12/2 國王 104–99 戰神 ✓、12/4 國王 98–79 特攻 ✓（Sportradar／Flashscore）；12/5 海神 143–102 雲豹、半場 84 分、全場 143 分雙破聯盟紀錄 ✓（TSNA、緯來、D6star）；12/5 攻城獅加時 96–92 勝戰神、隊史例行賽第 100 勝 ✓（TSNA 標題即「收隊史第 100 勝」）。12/6 兩場「今晚開打」與賽程一致（海神–夢想家 14:30、攻城獅–特攻 17:00）。
- **P5 現場框 ✓：** 劉若英小巨蛋 3 小時、27 首歌、4 年 53 城 112 場巡演句點 ✓（KKBOX 歌單「27 首歌曲」、歷時 4 年／53 城市／112 場）；JANNABI 北流最終站唱了《淚橋》 ✓（YouTube 261205 現場標題）；Stray Kids 香港站 30 首歌、安可兩次、8 人全員 ✓（setlist 記錄）；RubberBand 西九 3 小時、29 首歌、安可兩次、6 號唱了《夢之延續》 ✓（明周、娛壹）；AAA 大賞 ATEEZ、RIIZE、ITZY，影帝金宣虎、影后高允真，告五人得獎、高允真一人拿三獎 ✓（Soompi Day 1 名單：ATEEZ Album of the Year、RIIZE Stage of the Year、ITZY Music Icon of the Year、Kim Seon-ho／Go Youn-jung 演技大賞、Accusefive Inspiring Choice、Go Youn-jung 三冠王）。「首度雙日」孤兒修正 ✓（舊寫法「首度擴大為雙日」core／本版皆 0 命中）。
- **《雙囍》3 項 ✓：** P3 正文、Q29／Q38／Q119 題面、配對 d 項、電影小檔、P8 鍵注六處一致為 3 項，與《功夫》並列本屆最多；core 亦為 3 項（「得了 4 項」core／本版皆 0 命中）。與 round 1 已核實的金馬 63 結論一致。

### 待填行（按設計留空，不算問題）

1. P4「12 月 6 日：海神對夢想家，今晚開打」「12 月 6 日：攻城獅對特攻，今晚開打」「壁球決賽今晚 5 點 30 分開打」——決賽選手名除外（問題 1），賽果待晚間填。
2. P5「AAA 第二天得獎待續，阿信今晚台北小巨蛋開唱。」——待晚間填。

## §6 已核查、無問題的觀察項（非 blocker）

1. **pdftotext 行序差異**：print 51,354 B／web 51,355 B，diff 僅 P1 刊頭「2026年12月7日至12月13日／Taiwan e Hong Kong」幾行的讀取順序不同（web 版字體子集化導致 pdftotext 行序微差），內容多重集相同；PyMuPDF 逐頁全文 print＝web 字節一致。與 round 1 §6.1 同類已知現象，非文字層缺陷。
2. **spill_sweep 157 OBSERVE、0 SPILL**：與 pre-sync 相同總數；抽查 P2 天氣框／P4 賽果框／P5 現場框附近的 observe 項均為框內正常行距標記，卡面目檢確認無溢出（見 §7）。
3. **round-1 已確認項未變**：SVG 比對 pre-sync 真實基線，僅 p2／p4／p5 改變，p1／p3／p6／p7／p8 字節一致；150 題鍵與 round 1 重推結果一致（p8 compare CLEAN、keydiff=[]；Q29 A、Q38 3、Q119 A；範文 147 字）；大雪 12/7 10:52、燈光秀 18:00–23:00 等 round-1 事實未動。
4. **意大利語新填 gloss**：P2 天氣、P4 賽果、P5 現場三段意大利語注逐句對照中文框通讀——拼寫、性數、日期／數字轉寫無誤，無新增事實；隊名／人名按本版既定慣例保留中文原名。
5. **既定慣例（不算問題）**：Note 內中文隊名／人名保留原樣；「Basketball words」標題換兩行（pre-existing layout）。

## §7 8 卡目檢（逐張看過）

- **P1：** 與 round 1 一致，乾淨。
- **P2：** 天氣框已填滿（12/7–8 暖熱／12/9 鋒面／12/10–12 21–23°C／13 日降雨機率），意大利語 gloss 在框內；「你呢？」框、事實框、練習區無溢出；頁腳乾淨。
- **P3：** 與 round 1 一致；《雙囍》3 項四處一致，乾淨。
- **P4：** 賽果框已填滿，11 項＋意大利語 gloss 在框內；「你呢？」框正確落在賽果框下方；HBL 提醒在頁腳上方、無侵入；時間軸、籃球詞卡（兩行換行）正常。**版式乾淨；唯一問題是框內文字「男單：阿薩爾對高爾」（問題 1），非版式問題。**
- **P5：** 現場框已填滿（劉若英／JANNABI／Stray Kids／RubberBand／AAA 五項＋意大利語 gloss），在框內；「你呢？」框、Stray Kids 小檔、開唱夜一覽正常；頁腳乾淨。
- **P6：** 與 round 1 一致，乾淨。
- **P7：** 與 round 1 一致；下期預告條與頁腳間距正常，乾淨。
- **P8：** 150 題答案流佔滿 4 欄無溢出；Q29 A／Q38 3／Q119 A 與「《雙囍》 ha vinto 3 premi, a pari merito con 《功夫》」在列；寫作注 147 字符在列；頁腳乾淨。

## §8 Blocker 清單

1. **問題 1**：P4 賽果框「男單：阿薩爾對高爾」——男單決賽選手應為 Paul Coll（保羅·柯爾），「高爾」是女將 Nouran Gohar 的譯名。須改 core → 重 sync → 重渲染 → 再做一輪全量校對。

**結論：未定稿 (NOT FINAL)。**

---

*本報告只記錄本輪校對；構建者自查與門禁見 WEEKLY-KIT.md「Gates」與「Core build-11 sync」節。*
