# 校對第 4 輪報告 — 2026-w50-fr-zh-tw（法語 × 繁體中文）

- 版次：Le Lucerna 法語週報 VOL.7，刊期 2026-12-07–2026-12-13
- 校對員：第 4 輪獨立校對，2026-12-02（校對對象為 core-fr fix3 同步重渲染後產物；舊 round4 派單 13:36 只有提取日誌、未落盤報告，本輪在 round4b 獨立重做全量校對）
- 校對範圍：Q117 同步後產物全量（P1–P8 正文、150 題逐題重推、答案附錄、講解層、門禁只讀重跑、8 版卡面目檢、n_photo2 逐項核查）
- 工作日誌：`/tmp/r4b/`（門禁輸出、SVG 文字抽取、registry、n_ 鍵對照、qcheck；註：15:43 左右指定 scratch 目錄因磁碟配額（EDQUOT，107G 已用）不可寫，本輪小檔案暫存 /tmp/r4b，報告寫入時版目錄已恢復可寫）
- 校對對象（SHA 與大小逐一核對）：
  - 印刷版 `La-Lucerna-VOL7-fr-zh-tw.pdf`：12,563,207 B，8 頁，`958c64e1eac0103fc8c94f29ad8b172135fc2f2a5be53905de4879766f8474a4`
  - 網頁版 `La-Lucerna-VOL7-fr-zh-tw-web.pdf`：1,623,310 B，8 頁，`2f118f344690e62ff4f97401f0a530a91a62f72363425c46e85a8c7c4e7065fd`
  - `.text.md`：49,734 B，1,097 行，`f05e63ef253d26f06574c57d9437736805cfbbfa90520bdb94933972d227d35d`
  - SVG p8：`a419e5e0e2aa7f5c…`（freeze baseline 重建一致，見第十節）

## 結論：未定稿

**未定稿。本輪全量校對發現 1 個問題：Q63 的登記注記 `n_photo2` 錯位——填的是熱內電影的注記「是熱內的電影」，正確注記（學員投票）缺失。**

此問題為**數據層、潛在**：Q63 不在 `PRINT_NOTES` 之列，錯注記在 SVG、兩版 PDF、`.text.md` 五層皆未印出，讀者看不到；全部機械門禁因此全綠（p8 compare CLEAN、audit_freeze_diff PASS）。但講解層數據本身是錯的：正確注記在本版完全缺席，錯注記佔了 Q63 的槽位；且 fix1 的 L1（`n_gp3`「四個時態」）同為不印出的注記錯誤，當時亦作為真缺陷修復。按 SOP §8「一整輪全量校對零問題才算定稿」，本版未定稿。

修復路徑（另派，不由本輪執行）：`expl.py:261` 一行改值 → 重渲染 → 再做一整輪全量校對（round5）；因該注記不印出，預期重渲染後三產物與本輪對象逐字節相同，屆時 freeze baseline 應仍為 8/8。

> 交叉核對：舊 round4 scratch（13:36–13:47）的門禁輸出是對同一批產物跑的（SHA 與本輪對象完全一致）；本輪在 `/tmp/r4b` 獨立重跑全部門禁，結果逐項相同，見第十節。

> 紅線遵守：只讀核驗，未改任何版文件；未重渲染（freeze 重建只寫 /tmp/r4b 副本）、未跑 insert.py、未 commit、未 push、未發 Discord；未取渲染鎖；未手改 index.json；未直接 import 任何 `content*.py`（expl.py 只用 `ast.parse` 讀鍵，registry_check 亦為 AST 解析）；臨時文件只在 `/tmp/r4b/` 內。

---

## 一、問題清單（1 項）

### 問題 1：Q63 登記注記 `n_photo2` 錯位——熱內注記佔了學員投票的槽位（數據層）

