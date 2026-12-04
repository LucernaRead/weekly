# 校對第 3 輪報告 — 2026-w50-fr-zh-tw（法語 × 繁體中文）

- 版次：Le Lucerna 法語週報 VOL.7，刊期 2026-12-07–2026-12-13
- 校對員：第 3 輪獨立校對，2026-12-02（第十五任恢復協調員 13:01 派出；核查優先）
- 校對範圍：Q117 同步後產物全量（P1–P8 正文、150 題、答案附錄、講解層、門禁只讀重跑、8 版卡面目檢）
- 工作日誌：`hidden_files/w50/scratch-fr-zh-tw-round3-q117/`（門禁輸出、SVG 文字抽取、Q117 五層核驗、工作日誌 `round3-work.log`）
- 校對對象（SHA 與大小逐一核對）：
  - 印刷版 `La-Lucerna-VOL7-fr-zh-tw.pdf`：12,563,207 B，8 頁，`9969885d82fe47fe297f73687a2c4a35cf76e1ee24a1d9095d40a2ccd4f20f2d`
  - 網頁版 `La-Lucerna-VOL7-fr-zh-tw-web.pdf`：1,623,308 B，8 頁，`15aadee1bea6c6e705ecc7a3b70ed0fb91311c1927b60cb89e01b2579641e13a`
  - `.text.md`：49,737 B，1,097 行，`3b0cefcbe5dd6623cffbd58c940e62f414fb6fc7d6579caeb82d19d2f5d89939`

## 結論：未定稿

**未定稿。本輪全量校對發現 1 個問題：Q117 干涉項 C「mercredi 26」是錯誤日期（2026 年 11 月 26 日是星期四，不是星期三）。**

除此一項外，150 題重推、日期星期、事實核實、繁體講解層、8 版卡面目檢、其餘門禁全部通過。問題的修復不在本輪職責內（只報告、不修）：源碼修正已在位（`content8.py:101` 已改為 `jeudi 26`，與 core-fr 逐字節一致），只待重渲染落地；重渲染後須再做一整輪全量校對（SOP §8），零問題才算定稿。

> 派單前提勘誤（供協調員）：派單稱「sync q117 已完成 10:41」，但盤上證據顯示同步並未完成——同步員改了源碼 1 行後在取渲染鎖時被中斷（take-lock.log 止於 attempt=180、elapsed=902s），無 render-q117.log、無 sha-after.txt、無 SYNC-LOG.md；盤上三產物與 sync 前快照逐字節相同（SHA 與 round2 完全一致）。本輪校對對象即為這批未渲染產物。續派應從「渲染」起，不重複改源碼。

> 紅線遵守：只讀核驗，未改任何版文件；未重渲染（freeze 重建只寫本輪 scratch）、未跑 insert.py、未 commit、未 push、未發 Discord；未取渲染鎖；未手改 index.json；未直接 import 任何 `content*.py`（expl.py 只用 `ast.parse` 讀鍵數）；臨時文件只在 `hidden_files/w50/scratch-fr-zh-tw-round3-q117/` 內；Python 一律 `tools/venv/bin/python`。

---

## 一、問題清單（1 項）

### 問題 1：Q117 干涉項 C「mercredi 26」是錯誤日期（P8，B 節）

