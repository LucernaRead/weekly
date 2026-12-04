# 校對第 1 輪報告 — 2026-w50-fr-zh-tw（法語 × 繁體中文）

- 版次：Le Lucerna 法語週報 VOL.7，刊期 2026-12-07–2026-12-13
- 校對員：第 1 輪獨立校對，2026-12-01（UTC 12-01 凌晨）
- 校對範圍：本版全部內容（P1–P8 正文、150 題、答案附錄、講解層、門禁只讀重跑、8 版卡面目檢）
- 工作日誌：`hidden_files/w50/scratch-fr-zh-tw-proof1/`（門禁輸出、print/web 文字層、post-gates 副本）

## 結論：未定稿

**未定稿。問題清單共 2 項：P0 核心級 1 項（Q58 自相矛盾，3 處印出位置 + P8 答案注記），次要版級 1 項（P8 答案注記 Q126 時段寫錯）。**

其餘 149 題重推無誤；門禁除 `audit_freeze_diff.py` v2（因 P0 漂移而 FAIL，見問題 1 证据 4）外全部復現通過；8 版卡面目檢無溢出、無遮擋，4 處去 gloss 欄頭與 P8 Atget 圖落位均復核無誤。

> 紅線遵守：只讀核驗，未改任何版文件；未重渲染、未跑 insert.py、未 commit、未 push、未發 Discord；未取渲染鎖；未手改 index.json；只在 `production/2026-w50/` 與 `hidden_files/w50/` 內工作。

---

## 問題清單

### 問題 1（P0，核心級）：Q58 題幹、答案注記與 P4 辯論框，同版內與 P4 法甲第 12 輪賽果表自相矛盾

**印出位置（3 處 + 答案注記 1 處）：**

| 位置 | 印出文字 | 事實 |
|---|---|---|
| P4 MICRO-DRILLS，Q58（`content34.py:193`，P4 SVG、`cards/p4-sport.png` 目檢確認） | « Marseille a perdu contre ___ , le promu. » | 錯。見下 |
| P8 RÉPONSES，Q58 答案注記 | « 58. Le Mans（勒芒在客場擊敗了馬賽）» | 錯。見下 |
| P4 LE DÉBAT（`content34.py:161`，P4 卡面目檢確認） | « Le Mans peut-il rester en Ligue 1 après sa victoire à Marseille ? » | 錯。見下 |
| P4 正文賽果表（同一版） | « Le Mans – Lille 2-1, le promu continue de surprendre ; … Auxerre – Marseille 0-2 » | 對（經外部核實） |

**證據：**

1. **同版內矛盾。** P4 賽果表印明：第 12 輪勒芒主場 2-1 勝里爾、馬賽客場 2-0 勝歐塞爾。馬賽在第 12 輪是贏球一方，從未輸給勒芒；勒芒第 12 輪贏的是里爾（主場），不是在馬賽贏球。Q58 題幹預設「馬賽輸給了升班馬勒芒」，與同版賽果表直接衝突；辯論框「在馬賽的勝利」同樣不存在。
2. **外部賽果核實（2026-12-01 聯網查證）。** 第 12 輪 9 場比分與本版賽果表逐場一致：Brest–Paris FC 1-0、Angers–Lens 2-5、Le Havre–Strasbourg 1-3、Le Mans–Lille 2-1、Nice–Troyes 4-1、PSG–Lorient 2-0、Auxerre–Marseille 0-2、Toulouse–Rennes 3-2、Lyon–Monaco 1-3；共 33 球。來源：lepetitlillois.com、pari-ligue1.fr、universdusport.fr 等多家一致。另：馬賽確曾 2-3 輸給勒芒，但那是**上一輪（第 11 輪）**，多家報導明寫 « une semaine après son incroyable défaite contre Le Mans (2–3) »——題幹極可能誤用了上一輪賽果。
3. **核心已修，本版仍是修前快照。** `core-fr/content34.py`（2026-12-01 02:43 UTC，fr-core fix1）已改為：辯論框 « …après sa victoire contre Lille ? »、Q58 « Lille a perdu contre ___ , le promu. »；核心 `.text.md` 第 557 行同為 « 58. Lille a perdu contre ___ , le promu. »。本版 `content34.py:161/193` 仍印舊版「Marseille / victoire à Marseille」，即本版取自 fix1 之前核心快照。
4. **凍結審計已漂移。** 本輪只讀重跑 `audit_freeze_diff.py`（v2，326 條凍結字面）：**AUDIT: FAIL**，僅 2 條字面數量變化，且恰好就是上述兩句（`Le Mans … victoire contre Lille` 核心 1 處／本版 0 處；`Lille a perdu contre ___` 同）；新增數字 token 0 個。KIT §四所寫「audit PASS」是建版當時（核心未修前）的結果，現已過期——此 FAIL 是問題 1 的同一根源，不另計問題。
5. **答案鍵本身無辜。** 填空答案仍是 Le Mans（里爾確實輸給了勒芒），故 `p8.py compare` 仍為 CLEAN（keydiff=[150]，見門禁節），門禁未攔住此錯——錯在題幹與辯論框，不在答案鍵。

