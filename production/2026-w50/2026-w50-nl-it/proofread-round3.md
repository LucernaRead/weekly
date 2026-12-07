# 校对报告 round3 — 2026-w50-nl-it（全量重校，B1 独立重证）

- **版**：2026-w50-nl-it（荷兰语目标，意大利语读者），`production/2026-w50/2026-w50-nl-it/`
- **校对员**：独立校对，第 3 轮，怀疑视角（不采信旧轮结论，全部重跑重验；B1 从原始来源重新推导）
- **日期**：2026-12-06（UTC 上午；事实核查以 2026-12-06 当日可查来源为准，截稿 Nov 30）
- **同步基线**：core-nl build 13（与 round2 相同基线；本轮未改源码、未重渲染）
- **结论：定稿 (FINAL)** — 全量重校零问题。round2 的唯一 blocker B1 经本轮独立重证为**假 blocker**，句中 12:00–16:00 正确，不改。

## 1. 产物实测（本轮实测，与给定值逐项比对）

| 产物 | 大小（字节） | SHA-256（实测） | 与给定值比对 |
|---|---|---|---|
| print PDF `De-Lucerna-VOL7-nl-it.pdf` | 11,375,200 | `46433e6e2895b78da221ca742a33740d6742a5bd236a55c562c0765ff27e907c` | ✓ 前缀/大小一致 |
| web PDF `De-Lucerna-VOL7-nl-it-web.pdf` | 1,627,526 | `478567d5c0c17f8f6252a85e613e26c544e455f084414feb784b6fcf7ba5d192` | ✓ 前缀/大小一致 |
| `.text.md` `2026-w50-nl-it.text.md` | 49,944 | `1e70cc5acc8d44191fc4a894c9fe67ef0811d60a34989d58c629a0ee247265c1` | ✓ 前缀/大小一致 |

- 门禁跑完后复核三产物 SHA 未变：**产品自 round2 起未被改动**，与任务给定的“fix agent 被叫停前未改任何东西”一致。
- print PDF：8 页，每页 1462.5 × 2025 pt；P8 最小字号 10.125 pt（PyMuPDF，395 spans，中位 10.35 pt，0 spans < 9.75 pt；SOP §1.1 下限 9.75 pt，通过）。
- print 与 web 文字层：`pdftotext -raw` 各 47,547 B、逐字节一致；`-layout` 各 108,150 B、逐字节一致。
- `ABSTRACT.txt`：一行，意大利语，无 ASCII 双引号，内容与本期一致（Top 2000 前十周一公布、圣诞市场、Gouda 烛光、荷甲第 14 轮、参议院辩论税改）。
- 8 张 `cards/*.png` 尺寸与 KIT §9 一致（p1 1,083,050；p2 858,097；p3 956,732；p4 1,026,955；p5 942,326；p6 782,844；p7 1,112,980；p8 1,199,924）。

## 2. 门禁重跑（全部绿；日志在 `hidden_files/w50/scratch-nl-it-round3/`）

| 门禁 | 结果 |
|---|---|
| freeze baseline | **8/8** SVG 逐字节一致；哈希与 KIT §9 逐项一致（p1 `876bc245…`、p2 `a66eb770…`、p3 `ccc87330…`、p4 `9ce0b8ce…`、p5 `d5721bc3…`、p6 `f657dba3…`、p7 `e7287f64…`、p8 `f3b84fb0…`）；运行未改动已发货核心 SVG。日志 `freeze-baseline-round3.log`，复现构建 `freeze-round3/` |
| freeze diff（vs core build 13） | rc=0；新增 CJK **16**（全为 U+3000）、新增 Latin **449**，与 KIT 一致。日志 `freeze-diff-round3.log` / `freeze-diff-round3.json` |
| p8 extract | 核心 150/150，本版 150/150。日志 `p8-extract-round3.log`、`p8-extract-core-round3.log` |
| p8 compare | **CLEAN**，missing=[]，extra_count=0，**keydiff=[137, 138]**（裁决见 §6）。日志 `p8-compare-round3.log` |
| occlusion 几何遮挡扫描 | 自测 OK（6 类 planted 全部触发，干净对照静默）；**0 flags**。日志 `occlusion-round3.log` |
| boxtitle | 19 标题、261 正文行，**0 DEFECT**、0 OBSERVE、0 marginal。日志 `boxtitle-round3.log` |
| spill | 27 框、52 候选，**0 SPILL**、52 OBSERVE（与 round2 同数）。日志 `spill-round3.log` |

