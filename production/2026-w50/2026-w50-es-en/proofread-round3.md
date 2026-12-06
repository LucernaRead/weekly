# 校对记录 Round 3 — 2026-w50-es-en（独立校对，第 3 轮，重做）

- 版：`2026-w50-es-en`（es 核心 × 英语读者），VOL.7，刊期 2026-12-07–2026-12-13
- 校对员：独立校对（第 3 轮），2026-12-02 UTC
- 校对对象：`production/2026-w50/2026-w50-es-en/`（8 SVG + print/web PDF + `.text.md` + 构建源码，只读核查，未改任何版文件）
- 依据：SOP 全文（本地版 commit 1462daca；git fetch 隧道断，以本地 SOP 为准，尤其 §8 校对闭环、附则一几何审计、附则二工具化、§1.1 视觉规范、§5 题量）；es 核心 round4 零问题定稿，西班牙语正文以 freeze 冻结核验为准
- 说明：本文件覆盖 2026-12-01 11:25 的上一份 round3 报告——第十五任恢复协调员 2026-12-02 13:20 UTC 补空槽位重派本轮，本轮为从头独立重做（非复核上一份报告）。本轮独立确认上一轮的 D3，并新发现 D4（见 §1）。
- 红线遵守：只读核查，未改任何版文件；未取渲染锁、未渲染、未改源码、未跑 insert.py、未跑 lint --write、未 git add/commit/push、未发 Discord、未碰其他版与其他周；未直接 import 任何 content*.py（登记表与 MODELO 均用 AST 静态抽取）；临时文件均在 `hidden_files/w50/scratch-es-en-round3/`，未用 /tmp

## 结论：未定稿（2 个问题，均为核心层，待填数轮）

本轮全量校对查出 **2 个问题**：D3（已知，上一轮已报）与 D4（本轮新发现，见 §1）。两者均为核心层事实问题，须在填数轮随 core-es 重渲染一并改 + 向 11 版重新 fan-out + 各版重校，不是本版的版级 fix 任务。本轮只核实其在版内存在并给出修复指向。按 SOP §8「一整轮全量校对零问题才算定稿」，本版**未定稿**。

## 1. 问题清单

### D3（核心层事实错误，已知，P3 正文「el wéstern «Trinidad», de Paz Vega」导演归属错）

- 位置：P3 正文电影段（`svg/p3-cultura.svg`，`.text.md` P3 节；Q42 题面只问上映日，不受影响）。
- 版内原文：「…y el wéstern «Trinidad», de Paz Vega.」——按西班牙语惯例，「de + 人名」在此处指导演。
- 核实其在版内存在：P3 SVG `Trinidad` 2 处（正文 1 处 + Q42 题面 1 处）、`Paz Vega` 1 处；print/web 文字层与 `.text.md` 同文；P3 卡片目检可见该句。
- 证据（本轮 2026-12-02 当日外部核实，8 源一致）：Audiovisual451「película dirigida por Laura Alvea y José Ortuño」；cinerama.es「dirigido por José Ortuño y Laura Alvea」「Paz Vega… interpreta a la madre de la joven Trinidad」；cineconn.es「Dirección: Laura Alvea, José F. Ortuño」「Reparto: … Paz Vega …」；rinconfriki「dirigida por Laura Alvea y José Ortuño」；lagranilusion（Cines Renoir）「nueva película de Laura Alvea y José F. Ortuño」「Intérpretes: … Paz Vega …」；kinepolis.es「Director: Laura Alvea, José Ortuño」；donporque「dirigido por Laura Alvea y José Ortuño」；blancosobrenegro「Gabriela Andrada como Trinidad… Paz Vega」为演员。导演为 Laura Alvea 与 José F. Ortuño，Paz Vega 是演员（饰演主角 Trinidad 的母亲），版内归属错误属实。
- 处理：不作版级 fix。按既定路线，填数轮重渲染 core-es 时一并改 + 向 11 版重新 fan-out + 各版重校。本轮不为 D3 另派 fix、不改源码、不渲染。
- 其余与 D3 无关的电影信息均正确：「Trinidad」12 月 4 日周五上映（当日核实：cinerama / audiovisual451 / kinepolis 均写 4 de diciembre de 2026），与 Q42 答案 B（viernes 4）一致。

### D4（核心层事实过时，本轮新发现：P3 RAE 段前提已失效——Muñoz Machado 12 月 1 日宣布不寻求连任）

