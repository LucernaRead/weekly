# WEEKLY-KIT — Lucerna 韓語週報 VOL.7 · 韓語擴散版（W50，讀者語：繁體中文）

刊期：2026-12-07（週一）至 2026-12-13（週日）。目標語：韓語（ko）。讀者語：繁體中文
（Chinese Traditional）。本版為 ko 核心（`production/2026-w50/core-ko/`，round4 零問題定稿，
填數前）的擴散版：韓語正文一字不動（freeze diff + freeze baseline 見 §7），講解層
（題目講解、詞彙註釋、語法點、範文點評、讀者園地說明等一切面向讀者的解釋文字）
按讀者母語繁體中文原生重寫，非機翻、非核心簡體中文講解層搬運、非簡繁互譯。
構建者自查本，不是最终定稿——最終定稿由獨立校對員複核（round1 另派）。

## 1. 規格

- 版式：8 版，4 欄，1950×2700 px/版；SOP §1.1（新聞紙 #fbfaf6、書綠 #37402f、
  橄欖 #46581f、Noto Serif CJK TC / Noto Sans CJK TC、繁體中文講解層）。刊名 Lucerna
  （韓語無冠詞，不加冠詞，SOP §1）。VOL.7（台賬 `production/volumes.json`：
  2026-W50=7，協調員分配，本構建未動）。
- 文件：`content12.py`（P1+P2）、`content34.py`（P3+P4）、`content56.py`（P5+P6）、
  `content7.py`（P7）、`content8.py`（P8）；`bslib4.py`、`svglib.py`、`run.py`、`render.py`
  複用 ko 核心構建代碼（講解層經 `scratch-ko-fanout-C/map_ko.py` 映射表替換，
  繁體中文 217 條，字形 TC；家具取 W49 ko-zh-tw 先例）。頁腳為
  「Lucerna　韓語週報 VOL.7　正文韓語　講解繁體中文」。
- 練習：實測 150 題（統一編號 1–150，註冊表生成答案）。按級別：A2 51 / B1 72 / B2 27。
  按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。按題型：
  填空 48 / 單選 52 / 配對 16 / 克漏字 13 / 造句 8 /
  句型轉換 4 / 判斷 4 / 翻譯 4 / 寫作 1（與核心一致，題型名按讀者語本地化）。
  範文 156 字（核心實測，擴散未動）。
- P8 答案最小字號：9.975 pt（SOP §1.1 下限 9.75 pt；低於 11.25 pt 目標，按 §1.1
  步驟 4 放行並記錄；與核心同值 9.975 pt）。
- 輸出：print PDF `Lucerna-VOL7-ko-zh-tw.pdf`（CairoSVG 全量渲染，8 頁）；
  web PDF `Lucerna-VOL7-ko-zh-tw-web.pdf`（`tools/webpdf.py`，文字層 50,115 字節，
  與 print PDF 文字層逐字節一致）；文本導出 `2026-w50-ko-zh-tw.text.md`（源碼導出，
  41,571 字節，含 Answers 附錄 150/150）；`ABSTRACT.txt`（繁體中文讀者版摘要，見 §9）。

## 2. 逐版內容（與核心一致；講解層為繁體中文）

- P1 頭版（A2，10 題）：「12월 11일 금요일, 네 가지 소식이 한 번에」。12-11 四件事：
  高考成績單（T1）+ 韓史考試結果 10:00（T2）+ 首爾冬季慶典開幕（T3）+ 奧克谷計劃開業
  （T10）。數字框（11 / 10 / 52 / 09:00 / 14:00）；12-07–12-13 週曆 + 來源
  （KICE · 國史編纂委員會 · 首爾市 · K 聯賽）；目錄；本週詞「성적표」；圖書館照片 +
  「바쁜 금요일」+ 簡訊框；快問（7–10）。
- P2 生活（A2，18 題）：泡菜最佳時機：江陵 12-12 / 光州 12-13（Weatheri 2026 預報，
  標注 전망일，非確定日）；推遲原因（厄爾尼諾，12-01 偏暖）；滑雪場開業
  （奧克谷 12-11 計劃、昆池岩 12 月第二週目標、伊利西安江村 11-28 / Wellihilli 12-04
  已開業）；
  聖誕市場預約（樂天城 3 輪 12-07 14:00；免費但須預約）。滑雪 + 泡菜日曆框；
  泡菜照片第 3 欄；泡菜日曆條（江陵 12-12 / 光州 12-13 / 大邱 12-06 / 釜山 2027-01-02）。
- P3 文化（A2→B1，18 題）：冬季慶典燈光步行路線（光化門 → 清溪川，燈籠節約 1.2 km，
  18:00–23:00）+ Unfold X 最後一天 12-09（主題「리얼리티 체크」，14 天，免費）+
  電影『청어』12-09 + 12 月上映表 + SeoulCon 12-29 / 敲鐘儀式 12-31 / 溜冰場 12-18 +
  聖誕市場。聖誕照片第 3 欄。
- P4 體育（B1，18 題）：K 聯賽 1 最終輪 12-05–06（Final B 比分/排名已填，見 §10；
  Final A 比分/排名、亞冠/降級留佔位框，TO-FILL #1 餘項）+ 升降級附加賽（首回合
  12-09 首爾衣戀主場、次回合 12-12 週六 14:00 光州世界盃體育場；光州 FC 對首爾衣戀——
  大邱 12-05 決賽 2-0 勝衣戀直接升級）+ 奪冠回顧 11-28
  （FC 首爾 4-1 大田，27,477 觀眾，孫政範 2 球，時隔 2016 年 10 年首冠，通算第 7 冠，
  第 33 輪已鎖定）。賽程圖：4 框（12-05 / 12-06 / 12-09 / 12-12）。足球照片第 3 欄。
- P5 青年（B1，18 題）：AAA 2026 高雄 12-05–06（人氣獎 11-05 已定，列出；大獎留佔位框，
  TO-FILL #3）+ 12 月首週回歸（EXO-KASE 12-01、IVE/ONF 12-02、Code Kunst 12-03、
  Mark 12-04——均按預定寫，TO-FILL #4）+ NMIXX 日本出道 12-09 + 名古屋 showcase
  12-12–13 + SBS 歌謠大戰 12-24–25（觀覽申請截止 12-02）。回歸日曆 + 寒假框
  （756 校抽樣，因校而異）第 3 欄；無照片。