## 3. B1 独立重证：假 blocker，句中 12:00–16:00 正确（本轮核心结论）

### 3.1 争议句（四层一致）

P1 正文，`.text.md` L10 / p1 SVG / print 与 web PDF（空白归一化后）全四层一致：`De stembus reed vorige week door Nederland: zaterdag in Groningen, zondag in Diepenheim. Elke dag van 12:00 tot 16:00 uur kon je er stemmen: kies minimaal vijf en maximaal 35 liedjes — jouw Top 2000.` 全文 `18:00` 出现 0 次；其余 14 处 `16:00` 均为线上投票截止（12-07）或 Q8/Q114 考题，全部正确。

### 3.2 本轮独立查到的原始来源（2026-12-06 当日直接打开全文）

1. **Heusden 市政府官网**（heusden.nl，2026-11-26 发布，2026-12-04 更新）：「Op woensdag 2 december 2026 komt NPO Radio 2 naar Heusden vesting, met de Top 2000 Stembus. **De bus staat van 12.00 tot 16.00 uur voor het Stadhuis** aan de Pelsestraat. **Tijdens de Top 2000 Stembus kun je jouw stemlijst delen** en de live-uitzending bekijken.」——市政一级来源：巴士 12:00–16:00 在站，且在此期间可分享/递交投票单。
2. **Middelburg 地方报道**（wijzijndestad.com，2026-11-24，含实用信息栏）：「op dinsdag 1 december 2026 komt de Top 2000 Stembus terug naar Middelburg! **De bus staat die middag van 12.00 tot 16.00 uur bij de ijsbaan op de Markt.** … **Je kunt bij de bus je stem uitbrengen** op je favoriete nummers.」实用栏：「Datum: dinsdag 1 december 2026 — Tijd: **12.00-16.00 uur**」。——地方来源：巴士 12:00–16:00，并**明写可在巴士处投票**。这正是争议句的谓语（`kon je er stemmen`）的直接依据。
3. **Middelburg 现场后记**（同站，2026-12-01）：「**Vanaf 16.00 uur draaide Ruud de Wild vanuit de bus** naast de ijsbaan.」——16:00 起 Ruud de Wild 在巴士上做节目。巴士 16:00 后仍在现场作直播间，这是 18:00 这个数字的来源（见 §3.3）。
4. **NPO 官方巡回路线**（Broadcast Magazine 转引 NPO 通稿，2026-11-30）：巴士路线 11-30 Delft、12-01 Middelburg 冰场、12-02 Heusden 市政厅、12-03 Harderwijk、12-04 Volendam、12-05 Groningen、12-06 Diepenheim——与本版「zaterdag in Groningen, zondag in Diepenheim」逐项一致；通稿未给巴士每日在站时段，只给线上投票截止 12-07 16:00 与前十公布 12-07 17:00–18:00。

### 3.3 对 round2 B1 证据的逐项驳回