- 位置：`expl.py:261`，`"n_photo2": "是熱內的電影"`；登記於 Q63（`content56.py:27`，`f.ex("B1", "单选", "B", E["n_photo2"], "Ydriss a été éliminé... A. par le public　B. par les élèves　C. par les professeurs")`）。
- 錯誤：Q63 問 Ydriss 如何被淘汰，答案 B「par les élèves」。核心版同一鍵為 `"Les élèves ont voté"`（學員投票）。本版填的「是熱內的電影」是 Q30（`n_vf5`）與 Q123（`n_mcq_b7`）的注記——熱內電影《Changer l'eau des fleurs》，與 Q63 完全無關。正確注記（學員投票）在本版源碼中**完全缺席**（`Les élèves ont voté` 及其對應中文在全部 py 源碼中 0 處）。
- 證據（重複值不對稱分析）：核心版 `"C'est Jeunet"` 出現 2 次（`n_vf5`、`n_mcq_b7`）；本版「是熱內的電影」出現 **3 次**（`n_vf5`、`n_photo2`、`n_mcq_b7`），多的一次即錯位。其餘 127 個 `n_` 鍵逐項對照核心皆忠實（見第八節），僅此一處錯位。
- 新鮮核實（2026-12-02）：11 月 28 日 face-à-face 專場，Ydriss 被淘汰——Mélina 觀眾救回、Leeloo 教師救回，學員以 4 票對 2 票支持 Brieuc（Zoé、Noémie、Cameron、Maud 投 Brieuc；Félix、Kylian 投 Ydriss），剩 10 名學員（Orange / Puremédias / Stéphane Larue 一致）。核心注記「Les élèves ont voté」準確；本版注記錯誤。
- 影響範圍（五層核驗）：源碼 1 處錯；SVG 0 處（Q63 不在 `PRINT_NOTES` 內，注記不印出）；`.text.md` 0 處；print 0 處；web 0 處。印出的 Q63 答案為裸「63. B」，本身正確，無讀者可見錯誤。`p8.py compare` CLEAN 與 `audit_freeze_diff` PASS 均只核對印出文字，故未攔截此錯。
- 嚴重度：**次要（數據層、潛在）**——無讀者可見影響，但講解層數據錯誤且正確值缺失；若日後 `PRINT_NOTES` 納入 Q63，錯注記即會印出。
- 建議修法：`expl.py:261` 改為 `"n_photo2": "學員投票淘汰"`（對應核心 "Les élèves ont voté"；措辭可在「學員投票」語義內微調）。重渲染後預期三產物逐字節不變（注記不印出），再做一整輪全量校對（round5）確認。

---

## 二、Q117 核驗（已修復，五層全過）

- 題幹現為 `La finale du rugby, c'était... A. dimanche 22　B. dimanche 29　C. jeudi 26`（`.text.md` 行 989；P8 卡面目檢在位）。
- 五層核驗：`mercredi 26` 源碼 0、SVG 0、`.text.md` 0、print 0、web 0；`jeudi 26` 源碼 4、SVG 4、`.text.md` 4、print 4、web 4（Q117 C 項、Q119 C 項、P1/P6 正文「jeudi 26 novembre」各 1，另見 SVG p8 計 2 處）。
- 三個選項皆為真實存在的日期：dimanche 22（11 月 22 日星期日）、dimanche 29（11 月 29 日星期日，決賽日，答案 B）、jeudi 26（11 月 26 日星期四）；僅 B 是決賽日，題目設計正確。
- 答案鍵 B 未變：`117. B (決賽在 29 日星期日)`，各層在位。
- Q119 未動：`La CMP a échoué... A. lundi 16　B. mercredi 18　C. jeudi 26`，答案 119. C；三個選項亦皆為真實日期（11 月 16 日星期一、11 月 18 日星期三、11 月 26 日星期四）。

## 三、fix1 四處核驗（全部在位）

| # | 位置 | 改後值 | 核驗 |
|---|---|---|---|
| D1 | P6 報刊短語框 `box_senat` | `« Le texte part en commission mixte. » — 法案送交混合委員會。` | source/SVG/.text.md/print/web 各 1 ✓，卡面目檢在位、無溢出 |
| D2 | P8 答案 72 注記 `n_fill5f` | `72. aller（去 Futuroscope 看晚會）` | 各層 1 ✓；舊串「去電影院看場電影」五層全 0 ✓ |
| L1 | P8 答案 99 注記 `n_gp3` | `99. choisir（四個不定式：choisir）` | 源碼 1 ✓；SVG/.text.md/print/web 0——按 FIX1-LOG §一.4，此注記不印出（設計如此）；P7 欄頭「四個不定式 — gagner, voter, s'illuminer, choisir.」已印出 ✓ |
| Q126 | P8 答案 126 注記 `n_read2` | `126. B（下午出門去看燈光）` | SVG p8、.text.md 答案附錄在位 ✓（對應正文 `L'après-midi, ils vont voir les lumières de Lyon`） |

- 附註：舊串「法案回國民議會」在各層仍有 1 處，係 P2 議程表另一事實（社保法案 12 月 7 日回國民議會），未動、正確，非 D1 殘留。

