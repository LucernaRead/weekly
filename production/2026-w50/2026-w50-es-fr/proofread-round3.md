結論：未定稿 (NOT FINAL)

# W50 es-fr ROUND 3 校對報告（VOL.7，12 月 7–13 日刊期）

- 校對人：ROUND 3 proofreader（獨立全量重驗）
- 校對日期：2026-12-06
- 產品：2026 年 12 月 6 日 Copa 填數同步版（es core 填數 + 4 個 es 版重同步後）
- 定稿範圍：**填數前版本（PRE-FILL）**。29-N 官方最終結果仍未出（內政部 99.99%），21 個 TO-FILL 標記保持開放；TO-FILL 填數並重渲染後，須再做完整一輪全量校對（同 es-zh-cn round1 的定稿範圍界定）。
- 本輪未改任何文件、未重渲染、未跑 `lint --write`、未做任何 git 操作。

## 一、產品 SHA-256 驗證（本輪親自驗算，與任務給定值一致）

| 產品 | SHA-256 | 大小 |
|---|---|---|
| print PDF | `90af07e7c1dda5ff3b6cc2e14d7511c9d708ce8898a0479796171a446bc1a172` | 2,093,586 B |
| web PDF | `40d21750230428f02daad0248a831fc333400a276c5c5d200101c47a3d236fb1` | 398,724 B |
| .text.md | `55033a42e5b2d89f36f180a6ae0d6840749893b0c541f3c0a8f7472bfa7505a2` | 48,081 B |

與 KIT §9/§13 及 FILL-SYNC-LOG §6 一致。core-es 填數產品（參考）：print `20b516aa…`、web `e9161be8…`、text `7071fc55…`。

## 二、問題清單（共 1 項，阻塞）

### ISSUE 1（阻塞，核心層事實錯誤）：P4 賽程表「Betis – Racing (en el Villamarín)」場地錯誤

- **位置**：P4 賽程表「SÁB 12 · 21:00 — Betis – Racing (en el Villamarín)」；源頭在 `core-es/content34.py:155`，同步進 `2026-w50-es-fr/content34.py:155`；渲染於 `core-es/2026-w50-es-es.text.md:714` 與 `2026-w50-es-fr/2026-w50-es-fr.text.md:740`，P4 卡片上可見。
- **事實**：Real Betis 本賽季**不在** Benito Villamarín 主場作賽。Villamarín 自 2025 年夏天起關閉大修（計劃 2027-28 回歸），Betis 2025-26 及 2026-27 兩個賽季的主場是 **Estadio de La Cartuja**。證據：
  - futbolhorarios.com Villamarín 指南（2026-11-29 更新）：「cerrado desde el verano de 2025… el Betis juega mientras tanto en el Estadio de La Cartuja」；「Casa temporal: Estadio de La Cartuja (2025-2027)」。
  - sevillaurbana.com：「El Betis juega esta temporada en La Cartuja」。
  - futbollibreehd.online Betis 2026-27 指南：主場比賽在 La Cartuja，不在 Villamarín。
  - deportiva993.com 11 月 28 日直播：Betis–Rayo 在 La Cartuja 舉行。
  - sportradar.com 賽程明列：「Real Betis Seville vs Racing Santander — LaLiga 26/27 — Matchday 16 | Home | Saturday, 12 December 2026 | Estadio de La Cartuja, Seville, Spain」。futbolgodinez.com 同場地亦列 La Cartuja。
- **範圍**：「La Cartuja」在 core-es 與 es-fr 兩個 text.md 中均為 0 次出現；錯誤在核心層，推定影響全部 es 版（本輪只查了 es-fr 與 core-es）。Round2（2026-12-01）稱「球場名全對」是錯的——它漏了這一處。
- **影響**：同表其他場地均正確（La Cerámica、Riazor、Anoeta、Bernabéu、Camp Nou）。無練習依賴此場地（Q47–51 不提場地），答案鍵不受影響。
- **修復方向（僅供報告，不執行）**：core-es `content34.py:155` 的「(en el Villamarín)」改為「(en La Cartuja)」，重同步全部 es 版。12 月 9 日 Betis–Como 歐冠賽亦在 La Cartuja，但正文未給該場場地，無需改動。

