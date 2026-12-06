結論：未定稿 (NOT FINAL)

# W50 zh-tw-nl ROUND 1 校對報告

- 版本：VOL.7，刊期 2026-12-07（週一）至 2026-12-13（週日）
- 版式：繁體中文目標語 × 荷蘭語讀者（zh-tw-nl）
- 校對：獨立 ROUND 1，全量重推；校對日期 2026-12-06
- 產品來源：`production/2026-w50/2026-w50-zh-tw-nl/`（磁碟現有產品，fanout-E）
- 判定依據：SOP §8（校對至零問題才可定稿）、§3（核心層凍結，只換解說層）

## 產品 SHA-256（校對前驗證）

| 檔案 | 大小 | SHA-256 |
|---|---|---|
| `Lucerna-VOL7-zh-tw-nl.pdf`（印刷版） | 9,017,817 B | `1398bfdbc6d55799bfcb1bc3bbe86c2f19367ad478e309282d20f75c614102f9` |
| `Lucerna-VOL7-zh-tw-nl-web.pdf`（網頁版） | 1,707,947 B | `722896d280e5a126f497669e7752fd36282b95f11a24653fadf0018b05afcd1c` |
| `2026-w50-zh-tw-nl.text.md` | 54,354 B | `00b0220eec37a91883143e46f748d0b36c7120ef49e707d67b53edc97027d888` |
| `WEEKLY-KIT.md` | — | `e4d67866a2a2921a96568330733324d4d63b04b33302d665a84ffcf46c5509f4` |

## 問題清單（共 6 項，同一類缺陷）

**缺陷類別：系統性違反凍結核心（frozen-core violation）。** 本版刪除了核心（`production/2026-w50/core-zh-tw/svg/`）中的六塊中文正文，改為只剩荷蘭語。KIT 與 SOP §3 明定：所有繁體中文目標語正文、習題題幹、數字、日期、事實與核心逐字節一致；只允許翻譯解說層（glosses、習題注釋、框內第二行、P8 答案注釋、徽章、頁腳、欄目標籤）。六塊被刪的中文在姊妹版 zh-tw-en、zh-tw-de、zh-tw-fr 中全部保留為中文（已逐版 grep 核對）。以下六項各為獨立問題，修復方式相同：從 `core-zh-tw/svg/` 對應頁面按原座標逐字節恢復中文，保留現有的荷蘭語譯文作為框內第二行／回聲行（HBL 提醒框在姊妹版中無第二行，只恢復中文）。

### 問題 1 — P2「En jij?」框，第一行中文被刪

- 位置：`svg/p2-life.svg`，y≈1258–1319，x=1462（P2 右欄「En jij?」框）
- 問題：核心第一行中文被整段刪除，本版兩行皆為荷蘭語（`Het is kouder geworden: hoe houd je jezelf warm? De nieuwe regels voor 零股 zijn ingegaan: probeer ze!` / `Het is koud: hoe houd je jezelf warm? Probeer de nieuwe regels!`）。指向 P7 讀者園地的交叉引用（「來信請見第 7 版讀者園地」）一併遺失。
- 正確值（逐字節同核心 `core-zh-tw/svg/p2-life.svg`）：`天氣變冷了，你怎麼保暖？零股新制上路，你會想試試看嗎？寫信告訴我們，來信請見第7版讀者園地。`
- 佐證：姊妹版 en/de/fr 均保留此中文第一行，只翻譯第二行回聲。

### 問題 2 — P3「En jij?」框，第一行中文被刪

- 位置：`svg/p3-culture.svg`，y≈1234–1264（P3「En jij?」框）
- 問題：核心第一行中文被整段刪除，本版兩行皆為荷蘭語（`Welk kerstdorp kies je? Chrysanten sluiten deze week.` ×2）。
- 正確值（逐字節同核心 `core-zh-tw/svg/p3-culture.svg`）：`你最想去哪一個聖誕小鎮？菊展最後一週，你會去看嗎？`
- 佐證：姊妹版 en/de/fr 均保留此中文第一行。

### 問題 3 — P4「En jij?」框，第一行中文被刪

- 位置：`svg/p4-sport.svg`，y≈1612–1728（P4「En jij?」框）
- 問題：核心第一行中文被整段刪除，本版兩行皆為荷蘭語（`Vier wedstrijden deze week: welke wil je het liefst zien? Welk team steun je?` ×2）。
- 正確值（逐字節同核心 `core-zh-tw/svg/p4-sport.svg`）：`本週四場比賽，你最想看哪一場？你支持哪一隊？`
- 佐證：grep 核對——`支持哪一` 核心出現 2 次，本版 0 次；姊妹版 en/de/fr 均保留中文第一行。