**定性：** 核心級問題（源自核心，不另派版級修復）。修復方向（供協調員／核心 fix1 參考，本輪不動手）：將本版 Q58 題幹、辯論框、P8 答案注記同步為當前核心寫法（Lille 取代 Marseille；答案注記「勒芒在客場擊敗了馬賽」須改為「勒芒主場 2-1 擊敗里爾」一類準確寫法），重建後須另派整輪校對。

### 問題 2（次要，版級）：P8 答案注記 Q126 時段寫錯（晚上 ≠ 下午）

- **位置：** P8 RÉPONSES 第 8 版答案區，`expl.py:316`（`n_read2`）：« 126. B（晚上出門去看燈光）»。
- **證據：** P8 閱讀短文 C 節原文為 « L'après-midi, ils vont voir les lumières de Lyon »（下午去看燈光）；答案字母 B 正確，唯中文注記把下午寫成晚上。對照同組其餘時段注記均正確：125. A（早上起來先讀報紙，原文 Le matin ✓）、127. A（晚上準備聖誕禮物，原文 Le soir ✓）、128. A（星期一早上要去上學，原文 lundi, c'est l'école ✓）。
- **定性：** 繁體中文講解層一字之誤，版級可修（改 `n_read2` 為「下午出門去看燈光」），建議與問題 1 同批重建時一併修正。

---

## 150 題逐題重推結果

方法：以 `.text.md`＋`content*.py`＋SVG 文字層為準逐題重推（題幹、選項、答案鍵、配對字母對照 SVG 原位）；日期用 `date -d`（Europe/Paris）逐項驗算；數字逐項驗算；法語金句逐字對照正文；配對題 5 組對照 SVG 印出字母。

- **總數：150 題，149 題無誤，1 題有誤（Q58，問題 1）。**
- 按版：P1 Q1–10 ✓；P2 Q11–25 ✓；P3 Q26–43 ✓；P4 Q44–61（除 Q58 外 ✓）；P5 Q62–78 ✓；P6 Q79–96 ✓；P7 Q97–108 ✓；P8 Q109–150 ✓（除 Q126 答案注記一字之誤，問題 2；題目與答案字母本身無誤）。
- 答案附錄：RÉPONSES 區題號 1–150 齊全，無缺漏、無多餘；`.text.md` VOL.8 指向 16 處，與 KIT 一致。
- 配對題 5 組對照 SVG 印出字母全部一致：P2 Q22–25（a/b/c/d）、P4 Q49–52（a/b/c/d）、P5 Q73–76（a/b/c/d）、P6 Q85–88（a/b/c/d）、P8 Q140–144（a/b/c/d/e）。
- 金句 8 句逐字出自本期 P1–P6 正文，核對 8/8（P7 所標頁碼全部正確）；範文《Mon samedi 12 décembre》實測 97 詞，在 80–100 詞要求內。
- P7 易錯診所 Q105–108 改正句全部正確；P8 E 節 `stem_e1`–`stem_e5` 為凍結法語原文，與核心一致。

## 日期、數字、人名、地名核對

