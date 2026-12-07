結論：定稿 (FINAL) — 0 問題

# 獨立校對報告 · 第 4 輪 — 2026-W50 繁體中文 × 英語 VOL.7

- **校對員**：獨立校對員（第 4 輪，全量校對，build-12 sync 後確認輪）
- **校對日期**：2026-12-07
- **對象**：`production/2026-w50/2026-w50-zh-tw-en/`（core build-12 sync 成品）
- **刊期**：2026-12-07（週一）至 2026-12-13（週日），VOL.7
- **依據**：SOP 全文，尤其 §8 校對閉環與附則一幾何審計；另讀 `weekly-git/AGENTS.md`
- **結論：定稿**——本輪共 **0 項問題**。Round 3 的唯一問題（《雙囍》4 項未同步）已在全部 8 處落點修復並經五層驗證；build-12 三個待補框（P2 天氣、P4 賽果、P5 現場）與 core build-12 逐字一致；150 題全量重推，僅 Q29/Q38/Q119 三鍵按 fix5 變更，其餘 147 鍵與 round 3 已驗值一致；機械門禁除 freeze diff rc=1（已裁決，見 §7）外全綠。

## 1. 前置核對：交付指紋與任務給定值一致 ✓

| 文件 | 字節 | SHA-256（本輪實測，收尾重測一致） |
|---|---|---|
| `Lucerna-VOL7-zh-tw-en.pdf`（print） | 9,479,852 | `c52a7c99ef2605e5bd4b8a52cb2c811ba75f24cee475eb3c705cb170893e9606` |
| `Lucerna-VOL7-zh-tw-en-web.pdf`（web） | 1,829,694 | `b3ae90da199a090e8751c9692467e3949da810666c1ed09d6c8a70d104dcc329` |
| `2026-w50-zh-tw-en.text.md` | 52,920 | `c0b1f18ed5d518b973e4b91a46cddd7156513e8ce4e5e6219bc77d2fcf8430dd` |

- Core build-12 print SHA 實測 `dcf10a2112735762ce6c47563374e62b4342e3e26fa63ccff41c15d8bd932c5b`，與任務給定值一致 ✓；core web `144bd1a2…87e494` 與 KIT 一致 ✓。
- 8 個 SVG SHA 與 KIT build-12 表逐一相符（p1 `4341be14…`、p2 `ed284f1c…`、p3 `8613cb21…`、p4 `3678012d…`、p5 `9fc03d11…`、p6 `9ca4e1f7…`、p7 `3ad86c0e…`、p8 `acda8a6a…`）✓。
- 期號：`production/volumes.json` 記 `2026-W50: 7`，刊頭／版名／頁腳 VOL.7 一致 ✓。刊期 12-07～12-13 為 ISO 週 50 ✓。
- TO-FILL／待補：SVG 全 8 頁、`.text.md` 皆 0 命中 ✓。

## 2. Round 3 問題已修復：《雙囍》3 項，五層驗證 ✓

| 落點 | 修復後寫法 | 驗證層 |
|---|---|---|
| P3 主文 | 《雙囍》得了3項，與《功夫》並列本屆最多。 | source、SVG、text.md、print 文字層 ✓ |
| P3 Notes（英文） | "《雙囍》took 3 awards, tied with 《功夫》 for the most this year." | source、SVG、text.md、print ✓ |
| P3 電影小檔 | 金馬：《雙囍》3項，與《功夫》並列最多 | source、SVG、text.md、print ✓ |
| Q29（P3） | 選項 A. 3項／B. 4項／C. 2項，鍵 **A** | p8 extract、print P8 注 29. A ✓ |
| Q38（P3） | 題幹《雙囍》得了___項，與《功夫》並列本屆最多。鍵 **3** | p8 extract、print P8 注 38. 3 ✓ |
| Q43–46 配對 d | d. 金馬63得了3項，與《功夫》並列最多 | source、SVG、text.md、print P8 注 46. d ✓ |
| Q119（P8） | 選項 A. 3項 · B. 2項 · C. 4項，鍵 **A** | p8 extract、print P8 注 119. A ✓ |
| P8 答案注 29/38/46/119 | 29. A／38. 3／46. d／119. A，皆 "3 awards … tied for the most" | print 文字層逐字核對 ✓ |

