結論：定稿 (FINAL)

# 校对记录 Round 5 — 2026-w50-es-en（独立校对，第 5 轮，全量重做）

- 版：`2026-w50-es-en`（es 核心 × 英语读者），VOL.7，刊期 2026-12-07–2026-12-13
- 校对员：独立校对（第 5 轮），2026-12-06 UTC；与 Villamarín 修复 agent 不同人
- 校对对象：`production/2026-w50/2026-w50-es-en/`（8 SVG + print/web PDF + `.text.md` + 构建源码，只读核查，未改任何版文件）
- 依据：SOP 全文（本地版；尤其 §8 校对闭环、附则一几何审计、附则二工具化、§1.1 视觉规范、§5 题量）；`production/2026-w50/2026-w50-es-en/proofread-round4.md`（针对修前产品，已过期）；`WEEKLY-KIT.md`（§15 Villamarín→La Cartuja 同步）+ `hidden_files/w50/scratch-es-villamarin-fix/VILLAMARIN-FIX-LOG.md`
- **定稿范围：填数前版本（PRE-FILL）。** 29-N 官方最终结果仍未出炉，P1/P6 共 19 处 TO-FILL + LaLiga 第 16 轮 2 处 = 21 处 TO-FILL 原样保留；TO-FILL 填数并重渲染后，须再做完整一轮全量校对（round6）。本轮结论仅针对当前 pre-fill 产品。
- 本轮全量校对查出 **0 个问题**。按 SOP §8「一整轮全量校对零问题才算定稿」，本版（pre-fill 范围）**定稿**。
- 红线遵守：只读核查，未改任何版文件；未取渲染锁、未渲染、未改源码、未跑 insert.py、未跑 lint --write、未 git add/commit/push/reset/stash、未发 Discord、未碰其他版与其他周；未直接 import 任何 content*.py（登记表与 MODELO 均用 AST 静态抽取）；临时文件均在 `hidden_files/w50/scratch-es-en-round5/`，未用 /tmp。

## 1. 产物核对（SHA-256 与字节数均为本轮实测，与任务书给定值逐一一致）

| 文件 | 实测 | 任务书给定值 |
|---|---|---|
| print `La-Lucerna-VOL7-es-en.pdf` | 2,095,035 B，SHA-256 `3a58f90f574f84af8b9acfd5c0605d076ae8f025074cc53419298652ccf98072`，8 页 | 一致 ✓ |
| web `La-Lucerna-VOL7-es-en-web.pdf` | 400,155 B，SHA-256 `5c9d351eeaa704662bf0b148c6e6ba786b1766ad999a06b94d1e42249ecbe3c5`，8 页 | 一致 ✓ |
| `2026-w50-es-en.text.md` | 47,323 B，SHA-256 `bf85234c7b28f2dc9462a0247082eff7f0b85e83bf6f07e7ac6a422a5e5b72bc`，1947 行 | 一致 ✓ |
| 8 张 SVG SHA | p1 `826dc6ef…`、p2 `7fe4e31a…`、p3 `caf65f3a…`、p4 `e3275c69…`、p5 `5ea09f5c…`、p6 `db0d74ee…`、p7 `fc3a4c31…`、p8 `5af1d7a9…` | 与 KIT §9 逐一一致 ✓（仅 P4 自 round4 版变化，预期内——Villamarín 修复） |
| `ABSTRACT.txt` | 英语单行（183 B）、无 ASCII 双引号，含刊名/目标语/分级/题数，事实取自本期 | ✓ |
| 台账 | `production/volumes.json`：2026-W50 = 7 | ✓ |

## 2. 问题清单

**无。0 个问题。** Villamarín 修复已独立核实落地（见 §3）；前轮修复 D3/D4/B-1/C-1/Q75/N1 与 Copa R2 填数均复核在位（见 §4）。

## 3. Villamarín→La Cartuja 修复独立核实（本轮重点，不同于修复 agent 的独立验证）

### (a) 新鲜外部核实（2026-12-06 当日搜索，非抄 KIT/round4）