- round2 的唯一 18:00 来源是 **JFK 经 UpcomingSounds 转引**：「Volgens JFK staat de bus tussen 12.00 en 18.00 uur op deze plekken」。这是二手杂志说法，与上述两处一级地方公告（Heusden 市政官网、Middelburg 地方报道）直接冲突；一级来源优先。
- round2 称「Middelburg 地方报道佐证巴士 16:00 后仍在活动」——该站的**预告文写的是 12:00–16:00**，与 B1 主张相反；现场后记只说 Ruud de Wild 16:00 起**在巴士上直播**，说的是巴士作直播间的物理滞留，不是投票窗口。
- 18:00 的真实所指有二，皆与投票窗口无关：Ruud de Wild 节目时段 16:00–18:00（自巴士直播）；12 月 7 日前十公布窗口 17:00–18:00。JFK 的 12:00–18:00 是把「巴士在场（含直播时段）」与「可在巴士处投票」混为一谈。
- 关键区分：争议句的谓语是 **stemmen（投票）**，不是「巴士在场」。两处一级公告都把**在巴士处投票**绑在 12:00–16:00 这个窗口上。句中无混淆：16:00 线上投票截止（12-07）与巴士 16:00 收摊只是时间重合，是两个独立事实。
- **结论：B1 不成立。句子正确，不改。**（与协调员 2026-12-05 23:1x UTC 裁决一致，但本结论由本轮独立重证得出，不采信裁决本身。）

## 4. Q36 五层验证（PASS，与 round2 相同方法重跑）

新题干 `Rond 19:50 uur tellen wij samen ___ (aftellen).`，键 `af`。

| 层 | 新题干 | 旧题干 | 键 `af` |
|---|---|---|---|
| 源码 `content34.py:76-77` | ×1（round2 已验，本轮 SVG/PDF/文本层复核一致） | ×0 | `"af"` ×1 |
| SVG p3（文档序 `<text>` 连接，非固定串 grep） | ×1 | ×0 | — |
| SVG p8 `36. af — aftellen: tellen af (verbo separabile)` | — | `36. tellen af` ×0 | ×1 |
| print PDF（`-raw` 与 `-layout`，空白归一化） | ×1 | ×0 | P8 答案 ×1 |
| web PDF（`-raw` 与 `-layout`） | ×1 | ×0 | P8 答案 ×1 |
| `.text.md` L168：`36. [B1 · Completare le frasi] Rond 19:50 uur tellen wij samen ___ (aftellen). — Risposta: af (aftellen: tellen af (verbo separabile))` | ×1 | ×0 | ×1 |

19:50 倒计时本轮亦独立复核：Gouda 官方 2025 programmakrant（goudabijkaarslicht.nl）：「Rond 19.50 uur tellen we samen af naar hét magische moment: het ontsteken van de lichtjes in de kerstboom」；wereldreizigers.nl：「Kerstboom aan om 19.50 uur」；仪式 19:00–20:00 于 Waag 前（市政厅装修至 2027 年中）多源一致。Q36 题干成立。

## 5. 事实核查（本轮独立抽查，2026-12-06 网页检索；其余沿用 round2 已验结论并逐项对过正文）

### Top 2000（NPO / Broadcast Magazine / 市政公告）
- 第 28 届；投票 11-30 周一 08:45 至 12-07 周一 16:00，最少 5 首、最多 35 首；前十 12-07 17:00–18:00；完整榜单 12-14 周一；播出自 12-24 23:00 开幕秀（NPO 1），榜单自 12-25 00:00，首次全程电视直播经 NPO 3。2025 前三：Bohemian Rhapsody / Piano Man / Hotel California。巡回巴士路线 7 日地点与本版一致（见 §3.2 第 4 条）。
- 投票窗口与前十窗口见 §3；其余 16:00 表述均正确（线上截止 12-07 16:00；Q8/Q114 考的正是线上截止）。

