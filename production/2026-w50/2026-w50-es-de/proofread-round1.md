# 校对报告 · 第 1 轮独立校对 — 2026-w50-es-de

- 版：2026-w50-es-de（目标语西班牙语 × 读者母语德语，VOL.7，刊期 2026-12-07–2026-12-13）
- 校对员：独立校对员（第 1 轮）
- 校对时间：2026-12-01（UTC）
- 校对对象：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-es-de/`
  （8 个 SVG＋8 张卡片 PNG＋print/web 双 PDF＋`.text.md`＋`WEEKLY-KIT.md`＋`ABSTRACT.txt`＋构建源码）
- SOP：`SOP.md`（本地版 commit 1462daca；git fetch 隧道断，以本地版为准）
- 工作日志：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-de-proof1/`

## 结论：定稿（第 1 轮，零问题）

本轮全量校对**零阻塞问题**。Q75 同步五处全部核实无误；150 题逐题独立重推全部与 P8 答案一致；
8 版逐版目检无溢出/重叠/压页脚；全部机械门禁复跑通过；事实抽查逐项有公开来源佐证。

**但本版尚未达到可交付状态**——以下两项是生产流程内已登记、须在交付前完成的待办，
不属于本轮发现的问题，本轮结论不覆盖它们：

1. **TO-FILL 22 处待填数**（KIT §6 填数流程）：29-N 正式结果（P1 7 处、P6 12 处，
   待 2026-12-04–07 正式计票，来源 JEC / Interior）与第 16 轮、国王杯第 2 轮赛果
   （P4 3 处，待 2026-12-01–14，来源 LaLiga / RFEF）。填数后须按 KIT §6 重跑全部
   门禁、确认 TO-FILL 残留为 0 后**再交一轮独立校对**，方可 insert/交付。
2. **读者园地来信承诺顺延 VOL.8**（见「已知待办」）。

---

## 一、Q75 同步核验（五处）

| # | 位置 | 核实结果 |
|---|---|---|
| 1 | P8 卡片 `cards/p8-ejercicios.png`（目检裁图） | ✓ 印 `75. jugar — dejar de + infinitivo`，字迹清晰，无遮挡 |
| 2 | print 文字层 `La-Lucerna-VOL7-es-de.pdf`（pdftotext） | ✓ `75. jugar — dejar de + infinitivo`；`jugando` 0 命中；print SHA `d44c7ae174681256dff6448544bea998d2a031a58fedf4b4cb9f7ddd9e4a287e`，与协调员给出的 SHA 一致 |
| 3 | `.text.md`（第 1924 行） | ✓ `75. jugar — dejar de + infinitivo`；`jugando` 全文 0 命中 |
| 4 | P8 SVG `svg/p8-ejercicios.svg`（x=538.5, y=2536.38） | ✓ `75. jugar — dejar de + infinitivo`；8 个 SVG 提取文本中 `jugando` 0 命中 |
| 5 | 登记源 `content56.py:90`＋题头桥接句 | ✓ 登记源键 `jugar`、注释 `dejar de + infinitivo`、题干 `La gente no deja de ___ a GTA VI. (jugar)`；P5 桥接句（`content56.py:89`，P5 卡片目检在位）：「Ergänze die Sätze mit dem Gerundium (-ando / -iendo). Beachte: Nach dejar de steht der Infinitiv.」——完整传达「用动名词补全、注意 dejar de 后接不定式」 |

**关于任务单所列第五处 `registry.json`**：本版目录内**不存在** `registry.json`
文件。核查：11 个 es fanout 中仅 ja/nl/pt/ru 四版有该文件，de/en/fr/it/ko/zh-cn/zh-tw
六版均无；SOP 与 AGENTS.md 均未将其列为交付物；其承载的登记信息即 `content56.py`
的 `e.ex` 登记源（已核，见上表第 5 行），且 `p8.py compare`（canonical 门）已覆盖
同一核对并为 CLEAN。故该处记为 **N/A（文件不存在，非缺陷）**，不影响结论。

另：`jugando` 仅存于 `WEEKLY-KIT.md` 的改动记录文字中（历史说明），不属于版面内容。

---

## 二、全量精读（逐版，德语讲解层逐项对照西班牙语正文）

通读 8 版全部可见文本（SVG 提取文本＋`.text.md`＋双 PDF 文字层三方一致）。
西班牙语拼写、重音、性数配合、变位、标点无误；德语讲解层逐项核对：
全部 HINWEIS/词表/题干说明/答案简析的西班牙语词头均真实出现在正文里
（脚本核查：`·` 分隔的注释词头 0 缺失）；德语译文准确，无机翻痕迹。

逐版要点：