## 四、Q58 核驗（正確，不列為問題）

- 現行版為 J11 寫法：題幹 `Lille a perdu contre ___ , le promu.`、辯論框 `après sa victoire contre Lille`、答案注記 `58. Le Mans（勒芒主場 2-1 擊敗里爾）`，三處在位。
- 新鮮核實（2026-12-02）：J12 勒芒主場 2-1 里爾（2026 年 11 月 28 日）；J11 馬賽主場 2-3 負於勒芒亦屬實（theScore：「followed up a 3-2 win in Marseille last weekend」）。兩輪事實皆真，Q58 正確。
- `audit_freeze_diff` 本輪為 PASS（見第十節）：核心與本版的 Q58 兩句已不再差異——核心 fix 後與本版同步，此前的裁定 FAIL 已消除。

## 五、150 題逐題重推結果

方法：以 `.text.md`＋SVG 文字層（8 版全部精讀）＋PDF 文字層為準逐題重推（題幹、選項、答案鍵、配對字母對照 SVG 原位）；registry（AST 解析，不 import 源碼）與印出答案機械比對 0 差異；日期用 `date -d`（Europe/Paris）逐項驗算；數字逐項驗算；法語金句逐字對照正文；配對題 5 組對照 SVG 印出字母。

- **總數：150 題，答案鍵 150/150 正確。唯一問題為 Q63 的登記注記錯位（第一節，注記不印出，答案鍵本身正確）。**
- 按版：P1 Q1–10 ✓；P2 Q11–25 ✓；P3 Q26–43 ✓；P4 Q44–61 ✓（含 Q58）；P5 Q62–78 ✓（答案鍵全對；僅 Q63 注記錯位）；P6 Q79–96 ✓；P7 Q97–108 ✓；P8 Q109–150 ✓（含已修復的 Q117）。
- 答案附錄：RÉPONSES 區題號 1–150 齊全，無缺漏、無多餘；`.text.md` VOL.8 指向 16 處；SVG 內字面 `TO-FILL` 0 處。
- 配對題 5 組對照 SVG 印出字母全部一致：P2 Q22–25（a/b/c/d）、P4 Q49–52（a/b/c/d）、P5 Q73–76（a/b/c/d）、P6 Q85–88（a/b/c/d）、P8 Q140–144（a/b/c/d/e）。
- 金句 8 句逐字出自本期 P1–P6 正文，核對 8/8，所標頁碼全部正確（P1、P3、P1、P4、P5、P6、P6、P3）；範文《Mon samedi 12 décembre》97 詞（空白分隔計數），在 80–100 詞要求內。
- P7 易錯診所 Q105–108 改正句全部正確；P8 E 節 `stem_e1`–`stem_e5` 為凍結法語原文，與核心逐字相同。
- Q103 注記說明：答案鍵 `échouait`（未完成過去時）正確；注記「條件式動詞變位：reprendrait」指句中另一動詞的條件式，與核心法語注記逐字對應，屬忠實翻譯，非問題（沿用 round3 裁定）。
- Q10 答案鍵 B（第 13 輪 12 月 4–6 日）與 P4「La 13e journée de Ligue 1 se joue du 4 au 6 décembre」及「La 14e journée se joue du 11 au 13 décembre」一致。
- Q113 `propose`：主語 `Le cinéma` 單數，現在時正確；Q114 `aimé`：`avoir` + 過去分詞，直接賓語在動詞後，無性數配合，正確；Q136 比較級倒置正確；Q139 `pas encore` 改寫正確。

## 六、日期、數字核對

- **星期全部正確**（`date -d`，Europe/Paris，全文「星期+日期」掃查 28 組）：2026-11-18 週三、11-20 週五、11-22 週日、11-26 週四、11-27 週五、11-28 週六、11-29 週日；12-01 週二、12-03 週四、12-04 週五、12-05 週六、12-06 週日、12-07 週一、12-08 週二、12-09 週三、12-10 週四、12-11 週五、12-12 週六、12-13 週日、12-17 週四、12-18 週五、12-19 週六、12-20 週日；2027-01-02 週六、01-03 週日、01-04 週一、02-06 週六、04-18 週日。**本輪零例外**（round3 的唯一例外 Q117「mercredi 26」已修復為「jeudi 26」）。
- **算術全部正確**（本輪重算）：Smic 淨額 1 501,94 − 1 477,93 = 24,01；時薪 12,31 × 1,016 = 12,507 ≈ 12,51；三次上調累計 1,0118 × 1,0241 × 1,016 − 1 ≈ +5,28% ≈ 文中 +5,3%；法甲第 12 輪 9 場進球 1+7+4+3+5+2+2+5+4 = 33；橄欖球 40-34：雙方各 4 達陣（20 分）＋法國 4 轉換＋4 罰踢（20 分）= 40、南非 4 轉換＋2 罰踢（14 分）= 34；natalophobie 3 600/110 − 1 ≈ +31,7 倍 ≈ +3 200%、12 300/350 − 1 ≈ +34,1 倍 ≈ +3 400%。