### Top 40 第 48 周（Stichting Nederlandse Top 40 / UpcomingSounds / Wikipedia 榜单表）
- `Babydoll` 第 1 名（top40.nl：第四周居首）；`Flower In A Hurricane` **升 10 位至第 7，本周最快攀升**（UpcomingSounds 引官方榜单 2026-11-27；Wikipedia 荷兰 Top 40 周序 38-34-24-17-**7**-5 佐证）；Last Christmas / Mariah Carey 不在当周 Top 40 内（round2 直查 top40.nl 官方第 48 周榜单；本轮所见 BuzzJack 个人榜与 top40-charts 聚合榜含圣诞歌，但二者均非官方荷兰 Top 40——BuzzJack 榜自身注明的官方成绩反证其榜首 Tate McRae 与官方榜首 Babydoll 不同，不推翻官方榜单结论）。
- 拼写见观察 O-R3-4：top40.nl 官写 `Baby Doll`（两词），Spotify/Wikipedia/多家榜单写 `Babydoll`（一词）；本版通篇用 `Babydoll`，内部一致。

### Eredivisie 第 14 轮 + 积分（soccernews.nl / sportradar / stadiro；本轮全 9 场逐项对过）
- PSV–Go Ahead Eagles **4–0，主场**，2026-11-28 周六，Philips Stadion。第 14 轮 9 场比分与本版逐项一致：Groningen–Willem II 1–1、Excelsior–Telstar 1–0、Cambuur–Sparta 2–2、ADO–Utrecht 3–4、Fortuna–Heerenveen 1–2、Feyenoord–Ajax 1–1、PEC–AZ 1–1、NEC–Twente 0–1。积分：PSV 32、Twente 30、Ajax 29、AZ 27（净胜球 +12）、Heerenveen 27、Feyenoord 26。
- Feyenoord–Ajax 1–1：Brandt 4'、Valente 8'、Paes 扑出 Ferri 点球（本轮独立确认进球分钟与扑点事实）。
- 第 15 轮 AZ–PSV 12-05 周六 20:00、Ajax–Utrecht 12-06 周日 14:30；第 16 轮赛程与本版所列逐项一致（Twente–Sparta 推迟至 2027 年 2 月初，措辞与截稿状态一致）。

### Gouda bij Kaarslicht（Welkom in Gouda / dickensfestijn.nl / 多源）
- 第 71 届，12-11 周五，14:00–22:00；仪式 19:00–20:00 于 Waag 前（市政厅装修至 2027 年中）；树来自 Kongsberg，传统自 1956，约 20,000 游客，树高 20–30 米。19:50 倒计时见 §4。
- Dickens Festijn（官方 dickensfestijn.nl）：第 34 届，12-12–13，10:00–17:00，Bergkwartier，€7.50 线上 / €9 门口，7 岁及以下免费，950+ 角色——与本版逐项一致。
- 《圣诞颂歌》：1843-12-19 出版，六周写成（Wikipedia / Britannica / Sotheby's 一致，round2 已验）。

### 3voor12（VPRO / FrontView / 多家）
- Song van het Jaar 音乐节 12-04 周五，TivoliVredenburg 乌得勒支，阵容 IJSLAND、De Staat、J.Bernardt、IDA、Milolaathetlukken；投票自 11-09 起。得主留 TO-FILL 正确（截稿 Nov 30 时未揭晓）。
- Elmer 凭 `MAN, OH MAN!` 获 2026 年 3voor12 Award，**第 23 位得主**，11-26 于 3FM 公布（FrontView / theater.nl / amoledo 多源一致）。

### Belastingplan（taxlive.nl / pondo.nl / zzpnieuws.nl / 多家，本轮独立全项确认）
- Tweede Kamer 11-12 以 **76–74** 通过；Eerste Kamer 辩论 12-07–08、投票 12-15；VVD 9 名参议员 11-17 宣布支持（ANP，党团领袖 Tanya Klip）；Eerste Kamer 只能接受或否决、不能修改；75 席。VVD 9 席、Eerste Kamer 75 席 / Tweede Kamer 150 席、任期四年、原则上周二开会——均为标准制度事实，本版 P6「DE EERSTE KAMER」框表述正确。

