結論：定稿 (FINAL)

# W50 es-fr ROUND 4 校對報告（VOL.7，12 月 7–13 日刊期）

- 校對人：ROUND 4 proofreader（獨立全量重驗，與修復員不同人）
- 校對日期：2026-12-06
- 產品：2026 年 12 月 6 日 Villamarín→La Cartuja 同步重渲染版（core-es 修正 + es-en/de/fr/it 重同步後）
- 定稿範圍：**填數前版本（PRE-FILL）**。29-N 官方最終結果仍未出（內政部 99.99%），21 個 TO-FILL 標記保持開放；TO-FILL 填數並重渲染後，須再做完整一輪全量校對（同 es-zh-cn round1 的定稿範圍界定）。**在本定稿範圍內零問題。**
- 本輪未改任何文件、未重渲染、未跑 `lint --write`、未做任何 git 操作。

## 一、產品 SHA-256 驗證（本輪親自驗算，與任務給定值逐字一致）

| 產品 | SHA-256 | 大小 |
|---|---|---|
| print PDF | `202bfebf60cc25c7d047cb4bfee9fee4291155291d2b0a5f2733dbde92d305be` | 2,093,584 B |
| web PDF | `82aad9ff3ee0e4162f87255766b899b09dec4982e45cd0aa8744d07827dee6c7` | 398,718 B |
| .text.md | `d6360f3dff475058b585ae9d53cdf2facda8eca4663b18f59b67e6d8b4f4d0ce` | 48,077 B |

與 KIT §9/§14 一致。與 round3 產品不同（round3：print `90af07e7…`、web `40d21750…`、text `55033a42…`），差異僅為 Villamarín→La Cartuja 一處改動所致（KIT §14 稱與 Copa R2 版 diff 僅賽程表第 5 行 1 處，行數不變 1949 行——本輪實測 .text.md 1949 行 ✓）。

## 二、問題清單（共 0 項）

本輪在定稿範圍內未發現任何問題。Round 3 的唯一阻塞問題已解決（見 §三），O1–O5 仍為非阻塞觀察、均未變成阻塞（見 §四）。

## 三、Round 3 阻塞問題獨立重驗：Betis 主場已修為 La Cartuja ✓

### 3.1 事實獨立核實（全新來源，未抄 round3 報告）

- **Betis 2026-27 主場是 Estadio de La Cartuja**：StadiumDB（Villamarín 設計頁）：「The €70 million project began in late July 2025… During the redevelopment, Real Betis has moved its home games to Estadio La Cartuja. The works are to last more than two years, with the planned return to the stadium scheduled for October 2027」；touchlinelive.com Betis 2026/27 頁：「Estadio Benito Villamarín remains a closed construction site… 57,650 Betis season-ticket holders have turned roughly 70,000-capacity Estadio La Cartuja into a formidable autumn base」；footgoal.co 2026-27 歐冠場地表：「Spain | Real Betis | Seville | Estadio Olímpico de La Cartuja (temporary)」。
- **本場比賽逐場確認**：Sportradar 賽程頁：「Real Betis Seville vs Racing Santander — LaLiga 26/27 — Matchday 16 on Saturday, 12 December 2026… At Estadio de La Cartuja in Seville」；OneFootball：「Real Betis - Racing de Santander — When: 2026-12-12T20:00:00Z — Where: Estadio La Cartuja de Sevilla」；fubo/ESPN：「Jornada 16… Desde el estadio La Cartuja」；多家票務（aftertickets、ticketseal、ticketgol、hellotickets）均列 12 月 12 日 21:00、Estadio La Cartuja。開球時間 21:00 CET（20:00Z）與正文「SÁB 12 · 21:00」一致。
- 回歸時間各源說法不一（StadiumDB：2027 年 10 月；touchlinelive：2028/29 賽季），但對 2026 年 12 月這一場毫無歧義：必在 La Cartuja。KIT §14「Villamarín 自 2025 年夏關閉改造、計劃 2027-28 回歸」的表述在本場判斷上正確。

### 3.2 全層計數（本輪實測）