## 七、外部事實核實（本輪 2026-12-02 聯網新鮮查證）

- **橄欖球決賽**：法國 40-34 勝南非，11 月 29 日星期日 Twickenham，首屆 Championnat des nations 決賽，Attissogbe 終場哨後達陣（80+5/85 分鐘，第二個達陣）、法國一度 13 人應戰、Ramos 20 分（4 罰踢＋4 轉換）、法國升至世界第一（Sky Sports / AP / AFP / Sportradar 一致）。文中「79 分鐘時 33-34 落後」與 Libbok 78 分鐘罰踢反超一致。
- **法甲第 12 輪**：Sima 11 月 28 日客戰昂熱獨進 5 球（43'、64'、70'、76'、81'）、Lens 5-2 勝，12 年來首個法甲單場 5 球（Carlos Eduardo 2014 年 10 月以來首人）；PSG 2-0 Lorient；勒芒前一週客場 3-2 勝馬賽（J11，見第四節）。
- **Smic**：12 月 1 日上調 1,6%，淨 1 501,94 歐元（原 1 477,93，+24,01）、時薪 12,31 → 12,51、11 月 9 日社會會議後宣布、2026 年 11 月 25 日法令（service-public.gouv.fr、Légifrance 一致）。
- **法國小姐 2027**：12 月 12 日星期六 Futuroscope Arena、31 位候選人、主題 « Les Miss et la mode »、Mandy Goudal（Poitou-Charentes）38 歲兩孩史上最年長、Marie Villez（Picardie）常識測試 16,5/20、年齡跨度 18–38 歲、TF1 21 h 10（Wikipedia、TF1 Pro 檔案、OUISTARS 一致）。註：一篇舊報導稱 Goudal「37 歲」為其當選地區小姐時的年齡，現行官方檔案為 38 歲，本版 38 歲正確。
- **星學院第 14 季**：11 月 28 日 face-à-face 專場，Ydriss（19 歲）被學員 4-2 淘汰（支持 Brieuc）、Mélina 觀眾救回、Leeloo 教師救回、Cameron 擊敗 Félix（« Couleur menthe à l'eau »）獲豁免並開場 12 月 5 日專場、剩 10 名學員（Orange / Puremédias / Stéphane Larue 一致）。此即第一節 Q63 正確注記的事實依據。
- **Astérix**：« Astérix : Le Royaume de Nubie » 12 月 2 日星期三上映，11 月 22 日星期日單日 avant-première 逾 80 000 人（AFP 口徑）；本版「un chiffre d'avant-première, pas encore un résultat commercial」定性準確。
- **Téléthon**：第 40 屆，12 月 4–5 日，Patrick Fiori 擔任 parrain、Gabin 為大使、捐款號碼 36 37、自 1987 年起（France Télévisions / AFM-Téléthon 一致）。
- 其餘核心事實（女手歐錦賽程、歐國聯抽籤 11 月 20 日、參議院票數 201–124／194–119、日程表票數 115–1／458–0、六國賽 2027 年 2 月 6 日、總統民調區間）為核心版凍結內容，本輪核對內部一致、無新增矛盾；round2/round3 已於 12 月 2 日新鮮核實。

## 八、繁體中文講解層核對

- `expl.py` 字典字面鍵與核心**鍵集完全相同**（無缺失、無多餘）；`n_` 鍵 128/128 與核心 1:1。
- `n_` 鍵**逐項語義對照核心**（128 鍵全讀）：127 鍵忠實，僅 `n_photo2` 錯位（見第一節）。其餘重複值均合理：核心 9 組重複值中本版 6 組以不同中文措辭分寫（如 `n_rugby40`／`n_mcq1`），屬翻譯措辭差異，非錯位；本版 3 組新增重複（`aller＋動詞不定式`、`燭光上山在 8 日`、`21 點 10 分`）皆為同一事實在兩題復現，語義正確。
- 簡體字掃查：`probe_cjk.py` 僅「冠」1 命中——已知探針假報（「冠」簡繁同形，KIT §六已記），非問題。全文無簡化寫法；「里」用於里昂等專名，符合繁體用法。
- 法語正文與繁體中文講解逐項對照，除 Q63 注記（法語登記層，非印出講解）外無錯譯、無互譯痕跡。
- `.text.md` 內「·」0 個；`TO-FILL` 0 處；`ABSTRACT.txt` 單行、無 ASCII 雙引號，內容與本期主題一致。

