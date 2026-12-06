# W50 es-de 校对报告 — 第 3 轮（独立重做）

**結論：未定稿 (NOT FINAL) — 1 个问题。**

- **问题 1（阻塞，事实错误，核心层继承）：** P4 第 16 轮赛程表「Betis – Racing (en el Villamarín)」——皇家贝蒂斯本赛季主场不是比利亚马林球场，而是卡图哈球场（Estadio de La Cartuja）。须核心侧修 + 重新 fan-out + 各版重校。

本轮为从头全量重做，**不采信第 2 轮「未定稿 — 2 个问题」结论中已修项的通过状态**，全部逐项重新核实。第 2 轮的问题 1（P1 BREVES 溢出）与问题 2（D3 Trinidad 导演）均已核实修好，不再列入问题清单。

- 版：es-de（西语目标 × 德语读者），VOL.7，刊期 2026-12-07–2026-12-13
- 校对员：第 3 轮独立校对（只读核查，未改任何版文件，未重渲染）
- 校对日期：2026-12-06
- SOP：本地版（`weekly-git/SOP.md`，§8 proofread-until-zero）
- 产物核对基准：本轮任务书给定的 SHA-256（实测一致，见门禁表）+ KIT §13（Copa R2 填数同步）+ FILL-SYNC-LOG.md

**定稿范围说明（pre-fill 版）：** 本轮校对的产物为填数前版本：29-N 官方最终结果仍未出炉（内政部官方门户仍为临时计票 99.99%，正式计票 12-04–07 进行中），P1 7 处 + P6 12 处共 19 处 TO-FILL 保留，另 LaLiga 第 16 轮 2 处，共 21 处 TO-FILL。本结论针对该 pre-fill 产物；29-N 填数并重渲染后，须再做完整一轮全量校对。

---

## 问题清单

### 1. P4 赛程表球场注错 — 阻塞（核心层事实错误）

- **位置：** P4「LA JORNADA 16　LOS DIEZ PARTIDOS」赛程表，第 5 行：`SÁB 12 · 21:00　Betis – Racing (en el Villamarín)`
- **错误：** 皇家贝蒂斯 2026-27 赛季的主场不是比利亚马林球场（Estadio Benito Villamarín）。该球场自 2025 年夏天起关闭改造（新 Preferencia 看台，工期约三年，计划 2027-28 赛季回归），贝蒂斯自 2025-26 赛季起暂居卡图哈球场（Estadio de La Cartuja）——包括本场 Betis–Racing（12 月 12 日周六 21:00）。
- **证据（本轮新鲜外部核实，2026-12-06）：**
  - Sportradar 赛程表逐场列明：`Real Betis Seville vs Racing Santander — LaLiga 26/27 — Matchday 16 | Home | Saturday, 12 December 2026 | Estadio de La Cartuja, Seville`；同表亦列 Betis–Como（12 月 9 日欧冠）在 La Cartuja。
  - 多源一致：futbolhorarios.com（「Estadio Benito Villamarín… está cerrado desde el verano de 2025… el Betis juega mientras tanto en el Estadio de La Cartuja」；「Casa temporal: Estadio de La Cartuja (2025-2027)」；「el regreso al Villamarín está previsto para la temporada 2027-28」）、footgoal.co（「¿Dónde juega el Betis en 2026-27? En el Estadio de La Cartuja… de forma provisional desde 2025/26」）、futbollibreehd.online（「los partidos de local son en La Cartuja, no en el Villamarín」）。
- **继承关系：** 错误源自核心，`core-es/content34.py:155` 同文 `("SÁB 12 · 21:00", "Betis – Racing (en el Villamarín)")`；本版 `content34.py:155` 逐字照搬，P4 SVG 两版各 1 处命中；`La Cartuja` 在核心与本版 P4 SVG 中均为 0 命中。属核心层错误，须核心侧修后向 11 版重新 fan-out，各版重校（与 D3 / BREVES 溢出同一处理路径）。
- **建议修法：** 核心 `content34.py:155` 改为 `Betis – Racing (en La Cartuja)`，重渲染核心 + 11 版，重跑全部门禁，各版重校。
- **同类扫查（已做，无其他问题）：** 赛程表其余球场注全部核实无误——Villarreal–Rayo（en La Cerámica）✓、Deportivo–Athletic（en Riazor）✓、Real Sociedad–Getafe（en Anoeta；Reale Arena 通称仍为 Anoeta，可接受）✓、Real Madrid–Osasuna（en el Bernabéu）✓；其余 5 场无球场注。P4 正文「el Betis recibe al Como」未写球场，无错误。
- **为何前两轮漏检：** 第 1/2 轮核实了全部 10 场对阵与时间（与官方赛程一致），但未逐一核对括号里的球场注。

