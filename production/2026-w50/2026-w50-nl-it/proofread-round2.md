# 校对报告 round2 — 2026-w50-nl-it（同步 core-nl build 13 后全量重校）

- **版**：2026-w50-nl-it（荷兰语目标，意大利语读者），`production/2026-w50/2026-w50-nl-it/`
- **校对员**：独立校对，第 2 轮，怀疑视角（不采信旧轮结论，全部重跑重验）
- **日期**：2026-12-05（UTC 晚间；事实核查以 2026-12-05 当日可查来源为准，截稿 Nov 30）
- **同步基线**：core-nl build 13（nl-sync-B，2026-12-05 16:25–16:56 UTC；本轮只改 Q36）
- **结论：未定稿（NOT FINALIZED）** — blocker B1 ×1（见 §10）。其余全部通过。

## 1. 产物实测（§1：以本轮实测为准）

| 产物 | 大小（字节） | SHA-256（实测） | 与给定值比对 |
|---|---|---|---|
| print PDF `De-Lucerna-VOL7-nl-it.pdf` | 11,375,200 | `46433e6e2895b78da221ca742a33740d6742a5bd236a55c562c0765ff27e907c` | ✓ 前缀/大小一致 |
| web PDF `De-Lucerna-VOL7-nl-it-web.pdf` | 1,627,526 | `478567d5c0c17f8f6252a85e613e26c544e455f084414feb784b6fcf7ba5d192` | ✓ 前缀/大小一致 |
| `.text.md` `2026-w50-nl-it.text.md` | 49,944 | `1e70cc5acc8d44191fc4a894c9fe67ef0811d60a34989d58c629a0ee247265c1` | ✓ 前缀/大小一致 |

- print PDF：8 页，每页 1462.5 × 2025 pt；P8 最小字号 10.125 pt（PyMuPDF，395 spans，中位 10.35 pt，0 spans < 9.75 pt）。
- print 与 web 文字层：`pdftotext -raw` 各 47,547 B、逐字节一致；`-layout` 各 108,150 B、逐字节一致；与 sync-B 的 `print-sync-it.txt`/`web-sync-it.txt` 逐字节相同。默认模式提取 48,521 B 是工具模式差异，非内容差异。
- 8 张 `cards/*.png`（1950×2700）：p1 1,083,050；p2 858,097；p3 956,732；p4 1,026,955；p5 942,326；p6 782,844；p7 1,112,980；p8 1,199,924（与 KIT §9 一致）。
- `ABSTRACT.txt`：一行，意大利语，无 ASCII 双引号，内容与本期一致（Top 2000 前十周一公布、圣诞市场、Gouda 烛光、荷甲第 14 轮、参议院辩论税改）。

## 2. 门禁重跑（全部绿；日志在 `hidden_files/w50/scratch-nl-it-round2-syncb/`）

| 门禁 | 结果 |
|---|---|
| freeze baseline | **8/8** SVG 逐字节一致；哈希与 KIT §9 逐项一致（p1 `876bc245…`、p2 `a66eb770…`、p3 `ccc87330…`、p4 `9ce0b8ce…`、p5 `d5721bc3…`、p6 `f657dba3…`、p7 `e7287f64…`、p8 `f3b84fb0…`）；运行未改动已发货核心 SVG。日志 `freeze-baseline-round2.log`，复现构建 `freeze-round2/` |
| freeze diff（vs core build 13） | rc=0；新增 CJK **16**（全为 U+3000）、新增 Latin **449**，与 KIT 一致。删除串已逐项审计：均为核心中文解释层的词级切分碎片、数字、P8 答案行碎片；无完整荷兰语正文句被删。日志 `freeze-diff-round2.log` / `freeze-diff-round2.json` |
| p8 extract | 核心 150/150，本版 150/150。日志 `p8-extract-round2.log`、`p8-extract-core-round2.log` |
| p8 compare | **CLEAN**，missing=[]，extra_count=0，**keydiff=[137, 138]**（裁决见 §4）。日志 `p8-compare-round2.log` |
| occlusion 几何遮挡扫描 | 自测 OK（6 类 planted 全部触发，干净对照静默）；**0 flags**。日志 `occlusion-round2.log` |
| boxtitle | 19 标题、261 正文行，**0 DEFECT**、0 OBSERVE、0 marginal。日志 `boxtitle-round2.log` |
| spill | 27 框、52 候选，**0 SPILL**、52 OBSERVE。日志 `spill-round2.log` |
| wrap-check | 142 串核查；131 整行；11 处为干净词界换行（Q30 `voor het stadhuis`、Q90 `75 tegen 75`、Q91/Q127 `alleen aannemen of verwerpen`、Q103 `een markt met lichtjes en cadeaus`、Q128 `25 december`、Q130 `Zij kijkt naar Robinson`、Q132 `op zaterdagavond`，及 F1/F2/答案-138 三处正文—答案行合法跨行）；**0 剩余失败**。每处换行均在 SVG 视觉行中逐项确认词界 + 相邻基线续接。脚本 `wrap-check-round2.py`，日志 `wrap-check-round2.log` |