- 贝蒂斯 2026-27 主场确为 Estadio de La Cartuja：laligaexpert 2026/27 西甲球场表「Real Betis — La Cartuja — 70,000」；「La Cartuja … will continue to act as Real Betis' home ground during the 2026/27 season」；「Benito Villamarín … scheduled to reopen … for the 2027/28 season」。
- 本场逐场核实：Sportradar「Real Betis vs Racing Santander — LaLiga 26/27 — Matchday 16 on Saturday, 12 December 2026 … At Estadio de La Cartuja in Seville」；OneFootball「When: 2026-12-12T20:00:00Z · Where: Estadio La Cartuja de Sevilla」；Estadio Deportivo（12-02）「el próximo sábado 12 de diciembre a las 21:00 horas en el Estadio de La Cartuja」；entradaspara「Saturday, 12 December 2026 at 21:00 · Estadio de La Cartuja」。
- Villamarín 关闭：soccerallover「Estadio Benito Villamarín is currently closed … temporarily playing home matches at Estadio de La Cartuja through the 2026–2027 season … Work began in summer 2025」；touchlinelive「Estadio Benito Villamarín remains a closed construction site … 2028/29 return」——回归年份各源说法不一（2027-28 / 2028-29 / 2029），但本版只写「(en La Cartuja)」，不写回归年份，故无影响。

### (b) 四层计数（content*.py / SVG / `.text.md` / print 与 web 文字层）

| 串 | content34.py | SVG | `.text.md` | print | web |
|---|---|---|---|---|---|
| `Villamar`（任何形式） | 0 | 0 | 0 | 0 | 0 |
| `Betis – Racing (en La Cartuja)` | 1（:155） | 1 | 1（:742） | 1 | 1 |

- 核心 `core-es/content34.py:155` 亦为 `Betis – Racing (en La Cartuja)`，与本版一致。
- P4 卡片目检：赛程表第 5 行「SÁB 12 · 21:00　Betis – Racing (en La Cartuja)」渲染正常，无溢出；其余球场注（La Cerámica、Riazor、Anoeta、Bernabéu）未动。

## 4. 前轮修复与填数复核（逐项独立复核，全部在位）

- **D3**（Trinidad 导演）：版内「de Laura Alvea y José F. Ortuño」；旧串 `de Paz Vega` 四层 0 命中；新串两半四层各 1 处。Q42 答案 B（viernes 4）正确。
- **D4**（RAE）：P3「el martes 1 de diciembre, Santiago Muñoz Machado anunció que no se presenta a la reelección… El jueves 3, la Academia votó en secreto… pero ningún candidato logró la mayoría absoluta. La decisión queda para el jueves 10, en una segunda votación entre Inés Fernández-Ordóñez y Juan Luis Cebrián.」；P1 BREVES — LA RAE：「El jueves 10, nuevo director. (Página 3)」；Q41 键 B。本轮新鲜核实（diariodia / letralia / elconstitucional，12-03 投票后）：12 月 3 日首轮无人获绝对多数，12 月 10 日第二轮在 Fernández-Ordóñez 与 Cebrián 之间决出；Muñoz Machado 12 月 1 日宣布不寻求第三任。Q31「La RAE vota a su director el jueves 3」Verdadero 仍为真。
- **B-1**（P1 横幅间距）：卡片目检确认 `SEMANA!` 与 `COUNT WEEK` 之间为空白，无相接（实测间距 72.0px，见 round4/KIT §11，本轮目检确认）。
- **C-1**（国王杯 1/16「del 15 al 17」）：P1 BREVES — LA COPA 与 P4 正文均为「del 15 al 17」；旧串「el 16 y el 17」四层 0 命中。
- **Q75**（jugar）：P8 印 `75. jugar — dejar de + infinitivo`；`jugando` 四层 0 命中；P5 桥接句全文在位。
- **N1**（P2 框题）：现为 `EL PUENTE`（+ gloss `Holidays by region`）；旧串 `COMUNIDAD A COMUNIDAD` 四层 0 命中；boxtitle 门禁 0 DEFECT、0 OBSERVE。
- **Copa R2 填数**：P4 赛程表注「seis equipos de Primera caen: Levante, Racing, Elche, Rayo, Celta y Getafe, ante Antequera, Reus, Cartagena, Europa, Arosa y Real Ávila (fuente: RFEF).」四层各 1 处；旧 Copa 槽位四层 0 命中；P4 注脚末行底缘 1242.4pt（＜ 练习区分隔线 1281pt）。填数内容自 round4 未变，round4 当日已逐场核实（Eurosport 全表 + 四源），本轮复核句子在位且与 round4 结论一致。
- **fix2/fix4 旧串 7 处**（`de Paz Vega`、`¿renueva Muñoz Machado? (Página 3)`、`COMUNIDAD A COMUNIDAD`、`renueva como director por un tercer mandato`、`Muñoz Machado necesita`、`dos tercios`、`El jueves 3 vota a su director`）：四层均为 0 命中；新串 6 处（`de Laura Alvea y`、`José F. Ortuño`、`El jueves 10, nuevo director. (Página 3)`、`no se presenta a la reelección`、`segunda votación entre Inés`、`la dirección se decide entre`）四层各 1 处。