---

## 门禁结果（全部独立重跑）

| 门禁 | 结果 |
|---|---|
| 产物 SHA-256 核对（任务书给定值） | **通过** — print `e78a37ca30b27dd568e997d762d34ea00a4fa97953df907c99e46090c6c66488`（2,097,680 B）、web `3345a31cbf4f380dc084530d27bca90b0f31ec6d4937785ffbd2873b72dcf0a7`（402,849 B）、`.text.md` `e25542da9ccdc6b82d80bfd9d9e38f08fd7a841e6e84d9ab37f062efec2d77e4`（47,877 B），三值与任务书逐字一致 |
| `freeze.py diff`（fill 后核心 SVG vs 本版 SVG） | **通过**（rc=0）— 新增拉丁字符串 438 条（德语讲解 + 答案注释，符合预期），新增 CJK 14 条（均为 U+3000 表格分隔符）；西语正文冻结 |
| `p8.py extract`（本版 P8） | **通过** — 150/150 |
| `p8.py compare`（vs fill 后核心 P8） | **CLEAN** — missing=[]，extra=0，keydiff=[137, 138]（符合预期：翻译题注释改向德语读者语） |
| `occlusion_audit.py` | **通过** — 自测正常（6 类植入缺陷均触发、干净对照静默），**0 flags** |
| `boxtitle_check.py`（版目录） | **通过** — 32 标题，274 正文行，0 DEFECT，0 OBSERVE，1 marginal（P1 `KURZNACHRICHTEN` +0.7 px，≤1.0 px 容差，fill 轮已记，见观察项） |
| `spill_sweep.py`（版目录） | **通过** — 29 个框，80 个候选，**0 SPILL**，80 OBSERVE（均为相邻栏/框题候选，目检无溢出） |
| 右缘溢出扫描（`sweep_text_overflow_round3.py`） | **通过** — 0 flags（右缘 >1890 或 y>2690） |
| `check_final50_de.py`（pt 版脚本的 es-de 改写） | **CHECK_FINAL PASS** — 8/8 页，逐页词数 print==web（P1 841、P2 916、P3 897、P4 936、P5 745、P6 992、P7 865、P8 2227），全文档词多重集相等，TO-FILL 21/21，P8 最小字号 **10.125 pt**（≥ SOP §1.1 下限 9.75 pt） |
| print/web 文字层 | **通过** — `pdftotext` 各 48,911 字节、逐字节一致，8/8 页逐字相同 |

门禁日志见工作目录 `hidden_files/w50/scratch-es-de-round3/`（`gates-round3.log`、`gates-de.json`、`freeze-diff-de.json`、`p8-extract-de.json`、`p8-compare-de.json`、`occlusion-de.json`、`boxtitle-de.log`、`spill-de.log`、`sweep` 输出在 gates 日志内、`check-final50-round3.log`、`print.txt`、`web.txt`、`run_gates_round3.py`、`sweep_text_overflow_round3.py`、`check_final50_de.py`）。

---

## 全量校对摘要（除问题 1 外，全部通过）

