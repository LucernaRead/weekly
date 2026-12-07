結論：定稿 (FINAL) — 零問題

# W50 zh-tw-ko 校對 round 4（獨立全量，2026-12-07，build-12 sync #2 確認輪）

校對員與 sync 執行者不同人。只校對，未改產品、未 commit、未 push、未跑 lint、未動渲染鎖與推循環。本輪是 POST-SYNC #2 確認輪：驗 build-12（sync #2）是否正確填入晚間項目、round-3 blocker F1 是否修妥、round-2/3 已確認項是否未變。判定標準：本輪範圍內零問題才算 FINAL。本輪 **0 個 blocker，0 個問題**，故定稿。

## §1 產品（校對首尾各測一次，SHA 與任務書一致）

| 產品 | 字節 | SHA-256（開工 / 終測，一致） |
|---|---|---|
| print `Lucerna-VOL7-zh-tw-ko.pdf` | 10,570,797 | `edb3fb7892dff6237c3bdc7570dd56f6a2e35a13cae0eba52870aa69af5fa4f0` |
| web `Lucerna-VOL7-zh-tw-ko-web.pdf` | 2,018,186 | `451d7c7d3e8bf1820726b3fa9e92de17b17ced47842c5423e898d5c732c69e20` |
| `2026-w50-zh-tw-ko.text.md` | 61,616 | `3df8fb28a4298573f227bc477728d09c42ef848e7698ff2e0abddd9bc198fa06` |
| core build 12 print `core-zh-tw/Lucerna-VOL7.pdf` | 9,685,731 | `dcf10a2112735762ce6c47563374e62b4342e3e26fa63ccff41c15d8bd932c5b` |

## §2 Round-3 blocker F1 已修妥（Stray Kids 門票）

- **正文五處**均為「門票還在賣」：P1 頭條段、P1 Stray Kids 段、P5 正文、P5「Stray Kids 小檔」門票欄、P6「數字一覽」Stray Kids 欄。韓語 gloss 兩處均為「티켓은 아직 판매 중이다」（票還在賣）。
- **題目已改指 AAA**：Q8 填空「AAA 兩天的門票已經 ___。」鍵「賣完」；Q106「AAA 兩天的門票怎麼樣？」鍵 B「全部賣完了」；Q114「AAA 兩天的門票已經賣完了。(A. 錯 · B. 對)」鍵 B。AAA 兩天 10 萬張門票售罄為真（beautipin：兩天共 10 萬個座位全數售罄）。
- **無殘留**：全期「賣完」僅 3 處，皆 AAA 語境（Q8 鍵、Q106 選項 B、Q114 題面）；SVG 內「賣完」僅 p7×1（Q106）、p8×2（Q114 + Q8 鍵），皆 AAA；「매진」10 處皆 AAA 語境（P5 gloss「10만 장이 매진됐다」、P7 生詞欄、P8 鍵注）。Stray Kids 語境零「賣完」/「매진」。
- **新鮮獨立再驗（2026-12-07 06:18 UTC）**：Live Nation Taiwan 官方頁當日爬取仍顯示 12 月 12 日場「尋找票券」（非售罄）；Encore Taiwan 當日爬取仍載「tixCraft showed tickets still on sale when read on 5 Dec 2026 at 22:37 Taiwan time」；Dcard / ticketjam 當日仍有求票、讓票。tixCraft 官方頁直讀仍回 401（與 round 3 及 sync 相同，本輪依指示不再重試）。結論：**「門票還在賣」成立**，F1 閉合。

## §3 三個 build-12 填入框與 core build 12 逐字一致

中文正文逐字比對 core `2026-w50-zh-tw-en.text.md`（僅去韓語 gloss / 英語 gloss 詞）：