- P6 深讀（B2，18 題）：「포근한 겨울, 왜 갑자기 추워져요?」（超強厄爾尼諾冬季展望：
  12 月偏暖 50% / 接近 40% / 偏冷 10%；1 月 40/40/20；機率是月平均，非逐日預報）+
  「수능 뒤의 시간표」（12-07 16:00 韓史考試異議審議 → 12-11 結果 → 수시 12-18 前 →
  정시 2027-01-04–07）+ 泡菜時機推遲原因（氣溫標準 vs 偏暖的 12-01）。機率表
  （氣象廳 11-23 展望，註明來源）；無圖。
- P7 精講（A2→B2，12 題）：A2「부터/까지」（慶典期間）、B1「예정/결과」區分
  （開業、決賽、成績公布）、B2「목표/예정」區分；易錯診所（「12월 11일」空格；
  「개장를」→「개장을」；「겨울는」→「겨울은」；「성적표을」→「성적표를」）；
  句型「~할 수 있다」；讀者園地編輯部示例信 + 披露（無真實來信，承諾順延 VOL.8）；
  泡菜照片 2；8 條本週金句，全部逐字摘自本期正文；下期預告 VOL.8
  （溜冰場 12-18、兩部電影 12-16、SBS 歌謠大戰 12-24–25、聖誕節、來信/優秀作文）。
- P8 測評＋答案（38 題）：A 年表 8、B 常識 8、C 迷你閱讀 4（민준이的一週）、
  D 造句 4、E 翻譯 4（Q137–139 韓→繁中、Q140 繁中→韓）、F 配對 4、G 對話填空 5、
  H 寫作 1「12월 11일 금요일, 나의 하루」+ 範文（156 字，在 150–200 字範圍內）。

**講解層（本版特有）**：全部解釋文字用繁體中文原生重寫，包括 P1 橋接 gloss、每版
練習題幹與題型名、詞彙註釋、P6 圖表說明、P7 語法講解與常見錯誤點評、P8 每題一句
繁體中文簡析與範文點評、讀者園地披露。韓語正文、標題、引文、金句一字不動。
繁體中文講解層字形為 TC（Noto CJK TC）；譯注用 W49 先例的「 = 」式
（如「심의 = 審議 · 마감 = 截止 · 대체 = 代替。」）。

## 3. 本週金句（P7，逐字摘自本期 P1–P6；與核心一致，中文譯文附後）

1. 「네 가지 소식이 한 번에 와요」——四條消息一起來了。(1面)
2. 「FC서울은 이미 일곱 번째 우승을 확정했어요」——FC首爾已經確定了第七次奪冠。(4面)
3. 「한능검 결과도 같은 날 나와요」——韓史考試結果也在同一天公布。(1面)
4. 「인기상 수상자는 11월 5일에 정해졌어요」——人氣獎獲獎者於11月5日確定。(5面)
5. 「전망일은 확정일이 아니에요」——展望日不是確定日。(2面)
6. 「확률은 한 달 평균의 범주예요」——機率是一個月平均的範疇。(6面)
7. 「서울의 밤에 불빛이 켜져요」——首爾的夜晚亮起了燈光。(3面)
8. 「예정과 결과를 나눠야 해요」——要區分預定和結果。(7面)

## 4. 趨勢 / 事實來源（與核心一致，見核心 KIT；要點複述）

- 趨勢池：`goals/lucernaread-social-media-operations/hidden_files/w50/trends/ko.md`
  （16 項，T1–T16）。不編造比分、獲獎者、分數線；賽程與發售均按預定寫（예정/목표）。
- 12-11 四件事（T1–T3、T10）：高考成績——在校生當天在校領取；畢業生/檢定考試合格者
  線上 09:00 起，在校生線上 14:00 起，成績證明 18:00 起；線上領取至 2027-01-07 18:00；
  정시報名 2027-01-04–07（KICE 2027 高考實施計劃，2026-07-01）。韓史考試第 81 屆
  （11-28 週六考，僅高級）：異議審議結果 12-07 週一 16:00（預定），結果 12-11 週五 10:00；
  高級分數線 1 級 80+ / 2 級 70+ / 3 級 60+；2027 年起 9 級公務員韓國史科目改由韓史考試 3 級+替代。
  首爾冬季慶典 12-11 週五–2027-01-31（52 天），主題「판타지아 서울」；統合開幕式
  12-12 週六 18:00 光化門廣場；首爾之光光化門 12-11–2027-01-10（主題「윤슬, 시간의 수면」）、
  光化門市場 12-11–2027-01-10、燈籠節 12-11–2027-01-31（清溪川約 1.2 km，18:00–23:00）、
  首爾廣場溜冰場 12-18–2027-02-09。奧克谷計劃 12-11 開業（2027-02-20 閉場計劃）。
- **光化門市場開業日衝突**：有報導寫 12-04；本報從首爾市官方通告（12-11），趨勢池已標注
  印前複核（TO-FILL #7 覆蓋開業核查）。
- K 聯賽（T4）：最終輪 Final B 12-05 週六 / Final A 12-06 週日，均為 14:00（W49 KIT）。
  第 37 輪已踢：11-28 週六 FC 首爾主場 4-1 大田（27,477 觀眾，孫政範 2 球），奪冠；
  FC 首爾時隔 2016 年 10 年首冠，通算第 7 冠，第 33 輪已鎖定。K 聯賽 2：水原三星
  （冠軍）+ 水原 FC 直接升級。升級半決賽 12-02；附加賽決賽 12-05 16:30。降級附加賽：
  首回合 12-09 週三 19:00（首爾衣戀主場），次回合 12-12 週六 14:00 光州世界盃體育場——
  光州 FC（K 聯賽 1 第 12 名）對首爾衣戀（大邱 12-05 決賽 2-0 勝衣戀直接升級）。
  Final B 比分/排名已填（sync fix5，見 §10）：安養 1-0 光州、濟州 3-0 富川、金泉 4-1
  浦項；濟州 7位 54分、安養 8位 53、浦項 9位 45、金泉 10位 44、富川 11位 33、光州
  12位 29。Final A 比分/排名、亞冠球隊與降級球隊尚無——佔位框，TO-FILL #1（餘項）。
  11-28 奪冠結果絕不寫成最終輪結果。
