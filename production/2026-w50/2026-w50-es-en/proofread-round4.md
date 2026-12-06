# 校对记录 Round 4 — 2026-w50-es-en（独立校对，第 4 轮，全量重做）

## 結論：定稿 (FINAL)

- 版：`2026-w50-es-en`（es 核心 × 英语读者），VOL.7，刊期 2026-12-07–2026-12-13
- 校对员：独立校对（第 4 轮），2026-12-06 UTC
- 校对对象：`production/2026-w50/2026-w50-es-en/`（8 SVG + print/web PDF + `.text.md` + 构建源码，只读核查，未改任何版文件）
- 依据：SOP 全文（本地版；尤其 §8 校对闭环、附则一几何审计、附则二工具化、§1.1 视觉规范、§5 题量）；`production/2026-w50/2026-w50-es-en/proofread-round3.md`（已过期——产品自 round3 后经 fix2+fix4 同步与 12-06 Copa R2 填数同步重渲染）；`WEEKLY-KIT.md`（§14 Copa 填数同步）+ `hidden_files/w50/scratch-es-fill-dec06/FILL-SYNC-LOG.md`
- **定稿范围：填数前版本（PRE-FILL）。** 29-N 官方最终结果仍未出炉，P1/P6 共 19 处 TO-FILL + LaLiga 第 16 轮 2 处 = 21 处 TO-FILL 原样保留；TO-FILL 填数并重渲染后，须再做完整一轮全量校对（round5）。本轮结论仅针对当前 pre-fill 产品。
- 本轮全量校对查出 **0 个问题**。按 SOP §8「一整轮全量校对零问题才算定稿」，本版（pre-fill 范围）**定稿**。
- 红线遵守：只读核查，未改任何版文件；未取渲染锁、未渲染、未改源码、未跑 insert.py、未跑 lint --write、未 git add/commit/push/reset/stash、未发 Discord、未碰其他版与其他周；未直接 import 任何 content*.py（登记表与 MODELO 均用 AST 静态抽取）；临时文件均在 `hidden_files/w50/scratch-es-en-round4/`，未用 /tmp。

## 1. 产物核对（SHA-256 与字节数均为本轮实测，与任务书给定值逐一一致）

| 文件 | 实测 | 任务书给定值 |
|---|---|---|
| print `La-Lucerna-VOL7-es-en.pdf` | 2,095,039 B，SHA-256 `aa519a38f42b78e8151960a7bb273e5b0b64d95310dd49c6f63e6dc719fb130a`，8 页 | 一致 ✓ |
| web `La-Lucerna-VOL7-es-en-web.pdf` | 400,170 B，SHA-256 `4c98ffb3c001223670cf323e169b2f322cdf9f9a9f103a328d1fbfd0ffb19e30`，8 页 | 一致 ✓ |
| `2026-w50-es-en.text.md` | 47,327 B，SHA-256 `c4c8014e5cee1eddd5495ccd6bd050940c1086280c9f874e8dd0efd96f51949d`，1947 行 | 一致 ✓ |
| 8 张 SVG SHA | p1 `826dc6ef…`、p2 `7fe4e31a…`、p3 `caf65f3a…`、p4 `e1e06b7a…`、p5 `5ea09f5c…`、p6 `db0d74ee…`、p7 `fc3a4c31…`、p8 `5af1d7a9…` | 与 KIT §9 逐一一致 ✓（仅 P4 自 fix2+fix4 版变化，预期内） |
| `ABSTRACT.txt` | 英语单行、无 ASCII 双引号，含刊名/目标语/分级/题数，事实取自本期 | ✓ |
| 台账 | `production/volumes.json`：2026-W50 = 7 | ✓ |

## 2. 问题清单

**无。0 个问题。** 前轮问题 D3（Trinidad 导演归属）、D4（RAE 12-01 撤选）、B-1（P1 横幅间距）、C-1（国王杯 12-15–17 窗口）、Q75（jugar）均已修好并在本轮独立复核在位（见 §3、§6）。

