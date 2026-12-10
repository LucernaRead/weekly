**Verdict: NOT FINAL — 1 issue.**

# W51 es-zh-tw — 獨立校對第 4 輪（FIX2 後重驗）

- 版次：2026-w51-es-zh-tw（西班牙語目標、繁體中文讀者），VOL.8，刊期 2026-12-14–20
- 校對人：獨立校對員（與 FIX2 修復者不同人），第 4 輪
- 日期：2026-12-10（UTC）
- 前情：本版已出版；第 3 輪獨立校對為 FINAL — 0 issues（build 7）。其後 FIX2 修正 SC→TC 字體（僅改版面 `svglib.py` `_sc_index`→`_tc_index`，TTC index 3），重建 8 個 SVG、兩份 PDF、8 張卡片。本輪獨立重驗 FIX2 是否落地，並做一整輪全新校對（SOP §8）。
- 本輪唯一發現：**WEEKLY-KIT.md §9 仍是 build 7 的舊值**（見 §10 Issue #1）。除此之外，本輪所有檢查皆通過。

## 0. 方法與限制（獨立性聲明）

- 本輪所有數字均由我本人用自己的腳本重算，未沿用修復者的腳本輸出作為證據；修復者日誌（FIX2-LOG、FIX-LOG）僅作參考對照。
- 未做整版重渲染（無 CairoSVG 渲染、無 4× 重渲）；僅做輕量 pdftoppm 100 dpi 逐頁比對與小幅 300 dpi 裁切。
- 記憶體門偏差：本輪 free 記憶體全程未達 500 MB（觀測 134–391 MB，renderdiff 結尾短暫 510 MB；available 398–1441 MB）。`/proc/sys/vm/drop_caches` 唯讀，無法清 cache。修復者亦有同樣偏差（free 339 MB、available 703 MB）。渲染鎖：每次檢查 `tools/render.lock.d/` 均為空，無 fr agent 等候；本人未佔鎖。
- 我的 scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-es-zh-tw-r4-dec09/`（腳本與中間檔皆在內）。

## 1. FIX2 落地驗證 — 4 個 SHA 全部相符

本人重算的 SHA-256，與 brief 所列 FIX2 後數值逐字相同：

| 檔案 | 大小 | sha256（本人重算） |
|---|---|---|
| text.md | 51,085 B | `283a51368149e7363645937dd3be165f8fd15a1e062e6dcf1c34ba873b48ad6a`（不變） |
| print PDF | 666,662 B | `05b4a9d06184a6e92e2c90983c37486feb25e0241ddda424ed51a515a691436b` |
| web PDF | 765,856 B | `ab6bd12457e15ab76ecb0a4a898c100655c94c630a4bc722249e539f403ba854` |
| ABSTRACT.txt | 266 B | `cc68e72464aca56334312dcbc01bae8ff4f17a3ccedc8b56a5b066587c1ade03`（不變） |

- 文字層：本人用 pdftotext 抽取 slim print、slim web、fat print、fat web 與修復前已出貨 print（`backup-shipped/`），五份皆 48,876 B、逐字相同；`-layout` 模式亦與修復者 prefix 檔相同（111,465 B）。FIX2 未動任何文字。
- 修復前備份 SHA 亦核實：print `3262252f…`（679,072 B）、web `7b559bde…`（760,911 B），與 FIX2-LOG 一致。

## 2. 字體 — 全部 TC，0 SC

- Print PDF（`pdffonts`）：4 個合併 CJK 字體，皆 `NotoSans/SerifCJKtc-*`；0 個 SC。
- Web PDF：24 個 CJK 字體，皆 `LucernaNotoSans/SerifCJKTC-*`；0 個 SC。
- 8 個 SVG：`CJK TC` 出現 743 次，`CJK SC` 0 次。
- Web 圖片：3/3 DCTDecode JPEG，0 Flate（兩份 PDF 皆經 `pdfimages -list` 核實）。

## 3. 像素證據 — sweep 855/166 完整重現

本人腳本 `recount-r4.py`（同 sweep 方法，Serif SC vs TC 100 pt，bbox 歸一化，計數於本人自抽的修復前 web 文字）：**855 處 / 166 個不同字**，差異字集合與修復者 `differing-chars-web.json` 完全相同（雙向集合差皆空）。前幾名：第 44、空 44、獎 44、週 41、班 26、牙 26、聖 25、答 21、誕 20、案 20。text.md 內同集合：809 處 / 163 個不同字。結果存 `differing-chars-r4.json`。

高解析字形核對（本人腳本 `glyph-r4.py`、`glyph-r4b.py`，slim web PDF 300 dpi 裁切 vs PIL SC/TC 參照同像素尺寸）：

- **週（P1，Serif Bold 27.0 pt）：TC 0.1812 vs SC 0.2677，差距 0.0865 → TC。**本人目視 300 dpi 裁切（`g2-週-p1-1.png`）：辶部兩點清晰可見——決定性證據。
- 獎／空／第的數值傾向混雜、在方法誤差內（本人方法缺水平 text-matrix 校準；絕對差 0.30–0.51 顯示對位誤差主導，例如獎參照墨寬 143 px vs 卡片 96 px）。**此三字不作為證據引用。**字體嵌入證據（僅嵌入 TC 子集，SC 字形無從渲染）＋ sweep ＋ 週的目視，三者共同定案。

## 4. 中文斷行掃描 — 383 段，0 違規

本人腳本 `linebreak-r4.py`（安裝後 SVG，中文規則：禁行首 `。、，．！？：；）」』】}),.:;!?`，禁行尾 `（(［｛〈《「『【`）：**383 個含 CJK 段落，0 違規**。將 `—` 加入禁行首集後恰好 8 個旗標，皆為 P8 的 `— 第 N 頁 —`（第 1–8 頁）。裁定：非違規——`content8.py:132` `af.para(f"— 第 {pg} 頁 —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)`，每條是該頁答案區塊開頭一整段刻意置中的分隔段（SVG y 1342.0、1579.3、1610.6、1670.8、2145.4、2237.0、2239.4、2533.6），雙破折號對稱，非孤立的收尾標點。本輪已在 P8 卡片上目視確認 8 條分隔線皆在各答案區塊頂端、置中、完整（見 §9）。日文禁則（JIS X 4051）不適用本版，已按中文規則執行。

## 5. 簡體字掃描 — 0 滲漏

OpenCC s2t（tools venv 自帶 `opencc`）掃全部版面 SVG 文字（38,961 字）與 web PDF 文字（41,544 字）：兩者皆恰好 10 字變化，全為已記錄的台灣允許形式——布×8（公布）、托×1（聖托馬斯）、里×1（里亞索）。**0 簡體滲漏。**（本人 SVG 字數 38,961 與修復者所述 40,940 不同；變化字集合完全相同，以集合為準。樸素樣本清單曾誤標的 `化` 為 SC/TC 共用字，非簡體專用字。）

## 6. font_dedup 渲染差 — 重測，裁定通過（僅次像素抗鋸齒）

本人腳本 `renderdiff-r4.py`（pdftoppm 100 dpi，float32，逐頁，照片區以安裝後 SVG 為準；渲染檔 `rd4-*.png`）：

- Web fat vs 安裝後 slim（整頁）：P1 0.000149，P2–P6 0.000000，P7 0.000063，P8 0.000048；最差 **0.000149 ≤ 0.0005，通過**（與修復者數值完全相同）。
- Print jpeg 步（fat vs `print-jpeg.pdf`，非照片區）：0.000000–0.000004（與修復者相同）。
- Print dedup 步（print-jpeg vs 安裝後 slim，非照片區）：P1 0.000680、P2 0.001003、P3 0.000515、P4 0.000567、P5 0.000681、P6 0.000252、P7 0.001113、P8 0.000358——6 頁高於 0.0005，與修復者數值相符至約 0.00001。
- 墨量比（深色 <128，非照片區）：0.9994–1.0001（與修復者相同）。
- 強差（>0.1）鄰近度：**以嚴格定義（墨 <128，8 鄰域膨脹）計，僅約 91–92% 在 1 px 內、約 98% 在 2 px 內、約 2.2% 超出 2 px——未能重現修復者「100% 在 1 px 內」的說法**。以墨 <200（抗鋸齒邊緣計為墨）計，P1 與 P7 皆 100.0% 在 1 px 內——修復者的說法僅在此定義下重現。超出 2 px 的像素分散（最密 200 px 方塊僅 45–78／319–589），皆為淺色值（A 147–229，細／淺筆畫的邊緣），無聚集。
- 目視：200 dpi 裁切三個最密方塊（P7 x1000–1200/y800–1000、P2 x600–800/y1000–1200、P1 masthead x1000–1200/y0–200；`crop-p7/p2/p1-{jpeg,slim}-*.png`）——jpeg 步與 slim 渲染目視完全相同，字形／位置相同，無缺字、改字、移位。
- **裁定：dedup 差異僅為次像素抗鋸齒，通過。**但須如實記錄鄰近度定義差異：修復者「100% 在 1 px 內」僅在墨 <200 定義下成立，嚴格深色墨定義下約 92%／98%（1 px／2 px）。

## 7. 三道機械門 — 全部重新執行，通過

- **p8.py compare**（core P8 vs 版面 P8，共 150 題）：**CLEAN**。core 150 註記／版面 150 註記，missing=[]、extra=0、uncertain=[]；keydiff=[137, 138]（資訊性：翻譯題 137/138 的 key 為中文句，TC vs SC——合理）。JSON 存 `p8-compare.json`。
- **occlusion_audit.py**：自測通過（6 類植入缺陷全觸發，乾淨對照靜默）；版面 **0 旗標**，core 0 旗標，NEW vs core 0。JSON 存 `occlusion.json`。
- **freeze.py diff**（core svg/ vs 版面 svg/）：P1 +58/−67、P2 +61/−71、P3 +32/−32、P4 +39/−43、P5 +70/−75、P6 +11/−12、P7 +81/−94、P8 +387/−439；新增 CJK 共 1207，新增拉丁字串 98。裁定：新增 CJK 皆為讀者層註解（週、讀、聖誕、譯註等）；新增拉丁字串為重切分片段（詞彙表 `· word, ` 釋義、P8 答案行、P5 重排句）——已抽查。JSON 存 `freeze-diff.json`。（首次以單檔參數呼叫報 NotADirectoryError——此工具吃目錄。）
- **印出 P8 key vs 登記答案**（本人比對）：150/150 一致，唯一「差異」為 Q150——印出 key 為 `✓`（寫作題印為「150. ✓ 範文見本頁 H 區（99詞）」），登記 key 為「（開放題，範文如下）」，為預期的 Q150 處理，非問題。JSON 存 `p8-extract.json`。
- **題號與級別**：答案 150 題，編號連續 1–150；A2 48／B1 74／B2 28，與 build 登記一致。P8 SVG 註記 150/150（`p8.py extract`）。
- **西班牙語詞彙多重集差異**（本人腳本 `spanish-diff-r4.py`，去 CJK）：P1/P2/P3/P4/P6/P7 僅差頁尾 `LUCERNA SPANISH WEEKLY`（core 頁尾 vs 版面中文頁尾）與 P1 數字格式 `9800`/`1807`（core）vs `9,800`/`1,807`（版面）——同值，僅千分位逗號格式，已在 SVG runs 核實（LOS PREMIOS 框小字 `28.7`、`9,800`/`1,807`）。P8 僅差 `PÁGINA`×8 分隔線（core `— PÁGINA n —` vs 版面 `— 第 n 頁 —`）與 Forqué/Oxford/Cambridge 在中文答案註解內寫作福爾奎獎／牛津／劍橋（Q31、Q40、Q109、Q110、Q112、Q123、Q135 行已核實，西班牙語 key 不變）。P5 的實質差異見 §8。

## 8. P5 與 core-es 的西班牙語差異 — 已裁定，非版面缺陷

版面 `content56.py` 與 core-es `content56.py` 的西班牙語不同（core mtime 2026-12-07 12:53；版面 2026-12-08 11:30）。此為 FIX-LOG Pass 7（第 2 輪 issue）＋ Pass 8，**僅改本版，core-es 刻意不動**，與 es-pt build 10／es-ja build 7 同模式：

- 正文：「el viernes 25 de diciembre llega」→「hace un año, el jueves 25 de diciembre de 2025, llegó」；「se estrenó」→「se había estrenado」；「el jueves 31」→「el miércoles 31」；「¿qué pasará」→「¿qué pasó」。
- 數字框：「25 — de diciembre, viernes」→「25 — de diciembre, jueves: «Stranger Things», volumen 2, hace un año」。
- shb：「el viernes 25 llega」→「el viernes 25 vuelve «Stranger Things», un año después」（2026-12-25 確為星期五——重看行）。
- etvous：「¿Ves … el 25」→「¿Vuelves a ver … el 25」；Q68 題幹「llega el...」→「se estrenó el...」；Q69 註解「大結局12月31日週四」→「大結局2025年12月31日週三」；Q78 題幹「Todos están ___」→「Todos estaban ___」（Pass 8；key「esperando」不變）。
- 本人獨立核實：`date -d`（Europe/Madrid）——2025-12-25 週四、2025-12-31 週三、2025-11-26 週三、2026-12-25 週五、2026-12-17 週四、2026-12-22 週二、2026-12-31 週四。網搜核實《怪奇物語》S5：第 1 卷 2025-11-26、第 2 卷 2025-12-25（週四）、大結局 2025-12-31（週三，美國院線亦同）。**版面事實正確，core 有誤。**記為已裁定／預期差異，非 issue。其他 FIX-LOG pass 僅供背景：Pass 1 修 P2 Q14 key／P8 註解 14（Plaza de España，非 Plaza Mayor）與 P8 Q135 語法分析（繫詞，無直接賓語）；Pass 2 修 P3 Q45 註解（繫詞）＋ P1 BREVES 溢出；Pass 3 移植 D2/D2b/D2c 渲染修復；Pass 4 匯出＋三向檢查；Pass 5 s2t 裁定；Pass 6 渲染／瘦身／KIT（build 5）；Pass 7 重寫（build 6）；Pass 8 Q78（build 7，已出貨）。

## 9. 全文重讀與事實核實

本人讀完 .text.md 全文 1,385 行（P1–P8＋答案 1–150），150 題答案逐題對題幹核對——皆正確。P7「FRASES DE LA SEMANA」8 句引文逐字對原文核實。P7 讀者來信明確標示為編輯部示例、承諾延至 VOL.9（SOP §10 合規）。Q150 範文「Vivo…¡Qué semana!」本人數得 99 詞，與標示相符。答案中所有中文解析的星期／日期與正文一致。

以下事實皆經本輪網搜／`date -d`（Europe/Madrid）獨立核實正確：

- **Goya 2027**：第 41 屆；頒獎禮 2027-02-06 週六，Pamplona Navarra Arena；提名公布 12-15 週二 11:00，由 Irene Escolar 與 Ricardo Gómez 宣讀，Academia YouTube 直播；232 部西班牙長片參選（139 劇情、85 紀錄、8 動畫）；熱門 La bola negra／El ser querido／Amarga Navidad／Yo no moriré de amor／Tres adioses。La bola negra：Feroz 提名 10 項 ✓、Forqué 提名 5 項 ✓、西班牙奧斯卡代表 ✓。
- **Forqué 2026**：第 32 屆，12-19 週六，Palacio Municipal IFEMA Madrid，Gorka Otxoa 與 Rocío Muñoz 主持；最佳劇情片提名恰為 El ser querido／La bola negra／Tres adioses／Yo no moriré de amor；最佳劇集提名恰為 Celeste T2／El castillo／Ravalear／Se tiene que morir mucha gente；César Benítez 金質獎章 ✓。
- **Benidorm Fest 2027**：18 位藝人 10-14 公布，896 首投稿中選出（Vicco、Merche、Isabel Aaiún、Bombai、Ladilla Rusa、Andrés Koi 前 Dvicio、Pipiolas 等）；歌曲 12-17 揭曉；半決賽 2027-01-26 週二、01-28 週四；決賽 01-30 週六，Palau d'Esports L'Illa de Benidorm；RTVE 主席提議維持退出 Eurovision、由理事會決定 ✓。
- **年度詞彙 2026**：Oxford slopaganda 12-01（＋1,300% 用量 ✓）；Cambridge human 11-18；Collins mogging 11-03；Dictionary.com maxxing 10-25。FundéuRAE 2025 年度詞 arancel，2025-12-17 公布 ✓。
- **Avengers: Doomsday**：美國官方上映 2026-12-18 週五；**西班牙上映 12-17 週四**——版面「el jueves 17」與 Q32 key B 對西班牙正確。Dune: Part Three 2026-12-18 ✓。
- **Granada 歐洲文化之都 2031**：2026-12-03 週四由 Tanja Mlaker 於 Museo Arqueológico Nacional（Madrid）宣布；擊敗 Cáceres、Las Palmas de Gran Canaria、Oviedo（初選 9 城）；與 Victoria、Gozo（Malta）共享頭銜；口號「Una llave para Europa」；Plaza del Carmen 現場跟進 ✓。
- **歐冠 2026-27 第 6 輪**：賽程與版面完全一致（Villarreal–Sabah 週二 18:45、Barça–City 週二 21:00、Betis–Como 週三 18:45、Arsenal–Real Madrid 週三 21:00、PSV–Atlético 週三 21:00，12-08–09）；第 5 輪後 Real Madrid 五戰全勝（15 分，第 1）、Barcelona 五戰四勝（12 分）✓；第 7 輪 2027-01-19–20 ✓。
- **OCU／經濟**：聖誕籃 17 種生鮮食品年漲 8.6%，2018 年以來最大 ✓；11 月通膨 4.1% ✓；Randstad 聖誕季 588,365 份合約，較 2025 年 539,210 份 ＋9.1% ✓；11 月登記失業 −4,234 人至 2,418,399 人（「hasta 2,4 millones」✓，SEPE）。
- **旅遊**：西班牙 2026 年 1–10 月國際遊客約 9,000 萬人次（＋4.9%）、花費 1,275.24 億歐元（＋7.5%），皆創紀錄（INE Frontur/Egatur）✓——版面「roza los 90 millones… gasto de 127.524 millones」逐字相符。
- **西甲**：Espanyol–Celta 週一 12-14 21:00 ✓；Barça–Real Sociedad 週六 12-19 21:00 Camp Nou ✓；Celta–Atlético 週日 12-20 16:15 ✓；Deportivo–Real Madrid 週日 12-20 21:00 ✓；Athletic–Betis 週一 12-21 21:00 ✓；Rayo–Málaga 週日 14:00 ✓；Alavés–Elche 週日 18:30 ✓；Valencia–Espanyol 週六 16:15 ✓；Sevilla–Racing 週六 14:00 ✓；Osasuna–Villarreal 週六 18:30 ✓。第 16 輪 12-11 週五–12-14 週一 ✓（Elche–Sevilla 週五 21:00）。
- **《Puedes verlo todo》**：西班牙院線 2026-12-25 上映 ✓（Nathan Fielder／Lance Oppenheim，Elizabeth Holmes 紀錄片，Avalon 發行）。
- 星期抽查（`date -d`）：12-14 週一、12-15 週二、12-16 週三、12-17 週四、12-18 週五、12-19 週六、12-20 週日、12-21 週一、12-22 週二、12-23 週三、2026-12-25 週五、2026-12-31 週四、2027-01-15–20 跨度、11-29→12-23＝24 天、11-29→01-15/20＝47/52 天——皆與版面一致。
- 其他：Fira de Santa Llúcia 始於 1786 年 ✓；La Navideña 開至 1 月 7 日 ✓；Plaza Mayor 市集 104 攤、11-27–12-31 ✓（core FIX-LOG 已有市政府來源）；Forqué 頒獎禮為週六（Q135）✓；退休年齡 2027-01-01 起升至 67 歲 ✓。

## 10. Issue #1（唯一）— WEEKLY-KIT.md §9 仍是 build 7 舊值

**問題**：KIT §9 標題為「最終文件（2026-12-08 11:37 UTC 實測值，build 7；瘦身後文件為準）」，所列 print／web PDF 的大小與 SHA 皆為 build 7 值（print 679,072 B `3262252f…`；web 760,911 B `7b559bde…`），且所列 8 個 SVG hash 全為 build 7 值（p1 `72640062…` 等）。FIX2（2026-12-10）重建了全部 8 個 SVG 與兩份 PDF，現行檔案為 print 666,662 B `05b4a9d0…`、web 765,856 B `ab6bd124…`、SVG hash p1 `e3767999…`、p2 `13df2b05…`、p3 `ca7cc0a9…`、p4 `6b0f0ad0…`、p5 `e60efc4e…`、p6 `8d2042b8…`、p7 `039dd538…`、p8 `f5b75593…`（皆本人重算）。KIT 內無任何 FIX2 章節；FIX2-LOG.md 另有新 SHA，但 KIT 作為版面主紀錄，其「最終文件」一節現已與出貨檔案不符——按 KIT 驗證出貨檔案會判為不匹配。

**影響**：僅紀錄層面；讀者面檔案（PDF、text.md、ABSTRACT）皆正確（見 §1–§9）。修復不需重建、不需重渲染。

**建議修復**：在 KIT 增補 FIX2 一節（或將 §9 更新為 FIX2 實測值並註明 build 7 值已取代），列入新的 PDF 大小／SHA 與 8 個 SVG hash；之後由校對員針對 KIT 做一次定向複核即可，不需重做整輪校對。

## 11. 已知待填 TO-FILL（非本輪 issue）

本輪重讀中計得的 TO-FILL 屬已知待填類（86 個已出版檔案共 609 處，待外部 dated 數據落地後以更正 commit 填入），非本輪新發現：

- P1 BREVES：RAE 主任結果 `[TO-FILL — DIRECTOR DE LA RAE]`。
- P3：Goya 提名 `[TO-FILL — martes 15, 11:00]`；Forqué 得獎 `[TO-FILL — sábado 19]`。
- P4：第 16 輪賽果 `[TO-FILL — JORNADA 16]`（正文＋框 ×2）；歐冠第 6 輪 `[TO-FILL — CHAMPIONS, JORNADA 6]`（正文＋框 ×2）；文末 `[TO-FILL]`。
- P6：EL RESULTADO 框整框 `[TO-FILL — RESULTADO OFICIAL DEL 29-N]`（投票率、PP/PSOE/Vox 票數／席次、絕對多數？）；`[TO-FILL — PENSIONES, DATO DEFINITIVO 15 DIC]`。

**後續提示（非缺陷）**：以下 TO-FILL 依本輪核實現已可填——Goya 提名已於 12-15 公布；Forqué 得獎者已於 12-19 揭曉；歐冠第 6 輪賽果已公開（Villarreal 4–2 Sabah、Barça 2–1 City、Betis 0–0 Como、Arsenal 2–4 Real Madrid、PSV 1–1 Atlético）；第 16 輪賽果已公開；29-N 官方結果與養老金最終數字（12-15）亦應已落地。建議協調員以更正 commit 填入。

## 12. 卡片目視 — 8 張全看，無缺陷

本人逐張目視 `cards/p1-portada.png` … `p8-ejercicios.png`：

- P1：無溢出／重疊；CINCO CLAVES 綠條、EN ESTA EDICIÓN 目錄（頁碼／級別與各頁一致）、LOS PREMIOS 框小字 `28.7`／`9,800`／`1,807`、1890 年版畫附來源、QUIZ RELÁMPAGO Q7–10 皆正常；頁尾「第1頁／共8頁」。
- P2：Q25–28 配對選項目視確認（a. un puesto del mercado de Navidad；b. las luces de Navidad de la calle；c. la escena del Nacimiento；d. un tronco que «caga» regalos en Cataluña），與登記 key（25=c、26=a、27=d、28=b）一致；譯註框正常。
- P3：Q34–37 配對選項目視確認（a. una película larga, de ficción；b. la lista de películas en los cines；c. la ceremonia de entrega de premios；d. la propuesta de un nombre para un premio），與登記 key 一致；攝影機線描插圖標示「非照片」。
- P4：國王盃賽程表（MAR 15／MIÉ 16／JUE 17）完整；Q52–55 配對選項目視確認（a. una ronda a partido único；b. una fecha del campeonato, con diez partidos；c. ganar todos los partidos jugados；d. la primera parte de la Champions, con una tabla única），與登記 key（52=b、53=d、54=a、55=c）一致。
- P5：修正後 Stranger Things 段落（2025-12-25 週四、2025-12-31 週三）與 §8 裁定一致；麥克風線描插圖正常。
- P6：EL RESULTADO 框為 TO-FILL（已知待填）；兩幅圖表（350 席／176 絕對多數；1 天／4 天／24 天／47–52 天）與正文及 Q83–88、Q87–88 一致。
- P7：8 句金句附頁碼引用；讀者來信標示示例＋延至 VOL.9；ERRORES TÍPICOS 4 條修正皆正確（`«Cuando se sorteará El Gordo.»`→虛擬式 `sortee` 等）；中世紀時禱書插圖附來源。
- P8：8 條 `— 第 N 頁 —` 分隔線皆在各答案區塊頂端、置中、完整（§4 裁定目視確認）；答案 4 欄密集但完整，末尾至「150. ✓ 範文見本頁 H 區（99詞）」；抽查答案（1、7、52–55、57–64、68–69、75–82、101–112、113、121、137–150）皆與登記一致；頁尾「第8頁／共8頁」。

## 13. ABSTRACT 與 KIT 其他部分

- ABSTRACT.txt（266 B，SHA 已驗）：繁體中文單行，提及 El Gordo 12-22 開獎、聖誕市集、哥雅／福爾奎獎、西甲／國王盃、貝尼多姆音樂節與就職投票、150 道練習（A2–B2）——與內容一致，0 ASCII 雙引號。
- KIT 其餘部分：build 5–7 章節與本版歷史一致；僅 §9「最終文件」與 8 個 SVG hash 為 build 7 舊值（見 §10）。

## 14. 結論

除 KIT §9 紀錄過期（Issue #1，KIT-only 修復）外，本版讀者面內容、字體、斷行、答案、事實、卡片皆通過本輪獨立重驗。FIX2 的 SC→TC 修正已落地且以像素證據確認；dedup 渲染差僅為次像素抗鋸齒；P5 與 core 的差異為已裁定的正確修正。

**下一步**：修復者更新 KIT §9（FIX2 實測值＋8 個 SVG hash），校對員定向複核 KIT 後，本版可改判 FINAL。