- **星期全部正確**（`date -d`，Europe/Paris）：2026-11-29 週日、11-26 週四、11-28 週六、11-18 週三、11-22 週日；12-01 週二、12-05 週六、12-07 週一、12-08 週二、12-09 週三、12-10 週四、12-11 週五、12-12 週六、12-13 週日、12-17 週四、12-19 週六、12-20 週日；2027-01-02 週六、01-03 週日、01-04 週一、02-06 週六、04-18 週日。
- **算術全部正確：** Smic 淨額 1 501,94 − 1 477,93 = 24,01；+1,624% ≈ 文中 1,6%；時薪 12,31 × 1,016 = 12,507 ≈ 12,51；法甲第 12 輪 9 場進球 1+7+4+3+5+2+2+5+4 = 33；橄欖球 40-34：雙方各 4 達陣（20 分）＋法國 4 轉換＋4 罰踢（20 分）= 40、南非 4 轉換＋2 罰踢（14 分）= 34，與「79 分鐘 33-34 落後、終場哨後達陣反超」一致；natalophobie 3 600/110 ≈ 32.7 倍 ≈ +3 200%、12 300/350 ≈ 35.1 倍 ≈ +3 400%。
- **外部事實抽查（2026-12-01 聯網核實，均與本版一致）：**
  - 橄欖球：法國 40-34 勝南非，11 月 29 日 Twickenham，首屆 Championnat des nations 決賽，Attissogbe 終場哨後達陣、法國一度 13 人應戰、法國升至世界第一（FFR、Reuters、AFP 報導一致）。
  - 法甲第 12 輪：9 場比分全如上表；Sima 11 月 28 日客戰昂熱獨進 5 球、Lens 5-2 勝（12 年來首個法甲單場 5 球）。
  - Téléthon：第 40 屆，12 月 4–5 日，代言人 Patrick Fiori、大使 Gabin（France Télévisions、AFM-Téléthon 官網一致）。
  - 法國小姐 2027：12 月 12 日週六 Futuroscope、31 位候選人、主題 « Les Miss et la mode »、Mandy Goudal（Poitou-Charentes）38 歲兩孩史上最年長、Marie Villez（Picardie）常識測試 16,5/20、Hinaupoko Devèze（Miss France 2026）加冕繼任者、TF1 21 h 10（Wikipedia、TF1 Pro 資料一致）。
  - 星學院：第 14 季，11 月 28 日 face-à-face 專場 Ydriss（19 歲）被學員 4-2 淘汰（支持 Brieuc）、Mélina 觀眾救回、Leeloo 教師救回、Cameron 擊敗 Félix（« Couleur menthe à l'eau »）獲豁免並開場 12 月 5 日專場、剩 10 名學員。
  - 其餘核心事實（Smic 數額、參議院票數 201–124／194–119、日程表票數 115–1／458–0、民調區間）為核心版凍結內容，本輪核對內部一致、無新增矛盾；未發現其他事實錯誤。

## 繁體中文講解層核對

- `expl.py` 310 鍵齊全，`n_` 鍵 128/128 與核心 1:1；`note_wrap` 為 `half`，`gloss_prefix` 為 `譯注｜`；`stem_e1`–`stem_e5` 為凍結法語原文。
- 簡體字掃查：以常用簡體獨有字表掃 `.text.md`、`expl.py`、`ABSTRACT.txt`，**CLEAN**（僅「文」等簡繁同形字；「冠」簡繁同形，KIT 所述探針誤報屬實，非問題）。全文無「台湾」等簡化寫法；「里」用於里昂等專名，符合繁體用法。
- 法語正文與繁體中文講解逐項對照，除問題 2 外無錯譯、無互譯痕跡。已查核一處疑似錯譯並排除：P6 « Le texte part en commission mixte. » —「法案回國民議會。」——該譯文忠實轉譯核心版 `expl.py:133` 自身的法語釋義（« Le texte repart à l'Assemblée. »），與簡體版寫法一致，屬核心既定釋義，非本版問題，不列入清單。

## P1–P8 逐頁目檢（`cards/*.png`，8 版全看）

- **P1：** 無溢出；刊頭、徽章（法語正文　繁體中文講解）、議程表、預算框、1920 年法國隊圖、快問快答均正常；頁腳「第1版／共8版」。
- **P2：** 無溢出；勃魯蓋爾圖、DIRE LA DATE 表（星期與日期搭配正確）、練習 A–D 排版正常。
- **P3：** 無溢出；**head_zoom「ZOOM　LES CHIFFRES DE LYON」已去 gloss、法語原文不動、未出框**；梅里愛圖、DATES À RETENIR 正常。
- **P4：** 無溢出；**head_chiffres「LES CHIFFRES DU SPORT」已去 gloss、未出框**；賽果表、Q58 題幹、辯論框均如問題 1 所印（目檢確認印出位置）；配對題 a–d 正常。
- **P5：** 無溢出；**head_sortir「OÙ SORTIR CETTE SEMAINE」已去 gloss、未出框**；夏雷海報、週三電影欄正常。
- **P6：** 無溢出；**head_3dates「TROIS DATES POUR COMPRENDRE」已去 gloss、未出框**；日程表、LE DÉBAT、APRÈS LE VOTE 正常。
- **P7：** 無溢出；利特雷版畫、8 金句、診所、讀者來信（已明確標注編輯部示例、非真實來信）、VOL.8 預告正常。
- **P8：** 無溢出；**Atget 圖已落位**（SVG 實測：`<image x="1439.5" y="2067.5" width="422.5" height="300">`，答案鍵流止於第 3 欄 y=2057.5，與 KIT 一致；卡面目檢圖在右下角正常呈現）；A–H 節、範文、全部答案附錄正常；Q58 答案注記與 Q126 注記如問題清單所印。