- **150 题逐题重推：** 题面 × 正文 × 图表 × P8 答案区逐题对照，全部一致。编号 1–150 连续，无缺号、无重号（匹配组 25–28、52–55、141–144 按区间处理）。分级徽章计数：**A2 47 / B1 75 / B2 28 = 150**（徽章实测 141 枚 + 3 组匹配题各 4 题共用 1 枚：Q25–28 全 A2、Q52–55 全 B1、Q141–144 全 B2， reconciles 恰好）。逐页题数：P1 10、P2–P6 各 18、P7 12、P8 38。匹配组配对核实：Q25–28 c/a/b/d、Q52–55 b/d/a/c、Q141–144 b/c/d/a。
- **8 句金句（P7 FRASES DE LA SEMANA）：** 每句在其正文页 SVG 与 P7 SVG 中各出现恰一次（程序核实，空白归一化后计数 1/1，共 8/8）。
- **Q150 模范文：** 自 print PDF 文字层实测 **99 词**，与 KIT 宣称一致。
- **日期：** 全部用 `date -d`（Europe/Madrid）核实星期，全部正确：2026-11-29 周日、11-30 周一、12-01 周二、12-02 周三、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-16 周三、12-17 周四、12-22 周二、12-23 周三、11-19 周四、11-21 周六、10-30 周五、11-18 周三、11-03 周二、10-25 周日。算术核实：38,728,356 = 35,958,711 + 2,769,645；11 月 29 日→12 月 23 日 = 24 天；El Gordo 净额 400,000 − (400,000−40,000)×20% = 328,000。
- **德语讲解层：** print/web 文字层 CJK 字符 0 个；SVG 中唯一 CJK 为嵌入蛾 SVG 的 `<title>Lucerna 三色蛾</title>`（元数据，不渲染）。`.text.md` 中 U+3000 均为表格分隔符。P7 读者来信的「Nota de la redacción」（西语）+ 德语「Anmerkung」为设计的双语披露，非残留。P6「LEER UN RESULTADO」框为西语核心正文，非讲解层。德语拼写/语法逐项扫读无错误（仅「Brücke machen」一处措辞见观察项）。
- **TO-FILL：** **21 处**在 SVG / `.text.md` / print / web 四处一致（P1 7、P6 12、P4 2；第 16 轮 2 处）。29-N 官方最终结果仍未出，19 处保留正确。
- **29-N 零结果数字核查：** 全文检索 132/133/134/116/117/79,52/79.52/184/186/187 —— 命中仅为题号（Q116、Q117、Q132、Q133、Q134）与答案索引，**正文零席位/得票数字**。独立「52」token 3 处均为 Q52 相关。P6 正文「Sánchez 致电 Feijóo 祝贺胜选」与 KIT §6 一致性要求相符（PP / Feijóo 为胜者）。
- **第 2 轮问题复核（均已修好）：**
  - 问题 1（P1 BREVES 溢出）：`spill_sweep.py` 本轮 **0 SPILL**；P1 卡片目检 LA RAE 简讯「El jueves 10, nuevo director. (Página 3)」完整落在奶油框内。
  - 问题 2（D3 Trinidad 导演）：P3 正文现为「de Laura Alvea y José F. Ortuño」；旧串 `de Paz Vega` 在 SVG / `.text.md` / 双 PDF 文字层均为 0 命中。