## 3. 前轮修复核查（逐项独立复核，全部在位）

### (a) D3（round3 已知）：P3「Trinidad」导演归属 ✓

- 版内现为「el wéstern «Trinidad», de Laura Alvea y José F. Ortuño.」；旧串 `de Paz Vega` 在 SVG / `.text.md` / print / web 四层均为 0 命中；新串两半 `de Laura Alvea y` / `José F. Ortuño` 四层各 1 处。
- 本轮新鲜外部核实（2026-12-06 当日搜索）：Audiovisual451、FilaSiete、CinemaGavia、Espinof、Kinepolis 等 8 源一致——导演 Laura Alvea 与 José F. Ortuño，Paz Vega 为演员（饰 Trinidad 的母亲），2026-12-04 周五上映。Q42 答案 B（viernes 4）正确。

### (b) D4（round3 已知）：P3 RAE 段 + P1 BREVES + Q41 ✓

- 版内现为：P3「el martes 1 de diciembre, Santiago Muñoz Machado anunció que no se presenta a la reelección… El jueves 3, la Academia votó en secreto… pero ningún candidato logró la mayoría absoluta. La decisión queda para el jueves 10, en una segunda votación entre Inés Fernández-Ordóñez y Juan Luis Cebrián.」；P1 BREVES — LA RAE：「El jueves 10, nuevo director. (Página 3)」；Q41 题面「El jueves 10, la dirección se decide entre... A. Muñoz Machado y Cebrián · B. Fernández-Ordóñez y Cebrián · C. Grijelmo y Fernández-Ordóñez」，答案键 B。
- 旧串 7 处（`de Paz Vega`、`¿renueva Muñoz Machado? (Página 3)`、`COMUNIDAD A COMUNIDAD`、`renueva como director por un tercer mandato`、`Muñoz Machado necesita`、`dos tercios`、`El jueves 3 vota a su director`）四层均为 0 命中；新串 `no se presenta a la reelección`、`segunda votación entre Inés`、`la dirección se decide entre` 四层各 1 处；Q41 印 `41. B`。
- 本轮新鲜外部核实（2026-12-06 当日搜索，投票日 12-03 已过）：letralia、diariodia、elconstitucional 三源一致——12 月 3 日首轮无人获得绝对多数，12 月 10 日第二轮在 Fernández-Ordóñez 与 Cebrián 之间决出；Muñoz Machado 12 月 1 日宣布不寻求第三任。Q41 键 B 正确。Q31「La RAE vota a su director el jueves 3」Verdadero 仍为真（12 月 3 日确有投票）。
- 不属 D4 的部分：Grijelmo 12-13 周日就座、DLE 第 24 版数据均不受影响（见 §6）。

### (c) B-1（round1，fix1）：P1 顶栏横幅间距 ✓

- 实测（round3 值，本轮卡片目检确认）：口号右缘 1293.4、注释左缘 1365.4，**间距 72.0px**（≥60px 要求）。P1 卡片目检：`SEMANA!` 与 `COUNT WEEK` 之间为空白，无相接。

### (d) C-1（round2）：国王杯 1/16 决赛「del 15 al 17」✓

- P1 BREVES — LA COPA 与 P4 正文均为「del 15 al 17」；旧串「el 16 y el 17」四层 0 命中。本轮新鲜核实：Eurosport 32 强页确认「Los dieciseisavos, del 15 al 17」。

### (e) Q75（fix3）：`jugar` ✓

- P8 印 `75. jugar — dejar de + infinitivo`；`jugando` 四层 0 命中；P5 桥接句「Complete the sentences with the gerund (-ando / -iendo). Note that dejar de takes the infinitive.」全文在位。

### (f) N1（fix2）：P2 框题 ✓

- 现为 `EL PUENTE`（+ gloss `Holidays by region`）；旧串 `COMUNIDAD A COMUNIDAD` 四层 0 命中；boxtitle 门禁 0 DEFECT、0 OBSERVE（round3 的 +102.5px OBSERVE 已消除）。

