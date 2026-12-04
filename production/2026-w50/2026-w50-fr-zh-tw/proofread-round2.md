# 校對第 2 輪報告 — 2026-w50-fr-zh-tw（法語 × 繁體中文）

- 版次：Le Lucerna 法語週報 VOL.7，刊期 2026-12-07–2026-12-13
- 校對員：第 2 輪獨立校對，2026-12-02（接續；前任校對員同日 05:02 被超時中斷，本報告為接續完成版）
- 校對範圍：core-fr fix2 同步後產物全量（P1–P8 正文、150 題、答案附錄、講解層、門禁只讀重跑、8 版卡面目檢）
- 工作日誌：`hidden_files/w50/scratch-fr-zh-tw-round2/`（門禁輸出、SVG 文字抽取、接續核驗記錄 `round2-continuation.log`）
- **本報告取代盤上舊版**：舊 `proofread-round2.md` 為 2026-12-01 06:00 版，針對同步前產物 SHA `7fc71d19…`（print）／`a5b1f0c8…`（web）／`41083b16…`（.text.md），已核對確為舊版，非本輪結論。本報告針對以下新產物 SHA。
- 校對對象（SHA 與大小逐一核對，全部吻合）：
  - 印刷版 `La-Lucerna-VOL7-fr-zh-tw.pdf`：12,563,207 B，8 頁，`9969885d82fe47fe297f73687a2c4a35cf76e1ee24a1d9095d40a2ccd4f20f2d`
  - 網頁版 `La-Lucerna-VOL7-fr-zh-tw-web.pdf`：1,623,308 B，8 頁，`15aadee1bea6c6e705ecc7a3b70ed0fb91311c1927b60cb89e01b2579641e13a`
  - `.text.md`：49,737 B，1,097 行，`3b0cefcbe5dd6623cffbd58c940e62f414fb6fc7d6579caeb82d19d2f5d89939`

## 結論：定稿

**定稿。本輪全量校對零問題。**

core-fr fix2 三處（Q58 由 Marseille 改 Lille）逐項核驗落地（見第一節）；Q58 新事實與 Astérix 一數均本輪新鮮核實無誤（見第三、四節）；150 題逐題重推全部正確；全部日期星期核驗無誤；8 版卡面目檢無溢出、無遮擋（P7、P8 由接續校對員親看，P1–P6 見第七節）；門禁只讀重跑全部通過。

> 紅線遵守：只讀核驗，未改任何版文件；未重渲染、未跑 insert.py、未 commit、未 push、未發 Discord；未取渲染鎖；未手改 index.json；未直接 import 任何 `content*.py`（expl.py 只用 `ast.parse` 讀鍵數）；臨時文件只在 `hidden_files/w50/scratch-fr-zh-tw-round2/` 內；Python 一律 `tools/venv/bin/python`。

> 分工說明：本輪前半由前任校對員於 2026-12-02 04:50–05:02 對同一批產物（同一 SHA）完成（150 題重推、28 日期、事實核實、繁體層、門禁重跑、P1–P6 目檢）；接續校對員先核實其證據件與現行產物一致（SVG 8 張 SHA 與 freeze 日誌逐一相符、門禁日誌時間戳 04:50–04:53、關鍵項抽查重跑），再補做 P7/P8 目檢與 Astérix 一數新鮮核實。報告中標「接續核實」者為接續校對員親自重跑／親看；其餘為本輪前半已完成、經接續核實可復用的部分。

---

## 一、fix2 同步核驗（源碼 + SVG 文字層 + PDF 文字層 + .text.md 四層，接續核實）

core-fr fix2（2026-12-01 16:35–16:58 UTC）把 Q58 由 J11 馬賽改為 J12 里爾，三處改動；本版同步無誤：

| # | 位置 | 改後值 | 源碼 | SVG 文字層 | PDF 文字層（print/web 各） | .text.md |
|---|---|---|---|---|---|---|
| 1 | `content34.py:161`（P4 辯論框） | `après sa victoire contre Lille` | ✓ | p4 行 135–136 ✓ | `victoire contre Lille` 各 1 處 | 行 513 ✓ |
| 2 | `content34.py:193`（Q58 題幹） | `Lille a perdu contre ___ , le promu.` | ✓ | p4 行 174 ✓ | `Lille a perdu` 各 1 處 | 行 557 ✓ |
| 3 | `expl.py:270`（`n_micro4c`，P8 答案 58 注記） | `Le Mans gagne contre Lille`（法語源碼）；印出為繁體注記 `58. Le Mans（勒芒主場 2-1 擊敗里爾）` | ✓ | p8 行 188 ✓ | —（注記以繁體印出，法語源句不進文字層，屬實） | 行 1077 ✓ |