### F1 阿布扎比（AFP 2026-12-03 / formula1.com，本轮独立确认截稿前积分）
- Antonelli 已提前夺冠，**427 分**；Verstappen 第二 **316 分**；Russell 282、Hamilton 275、Norris 274。阿布扎比站 12-06 周日收官，赛果留 TO-FILL 正确。

### 其余（与 round2 结论逐项对过正文，无新增疑点）
- 圣诞市场：Haarlem 12-11–13，约 350 摊，免费；Dordrecht 12-10–13；Leiden 12-11–13 + 12-17–20；格罗宁根瑞典市场 12-12–13，€10；乌得勒支 Molen de Ster 12-12–13，免费；Zeist 12-13（275+ 摊，本版写 250+ 为安全下限）；Valkenburg 洞穴市场至 12-30，€9–11；阿姆斯特丹灯光节 11-26 至 1-17；Winter Efteling 11-16 至 2027-01-31。
- Sinterklaas：Muiden 12-06 周日 17:15 集合、约 17:45 开船；Coevorden 约 18:30（许可窗口内）。
- Expeditie Robinson：11-01 开播，19 名选手，马来西亚；第 7 集 12-13 周日 20:00 RTL 4；决赛第 18 集 2027-02-28。Maxime Meiland 第 1 位、Eliyha Altena 第 2 位、Omar Souidi 第 3 位出局（见观察 O-R3-2）。
- 年度词：Oxford 得主 12-01 公布（名字留空，正确）；Cambridge `human`（11-18）；Collins `mogging`（11-03）。
- 3voor12 音乐节阵容、Thialf 世界杯 12-04–06、Jenning de Boo 锁骨骨折缺席——与 round2 结论一致。

## 6. 150 题重验（全数重算重对，不复用旧轮结论）

- 150 题逐题核对题干/课文/键；编号 1–150 连续无缺重（脚本核查：150 个，0 缺失，0 重复）；算术重算：Q45 7−1=6、Q46 71−34=37、Q85 34+28=62、Q87 100（34+28+22+16）；match set Q25–28 与 Q141–144 配对正确（本轮直查 SVG 选项原文：Q25–28 a=小铺位/b=告别/c=四个主日前周日/d=灯光礼物市场；Q141–144 a=烛光/b=投票巴士/c=十佳/d=议院表决时刻；键 25=d、26=a、27=b、28=c、141=c、142=a、143=b、144=d，全部正确）。
- `.text.md` 全部 150 题答案与 print PDF 答案区逐项比对：142 道单键 + 8 道配对全部在 print `-raw` 中找到（唯一未命中是 Q150 开放写作题，无单键，属预期；其范文在 PDF 中在位，实测正好 100 词）。
- Q50 意大利语注释 `L'AZ ha vinto 4–2` 为胜者在前的意大利语惯例，与 2–4 赛果同一事实，非错误。
- Q62（`Feyenoord won met 1–1` 为假）与 Q81（Award 是专辑奖、非歌曲奖，为假）均为有意设计，正确。
- Q150 范文实测 100 词，符合 KIT。
- P7 金句 #1–#8 逐字核对原文页（#1 P1、#2 P1、#3 P7、#4 P3、#5 P4、#6 P5、#7 P6、#8 P6，逐字一致）；意大利语注释为摘要（如 #3 省 `tot volgend jaar!`、#6 省专辑名），可接受的注释，非缺陷。
- keydiff [137, 138] 裁决（与 round2 一致，本轮重验）：Q137 两版题干逐字相同，核心键为中文翻译，本版键为意大利语 `La top 10 va in onda lunedì 7 dicembre alle 17:00.`——翻译正确；Q138 本版键 `Il PSV vince 4–0 in casa contro il Go Ahead Eagles e guida con 32 punti.` 与核心中文键语义一致。差异仅为翻译目标语——正是 E 节翻译题的本意。
- 日期/星期用 `TZ='Europe/Amsterdam' date -d` 全数重验：12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-15 周二、12-19 周六、12-25 周五；11-28 周六、12-01 周二、12-04 周五、2027-02-28 周日、2027-01-01 周五、11-12 周四、11-17 周二、11-30 周一——与本版星期表述全部一致。另独立核实：圣诞假期自周六 12-19 起（Rijksoverheid 2026-2027 校历：19 december 2026 t/m 3 januari 2027，全区一致），P7 下期预告「de kerstvakantie begint op zaterdag 19 december」正确。