- **fix2/fix4 同步项复核在位：** 7 处旧串 0 命中（`de Paz Vega`、`¿renueva Muñoz Machado? (Página 3)`、`COMUNIDAD A COMUNIDAD`、`renueva como director por un tercer mandato`、`Muñoz Machado necesita`、`dos tercios`、`El jueves 3 vota a su director`）；新串各 1 处（`de Laura Alvea y` / `José F. Ortuño`、`El jueves 10, nuevo director. (Página 3)`、`no se presenta a la reelección`、`segunda votación entre Inés`、`la dirección se decide entre`）；Q41 印 `41. B`；Q75 仍印 `75. jugar`，`jugando` 0 命中；C-1「del 15 al 17」在位，旧串「el 16 y el 17」0 命中。
- **Copa R2 填数复核在位：** P4 注脚「seis equipos de Primera caen: Levante, Racing, Elche, Rayo, Celta y Getafe, ante Antequera, Reus, Cartagena, Europa, Arosa y Real Ávila (fuente: RFEF)」四处各 1 处；旧 Copa 槽位 0 命中。注脚 2 行，末行底缘 1242.4pt（＜ 练习区分隔线 1281pt），卡片目检无溢出。
- **ABSTRACT.txt：** 德语单行，212 字节，在位（提及 Lucerna、西语、11 月 29 日、puente、El Gordo、欧冠、GTA VI、150 题 A2–B2）。
- **8 页逐页渲染目检（cards/*.png）：** 除问题 1（文字事实错误，版面本身无溢出）外，无溢出、无重叠、无穿字、无页脚侵入。P1：BREVES 框、TO-FILL 框、目录、QUIZ RELÁMPAGO 均干净。P2：EL PUENTE 框题已缩为「EL PUENTE」，无出框。P3：D3 在位；Teatro Real 1853 照片 + 图注正常。P4：赛程表干净，Copa 注脚 2 行在位。P5：Q75 桥接句 + 题干在位；页中大段留白为版式空白，非缺陷。P6：结果框 + 350/176/174 图表干净，时间线一致。P7：三级分栏、错题诊所、本周词、读者来信（双语披露 + VOL.8 承诺）、下周预告 VOL.8；左栏下半留白为版式空白。P8：150 条答案全部在位且清晰；最小字号 10.125 pt。
- **W49 承诺：** 读者来信为编辑部撰写的示例信（标 ejemplo、editorial），附双语披露，承诺顺延至 VOL.8；VOL.8 须兑现。

---

## 事实核实（2026-12-06 当日外部搜索核实，非凭记忆）

全部核实通过（除「未核实」一节所列）；第 2 轮已核实且本轮未变的事实，本轮对关键项做了抽查复核：

- **Copa del Rey 第 2 轮（本轮重点，逐场核实）：** 六支西甲队出局 + 对手一一对应与 Eurosport 全表逐字一致——Levante–Antequera（Antequera 2-0 Levante）、Racing–Reus（Reus 3-1 Racing）、Elche–Cartagena（Cartagena 4-3 Elche，加时）、Rayo–Europa（Europa 4-4 Rayo，点球 4-3）、Celta–Arosa（Arosa 1-0 Celta）、Getafe–Real Ávila（Real Ávila 1-0 Getafe）。Mallorca 为西乙球队，不计入六支（Rayo Majadahonda 1-1 Mallorca，点球 4-3，Majadahonda 晋级）；Espanyol 第一轮已出局（负 Sestao），不在第二轮计数内；七支两轮合计（Espanyol + 六支）与 EFE 口径一致。✓
- **RAE D4（本轮重点）：** Muñoz Machado 12 月 1 日周二宣布不寻求第三任期；12 月 3 日周四首轮秘密投票，无人获绝对多数；12 月 10 日第二轮在 Inés Fernández-Ordóñez 与 Juan Luis Cebrián 之间决出（diariodia.es、letralia.com、eldiariodemalaga.es 等多源一致）。版内「el martes 1 de diciembre… anunció que no se presenta a la reelección」「El jueves 3, la Academia votó en secreto… ningún candidato logró la mayoría absoluta」「segunda votación entre Inés Fernández-Ordóñez y Juan Luis Cebrián」逐句属实。✓
- **29-N 仍 provisional：** 内政部官方门户仍为临时计票 99.99%（11 月 30 日 03:12 数据）；正式计票 12-04–07 进行中；A Coruña 的 CERA 重计已使 PSOE 116→117（democrata.es）——数字仍在摆动，正是本版留 TO-FILL 的原因。✓
- **LaLiga 第 16 轮（10 场全复核）：** 对阵 + 日期 + 时间与官方赛程逐场一致（Elche–Sevilla 周五 21:00；Levante–Alavés 周六 14:00、Villarreal–Rayo 16:15、Málaga–Barcelona 18:30、Betis–Racing 21:00；Atlético–Valencia 周日 14:00、Deportivo–Athletic 16:15、Real Sociedad–Getafe 18:30、Real Madrid–Osasuna 21:00；Espanyol–Celta 周一 21:00）。✓（球场注除外，见问题 1。）
- **欧冠第 6 轮：** 5 支西甲球队对阵 + 时间全部一致（Villarreal–Sabah 周二 18:45、Barça–Man City 周二 21:00 诺坎普、Betis–Como 周三 18:45、Arsenal–Real Madrid 周三 21:00、PSV–Atlético 周三 21:00）。第 5 轮后积分：Real Madrid 15 分（5-0-0）唯一全胜、Barça 12 分。✓
- **Cibeles 冰场（P7「la pista abre el 13 de diciembre」，本轮新核实）：** 马德里市政府官网 diario.madrid.es：Cibeles 冰场 12 月 13 日开放，至 1 月 5/6 日，350 m²，7.50 欧元。✓
- **El Gordo：** 12 月 22 日周二 9:00，Teatro Real；总奖金 28.7 亿欧元；205 个 series；每注 20 欧元；头奖 400,000 欧元；净额 328,000 欧元；100,000 个号码 + 1,807 个奖项；全部用新球（第 2 轮已核实，本轮未变）。✓
- **DLE 第 24 版：** 10 月 30 日周五发布；99,990 条词条、约 209,000 个义项；新词含 turistificación、basuraleza、influencer（第 2 轮已核实，本轮未变）。✓
- **年度词：** Cambridge「human」11 月 18 日、Collins「mogging」11 月 3 日、Dictionary.com「maxxing」10 月 25 日；FundéuRAE 2025 年度词「arancel」2025 年 12 月 17 日公布；牛津 12 月 1 日在 4 名候选人中公布（第 2 轮已核实，本轮未变；本版只列 4 名候选人 + 12 月 1 日日期，无错误）。✓
- **GTA VI：** 2026 年 11 月 19 日发售；Cocoteo FM 由 Bad Bunny + RaiNao 主持；Rosalía「Candy」、Judeline「Besito」、Bb trickz「Malvada」（第 2 轮已核实，本轮未变）。✓
- **马德里圣诞灯饰：** 11 月 21 日周六点灯；1,400 万+ LED、250+ 点位；Sol 圣诞树约 37 米；Cibeles 冷杉约 22 米（本版写 22.2 米）；Plaza Mayor 市集 104 个摊位至 12 月 31 日（第 2 轮已核实，本轮未变）。✓
- **12 月 7 日 puente：** 恰为 9 个自治区 + Melilla 调休（Andalucía、Aragón、Asturias、Cantabria、Castilla y León、Extremadura、Madrid、Murcia、La Rioja + Melilla）；工作日清单与 BOE 日历一致（第 2 轮已核实，本轮未变）。Navarra 12 月 3 日 San Francisco Javier ✓；4 天桥 12 月 5–8 日 ✓。
- **Belénes：** Palacio Real 12 月 4 日–1 月 10 日；Comunidad de Madrid（Real Casa de Correos，Sol）11 月 26 日–1 月 6 日，500+ 人物，约 130 m²（第 2 轮已核实，本轮未变）。✓
- **电影：** 12 月 4 日——《Dune》+《Dune: Part Two》重映、Ray Gunn、Noche de paz 2、Trinidad；12 月 11 日——Jasmine & Jambo；「En nombre de otro」（Oriol Paulo）为 12 月 11 日 Netflix 上线，本版用「llegan」未宣称院线，无错误（第 2 轮已核实，本轮未变）。✓
- **新一届议会：** 12 月 23 日周三 10:00 举行国会与参议院成立会议（Real Decreto 806/2026，第 5 条），随后国王开始磋商（第 2 轮已核实，本轮未变）。✓
- **圣诞消费：** Sensormatic Solutions 报告《Navidad 2026》：西班牙家庭圣诞礼物平均支出 482.90 欧元（+4.5%），31% 消费者预计在圣诞购物中使用 AI 工具（第 2 轮已核实，本轮未变）。✓
- **AEMET 天气：** 12 月首周高压主导、天气稳定、降水稀少、气温正常或略高于常值、内陆清晨浓雾密集持久（第 2 轮已核实，本轮未变）。✓
- **选民总数：** INE 2026-10-09 公布：38,728,356 人，其中西班牙境内 35,958,711、境外 2,769,645（CERA），与版内数字逐字一致；内部算术精确（第 2 轮已核实，本轮未变）。✓
- **29-N 程序事实：** 投票日 11-29 09:00–20:00 半岛、加那利 19:00 关门；18:00 投票率 68.2%，比 2023 同期高约 15 个点；Sánchez 致电 Feijóo 祝贺；正式计票 12-04–07、reclamaciones 12-04–08、proclamación 12-08–16、新议会 12-23 成立；350 席、绝对多数 176（第 2 轮已核实，本轮未变；「仍 provisional」状态本轮重新核实，见上）。✓

### 未核实（记为未核实，非错误）

- TikTok 趋势池数据：#gta6 一周 103.8M、#huelga 96.6M、#mercadona 85.3M 观看量，「GTA 6 Car Wash」模板自 11 月 14 日起——无公开来源可查，亦无反证（第 2 轮同状）。

---

## 观察项（非问题，不列入问题清单）

- 德语措辞：「Brücke machen」——P8 答案 130「Diego macht am Montag Brücke」与 138「Am Montag machen wir in Madrid Brücke」为「hacer puente」的直译；地道德语惯用「einen Brückentag machen/nehmen」。意思透明，不误导读者，记为观察，不阻塞。
- boxtitle 1 marginal：P1 `KURZNACHRICHTEN` +0.7 px（≤1.0 px 容差，fill 轮已记）。
- P1 目录行「Pág. 7 Tres niveles, tres herramientas A2→B2」标题与徽章间距紧凑（第 2 轮已注），目检无重叠，文字完整清晰。
- P5 页中大段留白与 P7 左栏下半留白为短文章所致的版式空白，非缺陷。
- KIT 文档注记（非版缺陷）：KIT §6 仍写「文本导出 18 处」，§10 已更正为 22（第 1 轮已注；KIT 尚未更新）。本轮实测 `.text.md` TO-FILL 为 21 处（Copa 1 处已填），KIT §13 已记 21。

---

## 后续步骤

1. 核心侧修问题 1（`core-es/content34.py:155`：`Betis – Racing (en el Villamarín)` → `Betis – Racing (en La Cartuja)`）。
2. 重新 fan-out 至 11 版，各版重校（含本版重校 + 全部门禁重跑）。
3. 填数轮（TO-FILL 21 处）完成后重跑全部门禁并重校（29-N 填数须与 P6 正文胜者 PP / Feijóo 一致，KIT §6 一致性要求）。
4. VOL.8 兑现 W49 读者来信承诺。