- **源碼同步**：本版 `content34.py` SHA-256 `b1a661fd0579005dde1037bc83f9143123b2c9634f06607936c7793fbd424a4b`，與 core-fr `content34.py` 逐字節相同。
- **舊字串 0 殘留**：`victoire à Marseille`／`Marseille a perdu`／`gagne à Marseille` 在 8 版 SVG 文字抽取中各 0 處，在 print/web 兩版 PDF 文字層（`pdftotext -layout`，各 105,309 B）中各 0 處；`.text.md` 內 `Marseille a perdu` 0 處、`Lille a perdu` 1 處。
- **答案鍵不動**：58 仍為 Le Mans；賽果表不動（`Le Mans – Lille 2-1`、`Auxerre – Marseille 0-2` 在位，SVG p4 行 25–29）。
- **方向核驗**：Q58 現與本期印出的 J12 賽果表一致（fix1b-LOG §6 第 2 項「矛盾重現」由此解決，不再是遺留項）。Q99 注記不進 PRINT_NOTES 為設計（fix2-LOG §1 裁定，121/150 凍結集不動），不列為問題。
- `.text.md` 與 fix1b 版 diff 恰為上述 3 行（513／557／1077），與 fix2-LOG 一致。

## 二、150 題逐題重推結果（本輪前半完成，接續抽查重跑）

方法：以 `.text.md`＋SVG 文字層（8 版全部精讀）＋PDF 文字層為準逐題重推（題幹、選項、答案鍵、配對字母對照 SVG 原位）；日期用 `date -d`（Europe/Paris）逐項驗算；數字逐項驗算；法語金句逐字對照正文；配對題 5 組對照 SVG 印出字母。

- **總數：150 題，150 題無誤，0 題有誤。**
- 按版：P1 Q1–10 ✓；P2 Q11–25 ✓；P3 Q26–43 ✓；P4 Q44–61 ✓（含新 Q58）；P5 Q62–78 ✓；P6 Q79–96 ✓；P7 Q97–108 ✓；P8 Q109–150 ✓。
- 答案附錄：RÉPONSES 區題號 1–150 齊全，無缺漏、無多餘；`.text.md` VOL.8 指向 16 處，與 KIT 一致；SVG 內字面 `TO-FILL` 0 處（8 版抽取逐一核對）。
- 配對題 5 組對照 SVG 印出字母全部一致：P2 Q22–25（a/b/c/d）、P4 Q49–52（a/b/c/d）、P5 Q73–76（a/b/c/d）、P6 Q85–88（a/b/c/d）、P8 Q140–144（a/b/c/d/e）。
- 金句 8 句逐字出自本期 P1–P6 正文，核對 8/8（P7 所標頁碼全部正確）；範文《Mon samedi 12 décembre》實測 97 詞（SVG 文字計數 99 個 token，含「MODÈLE」「範文」兩個欄目標記，減去即 97），在 80–100 詞要求內。
- P7 易錯診所 Q105–108 改正句全部正確（105. `La France a gagné le titre.`、106. `Le Sénat vote mercredi.`、107. `Il est prévu que le Sénat vote le budget.`、108. `La Fête des Lumières commence samedi 5 décembre.`）；P8 E 節 `stem_e1`–`stem_e5` 為凍結法語原文，與核心逐字相同。
- Q103 注記說明：答案鍵 `échouait`（未完成過去時）正確；注記「條件式動詞變位：reprendrait」指句中另一動詞的條件式，與核心法語注記 `conditionnel : reprendrait`（`core-fr/expl.py:307`）逐字對應，屬忠實翻譯，非問題（接續核實：SVG p8 行 216 在位）。
- **接續抽查重跑（親驗）**：Q58 三處（見第一節）、Q72 答案 `72. aller（去 Futuroscope 看晚會）`（SVG p8 行 198）、Q126 答案 `126. B（下午出門去看燈光）`（SVG p8 行 233）、P7「四個不定式」欄頭（SVG p7 行 91）、`p8.py extract` 121/150 與 `compare` CLEAN（見第八節）。

