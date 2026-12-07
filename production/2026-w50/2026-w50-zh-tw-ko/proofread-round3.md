結論：未定稿 (NOT FINAL)

# W50 zh-tw-ko 校對 round 3（獨立全量，2026-12-06，build-11 sync 確認輪）

校對員與 sync 執行者不同人。只校對，未改產品、未 commit、未 push、未跑 lint、未動渲染鎖與推循環。

## §0 範圍（Scope）

- 本輪是 **POST-SYNC 確認輪**：round 2 是 pre-sync 產品的 FINAL；本輪驗 build-11 sync（2026-12-06 12:21–12:28 UTC 渲染）是否正確填入、round-2 已確認項是否未變、《雙囍》是否與現行 core 一致。
- **不在範圍內（非缺陷）**：12月6日晚間項目（TPBL 12/6 兩場賽果、壁球冠軍、阿信 12/6 演唱會、AAA Day 2）仍為待填行（pending lines），按任務書由晚間 sync 填補，之後須再有一整輪全量校對。本輪發現的 blocker（§3）同樣可在晚間 sync 一併處理。
- 判定標準：本輪範圍內零問題才算 FINAL。本輪有 **1 個 blocker**，故未定稿。

## §1 產品（校對首尾各測一次，SHA 與任務書一致）

| 產品 | 字節 | SHA-256（開工 / 終測，一致） |
|---|---|---|
| print `Lucerna-VOL7-zh-tw-ko.pdf` | 10,563,945 | `9fcfd8509a2471c9b22dece6c4c15a1ed7ebe34e0557dad697fec9cdec1bfbd9` |
| web `Lucerna-VOL7-zh-tw-ko-web.pdf` | 2,005,375 | `14af4da66c35c5988d39b551f09058a95a95ae8e5740d5eca4ccf3a4a6635f40` |
| `2026-w50-zh-tw-ko.text.md` | 61,559 | `d81d8ad8ad84a7e2cee53b76c742a1bbdb67921b28ee0c4aa23d5a188b6530d2` |

## §2 Blocker：1 個

### F1 — Stray Kids 台北場「門票已經全部賣完」與最新直接證據矛盾，3 道題鍵連帶受影響

- **位置**：P1 頭條段「門票已經全部賣完」、P1 Stray Kids 段同句、P5 正文「門票已經全部賣完」、P5「Stray Kids小檔」門票欄同句、P6「數字一覽」Stray Kids 欄「門票賣完」；題目 Q8（填空「賣完」）、Q106（B 全部賣完了）、Q114（B 對）。
- **證據（2026-12-06 新鮮檢索，兩處獨立來源一致）**：
  1. 鏡週刊 2026-12-03（經 findkizashi 引用）：「STAY快搶票 Stray Kids大巨蛋今少量釋票」——12月3日官方少量釋票。
  2. Encore Taiwan（獨立演唱會指南，直接讀取 tixCraft 官方售票頁）：「tixCraft showed tickets still on sale when read on 5 Dec 2026 at 22:37 Taiwan time」（本輪以 browser.open 於 2026-12-06 13:16 UTC 重讀該頁，原文仍在）。tixCraft 官方頁直接嘗試開啟回 401，無法再驗，但該指南的讀數有明確時間戳。
  3. Live Nation Taiwan 活動頁至今仍顯示「尋找票券」（可點進購票流程），與「全部賣完」不符。
- **來龍去脈**：該句寫於 11 月底，當時為真（linego 2026-11-26；kakiout「Sold out as of 27 Nov 2026」）。12月3日少量釋票後，截至 12月5日 22:37 官方仍有票在售。Round 2 已將此列為 O1，明確安排「於 12/6 填補輪復核並修正」；sync 執行記錄（SYNC-LOG.md）未提及此項，未做復核。
- **為什麼是 blocker 不是觀察**：Q8、Q106、Q114 三道題的鍵直接建在該句上；若官方仍在售票，鍵即為錯。且「全部賣完」是絕對表述，少量釋票即足以推翻。
- **修法建議（晚間 sync 做）**：晚間 sync 時直讀 tixCraft 官方頁再定：
  - 若屆時仍有票：正文五處改為實情（如「門票一度賣完，12月3日少量釋票」），Q8 答案改為釋票後實情、Q106 鍵改為與新表述一致的選項（須同步改題面或選項，不能只改鍵）、Q114 題面改為可驗的新表述（如「Stray Kids 台北場門票 12 月 3 日少量釋票」對/錯）；P6 數字一覽同步改。
  - 若屆時已再度售完：保留原句，附 tixCraft 讀數與時間戳為證。
  - 改源 → 整期重渲染 → 晚間填補後再做一整輪全量校對（SOP §8；任務書已要求）。