- **P2 天氣框**：12/7–8 台北白天 30°C 左右；12/8 鋒面接近、12/9 通過、東北季風增強、北部轉涼；**12/10–12 台北白天 21–23°C、早晚 19–20°C**；13 日季風減弱、氣溫回升、台北 19–25°C。與 core 一字不差。新鮮驗：weather.com 當日 10 日預報台北 12/10 低 19°C、12/11 低 20°C、12/12 低 20°C——「早晚 19 到 20°C」準確；12/12 白天今讀 24°C（12/6 讀數為 23°C，1° 預報漂移，見 §8 O8）。
- **P4 賽果框**：國王 104–99 戰神（12/2）、國王 98–79 特攻（12/4）、海神 143–102 雲豹（12/5，半場 84 分、全場 143 分破聯盟紀錄）、攻城獅加時 96–92 勝戰神（12/5，隊史例行賽第 100 勝）、海神 109–107 夢想家（12/6，蘇文儒 0.2 秒準絕殺，海神 4 連勝）、攻城獅 87–78 特攻（12/6，陳力生 20 分，主場二連勝）、女單冠軍艾舒比妮 3–2 勝艾哈瑪美、男單冠軍阿薩爾 3–0 勝柯爾。與 core 一字不差。新鮮驗：TSNA / D6star / Stadiro 證實 12/6 兩場（109–107、87–78、0.2 秒準絕殺、4 連勝、陳力生 20 分）；PSA 官方證實壁球決賽 ElSherbini bt El Hammamy 3–2（3–11, 8–11, 11–6, 11–4, 11–6）、Asal bt Coll 3–0（11–9, 11–6, 11–5）。**柯爾（Coll），全期零「高爾」**。
- **P5 現場框**：劉若英小巨蛋 3 小時、27 首歌、4 年 53 城 112 場；JANNABI 唱了《淚橋》；Stray Kids 香港 30 首歌、安可兩次、8 人全員；RubberBand 西九 3 小時、29 首歌、安可兩次、6 號唱了《夢之延續》；AAA 第一天大賞 ATEEZ、RIIZE、ITZY、影帝金宣虎、影后高允真、告五人得獎、高允真一人三獎；第二天 TXT、CORTIS、NMIXX；第二天演員大賞朴志訓、邊佑錫、金裕貞；阿信 33 首歌、安可兩次。與 core 一字不差。新鮮驗：PEP.ph / beautipin / t2online 證實第二天大賞（TXT、朴志訓、CORTIS、NMIXX、邊佑錫、金裕貞）；KKBOX 歌單「33 首歌曲」證實阿信 33 首，PTT 歌單一安、二安證實安可兩次。

## §4 時態一致性全掃（M1 課題）

- 全期「今晚」0 次；「將於」「即將」0 次。12/6 項目（TPBL 兩場、壁球冠軍、AAA 第二天、阿信）一律過去式表述，結果已印在框內，無「即將開打」類殘留。
- 未來式僅用於 12/7 之後：12/12–13 TPBL 四場、12/11–13 德國市集、12/12 Stray Kids 台北場、HBL 複賽 12/14 起。時態與刊期（12/7–13）一致。
- 唯一近似項：P5 阿信句「12 月 6 日（週日）晚上 7 點在台北小巨蛋」無顯式過去標記，但與 core 逐字相同、現場框已印「阿信 33 首歌，安可兩次」，不構成時態缺陷（見 §8 O7）。

## §5 《雙囍》3 項

P3 正文「《雙囍》得了 3 項，與《功夫》並列本屆最多」；Q29 鍵 A、Q38 鍵 3、Q119 鍵 A；P6 配對 d 與電影小檔一致；與 core build 12 一致。金馬 63 官方：雙囍 導演／男主角／剪輯 3 座，功夫 視覺效果／造型／動作 3 座（round 3 已驗）。

## §6 門禁獨立重跑：17 項全通過

沿用 round-3 harness（`gates_zh_tw.py`，路徑改至本輪 scratch）。日誌 `gates/gates-ko-round4.log`、JSON 在 scratch `gates/`：

| 門禁 | 結果 |
|---|---|
| run_log（HEAD/FLOW/BOXTITLE 0，TOTAL 150） | 通過（本輪親跑 run.py：TOTAL 150，A2 44／B1 74／B2 32，頁數 10/18/18/18/18/18/12/38，題型 67/54/16/12/1，0 溢出，rc=0；重跑後 8 個 SVG SHA 逐字節不變） |
| `checks.py`（含 SIMP_ONLY） | PASS |
| freeze baseline | 8/8 SVG byte-identical；core SVG 未被改動 |
| freeze diff `--strict-cjk` vs core | 已記錄 + 裁定 PASS：新增 CJK 5,484 字、381 個不同字全為 Hangul，新增漢字 0（字符級多重集差分）；Latin 新增 69（皆為韓語層內英文／數字／NT$ 票價／隊名／P8 鍵注等預期內容） |
| p8 extract + compare vs core | 150/150，CLEAN，keydiff=[] |
| 單字母鍵分布 | A 28／B 26／C 25 = core |
| print==web 文字層 | 8/8 頁 posdiff=0 msdiff=0（P1 161 · P2 249 · P3 244 · P4 260 · P5 295 · P6 237 · P7 264 · P8 958）；pdftotext print 53,721 B／web 53,722 B（差 1 個尾換行，符前例） |
| P8 最小字號 | min 9.75pt，median 9.75pt，1,059 spans；各頁最小值 ≥9.75pt（P1 12.0 · P2–P5/P7 11.62 · P6 12.75 · P8 9.75，print/web 相同） |
| P8 level chips | A2 8／B1 20／B2 10 = core |
| §1.1 SVG audit | off-palette 0，無 gold，0 stroked rects，VOL.7 計數 10 = core，paper #fbfaf6 在，footer middle-dot 0 |
| spill_sweep／occlusion | 0／0 flags（core 0，NEW vs core 0） |
| boxtitle | 0 DEFECT／0 OBSERVE |
| TO-FILL | 0 = core 0 |
| `.text.md` vs SVG | CJK+Hangul 多重集完全一致（md-only 0，svg-only 0，以 `<text>` 元素計） |
| 鍵連續性 | 答案區題號 1–150 連續 |