- 位置（3 处，均在核心层正文/题面）：
  - P3 正文：「la Real Academia Española celebra el jueves 3 de diciembre una votación secreta para decidir si Santiago Muñoz Machado renueva como director por un tercer mandato. Necesita dos tercios de los votos; si no los logra, se abriría un nuevo proceso, previsiblemente el jueves 10.」
  - P1 BREVES — LA RAE：「El jueves 3 vota a su director: ¿renueva Muñoz Machado? (Página 3)」
  - Q41 题面：「Muñoz Machado necesita... A. la mitad · B. un tercio · C. dos tercios」（答案键 C，按正文）。
- 事实：2026-12-01（周二），Muñoz Machado 宣布不寻求第三任、不参选（EFE 通稿经 horapunta 转载：「retira su candidatura para un tercer mandato… no se someterá a votación su continuidad porque no será candidato」；El Mundo 12-01 16:37 专访：「No voy a seguir al frente de la Real Academia Española」「a partir del jueves seré ya exdirector」；newtimes / mundoactualidad / informacion.center 同日报导）。12 月 3 日的投票改为在其他候选人（Juan Luis Cebrián、Inés Fernández-Ordóñez、Salvador Gutiérrez 等）中选新主任；首轮须绝对多数，无人达标则 12 月 10 日在得票前三者之间再投。
- 定性：建版时（11-30）该段为真，12-01 后前提失效。刊期为 12-07–13，投票日 12-03 在刊期之前——读者读到本期时，12 月 3 日的投票根本不是「决定 Muñoz Machado 是否连任」，Q41 的「需要三分之二票」亦无对象（他不是候选人）。与 D3 同级：核心层事实错误，须改。
- 修复指向（填数轮，核心层改 + fan-out）：P3 段改写为 12 月 3 日投票选新主任（Muñoz Machado 12-01 宣布不连任；首轮绝对多数、否则 12-10 前三再投）；P1 BREVES 同步改写；Q41 题面与答案键随正文重写（例如问首轮门槛「绝对多数」或 12-10 安排，须与新正文一致）；Q31「La RAE vota a su director el jueves 3」仍为真（12 月 3 日确有投票选主任），题面与答案 Verdadero 不动，但须复核其与新正文无冲突。改后重渲染 core-es、fan-out 11 版、各版重校。
- 不属 D4 的部分：Grijelmo 12-13 周日就座不受影响（El Mundo 同文确认「leerá el discurso de ingreso el próximo 13 de diciembre」）；DLE 第 24 版数据不受影响。

## 2. 产物核对（与 KIT §9 及 C1-SYNC-CHECK 一致，方可校对）

| 文件 | 实测 | KIT §9 / C-1 核查 |
|---|---|---|
| print `La-Lucerna-VOL7-es-en.pdf` | 2,094,726 B，SHA-256 `3e6719edb26bf2dbea9f0ae26294837bcac0f9ebf19d587fe81206f8bfe607d8`，8 页 | 一致 ✓ |
| web `La-Lucerna-VOL7-es-en-web.pdf` | 399,863 B，SHA-256 `5ef7a5b5496c08025fed54e7b821656919a63a4b8923a27b37a6db78dc928852`，8 页 | 一致 ✓ |
| `2026-w50-es-en.text.md` | 47,047 B，SHA-256 `1a25c8bfd8aed213d4f3ca75d244484d2bc91edc16660f59529149a7257d4de6`，1940 行 | 一致 ✓（行数：`wc -l` 与 `grep -c ''` 均为 1940；上一轮所记 1941 为误数，不影响 SHA） |
| 8 张 SVG SHA | p1 `29442908…`、p2 `26926e52…`、p3 `688f2d2f…`、p4 `c8aa4efe…`、p5 `5ea09f5c…`、p6 `db0d74ee…`、p7 `fc3a4c31…`、p8 `eb75d6d6…` | 与 KIT §9 逐一一致 ✓ |

备注（非缺陷，KIT 文档残留）：KIT §1 仍记同步前文字层字节 47,856 与 `.text.md` 47,004 字节，实测为 47,901 / 47,047（§9 产物表正确）；C-1 核查已记此点，留待定稿时顺手统一。

## 3. 前轮修复核查（两项全过）

### (a) B-1（round1 唯一问题，fix1 02:47 已修）：P1 顶栏横幅间距 ✓