- **P1**：29-N 程序性事实完整（投票 11-29 9:00–20:00、加那利 19:00；选民总数
  38,728,356＝35,958,711＋2,769,645，加法已验，与 INE 口径来源一致，见§五）；
  350 席/绝对多数 176；目录页码与各版一致；QUIZ RELÁMPAGO Q7–Q10 答案与正文一致。
- **P2**：9 自治区＋梅利利亚 trasladan（名单 9＋9＝17 个自治区齐全，另 Ceuta/Melilla
  无误）；Q11–Q28 全部重推通过；「LOS DÍAS DE LA SEMANA」与 P4 赛程一致。
- **P3**：Adviento 三主日（11-29/12-06/12-13）正确；RAE 投票、DLE 数据、El Gordo
  数字全部有来源（见§五）；Q29–Q46 全部重推通过。
- **P4**：LaLiga J16 十场赛程与时间逐场核对官方赛程一致（见§五）；欧冠 J6
  五支西甲球队两夜赛程一致；Q47–Q64 全部重推通过。
- **P5**：GTA VI/Cocoteo FM 曲目与主持人有来源（见§五）；Q65–Q82 全部重推通过，
  其中 Q75 见§一。
- **P6**：计票制度（D'Hondt、3% 门槛、350/176/174、1/4/24 天）内部一致且与 P1
  呼应；「29-N→23-D」时间表与正文一致；Q83–Q100 全部重推通过。
- **P7**：三级语言点（pretérito perfecto / 圣诞词 / 年度词）讲解正确；四条易错
  纠正全部正确（he＋分词、puente 阳性、日期格式、cuando＋将来用虚拟式）；
  「FRASES DE LA SEMANA」8 句逐字核对均出自本期正文（P1×2、P2×2、P3、P4、P5、P6
  各 1）；Q101–Q112 全部重推通过；Q150 范文逐字数＝99 词（80–100 词要求内）。
- **P8**：A–H 八组（Q113–Q150）题干与 P1–P7 呼应无误；答案区按页分组完整；
  Q150 答案 `✓ Siehe den Mustertext in Abschnitt H (99 Wörter)` 与范文一致。

### 150 题逐题独立重推

逐题按题面/原文/图表重推，结果与 P8 印刷答案**全部一致**（150/150）。
机械交叉核对：`.text.md` 编号 1–150 连续无缺重（含 25–28、52–55、141–144 三组配对题）；
`p8.py extract` 150/150 有注；P8 印刷键与本人重推逐项比对一致（详见工作日志
`p8-extract-de.json` 的 keys 表）。配对题字母-释义全部核对：
Q25–28（c/a/b/d）、Q52–55（b/d/a/c）、Q141–144（b/c/d/a）。
Q75 类题干/答案注不定式一致性：全卷仅 Q75 涉及 dejar de＋不定式，题干、桥接句、
答案注三处一致，无同类遗留问题。

---

## 三、日期星期核验（`date -d`，Europe/Madrid）

| 文中日期 | 核验结果 |
|---|---|
| domingo 29 de noviembre | 2026-11-29 星期日 ✓ |
| martes 22 de diciembre | 2026-12-22 星期二 ✓ |
| martes 8 de diciembre | 2026-12-08 星期二 ✓ |
| lunes 7 de diciembre | 2026-12-07 星期一 ✓ |
| domingo 13 de diciembre | 2026-12-13 星期日 ✓ |
| jueves 3 de diciembre | 2026-12-03 星期四 ✓ |
| sábado 5 de diciembre | 2026-12-05 星期六 ✓ |
| domingo 6 de diciembre | 2026-12-06 星期日 ✓ |
| miércoles 9 de diciembre | 2026-12-09 星期三 ✓ |
| jueves 10 de diciembre | 2026-12-10 星期四 ✓ |
| sábado 21 de noviembre | 2026-11-21 星期六 ✓ |

刊期 2026-12-07–2026-12-13 与 VOL.7 台账一致（`tables.py vol 2026-w50` → vol 7）。

---

## 四、8 版逐版看图（cards/*.png 全页目检＋重点裁图）

- P1–P8 全页逐版看过：无溢出、无重叠、无压页脚、无细线穿字、无栏头出框。
- 重点裁图：P8 Q75 行、P5 C 组桥接句＋Q75 题干、P1 结果框、P6 结果表——均清晰在位。
- 几何审计与溢出扫查见§六（均为 0 标记）。

**非阻塞观察 1 项**：P1 目录「Pág. 7 Tres niveles, tres herramientas A2→B2」行，
标题实测宽 239.78 px（Newsreader 17 pt），末字止于 x=1767.28，徽章 A2 起于
x=1770.9，间隙 3.6 px——无重叠、字迹完整可读，仅视觉偏紧。occlusion 审计 0 标记。
建议后续排版留待协调员酌情处理，不列为问题。

---

## 五、事实抽查（公开来源逐项核实）