## 三、Q58 新事實新鮮核實（接續核實，2026-12-02 聯網查證）

- **勒芒主場 2–1 勝里爾，法甲第 12 輪，2026 年 11 月 28 日星期六，Stade Marie-Marvingt**：Orange（sports.orange.fr，2026-11-28 22h51）、Flashscore、Sportradar、Soccerway 多家一致；進球 Mafouta 45e+2、Ueda 61'、Rabillard 88'；勒芒為升班馬（le promu），此前一週客場 3–2 勝馬賽（J11），本場為連續第二場聯賽勝利。
- 因此 Q58「Lille a perdu contre Le Mans, le promu」與答案注記「勒芒主場 2-1 擊敗里爾」全部屬實；辯論框「après sa victoire contre Lille」亦屬實。
- 附帶核對：P4 賽果表 J12 九場比分與本輪核實一致（見第五節）。

## 四、Astérix 一數新鮮核實（接續核實，2026-12-02 聯網查證）

- 本版 P3 寫法（`.text.md` 行 341、SVG p3 行 65–67）：「« Astérix : Le Royaume de Nubie »，sorti le 2 décembre, avait déjà attiré plus de 80 000 spectateurs en avant-premières, le dimanche 22 novembre — un chiffre d'avant-première, pas encore un résultat commercial.」
- **核實無誤**：法新社（AFP）口徑，多家一致——2026 年 11 月 22 日星期日單日 avant-première 吸引逾 80 000 名觀眾；影片 12 月 2 日星期三正式上映（france-jeunes.net 引 AFP；BFM「La question info」2026-11-27；antreducinephile.fr：「ont réuni plus de 80 000 spectateurs sur la seule journée du 22 novembre」；Pathé／Magelis 證實 11 月 22 日 16 時 avant-première 場次）。
- 本版「un chiffre d'avant-première, pas encore un résultat commercial」定性準確：80,000 僅為單日預映人數，非票房成績。無問題。

## 五、日期、數字核對

- **星期全部正確**（接續核實：`date -d`，Europe/Paris，28 個日期逐項驗算）：2026-11-18 週三、11-20 週五、11-22 週日、11-26 週四、11-27 週五、11-28 週六、11-29 週日；12-01 週二、12-03 週四、12-04 週五、12-05 週六、12-06 週日、12-07 週一、12-08 週二、12-09 週三、12-10 週四、12-11 週五、12-12 週六、12-13 週日、12-17 週四、12-18 週五、12-19 週六、12-20 週日；2027-01-02 週六、01-03 週日、01-04 週一、02-06 週六、04-18 週日。
- **算術全部正確（本輪前半驗算）**：Smic 淨額 1 501,94 − 1 477,93 = 24,01；+1,6% ≈ 文中 1,6%；時薪 12,31 × 1,016 = 12,507 ≈ 12,51；法甲第 12 輪 9 場進球 1+7+4+3+5+2+2+5+4 = 33；橄欖球 40-34：雙方各 4 達陣（20 分）＋法國 4 轉換＋4 罰踢（20 分）= 40、南非 4 轉換＋2 罰踢（14 分）= 34，與「79 分鐘 33-34 落後、終場哨後達陣反超」一致；natalophobie 3 600/110 ≈ 32.7 倍 ≈ +3 200%、12 300/350 ≈ 35.1 倍 ≈ +3 400%；Smic 三次上調累計 1,0118 × 1,0241 × 1,016 ≈ +5,3%。

## 六、外部事實核實（本輪 2026-12-01/02 聯網查證；Q58 與 Astérix 見第三、四節接續新鮮核實）