## 7. 8 卡目检（逐张看过 `cards/*.png`，1950×2700）

| 卡 | 结果 |
|---|---|
| p1-voorpagina | 干净。刊头、头条、议程框、目录、「HET WOORD VAN DE WEEK」框、图片说明、页脚 `Pagina 1 di 8` 均齐全，无溢出/重叠/压页脚。B1 句在正文可见（见 §3）。Q7–Q10 完整。 |
| p2-leven | 干净。LICHT 框可见「Luce delle candele: la luce delle candele」（观察 O-R3-1）。Westertoren 照片 + CC0 署名齐全。Q11–Q28 完整，页脚 `Pagina 2 di 8`。 |
| p3-cultuur | 干净。Q36 在位：`B1 36. Completa / Rond 19:50 uur tellen wij samen __ (aftellen).`；正文「Rond 19:50 uur tellen we samen af」一致。`Babydoll` 拼写见正文与 Q38。页脚 `Pagina 3 di 8`。 |
| p4-sport | 干净。「PSV won met 4–0 van Go Ahead Eagles en staat bovenaan met 32 punten.」正确。「UITSLAGEN: NOG ONBEKEND」框在位（TO-FILL 披露）。F1 框「Antonelli is al kampioen (427 punten); Verstappen is tweede (316 punten)」正确。页脚 `Pagina 4 di 8`。 |
| p5-jongeren | 干净。3voor12 为现在时：「Vrijdag 4 december is het 3voor12 Song van het Jaar-festival… spelen live.」正确。Robinson 四集锚点可见（观察 O-R3-2）。热带海湾照片 + CC0 署名齐全。页脚 `Pagina 5 di 8`。 |
| p6-verdieping | 干净。Belastingplan 正文 +「DE GRAFIEK」框（34/28/22/16，合计 100，标明 OEFENDATA）+「DE EERSTE KAMER」框（75/150 席、四年任期、周二开会）均完整，无溢出。页脚 `Pagina 6 di 8`。 |
| p7-taal | 干净。金句 #5 可见：「De 3voor12 Award 2026, de juryprijs voor het beste Nederlandse album, ging naar Elmer – voor het album MAN, OH MAN!」+ 意大利语摘要。Q103 等完整。页脚 `Pagina 7 di 8`。 |
| p8-toets | 干净。答案区：`36. af – aftellen: tellen af (verbo separabile)`、`45. 6`、`137. La top 10 va in onda lunedì 7 dicembre alle 17:00.`、`138. Il PSV vince 4–0 in casa contro il Go Ahead Eagles e guida con 32 punti.` 均在位。无溢出/压字，页脚 `Pagina 8 di 8`。 |

## 8. 讲解层（意大利语）对照荷兰语正文

- 全部词汇注释、题干说明、语法讲解、答案简析逐项读过：意大利语准确，与荷兰语正文逐项对应；注释的词均真实出现在正文里（抽查：P1 `de stembus l'autobus del voto`、P2 `uitzwaaien salutare`、P3 `ontsteken accendere`、P4 `strafschop rigore`、P5 `aflevering episodio`、P6 `verwerpen respingere`、P7 `gezongen ha cantato`，全部正确）。
- P7 金句意大利语注释为摘要（省尾句/专辑名），内容无误，非缺陷。
- P8 答案简析 150 条逐条读过，与题干/课文一致；Q139 提示「Fai attenzione alla posizione di ceremonie」措辞略生硬但可理解，非缺陷。
- 刊头刊别「SETTIMANALE OLANDESE　VOL.7　TOP 2000　GOUDA」、页脚「Testo in olandese　Spiegazioni in italiano」与版面语言分工一致。
- `.text.md`：CJK 0 字符（U+3000 60 处为分隔符，与 freeze diff 新增 CJK 16 的口径不同，无矛盾）。