- 独立实测（SVG + PIL Newsreader SemiBold）：口号 `¡EL RESULTADO OFICIAL LLEGA ESTA SEMANA!` x=118.0、46pt/700，实测宽 1175.4px，右缘 1293.4；英语注释 `COUNT WEEK　RESULT TO FOLLOW` 24pt/700，左缘 x=1365.4（`COUNT WEEK` 节点），右缘锚 1832.0（`RESULT TO FOLLOW` 节点 x=1569.3 + 宽 262.7 = 1832.0，锚点未动）。**间距 72.0px**（≥60px 要求），与 fix1 报告值一致。
- 目检：`scratch-es-en-round3/p1-junction-zoom.png`（接缝 3× 放大）可见 `SEMANA!` 的 `!` 与 `C` 之间为空白，无相接；`p1-banner.png`（横幅全幅）两行中英文各自清晰，无新碰撞。第二行 `Official result　See page 6` 未动。
- 结论：B-1 已修好，无复发。

### (b) C-1 同步：国王杯 1/16 决赛「del 15 al 17」五层落地 ✓

| 层 | 新串「del 15 al 17」 | 旧串「el 16 y el 17」 |
|---|---|---|
| 源码 | `content12.py:146` 1 处（BREVES — LA COPA）、`content34.py:126` 1 处（P4 正文）；核心对照 `core-es/content12.py:145`、`core-es/content34.py:126` 亦为新串 | 5 个 content 文件均为 0 |
| SVG | 连写 1 处（P4）；P1 一处因行尾折行拆为「del 15 al」+ 次行「17.」，「del 15 al」共 2 命中 | 8 张 SVG 均为 0 |
| `.text.md` | 行 151–152 折行拆开、行 703 连写 | 0 |
| print 文字层 | `del 15 al` 2 命中（行 213 折行、行 909 连写） | 0 |
| web 文字层 | 同 print，2 命中 | 0 |

- 外部 corroboration（本轮当日）：RFEF 赛程（经 round2 核实）与 Eurosport / mundobetis / futbolhorarios 三日窗口 12-15–17 一致；P1 栏宽折行属正常排版，逐字核验在位。
- Q75 完好：`jugar` 源码 4 处 / SVG 4 处 / `.text.md` 4 处 / print 4 处 / web 4 处；`jugando` 五处均为 0 命中；P8 印 `75. jugar — dejar de + infinitivo`；P5 桥接句「Complete the sentences with the gerund (-ando / -iendo). Note that dejar de takes the infinitive.」全文在位。

## 4. 150 题逐题独立重推（登记表 AST 抽取 + P8 印刷答案逐项比对）