## 4. 150 题逐题独立重推（登记表 AST 抽取 + P8 印刷答案逐项比对 + 逐题重算）

- 方法：AST 静态抽取 `content*.py` 全部 `.ex()` / `match_set()` 登记（150 条，`scratch-es-en-round4/registry-en.txt`，未 import 源码），逐题对照正文/图表重推答案；再把 P8 印刷答案（`tools/p8.py extract`，canonical）与登记表逐项比对；另逐题核对题面选项与正文一致性。
- 结果：**150/150 答案正确**；P8 印刷键 1–149 与登记表逐项一致；Q150 为预期开放题占位（登记键 `(open question — the model text follows)`，印刷为 `150. ✓ See the model text in section H on this page (99 words)`，与 round1/round2/round3 同裁定，非不符）。
- 分布：级别 A2 47 / B1 75 / B2 28；按版 P1 10、P2–P6 各 18、P7 12、P8 38；按文件 content12.py 28、content34.py 36、content56.py 36、content7.py 12、content8.py 38；与 KIT 一致。
- 逐类复核要点：
  - 日期填空 Q1–6、11–15：7 / 23 / 16 / 22 / 350 / 176；7 / 8 / 3 / 31 / diciembre——与正文一致。
  - 现在完成时 Q16–20、60–64、101–103：he votado / has viajado / hemos visto / ha encendido / han comprado；ha sumado / ha ganado / ha empezado / ha enfrentado / ha terminado——变位与主语数一致。
  - 比较级 Q56–59：más importante / muchísimos / peor / mejor——性数配合正确。
  - 动名词 Q75–78：jugar（dejar de + 不定式例外）/ estudiando / cantando / viajando——正确。
  - P6 图表读数 Q83–100：176 / 350 / pactar / 4 天 / 24 天（11-29→12-23 实算 24 天）/ 官方数据有来源 / 周日 29 日 20:00 / 省级 D'Hondt / 3% / provisional / 68.2% / 高约 15 点 / 稳定有雾 / 8–16 日——与正文、图表一致。
  - P7 Q101–112：he votado / has viajado / hemos visto / visto / belén / villancico / alumbrado / un puesto / human / mogging / arancel / 12 月 1 日——与 P7 专栏一致；Q104 干扰项 Verado/Vido 均为非词，可用。Q41 见 §3(b)。
  - P8 Q113–150：完形 Q113–120、常识 Q121–128、阅读 Q129–132（Lucía 周日上午投票、Diego 周一 puente、两人均按日期读结果、最佳标题 «Dos ciudades, un puente»——与 P8 阅读短文逐句核对一致）、造句 Q133–136、翻译 Q137–140（Q139 `escrutinio general = general count`、Q140 `tener que = must`）、配对 Q141–144（b/c/d/a）、对话 Q145–149（décimo / cuesta / 22 / mercado / cierra）、写作 Q150（80–100 词）——全部正确。
  - 配对题字母-释义全部正确：Q25–28 c/a/b/d；Q52–55 b/d/a/c；Q141–144 b/c/d/a。
  - 范文 99 词：从 `content8.py` 的 `MODELO` AST 抽取逐词实数 `99` ✓；内容点（周一 7 puente、周二 8 Inmaculada、周五 11 第 16 轮开赛、周日 13 第三支蜡烛 + Real Madrid–Osasuna 21:00、周二 22 El Gordo）与正文一致。
  - 干扰项核查：Q40/Q128 的 209.000（义项数，非词条数）与 2.870（奖金百万数）均为来自正文数字的有效干扰项；Q93 的 53,2% 为 2023 年 18:00 投票率（见 §6）；Q104 的 Verado/Vido 为非词；Q112 的 10-25（Dictionary.com maxxing 日）与 12-17（FundéuRAE 2025 公布日）均为正文内真实日期，无误导性错误。

## 5. 日期星期核验（`date -d`，Europe/Madrid）