## 3. Q36 五层验证（PASS）

新题干 `Rond 19:50 uur tellen wij samen ___ (aftellen).`，键 `af`；旧题干 `Rond 19:50 uur ___ wij samen`。

| 层 | 新题干 | 旧题干 | 键 `af` |
|---|---|---|---|
| 源码 `content34.py:76-77` | ×1 | ×0 | `"af"` ×1 |
| SVG p3（文档序 `<text>` 连接，非固定串 grep） | ×1 | ×0 | — |
| SVG p8 `36. af — aftellen: tellen af (verbo separabile)` | — | `36. tellen af` ×0 | ×1 |
| print PDF（`-raw` 与 `-layout`） | ×1 | ×0 | P8 答案 ×1 |
| web PDF（`-raw` 与 `-layout`） | ×1 | ×0 | P8 答案 ×1 |
| `.text.md` L168：`36. [B1 · Completare le frasi] Rond 19:50 uur tellen wij samen ___ (aftellen). — Risposta: af (aftellen: tellen af (verbo separabile))` | ×1 | ×0 | ×1 |

注：`scan_svg.py` 固定串断言对词级切分 `<text>` 为假阴性——本轮按位置 + print PDF pdftotext + `.text.md` 词序验证，不只凭断言。

## 4. keydiff [137, 138] 裁决：预期差，非缺陷

- **Q137**：两版题干逐字相同（`De top 10 hoor je op maandag 7 december om 17:00 uur.`）；核心键为中文翻译，本版键为意大利语 `La top 10 va in onda lunedì 7 dicembre alle 17:00.`——翻译正确。
- **Q138**：题干为已修正的 F1 句（`PSV won met 4–0 van Go Ahead Eagles…`）；本版键 `Il PSV vince 4–0 in casa contro il Go Ahead Eagles e guida con 32 punti.` 与核心中文键 `PSV 主场 4–0 战胜前进之鹰，以 32 分领跑` 语义一致。差异仅为翻译目标语——正是 E 节翻译题的本意。

## 5. 事实核查（独立复核，2026-12-05 网页检索；全部逐项确认，除 B1 与三项观察外无误）