SOP §8 要求定稿須全輪零問題；此一事實錯誤使結論為**未定稿**。

## 三、Round2 觀察 O1–O5 處置

| 觀察 | 本輪狀態 | 定性 |
|---|---|---|
| O1：P7 Marta 來信全角括號「（ejemplo, escrito por la redacción）」 | **仍在**。text.md 第 1463 行「— Marta （ejemplo,」；全文僅此一處全角括號（grep 計數 1）。 | 非阻塞，排版觀察，未變 |
| O2：Q69 與 Q81 考同一事實（12 月是考試季） | **仍在**。Q69「Diciembre es mes de… B. exámenes」與 Q81「Diciembre es mes de exámenes. ¿Verdadero o falso?」答案鍵均正確。 | 非阻塞，未變 |
| O3：P6 D 橋接句缺「conjugue si nécessaire」，但題幹「sus ___」已暗示複數 | **仍在**。P6 D 橋接句仍為「Complète avec un mot de l'encadré : escrutinio · escaño · mayoría · pacto」，無 conjugue 提示；Q98「Cada provincia reparte sus ___」（escaños）因「sus」無歧義。附註：「conjugue si nécessaire」出現在 P5 B 橋接句（第 1062 行）。 | 非阻塞，未變 |
| O4：Q11 P8 註解措辭鬆散「Le jour de la Constitution déplacé au lundi 7」 | **仍在**。P8 答案仍為「11. 7 — Le jour de la Constitution déplacé au lundi 7」；答案 7 本身正確（題幹「En Madrid, el lunes ___ de diciembre es festivo.」）。 | 非阻塞，未變 |
| O5：人口數口徑差異（正文 38,728,356 為 INE 2026-08-01 截止普查，內政部選舉日檔案為 38,616,949） | **未變**。正文數字仍為 INE 口徑，算術一致（35,958,711 + 2,769,645 = 38,728,356 ✓）；兩數差異是口徑不同，不是錯誤。本輪未獨立重推內政部 38,616,949 一數，沿用 round2 分析。 | 非阻塞，無缺陷 |

Round2 的兩項**阻塞問題均已解決**：D3（Trinidad 導演現為「de Laura Alvea y José F. Ortuño」，fix2）✓；BREVES 溢出 ✓（spill_sweep 現為 0 SPILL，見 §五）。Round2 的 boxtitle OBSERVE（P2 標題 +102.5px）亦已解決：fix2 N1 將標題縮短為「EL PUENTE」✓。

## 四、150 題重推（獨立重算）

- `run.py` 登記表（scratch 副本 `regcopy-r3/` 中運行）：總計 **150**；A2 47 / B1 75 / B2 28；分頁 P1 10、P2–P6 各 18、P7 12、P8 38；MODELO **99 詞**（手數核對）。
- `p8.py extract --total 150`：**150/150，1–150 連續**。
- 登記表 vs P8 實取答案鍵比對（`check_keys_r3.py`）：**149 項完全一致**；唯一差異是 Q150 的指針格式（登記表鍵為「Question ouverte — texte modèle ci-dessous sur cette page」，P8 為「✓」）——格式差異，非答案錯誤。
- 逐題核對題幹與答案鍵：150 題全部正確，包括 Q11（7，見 O4）、Q31（Verdadero，RAE 第二輪 12 月 10 日）、Q41（B，Fernández-Ordóñez 與 Cebrián）、Q75（`jugar`；`jugando` 全文 0 次）、Q87（C，11 月 29 日→12 月 23 日為 24 天）、Q93/Q127（B，68,2%）、Q112（B，slopaganda）、Q137–140 翻譯正確、Q141–144 配對 b/c/d/a 正確、Q150 modelo 99 詞。
- P7 八金句逐句核對 P1–P6 原文，頁碼引用正確。