## §3 Sync 驗證（build-11 填入內容，全部以 2026-12-06 新鮮來源重驗通過）

- **P2 天氣框**：12/7–8 台北白天 30°C 以上（weather.com 台北 10 日預報：12/7 高 32°C、12/8 高 30°C）；12/8 晚鋒面接近、12/9 鋒面通過、東北季風增強、北部轉涼（12/9 陣雨、高 25°C、ENE 風）；12/10–12 台北白天 21–23°C、早晚 17–20°C（預報高 22/22/23°C、低 19/19/20°C）；13 日降雨機率提高（雨 50–60%，高於 12/7–8 的 10–20%）。韓語 gloss 內容一致（見 §8 O5 小注）。
- **P4 賽果框**：國王 104–99 戰神（12/2，Sportradar/Flashscore）；國王 98–79 特攻（12/4，Flashscore）；海神 143–102 雲豹（12/5，TSNA/緯來：半場 84 分、全場 143 分雙破聯盟紀錄，原紀錄 133 分）；攻城獅加時 96–92 勝戰神（12/5，TSNA：85:85 入延長、隊史例行賽第 100 勝）。「上週六場」= 12/2×1 + 12/4×1 + 12/5×2 + 12/6×2，數目一致；12/6 兩場賽程與 fixtures 一致（海神–夢想家、攻城獅–特攻），留待填。
- **P4 壁球決賽待填行**：女單艾舒比妮（Nour El Sherbini）對艾哈瑪美（Hania El Hammamy）、男單阿薩爾（Mostafa Asal）對高爾（Paul Coll）、今晚 5 點 30 分開打——與 PSA 官方決賽預告逐字相符（女單先打 17:30，男單隨後）。冠軍本身按範圍留待晚間填，不列問題。
- **P5 現場框**：劉若英小巨蛋唱了 3 小時、27 首歌、4 年 53 城 112 場（KKBOX 歌單「27 首歌曲」「歷時4年 世界3大洲 53城市 112場飛行」；18:30–21:30=3 小時）；JANNABI 北流最終站唱了《淚橋》（YouTube 261205 現場錄像標題；KKTIX：亞巡最終站 12/5 18:00）；Stray Kids 香港站 30 首歌、安可兩次、8 人全員（note.com setlist：30 songs with two encores, all eight members；票價 HK$799–2,299 與正文一致）；RubberBand 西九 3 小時、29 首歌、安可兩次、6 號唱了《夢之延續》（KKBOX rundown「29 首歌曲」；娛壹「連兩次 encore 共 29 首歌」；明周：6 號主唱在第二次 encore 重唱《夢之延續》；Viu1 標題亦稱「兩 Encore」，其文案內「3度Encore」一詞與多家來源不合，多數證據支持兩次）。AAA Day 1 大賞 ATEEZ（年度專輯）、RIIZE（年度舞台）、ITZY（年度音樂偶像）、影帝金宣虎、影后高允真（beautipin/STARNEWS）；高允真一人三獎（Asia Celebrity + Best Couple + 女主角）；告五人得獎（Inspiring Choice）；第二天得獎待續與 beautipin「第二天得獎者將在 12 月 6 日後補上」一致。
- **《雙囍》core 修訂**：P3 正文、Q29（A）、Q38（3）、Q119（A）、配對 d、電影小檔均為「3項，與《功夫》並列本屆最多」，與 core build 11 一致（p8 compare CLEAN，keydiff=[]；金馬 63 官方得獎標示：雙囍 導演／男主角／剪輯 3 座，功夫 視覺效果／造型／動作 3 座）。
- **Round-2 已確認項未變**：F1（P7 生詞欄 聖誕／市集／燈飾／熱紅酒，Q101 燈飾／Q103 熱紅酒可推出）與 F2（6 處 NT$，SVG 無「數字+원」）均在；SVG 變更範圍僅 p2/p4/p5（與 KIT 一致），其餘五頁逐字節相同（freeze baseline 8/8）。
- **待填行完整**：P4「12月6日：海神對夢想家，今晚開打」「12月6日：攻城獅對特攻，今晚開打」「壁球決賽今晚5點30分開打」+ 決賽對陣；P5「AAA第二天得獎待續，阿信今晚台北小巨蛋開唱」均在；TO-FILL 出現 0 次 = core 0 次（已填完，僅留待填行）。

## §4 門禁獨立重跑：17 項中 16 項通過，1 項為 harness 假失敗（已閉合）