### F1 足球（荷甲第 14 轮 + 欧洲赛，psv.nl / ga-eagles.nl / KPN 赛程）
- PSV–Go Ahead Eagles **4–0，主场**，2026-11-28 周六，Philips Stadion（psv.nl：`in eigen huis`）。
- 第 14 轮 9 场比分与本版逐项一致：Groningen–Willem II 1–1、Excelsior–Telstar 1–0、Cambuur–Sparta 2–2、ADO–Utrecht 3–4、Fortuna–Heerenveen 1–2、Feyenoord–Ajax 1–1、PEC–AZ 1–1、NEC–Twente 0–1。积分：PSV 32、Twente 30、Ajax 29、AZ 27（净胜球 +12）、Heerenveen 27（+11）、Feyenoord 26。
- Feyenoord–Ajax 1–1：Brandt 4'、Valente 8'、Paes 67' 扑出 Ferri 点球（65' 判罚，VAR 确认）。
- Real Madrid–PSV 5–1：Perišić 32' 点球，半场 0–1，皇马下半场 5 球（Valverde 50'、Bellingham 60'、Mbappé 64'/84'、Vinícius 87'）。Feyenoord–Porto 0–1：Targhalline 2' 乌龙。
- Sparta Praag–AZ 2–4、NEC–Rennes 3–1；欧联 5 轮后 NEC 10 分（第 8）、AZ 9 分（第 10）。第 6 轮 12-10 周四：AZ–Sturm Graz、Ararat-Armenia–NEC，均为 18:45。
- 第 15 轮：AZ–PSV 12-05 周六 20:00 阿尔克马尔；Ajax–Utrecht 12-06 周日 14:30。第 16 轮全部与 KPN 赛程一致（Utrecht–Fortuna 周六 16:30、Heerenveen–GAE 18:45、PEC–Excelsior 21:00；PSV–Telstar 周日 12:15、Groningen–Feyenoord 14:30、Willem II–ADO 14:30、AZ–NEC 16:45、Ajax–Cambuur 20:00）。Twente–Sparta 列为 2027 年 2 月 6/7 日——本版措辞「推迟至 2027 年 2 月初，确切日期 12 月底公布」与截稿状态一致。
- 欧冠第 6 轮：Viking–Feyenoord 12-08 周二 18:45，Lyse Arena 斯塔万格；PSV–Atlético 12-09 周三 21:00，Philips Stadion；Ajax–St. Truiden 12-10 周四 21:00。

### F2 Top 40（top40.nl 官方第 48 周）
- `Baby Doll` 第 1 名，第 4 周；`Flower In A Hurricane` 升 10 位至第 7，**本周最快攀升**；Last Christmas / Mariah Carey 不在 Top 40 内。
- 拼写见观察 O-R2-4：top40.nl 官写 `Baby Doll`（两词），Spotify/Wikipedia/多家榜单写 `Babydoll`（一词）；本版通篇用 `Babydoll`，内部一致。

### F3 3voor12（3voor12 / TivoliVredenburg）
- Song van het Jaar 音乐节 12-04 周五，TivoliVredenburg 乌得勒支，阵容 IJSLAND、De Staat、J.Bernardt、IDA、Milolaathetlukken；16:00 入场，19:00 倒计时，约 22:15 揭晓，投票自 11-09 起。得主现已揭晓（IJSLAND — TIJDSGEEST），但按截稿 Nov 30 正确留作 TO-FILL。
- Elmer 凭 `MAN, OH MAN!` 获 2026 年 3voor12 Award，第 23 位得主，11-26 于 3FM 公布。

### Top 2000（NPO Radio 2 / Broadcast Magazine）
- 第 28 届；投票 11-30 周一 08:45 至 12-07 周一 16:00，最少 5 首、最多 35 首；前十 12-07 17:00–18:00；完整榜单 12-14 周一；播出自 12-24 23:00 开幕秀（NPO 1），榜单自 12-25 00:00，首次全程电视直播经 NPO 3。2025 前三：Bohemian Rhapsody / Piano Man / Hotel California。巡回巴士 12-05 周六格罗宁根、12-06 周日 Diepenheim。
- **B1（blocker，见 §10）**：巡回巴士每日在站时间。JFK（2026-11-30，UpcomingSounds 转引）：巴士每日 **12:00–18:00** 在站；Middelburg 地方报道：巴士当天下午 12:00 起在站，Ruud de Wild 自 16:00 起在巴士上直播。本版 P1 句「Elke dag van 12:00 tot 16:00 uur kon je er stemmen」把 16:00（实为线上投票截止时间）误作巴士收摊时间，与来源矛盾。
- 其余 16:00 表述均正确：线上投票截止 12-07 16:00（本版 L7/L50/L54、P1「NOG ÉÉN DAG STEMMEN」框、P5 均正确）；Q8/Q114 考的正是线上截止，不受 B1 影响。