| 層 | 「Villamarín」 | 「La Cartuja」 |
|---|---|---|
| `content34.py`（源碼，:155） | 0 | **1** |
| `svg/p4-deporte.svg` | 0 | **1** |
| `2026-w50-es-fr.text.md` | 0 | **1** |
| print PDF 文字層 | 0 | **1** |
| web PDF 文字層 | 0 | **1** |
| 其餘 `content*.py`（12/56/7/8）+ 其餘 7 張 SVG | 0 | 0 |

- 核心層亦已修：`core-es/content34.py:155` 現為 `("SÁB 12 · 21:00", "Betis – Racing (en La Cartuja)")`；core-es 全層 `villamar` 0 命中、其 text.md 含 `La Cartuja` 1 次。
- P4 卡片目檢：賽程表第 5 行「SÁB 12 · 21:00　Betis – Racing (en La Cartuja)」清晰在位；同表其餘場地（La Cerámica、Riazor、Anoeta、Bernabéu、Camp Nou）與 round3 一致、無誤。無練習依賴此場地（Q47–51 不提場地），答案鍵不受影響。

## 四、Round 3 觀察 O1–O5 處置（本輪重查，均未變成阻塞）

| 觀察 | 本輪狀態 | 定性 |
|---|---|---|
| O1：P7 Marta 來信全角括號「（ejemplo, escrito por la redacción）」 | **仍在**。text.md 第 1463 行；全文僅此一處全角括號（grep 計數 1）；P7 卡片目檢可見。 | 非阻塞，排版觀察，未變 |
| O2：Q69 與 Q81 考同一事實（12 月是考試季） | **仍在**。Q69「Diciembre es mes de… B. exámenes」與 Q81「Diciembre es mes de exámenes. ¿Verdadero o falso?」答案鍵均正確（見 §五）。 | 非阻塞，未變 |
| O3：P6 D 橋接句缺「conjugue si nécessaire」，但題幹「sus ___」已暗示複數 | **仍在**。P6 D 橋接句仍為「Complète avec un mot de l'encadré : escrutinio · escaño · mayoría · pacto」，無 conjugue 提示；Q98「Cada provincia reparte sus ___」（escaños）因「sus」無歧義。 | 非阻塞，未變 |
| O4：Q11 P8 註解措辭鬆散「Le jour de la Constitution déplacé au lundi 7」 | **仍在**。P8 答案仍為「11. 7 — Le jour de la Constitution déplacé au lundi 7」；答案 7 本身正確（題幹「En Madrid, el lunes ___ de diciembre es festivo.」）。 | 非阻塞，未變 |
| O5：人口數口徑差異（正文 38,728,356 為 INE 2026-08-01 截止普查，內政部選舉日檔案為 38,616,949） | **未變**。正文數字仍為 INE 口徑，算術一致（35,958,711 + 2,769,645 = 38,728,356 ✓，本輪重算）；兩數差異是口徑不同，不是錯誤。本輪未獨立重推內政部 38,616,949 一數，沿用 round2 分析。 | 非阻塞，無缺陷 |

## 五、150 題重推（獨立重算）

- `run.py` 登記表（scratch 副本 `regcopy-r4/` 中運行）：總計 **150**；A2 47 / B1 75 / B2 28；分頁 P1 10、P2–P6 各 18、P7 12、P8 38；MODELO **99 詞**（`run.py` 輸出 `MODELO words: 99`）。
- `p8.py extract --total 150`：**150/150，1–150 連續**。
- 登記表 vs P8 實取答案鍵比對（`check_keys_r4.py`）：**149 項完全一致**；唯一差異是 Q150 的指針格式（登記表鍵為「Question ouverte — texte modèle ci-dessous sur cette page」，P8 為「✓」）——格式差異，非答案錯誤（與 round3 同值）。
- 逐題核對題幹與答案鍵：150 題全部正確，包括 Q11（7，見 O4）、Q31（Verdadero，RAE 12 月 3 日首輪投票）、Q41（B，Fernández-Ordóñez 與 Cebrián）、Q63（Sestao–Villarreal 配對屬實，見 §七）、Q75（`jugar`；`jugando` 全文 0 次）、Q87（C，11 月 29 日→12 月 23 日為 24 天，本輪重算 ✓）、Q93/Q127（B，68,2%）、Q112（B，slopaganda，12 月 1 日）、Q137–140 翻譯正確、Q141–144 配對 b/c/d/a 正確、Q150 modelo 99 詞。
- P7 八金句逐句核對 P1–P6 原文，頁碼引用正確（逐字一致，見 §八目檢）。