- AAA 2026（T5）：12-05 週六–12-06 週日，高雄國家體育場，台灣；兩天約 10 萬席已售罄；
  Disney+ 獨家直播；主持 12-05 子瑜·成韓彬，12-06 張員瑛（連續第 6 年）·池昌旭。
  人氣獎 11-05 已定（男團 Stray Kids、女團 NMIXX、男 solo 林英雄、女 solo 子瑜、
  男演員 邊佑錫、女演員 金惠奫）。大獎尚未公布——佔位框，TO-FILL #3。
- 回歸（T6）：12-01 週二 18:00 EXO-KASE（Kai·世勳小分隊）出道迷你『Waking Up The City』
  （7 首）；同日 Apink·輝人·HUI『Christmas Recipe』、AKMU『The Guest』。12-02 週三 18:00
  IVE『Renegade』、ONF 特別專輯『White』。12-03 週四 Code Kunst 6 輯『Prankstar』
  （14 首）。12-04 週五 Mark 2 輯『WINDMILL』（12 首）、金鐘炫單曲。均按預定寫；
  發售確認是 TO-FILL #4。12-05–07 不編造發售。
- NMIXX（T7）：日本出道精選輯『N=MIXX』12-09 週三（12 首：6 首日語版 + 6 首原創）；
  東京代代木 showcase 11-07–08 先行；名古屋 showcase 12-12 週六–12-13 週日。
- 泡菜（T8）：Weatheri 2026 預報（10-08 發布）：江陵 12-12 週六、光州 12-13 週日；
  標準日均 ≤4°C + 清晨最低 ≤0°C；首爾時機 11-30（已過）、大邱 12-06、釜山 2027-01-02。
  預報日，非確定日——報內明說；絕不用過去時寫。
- 天氣（T9）：氣象廳 3 個月展望 11-23：厄爾尼諾自 2026 年 5 月起，12 月達峰；
  12 月氣溫偏暖 50% / 接近 40% / 偏冷 10%；1 月偏暖/接近各 40%、偏冷 20%；
  12 月/2 月降水量達到或高於常年各 40%。提醒：北極海冰減少 + 歐亞積雪可能帶來驟冷/暴雪；
  大雪安全短信 11-23 起擴大至 227 個市郡區（每小時 5 cm 閾值）。12-01 實況：全國偏暖
  （首爾 5–13°C、釜山 13–20°C）。機率是月平均，絕不寫成「12 月全月都暖」。
- 滑雪（T10）：奧克谷 12-11 計劃；昆池岩 12 月第二週目標（11-18 晚首次造雪，
  早鳥票售至 12-06）；伊利西安江村 11-28 已開業（原 12-04 目標提前）；已開業：Mona 龍平 + 鳳凰公園 11-22、
  High1 11-24（提前）、茂朱德裕山 11-27、阿爾卑西亞 11-28、Wellihilli 12-04 09:00。
  「목표」與「예정」不是確定日——報內明說去之前查官方通告；開業確認是 TO-FILL #7。
- 文化（T11–T13）：Unfold X 2026，11-26–12-09，14 天，無閉幕日，文化站首爾 284，
  主題「리얼리티 체크 (Reality Check)」（不重複 W49 主題錯誤），免費，無須預約，
  11:00–19:00（最晚入場 18:30），8 國 / 28 隊 / 29 件作品。電影『청어』12-09 週三上映
  （11-30 樂天影院世界塔製作報告會）。12 月其他上映：12-02『내일의 민재』·『러브 와이파이 궁』、
  12-03 蠟筆小新劇場版、12-05 Baby Shark 聖誕特別篇。12-16『듄: 파트 3』+『어벤져스: 둠스데이』
  在刊期外——僅一行預告。樂天城聖誕市場 11-19–2027-01-03（19 世紀英格蘭主題）；
  3 輪預約 12-07 週一 14:00（供 12-18–2027-01-03 到訪）；免費但須預約。新世界總店
  媒體立面 11-06–2027-01-31，每日 17:00–24:00；現代首爾 H 村 11-10–12-31。
  聖誕節 12-25 週五為公休日。
- 青年（T14–T15）：SBS 歌謠大戰 30 週年，12-24 週四–12-25 週五，高陽 KINTEX，
  44 隊，首次兩日版；觀覽申請 12-02 週三 23:59 截止；主持 12-24 安宥真·延俊·聖燦，
  12-25 智秀·運學·申惟。寒假因校而異（無全國統一日期）：756 校抽樣（11-09）——
  小學/高中最多自 12-28 當週起，中學最多自 2027-01-04 當週起；大學更早
  （成均館 12-19、高麗 12-21、首爾/延世 12-22）。
- 趨勢池 §4 已排除（未用）：一切國際政治；12-03 戒嚴 2 週年 / 電影『비상계엄 12.3』；
  國內政治/司法熱點；高考作弊數（108/98，衝突）；任何分數線/狀元數；2026 世界盃抽籤
  「12-05」（實為 2025-12-05，舊聞）；KOSPI/數據中心/Anthropic IPO；BTS ARIRANG 雅加達
  12-26–29（刊期外）；太妍 4 輯 11-30（刊期前一天）；沙丘 3 / 復聯 12-16 作主打
  （僅預告）；寒假「12-07 開始」（無統一日期）；光化門市場 12-04 說法（見上衝突注）。

## W49 承諾兌現（與核心一致）

- 12-11 結果（高考成績 + 韓史考試結果）：P1 頭條 + P6 時間表。日期時間已定；結果本身
  尚不存在，是 TO-FILL #6（報內無任何分數線）。
- 首爾冬季慶典開幕：P1 + P3（12-11 開幕，12-12 18:00 統合儀式）。
- 滑雪消息：P2（奧克谷 12-11 計劃、昆池岩 12 月第二週目標、伊利西安 11-28 /
  Wellihilli 12-04 已開業——均已按事實寫）。
- 讀者來信 / P8 優秀作文：無來信 → P7 再次示例信 + 披露，承諾順延 VOL.8
  （P7 預告現承諾 VOL.8：溜冰場 12-18、兩部電影 12-16、SBS 歌謠大戰 12-24–25、
  聖誕節、來信/優秀作文）。
- K 聯賽最終輪結果 12-05–06：P1 日曆注 + P4 框（Final B 已填，sync fix5；Final A
  待 12-06 晚，TO-FILL #1 餘項）；11-28 奪冠（已是事實）作回顧。