## 門禁只讀重跑結果（本輪實測，輸出見 scratch 目錄）

| 門禁 | 本輪結果 | KIT 宣稱 | 是否一致 |
|---|---|---|---|
| 產物 SHA（print/web/.text.md） | print `69eb8fae…` 12,562,400 B、web `db6bc312…` 1,622,082 B、text `2857a2db…` 49,735 B，全部吻合 | 同 | ✓ |
| `freeze.py baseline`（--build 本版，輸出至 scratch 副本） | **8/8 SVG 字節一致** | 8/8 | ✓ |
| `freeze.py diff`（對 core-fr） | 新增 CJK 字符 **2635**；新增 Latin 字串 259（講解層所致） | 2635 | ✓ |
| `audit_freeze_diff.py` v2 | **FAIL**：僅 2 條凍結字面變化（Q58 兩句，見問題 1 證據 4）；新增數字 token 0 | 建版時 PASS | ✗（因核心 fix1 後移而過期，同一根源） |
| `p8.py extract`（--total 150） | 印出注記 **121/150**（parse: joined） | 121/150 | ✓ |
| `p8.py compare`（對核心 P8） | **CLEAN**，missing=[]，extra_count=0，keydiff=[150] | CLEAN keydiff=[150] | ✓ |
| `occlusion_audit.py` | **0 flags**（自檢 6 類陽性對照全部觸發、乾淨對照靜默） | 0 | ✓ |
| `boxtitle_check.py` | 40 titles、388 body lines、**0 DEFECT、0 OBSERVE、0 marginal** | 同 | ✓ |
| 欄頭溢出掃查（sweep，right>1890 或 y>2690） | **0 flags** | 0 | ✓ |
| print/web 文字層逐頁比對（post_gates.py 複製到本輪 scratch 後運行） | **8/8 頁 posdiff=0、msdiff=0**；pdftotext 各 49,971 B、逐字節一致 | 同 | ✓ |
| P8 最小字號（print/web） | min **11.25pt**、median 11.25pt、689 spans | 11.25 | ✓ |
| P8 級別徽章計數 | core = edition = {A2: 16, B1: 15, B2: 7} | 同 | ✓ |
| §1.1 SVG 審計 | paper=True、gold=[]、nearblack=[]、stroked_rects=0 | 同 | ✓ |
| TO-FILL 計數 | SVG 內字面 `TO-FILL` 0 處；`.text.md` 內 VOL.8 指向 **16 處** | 16 處 | ✓ |
| ABSTRACT.txt | 253 B，單行，無 ASCII 雙引號 | 同 | ✓ |
| run.py 總數（KIT 記錄，本輪未重跑渲染） | TOTAL 150（10/15/18/18/17/18/12/42；A2 52、B1 75、B2 23），零 FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE | 同 | —（引用 KIT；本輪以 freeze baseline 8/8 復現 SVG 一致性為證，未重跑 run.py/render.py） |

註：`tools/gates.py` 本身為 W47 nl 版專用腳本（硬編碼 core-nl），不適用於本版；本輪按 fan-out-C 的 `gates_svg.sh`＋`post_gates.py` 相同步驟逐項只讀重跑（`post_gates.py` 複製到本輪 scratch 目錄後運行，未寫入他人目錄）。

## 觀察（非問題，不阻塞）

- P2 DIRE LA DATE「12月10日星期四 — 本週繼續，燈光仍在」：燈光節正期為 12 月 5–8 日，12 月 10 日 festival 本體已結束，但部分作品延至 2027 年 1 月 3 日仍可見，「燈光仍在」字面可成立，表述略寬鬆，不列為問題。
- P5 電視詞彙有幾處意譯式釋義（如 « une chanson — 可以唱的歌 »、« un élève — 學校學員 »），在星學院語境下可理解，非錯誤，不列為問題。

## 待辦（供協調員）

1. 問題 1 為核心級：待 fr-core fix1 定稿後，將本版 Q58 題幹、P4 辯論框、P8 答案注記同步為核心現行寫法（Lille），重建並重跑整輪校對。
2. 問題 2 可與問題 1 同批修：`expl.py` 之 `n_read2`「晚上出門去看燈光」→「下午出門去看燈光」。
3. 重建後 `audit_freeze_diff.py` v2 應恢復 PASS（326 條凍結字面零缺失）；屆時 KIT §四須更新審計結果與新 SHA。
