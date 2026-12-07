結論：定稿 (FINAL) —— 0 項問題，2 項非阻塞觀察（§7）

- **版次：** 2026-w50-zh-tw-ja（VOL.7，刊期 2026-12-07–2026-12-13）
- **校對員：** 獨立校對（非同步員、非 round 2 校對員）
- **校對日期：** 2026-12-07（EST）
- **同步基準：** core-zh-tw build 12（2026-12-07 00:41 UTC 填補；core print `dcf10a21…932c5b`，實測一致）
- **校對方法：** 依 SOP §8。門禁獨立重跑（round-2 版 gate 腳本拷貝至本人工作目錄，tofill 期望按 round-2 註記改為「與 core 相同」）；150 題以 registry + AST 抽取 ex()/match_set() + P8 印出答案三方比對；事實以外部來源獨立複核（CWA、TPBL、PSA、AAA、阿信歌單、票務）；7 張改動卡逐張目檢（p3 SVG 逐字節未動，不重看）；freeze CJK 差分按 KIT build-10/11 方法以 ja adjudicator 獨立重跑。
- **工作目錄：** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-zh-tw-ja-round3-dec06/`
- **問題：0 項。** Round-2 唯一問題（P2 天氣框「早晚17到20°C」）已修復並在全部層面驗證（§2）。其餘全部通過。

## §1 產品實測（校對開始前先核 SHA，全部與任務所給一致）

| 產品 | 大小 | SHA-256（實測） |
|---|---|---|
| 印刷 PDF `Lucerna-VOL7-zh-tw-ja.pdf` | 13,424,112 B | `5feee1d1f078bd4c675a9e62f5d434f68e5cb6d33957109413f176e64308bc16` |
| 網頁 PDF `Lucerna-VOL7-zh-tw-ja-web.pdf` | 2,286,755 B | `c8aaeefc95cd63406a731ec91e2dd67b0e1240b84c30fad0f5b3302b6ee9fa97` |
| 文字檔 `2026-w50-zh-tw-ja.text.md` | 59,143 B | `12f59c6b40a66b74bf7bbc2c2f7961424c5c14694316386333fa2e733b81ef16` |

Core build 12 印刷 PDF 實測 `dcf10a2112735762ce6c47563374e62b4342e3e26fa63ccff41c15d8bd932c5b`，與任務所給一致。

## §2 Round-2 問題修復驗證（P2 天氣框 17→19°C）

- **源碼：** `content12.py:210` 為「12月10日到12日台北白天21到23°C，**早晚19到20°C**，北部、東半部有短暫雨。13日季風減弱、氣溫回升，台北19到25°C，多雲短暫雨。」與 core build 12 `content12.py:210` 逐字相同 ✓。
- **SVG / PDF / text.md：** p2-life.svg 已含修復後文字；print/web 文字層 0 差異（§3）；text.md 空白正規化後含「早晚19到20」，「17到20」出現 0 次 ✓。
- **其餘 17°C 未動：** `content12.py:126/134/164/171/196` 的 17°C（11月30日–12月6日當週西半部早晚 17–21°C、31−17＝14 溫差題）皆為正確數字，未被改動 ✓。另核：13 日細化（季風減弱、台北 19–25°C、多雲短暫雨）與 CWA 12 月 6 日 17:00 更新版一致 ✓；日語 gloss「台北は32°Cまで上がる」與 CWA 台北 12/7 高溫 32°C 一致 ✓。

## §3 門禁重跑結果：17/17 通過

獨立重跑 `gates_zh_tw3.py ja`（repo venv），輸出見工作目錄 `gates/`（`gates-run3.log`）：

| 門 | 結果 |
|---|---|
| run_log_clean（HEAD 0 / FLOW 0 / BOXTITLE 0 / TOTAL 150） | PASS（build-copy 補跑 `run.py`，TOTAL 150，A2 44 / B1 74 / B2 32，按頁 10/18/18/18/18/18/12/38，按型 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1） |
| checks.py | PASS — CHECKS PASS |
| p8 extract 150/150 | PASS |
| p8 compare vs core | CLEAN，keydiff=[] |
| p8 key 分布與 core 相同（單字母 79：A 28 / B 26 / C 25） | PASS |
| freeze repro 8/8 byte-identical | PASS |
| freeze diff 已記錄（見 §4 手動審定） | 記錄（added CJK 4362，Latin 38） |
| print/web text 8/8 頁 posdiff=0 msdiff=0（P1 149/149、P2 228/228、P3 225/225、P4 233/233、P5 264/264、P6 218/218、P7 204/204、P8 908/908） | PASS |
| pdftotext print 52,882 B / web 52,883 B（僅差 1 個尾換行，與前例相同） | PASS |
| P8 答案區最小字體 9.75pt、中位 9.75pt、885 spans | PASS |
| 每頁最小字體 print=web（P1 12.0、P2–P5/P7 11.62、P6 12.75、P8 9.75） | PASS |
| P8 level chips core=edition（A2 8、B1 20、B2 10） | PASS |
| §1.1 SVG 審計（off-palette {}、無金色、0 描邊矩形、VOL.7 ×10 = core、paper fills 8、footer dot 0） | PASS |
| spill_sweep 0 SPILLs | PASS |
| occlusion：core 0 flags、NEW vs core 0 | PASS |
| boxtitle 0 defects、0 observe | PASS |
| tofill_count：TO-FILL 出現 0 次 = core 0 次 | PASS（期望已按 round-2 註記改為「與 core 相同」；build 12 的 core 本身已無 TO-FILL） |

## §4 Freeze `--strict-cjk` ja 審定（KIT build-10/11 方法，獨立重跑 adjudicator）

- 獨立重跑 sync  scratch 的 `ja_adjudicate12.py`（rc=0，`ja-adjudicate-rerun.log`）：**PASS**。
- 新增 CJK **4,362 = 假名 3,157 + 漢字 990 + 標點 208 + 其他 7**（全角 ～ ＝ ＋；與門禁 freeze diff 的 4,362 及 sync log 逐項一致）。前列皆為假名助詞（は 257、の 181、ー 174、で 126、ス 101）——無疑是日語。
- Curated SIMP_ONLY 清單命中僅 **万今会国学来**（万×10、今×25、会×14、国×3、学×3、来×5），六字皆為標準日語漢字；**delta（added-set 減 pre-sync 來源）為 none**——無簡體中文串混入。
- 新 kanji（不在 pre-sync 日語來源與 core 者）：僅 **販**（販売中，標準日語）。
- 新增拉丁 38 個，皆為日語文本內的片段（Stray Kids、22m、12m、MRT、TPBL、AAA、VOL.8、鍵算術行）。
- **結論：無簡體中文洩漏；審定成立。**

## §5 同步驗證（三框填補逐字對 core build 12）

- **P2 天氣框：** 中文段與 core 逐字相同（僅框標題為日語「今週の天気」）；框高 480（core 480）✓；日語 gloss 內容與中文框一致。
- **P4 賽果框：** 12 條中文填補行與 core 逐字相同（僅框標題為日語）；框高 932（core 932）✓；「你呢？」框 + HBL 註下移 62px（888→950）與 core 一致 ✓；日語 gloss 內容一致。
- **P5 現場框：** 5 條中文填補行與 core 逐字相同；框高 731（core 705，日語 gloss 較長所致，KIT 已說明——實為中文摘要行，見 §7 觀察 1）✓。
- **build-11→12 其餘改動（diff 核對）：** P1/P5/P6 票務狀態由「賣完」改為「門票還在賣」（標題、正文、gloss、檔案框、數字一覽框皆一致）；P7 填空 + 單選 + P8 完形由 Stray Kids 改指 AAA（鍵不變，皆為 B）；P6 數字一覽票務行換行 2 行；P7 金句 gloss 擴充。皆與 KIT 所述一致，無未說明改動。

## §6 事實核查（外部來源獨立複核，2026-12-07）

### §6.1 P4 賽果（12 月 6 日，build 12 新增）
- 海神 109–107 夢想家、蘇文儒 0.2 秒準絕殺、海神 4 連勝 ✓（TSNA 12/6 17:36；Stadiro 109–107）。
- 攻城獅 87–78 特攻、陳力生 20 分、主場二連勝 ✓（Stadiumo 87:78 終場；D6star 標題「攻城獅主場二連勝！陳力生轟20分」）。
- 壁球香港公開賽決賽：男單 **阿薩爾 3–0 勝柯爾**（11-9、11-6、11-5）、女單 **艾舒比妮 3–2 勝艾哈瑪美**（3-11、8-11、11-6、11-4、11-6）✓（PSA 官網決賽報導 + 賽果表；「柯爾」為 Paul Coll 正確譯名，build 11 待填行的「高爾」已改正）。

### §6.2 P5 現場（12 月 6 日，build 12 新增）
- AAA 第二天大賞：TXT（Artist of the Year）、CORTIS 兩項（Music Frontier + Song of the Year）、NMIXX（Performance of the Year）；演員大賞朴志訓、金裕貞（Best Actress）、邊佑錫（Best Actor）✓（Soompi Day-2 得獎名單；MyDramaList 交叉確認）。
- 阿信首場個人演唱會 12 月 6 日 19:00 台北小巨蛋、**33 首歌、安可兩次** ✓（KKBOX 歌單「33 首歌曲」；PTT 現場歌單一安 + 二安）。

### §6.3 Stray Kids 門票「還在賣」（獨立新查，見任務要求）
- **直接讀取 tixCraft 官方頁失敗：** `https://tixcraft.com/activity/detail/26_straykids` 回 HTTP 401（與 sync agent 相同；依指示未重試）。
- **最新直接證據支持「還在賣」：** 獨立指南 Encore Taiwan（2026-12-07 06:17 UTC 爬取）明載「tixCraft showed tickets still on sale when read on 5 Dec 2026 at 22:37 Taiwan time」。
- **旁證：** Live Nation Taiwan 官網（2026-12-07 06:18 UTC 爬取）12 月 12 日場次顯示「尋找票券」，非「售罄」。
- **反方證據已過時：** linego.me（11 月 26 日更新）與 kakiout.com（11 月 27 日查核）稱已售完，但兩者皆早於 12 月 5 日的直接讀取；linego 自身亦註明「有沒有釋票以拓元即時顯示為準」。最可能的解釋為開演前釋票。無 12 月 5 日之後售完的新證據。
- **結論：通過。** 限制已記錄：本次未能直接讀取 tixCraft（401）；若需當日即時確認，須由可登入瀏覽器者再查一次。