## 5. 150 题逐题独立重推（登记表 AST 抽取 + P8 印刷答案逐项比对 + 逐题重算）

- 方法：本轮自写 `extract_registry_round5.py`，AST 静态抽取 `content*.py` 全部 `.ex()` / `match_set()` 登记并按 run.py 文件顺序模拟编号（150 条，`scratch-es-en-round5/registry-en.txt`，未 import 源码），逐题对照正文/图表重推答案；再把 P8 印刷答案（`tools/p8.py extract`）与登记表逐项比对。
- 结果：**150/150 答案正确**；登记表与 P8 印刷键逐项一致，仅 Q150 为预期开放题占位（登记键 `(open question — the model text follows)`，印刷为 `150. ✓ See the model text in section H on this page (99 words)`，与 round1–round4 同裁定，非不符）。
- 分布：级别 A2 47 / B1 75 / B2 28；按版 P1 10、P2–P6 各 18、P7 12、P8 38；与 KIT 一致。
- 逐类复核要点（本轮逐题重推，非抄 round4）：
  - 日期填空 Q1–6、11–15：7 / 23 / 16 / 22 / 350 / 176；7 / 8 / 3 / 31 / diciembre——与正文一致。
  - 现在完成时 Q16–20、60–64、101–103：he votado / has viajado / hemos visto / ha encendido / han comprado；ha sumado / ha ganado / ha empezado / ha enfrentado / ha terminado——变位与主语数一致。
  - 比较级 Q56–59：más importante / muchísimos / peor / mejor——性数配合正确。
  - 动名词 Q75–78：jugar（dejar de + 不定式例外）/ estudiando / cantando / viajando——正确。
  - P6 图表读数 Q83–100：176 / 350 / pactar / 4 天 / 24 天（11-29→12-23 实算 24 天）/ 官方数据有来源 / 周日 29 日 20:00 / 省级 D'Hondt / 3% / provisional / 68.2% / 高约 15 点 / 稳定有雾 / 8–16 日——与正文、图表一致。
  - P7 Q101–112：he votado / has viajado / hemos visto / visto / belén / villancico / alumbrado / un puesto / human / mogging / arancel / 12 月 1 日——与 P7 专栏一致；Q104 干扰项 Verado/Vido 均为非词，可用。Q41 见 §4。
  - P8 Q113–150：完形 Q113–120、常识 Q121–128、阅读 Q129–132（Lucía 周日上午投票、Diego 周一 puente、两人均按日期读结果、最佳标题 «Dos ciudades, un puente»——与 P8 阅读短文逐句核对一致）、造句 Q133–136、翻译 Q137–140（Q139 `escrutinio general = general count`、Q140 `tener que = must`）、配对 Q141–144（b/c/d/a）、对话 Q145–149（décimo / cuesta / 22 / mercado / cierra）、写作 Q150（80–100 词）——全部正确。
  - 配对题字母-释义全部正确：Q25–28 c/a/b/d；Q52–55 b/d/a/c；Q141–144 b/c/d/a。
  - 范文 99 词：从 `content8.py` 的 `MODELO` AST 抽取逐词实数 `99` ✓；内容点（周一 7 puente、周二 8 Inmaculada、周五 11 第 16 轮开赛、周日 13 第三支蜡烛 + Real Madrid–Osasuna 21:00、周二 22 El Gordo）与正文一致。
  - 干扰项核查：Q40/Q128 的 209.000（义项数，非词条数）与 2.870（奖金百万数）均为来自正文数字的有效干扰项；Q93 的 53,2% 为 2023 年 18:00 投票率；Q104 的 Verado/Vido 为非词；Q112 的 10-25（Dictionary.com maxxing 日）与 12-17（FundéuRAE 2025 公布日）均为正文内真实日期，无误导性错误。