- 「4項」殘留掃查：`.text.md`、SVG、print/web 文字層中「《雙囍》得了4項」「4項，是本屆最多的」「took 4 awards」皆 0 命中。`content34.py`／`content8.py` 僅有的兩處「4項」是 Q29 選項 B 與 Q119 選項 C 的干擾項，正確保留 ✓。
- `p8.py compare` vs core build-12：**keydiff=[]**（round 3 的 [29,38,119] 已清零），missing=[]、extra=0、status CLEAN ✓。
- 事實複核（與 round 3 新查一致，不再重查來源）：競賽類 3 項（導演、男主角、剪輯），《功夫》同 3 項並列；第 4 項觀眾票選屬非競賽口徑，本期不提 ✓。

## 3. Build-12 三個待補框：與 core build-12 逐字一致 ✓

- **P2 天氣框**：中文全文與 core SVG 逐字相同——「12月7日、8日還是暖熱，台北白天30°C左右；12月8日鋒面接近，12月9日鋒面通過，東北季風增強，北部轉涼。12月10日到12日台北白天21到23°C，**早晚19到20°C**，北部、東半部有短暫雨。13日季風減弱、氣溫回升，台北19到25°C，多雲短暫雨。」英文 gloss 同步（"Dec 7-8 still warm, Taipei up to 32°C. A front passes Dec 9 … 21-23°C on Dec 10-12 … Dec 13: monsoon eases, Taipei 19-25°C"）。「早晚17到20°C」0 命中 ✓。
- **P4 賽果框**：中文全文與 core SVG 逐字相同——12/2 國王104–99戰神、12/4 國王98–79特攻、12/5 海神143–102雲豹（半場84分、全場143分破聯盟紀錄）、12/5 攻城獅加時96–92戰神（隊史例行賽第100勝）、**12/6 海神109–107夢想家（蘇文儒0.2秒準絕殺，海神4連勝）、12/6 攻城獅87–78特攻（陳力生20分，主場二連勝）、女單冠軍艾舒比妮3–2勝艾哈瑪美、男單冠軍阿薩爾3–0勝柯爾**。「高爾」0 命中 ✓。
- **P5 現場框**：中文全文與 core SVG 逐字相同——AAA第一天大賞 ATEEZ／RIIZE／ITZY、影帝金宣虎、影后高允真、告五人得獎、高允真一人拿三獎；**第二天：TXT、CORTIS、NMIXX；第二天演員大賞：朴志訓、邊佑錫、金裕貞；阿信33首歌，安可兩次**。Gloss 同步（"AAA: ATEEZ, RIIZE, ITZY, TXT, CORTIS, NMIXX. Ashin 33."）✓。

## 4. Build-12 新填事實逐項公開來源新核實 ✓

- **壁球決賽**（PSA 官網、香港公開賽官網，12 月 6 日決賽夜）：女單 ElSherbini 3–2 El Hammamy（3-11, 8-11, 11-6, 11-4, 11-6），男單 Asal 3–0 Coll（11-9, 11-6, 11-5）✓。本版譯名艾舒比妮／阿薩爾／柯爾與核心及 round 3 已定譯名一致（體路另譯舒雅賓妮／化亞素／保高爾為不同譯法，非本版錯誤）。
- **TPBL 12 月 6 日**（TSNA、d6star、Stadiro）：海神 109–107 夢想家，蘇文儒終場前 0.2 秒準絕殺，海神 4 連勝 ✓；攻城獅 87–78 特攻，陳力生 20 分，主場二連勝 ✓。
- **AAA Day 2**（Soompi、MyDramaList，12 月 6 日高雄）：TXT 年度歌手、 CORTIS 年度歌曲＋音樂先鋒（兩座大賞）、NMIXX 年度舞台、朴志訓年度演員、金裕貞年度女演員、邊佑錫年度男演員 ✓。Day 1 寫法（ATEEZ、RIIZE、ITZY、金宣虎、高允真）與 round 3 已驗一致 ✓。
- **阿信 12 月 6 日個人演唱會**（KKBox 歌單頁、PTT 歌單）：33 首歌曲、兩次安可（一安、二安），19:00 台北小巨蛋 ✓。歌單編號 34 項中有三組 medley 併計為一首，KKBox 自計 33 首，與本版一致 ✓。
- **天氣 19–20°C**：CWA 12 月 6 日 23:00 預報為填入來源；獨立現查 weather.com 台北十日預報：12/10 低溫 19°C、12/11 低溫 20°C、12/12 低溫 20°C——「早晚19到20°C」成立；17°C 只出現在 12 月 15 日之後的低溫，不屬 12 月 10–12 日窗口 ✓。12 月 13 日白天：CWA 預報 19–25°C，現查 19–27°C，屬預報正常漂移，非缺陷。
- **Stray Kids 門票還在賣**（見 §5 單列）：新查證據支持本版寫法，附一項已裁決的舊反證與一項限制，見下。