### 問題 4 — P4 HBL 提醒框整段中文被刪

- 位置：`svg/p4-sport.svg`，y≈1804–1934，x=1440（P4 HBL 提醒框）
- 問題：整段中文提醒被刪除，改為全荷蘭語（`HBL-herinnering: de tweede ronde bij de mannen is van 14 tot 20 december in Hsinchu; de tweede voorronde bij de vrouwen is van 19 tot 27 december, ook in Hsinchu. Deze week wordt er nog niet gespeeld: tot volgende week.`）。英文版此框只保留中文、無翻譯行。
- 正確值（逐字節同核心 `core-zh-tw/svg/p4-sport.svg`）：`HBL提醒：男子組複賽12月14日到20日在新竹，女子組預賽第二階段12月19日到27日也在新竹。本週還沒開打，下週見。`
- 佐證：grep 核對——`提醒：男子組`、`男子組複賽` 核心各 1 次，本版 0 次；事實本身已核實（115 學年度 HBL 男 12 強複賽 12/14–12/20、女預賽第二階段 12/19–12/27，新竹縣立體育館）。

### 問題 5 — P5「En jij?」框，第一行中文被刪

- 位置：`svg/p5-youth.svg`，y≈1234–1264（P5「En jij?」框）
- 問題：核心第一行中文被整段刪除，本版兩行皆為荷蘭語（`Twee grote shows op 12 december: kerstconcert of Stray Kids?` ×2）。
- 正確值（逐字節同核心 `core-zh-tw/svg/p5-youth.svg`）：`12月12日兩場大秀，你最想去哪一場？耶誕演唱會還是Stray Kids？`
- 佐證：grep 核對——`最想去哪一` 核心 2 次，本版 0 次；姊妹版 en/de/fr 均保留中文第一行。

### 問題 6 — P7 讀者園地「延期披露」說明整段中文被刪

- 位置：`svg/p7-lang.svg`，y≈1513–1635 及 y≈1696–1724，x=1462（P7 讀者園地）
- 問題：整段中文延期披露說明被刪除，只剩荷蘭語（`Mededeling: VOL.6 beloofde echte lezersbrieven en het beste opstel vanaf dit nummer, maar er kwamen geen publiceerbare brieven binnen. Dit nummer heeft nog voorbeelden van de redactie; jouw brief volgt.` / `Voorbeeld van de redactie; de belofte schuift door naar VOL.8.`）。英文版保留完整中文說明，只對短句第二行加英文注釋。本版僅在荷蘭語注釋中殘留一個引用詞 `編輯範例）」`，不構成正文保留。
- 正確值（逐字節同核心 `core-zh-tw/svg/p7-lang.svg`）：
  - 長段：`延期披露：VOL.6曾預告本期起刊登真實讀者來信和第8版最佳作文；截至截稿，本報未收到可刊登的真實來信與投稿，因此本期仍刊登編輯範例，並繼續公開徵集。你的來信，下一期見。`
  - 短句：`編輯範例，不是真實來信。承諾順延至VOL.8。`
- 佐證：grep 核對——`延期披露` 核心 1 次，本版 0 次；英文版保留完整中文。

**設計背景（確認此為缺陷而非風格選擇）：**「En jij?」框的設計是同一提問的兩次呈現——第一行深色 22.5pt（提問本身，核心正文）+ 第二行灰色 20pt（縮短回聲，譯文）。核心及 en/de/fr 版 P2/P3/P5 皆如此；本版 P6「Drie vragen」框本身也遵循正確模式（中文在前、荷蘭語在後）。本版欄目標籤譯為荷蘭語（如 `生活`→`Leven`、`讀懂了嗎`→`Begrepen?`、`填一填`→`Invullen`、`本週金句`→`De zinnen van de week`、P8 表頭）是 KIT 明確授權的，不計為問題。P6 `取捨` 詞彙段（核心 Notes `先選一件，這就是取捨。` → 本版 `Dat is kiezen.`）屬於解說層合法翻譯（英文版同樣處理，保留術語 `取捨`），不計為問題。

## 核查記錄（全部獨立重跑／重推）

### 習題：150 題全部重推，零錯誤