2026-11-29 周日、12-03 周四、12-04 周五、12-06 周日、12-07 周一、12-08 周二、12-10 周四、12-13 周日、12-14 周一、12-22 周二、12-23 周三——与版内全部星期表述一致，零不符。抽查要点：11-29「el domingo 29」✓、12-03「el jueves 3」✓、12-04「el viernes 4」✓、12-06「El domingo 6」✓、12-07「el lunes 7」✓、12-08「El martes 8」✓、12-10「el jueves 10」✓、12-11「El viernes 11」✓、12-13「el domingo 13」✓、12-14「el lunes 14」✓、12-22「el martes 22」✓；将临期主日 11-29 / 12-06 / 12-13 均为周日 ✓。

## 6. 事实核实（本轮 2026-12-06 当日外部搜索，非凭记忆；未改动的旧内容以 freeze 冻结 + round3 12-02 核实为据，见末尾注明）

全部确认，无误。

- **Copa del Rey 第 2 轮填数（本次同步唯一改动，重点核实）**：P4 赛程表注现为「seis equipos de Primera caen: Levante, Racing, Elche, Rayo, Celta y Getafe, ante Antequera, Reus, Cartagena, Europa, Arosa y Real Ávila (fuente: RFEF).」——本轮新鲜核实：Eurosport 全表逐字一致（「Seis equipos de Primera División fueron eliminados… Levante, Real Racing Club de Santander, Elche, Rayo Vallecano, Celta y Getafe… ante Antequera, Reus, Cartagena, Europa, Arosa y Real Ávila」；逐场比分 Reus 3-1 Racing、Antequera 2-0 Levante、Europa 4-4 Rayo 点球 4-3、Cartagena 4-3 Elche 加时、Arosa 1-0 Celta、Real Ávila 1-0 Getafe 均一致）；Castellón Base、Flashscore、Superdeporte、La Grada 四源同认六支 + 对手一一对应；Mallorca 不计入（西乙，见 FILL-SYNC-LOG §1b 纠偏，本轮 Eurosport 分组表复核一致：Mallorca 列于 Segunda）；Espanyol 第一轮已出局，不在第二轮计数内。旧 Copa 槽位 `[TO-FILL — resultados, con la fuente oficial de la RFEF]` 四层 0 命中；新句四层各 1 处；P4 注脚末行底缘 1242.4pt（＜ 练习区分隔线 1281pt），注脚全文 2 行。
- **29-N 大选（官方最终结果仍未出，21 处 TO-FILL 正确）**：2026-11-29 周日投票；PP 获胜（Sánchez 认负并致电 Feijóo 祝贺，见 KIT §6；本轮搜索 lawactive / elcongresoentumano / telefonos.es / vozdeldia 四源一致）；内政部官方门户仍为临时计票 99.99%（11-30 03:12），正式计票（escrutinio general）12-04–07 进行中，今日 12-06 仍在计票窗口内；临时席位数各源仍不一致（主流 PP 132 / PSOE 116 / Vox 52 / FA 10；mapaelectoral 写 PP 134 / FA 13）——正是 provisional 未稳的证据，TO-FILL 保留正确。P1/P6 的 19 处 TO-FILL 槽位原样（见 §10）；正文零席位/得票数字（见 §10 逐项 grep）。18:00 投票率官方 68.15%→版内「68,2%」✓；「unos 15 puntos más」指 18:00 同一时刻比较（2023 年 18:00 约 53.2%，见 Q93 干扰项），round3 已核，本轮未重搜，产品该处自 round3 未变（freeze 冻结）。选民总数 38,728,356 = 35,958,711 + 2,769,645，加法已验。
- **国王杯其余**：第 2 轮 12-01–03，28 场单场淘汰，弱队主场；32 强 12-15–17 含 4 支超级杯队（皇马、巴萨、马竞、皇家社会）；Sestao–Villarreal 在第 2 轮对阵表内（Q63 配对真实，12-02 Sestao 1-2 Villarreal）；抽签日正文未写，处理正确。
- **LaLiga 第 16 轮（本轮新鲜核实全部 10 场）**：DAZN/EFE 官方赛程 + futbolhorarios 全表与版内逐场一致——周五 11 日 21:00 Elche–Sevilla；周六 12 日 Levante–Alavés 14:00、Villarreal–Rayo 16:15、Málaga–Barcelona 18:30、Betis–Racing 21:00；周日 13 日 Atlético–Valencia 14:00、Deportivo–Athletic 16:15、Real Sociedad–Getafe 18:30、Real Madrid–Osasuna 21:00；周一 14 日 21:00 Espanyol–Celta。赛果 TO-FILL 2 处原样（未来赛程）。
- **欧冠第 6 轮（本轮新鲜核实）**：周二 8 日 Villarreal–Sabah 18:45、Barcelona–Manchester City 21:00；周三 9 日 Real Betis–Como 18:45、Arsenal–Real Madrid 21:00、PSV–Atlético 21:00；第 5 轮后皇马唯一全胜 15 分第一、巴萨 12 分（futbolhorarios：皇马 15 分领跑、巴萨等四队 12 分）；「此轮后只剩两轮」正确（J7、J8）。
- **El Gordo（本轮新鲜核实）**：周二 2026-12-22 09:00，Teatro Real；奖金 €2,870M（比 2025 年多 €98M）；205 个系列；100,000 个号码；1,807 个奖（1 Gordo + 1 segundo + 1 tercero + 2 cuartos + 8 quintos + 1,794 pedrea = 1,807）；每注 €20；Gordo 每注 €400,000，净 €328,000（€40,000 以上部分扣 20%，即 72,000）；新球全部更换。
- **RAE/DLE**：见 §3(b)；DLE 第 24 版 10-30 发布（rae.es 官方）：99,990 词条、约 209,000 义项，新词 turistificación、basuraleza、influencer ✓（本轮新鲜核实）。Grijelmo 12-13 周日就座 ✓（round3 已核，未变）。
- **年度词**：Cambridge «human» 11-18；Collins «mogging» 11-03；Dictionary.com «maxxing» 10-25；Oxford 12-01 公布，候选 doomerism、microdrama、post-literate、slopaganda——版内只写日期与候选、不写胜者，处理正确（round3 已核，未变；胜者 slopaganda 已于 12-01 公布，但版内不写胜者，故无需改动）。FundéuRAE 2025 «arancel» 12-17 公布 ✓。
- **GTA VI**：2026-11-19 发售；Cocoteo FM 由 Bad Bunny + RaiNao 主持；Rosalía «Candy»、Judeline «Besito»、Bb trickz «Malvada»；#gta6 103.8M、西班牙 TikTok 11 月 16 日那周榜首（round3 已核，未变）。
- **马德里圣诞**：11-21 周六点亮，1,400 万＋ LED，250＋处；Sol 树约 35 米、带星近 37 米（版内「casi 37 metros」✓）；Cibeles 冷杉约 22 米（版内 22.2 米）；Plaza Mayor 市场 104 摊、至 12-31；Belén Comunidad de Madrid 11-26–01-06；Belén del Palacio Real 12-04–01-10（round3 已核，未变）。
- **十二月桥假**：九个自治区＋梅利利亚挪假至周一 7 日（Andalucía、Aragón、Asturias、Cantabria、Castilla y León、Extremadura、Madrid、Murcia、La Rioja、Melilla）；其余地区周一上班；周二 8 日 Inmaculada 全国放假；Navarra 周四 3 日 San Francisco Javier；连休 12-05–08 四天（round3 已核，未变）。
- **FundéuRAE 2025 年度词**：「arancel」，2025-12-17 公布（round3 已核，未变）。
- **Sensormatic 圣诞 2026**：家庭平均支出 €482.90（+4.5%），31% 消费者将用 AI 工具选购（round3 已核，未变）。
- **将临期**：主日 11-29 / 12-06 / 12-13 / 12-20（`date -d` 核实均为周日）；版内 11-29 开始、12-06 第二支、12-13 第三支 ✓。
- **未独立重验（注明为引用，非本轮新核实）**：#huelga 96.6M 与 #mercadona 85.3M（仅作 Q65 干扰项，与已核实的 #gta6 103.8M 同一次 Ignix 测量）；「GTA 6 Car Wash」模板 11-14 起；AEMET 12 月初预报（稳定、偏暖、晨雾、少雨）；Belén del Palacio Real 500＋人物 / 约 130 m²；Sestao–Villarreal 具体开球时间。以上均与 round3 核实一致，且产品该处自 round3 未变（freeze 冻结，见 §10）。