## 5. Stray Kids 台北場門票：新查證據支持「門票還在賣」✓（附註）

- **新查（2026-12-07 06:17–06:18 UTC，今日新鮮）**：Live Nation 台灣官網 Stray Kids 頁面，12 月 12 日（週六）台北大巨蛋場次仍掛「尋找票券」連結；同一頁的曼谷場（1 月 16 日）明確標「售罄」——同一系統會標售罄，台北場未標，即仍有票可尋。Live Nation 香港站同頁同樣顯示台北場「尋找門票」。
- **次新證據**：Encore Taiwan 指南（今日新抓）明載「tixCraft showed tickets still on sale when read on 5 Dec 2026 at 22:37 Taiwan time」。
- **舊反證（已裁決，不成立）**：kakiout.com 寫 "Sold out as of 27 Nov 2026"，全類別售罄——該站 11 月 27 日的舊讀數，被 12 月 5 日 tixCraft 直讀與今日 Live Nation 頁面狀態兩項更新的獨立證據推翻（可能為退票釋出或該站誤讀）。Dcard 近 14 小時內的求票帖屬正常需求，不構成售罄證據。
- **限制**：tixCraft 官方頁（`tixcraft.com/activity/detail/26_straykids`）本次與 sync agent 同樣返回 HTTP 401，無法直接讀取；門票狀態逐日可變，若出刊日晚於今日，建議出版前以瀏覽器再查一次。不列為問題。

## 6. 時態一致性專項（M1 教訓）✓

- 掃查「今晚開打／待續／待補／今晚／明天／將在／即將」：**0 命中**。12 月 6 日兩場 TPBL、壁球決賽、AAA Day 2、阿信演唱會皆已改為結果寫法，主文指引句（「壁球決賽的情況，請見右邊的賽果框」「得獎名單請見右邊的現場框」「現場情況請見右邊的現場框」）指向已填滿的框 ✓。
- 僅存的未來式皆屬真正的未來事件：P6 時間軸「TPBL本週四場開打」（12/12–13）、HBL 提醒「本週還沒開打，下週見」（12/14 起）、下期預告「HBL複賽新竹開打」；Stray Kids 12 月 12 日開唱「門票還在賣」為未來場次的現況描述 ✓。
- P5 主文「12月6日（週日）晚上7點在台北小巨蛋」為中性時間地點陳述、無未來標記，緊接「現場情況請見右邊的現場框」指向已填結果，與 12 月 5 日四場的既有寫法一致，不構成 M1 類缺陷。

## 7. 全量校對：150 題重推——除 fix5 三鍵外與 round 3 已驗值全同