| 事实 | 核实结果与来源 |
|---|---|
| 29-N 大选真实、PP/Feijóo 胜出、Sánchez 致电祝贺 | ✓ 多家西语媒体 11-29/30 报道：PP 约 132–134 席、PSOE 116、Vox 52、Frente Amplio 10；Sánchez 致电 Feijóo 祝贺（Santa Fe Diario 等）。正文只写胜者不写席位，与 KIT §6 约束一致；临时席位数字各来源互有出入，正是本版留 TO-FILL 的原因 |
| 18:00 投票率 68.2%、比 2023 同一时刻高约 15 点 | ✓ Interior 第二次 avance：68.15%（≈68.2%），2023 同一时刻 53.13%，差 15.02 点；Q93 干扰项 53.2% 即 53.13% 的取整 |
| 选民总数 38,728,356＝35,958,711＋2,769,645 | ✓ 与 INE 咨询 census 口径一致（villaviciosadigital、elconstitucional、demócrata CERA 文均引同一组数；另有 Interior 口径 38,616,949 / 35,953,542 / 2,663,407 在流通，本版数字内部加法一致且有 INE 来源支撑，不构成错误） |
| El Gordo：12-22 周二 9:00 Teatro Real、€2,870M、205 series、€20/注、€400,000/注、净 €328,000、100,000 号码＋1,807 奖 | ✓ 全部核实（emesa-m30、cuentasalcentimo 等；净额算法：(400,000−40,000)×20%＝72,000，400,000−72,000＝328,000） |
| RAE 12-03 周四秘密投票、Muñoz Machado 需 2/3 票连任第三任期、不成则下周新流程（12-10）、Grijelmo 12-13 就职 | ✓ elfolio/elnuevodia/diariodia 均证实 |
| 年度词：Cambridge «human»、Collins «mogging» 11-03、Dictionary.com «maxxing»、Oxford 12-01 公布、四候选 doomerism/microdrama/post-literate/slopaganda；FundéuRAE 2025 «arancel» | ✓ 词与候选名单全部核实。注：Cambridge 公布日来源有分歧（17 日 vs 18 日各有两家来源）、Dictionary.com 亦然（25 日 vs 26 日）；本版取 18 日/25 日，有公开来源支撑，不列为问题 |
| 欧冠 J5 后：Real Madrid 15 分唯一全胜第一、Barcelona 12 分第四；J6 为 12-08/09 | ✓ sportradar/debatedeportivo/escudodigital 等一致；「J6 后仅剩两轮」指 J6 之后（8 轮制），正确 |
| LaLiga J16 十场赛程与时间 | ✓ 与 LaLiga 官方赛程逐场一致（EFE/besoccer/minutonoventa：Elche–Sevilla 12-11 21:00；12-12 Levante–Alavés 14:00、Villarreal–Rayo 16:15、Málaga–Barcelona 18:30、Betis–Racing 21:00；12-13 Atlético–Valencia 14:00、Deportivo–Athletic 16:15、Real Sociedad–Getafe 18:30、Real Madrid–Osasuna 21:00；12-14 Espanyol–Celta 21:00） |
| GTA VI：11-19 发售、Cocoteo FM 由 Bad Bunny＋RaiNao 主持、Rosalía «Candy»、Judeline «Besito»、Bb trickz «Malvada」 | ✓ lavozdelsur/elfolio/GTA 维基等一致 |
| 马德里圣诞灯：11-21 点亮、1,400 万＋LED、250＋处、Sol 树近 37 米、Cibeles 冷杉 22.2 米 | ✓ Ayuntamiento/diario.madrid.es 等一致（Sol 树「近 37 米」与来源措辞一致；Cibeles 来源称「约 22 米」，本版 22.2 米为更精确数字，无矛盾） |
| 圣诞消费：户均 €482.90、31% 用 AI 工具 | ✓ Sensormatic Solutions《Navidad 2026》报告原文数字 |
| DLE 24.ª 版 99,990 条目、约 209,000 义项；「turistificación」「basuraleza」「influencer」为新词 | 核心已核（round3）；本轮未另行检索到反证，沿用核心结论 |

其余趋势池数据（#gta6 103.8M 浏览、「GTA 6 Car Wash」11-14 模板、Belén 500＋人物/约 130 m²、
Plaza Mayor 市场 104 摊、12 月影讯、国王杯 28 场淘汰赛）为核心趋势池数据，本轮未发现反证，
沿用核心 round3 结论。

---

## 六、机械门禁（独立重跑，`tools/venv/bin/python`）