- 位置：P8 第 117 題題幹：`La finale du rugby, c'était... A. dimanche 22　B. dimanche 29　C. mercredi 26`（`.text.md` 行 989；SVG p8；print/web 兩版 PDF 文字層）。
- 錯誤：2026 年 11 月 26 日是**星期四**（`date -d 2026-11-26`，Europe/Paris，下同），不是星期三；「mercredi 26」這個日期不存在。正確干涉項應為「jeudi 26」（星期四 26 日，日期對、星期對，但不是決賽日——決賽是 11 月 29 日星期日，答案鍵 B 正確）。
- 五層核驗（`mercredi 26`）：源碼 0、SVG 1、`.text.md` 1、print 1、web 1；`C. mercredi 26` 各產物層均 1 處。源碼層已為 0——修正已寫入源碼，未渲染。
- 影響：干涉項本身是錯誤事實，學生可用星期推翻 C 項（題目變相提示答案）；且與本版 P1/P6 多處「jeudi 26 novembre」（混合委員會失敗日）自相矛盾。
- 修復路徑（另派，不由本輪執行）：取渲染鎖後重跑 run.py → render.py → webpdf.py → `.text.md` 重導；預期變化僅 P8 一處（重建 p8 與在盤 p8 文字層 diff 已驗：恰 1 個節點 `C. mercredi 26` → `C. jeudi 26`）；之後再做一整輪全量校對。

---

## 二、Q117 其餘核驗（全部通過）

- 答案鍵 B 未變：`117. B (決賽在 29 日星期日)`，各層在位；決賽確為 2026 年 11 月 29 日星期日（見第四節新鮮核實）。
- Q119 未動：`La CMP a échoué... A. lundi 16　B. mercredi 18　C. jeudi 26`，答案 119. C，注記「混合委員會在 26 日星期四失敗」正確；`C. jeudi 26` 各層 1 處（僅 Q119）。
- `jeudi 26` 全版共 3 處在產物層：Q119 C 項 ×1、P1/P6 正文「jeudi 26 novembre」×2，全部正確。

## 三、fix1 四處核驗（全部在位）

| # | 位置 | 改後值 | 核驗 |
|---|---|---|---|
| D1 | P6 報刊短語框 `box_senat` | `« Le texte part en commission mixte. » — 法案送交混合委員會。` | source/SVG/.text.md/print/web 各 1 ✓，卡面目檢在位 |
| D2 | P8 答案 72 注記 `n_fill5f` | `72. aller（去 Futuroscope 看晚會）` | 各層 1 ✓；舊串「去電影院看場電影」五層全 0 ✓ |
| L1 | P8 答案 99 注記 `n_gp3` | `99. choisir（四個不定式：choisir）` | 源碼 1 ✓；SVG/.text.md/print/web 0——按 FIX1-LOG §一.4，此注記不印出（設計如此）；P7 欄頭「四個不定式 — gagner, voter, s'illuminer, choisir.」已印出 ✓ |
| Q126 | P8 答案 126 注記 `n_read2` | `126. B（下午出門去看燈光）` | SVG p8、.text.md 答案附錄在位 ✓（對應正文 `L'après-midi, ils vont voir les lumières de Lyon`） |

- 附註：舊串「法案回國民議會」在各層仍有 1 處，係 P2 議程表另一事實（社保法案 12 月 7 日回國民議會），未動、正確，非 D1 殘留。

## 四、Q58 核驗（正確，不列為問題）

- 現行版為 fix2 Lille 版：題幹 `Lille a perdu contre ___ , le promu.`、辯論框 `après sa victoire contre Lille`、答案注記 `58. Le Mans（勒芒主場 2-1 擊敗里爾）`，三處在位。
- 新鮮核實（2026-12-02）：J12 勒芒主場 2-1 里爾（2026 年 11 月 28 日，Mafouta 45+2、Ueda 61'、Rabillard 88'）；J11 馬賽主場 2-3 負於勒芒亦屬實（theScore：「followed up a 3-2 win in Marseille last weekend」）。兩輪事實皆真，Q58 正確。

## 五、150 題逐題重推結果

方法：以 `.text.md`＋SVG 文字層（8 版全部精讀）＋PDF 文字層為準逐題重推（題幹、選項、答案鍵、配對字母對照 SVG 原位）；日期用 `date -d`（Europe/Paris）逐項驗算；數字逐項驗算；法語金句逐字對照正文；配對題 5 組對照 SVG 印出字母。