## 九、P1–P8 逐頁目檢（`cards/*.png` 親看）

- **P1：** 無溢出；刊頭、徽章、議程表、預算框、1920 年法國隊圖、快問快答均正常；頁腳「第1版／共8版」。
- **P2：** 無溢出；勃魯蓋爾圖、DIRE LA DATE 表（星期與日期搭配正確）、練習 A–D 排版正常；議程表「社保法案回國民議會」在位。
- **P3：** 無溢出；head_zoom「ZOOM　LES CHIFFRES DE LYON」已去 gloss、未出框；梅里愛圖、DATES À RETENIR 正常；Astérix 段在位；Q30「« Changer l'eau des fleurs », c'est un film de Jeunet.」在位。
- **P4：** 無溢出；head_chiffres「LES CHIFFRES DU SPORT」已去 gloss、未出框；賽果表、Q58 題幹「Lille a perdu contre ___ , le promu.」、辯論框「après sa victoire contre Lille」均在位；配對題 a–d 正常。
- **P5：** 無溢出；head_sortir「OÙ SORTIR CETTE SEMAINE」已去 gloss、未出框；夏雷海報、週三電影欄正常；Q63 題幹「Ydriss a été éliminé... A. par le public　B. par les élèves　C. par les professeurs」在位；Q72 題幹在位。
- **P6：** 無溢出；head_3dates「TROIS DATES POUR COMPRENDRE」已去 gloss、未出框；日程表、LE DÉBAT、APRÈS LE VOTE 正常；報刊短語框「法案送交混合委員會。」在位、無溢出。
- **P7：** 無溢出、無重疊、無壓頁腳。A2／B1／B2 三欄語法點、BOÎTE À OUTILS、利特雷版畫、LES PHRASES DE LA SEMAINE（Q97–108，含「四個不定式」欄頭）、CLINIQUE DES ERREURS、LE COURRIER DES LECTEURS（已明確標注編輯部示例、非真實來信）、LA SEMAINE PROCHAINE VOL.8 預告框均完整正常；頁腳「第7版／共8版」。
- **P8：** 無溢出、無重疊、無壓頁腳。Atget 圖已落位（圖注完整印出，與答案區文字無重疊）；A–H 節、MODÈLE 範文、RÉPONSES 全部答案附錄（第1–8版）完整；Q117 題幹印出「C. jeudi 26」（修復在位可見）、Q119「C. jeudi 26」在位；答案區 Q72「aller（去 Futuroscope 看晚會）」與 Q126「B（下午出門去看燈光）」印出無誤；答案區 Q63 為裸「63. B」（設計如此，見第一節）；頁腳「第8版／共8版」。

## 十、門禁獨立重跑結果（本輪實測，輸出見 `/tmp/r4b/gates-round4b.log`）