- 題量／編號：1–150 連續無缺（`p8.py extract` 150/150 印證）；按版 P1 10／P2 18／P3 18／P4 18／P5 18／P6 18／P7 12／P8 38；級別 A2 44／B1 74／B2 32；題型 單選 67／完成句子 54／配對 16／完形單選 12／寫作 1（`run.py` TOTAL 150，見 §8）。
- 與 round 3 記錄逐鍵比對：僅 **Q29 B→A、Q38 4→3、Q119 C→A**（fix5，預期）與 Q150 提取鍵記法差異（寫作題，鍵為 ✓，非變更）不同；其餘 146 鍵全同。
- 本輪新核的題幹（sync12 改動所及）：P1 Q1–10 逐題核對正文（Q8 已改指 AAA：「AAA兩天的門票已經___。」鍵 賣完 ✓）；P4 Q47–64 逐題核對賽程表／排名／時間軸（Q47 C、Q48 A、Q49 C、Q50 B、Q51 C、Q52 A、Q53 特攻、Q54 國王、Q55 戰神、Q56 1、Q57 6、Q58 西貢、Q59 C、Q60 B、Q61–64 a/b/c/d ✓）；P5 Q65–78 逐題核對（Q65 A、Q66 B、Q67 C、Q68 B、Q69 A、Q70 C、Q71 大巨蛋、Q72 飛行日、Q73 亞巡、Q74 沐光公園、Q75 10、Q76 246、Q77 B、Q78 C、Q79–82 a/b/c/d ✓）；P7 Q106 已改指 AAA（「AAA兩天的門票怎麼樣？」鍵 B ✓）；P8 Q114 改指 AAA（「AAA兩天的門票已經賣完了。」鍵 B 對 ✓）；P8 Q143 干擾項 A 已改為「AAA頒獎典禮」（鍵仍 C 耶誕城演唱會 ✓，AAA 是 12 月 5–6 日高雄活動，不可能是 12 日晚阿明的行程）；P8 Q138「《雙囍》得了___項，與《功夫》並列本屆最多」鍵 3 ✓。
- 算術逐題重算（與 round 2/3 同值）：Q23 31−17=14、Q24 9:10→9:00 提早 10 分鐘、Q41/Q120 菊展 11/27–30（4 天）＋12 月 13 天＝17 天、Q42 22−12=10、Q60/Q86 12/11→12/13 隔 2 天、Q77 6,880−2,880=4,000、Q78 980×2=1,960、Q84 12/7→12/8 隔 1 天、Q126 12/7→12/13 隔 6 天、Q10/Q100/Q138 耶誕城 11/13–30（18 天）＋12/1–27（27 天）＝45 天 ✓。
- P7 本週金句 8 句經 `checks.py` 驗證每句恰出現 2 次（正文＋P7），頁碼標注正確 ✓。P8 範文獨立重計非空白字符 **147**，與答案注「(147 characters)」一致 ✓。
- 跨版一致：同題重現處鍵一致（Q47＝Q125、Q41＝Q120、Q93＝Q110＝Q135、Q95＝Q112＝Q136、Q103＝Q131、Q105＝Q129）；P1 側欄、P4 賽程小表、P6 時間軸、P8 大測驗四處賽程表述一致 ✓。
- 日期星期（`date -d`，Asia/Taipei）：12/5 週六、12/6 週日、12/7 週一、12/8 週二、12/9 週三、12/10 週四、12/11 週五、12/12 週六、12/13 週日、12/14 週一、12/19 週六、12/20 週日、12/27 週日、2025-12-19 週五、2027-01-05 週二——全部與刊載一致 ✓。農曆 12 月 7 日為丙午年十月廿九（與 round 1/2 同）✓。

## 8. 講解層專項