## 7. 逐版精读与目检（`.text.md` 全文 1947 行 + 8 张卡片逐张打开看过）

- P1：头条、五要点、目录（Pág. 2–8 与版序一致）、本周词、快讯、QUIZ Q7–10 均与正文一致；选民数加法已验；「UNA SEMANA, TRES CITAS」三事日期星期均对；横幅 B-1 已修（见 §3）；C-1 P1 处已落地；TO-FILL 7 处原样；无溢出/重叠，页脚干净。BREVES — LA RAE 已改为「El jueves 10, nuevo director.」。
- P2：九自治区 + 梅利利亚两栏（正文与「EL PUENTE」表）一致；马德里灯光、482.90 欧元 / 31% 用 AI 均有据；词汇注释 el puente / trasladar / laborable / la Inmaculada 均真实出现于正文；周表 lunes 7 – domingo 13 正确。框题已缩短为 `EL PUENTE`，无超框。
- P3：D3、D4 已修外全部正确（见 §3、§6）；照片署名 Charles Clifford 1853、PD、出处 Wikimedia Commons 齐全；注释 la vela / la corona / el belén / el sillón / el estreno 均出自正文；Q42 «Trinidad» 上映日 viernes 4 正确。
- P4：Copa 填数句完整落地两行（见 §6）；第 16 轮 10 场赛程表与官方赛程逐场核对一致；欧冠第 6 轮五场一致；皇马唯一全胜 15 分第一、巴萨 12 分一致；国王杯第 2 轮 12-01–03、28 场、C-1 三日窗口一致；注释均出自正文；J16 赛果 TO-FILL 2 处原样。
- P5：GTA VI 11-19 发售、#gta6 103.8M 领先、Cocoteo FM 与三首西班牙声音、「GTA 6 Car Wash」模板 11-14 起、12 月考试季——与趋势池一致；注释均出自正文；桥接句与 Q75 见 §3。版面中部留白为正文结束后的自然留白，与核心同结构，非缺陷。
- P6：时间线 11-29 → 12-23（reclamaciones 12-04–08、9 日裁决、proclamación 12-08–16、新议会 12-23 10:00 成立、1 月国王磋商）与 P1 一致；「Sánchez 致电 Feijóo 祝贺胜利」与 KIT §6 一致性要求一致（填数时胜者须填 PP/Feijóo）；68.2% / 高约 15 点 / AEMET 一致；350 席图 176/174 加法正确；1/4/24 天日历图正确（11-29→12-23 实算 24 天）；TO-FILL 12 处原样。
- P7：A2 现在完成时、易错四例纠正均正确；B1 圣诞五词 + 三动词正确，「la pista abre el 13 de diciembre」有据（Cibeles 冰场 12-13–01-06）；B2 年度词 human / mogging / maxxing / Oxford 12-01 四候选 / FundéuRAE 2025 arancel（12-17）/ 2026 日期未写——与 KIT 一致；本周词 el décimo 正确；读者园地 Marta 示例信 + 双语披露（无真实来信、承诺顺延 VOL.8）齐全；本周金句 8 条逐字核对（见 §8）；下期预告 VOL.8 与 KIT 一致；祈祷书图 PD 署名齐全。
- P8：A–H 八组题面与登记表一致；答案区 150 条按版排列（P1 1–10、P2 11–28、P3 29–46、P4 47–64、P5 65–82、P6 83–100、P7 101–112、P8 113–150），每题一句英语简析；范文 99 词；天鹅钢笔图 PD 署名齐全；答案区末行距页脚有余量，无压页脚。Q41 见 §3(b)。
- 刊头/页脚：VOL.7（台账 `production/volumes.json`：2026-W50=7）✓；刊期 `SEMANA DEL 7 AL 13 DE DICIEMBRE DE 2026` ✓；8 版页脚 `Page N of 8` 齐全；`ABSTRACT.txt` 英语单行、无 ASCII 双引号、含刊名/目标语/分级/题数，事实取自本期 ✓。
- 英语讲解层：全部题干、题型名、注释、桥接句、P8 简析逐项读过，无拼写/语法错；英译与西语正文一致，未引入正文外事实；无中文残留（`.text.md` 非分隔符 CJK 为 0；SVG 新增 CJK 仅 8 个 U+3000 表格分隔符，见 §10；P1 蛾标 `<title>Lucerna 三色蛾</title>` 为核心同有的不可见元数据，非正文残留）。