- 方法：AST 静态抽取 `content*.py` 全部 `.ex()` / `match_set()` 登记（150 条，`scratch-es-en-round3/registry-en.txt`），逐题对照正文/图表重推；再把 P8 印刷答案（SVG 文本节点拼接，剔除 `— PÁGINA N —` 页眉节点后）与登记表逐项比对。
- 结果：**150/150 答案正确**（D4 的 Q41 除外——见 §1：其键 C 与正文一致，但正文前提已失效，属事实问题而非推导错误）；P8 印刷键 1–149 与登记表逐项一致（键与注释均一致）；Q150 为预期开放题占位（登记键 `(open question — the model text follows)`，印刷为 `150. ✓ See the model text in section H on this page (99 words)`）。比对脚本初版的 2 处“不符”均为拼接器把 Q150 行（`150.` 与 `✓ See the model text…` 分属两个文本节点）吸入 Q149 所致，逐节点复核后干净（Q149 印 `149. A — What time does the market close?`，Q150 行在位），与 round1/round2 的同类裁定一致。
- 分布：级别 A2 47 / B1 75 / B2 28；按版 P1 10、P2–P6 各 18、P7 12、P8 38；按文件 content12.py 28（P1+P2）、content34.py 36（P3+P4）、content56.py 36（P5+P6）、content7.py 12、content8.py 38；与 KIT 一致。
- 逐类复核要点：
  - 日期填空 Q1–6、11–15：7 / 23 / 16 / 22 / 350 / 176；7 / 8 / 3 / 31 / diciembre——与正文一致。
  - 现在完成时 Q16–20、60–64、101–103：he votado / has viajado / hemos visto / ha encendido / han comprado；ha sumado / ha ganado / ha empezado / ha enfrentado / ha terminado——变位与主语数一致。
  - 比较级 Q56–59：más importante / muchísimos / peor / mejor——性数配合正确。
  - 动名词 Q75–78：jugar（dejar de + 不定式例外）/ estudiando / cantando / viajando——正确。
  - P6 图表读数 Q83–100：176 / 350 / pactar / 4 天 / 24 天（11-29→12-23 实算 24 天）/ 官方数据有来源 / 周日 29 日 20:00 / 省级 D'Hondt / 3% / provisional / 68.2% / 高约 15 点 / 稳定有雾 / 8–16 日——与正文、图表一致。
  - P7 Q101–112：he votado / has viajado / hemos visto / visto / belén / villancico / alumbrado / un puesto / human / mogging / arancel / 12 月 1 日——与 P7 专栏一致；Q104 干扰项 Verado/Vido 均为非词，可用。Q41 见 D4。
  - P8 Q113–150：完形 Q113–120、常识 Q121–128、阅读 Q129–132（Lucía 周日上午投票、Diego 周一 puente、两人均按日期读结果、最佳标题 «Dos ciudades, un puente»——与 P8 阅读短文逐句核对一致）、造句 Q133–136、翻译 Q137–140（Q139 `escrutinio general = general count`、Q140 `tener que = must`）、配对 Q141–144（b/c/d/a）、对话 Q145–149（décimo / cuesta / 22 / mercado / cierra）、写作 Q150（80–100 词）——全部正确。
  - 配对题字母-释义全部正确：Q25–28 c/a/b/d（a=un día de fiesta…=festivo；b=la fiesta del 8…=Inmaculada；c=días libres seguidos…=puente；d=mover un festivo…=trasladar）；Q52–55 b/d/a/c；Q141–144 b/c/d/a（a=un acuerdo entre partidos=pacto；b=el recuento de los votos=escrutinio；c=un asiento en el Congreso=escaño；d=más de la mitad de los votos=mayoría）。
  - 范文 99 词：从 `content8.py` 的 `MODELO` AST 抽取逐词实数 `99` ✓；内容点（周一 7 puente、周二 8 Inmaculada、周五 11 第 16 轮开赛、周日 13 第三支蜡烛 + Real Madrid–Osasuna 21:00、周二 22 El Gordo）与正文一致。
  - 分级徽章计数：P8 答案区与登记表级别分布一致（p8 extract/compare 覆盖；徽章文本计数与核心一致，见 §10）。

## 5. 日期星期核验（`date -d`，Europe/Madrid）

2026-10-25 周日、10-30 周五、11-03 周二、11-14 周六、11-16 周一、11-19 周四、11-21 周六、11-26 周四、11-27 周五、11-29 周日、11-30 周一、12-01 周二、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-16 周三、12-17 周四、12-22 周二、12-23 周三、2027-01-06 周三、2027-01-10 周日——与版内全部星期表述一致，零不符。抽查要点：11-21「el sábado 21」✓、12-03「el jueves 3」✓、12-04「el viernes 4」✓、12-06「El domingo 6」✓、12-07「el lunes 7」✓、12-08「El martes 8」✓、12-10「el jueves 10」✓、12-11「El viernes 11」✓、12-13「el domingo 13」✓、12-14「el lunes 14」✓、12-22「el martes 22」✓；将临期主日 11-29 / 12-06 / 12-13 均为周日 ✓。

## 6. 事实核实（本轮 2026-12-02 当日外部搜索，非凭记忆）

全部确认，除 D3、D4 外无误；未独立重验的项见末尾注明。