## 6. 日期星期核验（`date -d`，Europe/Madrid）

2026-11-29 周日、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-13 周日、12-14 周一、12-22 周二、12-23 周三、11-19 周四、11-21 周六、10-30 周五、11-16 周一——与版内全部星期表述一致，零不符。将临期主日 11-29 / 12-06 / 12-13 均为周日 ✓。

## 7. 事实核实（本轮 2026-12-06 当日外部搜索，非凭记忆；自 round4 未变的旧内容以 freeze 冻结 + round4 当日核实为据，见末尾注明）

全部确认，无误。

- **Villamarín→La Cartuja**：见 §3（本轮重点，独立新鲜核实）。
- **RAE/DLE**：见 §4（RAE）与下文（DLE）。DLE 第 24 版 10-30 发布（多源一致）：99,990 词条、约 209,000 义项，新词 turistificación、basuraleza、influencer ✓（本轮新鲜核实）。Grijelmo 12-13 周日就座（round4 已核，未变）。
- **El Gordo（本轮新鲜核实）**：周二 2026-12-22 09:00，Teatro Real；奖金 €2,870M（比 2025 年多 €98M）；205 个系列；100,000 个号码；1,807 个奖（1 Gordo + 1 segundo + 1 tercero + 2 cuartos + 8 quintos + 1,794 pedrea = 1,807）；每注 €20；Gordo 每注 €400,000，净 €328,000（€40,000 以上部分扣 20%，即 72,000）；新球全部更换（100,000 个号码球 + 1,807 个奖球）。
- **29-N 大选（官方最终结果仍未出，21 处 TO-FILL 正确）**：2026-11-29 周日投票；PP 获胜（Sánchez 认负并致电 Feijóo 祝贺）；内政部官方门户仍为临时计票 99.99%（11-30 03:12），正式计票（escrutinio general）12-04–07 进行中，今日 12-06 仍在计票窗口内；临时席位数各源仍不一致——正是 provisional 未稳的证据，TO-FILL 保留正确。P1/P6 的 19 处 TO-FILL 槽位原样（P1 7、P6 12）；正文零席位/得票数字。18:00 投票率官方 68.15%→版内「68,2%」✓；「unos 15 puntos más」指 18:00 同一时刻比较（2023 年 18:00 约 53.2%）。选民总数 38,728,356 = 35,958,711 + 2,769,645，加法已验。
- **LaLiga 第 16 轮**：本轮新鲜核实 Betis–Racing 一场（见 §3）；其余 9 场自 round4 未变，round4 当日已逐场核对官方赛程（DAZN/EFE + futbolhorarios 全表一致）。赛果 TO-FILL 2 处原样（未来赛程）。
- **欧冠第 6 轮**：自 round4 未变，round4 当日已新鲜核实——周二 8 日 Villarreal–Sabah 18:45、Barcelona–Manchester City 21:00；周三 9 日 Real Betis–Como 18:45、Arsenal–Real Madrid 21:00、PSV–Atlético 21:00；第 5 轮后皇马唯一全胜 15 分第一、巴萨 12 分。
- **年度词**：Cambridge «human» 11-18；Collins «mogging» 11-03；Dictionary.com «maxxing» 10-25；Oxford 12-01 公布，候选 doomerism、microdrama、post-literate、slopaganda——版内只写日期与候选、不写胜者，处理正确（round4 已核，未变；胜者已于 12-01 公布，但版内不写胜者，故无需改动）。FundéuRAE 2025 «arancel» 12-17 公布。
- **GTA VI**：2026-11-19 发售；Cocoteo FM 由 Bad Bunny + RaiNao 主持；Rosalía «Candy»、Judeline «Besito»、Bb trickz «Malvada»；#gta6 103.8M、西班牙 TikTok 11 月 16 日那周榜首（round4 已核，未变）。
- **马德里圣诞**：11-21 周六点亮，1,400 万＋ LED，250＋处；Sol 树约 35 米、带星近 37 米（版内「casi 37 metros」✓）；Cibeles 冷杉约 22 米（版内 22.2 米）；Plaza Mayor 市场 104 摊、至 12-31；Belén Comunidad de Madrid 11-26–01-06；Belén del Palacio Real 12-04–01-10（round4 已核，未变）。
- **十二月桥假**：九个自治区＋梅利利亚挪假至周一 7 日（Andalucía、Aragón、Asturias、Cantabria、Castilla y León、Extremadura、Madrid、Murcia、La Rioja、Melilla）；其余地区周一上班；周二 8 日 Inmaculada 全国放假；Navarra 周四 3 日 San Francisco Javier；连休 12-05–08 四天（round4 已核，未变）。
- **未独立重验（注明为引用，非本轮新核实）**：#huelga 96.6M 与 #mercadona 85.3M（仅作 Q65 干扰项，与已核实的 #gta6 103.8M 同一次 Ignix 测量）；「GTA 6 Car Wash」模板 11-14 起；AEMET 12 月初预报（稳定、偏暖、晨雾、少雨）；Belén del Palacio Real 500＋人物 / 约 130 m²；Sestao–Villarreal 具体开球时间；Sensormatic 圣诞 2026（€482.90，+4.5%，31% 用 AI）。以上均与 round4 核实一致，且产品该处自 round4 未变（freeze 冻结，见 §11）。