### §6.4 其餘已驗事實（round-2 已確認，本輪無變動）
- 金馬 63《雙囍》3 項與《功夫》並列最多；大雪 12/7 10:52；耶誕城 11/13–12/27 共 45 天；冬日巡禮 22 米樹、12 米火車；菊展 11/27–12/13、15 區；TPBL 12/12–13 賽程四場。P3 逐字節未動（SVG SHA 與 round 2 相同），無需重驗。

## §7 時態一致性檢查（M1 課題：結果已印出處不得再寫「即將」）

- 全源碼 grep「今晚 / 今夜 / 待續 / 待填 / TO-FILL」：0 命中（僅註釋提及已填補的 TO-FILL 槽位）。Build 11 的「今晚開打」「壁球決賽今晚開打」「AAA第二天得獎待續」「阿信今晚開唱」已全數改為賽果/得獎實錄 ✓。
- P4/P5 填補行皆為過去式（「唱了」「落幕」「安可兩次」「6號唱了」）；P5 正文「12月6日由 IVE 張員瑛和池昌旭主持」「阿信…12月6日晚上7點在台北小巨蛋」無未來標記，現場框已有對應結果 ✓；12 月 12–13 日賽事/活動仍用未來框架（「本週最忙的一天」「你最想看哪一場」），正確 ✓；HBL「本週還沒開打，下週見」正確 ✓。