- **橄欖球決賽**：法國 40-34 勝南非，11 月 29 日 Twickenham，首屆 Championnat des nations 決賽，Attissogbe 終場哨後達陣（84 分鐘，第二個達陣）、法國一度 13 人應戰（13 對 15）、法國升至世界第一（Reuters/AFP/Boursorama/Orange/itsrugby 一致；Ramos 8 罰全中：4 罰踢＋4 轉換）。
- **法甲第 12 輪**：9 場比分與本版賽果表逐場一致（Brest–Paris FC 1-0、Angers–Lens 2-5、Le Havre–Strasbourg 1-3、Le Mans–Lille 2-1、Nice–Troyes 4-1、PSG–Lorient 2-0、Auxerre–Marseille 0-2、Toulouse–Rennes 3-2、Lyon–Monaco 1-3）；共 33 球；積分榜 PSG 29、Paris FC 23。Sima 11 月 28 日客戰昂熱獨進 5 球（43'、64'、70'、76'、81'）、Lens 5-2 勝，12 年來首個法甲單場 5 球（Carlos Eduardo 2014 年 10 月以來首人）；Wahi 帽子戲法（Nice 4-1 Troyes）。
- **Téléthon**：第 40 屆，12 月 4–5 日，代言人 Patrick Fiori、大使 Gabin（五個大使家庭之一）、捐款號 36 37、1987 年引入法國（France Télévisions、AFM-Téléthon 官網一致）。
- **法國小姐 2027**：12 月 12 日週六 Futuroscope Arena、31 位候選人、主題 « Les Miss et la mode »、Foucault 第 32 年主持、Mandy Goudal（Poitou-Charentes）38 歲兩孩史上最年長、Marie Villez（Picardie）常識測試 16,5/20、Hinaupoko Devèze（Miss France 2026）加冕繼任者、年齡跨度 18–38 歲（Wikipedia、TF1 Pro 資料一致）。
- **星學院第 14 季**：11 月 28 日 face-à-face 專場，Ydriss（19 歲）被學員 4-2 淘汰（支持 Brieuc）、Mélina 觀眾救回、Leeloo 教師救回、Cameron 擊敗 Félix（« Couleur menthe à l'eau »）獲豁免並開場 12 月 5 日專場、剩 10 名學員（Puremédias/mradio 報導一致）。
- **Smic**：12 月 1 日上調 1,6%，淨 1 501,94 歐元（原 1 477,93，+24,01）、時薪 12,31 → 12,51、11 月 9 日社會會議後宣布、2026 年 11 月 25 日法令、2026 年第三次上調（service-public.gouv.fr、Légifrance 一致）。
- **六國賽 2027**：法國–威爾斯 2027 年 2 月 6 日週六 17 h 40，Stade de France（Six Nations 官方賽程一致）。
- **歐國聯抽籤**：2026 年 11 月 20 日週五中午，Nyon UEFA 總部，法國小組第一為種子隊，抽中西班牙，八強賽 2027 年 3 月、次回合主場（AFP/Boursorama 一致）。
- **女手歐錦賽**：12 月 3–20 日，五國合辦；法國 E 組卡托維茲，12 月 5 日週六 18 時對波蘭（東道主）、12 月 7 日週一 20 h 30 對法羅群島、12 月 9 日週三 20 h 30 對烏克蘭；半決賽 12 月 18 日、決賽 12 月 20 日卡托維茲（EHF 賽程一致）。
- 其餘核心事實（參議院票數 201–124／194–119、日程表票數 115–1／458–0、民調區間、燈光節時段、12 月 9 日電影上映、女手熱身賽 34-34）為核心版凍結內容，正文自 round1 以來未動，本輪核對內部一致、無新增矛盾；未發現其他事實錯誤。

## 七、繁體中文講解層核對（接續核實）

- `expl.py` 字典字面鍵 **310 個（unique 310），與核心 `expl.py` 310 鍵相同**（`ast.parse` 計數，接續親跑）；`n_` 鍵 128/128 與核心 1:1（無缺失、無多餘）；`note_wrap` 為 `half`，`gloss_prefix` 為 `譯注｜`；`stem_e1`–`stem_e5` 為凍結法語原文，與核心逐字相同。
- 簡體字掃查：`probe_cjk.py` 接續親跑，僅「冠」1 命中——已知探針假報（「冠」簡繁同形，KIT §六已記），非問題。全文無簡化寫法；「里」用於里昂等專名，符合繁體用法。
- 法語正文與繁體中文講解逐項對照，除 fix1／fix2 改動處（已核）外無錯譯、無互譯痕跡。
- `.text.md` 內「·」0 個；`TO-FILL` 0 處；`ABSTRACT.txt` 單行、無 ASCII 雙引號，內容與本期主題一致。

## 八、P1–P8 逐頁目檢（`cards/*.png`）