## 8. 逐版精读与目检（`.text.md` 全文 1947 行 + 8 张卡片逐张打开看过）

- P1：头条、五要点、目录（Pág. 2–8 与版序一致）、本周词、快讯、QUIZ Q7–10 均与正文一致；选民数加法已验；「UNA SEMANA, TRES CITAS」三事日期星期均对；横幅 B-1 已修（见 §4）；C-1 P1 处已落地；TO-FILL 7 处原样；无溢出/重叠，页脚干净。BREVES — LA RAE 已改为「El jueves 10, nuevo director.」。目录行「Pág. 2 El puente, comunidad a comunidad」为内容描述标签（非逐字标题，P2 标题为「El puente divide España en dos」），与 fix2 框题缩短不冲突，非缺陷。
- P2：九自治区 + 梅利利亚两栏（正文与「EL PUENTE」表）一致；马德里灯光、482.90 欧元 / 31% 用 AI 均有据；词汇注释 el puente / trasladar / laborable / la Inmaculada 均真实出现于正文；周表 lunes 7 – domingo 13 正确。框题 `EL PUENTE` 无超框。
- P3：D3、D4 已修外全部正确（见 §4、§7）；照片署名 Charles Clifford 1853、PD、出处 Wikimedia Commons 齐全；注释 la vela / la corona / el belén / el sillón / el estreno 均出自正文；Q42 «Trinidad» 上映日 viernes 4 正确。
- P4：Villamarín 修复落地（见 §3）；Copa 填数句完整落地两行；第 16 轮 10 场赛程表与官方赛程逐场核对一致（round4 当日全表 + 本轮 Betis 一场新鲜核实）；欧冠第 6 轮五场一致；皇马唯一全胜 15 分第一、巴萨 12 分一致；国王杯第 2 轮 12-01–03、28 场、C-1 三日窗口一致；注释均出自正文；J16 赛果 TO-FILL 2 处原样。
- P5：GTA VI 11-19 发售、#gta6 103.8M 领先、Cocoteo FM 与三首西班牙声音、「GTA 6 Car Wash」模板 11-14 起、12 月考试季——与趋势池一致；注释均出自正文；桥接句与 Q75 见 §4。版面中部留白为正文结束后的自然留白，与核心同结构，非缺陷。
- P6：时间线 11-29 → 12-23（reclamaciones 12-04–08、9 日裁决、proclamación 12-08–16、新议会 12-23 10:00 成立、1 月国王磋商）与 P1 一致；「Sánchez 致电 Feijóo 祝贺胜利」与 KIT §6 一致性要求一致（填数时胜者须填 PP/Feijóo）；68.2% / 高约 15 点 / AEMET 一致；350 席图 176/174 加法正确；1/4/24 天日历图正确（11-29→12-23 实算 24 天）；TO-FILL 12 处原样。
- P7：A2 现在完成时、易错四例纠正均正确；B1 圣诞五词 + 三动词正确，「la pista abre el 13 de diciembre」有据（Cibeles 冰场 12-13–01-06）；B2 年度词 human / mogging / maxxing / Oxford 12-01 四候选 / FundéuRAE 2025 arancel（12-17）/ 2026 日期未写——与 KIT 一致；本周词 el décimo 正确；读者园地 Marta 示例信 + 双语披露（无真实来信、承诺顺延 VOL.8）齐全；本周金句 8 条逐字核对（见 §9）；下期预告 VOL.8 与 KIT 一致；祈祷书图 PD 署名齐全。
- P8：A–H 八组题面与登记表一致；答案区 150 条按版排列（P1 1–10、P2 11–28、P3 29–46、P4 47–64、P5 65–82、P6 83–100、P7 101–112、P8 113–150），每题一句英语简析；范文 99 词；天鹅钢笔图 PD 署名齐全；答案区末行距页脚有余量，无压页脚。Q41 见 §4。
- 刊头/页脚：VOL.7（台账 `production/volumes.json`：2026-W50=7）✓；刊期 `SEMANA DEL 7 AL 13 DE DICIEMBRE DE 2026` ✓；8 版页脚 `Page N of 8` 齐全；`ABSTRACT.txt` 英语单行、无 ASCII 双引号、含刊名/目标语/分级/题数，事实取自本期 ✓。
- 英语讲解层：全部题干、题型名、注释、桥接句、P8 简析逐项读过，无拼写/语法错；英译与西语正文一致，未引入正文外事实；无中文残留（`.text.md` 非分隔符 CJK 为 0；SVG 新增 CJK 仅 8 个 U+3000 表格分隔符，见 §11；P1 蛾标 `<title>Lucerna 三色蛾</title>` 为核心同有的不可见元数据，非正文残留）。