| 門禁 | 本輪結果 | round3 | 是否一致 |
|---|---|---|---|
| 產物 SHA（print/web/.text.md） | print `958c64e1…` 12,563,207 B、web `2f118f34…` 1,623,310 B、text `f05e63ef…` 49,734 B | 不同（round3 為同步前產物） | ✓（預期內：Q117 重渲染；`.text.md` 較 round3 少 3 B，恰為 mercredi→jeudi） |
| `freeze.py baseline`（--build 本版，輸出至 /tmp/r4b 副本） | **8/8** SVG 字節一致 | round3 為 7/8（p8 未渲染） | ✓（已修復） |
| `freeze.py diff`（對 core-fr） | 新增 CJK 字符 **2631**；新增 Latin 字串 **257** | 2631 / 257（round2 值；round3 為 2631 / 258） | ✓（Latin 回到 257） |
| `audit_freeze_diff.py` v2 | **PASS**：326 條凍結字面 0 變化；新增數字 token 0 | round3 為 FAIL（Q117） | ✓（已修復） |
| `p8.py extract`（--total 150） | 印出注記 **121/150**（parse: joined） | 121/150 | ✓ |
| `p8.py compare`（對核心 P8） | **CLEAN**，missing=[]，extra_count=0，keydiff=[150] | CLEAN keydiff=[150] | ✓ |
| `occlusion_audit.py` | **0 flags**（自檢 6 類陽性對照全部觸發、乾淨對照靜默） | 0 | ✓ |
| `boxtitle_check.py` | 40 titles、388 body lines、**0 DEFECT、0 OBSERVE、0 marginal** | 同 | ✓ |
| 欄頭溢出掃查（sweep，right>1890 或 y>2690） | **0 flags** | 0 | ✓ |
| spill 掃查 | **0 SPILL**（33 boxes、127 candidates、127 OBSERVE） | 0 | ✓ |
| print/web 文字層逐頁比對（post_gates.py） | **8/8 頁 posdiff=0、msdiff=0**；pdftotext 各 49,970 B、逐字節一致 | 同 | ✓ |
| P8 最小字號（print/web） | min **11.25pt**、median 11.25pt（≥ 9.75pt 下限，達 §1.1 目標值） | 11.25 | ✓ |
| P8 級別徽章計數 | core = edition = {A2: 16, B1: 15, B2: 7} | 同 | ✓ |
| §1.1 SVG 審計 | paper=True（8 頁皆有 `#fbfaf6`）、gold=[]、nearblack=[]、stroked_rects=0 | 同 | ✓ |
| `probe_cjk.py` | 僅「冠」1 命中（已知假報） | 同 | ✓ |
| `registry_check.py`（AST 解析） | 150 登記、編號連續 1–150、印出答案 150、key 0 差異、印出注記 0 差異 | —（round3 未跑此項） | ✓ |
| `freeze.py diff --strict-cjk` | rc=1（預期內：講解層本身就是 CJK；數量已人工裁定） | 同 | —（預期） |

註：舊 round4 scratch（13:36–13:47）對同一批產物跑的門禁結果與本輪逐項相同（freeze 8/8、CJK 2631、Latin 257、p8 CLEAN、occlusion 0、print/web 一致），本輪為獨立重跑，非引用其結論。`tools/gates.py` 為 W47 nl 版專用腳本（硬編碼 core-nl），不適用於本版。

## 十一、觀察（非問題，不阻塞）

- P2 DIRE LA DATE「12月10日星期四 — 本週繼續，燈光仍在」：燈光節正期為 12 月 5–8 日，12 月 10 日 festival 本體已結束，但部分作品延至 2027 年 1 月 3 日仍可見，「燈光仍在」字面可成立，表述略寬鬆（沿用 round2/round3 觀察）。
- 詞彙表有幾處意譯式釋義（如 P3 `une bougie — 小火苗`、`la couronne — 冠軍獎品`，P5 `une chanson — 可以唱的歌`、`un élève — 學校學員`），在各自語境下可理解，非錯誤（沿用 round2/round3 觀察）。
- P7 語法欄例句「Le derby PSG – Paris FC se jouera samedi 12 décembre」為欄內造句（僅見於 P7，非 8 句金句之一），事實正確，非問題。
- Q103 答案注記「條件式動詞變位：reprendrait」指句中另一動詞，與核心法語注記逐字對應，非問題（見第五節）。
- Q63 的答案鍵 B 本身正確；錯的只是登記注記，且該注記不印出——已列為第一節唯一問題，不另列觀察。

## 十二、待辦（供協調員）

1. 本版**未定稿**：唯一問題為 Q63 登記注記 `n_photo2` 錯位（數據層、潛在）。修復：`expl.py:261` 改為「學員投票淘汰」（對應核心 "Les élèves ont voté"）→ 重渲染 → 再派一整輪全量校對（round5）；預期重渲染後三產物與本輪對象逐字節相同（注記不印出），屆時 freeze baseline 應仍為 8/8、`audit_freeze_diff` 應仍為 PASS。
2. Q117 同步已確認落地：`mercredi 26` 五層全 0，`jeudi 26` 五層各 4 處，round3 的未定稿理由已消除。
3. 其餘數字與 round2 一致（freeze diff 新增 CJK 仍為 2631、Latin 回到 257；KIT §四無需更正）。
4. 工作日誌在 `/tmp/r4b/`（磁碟配額曾阻斷指定 scratch 目錄寫入，見卷首註；如需歸檔請在配額恢復後將 `/tmp/r4b/` 內容移入 `hidden_files/w50/scratch-fr-zh-tw-round4b/`）。