- **29-N 大选（官方最终结果未出，TO-FILL 正确）**：2026-11-29 周日投票；PP 获胜（Sánchez 认负；Sánchez 选举夜致电 Feijóo 祝贺，见 KIT 趋势池与多源）；临时席位数至今各源不一（PP 132/133/134；PP+Vox+UPN 184/186；Frente Amplio 9/10/11），且缺海外票（CERA）——正是 KIT 不写席位数字的理由。正式计票（escrutinio general）12-04–07 尚未开始，官方最终结果不存在，P1/P6 的 22 处 TO-FILL 槽位处理正确，记为待填数、不作定稿结论。18:00 投票率官方 68.15%（elriu 直播，Interior 口径），版内「68,2%」「unos 15 puntos más」为正确约数；选民总数 38,728,356 = 35,958,711 + 2,769,645，加法已验。P6「Sánchez 致电 Feijóo 祝贺胜利」与当日核实一致，填数时胜者须填 PP/Feijóo（KIT §6）。
- **国王杯**：第 2 轮 12-01–03，28 场单场淘汰，弱队主场；32 强 12-15–17 含 4 支超级杯队（皇马、巴萨、马竞、皇家社会）；Sestao–Villarreal 在第 2 轮对阵表内，Q63 配对真实；抽签日未核实、正文未写，处理正确。
- **LaLiga 第 16 轮**：10 场赛程与时间与 KIT §2 逐场一致（round1/round2 已逐场核实，本轮抽查周五 11 日 21:00 Elche–Sevilla、周六 12 日 18:30 Málaga–Barcelona、周日 13 日 21:00 Real Madrid–Osasuna、周一 14 日 21:00 Espanyol–Celta 均无变动）。
- **欧冠第 6 轮**：周二 8 日 Villarreal–Sabah 18:45、Barcelona–Manchester City 21:00；周三 9 日 Real Betis–Como 18:45、Arsenal–Real Madrid 21:00、PSV–Atlético 21:00；第 5 轮后皇马唯一全胜 15 分第一、巴萨第四 12 分；「此轮后只剩两轮」正确（J7、J8）。
- **El Gordo**：周二 2026-12-22 09:00，Teatro Real；奖金 €2,870M（比 2025 年多 €98M）；205 个系列；100,000 个号码；1,807 个奖；每注 €20；Gordo 每注 €400,000，净 €328,000（€40,000 以上部分扣 20%）；新球全部更换。
- **RAE**：见 D4（12-01 撤选为新事实）；Grijelmo 12-13 周日就座 ✓；DLE 第 24 版 10-30 发布，99,990 词条、约 209,000 义项，新词 turistificación、basuraleza、influencer ✓。
- **年度词**：Cambridge «human» 11-18；Collins «mogging» 11-03；Dictionary.com «maxxing» 10-25（文章日期；通稿日期 10-26，版内取文章日期，round2 同裁定）；Oxford 12-01 公布，候选 doomerism、microdrama、post-literate、slopaganda——胜者已于 12-01 公布为 «slopaganda」（OUP 官网 2026-12-01T00:01 公布），但版内只写日期与候选、不写胜者，处理正确，无需改动。
- **GTA VI**：2026-11-19 发售；Cocoteo FM 由 Bad Bunny + RaiNao 主持；Rosalía «Candy»、Judeline «Besito»、Bb trickz «Malvada」；#gta6 103.8M、西班牙 TikTok 11 月 16 日那周榜首。
- **马德里圣诞**：11-21 周六点亮，1,400 万＋ LED，250＋处；Sol 树约 35 米、带星近 37 米（版内「casi 37 metros」✓）；Cibeles 冷杉约 22 米（版内 22.2 米，round2 已核）；Plaza Mayor 市场 104 摊、至 12-31；Belén Comunidad de Madrid 11-26–01-06；Belén del Palacio Real 12-04–01-10；Cibeles 冰场 12-13–01-06。
- **十二月桥假**：九个自治区＋梅利利亚挪假至周一 7 日（Andalucía、Aragón、Asturias、Cantabria、Castilla y León、Extremadura、Madrid、Murcia、La Rioja、Melilla）；其余地区周一上班；周二 8 日 Inmaculada 全国放假；Navarra 周四 3 日 San Francisco Javier；连休 12-05–08 四天。
- **FundéuRAE 2025 年度词**：「arancel」，2025-12-17 公布。
- **Sensormatic 圣诞 2026**：家庭平均支出 €482.90（+4.5%），31% 消费者将用 AI 工具选购。
- **将临期**：主日 11-29 / 12-06 / 12-13 / 12-20（`date -d` 核实均为周日）；版内 11-29 开始、12-06 第二支、12-13 第三支 ✓。
- **未独立重验（趋势池/预报来源，注明为引用，非本轮新核实）**：#huelga 96.6M 与 #mercadona 85.3M（仅作 Q65 干扰项，与已核实的 #gta6 103.8M 同一次 Ignix 测量）；「GTA 6 Car Wash」模板 11-14 起；AEMET 12 月初预报（稳定、偏暖、晨雾、少雨）；Belén del Palacio Real 500＋人物 / 约 130 m²（round2 已核，本轮未重搜）；Sestao–Villarreal 具体开球时间（round2 已核为周三 12-02 21:00）。