## 9. 本周金句逐字核对（P7「FRASES DE LA SEMANA」，SOP §4：须摘自本期文章）

1. «El escrutinio general es del 4 al 7 de diciembre.»（P1）✓
2. «Las nuevas Cortes se constituyen el 23 de diciembre.»（P1）✓
3. «El martes 8 es festivo en toda España.»（P2）✓
4. «El mercado de la Plaza Mayor abre hasta el 31 de diciembre.»（P2）✓
5. «La tercera vela se enciende el domingo 13 de diciembre.»（P3）✓
6. «La jornada 16 se juega del viernes 11 al lunes 14 de diciembre.»（P4）✓
7. «GTA VI salió el 19 de noviembre de 2026.»（P5）✓
8. «Leer un resultado es leer también su fecha.»（P6）✓
英译 8 条逐条核对准确；页码标注（Página 1/1/2/2/3/4/5/6）正确。

## 10. P6 胜者表述一致性（KIT §6）

- P6 正文「el presidente Sánchez llamó a Feijóo para felicitarle por la victoria」与本轮外部核实一致（PP 获胜、Sánchez 认负并致电祝贺）；填数轮填入 P1 结果框「得票胜者 / 席位胜者」与 P6 结果表「PP 得票/席位」时，胜者须与正文一致（PP / Feijóo 为胜者），不得出现正文称 A 胜、结果框填 B 胜的矛盾。若官方正式结果与正文胜者表述冲突，须先改正文、再填数框，不得只改一边。正式结果 12-04–07 计票后才存在，目前仍为 TO-FILL。

## 11. 机械门禁（独立重跑，2026-12-06，日志见 §12）