- AAA 頒獎 12-05–06：P5 大獎佔位框（TO-FILL #3）；人氣獎（11-05）作為事實列出。
- EXO-KASE / Mark 專輯：P5 按預定寫（TO-FILL #4）。

## 5. 圖片（與核心一致，6 張，全部 PD/CC0；見 `assets/CREDITS.md`）

| 版 | 圖片 | 許可 / 署名 |
|---|---|---|
| P1 | `assets/study.jpg`——圖書館裡學習的學生，2017 年 | CC0，Gary Todd |
| P2 | `assets/kimchi-making.jpg`——做泡菜的手 | CC0，Anattadairy |
| P3 | `assets/christmas.jpg`——汝矣島純福音教會聖誕樹與燈光，2016 年 12 月 | CC0，Striker9498 |
| P4 | `assets/soccer.jpg`——20 世紀初美國足球隊，Bain | Public domain，Bain News Service |
| P7 | `assets/kimchi-making2.jpg`——做泡菜的手（另一幀） | CC0，Anattadairy |
| P8 | `assets/ski.jpg`——龍平度假村滑雪坡，2013 年 3 月 | CC0，Kalatpadai |

- 6 張圖 2026-11-30 經 Wikimedia Commons API 複核（與 W49 副本逐字節相同，sha256 已核），
  圖注如實寫照片內容與拍攝時間，資料照片標注「자료 사진」。
- 本版圖注為繁體中文講解層所配中文圖說（如 P1「도서관에서 공부하는 학생들。…」+ 中文出處行
  「사진: Gary Todd — CC0 (Wikimedia Commons) · 자료 사진」）；圖片本身與核心同一文件。

## 6. TO-FILL（待補填清單）與填數流程（與核心一致，原樣保留）

建版時（2026-11-30）以下結果尚不存在，全部留明確槽位，正文只寫賽程/預告 +
誠實佔位句，絕不編造賽果。**源碼與 SVG 內無字面 `TO-FILL` 字樣**
（本版 8 個 SVG 與 `.text.md` `grep -o TO-FILL` 計數均為 0）——ko 核心的 9 項為
KIT 級佔位（核心 KIT），填數輪統一更新：

**F3（核心校對 round1）**：P3 電影 12-02/03/05、P5 回歸 12-01–04、P2 滑雪場 12-04/05
三處現在時/將來時表述，印前按 #4/#7 確認事實後改過去時；未確認的改回 예정/목표寫法。
不得現在預寫。

1. K 聯賽 1 最終輪 12-05–06：比分 + 最終排名 + 亞冠球隊 + 降級球隊。
   （P4 框：「최종전 결과」——Final B 已填，sync fix5 2026-12-05：安養 1-0 光州、
   濟州 3-0 富川、金泉 4-1 浦項；濟州 7位 54分、安養 8位 53、浦項 9位 45、金泉 10位 44、
   富川 11位 33、光州 12位 29。Final A + 亞冠/降級待 12-06 晚。）
2. K 聯賽 2 附加賽決賽 12-05：勝者/負者、降級附加賽對手隊名。
   （已填，sync fix5：大邱 2-0 首爾衣戀，大邱直接升級；降級附加賽對手=首爾衣戀。）
3. AAA 2026 大獎含各大獎，12-05–06。（P5 框：「본상」——獲獎者尚未公布。）
4. EXO-KASE（12-01）· IVE（12-02）· Code Kunst（12-03）· Mark（12-04）發售確認
   （是否按預定發售？）。F3：已確認發售 → P5 現在時（「발매돼요」「나와요」）改過去時
   （「발매됐어요」「나왔어요」）；未確認 → 改回 예정/목표寫法。P3 電影 12-02/03/05
   （「개봉해요」「개봉할 예정이에요」）同理，印前確認上映後改「개봉했어요」。
5. 韓史考試異議審議結果 12-07 16:00——有無答案變更？
6. 12-11 當日新聞（高考 + 韓史考試發布日）——只用官方已公布事實；分數線除非官方已公布。
7. 伊利西安江村（11-28 已開業）· Wellihilli（12-04 09:00 已開業）· 奧克谷（12-11 計劃）開業確認；
   昆池岩開業日通告。（另按官方通告複核光化門市場 12-11 開業日。）
   【已核實，core fix4 2026-12-02：Elysian 11-28、Wellihilli 12-04 均已寫入正文；奧克谷/昆池岩仍待通告。】
   F3：確認後 P2 表述隨事實改過去時（「문을 열었어요」等）；未確認 → 改回 예정/목표寫法。
8. 12-07–13 實際天氣（首爾實際氣溫 vs 泡菜標準）——12-01 偏暖，預報與實況須分開。
9. 讀者來信 / P8 優秀作文——如有則用；如無，保留示例信 + 披露，承諾順延 VOL.8。

填數流程：填數人在對應 `content*.py` 的槽位填入數字/結果（保留「臨時/正式」
標注與來源），重跑 `run.py`＋`render.py`，複跑 §7 全部門禁（freeze、p8 compare、
occlusion 0 標記、print/web 文字一致、P8 字號），確認無殘留佔位後再交獨立校對。