## 7. 逐版精读与目检（`.text.md` 全文 1940 行 + 8 张卡片逐张打开看过）

- P1：头条、五要点、目录（Pág. 2–8 与版序一致）、本周词、快讯、QUIZ Q7–10 均与正文一致；选民数加法已验；「UNA SEMANA, TRES CITAS」三事日期星期均对；横幅 B-1 已修（见 §3）；C-1 P1 处已落地（见 §3）；TO-FILL 7 处原样；无溢出/重叠，页脚干净。BREVES — LA RAE 一句见 D4。
- P2：九自治区 + 梅利利亚两栏（正文与「EL PUENTE, COMUNIDAD A COMUNIDAD」表）一致；马德里灯光、482.90 欧元 / 31% 用 AI 均有据；词汇注释 el puente / trasladar / laborable / la Inmaculada 均真实出现于正文；周表 lunes 7 – domingo 13 正确。boxtitle OBSERVE 一处（P2 标题超框 +102.5px，核心同值，继承，见 §10）——卡片上该标题单行完整、无剪裁、无重叠，非缺陷，round1/round2 同裁定。
- P3：D3、D4 除外全部正确（见 §1、§6）；照片署名 Charles Clifford 1853、PD、出处 Wikimedia Commons 齐全；注释 la vela / la corona / el belén / el sillón / el estreno 均出自正文；Q42 «Trinidad» 上映日 viernes 4 正确。
- P4：第 16 轮 10 场赛程表与 KIT §2 逐场核对一致；欧冠第 6 轮五场一致；皇马唯一全胜 15 分第一、巴萨第四 12 分一致；国王杯第 2 轮 12-01–03、28 场、C-1 三日窗口一致；注释均出自正文。
- P5：GTA VI 11-19 发售、#gta6 103.8M 领先、Cocoteo FM 与三首西班牙声音、「GTA 6 Car Wash」模板 11-14 起、12 月考试季——与趋势池一致；注释均出自正文；桥接句与 Q75 见 §3。版面中部留白为正文结束后的自然留白，与核心同结构，非缺陷。
- P6：时间线 11-29 → 12-23（reclamaciones 12-04–08、9 日裁决、proclamación 12-08–16、新议会 12-23 10:00 成立、1 月国王磋商）与 P1 一致；「Sánchez 致电 Feijóo 祝贺胜利」与 KIT §6 一致性要求一致（填数时胜者须填 PP/Feijóo）；68.2% / 高约 15 点 / AEMET 一致；350 席图 176/174 加法正确；1/4/24 天日历图正确（11-29→12-23 实算 24 天）；TO-FILL 12 处原样。
- P7：A2 现在完成时、易错四例纠正均正确；B1 圣诞五词 + 三动词正确，「la pista abre el 13 de diciembre」有据（Cibeles 冰场 12-13–01-06）；B2 年度词 human / mogging / maxxing / Oxford 12-01 四候选 / FundéuRAE 2025 arancel（12-17）/ 2026 日期未写——与 KIT 一致；本周词 el décimo 正确；读者园地 Marta 示例信 + 双语披露（无真实来信、承诺顺延 VOL.8）齐全；本周金句 8 条逐字核对（见 §8）；下期预告 VOL.8 与 KIT 一致；祈祷书图 PD 署名齐全。
- P8：A–H 八组题面与登记表一致；答案区 150 条按版排列（P1 1–10、P2 11–28、P3 29–46、P4 47–64、P5 65–82、P6 83–100、P7 101–112、P8 113–150），每题一句英语简析；范文 99 词；天鹅钢笔图 PD 署名齐全；答案区末行距页脚有余量，无压页脚。Q41 见 D4。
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

- P6 正文「el presidente Sánchez llamó a Feijóo para felicitarle por la victoria」与当日外部核实一致（PP 获胜、Sánchez 认负并致电祝贺）；填数轮填入 P1 结果框「得票胜者 / 席位胜者」与 P6 结果表「PP 得票/席位」时，胜者须与正文一致（PP / Feijóo 为胜者），不得出现正文称 A 胜、结果框填 B 胜的矛盾。若官方正式结果与正文胜者表述冲突，须先改正文、再填数框，不得只改一边。正式结果 12-04–07 计票后才存在，目前仍为 TO-FILL。