工具 `tools/venv/bin/python`，harness 沿用 round 2 的 `gates_zh_tw.py`（TO-FILL 門改為「= core 0 次」，見 §4 註）。日誌 `gates/gates-ko-round3.log`、JSON 在 scratch `gates/`：

| 門禁 | 結果 |
|---|---|
| run_log（HEAD/FLOW/BOXTITLE 0，TOTAL 150） | 通過（見 §4 註：harness 欄位初報 FAIL 為缺日誌假失敗；本輪親跑 run.py：TOTAL 150，A2 44／B1 74／B2 32，頁數 10/18/18/18/18/18/12/38，題型 67/54/16/12/1，0 溢出，rc=0；重跑後 8 個 SVG SHA 逐字節不變） |
| `checks.py`（含 SIMP_ONLY） | PASS |
| freeze baseline | 8/8 SVG byte-identical；core SVG 未被改動 |
| freeze diff `--strict-cjk` vs core | 已記錄 + 裁定 PASS：新增 CJK 共 5,501 字、383 個不同字全為 Hangul，新增漢字 0；Latin 新增 67（皆為韓語層內英文／數字／NT$ 票價等預期內容） |
| p8 extract + compare vs core | 150/150，CLEAN，keydiff=[] |
| 單字母鍵分布 | A 28／B 26／C 25 = core |
| print==web 文字層 | 8/8 頁 posdiff=0 msdiff=0（P1 162 · P2 247 · P3 244 · P4 258 · P5 296 · P6 236 · P7 266 · P8 964）；pdftotext print 53,711 B／web 53,712 B（差 1 個尾換行，符 core 前例）；另 `pdftotext -layout` 兩版逐字節相同 |
| P8 最小字號 | min 9.75pt，median 9.75pt，1,059 spans；各頁最小值 ≥9.75pt（P1 12.0 · P2–P5/P7 11.62 · P6 12.75 · P8 9.75，print/web 相同） |
| P8 level chips | A2 8／B1 20／B2 10 = core |
| §1.1 SVG audit | off-palette 0，無 gold，0 stroked rects，VOL.7 計數 10 = core，paper #fbfaf6 在，footer middle-dot 0 |
| spill_sweep／occlusion | 0／0 flags（core 0，NEW vs core 0） |
| boxtitle | 0 DEFECT／0 OBSERVE |
| TO-FILL | 0 = core 0 |
| `.text.md` vs SVG | CJK+Hangul 多重集完全一致（md-only 0，svg-only 0，以 `<text>` 元素計；粗比對多出的「三色蛾」3 字是 SVG `<title>` 內的 logo 標題，非可見文字，core 同款） |

§4 註：harness 的 run_log_clean 門讀 round-3 scratch 下的 `run-ko.log`，該文件本輪初次跑時不存在（round 2 的 harness 是從舊 scratch 拷來的日誌），故 TOTAL150=False。已在本輪親跑 `run.py` 補日誌（`run-ko.log`，rc=0，TOTAL 150，0 溢出），並驗重跑後 SVG SHA 不變。產品本身無問題。

## §5 150 題逐項重驗：除 F1 連帶的 3 題外全部通過

- 全文以 `pdftotext -layout` 逐頁讀完（P1–P8）；registry 重推 TOTAL 150，題號 1–150 連續；級別／頁數／題型分布見 §4。
- 每題鍵均從題干＋正文重推，與印刷鍵一致，包括：Q29/Q119 A（3 項）；Q38 3；Q41 B（11/27–30 為 4 天＋12 月 13 天 = 17 天）；Q87 B；Q101 燈飾／Q103 熱紅酒（可從 P7 生詞欄推出）；Q122/Q148 A（零股 9:00 開盤）；Q126 C（12/7→12/13 隔 6 天）；Q60/Q84/Q86 日間距（2／1／2 天）；Q150 範文實測 147 字（含標點，與 P8 註「147字」一致）。
- 算術全驗：6,880−2,880=4,000；980×2=1,960；22−12=10；11/27–12/13=17 天；11/13–12/27=45 天。
- 日期星期複核（Asia/Taipei）：12/5 週六、12/6 週日、12/7 週一、12/8 週二、12/11 週五、12/12 週六、12/13 週日，均與正文一致。
- Registry 與 p8-extract 鍵唯一差異為 Q150（開放寫作題：registry `(開放題，範文如下)` vs p8 `✓`），屬預期表示差異，非缺陷。
- 唯一例外：Q8、Q106、Q114 的鍵建在 F1 的售完表述上（見 §2）。

## §6 八頁逐張目檢：全部乾淨