## 7. 構建命令與門禁輸出（2026-12-01，C 組接續）

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-ko-zh-tw
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py   # 須取共享渲染鎖
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg/ Lucerna-VOL7-ko-zh-tw-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python textmd.py . 2026-w50-ko-zh-tw 2026-w50-ko-zh-tw.text.md "Lucerna 韓語週報 VOL.7 — 12월 11일 금요일과 겨울 축제"
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w50/core-ko --core-svg production/2026-w50/core-ko/svg --out <scratch>/freeze-zh-tw
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-ko/svg --edition-svg production/2026-w50/2026-w50-ko-zh-tw/svg --json <scratch>/diff-zh-tw.json
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w50/2026-w50-ko-zh-tw/svg/p8-siheom.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w50/core-ko/svg/p8-siheom.svg --edition-p8 production/2026-w50/2026-w50-ko-zh-tw/svg/p8-siheom.svg --total 150 --json <scratch>/p8-zh-tw.json
tools/venv/bin/python tools/occlusion_audit.py production/2026-w50/2026-w50-ko-zh-tw/svg --json <scratch>/occl-zh-tw.json
tools/venv/bin/python tools/boxtitle_check.py production/2026-w50/2026-w50-ko-zh-tw --json-dir <scratch>/boxtitle-zh-tw/
tools/venv/bin/python tools/spill_sweep.py production/2026-w50/2026-w50-ko-zh-tw --json-dir <scratch>/spill-zh-tw/
```

- `run.py`：首輪 1 條 FLOW OVERFLOW（見下修復），修復後重跑 0 條 FLOW OVERFLOW /
  HEAD TOO WIDE；TOTAL 150；按版 P1 10、P2–P6 各 18、P7 12、P8 38；
  按級別 A2 51 / B1 72 / B2 27（`run-zh-tw2.log`）。
  Flow 末端：P1 headline 1706/1828、P1 quiz 2491/2540；P2 ex 2309/2580；
  P3 ex 2113/2580；P4 ex 2053/2580；P5 ex 2284/2580；P6 ex 2224/2580；
  P7 col3 1715.7；P8 ex 531/1252、P8 keys 2366/2540。
  **P6 溢出修復（本輪，`content56.py` 一處）**：首輪 `flow[P6-feature]` 在 col 2
  y=1092 報 FLOW OVERFLOW（need 98，bottom 1180），終值 1278——末尾譯注框撞上
  下方機率表。根因唯一：P6 第二個譯注「심의 = 審議 · 마감 = 截止 · 대체 = 代替。」
  按 TC「 = 」式全寬 411.8pt，超譯注框內寬 386.5pt，「代替。」溢到第 2 行
  （zh-cn 同句 1 行），使該框多佔 29.7pt、擠走日期框、末尾框被 `_fit` 截到
  1180 後再加 98pt 畫到 1278。韓文正文逐項核對與 zh-cn 換行數完全相同，
  差額只此一處。修復：該譯注 `gap=0`（文字、字形、「 = 」式全不動；其後日期框
  本就移至第 3 欄，與 zh-cn 版式完全一致，間距變化肉眼不可見——見 §8）。
  重跑後 P6-feature 終值 1062，與 zh-cn 完全相同，0 溢出。
- `render.py`：print PDF 68,961,260 字節；8 張 cards（1950×2700）。
  渲染鎖 `render_zh-tw.sh`（noclobber 原子取鎖、讀回驗 token、釋放前驗 token；
  驅動由 `render_zh-cn.sh` 經 sed 生成，ED_DIR 逐行核驗確指 `2026-w50-ko-zh-tw`）：
  20:11:42Z 啟動，20:17:33Z 取鎖（可用內存 1,082 MB ≥ 500 MB 門），20:19:32Z 釋放，rc=0。
  取鎖前等了 zh-tw-core-fix4 一輪（約 6 分鐘）。
- `webpdf.py`：web PDF 4,085,409 字節，文字層 49,945 字節；字體按當期用字裁切
  （Newsreader、Noto Sans CJK TC、Noto Serif CJK TC、UnifrakturMaguntia；980 去重字符）。
- `freeze.py baseline`：**8/8** SVG 逐字節相同（重跑構建複現；`freeze-zh-tw.log`）。
  `freeze.py diff`（核心 SVG vs 本版 SVG，`diff-zh-tw.json`）：新增 CJK 字符 805 個，
  全部為繁體中文講解層（標題、題幹、註釋、答案簡析、頁眉頁腳——按構造預期；
  逐條核對：含韓文的 added 串均為「韓文詞頭 + 繁體譯注」配對，如「譯注｜성적표」、
  「금요일　數字看星期五」，韓文詞頭本身與核心一致，無新增韓文正文）；
  新增拉丁串 1 條：`H`（P8 H 區標籤「H區」vs 核心「H 区」，僅空格差異，裁定接受）。
  刪減串為核心簡體中文講解層，按構造預期。韓語正文凍結（freeze baseline 8/8 為更強核查）。
- `p8.py extract`：150/150。`p8.py compare`：**CLEAN**（missing=[]、extra_count=0、
  keydiff=[138, 139]——E 翻譯題兩題的鍵由簡體譯文變為繁體譯文，按構造預期，
  與核心逐題對照一致；Q137 兩版相同字形，不在 keydiff 內）。
- `occlusion_audit.py`：自檢 OK（6 類 planted 全部觸發，clean controls 靜默）；
  **0 flags**（`occl-zh-tw.json`）。
- `boxtitle_check.py`：**0 DEFECT、0 OBSERVE**（88 titles、1,125 body lines，
  `boxtitle-zh-tw.log`）。
- `spill_sweep.py`：**0 SPILL**（53 boxes、411 candidates、411 OBSERVE，
  `spill-zh-tw.log`）。
- print/web PDF 文字層：`pdftotext` 各 49,945 字節，`cmp` 逐字節一致
  （`print-zh-tw.txt` / `web-zh-tw.txt`）。
- P8 答案最小字號 **9.975 pt**（PyMuPDF 實測，P8 全頁最小 span 與答案區 y>900 最小
  span 同為 9.975 pt；≥ SOP §1.1 下限 9.75 pt，與核心同值）。
- `check_coverage.py`（講解層映射覆蓋，`coverage-zh-tw2.log`）：TW 映射 217 條；
  僅缺腳注單字「第」「版」「版／共」3 項，按設計不在映射表內（`bslib4` 單字腳注件）；
  foot-part 斷言通過。
- 文本導出：`textmd.py`（核心修後版，md5 `47888bfc…`，fix2/3/4 在位）546 項，
  8 頁；`append_answers.py` 附錄 Answers 150/150（8 頁分組，`第N面` 標籤）。
- 8 卡目檢：P1–P8 逐卡讀完（見 §8），無溢出、重疊、壓頁腳、斷行、豆腐塊。
- 洩漏掃描：`TO-FILL` 在 8 個 SVG 與 `.text.md` 中均為 0 處。

## 8. 自校記錄（構建者自查，SOP §8）

- 擴散方式：上一任 ko-fanout-C 已建好三版源碼（`apply_fanout.py` + `map_ko.py`
  映射表；家具/字形取 W49 ko-zh-tw 先例；講解層已映射），本輪接續員未重做已核實工作：
  run.py 全量重跑 → 渲染 → webpdf → registry 導出、文本導出、全部門禁、字號實測、
  卡片目檢、KIT。唯一新增改動是 P6 溢出修復（§7，`content56.py` 一處 `gap=0`，
  文字未動；修復前後 P6 除該譯注框位置外版式逐項相同，P6-feature 終值 1062 = zh-cn）。
- P6 溢出根因核查方法：逐元素打點追蹤（`trace_p6.py`，`trace-p6-zh-tw.log` /
  `trace-p6-zh-cn.log`）+ 逐項 wrap 實測。韓文段落、日期框、標題換行數兩版完全相同；
  唯一差異是譯注 2（2 行 vs 1 行）與其引發的欄位遷移；`_fit` 的 clamp（y 置 bottom
  後再加框高）把 10.2pt 的真實溢出放大成 98pt 的繪製越界。修復後卡片目檢確認機率表
  標題、行與譯注框無任何重疊。
- 8 卡目檢（2026-12-01 20:20–20:23 逐卡讀完）：P1 頭版欄位、數字框、快問、圖書館照片與圖注
  均完整；P2 泡菜日曆框、日曆條、泡菜照片完整；P3 燈光路線、電影表、聖誕照片完整；
  P4 賽程四框、足球照片完整；P5 回歸日曆、寒假框完整；P6 機率表 50/40/10 與 40/40/20
  完整，日期框完整，末尾譯注框在欄內、與機率表無重疊，首欄斷句
  「대설 안전안내문자는 11월 23일부터」跨欄續接，與核心一致；P7 三欄語法 + 易錯診所 +
  金句 8 條 + 下期預告完整；P8 測評 A–H 與答案區 150 條完整，範文 156 字在位。
  無溢出、重疊、壓頁腳、斷行、豆腐塊。
- 未做：未跑 insert.py、未 commit、未 push、未發 Discord；`production/volumes.json`
  未動；核心文件未動；不做 zh-cn×zh-tw 互向版（與本組無關）。
- 本版 round1 獨立校對另派（按任務）。

## 9. 最終文件（2026-12-06 16:38 實測值，sync fix6 後）

- `Lucerna-VOL7-ko-zh-tw.pdf`（print）：68,962,810 字節，SHA-256 9f4820d61abaec40612259ecd22ba3e8c583ebd021d7a7434ba808e1207addd2
- `Lucerna-VOL7-ko-zh-tw-web.pdf`（web）：4,089,401 字節，SHA-256 bf7e04900b60ee9662bb68cf7e738ec0fcf37b97c3d7937cd09ee437c2920590
- `2026-w50-ko-zh-tw.text.md`：41,519 字節，1,154 行，SHA-256 d1288631b37e4d10b93ee73165fa5b372bab8c314e1c792bead204a4e453473a
- `ABSTRACT.txt`：301 字節，單行，繁體中文讀者版摘要，無 ASCII 雙引號，SHA-256 9d2849285ef2dd2bbf34b1e33c1ca9bbd812b0f329f087db3bd11ee3cc56dd25
- 8 張 `cards/*.png`（1950×2700）：p1-pyoji.png 1,407,745；p2-saenghwal.png 1,170,594；
  p3-munhwa.png 1,168,899；p4-seupocheu.png 983,981；p5-cheongnyeon.png 956,475；
  p6-gipi.png 928,673；p7-mal.png 1,966,375；p8-siheom.png 1,517,577。
- 8 張 `svg/*.svg`（渲染中間件，可由構建代碼復現；SHA-256）：
  - p1-pyoji.svg: 8086ec98814b0e176bbe76a793f67a2cf982de6a21519629a652202a82671cd5
  - p2-saenghwal.svg: d72599d1ff0ce073fb13f2aa7133fcbd6d2ba1299560140805b61950d3612cb6
  - p3-munhwa.svg: 4ff3053079a04380835fdaddf7c478524a3e53f4e78498bd7c94c373062ba567
  - p4-seupocheu.svg: 356b02ad36c30642e6e9c5425b3219be3232522c059185e76a2493e3b7fd8bc9
  - p5-cheongnyeon.svg: ecc60c071e58e2fffeaeaffc14ac5aa694581b665ae4583759f5efc4c5d73fea
  - p6-gipi.svg: af4d9f167def6ee6ffc2eebb9bb9d70ba9d5867744dabb15098c9dc565748c6c
  - p7-mal.svg: 0e773be55a718d93706481546b83b451029f068d32e113ace9dc82eac75308da
  - p8-siheom.svg: 1aa1bbf4a5dc93b47c3fcddc52c4554c25aaff1feb6148c052f2a1e1b1571194
- `registry.json`：150 條（dump_reg.py 導出，與 run.py 註冊表一致）。
- 本 KIT、`ABSTRACT.txt`、文本導出與構建源碼均在
  `production/2026-w50/2026-w50-ko-zh-tw/`；門禁日誌在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-fanout-C/`
  （`run-zh-tw2.log`、`render-zh-tw.log`、`webpdf-zh-tw.log`、`lock-wait-zh-tw.log`、`freeze-zh-tw.log`、
  `diff-zh-tw.json`、`p8-extract-zh-tw.log`、`p8-zh-tw.json`、`occl-zh-tw.json`、`boxtitle-zh-tw.log`、`spill-zh-tw.log`、
  `print-zh-tw.txt`、`web-zh-tw.txt`、`dump-reg-zh-tw.log`、`textmd-zh-tw.log`、`coverage-zh-tw2.log`、
  `trace-p6-zh-tw.log`、`trace-p6-zh-cn.log`）。

## 10. core fix5 同步（2026-12-05，sync-C；日誌見 scratch-ko-sync-c/SYNC-LOG.md）

- 同步內容（只同步核心 fix5，不校對）：M1 升降級附加賽次回合 12월 13일→12월 12일
  （週六）14:00 光州世界盃體育場（P1 日曆/簡訊、P4 正文/賽程圖/달력框、P6 日期框、
  Q55 鍵 13→12、Q64 選項 a、Q118 選項 B.13→B.12）；Final B 填數（安養 1-0 光州、
  濟州 3-0 富川、金泉 4-1 浦項；濟州 7位 54分、安養 8位 53、浦項 9位 45、金泉 10位 44、
  富川 11位 33、光州 12位 29）+ 對手首爾衣戀（大邱 12-05 決賽 2-0 勝衣戀直接升級）；
  錯字 `(지남)`→`(지난)`。冬假句未動（F5 裁定：本版正確，ko-zh-cn F5 為範疇錯誤）；
  滑雪日期未動（fix4 已修：Elysian 11-28、Wellihilli 12-04 09:00）；Final A /
  ACL / AAA 大獎佔位未動，待 12-06 晚。
- textmd.py 導出修補（與 ko-ru / ko-zh-cn 三版同一補丁，md5 `47888bfc…` →
  `b6efd893…`）：全域去重吞掉了跨頁重複的小節標題，P8 "D 문장 만들기"（Q133–136）
  及 P3/P4/P5 的 A/B/C/D 標題在 `.text.md` 中缺失；改為按（頁，標題）去重。
  重導出後 `.text.md` 1,129→1,153 行，新增的 24 行全部是恢復的標題（11 個）+
  Final B 第二行；其餘內容與 fix5 改動逐行對應。ko-de 的舊 `.text.md` 仍缺 P8 D
  標題，待其 owner 重導出；core-ko 的 textmd.py 副本未動。
- 渲染：鎖 `ko-sync-C-fix5-zh-tw-20261205T1440Z-pid-23251`，14:40:29Z 立即取鎖
  （內存 2,437 MB），run/dump_reg/render/webpdf/textmd/append_answers 全 rc=0，
  14:47:40Z 釋放。print PDF 68,962,529 B，web PDF 4,088,754 B（< 7 MB）。
- 門禁全綠（`run-gates-c.sh`，2026-12-05 15:05 UTC）：freeze baseline 8/8；
  freeze diff 僅 fix5 改動（P1 13→12、P2 지남→지난、P3 0、P4 Final B + PO 日期 +
  對手、P5 0、P6 13→12、P7 0、P8 Q55 鍵 + Q118 選項）；p8 extract 150/150，
  compare CLEAN，keydiff=[55]（即 Q55 鍵改動）；keycheck 2 mismatches = Q134
  nominal（已知，fix2 起）+ Q150 寫作題標注寫法（同義）；occlusion 0 flags；
  boxtitle 88 標題 0 DEFECT；spill 53 框 0 SPILL；check_core gloss fails 0 /
  orphan 0；check_gloss 15 miss 全部誤報（與 round1 同數）；F5 選項 190/190 無折行；
  F8 51 處調用點 0 缺失；P8 最小字號 9.975 pt；sweep 0 flags；print/web 文字層
  三模式逐字節一致（default 50,115 B、-layout 91,803 B、-raw 49,003 B）；P8 D 節
  標題核查通過；卡片目檢 P1/P2/P4/P6/P8：Final B 框、PO 段落、日曆、Q64/Q118/Q55
  鍵均正確，無溢出/重疊/頁腳侵入。
- round1 未動項（見 SYNC-LOG §5）：§4.5 AAA Day-1 部分獎項、§4.6 時態更新、
  §4.7 수시措辭建議（均非 fix5 範圍）。

## 11. core fix6 同步（2026-12-06，fix6 + fix6b；日誌見 scratch-ko-fix6-dec06/FIX6-LOG.md）

- 同步內容（只同步核心 fix6，不校對）：R4 時態修正（P5 回歸段 발매돼요/나와요→발매됐어요/나왔어요；P3 電影段 개봉해요/개봉할 예정이에요→개봉했어요；Q67/Q73 題幹 나와요→나왔어요，鍵 A / "3" 不變；Q81 鍵 + 拆分提示 나와요→나왔어요）；AAA Day-1 填數（대상：專輯 ATEEZ、舞台 RIIZE、音樂偶像 ITZY、男演員金宣虎、女演員高允貞；Day-2 待晚間填）；P5 標題改為「AAA 2026 — 인기상과 1일 차 본상이 정해졌어요」。
- fix6b 溢出修復（門禁查出，見下）：8 行 AAA 框使 P5 feature 溢出 350px（16 TEXTX 旗標壓在數字框上）；框改為 1 行流動句（대상 5 項 + 待填行，3 個視覺行），導語刪 Disney+ 獨播句與「第六次主持」句，回歸段刪「카이와 세훈이 만든」「크리스마스 프로젝트」。Best Artist（歌手/演員）+ 新人獎（LNGSHOT、OURBIRTHDAY）已核實但因版面從框中刪去（無題考查），已報協調員；晚間 Day-2 填數須保持同樣緊湊（框約 3 行），不得恢復 8 行列表。
- 渲染：fix6b 重渲 2026-12-06 16:38 UTC 完成（finish-zh-tw-full.sh，zh-tw 單版；14:29 的四版重渲循環在 15:55 被運行時重啟殺掉，當時 zh-tw 尚未開始——core/ru/zh-cn 已於 14:36/14:49/14:53 完成）；run/render/webpdf/dump_reg/textmd/append_answers 全 rc=0。print PDF 68,962,810 B，web PDF 4,089,401 B（< 7 MB）。
- 門禁全綠（`run-gates-fix6.sh zh-tw`，2026-12-06 16:46 UTC）：freeze baseline 8/8；freeze diff 僅 fix6 改動（P1/P2/P4/P6/P7 為 0，P3 +2/−6，P5 +32/−35，P8 +1/−1）；p8 extract 150/150，compare CLEAN，keydiff=[81]（即 Q81 鍵改動）；keycheck 1 mismatch = Q134 nominal（已知；round2 的 Q150 措辭 mismatch 已消失）；occlusion 0 flags；boxtitle 88 標題 0 DEFECT；spill 53 框 0 SPILL；check_core gloss fails 0 / orphan 0；check_gloss 15 miss 全部誤報（與 fix5 同數）；F5 選項 190/190 無折行；F8 51 處調用點 0 缺失；P8 最小字號 9.975 pt；sweep 0 flags；print/web 文字層三模式逐字節一致（default 50,070 B、-layout 91,885 B、-raw 48,976 B）；P8 D 節標題核查通過；卡片目檢 P5（`cards/p5-cheongnyeon.png`，16:36 版）：AAA 框緊湊、數字框乾淨、無重疊，繁體譯注層正確。
- 未動項：A6 §4.7（爭議措辭，未動，見 FIX6-LOG）；Final A + AAA Day-2 待晚間填（FIX6-LOG §6，Final A 已預先核實比分/排名/ACL）。

## 12. Evening fill（2026-12-06/07；日誌見 scratch-ko-fill-dec06/FILL-LOG.md）

- 同步內容（只同步核心 evening fill，不校對）：K League Final A 填數（대전 3-1 울산、강원 1-1 FC서울、전북 2-1 인천；FC서울 74、대전 59、울산 57、강원 55（50 得分）、전북 55（49 得分）、인천 52；ACL 僅 서울·대전 本線直通已定，울산·강원 待 코리아컵 決賽後定——brief 的「울산 PO + 강원 ACL2」已證偽，未印；降級 待升降 PO 後定）+ AAA Day-2 填數（大賞：歌手 TXT、歌曲·音樂先鋒 CORTIS、表演 NMIXX、男演員 朴志訓、女演員 金裕貞、男演員 邊佑錫；P5 標題改為「AAA 2026 — 인기상과 본상이 정해졌어요」）+ F1（P5 導語恢復「장원영은 여섯 번째로 사회를 봤어요.」，Q71 題幹 봐요→봤어요）+ F2（「12월 18일 이전에」→「12월 18일까지」五處：正文、P6 日期框、Q90 選項 A、registry note、Answers note；鍵 A 不變）。P4 填後溢出，4 處 trim（ACL 日期、降級隊名+日期、導語 FC서울 句、왜 段尾句；GF 平分保留）；pass 2 的 FLOW OVERFLOW 警告按構造仍在（왜 gloss 框鉗在 1180–1266，練習卡從 1268 起，1.8px 間隙，occlusion 0，見 FILL-LOG §5）。
- 本版與 core 的差異符合預期：8 頁 SVG 皆與 core 不同（繁體譯注層），P8 note 為繁體「隨招首次合格者發表截至12月18日」。zh-cn 印版與 core 逐字節相同是誤報診斷的一部分（見 FILL-LOG §4），與本版無關。
- 渲染：pass 2 02:26–02:29 UTC（wait-and-render.sh，鎖 + 內存 ≥500MB 門）；run/dump_reg/render/webpdf/textmd/append_answers 全 rc=0。印版 PDF 68,962,130 B，sha256 `2c4a11c639b4c2e797a06ef21e7747f806ac5f9c3a8e524fa1ae99dd810c0d1a`；網版 PDF 4,090,179 B，sha256 `fd3c313f09d1e95188394299eeca6726f7b404a9f10de3dda0cf4e84fbb97ae5`；.text.md 41,814 B / 1,158 行，sha256 `a0798de3fac898f846fcd47ac9ebc594a1feb9d34c5cdb98020cbcfc97a2b0a9`。
- 門禁全綠（`run-gates-fill.sh zh-tw`，2026-12-06 02:35 UTC）：freeze baseline 8/8；freeze diff 僅 fill 改動（P1/P2/P3/P7 為 0，P4/P5/P6/P8 變）；p8 extract 150/150，compare CLEAN，keydiff=[]；keycheck 1 mismatch = Q134 nominal（已知）；occlusion 0 flags；boxtitle 95 標題 0 flags；spill 53 框 0；check_core 1 miss（'진출권'，誤報）；check_gloss 16 miss 全部誤報（15 已知 + 新詞 '진출권'）；F5 選項 190/190 無折行；F8 0 缺失；P8 最小字號 9.975 pt；sweep 0 flags；印/網文字層三模式逐字節一致（default 50,332 B、-layout 93,373 B、-raw 49,239 B）；P8 D 節標題核查通過；卡片目檢 P4/P5（core-ko 同版式已目檢通過）。
- 未動項：無。未 commit、未 push、未跑 lint --write。

## 13. FIX-B（2026-12-06/07；日誌見 scratch-ko-fixB-dec06/FIXB-LOG.md）

- 修復 round4 的 2 項阻塞問題（均為 evening fill 引入的 core 層迴歸；FILL-LOG §7 稱 B2 為誤報是錯的——「진출권과」全版不存在）：B1——P4 導語恢復「FC서울은 이미 일곱 번째 우승을 확정했어요.」（P7 金句的唯一逐字來源，content7.py:123）；B2——ACL 句「本線直行確定」→「本線 진출권 確定」、降級句「강등 팀 — 승강 플레이오프 뒤에 정해져요」→「광주 잔류 — 승강 플레이오프 뒤에 정해져요」（光州 12 名 vs 首爾依戀德升降 PO 12月 9/12 日決定光州能否留在 K1；兩句均為 1 行、框 0 增長；第一版 2 行寫法曾使 ru 版 P4 重疊 7 處，已廢棄）。gloss 行 :141 未動。
- 本版與 core 的差異符合預期：8 頁 SVG 皆與 core 不同（繁體譯注層）。P8 note 為繁體「隨招首次合格者發表截至12月18日」。
- 渲染：03:42–03:45 UTC（wait-and-render.sh，鎖 + 內存 ≥500MB 門）；run/dump_reg/render/webpdf/textmd/append_answers 全 rc=0。印版 PDF 68,962,402 B，sha256 `bd3d822662b4dbc1927045e472ae1554499812b8487c21f283dfa6584b515266`；網版 PDF 4,090,456 B，sha256 `6ddce0ecd11f5ce206585e0d527c62f6167a00e1f3a2b72f0327de1a5b7cffb9`；.text.md 41,880 B / 1,158 行，sha256 `c31e27d86dddca8f2916ce545a7742304e9a192ce6dc83a1632994f38d0948bf`。
- 門禁全綠（`run-gates-fixB.sh zh-tw`）：freeze 基線 8/8；freeze diff 僅 P4（餘頁為 0）；p8 extract 150/150，compare CLEAN，keydiff=[]；keycheck 1 mismatch = Q134 nominal（已知）；occlusion 0 flags；boxtitle 0 flags；spill 0；**check_core gloss fails 0（原 1），phrases all verbatim: True（原 False），orphan 0；check_gloss 15 miss（原 16，迴歸 round3 標稱值）**；F5 選項 190/190 無折行；F8 0 缺失；P8 最小字號 9.975 pt；sweep 0 flags；印/網文字層三模式逐字節一致（default 50,398 B、-layout 93,516 B、-raw 49,305 B）；P8 D 節標題核查通過；卡片目檢 P4（core-ko 同版式已目檢通過）。
- 未動項：無。未 commit、未 push、未跑 lint --write。修完 ≠ 定稿，須全新一輪全量校對（zh-tw round5，另派）。