## 六、機械門（本輪只讀重跑，實際輸出見 scratch 目錄）

| 門 | 實際輸出 |
|---|---|
| `freeze.py diff`（core-es SVG vs 本版 SVG） | rc=0；+428 拉丁字串（round3 同值；法語講解層，預期內）、+8 CJK 均為 U+3000；西班牙語正文凍結 |
| `p8.py extract` | 150/150 |
| `p8.py compare`（vs core-es P8 SVG） | CLEAN；missing=[]、extra_count=0；keydiff=[137, 138]（預期的翻譯方向註記，與 round3 同值） |
| `occlusion_audit.py` | 自檢 OK（6 類植入缺陷均觸發）；0 標記 |
| `boxtitle_check.py` | rc=0；32 標題 / 267 正文行；0 DEFECT、0 OBSERVE、0 marginal |
| `spill_sweep.py` | rc=0；29 框、81 候選；0 SPILL、81 OBSERVE（與 round3 同值，均為 observe） |
| print/web `pdftotext`（純文本） | 各 49,058 字節，**逐字節相同**；帶版式亦相同（各 110,599 字節）；8 頁，1462.5 × 2025 pt |
| P8 最小字號（PyMuPDF） | 10.125 pt（≥ SOP §1.1 下限 9.75 pt）；P8 最大 y 1971.38（即頁腳行本身） |
| TO-FILL 計數 | SVG、.text.md、print 文本、web 文本四層均為 **21**（P1 7 + P6 12 + J16 2）；舊 Copa 槽位 0 次；新 Copa 句每層 1 次 |
| 29-N 數字檢查 | 正文含 **0** 個 29-N 席位/得票數字；PP/PSOE/Vox/Frente Amplio 槽位仍為 [TO-FILL] |

## 七、事實核查（本輪獨立對照可靠來源；未抄 round3 結論，均重查）