### Gouda bij Kaarslicht（Welkom in Gouda 官网）
- 第 71 届，12-11 周五，14:00–22:00；仪式 19:00–20:00 于 Waag 前（市政厅装修至 2027 年中）；官网法语版原话：`Vers 19 h 50, nous compterons ensemble jusqu'au moment magique : l'allumage des lumières du sapin de Noël`——**19:50 倒计时确认**，Q36 题干成立。树来自 Kongsberg，传统自 1956，约 20,000 游客，树高 20–30 米。波兰语源称「约 20:00」为粗略说法，不敌官网 19:50。

### 圣诞市场（多源）
- Haarlem 12-11–13，约 350 摊，免费；Dordrecht 12-10–13；Leiden 12-11–13 + 12-17–20；格罗宁根瑞典市场 12-12–13，€10，Oude Suikerfabriek；乌得勒支 Molen de Ster 12-12–13，免费；Zeist 12-13（+12-20），275+ 摊（本版写 250+ 为安全下限），免费，12:00–18:00；Valkenburg 洞穴市场至 12-30，€9–11；阿姆斯特丹灯光节 11-26 至 1-17；Winter Efteling 11-16 至 2027-01-31。

### Sinterklaas（Muiden / Coevorden）
- Muiden 12-06 周日：场地 17:00 起免费，17:15 Slotplein 告别，约 15 分钟灯光游行至船边（约 17:45 离港）——本版「17:15 集合，约 17:45 开船」一致。Coevorden 许可 17:30–19:30，本版「约 18:30」在其窗口内。

### Dickens Festijn Deventer / A Christmas Carol
- Dickens Festijn：第 34 届，12-12–13，10:00–17:00，Bergkwartier，€7.50 线上 / €9 门口，7 岁及以下免费，950+ 角色。
- 《圣诞颂歌》：1843-12-19 出版，六周写成（Wikipedia / Britannica / Sotheby's 一致）。

### Belastingplan（NOS / Tweede Kamer / Eerste Kamer）
- Tweede Kamer 11-12 以 **76–74** 通过；Eerste Kamer 辩论 12-07–08、投票 12-15；VVD 9 名参议员 11-17 宣布支持（党团领袖 Tanya Klip）；Eerste Kamer 只能接受或否决、不能修改；75 席。VVD 9 席、Eerste Kamer 75 席 / Tweede Kamer 150 席、任期四年、原则上周二开会——均为标准制度事实，本版 P6「DE EERSTE KAMER」框表述正确。

### F1 阿布扎比（AFP / RDS，12-03 截稿前积分）
- Antonelli 已提前夺冠，**427 分**；Verstappen 第二 **316 分**；Russell 282、Hamilton 275、Norris 274。阿布扎比站 12-06 周日收官，赛果留 TO-FILL 正确。

### Thialf 速滑世界杯（ISU World Cup 3）
- 12-04–06，Thialf 海伦芬；Jenning de Boo 11 月初自行车训练中与 Kjeld Nuis 相撞致锁骨骨折，缺席本站（及此前中国、日本两站）。

### Expeditie Robinson（RTL 4）
- 11-01 开播，19 名选手，马来西亚；第 7 集 12-13 周日 20:00 RTL 4；决赛第 18 集 2027-02-28。Maxime Meiland 第 1 位出局、Eliyha Altena 第 2 位、Omar Souidi 第 3 位（去复活岛）；Denice Dest 第 5 集（11-29）第 4 位出局——见观察 O-R2-2（本版按核心 TO-FILL #10 锚定四集）。

### 年度词
- Oxford `slopaganda` 12-01 公布（候选 doomerism、microdrama、post-literate）；Cambridge `human`（11-18）；Collins `mogging`（11-03）。本版只说 Oxford 12-01 公布了得主、名字留空，正确。

### Spotify 11-28 快照（观察 O-R2-3）
- 本版 P3：`Op Spotify stond Babydoll op 28 november ook op nummer 1 — met Last Christmas op 4 en Mariah Carey op 5.` 标注日期的 11-28 日榜未能直接取到；但与已验证轨迹一致：11-14 日榜 LC #21 / MC #33；11-29 日榜 LC #2 / MC #3（Babydoll #1，149,258 次播放）；12-03 日榜 LC #3 / MC #7。11-28 的 #4/#5 落在爬升曲线上，合理；记为「与轨迹一致、未直接验证」，非错误。