- 題號連續 1–150，無缺號、無重號（`tools/p8.py extract` 確認 150/150）。
- 分布：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。
- 全部答案逐題對照題幹／正文核對；算術抽查：Q23 31−17=14（B）；Q24 9:10→9:00 = 10 分鐘（A）；Q41/Q120 菊展 11/27–12/13 = 17 天（B/A）；Q42 22−12=10（A）；Q60/Q86 12/11→12/13 = 2 天（B/A）；Q77 6880−2880=4000（B）；Q78 980+980=1960（C）；Q84 12/7→12/8 = 1 天（B）；Q126 12/7→12/13 = 6 天（C）。
- 判斷題 Q113–118 全部正確（113 A 錯 GENBLUE 開場；114 B 對 售罄；115 B 錯 週日到 20:00；116 A 對 第 21 個節氣；117 A 錯 12 月 12 日兩場比賽；118 B 對 阿凡達 12 月 8 日）。
- Q127 最高票價 6,880（C）與 VIP 套票 7,880 分開計價，與正文口徑一致（票價 2,880–6,880，VIP 套票 7,880 另計）。
- Q139–143 閱讀題（阿明）、Q144–149 對話題全部正確。
- 星期核對（`date`）：2026-12-07 週一、12-11 週五、12-12 週六、12-13 週日；11-13 週五、12-27 週日；11-13–12-27 共 45 天。
- 範文 Q150：147 字（含標點），符合 120–180 字要求。

### 機械門（實際輸出，日誌見 scratch 目錄）

| 門 | 指令 | 結果 |
|---|---|---|
| `checks.py` | `checks.py` | **PASS**（rc=0）。8 個短語各出現恰好 2 次；SIMP_ONLY_HITS []；P4 圓點 [779.75, 1371.5]、P6 圓點 [188.0, 385.25, 977.0, 1174.25, 1371.5] 均符合預期 |
| P8 抽取 | `tools/p8.py extract --p8 …/svg/p8-test.svg --total 150` | rc=0，150/150，題號 1–150 連續 |
| P8 比對 | `tools/p8.py compare --core-dir production/2026-w50/core-zh-tw --edition-dir production/2026-w50/2026-w50-zh-tw-nl --target zh-tw --total 150` | rc=0，**CLEAN**：missing=[]、extra_count=0、keydiff=[]（P8 答案集與核心完全一致） |
| 凍結比對 | `tools/freeze.py diff --strict-cjk --core-svg core-zh-tw/svg --edition-svg …/svg` | **rc=1，STRICT-CJK FAIL**：新增 CJK 共 23 字，全為頁腳／徽章 `荷蘭語講解` 中的 `荷`／`蘭`／`語`（P1–P6、P8 各 3 字，P7 2 字）。新增拉丁字串 620 個（荷蘭語解說層，預期內）。**注意：freeze.py 的 blob 子字串計數無法捕捉「整段刪除」的違規——上述六處中文刪除未觸發 freeze 失敗，本報告的問題 1–6 是以純 CJK 元素序列比對（`cjk_pure_diff.py`）+ 逐元素座標核查獨立發現的**：全部非相等操作皆為刪除（中文解說被荷蘭語取代）加頁腳 `中文講解`→`荷蘭語講解`，插入操作為零（無新增 CJK 目標語正文）；且本版每一個額外 CJK 元素字串皆為核心 CJK 的子字串（荷蘭語注釋內引用的詞，如 `盧廣仲`、`雙囍`、`菊映方圓`，及換行片段）——除家具文字 `繁體中文正文荷蘭語講解` 外。KIT 所稱 freeze「殘留 55 字、幻影出現」是 blob 計數的測量假象，不能解釋本報告的問題 1–6 |
| 遮擋審計 | `tools/occlusion_audit.py …/svg` | rc=0，**0 個標記**；自測 6 類植入缺陷全部觸發 |
| 印刷版 vs 網頁版文字 | PyMuPDF 逐頁比對 | **8 頁逐字相同**（每頁字數 P1 2463、P2 3483、P3 3061、P4 2950、P5 3739、P6 2333、P7 3674、P8 11005；總計各 32,708 字） |
| 最小字號 | PyMuPDF 逐頁 span | P1 12.0、P2–P5/P7 11.62、P6 12.75、P8 9.75；無低於 9.75pt 的 span，與 KIT 一致 |

（註：`p8.py compare` 首次嘗試因 `--core-dir/--edition-dir` 須配 `--target` 而 rc=2，補 `--target zh-tw` 後通過；`keydist` 不是 p8.py 的子命令，只有 `extract`/`compare`。）

### TO-FILL 標記：3 處，均正確留空

SVG 中恰好 3 處 TO-FILL：`svg/p2-life.svg`、`svg/p4-sport.svg`、`svg/p5-youth.svg`。均正確留空——對應事件在截稿後發生：12/7–13 天氣 + 12/9–10 鋒面；12/2、12/4、12/5、12/6 TPBL 賽果 + 壁球公開賽賽果；12/5 現場報導 + 阿信 12/6 + AAA 得獎名單。