- **P1：** 無溢出；刊頭、徽章（法語正文　繁體中文講解）、議程表、預算框、1920 年法國隊圖、快問快答均正常；頁腳「第1版／共8版」。（本輪前半）
- **P2：** 無溢出；勃魯蓋爾圖、DIRE LA DATE 表（星期與日期搭配正確）、練習 A–D 排版正常；議程表「社保法案回國民議會」在位（接續核實：SVG p2 行 118）。（本輪前半）
- **P3：** 無溢出；head_zoom「ZOOM　LES CHIFFRES DE LYON」已去 gloss、法語原文不動、未出框；梅里愛圖、DATES À RETENIR 正常；Astérix 段在位（見第四節）。（本輪前半）
- **P4：** 無溢出；head_chiffres「LES CHIFFRES DU SPORT」已去 gloss、未出框；賽果表、Q58 新題幹「Lille a perdu contre ___ , le promu.」、辯論框「après sa victoire contre Lille」均如第一節所印；配對題 a–d 正常。（本輪前半＋接續 SVG 核實）
- **P5：** 無溢出；head_sortir「OÙ SORTIR CETTE SEMAINE」已去 gloss、未出框；夏雷海報、週三電影欄正常；Q72 題幹「Pour voir la soirée, on peut ___ au Futuroscope.」在位。（本輪前半）
- **P6：** 無溢出；head_3dates「TROIS DATES POUR COMPRENDRE」已去 gloss、未出框；日程表、LE DÉBAT、APRÈS LE VOTE 正常；**報刊短語框「法案送交混合委員會。」目檢在位、無溢出**（接續核實：SVG p6 行 102）。（本輪前半）
- **P7（接續親看）：** 無溢出、無重疊、無壓頁腳。A2／B1／B2 三欄語法點、BOÎTE À OUTILS（三句隨身攜帶的話）、利特雷版畫（圖注「Émile Littré, l'auteur du dictionnaire. Duvivier & Trichon, domaine public」）、LES PHRASES DE LA SEMAINE（Q97–108，含「四個不定式」欄頭）、CLINIQUE DES ERREURS（Q105–108 改正式）、LE COURRIER DES LECTEURS（已明確標注編輯部示例、非真實來信）、LA SEMAINE PROCHAINE VOL.8 預告框均完整正常；頁腳「第7版／共8版」。
- **P8（接續親看）：** 無溢出、無重疊、無壓頁腳。**Atget 圖已落位**（右下角正常呈現，圖注「Paris, autrefois : une rue, des passants — la ville où l'on écrit. Eugène Atget (1857–1927), domaine public」在圖下完整印出，與答案區文字無重疊）；A–H 節、MODÈLE 範文、RÉPONSES 全部答案附錄（第1–8版）完整；答案區 Q72「aller（去 Futuroscope 看晚會）」與 Q126「B（下午出門去看燈光）」印出無誤（接續核實：SVG p8 行 198／233）；頁腳「第8版／共8版」。

## 九、門禁只讀重跑結果（本輪實測，輸出見 scratch 目錄；接續核實證據件與現行產物一致）