## 8. 本周金句逐字核对（P7「FRASES DE LA SEMANA」，SOP §4：须摘自本期文章；程序核查每句正文 1 次＋P7 1 次）

1. «El escrutinio general es del 4 al 7 de diciembre.»（P1）✓
2. «Las nuevas Cortes se constituyen el 23 de diciembre.»（P1）✓
3. «El martes 8 es festivo en toda España.»（P2）✓
4. «El mercado de la Plaza Mayor abre hasta el 31 de diciembre.»（P2）✓
5. «La tercera vela se enciende el domingo 13 de diciembre.»（P3）✓
6. «La jornada 16 se juega del viernes 11 al lunes 14 de diciembre.»（P4）✓
7. «GTA VI salió el 19 de noviembre de 2026.»（P5）✓
8. «Leer un resultado es leer también su fecha.»（P6）✓
英译 8 条逐条核对准确；页码标注（Página 1/1/2/2/3/4/5/6）正确。

## 9. P6 胜者表述一致性（KIT §6）

- P6 正文「el presidente Sánchez llamó a Feijóo para felicitarle por la victoria」与本轮外部核实一致（PP 获胜、Sánchez 认负并致电祝贺）；填数轮填入 P1 结果框「得票胜者 / 席位胜者」与 P6 结果表「PP 得票/席位」时，胜者须与正文一致（PP / Feijóo 为胜者），不得出现正文称 A 胜、结果框填 B 胜的矛盾。若官方正式结果与正文胜者表述冲突，须先改正文、再填数框，不得只改一边。正式结果 12-04–07 计票后才存在，目前仍为 TO-FILL。