| 項目 | 驗證結果 |
|---|---|
| **Betis 主場（本次改動）** | ✓ 見 §三：La Cartuja 多源確認（Sportradar 逐場表、StadiumDB、OneFootball、fubo/ESPN、票務）；Villamarín 2025 年夏起關閉。 |
| **Copa R2 填數（仍在位）** | ✓ 六支西甲淘汰隊與對手配對無誤：Antequera 2-0 Levante、Reus 3-1 Racing、Cartagena 4-3 Elche（加時）、Europa 4-4 Rayo（點球 4-3）、Arosa 1-0 Celta、Real Ávila 1-0 Getafe（Eurosport 全結果頁，round3 已驗，本輪重驗一致）。Q63 配對亦驗：Sestao River–Villarreal 確為 R2 對陣（12 月 2 日，Villarreal 2-1 勝出；Eurosport、Sportradar、EITB）。R2 日期 12 月 1–3 日、28 場；32 強 12 月 15–17 日——正文正確。 |
| RAE（D4，fix2/fix4） | ✓ D3 現為「de Laura Alvea y José F. Ortuño」；BREVES 現為「El jueves 10, nuevo director. (Página 3)」；D4「no se presenta a la reelección」「segunda votación entre Inés Fernández-Ordóñez y Juan Luis Cebrián」；7 處舊串（`de Paz Vega`、`¿renueva Muñoz Machado? (Página 3)`、`COMUNIDAD A COMUNIDAD`、`renueva como director por un tercer mandato`、`Muñoz Machado necesita`、`dos tercios`、`El jueves 3 vota a su director`）全層 0 命中；Q41 印 `41. B`。12 月 3 日首輪無人過半、12 月 10 日第二輪、Muñoz Machado 12 月 1 日宣布不謀連任——round3 已驗，本輪抽查重驗一致（diariodia.es、letralia.com 等）。Grijelmo 12 月 13 日就座（round3 已驗）。 |
| 年度詞彙 | ✓ Oxford 12 月 1 日公布，勝出詞「slopaganda」；候選 doomerism / microdrama / post-literate（Gizmodo 12 月 1 日、AP、OUP LinkedIn 12 月 1 日——本輪新查）。Cambridge「human」（11 月 18 日）、Collins「mogging」（11 月 3 日）、Dictionary.com「maxxing」（10 月 25 日）——round3 已驗，本輪未重查，沿用。 |
| DLE 第 24 版 | ✓ 2026 年 10 月 30 日發佈；99,990 條目、約 209,000 義項；新詞 turistificación、basuraleza、influencer（RAE 官方新聞稿 rae.es、diariodia.es 10 月 30 日——本輪新查）。 |
| 歐冠 MD5 排名 + MD6 賽程 | ✓ 皇馬唯一 5 勝 15 分第 1；巴薩第 4、12 分（round3 已驗，本輪未重查，沿用）。MD6 賽程（Villarreal–Sabah 18:45、巴薩–曼城 21:00 諾坎普；Betis–Como 18:45、阿森納–皇馬 21:00、PSV–馬競 21:00）——round3 已驗，本輪未重查，沿用。 |
| 西甲 J16 | ✓ 10 場賽程與時間全部相符（round3 已驗）；**場地錯誤已修，見 §三**。其餘場地（La Cerámica、Riazor、Anoeta、Bernabéu）無誤。 |
| 馬德里燈飾 / Belén | ✓ 燈飾 11 月 21 日週六點亮；1,400 萬+ LED、250+ 點位；Sol 樹約 37 米；Cibeles 冷杉 22.2 米（diario.madrid.es 官方市政站——本輪新查）。Plaza Mayor 市集 11 月 27 日–12 月 31 日（round3 已驗；正文未寫攤位數 104，不構成問題）。Belén：Comunidad 11 月 26 日–1 月 6 日、約 130 m²、500+ 人偶；Palacio Real 12 月 4 日–1 月 10 日（round3/round2 已驗，本輪未重查，沿用）。 |
| GTA VI | ✓ 2026 年 11 月 19 日發售（Rockstar 官方——本輪新查）；Cocoteo FM 由 Bad Bunny 與 RaiNao 主持；Rosalía《Candy》、Judeline《Besito》、Bb trickz《Malvada》均在 Cocoteo FM 30 首曲目內（Rockstar 官方曲目表經 keengamer/cocoteoradio 核對——本輪新查）。 |
| 選舉日程 | ✓ 總點票 12 月 4–7 日；申訴至 12 月 8 日、各委員會 12 月 9 日前裁決；公佈 12 月 8–16 日；新議會 12 月 23 日週三 **10:00**（Real Decreto 806/2026；Efe 經 tribuna de León/馬德里；milladigital.es 12 月 6 日更新——本輪新查）；18:00 投票率 68.2%（一位小數四捨五入，round3 已驗）；「ENERO — El Rey abre la ronda de consultas」為標準程序（milladigital.es：23 日之後無固定日期）。29-N 臨時結果（PP 132 / PSOE 116 / Vox 52 / FA 10，99.99%）正確地未寫入正文。 |
| El Gordo | ✓ 12 月 22 日週二、Teatro Real、28.7 億歐元（+0.98 億）、205 個系列、每注 20 歐元、頭獎每注 400,000 歐元、淨得 328,000 歐元（400,000 − 20% × 360,000 = 328,000，本輪重算 ✓）、100,000 個號碼 + 1,807 個獎（round3 已驗，本輪未重查，沿用）。 |
| 12 月橋樑假期 | ✓ 9 個自治區 + Melilla 於 12 月 7 日週一放假（Andalucía、Aragón、Asturias、Cantabria、Castilla y León、Extremadura、Madrid、Murcia、La Rioja），其餘地區週一工作；12 月 8 日全國放假（round3 已驗，BOE 決議，本輪未重查，沿用）。 |
| 日期 / 星期 | ✓ 全部正文日期與所述星期相符（Europe/Madrid 時區 `date -d` 核對，本輪重跑）：12-01 週二、12-03 週四、12-04 週五、12-05 週六、12-06 週日、12-07 週一、12-08 週二、12-09 週三、12-10 週四、12-11 週五、12-12 週六、12-13 週日、12-14 週一、12-16 週三、12-17 週四、12-22 週二、12-23 週三、11-19 週四、11-21 週六、11-26 週四、11-27 週五、11-29 週日、11-30 週一、10-25 週日、10-30 週五、11-03 週二、11-18 週三、2027-01-10 週日、2027-01-06 週三。 |