渲染 PNG（build-11 渲染）逐張看過：P1–P8 均無截斷、無重疊、無缺圖、無版外英文（家具除外）、無頁腳侵入。P2 天氣框、P4 賽果框（含下移的「你呢？」框與 HBL 提醒）、P5 現場框三處填入內容均在框內，韓語 gloss 無溢出；P7「燈飾」斷行可讀（O4 延續）；P8 答案區四欄排滿無溢出。目檢記錄見 scratch `visual-notes.md`（本輪要點：P2 天氣框 gloss 末行距框底有餘量；P4 賽果框 gloss 3 行在框內；P5 現場框 gloss 3 行在框內）。

## §7 其餘一致性核查

- **紅線掃描**：全文檢索國際政治關鍵詞（烏克蘭／俄羅斯／以色列／加沙／戰爭／地緣／外交／台海／兩岸／統一／獨立等），唯一命中「獨立」為「韓國獨立搖滾 JANNABI」，非政治。無國際政治內容。
- **韓語層中文殘留**：新增漢字 0（freeze diff）；韓語層中漢字均為有意保留的中文詞形括注（聖誕／市集／燈飾／熱紅酒、專有名詞、題目引用句）或 core 已有詞，無 stray 中文。
- **簡體字掃描**：SIMP_ONLY 0 命中（checks.py PASS）。
- **ABSTRACT.txt**：331 字節，韓語，無 ASCII 引號，內容與本期一致（未變）。
- **P7 金句**：8 句均摘自本期正文（「盧廣仲和玖壹壹壓軸登場」P1；「菊展12月13日閉幕」P3；餘見 P7 頁碼標註，均核對無誤）。
- **下期預告**：德國聖誕市集桃園場、HBL 複賽新竹、台中耶誕嘉年華，留待 VOL.8 核對（SOP §10）。
- **12/12–13 TPBL 賽程**：與 fixtures 一致（12/12 14:30 特攻–雲豹、17:00 夢想家–國王；12/13 14:30 特攻–海神、17:00 夢想家–戰神）。

## §8 觀察項（非阻擋）

- **O2（round 1/2 延續）**：燈光秀開始時間維持 18:00（HKTB 官方：18:00–23:00，每 30 分鐘一場）；僅一處次級來源稱 19:00。不改。
- **O3（round 2 延續 + 新注）**：菊展數量單位。正文與 Q39 用「約 13 萬盆」；官方／媒體表述為「超過 13 萬株」。數字 13 萬無誤，僅單位口徑不同。新注：P8 Q39 鍵注韓語寫「약 13만 송이의 국화」（송이≈株），與中文題面的「盆」單位不一致——鍵注與題面單位宜統一，建議晚間 sync 時將鍵注改為與「盆」對應的寫法（如「약 13만 화분의 국화」或沿用「盆」字），或正文改「株」；不改不影響作答，僅記一筆。
- **O4（round 2 延續）**：P7「燈飾」斷行（燈 行末／飾 下行首），可讀，屬正常 CJK 斷行，不改。
- **O5（新增）**：P2 天氣框韓語 gloss 兩處小注：(a)「타이베이는 30°C를 넘는다」（超過 30°C）比中文「30°C以上」略強，12/8 預報高溫恰為 30°C；(b) gloss 省略「12月8日晚上鋒面接近」與「早晚17到20°C」，屬摘要壓縮，可接受。建議晚間 sync 時把 (a) 改為「30°C 이상」一詞之改；(b) 不必補。
- **O6（新增）**：P5 現場框「6號唱了《夢之延續》」——「6號」指 RubberBand 主唱 6 號（明周證實），不是 12月6日；但在無主語說明的短句裡，學習者易誤讀為日期。建議晚間 sync 時改為「主唱6號唱了《夢之延續》」，零風險澄清。

## §9 晚間 sync 待辦（供協調員）

1. 填 12/6 晚間項目（TPBL 兩場賽果、壁球冠軍、阿信、AAA Day 2）——既定。
2. 處理 F1：直讀 tixCraft 官方頁定售完狀態，按 §2 修法改五處正文 + Q8/Q106/Q114（題面或鍵，視新表述而定）+ P6 數字一覽。
3. 順手處理 O3（Q39 鍵注單位）、O5(a)（30°C 이상）、O6（主唱6號）三處一詞之改——皆為文字層小改，不動版式。
4. 改源 → 整期重渲染 → **再派一整輪全量校對**（SOP §8），零問題才算定稿。

工作日誌：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-zh-tw-ko-round3/`（`gates/gates-ko-round3.log`、`gates/`、`run-ko.log`、`svg-text-dump.txt`、`print-text.txt`、`visual-notes.md`）。