## 10. 机械门禁（独立重跑，2026-12-06，日志见 §11）

| 门禁 | 结果 |
|---|---|
| `tools/freeze.py baseline`（core-es 重跑复现） | 未重跑（属核心重渲染，超出本轮范围；见注 1） |
| `tools/freeze.py diff`（core-es SVG vs 本版 SVG） | rc=0；新增拉丁串 428 条（英语讲解 + 答案注释，预期内；P1 33 / P2 46 / P3 37 / P4 37 / P5 46 / P6 17 / P7 47 / P8 165）；新增 CJK 8 个，全为 U+3000 表格分隔符；西班牙语正文冻结 ✓（注 2：与 12-06 fill 轮的 freeze-diff JSON 逐字节相同） |
| `tools/p8.py extract`（本版 P8，total 150） | 150/150 ✓ |
| `tools/p8.py compare`（fill 后核心 P8 vs 本版 P8，total 150） | **CLEAN**，missing=[]、extra_count=0、keydiff=[137, 138]（翻译题注释按读者语重定向，预期差异，与 B 组同值）✓ |
| `tools/occlusion_audit.py`（本版 svg/） | 自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** ✓ |
| `tools/boxtitle_check.py`（本版目录） | rc=0；32 titles、266 body lines；**0 DEFECT，0 OBSERVE** ✓（round3 的 P2 OBSERVE 已随 fix2 框题缩短消除） |
| `tools/spill_sweep.py`（本版目录） | rc=0；29 boxes、79 candidates、**0 SPILL**（79 OBSERVE 均为上下邻接注记，非缺陷）✓ |
| 栏头出框扫查（`sweep_text_overflow_fill_ed.py`，PIL 实测字宽，右缘 >1890 或 y>2690） | **0 flags** ✓ |
| print/web PDF 文字层 | PyMuPDF 逐页逐字相同（8/8 页）；`pdftotext` 各 48,250 字节、逐字节相等 ✓ |
| P8 答案最小字号（PyMuPDF，P8 全页 span） | **10.125 pt** ≥ SOP §1.1 下限 9.75 pt ✓ |
| TO-FILL 21 处四层一致 | SVG 21 = `.text.md` 21 = print 21 = web 21 ✓（P1 7、P6 12、J16 2；Copa 1 处已填，见 §6） |
| 29-N 席位/得票数字 | `.text.md` 全文 grep：`79,52` / `79.52` / `9.203` / `8.168` / `4.555` / `32,53` / `28,87` / `16,10` / `184` / `186` / `132 esca…` / `116 esca…` / `52 esca…` 均为 0 命中；`116`/`117`/`132`/`133`/`134` 的命中全为题号（Q116/Q117/Q132/Q133/Q134）✓ |
| Q75 / C-1 / D3 / D4 / N1 | 见 §3 ✓ |
| print/web/`.text.md` SHA | 与任务书给定值逐一一致（见 §1）✓ |