| 門禁 | 本輪結果 | KIT / fix2 宣稱 | 是否一致 |
|---|---|---|---|
| 產物 SHA（print/web/.text.md） | print `9969885d…` 12,563,207 B、web `15aadee1b…` 1,623,308 B、text `3b0cefcb…` 49,737 B，全部吻合 | 同 | ✓（接續核實） |
| `freeze.py baseline`（--build 本版，輸出至 scratch 副本） | **8/8 SVG 字節一致**（p1 `f9673fba…`、p2 `30a77dad…`、p3 `0cdd1327…`、p4 `6f85ee6f…`、p5 `ceb563eb…`、p6 `abb75670…`、p7 `b8d779c7…`、p8 `37ab102f…`） | 8/8 | ✓（接續核實：現行 8 張 SVG SHA 與日誌逐一相符；p4／p8 哈希因 fix2 而變，其餘 6 張與舊版一致） |
| `freeze.py diff`（對 core-fr，現行 fix2 版） | 新增 CJK 字符 **2631**；新增 Latin 字串 **257** | 2631 / 257 | ✓（CJK 較 fix1 前 2633 少 2，恰為答案 58 注記「勒芒在客場擊敗了馬賽」→「勒芒主場 2-1 擊敗里爾」少 2 個漢字，方向一致） |
| `audit_freeze_diff.py` v2 | **PASS**：326 條凍結字面零缺失；新增數字 token 0 | fix2 時 PASS | ✓ |
| `p8.py extract`（--total 150） | 印出注記 **121/150**（parse: joined） | 121/150 | ✓（接續親跑） |
| `p8.py compare`（對核心 P8） | **CLEAN**，missing=[]，extra_count=0，keydiff=[150] | CLEAN keydiff=[150] | ✓（接續親跑） |
| `occlusion_audit.py` | **0 flags**（自檢 6 類陽性對照全部觸發、乾淨對照靜默） | 0 | ✓ |
| `boxtitle_check.py` | 40 titles、388 body lines、**0 DEFECT、0 OBSERVE、0 marginal** | 同 | ✓ |
| 欄頭溢出掃查（sweep，right>1890 或 y>2690） | **0 flags** | 0 | ✓ |
| spill 掃查 | **0 SPILL**（33 boxes、127 candidates、127 OBSERVE） | 0 | ✓ |
| print/web 文字層逐頁比對（post_gates.py） | **8/8 頁 posdiff=0、msdiff=0**；pdftotext 各 49,973 B、逐字節一致 | 同 | ✓ |
| P8 最小字號（print/web） | min **11.25pt**、median 11.25pt、691 spans（≥ 9.75pt 下限，達 §1.1 目標值） | 11.25 | ✓ |
| P8 級別徽章計數 | core = edition = {A2: 16, B1: 15, B2: 7} | 同 | ✓ |
| §1.1 SVG 審計 | paper=True、gold=[]、nearblack=[]、stroked_rects=0 | 同 | ✓ |
| TO-FILL 計數 | SVG 內字面 `TO-FILL` 0 處；`.text.md` 內 VOL.8 指向 **16 處** | 16 處 | ✓（接續核實） |
| ABSTRACT.txt | 單行，無 ASCII 雙引號 | 同 | ✓ |
| `probe_cjk.py` | 僅「冠」1 命中（已知假報） | 同 | ✓（接續親跑，非問題） |
| `freeze.py diff --strict-cjk` | rc=1（預期內：講解層本身就是 CJK；數量已人工裁定，見上） | 同 | —（預期） |

註：`tools/gates.py` 本身為 W47 nl 版專用腳本（硬編碼 core-nl），不適用於本版；本輪按 fan-out-C 的 `gates_svg.sh`＋`post_gates.py` 相同步驟逐項只讀重跑（`post_gates.py`、`audit_freeze_diff.py`、`sweep_text_overflow.py`、`probe_cjk.py` 係從 fix1 工作目錄複製到本輪 scratch 後運行，未寫入他人目錄）。

## 十、問題清單

**無。零問題。**

## 十一、觀察（非問題，不阻塞）

- P2 DIRE LA DATE「12月10日星期四 — 本週繼續，燈光仍在」：燈光節正期為 12 月 5–8 日，12 月 10 日 festival 本體已結束，但部分作品延至 2027 年 1 月 3 日仍可見，「燈光仍在」字面可成立，表述略寬鬆，不列為問題（接續核實：SVG p2 行 121 在位）。
- 詞彙表有幾處意譯式釋義（如 P3 `une bougie — 小火苗`、`la couronne — 冠軍獎品`，P5 `une chanson — 可以唱的歌`、`un élève — 學校學員`），在各自語境下可理解，非錯誤，不列為問題（接續核實：SVG p3 行 140／144、p5 行 141／145 在位）。
- Q103 答案注記「條件式動詞變位：reprendrait」指句中另一動詞（見第二節），與核心法語注記逐字對應，非問題（接續核實：SVG p8 行 216 在位）。

## 十二、待辦（供協調員）

1. 本版已定稿（本輪全量校對零問題），可按 SOP §9 流程交付（insert.py 入倉；Discord 投遞仍暫停中，按用戶指令只入 GitHub 倉）。
2. 盤上舊 `proofread-round2.md`（2026-12-01 06:00，舊 SHA `7fc71d19…`）已由本報告覆蓋；舊報告中「Q58 馬賽正確」的結論已被 core-fr fix2 取代——現行 Q58 為里爾（J12），以本報告第一、三節為準。
3. KIT §四 `audit_freeze_diff` 一欄可更新為本輪 PASS（326 條凍結字面零缺失），其餘數字不變；`freeze diff` 新增 CJK 一欄由 2633 更新為 2631（原因見第九節）。