## 五、機械門（本輪只讀重跑，實際輸出見 scratch 目錄）

| 門 | 實際輸出 |
|---|---|
| `freeze.py diff`（core-es SVG vs 本版 SVG） | rc=0；+428 拉丁字串（round2 為 +427；+1 即 Copa 填數，符合預期）、+8 CJK 均為 U+3000 |
| `p8.py extract` | 150/150 |
| `p8.py compare`（vs 實時 core P8） | CLEAN；missing=[]、extra_count=0；keydiff=[137, 138]（預期的翻譯方向註記） |
| `occlusion_audit.py` | 自檢 OK（6 類植入缺陷均觸發）；0 標記 |
| `boxtitle_check.py` | rc=0；32 標題 / 267 正文行；0 DEFECT、0 OBSERVE、0 marginal |
| `spill_sweep.py` | rc=0；29 框、81 候選；0 SPILL、81 OBSERVE |
| print/web `pdftotext`（純文本） | 各 49,062 字節，**逐字節相同**；帶版式亦相同（各 110,603 字節）；8 頁，1462.5 × 2025 pt |
| P8 最小字號（PyMuPDF） | 10.125 pt（≥ SOP §1.1 下限 9.75 pt）；P8 最大 y 1971.38 |
| TO-FILL 計數 | SVG、.text.md、print 文本、web 文本四層均為 **21**（P1 7 + P6 12 + J16 2）；舊 Copa 槽位 0 次；新 Copa 句每層 1 次 |
| 29-N 數字檢查 | 正文含 **0** 個 29-N 席位/得票數字（132/133/134/116/117 的命中僅為 P8 答案序號；「79,52」「52 escaños」「10 escaños」「11 escaños」「9 escaños」均 0 次；PP/PSOE/Vox/Frente Amplio 槽位仍為 [TO-FILL]） |

## 六、事實核查（本輪獨立對照可靠來源）