- **總數：150 題，149 題無誤，1 題有誤（Q117 干涉項，見第一節）。答案鍵本身 150/150 正確。**
- 按版：P1 Q1–10 ✓；P2 Q11–25 ✓；P3 Q26–43 ✓；P4 Q44–61 ✓（含 Q58）；P5 Q62–78 ✓；P6 Q79–96 ✓；P7 Q97–108 ✓；P8 Q109–150 ✓（除 Q117 干涉項外）。
- 答案附錄：RÉPONSES 區題號 1–150 齊全，無缺漏、無多餘；`.text.md` VOL.8 指向 16 處；SVG 內字面 `TO-FILL` 0 處。
- 配對題 5 組對照 SVG 印出字母全部一致：P2 Q22–25（a/b/c/d）、P4 Q49–52（a/b/c/d）、P5 Q73–76（a/b/c/d）、P6 Q85–88（a/b/c/d）、P8 Q140–144（a/b/c/d/e）。
- 金句 8 句逐字出自本期 P1–P6 正文，核對 8/8（P7 所標頁碼全部正確）；範文《Mon samedi 12 décembre》97 詞，在 80–100 詞要求內。
- P7 易錯診所 Q105–108 改正句全部正確；P8 E 節 `stem_e1`–`stem_e5` 為凍結法語原文，與核心逐字相同。
- Q103 注記說明：答案鍵 `échouait`（未完成過去時）正確；注記「條件式動詞變位：reprendrait」指句中另一動詞的條件式，與核心法語注記逐字對應，屬忠實翻譯，非問題。
- Q10 答案鍵 B（第 13 輪 12 月 4–6 日）與 P4「La 13e journée de Ligue 1 se joue du 4 au 6 décembre」及「La 14e journée se joue du 11 au 13 décembre」一致。

## 六、日期、數字核對

- **星期全部正確**（`date -d`，Europe/Paris，全文「星期+日期」掃查 28 組）：2026-11-18 週三、11-20 週五、11-22 週日、11-26 週四、11-27 週五、11-28 週六、11-29 週日；12-01 週二、12-03 週四、12-04 週五、12-05 週六、12-06 週日、12-07 週一、12-08 週二、12-09 週三、12-10 週四、12-11 週五、12-12 週六、12-13 週日、12-17 週四、12-18 週五、12-19 週六、12-20 週日；2027-01-02 週六、01-03 週日、01-04 週一、02-06 週六、04-18 週日。**唯一例外即問題 1**：Q117 干涉項「mercredi 26」與「11 月 26 日星期四」矛盾。
- **算術全部正確**：Smic 淨額 1 501,94 − 1 477,93 = 24,01；+1,6% ≈ 文中 1,6%；時薪 12,31 × 1,016 = 12,507 ≈ 12,51；法甲第 12 輪 9 場進球 1+7+4+3+5+2+2+5+4 = 33；橄欖球 40-34：雙方各 4 達陣（20 分）＋法國 4 轉換＋4 罰踢（20 分）= 40、南非 4 轉換＋2 罰踢（14 分）= 34；natalophobie 3 600/110 ≈ 32.7 倍 ≈ +3 200%、12 300/350 ≈ 35.1 倍 ≈ +3 400%；Smic 三次上調累計 1,0118 × 1,0241 × 1,016 ≈ +5,3%。

## 七、外部事實核實（本輪 2026-12-02 聯網查證）