| 门禁 | 结果 |
|---|---|
| `freeze.py diff`（core-es SVG vs 本版 SVG） | rc=0。新增拉丁串 437 条（德语讲解＋答案注释，预期内）；新增 CJK 14 个，全为 U+3000 表格分隔符；西班牙语正文冻结（仅 3 条长拉丁移除串，均为 P8 答案注按读者语重排所致，西班牙语句子本身仍在版） |
| `p8.py extract`（本版 P8，total 150） | 150/150 有注 |
| `p8.py compare`（fix3 核心 P8 vs 本版 P8） | **CLEAN**，missing=[]、extra=0、keydiff=[137, 138]（翻译题注释按读者语重定向，预期差异，与 sync-A 一致） |
| `occlusion_audit.py`（8 个 SVG） | 自检 OK（六类阳性对照全触发、干净对照静默），**0 flags** |
| `sweep_text_overflow.py`（fanout-B 版，改跑 es-de） | **0 flags**（右缘 >1890 或 y>2690）。注：fanout-B 原脚本硬编码仅 pt/nl/ru/ja 四版，未含 es-de；本轮将同款脚本复制到本科 scratch、仅把版名单改为 es-de 后重跑，工具本体未动 |
| print/web 文字层一致 | pdftotext 各 48,599 字节，逐页 diff 为空 |
| P8 最小字号（PyMuPDF，print PDF 第 8 页） | **10.125 pt** ≥ SOP §1.1 下限 9.75 pt |
| TO-FILL 22 处原样 | SVG 22（P1 7、P4 3、P6 12）＝`.text.md` 22＝print 22＝web 22，四处一致 |
| 编号连续性 | `.text.md` 编号 1–150 无缺重；P8 答案 150/150 |
| 期号/页数 | VOL.7（台账一致）、8 页 |
| print SHA | `d44c7ae174681256dff6448544bea998d2a031a58fedf4b4cb9f7ddd9e4a287e`（与协调员给出的一致） |
| `.text.md` | 47,574 字节、1,936 行（与 KIT 一致） |
| ABSTRACT.txt | 德语单行摘要在位，含刊名、目标语、A2–B2、150 题与本期真实主题 |

未跑：`freeze.py baseline`（核心重渲染，属核心门，超出 fanout 校对范围，与 sync-A 处理一致；
本轮 `p8 compare` 已对 fix3 核心 P8 核对）。未跑 insert.py、未 commit、未 push、未发 Discord；
未改任何版文件（只读核查）。

---

## 七、问题清单

**阻塞问题：0。**

**非阻塞记录（不影响定稿，供协调员知悉）：**

1. **已知待办——TO-FILL 22 处**：见结论。填数轮按 KIT §6 执行并再校对。
2. **已知待办——W49 承诺「tus cartas」**：W49 下期预告承诺 W50 刊登读者来信；
   本版 P7 读者园地刊出编辑部撰写的示例信（明确标注 ejemplo、编辑部撰写），
   并以西班牙语＋德语双语披露「截稿时无真实来信，承诺顺延 VOL.8」。
   该处理在 KIT §4 有登记、在版面上有披露、无编造来信，属已记录的编辑决定，
   本轮不列为问题；VOL.8 须兑现。
3. **KIT 文档小注（非版面问题）**：KIT §6 仍写「文本导出 18 处」，§10 已订正为实测
   22 处（§6 该句未同步改）；§6「数值槽位 17 个、标题/表头标记 5 个」的拆分与
   实测（数值槽 18、标记 4，共 22）差一。总数 22 无误，仅 KIT 行文未同步，建议
   填数轮顺手订正。
4. **目检观察**：P1 目录 Pág. 7 行标题与 A2→B2 徽章间隙 3.6 px（见§四），无重叠，
   仅视觉偏紧。
5. **registry.json 缺失说明**：见§一，非缺陷。

---

## 八、逐项核实通过的内容（摘要）

- Q75 五处一致（P8 卡片、print/web 文字层、`.text.md`、P8 SVG、登记源＋桥接句）；
  `jugando` 在版面内容中 0 命中。
- 150 题逐题重推与 P8 答案 150/150 一致；编号 1–150 连续；配对题字母-释义全对。
- 日期星期 11 项全部用 `date -d` 核实通过；选民数加法、350/176/174、24 天、
  68.2% 与 15 点差、€328,000 净额、99 词范文等全部验算通过。
- 德语讲解层词头全部真实出现在西班牙语正文（脚本 0 缺失）；「FRASES DE LA SEMANA」
  8 句逐字出自本期。
- 事实抽查 12 组（29-N、投票率、选民数、El Gordo、RAE、年度词、欧冠、LaLiga、
  GTA VI、马德里圣诞灯、圣诞消费、DLE）均有公开来源佐证。
- 8 版逐版目检通过；几何审计 0 标记；溢出扫查 0 标记；P8 最小字号 10.125 pt；
  print/web 文字层逐字节一致；TO-FILL 22 处四处一致；VOL.7、8 页。