## 6. 150 题重验（全数重算重对，不复用旧轮结论）

- 150 题逐题核对题干/课文/键；算术重算：Q45 7−1=6、Q46 71−34=37、Q85 34+28=62、Q87 100；match set Q25–28 与 Q141–144 配对正确。
- Q50 意大利语注释 `L'AZ ha vinto 4–2` 为胜者在前的意大利语惯例，与 2–4 赛果同一事实，非错误。
- Q62（`Feyenoord won met 1–1` 为假）与 Q81（Award 是专辑奖、非歌曲奖，为假）均为有意设计，正确。
- Q150 范文约 100 词，符合 KIT。
- P7 金句 #1–#8 逐字核对原文页；意大利语注释为摘要（如 #3 省 `tot volgend jaar!`、#6 省专辑名），可接受的注释，非缺陷。
- 日期/星期用 `TZ='Europe/Amsterdam' date -d` 全数重验：12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-15 周二、12-19 周六、12-25 周五；11-28 周六、12-01 周二、12-04 周五、2027-02-28 周日、2027-01-01 周五、11-12 周四、11-17 周二、11-30 周一——与本版星期表述全部一致。

## 7. 8 卡目检（逐张看过 `cards/*.png`，1950×2700）

| 卡 | 结果 |
|---|---|
| p1-voorpagina | 干净。刊头、头条、议程框、目录、「HET WOORD VAN DE WEEK」框、图片说明、页脚 `Pagina 1 di 8` 均齐全，无溢出/重叠/压页脚。B1 句在正文可见（见 §10）。Q7–Q10 完整。 |
| p2-leven | 干净。LICHT 框可见「Luce delle candele: la luce delle candele」（观察 O-R2-1）。Westertoren 照片 + CC0 署名齐全。Q11–Q28 完整，页脚 `Pagina 2 di 8`。 |
| p3-cultuur | 干净。Q36 在位：`B1 36. Completa / Rond 19:50 uur tellen wij samen __ (aftellen).`；正文「Rond 19:50 uur tellen we samen af」一致。`Babydoll` 拼写见正文与 Q38。页脚 `Pagina 3 di 8`。 |
| p4-sport | 干净。「PSV won met 4–0 van Go Ahead Eagles en staat bovenaan met 32 punten.」正确。「UITSLAGEN: NOG ONBEKEND」框在位（TO-FILL 披露）。F1 框「Antonelli is al kampioen (427 punten); Verstappen is tweede (316 punten)」正确。页脚 `Pagina 4 di 8`。 |
| p5-jongeren | 干净。3voor12 为现在时：「Vrijdag 4 december is het 3voor12 Song van het Jaar-festival… spelen live.」正确。Robinson 四集锚点可见（观察 O-R2-2）。热带海湾照片 + CC0 署名齐全。页脚 `Pagina 5 di 8`。 |
| p6-verdieping | 干净。Belastingplan 正文 +「DE GRAFIEK」框（34/28/22/16，合计 100）+「DE EERSTE KAMER」框（75/150 席、四年任期、周二开会）均完整，无溢出。页脚 `Pagina 6 di 8`。 |
| p7-taal | 干净。金句 #5 可见：「De 3voor12 Award 2026, de juryprijs voor het beste Nederlandse album, ging naar Elmer – voor het album MAN, OH MAN!」+ 意大利语摘要。Q103 等完整。页脚 `Pagina 7 di 8`。 |
| p8-toets | 干净。答案区：`36. af – aftellen: tellen af (verbo separabile)`、`45. 6`、`137. La top 10 va in onda lunedì 7 dicembre alle 17:00.`、`138. Il PSV vince 4–0 in casa contro il Go Ahead Eagles e guida con 32 punti.` 均在位。无溢出/压字，页脚 `Pagina 8 di 8`。 |

## 8. TO-FILL 与红线扫描