- **P8 簡析**：150/150 條答案注皆有印刷，逐條讀完，全部為英文、與題幹／選項／答案鍵一致，無錯位、無漏譯、無中文解釋句殘留；CJK 掃描僅見答案鍵本身與引用的中文標題 ✓。P1–P7 全部 Notes／練習說明／框副標皆為英文，與中文正文逐句對照無錯譯、無漏譯、無新事實 ✓。
- **Freeze diff `--strict-cjk` 裁決（rc=1，PASS）**：新增 CJK 共 15 字，全為「英／語」（p1 4、p2 2、p3 2、p4 2、p5 1、p6 2、p7 1、p8 1），來自每頁頁腳徽章「繁體中文正文　英語講解」（讀者語名必須以中文標示，fan-out 家具）；新增拉丁字串 337 條皆為翻譯後的講解層本身，本輪逐條掃過，無超出中文正文的新事實（P1「tickets are still on sale」、P5「Ashin 33」、P8 各注皆與正文對應）。Round 3 的 P3「的」重排碎片已隨重渲染消失。**無任何新增中文詞彙。**
- **SIMP_ONLY_HITS []**；擴大簡體獨用字表掃描 SVG 全文與 `.text.md` 皆零命中 ✓。
- P7 下期預告正文、P4 HBL 提醒無英文 gloss：按設計（中文核心內容，非講解層），兄弟版同式，非漏譯（round 1 已核）✓。
- P7 完售英文釋例已隨 sync12 改指 AAA（"The AAA's 100,000 tickets for two days are sold out"），與 Q8/Q106/Q114 一致——此即 P7 SVG 相較 build-11 變動的原因 ✓。
- ABSTRACT.txt：單行、無 ASCII 雙引號、含刊名／目標語／A2–B2／150 題與本期關鍵詞，未寫門票狀態，不受 sync12 影響 ✓。

## 9. 機械門禁獨立重跑——全綠（除已裁決的 freeze diff rc=1）

| 門禁 | 結果 | 日誌（`hidden_files/w50/scratch-zh-tw-en-round4-dec06/`） |
|---|---|---|
| `run.py`（scratch 副本） | **TOTAL 150** rc=0；A2 44／B1 74／B2 32；按版 10/18/18/18/18/18/12/38；單選 67／完成句子 54／配對 16／完形單選 12／寫作 1 | `run.log` |
| `checks.py` | **PASS** rc=0（8 句 P7 金句各恰 2 次；SIMP_ONLY_HITS []；P4 時間軸點位 [779.75, 1371.5]；P6 時間軸點位精確） | `checks.log` |
| `freeze.py baseline` | **8/8** byte-identical rc=0（scratch 副本重跑） | `freeze-baseline.log`、`freeze-r4/` |
| `freeze.py diff --strict-cjk` vs core build-12 | rc=1 — **已裁決 PASS**（見 §8；新增 CJK 僅 15 字，皆 英／語 徽章字） | `freeze-diff.log`、`freeze-diff.json` |
| `p8.py extract --total 150` | **150/150** rc=0；鍵 29=A、38=3、46=d、119=A | `p8-extract.log`、`p8-extract.json` |
| `p8.py compare` vs 核心 build-12 | **CLEAN，keydiff=[]**；missing=[]、extra=0 | `p8-compare.log`、`p8-compare.json` |
| `occlusion_audit.py` | rc=0，**0 flags**（自檢通過，6 類 planted 標記全部觸發） | `occlusion.log`、`occlusion.json`、`occlusion-selftest.log` |
| `boxtitle_check.py` | **0 DEFECT**，0 OBSERVE（53 titles、768 body lines） | `boxtitle.log`、`boxtitle/` |
| `spill_sweep.py` | **0 SPILL**，156 OBSERVE（39 boxes）rc=0 | `spill.log`、`spill/` |
| print/web 文字層（pdftotext -layout） | **位元組相同**（各 115,534 B） | `print-plain.txt`、`web-plain.txt` |
| 每頁最小字號（PyMuPDF，print＝web） | P1 12.0 · P2 11.62 · P3 11.62 · P4 11.62 · P5 11.62 · P6 12.75 · P7 11.62 · **P8 9.75**；0 個跨頁字元低於 9.75pt | `fonts.log` |
| `.text.md` vs PDF 文字層 | 字符多重集一致，僅版式拼接差異——**無內容差異** | — |
| TO-FILL 出現次數（SVG） | **0** | — |

- 註：`occlusion_audit.py` 用 `--json`（該工具不認 `--json-dir`，與 round 3 同一誤用已避開）；`boxtitle`／`spill` 用 `--json-dir`。`run_gates.sh` 存於 scratch 目錄。
- 註：本輪曾在 scratch 副本跑 `run.py`，其輸出路徑指向原版目錄，導致 shipped SVG 被**逐字節重寫**（mtime 變為 06:23，內容不變）；事後重測 8 個 SVG SHA 與本輪開頭實測值逐字相同，PDF／`.text.md` 未動。今後只走 `freeze.py baseline`（自帶 repoint），不再直接跑 `run.py`。