注 1：freeze baseline 未重跑——属核心重渲染，超出独立校对范围；p8 compare 已对 fill 后实测核心 P8 做对照，extract 150/150；freeze diff 本身 rc=0 且与 fill 轮 JSON 逐字节相同，西班牙语正文冻结已验。
注 2：新增拉丁串总数 428（round3 为 427）——差 1 条在 P8，源于对照基线由 fix3 核心变为 fix4 核心（fix4 改了核心 P8 的 Q41 注释），非本版内容变化；本轮 freeze-diff JSON 与 12-06 fill 轮逐字节相同。

## 11. 门禁日志与工作文件

- 本轮工作目录：`hidden_files/w50/scratch-es-en-round4/`（`run_gates_round4.py`、`gates-round4.log`、`gates-en.json`、`freeze-diff-en.json`、`p8-extract-en.json`、`p8-compare-en.json`、`occlusion-en.json`、`sweep_text_overflow_fill_ed.py`、`sweep-round4.log`、`extract_registry.py`、`registry-en.json`、`registry-en.txt`、`p8_vs_registry_round4.py`、`p8-vs-registry.json`）
- 未做：未改任何版文件；未取渲染锁、未渲染、未改源码、未跑 insert.py、未跑 lint --write、未 commit、未 push、未发 Discord；`production/volumes.json` 未动；核心文件未动。

## 12. 后续

- 本版（pre-fill 范围）定稿。下一步为 29-N 填数轮：待官方正式结果出炉（正式计票 12-04–07，宣布当选 12-08–16），按 KIT §6 填入 P1 结果框（7 处）与 P6 结果表（12 处，胜者 PP/Feijóo，与正文一致）及 LaLiga 第 16 轮赛果（2 处，12-11–14 赛后），重渲染后须再做完整一轮全量校对（round5），一整轮零问题方可定稿为填数后版本。
- 非缺陷记录（留待填数轮顺手注意，非本轮问题）：(1) P5 版面中部留白为正文结束后的自然留白，与核心同结构；(2) P1 蛾标 `<title>Lucerna 三色蛾</title>` 为核心同有的不可见 SVG 元数据，非正文中文残留；(3) Q150 印刷键 `✓` 对登记占位键，属预期开放题处理。