### 目檢：8 頁卡片全部看過

`cards/p1-front.png` … `cards/p8-test.png` 逐頁目檢：無溢出、無重疊、無截斷文字、無頁腳碰撞；刊頭、徽章、圖片、圖說、TO-FILL 框完整；P8 答案在頁底乾淨收尾。P2/P3/P4/P5/P7 目檢確認上述荷蘭語獨佔框（問題 1–6）。次要觀察（不計問題）：P4 Q51 下方留白較大（習題提前結束，設計如此）；P8 Q124 選項折兩行（正常）。P5 注釋／答案中「dollar」譯「元」（如 "Prijzen van 2.880 tot 6.880 dollar"、Q68 "1.980 dollar"）與新台幣有歧義，但全版口徑一致，不計為問題。

### 事實核查：全部核實，零事實錯誤

逐項以公開來源核對（2026-12-06 檢索）：

- **耶誕城 Christmasland**：12/12–13、18:00–22:00、19 組；GENBLUE 12 日開場、盧廣仲 12 日壓軸，小男孩樂團 13 日開場、玖壹壹 13 日壓軸；12 日首場虛實共演；11/13–12/27；主題「萌幻旅行」；11/25 新聞稿（newtaipei.travel）。
- **金馬 63**：《雙囍》3 項（導演／男主角／剪輯）、《功夫》3 項（造型／動作／視效），並列最多（Dcard、readcine、SinoBridge Times）。
- **Stray Kids 台北大巨蛋**：12/12 週六 18:00，全台唯一場；一般票 2,880–6,880、VIP 7,880；截稿時（約 11/30）售罄（tixCraft／linego／kakiout；encoretaiwan.com 12/5 顯示仍有票，疑為後續釋票，不構成問題）。
- **TPBL**：12/12 14:30 特攻–雲豹、17:00 夢想家–國王；12/13 14:30 特攻–海神、17:00 夢想家–戰神（tips.gg／betexplorer 的 UTC 時間換算一致）；截至 11/28 戰績海神 4-2 第一、國王 3-2 第二，與 12/5 榜單一致（國王 12/2、12/4 連勝後 5-2，海神 12/5 勝後 5-2）；12/2、12/4、12/5、12/6 六場先前賽果全部確認（國王–戰神 104:99 12/2；國王–雲豹 98:79 12/4；海神–雲豹 143:102、攻城獅–戰神 96:92 12/5；海神–夢想家、攻城獅–雲豹 12/6）。
- **德國聖誕市集台北場**：12/11–13、84 攤、11:00–21:00（週日至 20:00）、圓山花博園區廊道廣場；MEISSEN 與 Wendt & Kühn 首度來台，MEISSEN 釉上彩繪示範（taiwan.ahk.de）。桃園場 12/18–20（P7 預告正確）。
- **香港冬日巡禮**：11/18–1/5、三區、22 米聖誕樹、12 米蒸汽火車、10 萬+優惠（HKTB 新聞稿）；銅鑼灣自 11/25（5news、jetsobear）；中環燈光秀 18:00–23:00、每 30 分鐘一場（ohmyhk、vieasia；jetsobear 的 19:00 是亮燈時間誤讀，18:00 已確認，正文正確）。
- **大雪**：2026-12-07 週一 10:52 交節，農曆十月廿九，第 21 個節氣（CWA 日曆 via keelunghihi；kaiyunai；lunarnewyear.net）。
- **盤中零股新制**：12/7 起委託 8:30、首盤撮合 9:00（原 9:10）、收盤 13:30 不變（證交所公告 PDF + 工商時報 12/1）。
- **聖嬰／暖冬**：海洋聖嬰指標 ONI 已達 2.5（氣象署預報中心主任黃椿喜引述）；氣象署 11/26 冬季展望：暖冬機率高，西半部雨量正常至偏多；平流層異常增暖致氣溫震盪加劇（交通部新聞稿 motc.gov.tw；cava.tw）；11/30–12/6 週預報西半部白天高溫 27–31°C，正文「12/2 起轉偏東南風、白天高溫可到 30°C」一致。
- **12 月新制**：健康幣 12/1 上午 10 點開放兌換、滿 1,000 幣取得使用資格；國旅平日住宿補助延至 12/31；LINE Pay Money 乘車碼 12/1 起納入 TPASS 2.0 常客優惠累計；EZ WAY 12/3 起擴大健保卡驗證（managertoday.com.tw；applealmondrealty.com；keelunghihi.com.tw）。
- **士林官邸菊展**：11/27–12/13、主題「菊映方圓」、15 大主題展區、約 13 萬盆（ETtoday 引述；台北市公園處 11/27 新聞稿）；去年累計約 45 萬人次（picnicstory.tw 2025 年數據：最終週前夕接近 45 萬）。
- **阿凡達：火與燼典藏版**：12/8 發行數位版與 4K UHD，12 段刪減／加長片段、9 小時以上花絮（20th Century Studios 公告 11/11，via Collider／dadarocks.com）；電影 2025-12-19 美國上映，12/19 為上映一週年。
- **12/11 上映三片**：《紐約古書店尋寶記》（紀錄片，cutenews.tw）；《暴雪》韓國懸疑片，金倫奭×具教煥，台灣 12/11 上映（PopDaily；采昌國際）；《M.I.S.S.I.O.N. 歌劇般的潛入搜查官》日本音樂喜劇，道枝駿佑主演，台灣 12/11 上映（ZEEK 玩家誌；moviereleaseradar.com）。
- **AAA 2026**：12/5–6 高雄國家體育場，兩天共 10 萬席售罄；Day 1 主持周子瑜＋成韓彬、Day 2 張員瑛＋池昌旭（asiaartistawards.com；緯來新聞網；ize.co.kr）。
- **12/5–6 演唱會**：劉若英《飛行日》12/5 18:30 台北小巨蛋（KKBOX；維基小巨蛋列表）；JANNABI 亞巡最終站 12/5 18:00 台北流行音樂中心，票價 1,980–4,980（KKTIX 官方）；Stray Kids 香港 12/5 啟德體育園（the-frequent-traveler.com.tw）；RubberBand《沐光公園》12/5 19:30 西九文化區安盛竹翠公園（jetsobear.com；LIHKG）；香港迪士尼聖誕音樂 Live! 最後兩場 12/5–6 19:15，鋼琴家涂毓麟＋100+ 香港兒童合唱團（ohmyhk.com；magic-tips.app；dtabinote.com）；阿信《ASHIN A:LIVE》12/6 週日 19:00 台北小巨蛋，出道至今創作超過 246 首，票價 800–4,500（相信音樂引述 via applealmond.com；asiadaily.org；台北小巨蛋公告）。
- **HBL**：115 學年度，男 12 強複賽 12/14–12/20、女 12 強預賽第二階段 12/19–12/27，新竹縣立體育館（kikinote.net；中華日報；coolbar.life）。
- **香港壁球公開賽**：11/30–12/6，PSA 白金級（香港賽馬會；HKTB；香港政府新聞網）。**香港國際遊艇展**：12/3–6，西貢白沙灣遊艇會／Club Marina Cove，第 27 屆（epropulsion.com）。