變更範圍核對（build-11 → build-12 SVG SHA）：p1、p2、p4、p5、p6、p7、p8 變動，p3 逐字節不變——恰為預期變更範圍。

## §7 150 題逐項重驗：全部通過

- Registry 重推 TOTAL 150，題號 1–150 連續；級別／頁數／題型分布見 §6。
- 填入內容相關鍵逐題從題干＋正文重推，全部一致：Q8 賣完（AAA）、Q13 B（P2 正文「12 月 2 日起轉偏東南風，白天高溫可以到 30°C」）、Q23 B（31−17=14）、Q41 B（17 天）、Q47–64（TPBL／壁球／遊艇展：C/A/C/B/C/A、特攻／國王／戰神／1／6／西貢／C/B、配對 a/b/c/d）、Q65–82（Stray Kids／AAA／阿信：A/B/C/B/A/C、大巨蛋／飛行日／亞巡／沐光公園／10／246／B/C、配對 a/b/c/d）、Q98 2,880、Q106 B（AAA）、Q114 B（AAA）、Q29 A／Q38 3／Q119 A（雙囍 3 項）。
- 算術全驗：6,880−2,880=4,000；980×2=1,960；31−17=14；11/27–12/13=17 天；12/11–12/13 隔 2 天；12/7–12/13 隔 6 天。Q150 範文 147 字，與 P8 註一致。
- Registry 與 p8-extract 鍵唯一差異為 Q150（開放寫作題），屬預期表示差異，非缺陷。
- 日期星期複核（Asia/Taipei）：12/5 週六、12/6 週日、12/7 週一、12/8 週二、12/11 週五、12/12 週六、12/13 週日，均與正文一致。

## §8 八頁逐張目檢：全部乾淨

從現行 print PDF 新渲染 PNG（100 dpi）逐張看過：P1–P8 均無截斷、無重疊、無缺圖、無版外英文（家具除外）、無頁腳侵入。P1 Stray Kids 頭條「門票還在賣」醒目；P2 天氣框「早晚 19 到 20°C」在框內、韓語 gloss 3 行在框內；P4 賽果框六場＋壁球冠軍在框內、韓語 gloss 在框內；P5 現場框＋Stray Kids 小檔「門票：還在賣」在框內；P6 數字一覽「門票還在賣」在框內；P7 Q106 在版內；P8 答案區四欄排滿無溢出，Q8／Q106／Q114／Q29／Q38／Q119 鍵注可讀。

## §9 紅線與其餘一致性核查

- **紅線掃描**：全文檢索國際政治關鍵詞，唯一命中「獨立」為「韓國獨立搖滾 JANNABI」，非政治。無國際政治內容。
- **韓語層中文殘留**：新增漢字 0（freeze diff 字符級）；韓語層中漢字均為有意保留的中文詞形括注或題目引用句，無 stray 中文。
- **簡體字掃描**：SIMP_ONLY 0 命中（checks.py PASS）。
- **ABSTRACT.txt**：未變（331 字節，韓語，與本期一致）。
- **P7 金句**：8 句均摘自本期正文（round 3 已驗，未變）。
- **「上週六場」**：12/2×1 + 12/4×1 + 12/5×2 + 12/6×2 = 6，數目一致。

## §10 觀察項（非阻擋，沿用 round-3）

- **O3（延續）**：Q39 鍵注韓語仍寫「약 13만 송이의 국화」（송이≈株），與中文題面「約 13 萬盆」單位不一致。數字 13 萬無誤，不影響作答；sync 未改，留待下輪。
- **O5（已部分處理）**：P2 天氣框韓語 gloss 由「30°C를 넘는다」改為「12월 7~8일은 여전히 덥고 타이베이는 32°C까지 오른다」——與 12/7 預報高溫 32°C 相符，比中文「30°C左右」更精確，無誤；(b) gloss 省略「12 月 8 日晚上鋒面接近」與「早晚 17 到 20°C」，屬摘要壓縮，可接受。
- **O6（延續）**：P5 現場框「6 號唱了《夢之延續》」——「6 號」指 RubberBand 主唱 6 號（明周證實），不是 12 月 6 日；短句無主語說明，學習者易誤讀為日期。sync 未改，留待下輪。
- **O7（新增）**：P5 阿信句「12 月 6 日（週日）晚上 7 點在台北小巨蛋」無顯式過去標記，但與 core 逐字相同、現場框已印結果，不構成缺陷，僅記一筆。
- **O8（新增）**：天氣框「12/10–12 台北白天 21–23°C」——當日新讀 12/12 白天為 24°C（12/6 讀數 23°C），屬預報逐日漂移；早晚低溫 19/20/20°C 與「早晚 19 到 20°C」完全相符。非缺陷。

工作日誌：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-zh-tw-ko-round4-dec06/`（`gates/gates-ko-round4.log`、`gates/`、`run-ko.log`、`svg-shas-before.txt`、`svg-shas-after.txt`、`print-p4p5.txt`、`pg-1.png`～`pg-8.png`）。