- **橄欖球決賽**：法國 40-34 勝南非，11 月 29 日星期日 Twickenham，首屆 Championnat des nations 決賽，Attissogbe 終場哨後達陣（84/85 分鐘，第二個達陣）、法國一度 13 人應戰、Ramos 8 罰全中（4 罰踢＋4 轉換）、法國升至世界第一（Reuters/AFP/Boursorama/Orange/Sportradar 一致）。
- **法甲第 12 輪**：9 場比分與本版賽果表逐場一致（Brest–Paris FC 1-0、Angers–Lens 2-5、Le Havre–Strasbourg 1-3、Le Mans–Lille 2-1、Nice–Troyes 4-1、PSG–Lorient 2-0、Auxerre–Marseille 0-2、Toulouse–Rennes 3-2、Lyon–Monaco 1-3）；共 33 球；積分榜 PSG 29、Paris FC 23。Sima 11 月 28 日客戰昂熱獨進 5 球（43'、64'、70'、76'、81'）、Lens 5-2 勝，12 年來首個法甲單場 5 球（Carlos Eduardo 2014 年 10 月以來首人）；Wahi 帽子戲法（Nice 4-1 Troyes）；勒芒前一週客場 3-2 勝馬賽（J11）。
- **Astérix**：« Astérix : Le Royaume de Nubie » 12 月 2 日星期三上映，11 月 22 日星期日單日 avant-première 逾 80 000 人（AFP 口徑）；本版「un chiffre d'avant-première, pas encore un résultat commercial」定性準確。
- **Smic**：12 月 1 日上調 1,6%，淨 1 501,94 歐元（原 1 477,93，+24,01）、時薪 12,31 → 12,51、11 月 9 日社會會議後宣布、2026 年 11 月 25 日法令、2026 年第三次上調（service-public.gouv.fr、Légifrance 一致）。
- **法國小姐 2027**：12 月 12 日星期六 Futuroscope Arena、31 位候選人、主題 « Les Miss et la mode »、Foucault 主持（自 1995 年起，2026 年為第 32 年）、Mandy Goudal（Poitou-Charentes）38 歲兩孩史上最年長、Marie Villez（Picardie）常識測試 16,5/20、Hinaupoko Devèze（Miss France 2026）加冕繼任者、年齡跨度 18–38 歲、21 h 10 TF1（Wikipedia、TF1/C3E 一致）。
- **星學院第 14 季**：11 月 28 日 face-à-face 專場，Ydriss（19 歲）被學員 4-2 淘汰（支持 Brieuc）、Mélina 觀眾救回、Leeloo 教師救回、Cameron 擊敗 Félix（« Couleur menthe à l'eau »）獲豁免並開場 12 月 5 日專場、剩 10 名學員（Orange/Puremédias 報導一致）。
- 其餘核心事實（Téléthon 第 40 屆 12 月 4–5 日、女手歐錦賽程、歐國聯抽籤 11 月 20 日、參議院票數 201–124／194–119、日程表票數 115–1／458–0、六國賽 2027 年 2 月 6 日）為核心版凍結內容，本輪核對內部一致、無新增矛盾；round2 已於同日新鮮核實。

## 八、繁體中文講解層核對

- `expl.py` 字典字面鍵 **310 個（unique 310），與核心 `expl.py` 310 鍵相同**（`ast.parse` 計數）；`n_` 鍵 128/128 與核心 1:1（無缺失、無多餘）；鍵集與核心逐項相同；`stem_e1`–`stem_e5` 為凍結法語原文，與核心逐字相同。
- 簡體字掃查：`probe_cjk.py` 僅「冠」1 命中——已知探針假報（「冠」簡繁同形，KIT §六已記），非問題。全文無簡化寫法；「里」用於里昂等專名，符合繁體用法。
- 法語正文與繁體中文講解逐項對照，除 Q117（法語題幹本身，非講解層）外無錯譯、無互譯痕跡。
- `.text.md` 內「·」0 個；`TO-FILL` 0 處；`ABSTRACT.txt` 單行、無 ASCII 雙引號，內容與本期主題一致。

## 九、P1–P8 逐頁目檢（`cards/*.png` 親看）