## 不計為問題的說明

- 解說層荷蘭語化（欄目標籤、習題注釋、框內第二行、頁腳 `荷蘭語講解`）為 KIT 授權範圍，翻譯本身經抽查無誤。
- P5「dollar」譯「元」：全版口徑一致，不計問題（見目檢）。
- 菊展「去年約 45 萬人次」與公園處新聞稿「每年吸引 60 萬人潮」口徑不同：前者為 2025 年實際累計（最終週前夕接近 45 萬，picnicstory.tw），後者為官方概數宣傳語；正文寫「約 45 萬」有來源支撐，不計問題。

## Scratch 目錄

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-zh-tw-nl-round1/`：`checks.log`、`p8-extract.log`、`p8-extract-nl.json`、`p8-compare.log`、`p8-compare-nl.json`、`freeze-diff.log`、`freeze-diff-nl.json`、`occlusion.log`、`occlusion-nl.json`、`print-web-text.log`、`cjk_pure_diff.py`、`cjk-pure-diff.log`、`cjk_element_diff.py`、`cjk-element-diff.json/.log`（舊版，已被 `cjk_pure_diff.py` 取代）。

## 修復指引（給修復 agent，非本報告執行範圍）

1. 按問題 1–6，從 `production/2026-w50/core-zh-tw/svg/` 對應頁面、對應座標逐字節恢復六段中文；荷蘭語譯文保留為第二行（HBL 框除外，只恢復中文）。
2. 恢復後重跑 `checks.py`、`freeze.py diff --strict-cjk`、`p8.py compare`、遮擋審計，並重新目檢 P2/P3/P4/P5/P7 相關框（注意 freeze.py 測不到整段刪除，須以 CJK 元素比對複核）。
3. 本報告未改動產品任何檔案（除本報告自身）；未提交、未推送、未執行 `lint --write`。