| 门禁 | 结果 |
|---|---|
| `tools/freeze.py baseline`（core-es 重跑复现） | 未重跑（属核心重渲染，超出本轮范围；见注 1） |
| `tools/freeze.py diff`（core-es SVG vs 本版 SVG） | rc=0；新增拉丁串 428 条（英语讲解 + 答案注释，预期内；P1 33 / P2 46 / P3 37 / P4 37 / P5 46 / P6 17 / P7 47 / P8 165）；新增 CJK 8 个，全为 U+3000 表格分隔符；西班牙语正文冻结 ✓ |
| `tools/p8.py extract`（本版 P8，total 150） | 150/150 ✓ |
| `tools/p8.py compare`（修后核心 P8 vs 本版 P8，total 150） | **CLEAN**，missing=[]、extra_count=0、keydiff=[137, 138]（翻译题注释按读者语重定向，预期差异，与 B 组同值）✓ |
| `tools/occlusion_audit.py`（本版 svg/） | 自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** ✓ |
| `tools/boxtitle_check.py`（本版目录） | rc=0；32 titles、266 body lines；**0 DEFECT，0 OBSERVE** ✓ |
| `tools/spill_sweep.py`（本版目录） | rc=0；29 boxes、79 candidates、**0 SPILL**（79 OBSERVE 均为上下邻接注记，非缺陷）✓ |
| 栏头出框扫查（`sweep_text_overflow_fill_ed.py`，PIL 实测字宽，右缘 >1890 或 y>2690） | **0 flags**（en/de/fr/it 四版同跑，en 0 flags）✓ |
| print/web PDF 文字层 | PyMuPDF 逐页逐字相同（8/8 页）；`pdftotext` 各 48,246 字节、逐字节相等 ✓ |
| P8 答案最小字号（PyMuPDF，P8 全页 span） | **10.125 pt** ≥ SOP §1.1 下限 9.75 pt ✓ |
| TO-FILL 21 处四层一致 | SVG 21 = `.text.md` 21 = print 21 = web 21 ✓（P1 7、P6 12、J16 2；Copa 1 处已填，见 §4） |
| Villamarín / La Cartuja 四层计数 | `Villamar` 0/0/0/0；`Betis – Racing (en La Cartuja)` 1/1/1/1 ✓（见 §3） |
| 29-N 席位/得票数字 | `.text.md` 全文 grep：`79,52` / `79.52` / `9.203` / `8.168` / `4.555` / `32,53` / `28,87` / `16,10` / `184` / `186` / `132 esca…` / `116 esca…` / `52 esca…` 均为 0 命中（round4 同法，本轮复核 `.text.md` 仍无新增数字；TO-FILL 槽位内无数字）✓ |
| Q75 / C-1 / D3 / D4 / N1 / Copa 填数 | 见 §4 ✓ |
| print/web/`.text.md` SHA | 与任务书给定值逐一一致（见 §1）✓ |

注 1：freeze baseline 未重跑——属核心重渲染，超出独立校对范围；p8 compare 已对修后实测核心 P8 做对照，extract 150/150；freeze diff 本身 rc=0，西班牙语正文冻结已验。

## 12. 门禁日志与工作文件

- 本轮工作目录：`hidden_files/w50/scratch-es-en-round5/`（`run_gates_round5.py`、`gates-round5.log`、`gates-en.json`、`freeze-diff-en.json`、`p8-extract-en.json`、`p8-compare-en.json`、`occlusion-en.json`、`sweep_text_overflow_fill_ed.py`、`sweep-round5.log`、`extract_registry_round5.py`、`registry-en.json`、`registry-en.txt`、`registry-round5.log`、`print.txt`、`web.txt`）
- 未做：未改任何版文件；未取渲染锁、未渲染、未改源码、未跑 insert.py、未跑 lint --write、未 commit、未 push、未发 Discord；`production/volumes.json` 未动；核心文件未动。

## 13. 后续

- 本版（pre-fill 范围）定稿。下一步为 29-N 填数轮：待官方正式结果出炉（正式计票 12-04–07，宣布当选 12-08–16），按 KIT §6 填入 P1 结果框（7 处）与 P6 结果表（12 处，胜者 PP/Feijóo，与正文一致）及 LaLiga 第 16 轮赛果（2 处，12-11–14 赛后），重渲染后须再做完整一轮全量校对（round6），一整轮零问题方可定稿为填数后版本。
- 非缺陷记录（留待填数轮顺手注意，非本轮问题）：(1) P5 版面中部留白为正文结束后的自然留白，与核心同结构；(2) P1 蛾标 `<title>Lucerna 三色蛾</title>` 为核心同有的不可见 SVG 元数据，非正文中文残留；(3) Q150 印刷键 `✓` 对登记占位键，属预期开放题处理；(4) Villamarín 回归年份各源说法不一（2027-28 / 2028-29 / 2029），本版不写回归年份，无影响；(5) P1 目录行「El puente, comunidad a comunidad」为内容描述标签，非逐字标题。