- **P1：** 無溢出；刊頭、徽章、議程表、預算框、1920 年法國隊圖、快問快答均正常；頁腳「第1版／共8版」。
- **P2：** 無溢出；勃魯蓋爾圖、DIRE LA DATE 表（星期與日期搭配正確）、練習 A–D 排版正常；議程表「社保法案回國民議會」在位。
- **P3：** 無溢出；head_zoom「ZOOM　LES CHIFFRES DE LYON」已去 gloss、未出框；梅里愛圖、DATES À RETENIR 正常；Astérix 段在位。
- **P4：** 無溢出；head_chiffres「LES CHIFFRES DU SPORT」已去 gloss、未出框；賽果表、Q58 題幹「Lille a perdu contre ___ , le promu.」、辯論框「après sa victoire contre Lille」均在位；配對題 a–d 正常。
- **P5：** 無溢出；head_sortir「OÙ SORTIR CETTE SEMAINE」已去 gloss、未出框；夏雷海報、週三電影欄正常；Q72 題幹在位。
- **P6：** 無溢出；head_3dates「TROIS DATES POUR COMPRENDRE」已去 gloss、未出框；日程表、LE DÉBAT、APRÈS LE VOTE 正常；報刊短語框「法案送交混合委員會。」在位、無溢出。
- **P7：** 無溢出、無重疊、無壓頁腳。A2／B1／B2 三欄語法點、BOÎTE À OUTILS、利特雷版畫、LES PHRASES DE LA SEMAINE（Q97–108，含「四個不定式」欄頭）、CLINIQUE DES ERREURS、LE COURRIER DES LECTEURS（已明確標注編輯部示例、非真實來信）、LA SEMAINE PROCHAINE VOL.8 預告框均完整正常；頁腳「第7版／共8版」。
- **P8：** 無溢出、無重疊、無壓頁腳。Atget 圖已落位（圖注完整印出，與答案區文字無重疊）；A–H 節、MODÈLE 範文、RÉPONSES 全部答案附錄（第1–8版）完整；Q117 題幹印出「C. mercredi 26」（問題在位可見）、Q119「C. jeudi 26」在位；答案區 Q72「aller（去 Futuroscope 看晚會）」與 Q126「B（下午出門去看燈光）」印出無誤；頁腳「第8版／共8版」。

## 十、門禁獨立重跑結果（本輪實測，輸出見 scratch 目錄）

| 門禁 | 本輪結果 | round2 / KIT 宣稱 | 是否一致 |
|---|---|---|---|
| 產物 SHA（print/web/.text.md） | print `9969885d…` 12,563,207 B、web `15aadee1b…` 1,623,308 B、text `3b0cefcb…` 49,737 B | 同（round2） | ✓ |
| `freeze.py baseline`（--build 本版，輸出至本 scratch 副本） | **7/8** SVG 字節一致；僅 p8 不同（在盤 `37ab102f…` vs 重建 `a419e5e0…`） | round2 為 8/8 | ✗（預期內：源碼 Q117 已改、產物未渲染；重建 p8 與在盤 p8 文字層 diff 恰 1 個節點 `C. mercredi 26` → `C. jeudi 26`） |
| `freeze.py diff`（對 core-fr） | 新增 CJK 字符 **2631**；新增 Latin 字串 **258** | 2631 / 257 | △（Latin +1 恰為 Q117 題幹新舊串之差，方向一致；CJK 不變） |
| `audit_freeze_diff.py` v2 | **FAIL**：僅 1 條凍結字面變化——Q117 題幹（核心 1 處／本版 0 處）；新增數字 token 0 | round2 為 PASS | ✗（即問題 1 的機械表現；Q58 兩句已不再差異，核心與本版已同步） |
| `p8.py extract`（--total 150） | 印出注記 **121/150**（parse: joined） | 121/150 | ✓ |
| `p8.py compare`（對核心 P8） | **CLEAN**，missing=[]，extra_count=0，keydiff=[150] | CLEAN keydiff=[150] | ✓ |
| `occlusion_audit.py` | **0 flags**（自檢 6 類陽性對照全部觸發、乾淨對照靜默） | 0 | ✓ |
| `boxtitle_check.py` | 40 titles、388 body lines、**0 DEFECT、0 OBSERVE、0 marginal** | 同 | ✓ |
| 欄頭溢出掃查（sweep，right>1890 或 y>2690） | **0 flags** | 0 | ✓ |
| spill 掃查 | **0 SPILL**（33 boxes、127 candidates、127 OBSERVE） | 0 | ✓ |
| print/web 文字層逐頁比對（post_gates.py） | **8/8 頁 posdiff=0、msdiff=0**；pdftotext 各 49,973 B、逐字節一致 | 同 | ✓ |
| P8 最小字號（print/web） | min **11.25pt**、median 11.25pt、691 spans（≥ 9.75pt 下限，達 §1.1 目標值） | 11.25 | ✓ |
| P8 級別徽章計數 | core = edition = {A2: 16, B1: 15, B2: 7} | 同 | ✓ |
| §1.1 SVG 審計 | paper=True、gold=[]、nearblack=[]、stroked_rects=0 | 同 | ✓ |
| `probe_cjk.py` | 僅「冠」1 命中（已知假報） | 同 | ✓ |
| `freeze.py diff --strict-cjk` | rc=1（預期內：講解層本身就是 CJK；數量已人工裁定） | 同 | —（預期） |