- **TO-FILL 0 处**：`.text.md`、print `-raw`/`-layout`、web `-raw`/`-layout` 四份提取中 `TO-FILL`/`TODO`/`FIXME` 均为 0。
- 10 项 TO-FILL（KIT §6）全部以「赛程/预告 + 披露句」留槽、未编造赛果：P1「De top 10 zelf stond bij het ter perse gaan nog niet vast」；P4「UITSLAGEN: NOG ONBEKEND」框（第 15 轮、Thialf、F1 阿布扎比、3voor12 得主）；P5「op het festival hoor je welk liedje het Song van het Jaar is」；「nog niet bekend」/「ter perse」披露句 print 与 web 各 7 处，一致。
- `.text.md`：CJK 0 字符，U+3000 60 处（分隔符，与 freeze diff 新增 CJK 16 的口径不同，无矛盾）。
- **红线**：无国际政治（战争/地缘/外交均无）；Belastingplan 为荷兰国内政治，允许；无结构标记/内部流程语言外泄（无周次语言代码、仓库链接、SOP/proofread 字样）。

## 9. round1 遗留小项处置（本轮独立裁决）

| 小项 | 本轮处置 |
|---|---|
| O-R2-1 LICHT 框意大利语注释同义反复（`Luce delle candele: la luce delle candele`） | **观察，非缺陷**。print 与 `.text.md` 一致；翻译本身正确（het kaarslicht = la luce delle candele），只是解释未提供超出词头的信息。核心层模板问题（对照 ADVENT 框的解释提供了真信息），不阻塞。 |
| O-R2-2 Robinson 四集锚点 | **观察，非缺陷**。第 5 集 11-29 已播（Denice Dest 第 4 位出局），本版按核心 TO-FILL #10 的既定锚定写四集，内部一致（Q69 键 A）。核心层既定决策，校对员不改判。 |
| O-R2-3 Spotify 11-28 快照 | **观察，非错误**。见 §5：与已验证轨迹一致，未直接取到标注日期的日榜。 |
| O-R2-4 `Babydoll` 拼写 | **非缺陷**。Spotify/Wikipedia/多家榜单用一词 `Babydoll`，top40.nl 官写两词 `Baby Doll`；本版通篇一致。 |
| O-R2-5 O2「`«de top 10»` 冒号差异」 | **非缺陷**。print 中 `«de top 10»` 自成一行（无冒号），`.text.md` 以冒号连接词头与释义——文本层分隔符惯例，内容逐字一致。 |
| round1 的 F1/F2/F3 与 Q36 | 已修正并在本轮 §5/§3 中独立重验通过。 |

## 10. 结论

**未定稿。**

### Blocker B1（唯一）：P1 巡回巴士在站时间写错

- **位置**：P1 正文，`.text.md` L10 / SVG `p1-voorpagina.svg` / print 与 web PDF 全四层一致：`De stembus reed vorige week door Nederland: zaterdag in Groningen, zondag in Diepenheim. Elke dag van 12:00 tot 16:00 uur kon je er stemmen: kies minimaal vijf en maximaal 35 liedjes — jouw Top 2000.`
- **错误**：巴士每日在站时间为 **12:00–18:00**，不是 12:00–16:00。证据：JFK 2026-11-30（UpcomingSounds 转引，注明来源 JFK）：「Volgens JFK staat de bus tussen 12.00 en 18.00 uur op deze plekken」并列出 7 日地点；Middelburg 地方报道：巴士当天下午 12:00 起在站，Ruud de Wild 自 16:00 起在巴士上直播——巴士 16:00 后仍在活动。16:00 是线上投票截止时间（12-07），被误用于巴士。
- **修复**：该句改为 `Elke dag van 12:00 tot 18:00 uur kon je er stemmen`。**只改这一处**：其余 16:00 均正确（线上截止 12-07 16:00：L7/L50/L54、P1「NOG ÉÉN DAG STEMMEN」框、P5），Q8/Q114 考的也是线上截止，键 B 不动。
- **修复位置说明**：该句为荷兰语正文（与核心一致，KIT §2），属核心层文本——应在 core-nl 修正后重新同步，而非仅改本版，否则破坏核心一致性。
- **定稿条件**：修 B1 → 重新渲染 → 全量重校 round3 零发现，方可定稿（SOP §8 循环规则；另见 `weekly-git/AGENTS.md`：未通过一轮零发现校对 + 几何零 flags 的版不得入库）。