## 10. 版面目檢：8 張卡片逐版看過，無溢出／重疊／壓頁腳

- P1–P8 全部目視（`cards/*.png`，build-12 渲染，2026-12-07 01:34）：刊頭、標題、欄線、Notes 框、練習區、答案區皆完整；無文字溢出、無重疊、無壓頁腳；圖片均有出處（與 round 3 同）✓。
- P1：「Stray Kids大巨蛋開唱，門票還在賣」頭條＋主文兩處「門票還在賣」清晰；Q8「AAA兩天的門票已經___。」✓。
- P2：天氣框已填滿（「早晚19到20°C」清晰），英文 gloss 在框內，框下留邊距 ✓；「你呢？」框完整 ✓。
- P3：主文、Notes、Q29、Q38、配對 d、電影小檔六處「3項」皆清晰可見；Q29 干擾項 B. 4項、Q119 干擾項 C. 4項為選項本身，正確 ✓。
- P4：賽果框已填滿（6 項賽果＋2 項壁球冠軍＋英文 gloss），「你呢？」框正確位於賽果框下方，HBL 提醒在其下 ✓；時間軸點位僅在 12/12、12/13 ✓。
- P5：現場框已填滿（Day 1＋Day 2＋阿信 33 首），英文 gloss 在框內 ✓；Stray Kids 小檔「門票：還在賣」✓。
- P6：數字一覽「Stray Kids：台北唯一一場，門票還在賣」兩行在框內 ✓；時間軸 5 點與 checks.py 一致 ✓。
- P7：三欄詞解、診所、句式、讀者園地、金句 8 句、下期預告皆完整；Q106 AAA 門票題清晰 ✓。
- P8：150 條答案注四欄排布完整，注 29/38/46/119 的「3 awards … tied for the most」肉眼可見；範文、寫作題、頁腳皆在版心內 ✓。
- P2/P3/P5 下半版留白較多（核心 round3 已記錄為按設計），不列為問題。P2「14／度」斷行（round 3 已核）：數字完整，僅「度」字換行，可讀，不列為問題。

## 11. 未核實、無反證、不列為問題（與 round 3 §10 處理一致）

- 氣象署一個月展望數字（12/5–11 氣溫偏高、雨量接近正常；11/30–12/6 27–31°C／17–21°C）；健康幣滿 1,000 幣可用門檻；LINE Pay Money 納入 TPASS 2.0 回饋；12 月 3 日 EZ WAY 擴大健保卡驗證；RubberBand 票價 580／780／980 港元、Stray Kids 香港站座位 799–2,299 港元；HBL 賽程（男複賽 12/14–20、女預賽第二階段 12/19–27，新竹）；菊展「去年約 45 萬人次」。
- 天氣框 12 月 13 日「台北19到25°C」為 CWA 12 月 6 日 23:00 預報值；獨立現查為 19–27°C，屬預報正常漂移（見 §4）。

## 12. 結論

**定稿。** 本輪全量校對 **0 問題**：round 3 的《雙囍》問題已在 8 處落點修復（Q29=A、Q38=3、Q119=A，`p8.py compare` keydiff=[]）；build-12 三個待補框與 core build-12 逐字一致，Dec 6 賽果、壁球冠軍、AAA Day 2、阿信 33 首、天氣 19–20°C 逐項公開來源新核實無誤；Stray Kids「門票還在賣」有今日新鮮證據支持（§5）；時態專項 0 殘留；150 題全量重推無誤；機械門禁全綠（freeze diff 已裁決）；8 頁版面目視無缺陷；print/web 文字層位元組相同。

---
*門禁日誌：`~/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-zh-tw-en-round4-dec06/`（checks.log、freeze-baseline.log、freeze-diff.log/.json、p8-extract.log/.json、p8-compare.log/.json、occlusion.log/.json、occlusion-selftest.log、boxtitle.log、spill.log、fonts.log、print-plain.txt、web-plain.txt、run.log、run_gates.sh）*