**觀察 1（非阻塞）：P5 現場框 gloss 欄為中文摘要，非日語 gloss。** Build 12 的 P5 框末行（20pt 灰字）為「12月5日：劉若英27曲、JANNABI、Stray Kids 30、RubberBand 29。AAA：ATEEZ、RIIZE、ITZY、TXT、CORTIS、NMIXX。阿信33曲。」——中文，非日語；build 11 同位置為日語 gloss。P2/P4 框仍有日語 gloss。該行事實正確、為目標語中文、內容與框內五行重複（SYNC-LOG 亦註明其為名數列表）；日語讀者僅失去此一框的 gloss 輔助。不改。

**觀察 2（非阻塞）：B1 教學段一時態鬆動。** `content7.py:43`「劉若英は12月5日に《飛行日》の最終回を歌う」——12 月 5 日演唱會已結束且賽果已印於 P5，卻用現在式「歌う」；「歌った」更合過去框架。此句自 build 11 沿用，round 2 亦已讀過；無「今夜/預定」等未來標記，屬措辭鬆動而非事實錯誤。不改。

## §8 150 題逐題重推

**方法：** 版目錄拷貝至工作目錄 `build-copy/` 跑 `run.py` dump registry（150 條）；AST 抽取全部 `ex()` / `match_set()`（149 條）+ Q150 寫作題直接登記；三方比對（來源 vs registry vs P8 印出答案）。腳本見 `verify_ex3.py`。