註：`tools/gates.py` 本身為 W47 nl 版專用腳本（硬編碼 core-nl），不適用於本版；本輪按 round2 的 `gates_round2.sh` 相同步驟逐項只讀重跑（`post_gates.py`、`audit_freeze_diff.py`、`sweep_text_overflow.py`、`probe_cjk.py` 係從 round2 工作目錄複製到本輪 scratch 後運行，未寫入他人目錄）。

## 十一、觀察（非問題，不阻塞）

- P2 DIRE LA DATE「12月10日星期四 — 本週繼續，燈光仍在」：燈光節正期為 12 月 5–8 日，12 月 10 日 festival 本體已結束，但部分作品延至 2027 年 1 月 3 日仍可見，「燈光仍在」字面可成立，表述略寬鬆（沿用 round2 觀察）。
- 詞彙表有幾處意譯式釋義（如 P3 `une bougie — 小火苗`、`la couronne — 冠軍獎品`，P5 `une chanson — 可以唱的歌`、`un élève — 學校學員`），在各自語境下可理解，非錯誤（沿用 round2 觀察）。
- P7 語法欄例句「Le derby PSG – Paris FC se jouera samedi 12 décembre」為欄內造句（僅見於 P7，非 8 句金句之一），事實正確，非問題。
- Q103 答案注記「條件式動詞變位：reprendrait」指句中另一動詞，與核心法語注記逐字對應，非問題（見第五節）。

## 十二、待辦（供協調員）

1. 本版**未定稿**：唯一問題為 Q117 干涉項 C「mercredi 26」（產物層）。修復：續派同步渲染（源碼已改，不重複改源碼）——取渲染鎖，重跑 run.py → render.py → webpdf.py → `.text.md` 重導；預期僅 P8 變化（`C. mercredi 26` → `C. jeudi 26`），其餘 7 張 SVG 與三產物其餘部分應逐字節不變。
2. 渲染後須再派一整輪全量校對（round4，SOP §8）：零問題才算定稿；屆時 freeze baseline 應回 8/8、`audit_freeze_diff` 應回 PASS、freeze diff Latin 應回 257。
3. 派單前提勘誤：fr-zh-tw sync q117 並未於 10:41 完成——同步員只改了源碼，未及渲染即被中斷；本版無 SYNC-LOG.md、KIT 無 Q117 記錄。續派同步員時請以本報告第一節及工作日誌為準。
4. 其餘數字與 round2 一致（KIT §四無需更正；freeze diff 新增 CJK 仍為 2631）。