## 10. 机械门禁（独立重跑，2026-12-02，日志见 §11）

| 门禁 | 结果 |
|---|---|
| `tools/freeze.py baseline`（core-es 重跑复现） | rc=0；**8/8 SVG 逐字节一致**；核心 shipped SVG 复现前后哈希不变 ✓ |
| `tools/freeze.py diff`（core-es SVG vs 本版 SVG） | rc=0；新增拉丁串 427 条（英语讲解 + 答案注释，预期内；P1 33 / P2 46 / P3 37 / P4 37 / P5 46 / P6 17 / P7 47 / P8 164）；新增 CJK 8 个，全为 U+3000 表格分隔符；西班牙语正文冻结 ✓ |
| `tools/p8.py extract`（本版 P8，total 150） | 150/150 ✓ |
| `tools/p8.py compare`（freeze-baseline 复现的核心 P8 vs 本版 P8，total 150） | **CLEAN**，missing=[]、extra_count=0、keydiff=[137, 138]（翻译题注释按读者语重定向，预期差异，与 B 组同值）✓ |
| `tools/occlusion_audit.py`（本版 svg/） | 自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** ✓ |
| `tools/boxtitle_check.py`（本版目录） | rc=0；31 titles、266 body lines；**0 DEFECT，1 OBSERVE**（P2 标题 `EL PUENTE, COMUNIDAD A COMUNIDAD` 超框 +102.5px，核心同值，继承，非缺陷）✓ |
| 栏头出框扫查（`sweep_text_overflow_round3.py`，PIL 实测字宽，右缘 >1890 或 y>2690） | **0 flags** ✓（注：初版粗估 0.55em/字曾报 66 处假阳性，含居中刊头等；换 PIL 实测字宽后清零，见 sweep-round3.log） |
| print/web PDF 文字层 | PyMuPDF 逐页逐字相同（8/8 页）；`pdftotext` 各 47,901 字节、逐字节相等 ✓ |
| P8 答案最小字号（PyMuPDF，P8 全页 span） | **10.125 pt** ≥ SOP §1.1 下限 9.75 pt ✓ |
| TO-FILL 22 处原样 | SVG 22 处（P1 7、P4 3、P6 12）= `.text.md` 22 处 = print 22 处 = web 22 处，四处一致 ✓ |
| Q75 / C-1 | 见 §3 ✓ |
| print/web/`.text.md` SHA | 与 KIT §9 逐一一致（见 §2）✓ |

注：P2 boxtitle OBSERVE 与核心同值、非回归、未剪裁、未重叠，卡片目检单行完整，按 STRADDLE 规则不记缺陷；round1/round2 同裁定。

## 11. 门禁日志与工作文件

- 本轮工作目录：`hidden_files/w50/scratch-es-en-round3/`（`run_gates_round3.py`、`gates` 各日志与 json、`freeze-baseline/`（核心复现，8/8）、`freeze-baseline.json`、`freeze-diff-en.json`、`p8-extract-en.json`、`p8-compare-en.json`、`occlusion-en.json`、`boxtitle-en.json/`、`boxtitle-en.log`、`sweep_text_overflow_round3.py`、`sweep-round3.log`、`extract_registry.py`、`registry-en.json`、`registry-en.txt`、`p8_vs_registry_round3.py`、`p8-vs-registry.json`、`p8-vs-registry.log`、`print.txt`、`web.txt`、`p1-banner.png`、`p1-junction-zoom.png`）
- 未做：未改任何版文件；未取渲染锁、未渲染、未改源码、未跑 insert.py、未跑 lint --write、未 commit、未 push、未发 Discord；`production/volumes.json` 未动；核心文件未动（freeze baseline 在 scratch 内复现核心，复现前后核心 SVG 哈希不变）。

## 12. 后续

D3 + D4 在填数轮随 core-es 重渲染一并改 + 向 11 版重新 fan-out 后，本版须再做一轮全量校对（round4），一整轮零问题方可定稿。填数轮同时须按 KIT §6 一致性要求填入 P1/P6 结果框（胜者 PP/Feijóo，以 12-04–07 官方正式结果为准），并确认 TO-FILL 残留为 0 后再交校对。D4 的 Q41 须随正文重写，不得只改正文留旧题。