- **題數 150，鍵 0 不符。** AST 149 條與 registry 前 149 條逐項一致（題號/級別/題型/鍵）；registry 第 150 條為寫作題（AST 無此項，直接登記——與 round 1/2 相同的已知處理）；P8 印出 150/150，僅 Q150 印「✓」對 registry「(開放題，範文如下)」（寫作題已知處理，非不符）。
- **按程度：** A2 44 / B1 74 / B2 32。**按題型：** 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1。
- **單字母鍵 79：** A 28 / B 26 / C 25，與 core 完全相同。
- **Q29 鍵 A、Q38 鍵 3、Q119 鍵 A**：來源、registry、印出答案三方一致（《雙囍》3 項；正文「得了3項，與《功夫》並列本屆最多」、配對註「金馬奨63で3冠、《功夫》と並び最多。」皆一致）。
- **P8 寫作範文 147 字**（round 2 已獨立重數；`content8.py` 範文未動）。
- **text.md 答案區：** 150 條鍵全部 present（空白正規化後逐條核對）；填補內容（天氣/賽果/現場三框中文、雙囍 3 項、Q29 A / Q38 3 / Q119 A / Q150 ✓）皆在 text.md 內。

## §9 7 張改動卡目檢（逐張讀 PNG，1950×2700 原圖縮至 780×1080 檢視）

- **P1：** 標題「Stray Kids大巨蛋開唱，門票還在賣」+ 正文 + gloss「チケットはまだ販売中」皆淨；無溢出/重疊。
- **P2：** 天氣框已填滿（中文段 + 日語 gloss，皆在框內，框高 480）；「早晚19到20°C」在框內；「你呢？」框在框內；無溢出。
- **P4：** 賽果框 12 行 + 日語 gloss 在框內；時間軸圓點僅在 12/12、12/13；「你呢？」框 + HBL 註在框內；無溢出。
- **P5：** 現場框 5 行 + 摘要行在框內；Stray Kids 小檔「門票：還在賣」在框內；AAA 段落收尾乾淨；無溢出。
- **P6：** 數字一覽「Stray Kids：台北唯一一場，門票還在賣」換行 2 行在框內；時間軸圓點在 12/7、12/8、12/11、12/12、12/13，標籤正確；無溢出。
- **P7：** B1 演唱會詞彙段已改指 AAA（「AAAは2日間で10万枚のチケットが売り切れた」）；易錯診所 3 項（阿凡達 12/19、德國市集週日 20 點、TPBL 12/11 星期五）皆為正確更正；句型框、讀者來信、金句、預告條與頁腳無干擾。
- **P8：** A–F 六區、答案四欄流暢、寫作條 + 147 字範文、註釋照片在第 4 欄、頁腳淨。
- **P3：** SVG 與 round 2 逐字節相同，未重看。

## §10 範圍聲明

- **本輪範圍：** core build-12 三框填補（P2 天氣 12/7–13 + 19–20°C 修正、P4 TPBL 12/6 賽果 + 壁球冠軍、P5 AAA 第二天 + 阿信）+ 票務狀態修正（賣完→還在賣）+ round-2 已確認項不變 + 《雙囍》3 項。以上皆已驗證。
- **不在本輪範圍：** 無待填行。TO-FILL 出現 0 次（core 亦 0 次）。

## §11 結論

**定稿（0 項問題）**

- Blocker：0 項。
- 門禁 17/17 通過、150 題 0 不符、事實核查通過、freeze CJK ja 審定通過（獨立重跑）、7 張改動卡目檢通過、print/web 文字層一致。
- 觀察 2 項（§7，非阻塞，不改）：P5 現場框 gloss 欄為中文摘要；B1 教學段「歌う」一時態鬆動。