| 項目 | 驗證結果 |
|---|---|
| **Copa R2 填數（本次改動）** | ✓ 六支西甲淘汰隊與對手配對無誤：Antequera 2-0 Levante、Reus 3-1 Racing、Cartagena 4-3 Elche（加時）、Europa 4-4 Rayo（點球 4-3）、Arosa 1-0 Celta、Real Ávila 1-0 Getafe（Eurosport 全結果頁）。Mallorca 是西乙隊，不計入（填數日誌已標註）。Getafe 為兩輪合計第 7 支被淘汰的西甲隊（含首輪 Espanyol）。R2 日期 12 月 1–3 日、28 場；32 強 12 月 15–17 日——正文正確。 |
| RAE（D4） | ✓ 12 月 3 日全體會議秘密投票無人獲絕對多數；第二輪 12 月 10 日在 Inés Fernández-Ordóñez 與 Juan Luis Cebrián 之間（diariodia.es、letralia.com、eldiariodemalaga.es、elconstitucional.es）；Muñoz Machado 12 月 1 日宣布不謀第三任；第三候選人退選。Grijelmo 12 月 13 日讀入會演說並就座（jctraveller.blogspot.com 2026-12-05 訪談；vozuniversal、periodicointeractivo 證實「el día 13 ingresará Álex Grijelmo」）。 |
| D3（Trinidad） | ✓ 正文現為「de Laura Alvea y José F. Ortuño」（round2 阻塞項已修，文本 + P3 卡片均確認）。 |
| 年度詞彙 | ✓ Oxford 12 月 1 日公布，勝出詞「slopaganda」；候選 doomerism / microdrama / post-literate / slopaganda（OUP 新聞資料包、Gizmodo 12 月 1 日）。Cambridge「human」（11 月 18 日）、Collins「mogging」（11 月 3 日）、Dictionary.com「maxxing」（文章日期 10 月 25 日，10 月 26 日報導）均驗證。 |
| 歐冠 MD5 排名 | ✓ 皇馬唯一 5 勝 15 分第 1；巴薩第 4、12 分（realmadrid.com、OneFootball、Claro Sports、365scores、Sportradar）。MD6 賽程（Villarreal–Sabah 18:45、巴薩–曼城 21:00 諾坎普；Betis–Como 18:45、阿森納–皇馬 21:00、PSV–馬競 21:00）已驗；巴薩–曼城在 Spotify Camp Nou 再確認。 |
| 西甲 J16 | ✓ 10 場賽程與時間全部相符（futbolhorarios.com、partidos-de-hoy.com、futbolenlatv.es、betfair）。**惟場地一處錯誤，見 ISSUE 1。** |
| 聖誕消費 | ✓ Sensormatic Solutions「Navidad 2026」報告：家庭平均禮物支出 482.90 歐元（+4.5% vs 2025）；31% 將用 AI 工具（marketingnews.es 10 月 26 日、tradesport.com、licencias.com）。正文「482,90 euros de media; el 31 % usará herramientas de IA」逐字相符。 |
| 選舉日程 | ✓ 總點票 12 月 4–7 日（含 CERA）；申訴至 12 月 8 日，各委員會 12 月 9 日前裁決（正文「9 DIC. — Las juntas resuelven las reclamaciones」正確；capital.es、heraldodeleon.es）；公佈 12 月 8–16 日；新議會 12 月 23 日（capital.es）。18:00 投票率官方 68.15%（內政部第二次預告；按截止時間 68.14%/68.16%）vs 2023 年 53.13% → +15.0 點；正文「68,2%」為一位小數四捨五入，可接受。29-N 臨時結果仍為 99.99%（PP 132 / PSOE 116 / Vox 52 / FA 10，andaluciainforma 引內政部）——正文正確地**未**寫入。 |
| DLE 第 24 版 | ✓ 2026 年 10 月 30 日發佈；99,990 條目、約 209,000 義項；新詞 turistificación、basuraleza、influencer（lavozlitoral、labrujulaocioycultura、palermonline）。 |
| El Gordo | ✓ 12 月 22 日、Teatro Real、28.7 億歐元（+0.98 億）、205 個系列、每注 20 歐元、頭獎每注 400,000 歐元、淨得 328,000 歐元（40,000 歐元以上部分徵 20%）、100,000 個號碼（bbvamijubilacion.es、elconstitucional.es、congresodiario.com）。 |
| 馬德里燈飾 / Belén | ✓ 燈飾 11 月 21 日週六點亮；1,400 萬+ LED、250+ 點位；Sol 聖誕樹約 37 米；Cibeles 冷杉 22.2 米（diario.madrid.es 官方、tourtime.es、lamaletainquieta.com）；Plaza Mayor 市集 11 月 27 日–12 月 31 日、104 攤位。Belén：Comunidad 11 月 26 日–1 月 6 日、128 平方米、500+ 人偶；Ayuntamiento 11 月 26 日–1 月 5 日；Cibeles 溜冰場 12 月 13 日–1 月 6 日（diario.madrid.es）。 |
| GTA VI | ✓ 2026 年 11 月 19 日發售（Rockstar）；Cocoteo FM 由 Bad Bunny 與 RaiNao 主持；Rosalía《Candy》、Judeline《Besito》、Bb trickz《Malvada》（elfolio.es、lado.mx、monterreyrock.com）。 |
| 12 月橋樑假期 | ✓ 9 個自治區 + Melilla 於 12 月 7 日週一放假（Andalucía、Aragón、Asturias、Cantabria、Castilla y León、Extremadura、Madrid、Murcia、La Rioja），其餘地區（Cataluña、Galicia、País Vasco、C. Valenciana、Baleares、Canarias、Castilla-La Mancha、Navarra、Ceuta）週一工作；12 月 8 日全國放假（BOE 2025 年 10 月 17 日決議，BOE-A-2025-21667；democrata.es、elpaisaguilar.es、tempika.com）。 |
| 日期 / 星期 | ✓ 全部正文日期與所述星期相符（Europe/Madrid 時區 `date -d` 核對）：12-03 週四、12-04 週五、12-05 週六、12-06 週日、12-07 週一、12-08 週二、12-09 週三、12-10 週四、12-11 週五、12-12 週六、12-13 週日、12-14 週一、12-16 週三、12-17 週四、12-22 週二、12-23 週三、11-19 週四、11-21 週六、11-26 週四、11-27 週五、11-29 週日、11-30 週一、10-25 週日、10-30 週五、11-03 週二、11-18 週三、2027-01-10 週日、2027-01-06 週三。 |