## 9. TO-FILL 与红线扫描

- **TO-FILL 0 处**：`.text.md`、print `-raw`/`-layout`、web `-raw`/`-layout` 四份提取中 `TO-FILL`/`TODO`/`FIXME` 均为 0。
- 10 项 TO-FILL（KIT §6）全部以「赛程/预告 + 披露句」留槽、未编造赛果：P1「De top 10 zelf stond bij het ter perse gaan nog niet vast」；P4「UITSLAGEN: NOG ONBEKEND」框（第 15 轮、Thialf、F1 阿布扎比、3voor12 得主）；P5「op het festival hoor je welk liedje het Song van het Jaar is」；「nog niet bekend」/「ter perse」披露句 print 与 web 各 7 处，一致。
- **红线**：无国际政治（战争/地缘/外交均无）；Belastingplan 为荷兰国内政治，允许；无结构标记/内部流程语言外泄（无周次语言代码、仓库链接、SOP/proofread 字样）。

## 10. 观察项（5 项，均非缺陷，沿用 round2 裁决并经本轮复核）

| 小项 | 本轮处置 |
|---|---|
| O-R3-1 LICHT 框意大利语注释同义反复（`Luce delle candele: la luce delle candele`） | **观察，非缺陷**。print 与 `.text.md` 一致；翻译本身正确（het kaarslicht = la luce delle candele），只是解释未提供超出词头的信息。核心层模板问题，不阻塞。 |
| O-R3-2 Robinson 四集锚点 | **观察，非缺陷**。第 5 集 11-29 已播（Denice Dest 第 4 位出局），本版按核心 TO-FILL #10 的既定锚定写四集，内部一致（Q69 键 A）。核心层既定决策，校对员不改判。 |
| O-R3-3 Spotify 11-28 快照 | **观察，非错误**。见 §5：与已验证轨迹一致（11-29 日榜 LC #2 / MC #3、Babydoll #1），未直接取到标注日期的日榜。 |
| O-R3-4 `Babydoll` 拼写 | **非缺陷**。Spotify/Wikipedia/多家榜单用一词 `Babydoll`，top40.nl 官写两词 `Baby Doll`；本版通篇一致。 |
| O-R3-5 O2「`«de top 10»` 冒号差异」 | **非缺陷**。print 中 `«de top 10»` 自成一行（无冒号），`.text.md` 以冒号连接词头与释义——文本层分隔符惯例，内容逐字一致。 |

## 11. 结论

**定稿。**

- round2 的唯一 blocker B1 经本轮从 Heusden 市政府官网与 Middelburg 地方报道两处一级来源独立重证为**假 blocker**：巴士在站与现场投票窗口确为 12:00–16:00，句中数字正确；18:00 只对应 Ruud de Wild 节目时段（16:00–18:00，自巴士直播）与 12 月 7 日前十公布窗口（17:00–18:00），与投票窗口无关。句子不改。
- 其余全部通过：Q36 五层验证全过；门禁全绿（freeze 8/8、p8 150/150 CLEAN keydiff=[137, 138] 已裁决为预期翻译差、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL）；150 题重验全过（编号连续、答案与 print PDF 逐项比对一致、范文正好 100 词）；8 卡目检干净；TO-FILL 0 处；红线干净；意大利语讲解层对照无误。
- 观察 5 项（均非缺陷，见 §10）。本轮未改任何产品文件（§1 复核 SHA 未变）；按任务要求，本轮只写本报告，不做修复、不重渲染。