### 核查局限（誠實記錄，非問題）

- **TikTok 標籤瀏覽量**（#gta6 103.8M、#huelga 96.6M、#mercadona 85.3M，11 月 16 日當週）：趨勢池快照數字；公開來源現只提供較晚窗口，無法從公開來源重推 11 月 16 日當週快照。內部一致（數據框、文章、Q65、答案全部一致）。與 round1/round2/round3 的處理相同，不計為問題。
- **FundéuRAE 2025 年度詞「arancel」（2025 年 12 月 17 日公布）**：round2 已驗證，本輪未獨立重確認。
- **Palacio Real Belén（12 月 4 日–1 月 10 日）**：round2 已驗證，本輪未重查（Comunidad/Ayuntamiento 數字與溜冰場日期 round3 已驗）。
- **內政部選舉日檔案人口數 38,616,949**：沿用 round2 分析，本輪未重推（見 O5）。
- **歐冠 MD5 排名、MD6 賽程、橋假 BOE 決議、El Gordo 獎金細節、Grijelmo 就座、Cambridge/Collins/Dictionary.com 年度詞**：round3 已驗，本輪未重查，沿用其結論（本輪重查的項目見 §七標註「本輪新查」者）。

## 八、TO-FILL 與 29-N

- 21/21 TO-FILL 標記完整（P1 7 + P6 12 + J16 2），四層（SVG、.text.md、print、web）一致。
- 正文含 0 個 29-N 席位/得票數字；PP/PSOE/Vox/Frente Amplio 槽位仍為 [TO-FILL]。
- 29-N 臨時結果（PP 132 / PSOE 116 / Vox 52 / FA 10，99.99%）正確地未寫入正文。

## 九、目檢（8/8 頁卡片）

- **P1**：乾淨；TO-FILL 框完整；BREVES LA RAE 行已修；無溢出。
- **P2**：乾淨；「EL PUENTE」標題適配；無溢出。
- **P3**：乾淨；D3 修正已渲染；Teatro Real 1853 照片 + PD 來源標註；圖注首行未超欄；D4 RAE 文字正確。
- **P4**：版式乾淨；Copa 填數完整渲染（2 行，無溢出）；賽程表完整——**「Betis – Racing (en La Cartuja)」已修正在位（§三）**。
- **P5**：乾淨；Q75 橋接註記可見；中部右欄留白為版式空白，非缺陷。
- **P6**：乾淨；350 席圖表 176/174 正確；時間線 + TO-FILL 框完整；「23 DIC. — Se constituyen las nuevas Cortes, a las 10:00」已驗。
- **P7**：乾淨；八金句逐字與 P1–P6 原文一致 + VOL.8 預告；Marta 來信全角括號仍在（O1）；書籍插圖 + PD 來源標註。
- **P8**：乾淨；150 題答案全部在頁內，無頁腳壓力；modelo 99 詞 + 天鵝筆照片及 PD 來源標註。

## 十、附註

- ABSTRACT.txt：一行法文，無 ASCII 雙引號，含刊名、目標語、真實主題、A2–B2、150 題。✓
- 本輪未修改任何產品文件、未重渲染。門日誌與頁面圖像見 scratch 目錄：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-fr-round4/`（`reg-r4.json`、`reg-r4-dump.txt`、`check_keys_r4.py`、各門日誌、`print-r4.txt` / `web-r4.txt`、`print-layout-r4.txt` / `web-layout-r4.txt`）。
- **後續**：本版在填數前範圍內定稿（FINAL）；29-N 填數 + 重渲染後須再做完整一輪全量校對，方可交付。