### 核查局限（誠實記錄，非問題）

- **TikTok 標籤瀏覽量**（#gta6 103.8M、#huelga 96.6M、#mercadona 85.3M，11 月 16 日當週）：趨勢池快照數字；公開來源現只提供較晚窗口（Endless 11 月全月：#gta6 17 億；Ignix 11 月 23 日當週：#gta6 748.6M），無法從公開來源重推 11 月 16 日當週快照。內部一致（數據框、文章、Q65、答案全部一致）。與 round1/round2 的處理相同，不計為問題。
- **FundéuRAE 2025 年度詞「arancel」（2025 年 12 月 17 日公布）**：round2 已驗證，本輪未獨立重確認。
- **Palacio Real Belén（12 月 4 日–1 月 10 日）**：round2 已驗證，本輪未重查（Comunidad/Ayuntamiento 數字與溜冰場日期本輪已驗）。
- **內政部選舉日檔案人口數 38,616,949**：沿用 round2 分析，本輪未重推（見 O5）。

## 七、TO-FILL 與 29-N

- 21/21 TO-FILL 標記完整（P1 7 + P6 12 + J16 2），四層（SVG、.text.md、print、web）一致。
- 正文含 0 個 29-N 席位/得票數字；PP/PSOE/Vox/Frente Amplio 槽位仍為 [TO-FILL]。
- 29-N 臨時結果（PP 132 / PSOE 116 / Vox 52 / FA 10，99.99%）正確地未寫入正文。

## 八、目檢（8/8 頁卡片）

- **P1**：乾淨；BREVES 已修；TO-FILL 框完整；無溢出。
- **P2**：乾淨；「EL PUENTE」標題適配（fix2 N1 解決 round2 OBSERVE）。
- **P3**：乾淨；D3 修正已渲染；Teatro Real 1853 照片 + PD 來源標註；D4 RAE 文字正確。
- **P4**：版式乾淨；Copa 填數完整渲染（2 行，無溢出）；賽程表完整——**惟「Betis – Racing (en el Villamarín)」場地錯誤（ISSUE 1）**。
- **P5**：乾淨；Q75 橋接註記可見。
- **P6**：乾淨；350 席圖表 176/174 正確；時間線 + TO-FILL 框完整。
- **P7**：乾淨；八金句 + VOL.8 預告；Marta 來信全角括號仍在（O1）。
- **P8**：乾淨；150 題答案全部在頁內，無頁腳壓力；modelo 99 詞 + 天鵝筆照片及 PD 來源標註。

## 九、附註

- ABSTRACT.txt：一行法文，無 ASCII 雙引號，含刊名、目標語、真實主題、A2–B2、150 題。✓
- 本輪未修改任何產品文件、未重渲染。門日誌與頁面圖像見 scratch 目錄：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-fr-round3/`（`reg-r3.json`、`reg-r3-dump.txt`、各門日誌、`print-r3.txt` / `web-r3.txt` 等）。
- **後續**：ISSUE 1 須在 core-es 修正並重同步全部 es 版（協調員決定，非本輪職責）；修正後本版須重渲染並再做一輪全量校對。29-N 填數 + 重渲染後亦須再做完整一輪全量校對。
