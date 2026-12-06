# 校对报告 — La Lucerna · VOL.7 · 西班牙语 × 葡萄牙语读者版（2026-W50）· 第 1 轮（重派复核）

- **刊期**：2026-12-07（周一）至 2026-12-13（周日），VOL.7（台账 `production/volumes.json`：2026-W50=7）
- **校对对象**：`production/2026-w50/2026-w50-es-pt/` — fix2 成品：print PDF `La-Lucerna-VOL7-es-pt.pdf`（2,095,671 B，SHA-256 `88cee8cafae336da91bd23c4a813fdbfb4f428aa7152b812f41607dc7b4972e5`）、web PDF `La-Lucerna-VOL7-es-pt-web.pdf`（400,810 B，SHA-256 `d613b23ed92dc60a52336be57a5d43ff7cc8a46a40c3e9d54d1544540fb4b96e`）、文本导出 `2026-w50-es-pt.text.md`（47,399 B，1,924 行，SHA-256 `2a6b68143a609561c30a7ec106cca269b7652c5250fec0f52a1db45c5aec77ea`）、8 页 SVG `svg/`、8 张渲染卡 `cards/*.png`、`ABSTRACT.txt`、`registry.json`
- **校对员**：独立校对员，本轮只认渲染成品；第 1–4 轮报告、FIX2-LOG 与 KIT 仅作问题清单参考，全部结论自行核验、从头全量重做
- **校对日期**：2026-12-01（UTC）
- **依据**：SOP 全文（本地版 commit 1462daca，尤其 §8 校对闭环、附则一几何审计、附则二工具化、§1.1 视觉规范、§5 题量）；核心 `production/2026-w50/core-es/`（fix1 后本）；趋势池 `hidden_files/w50/trends/es.md`
- **结论：定稿。** 本轮完整全量校对发现 **0 个问题**：150 题逐题重推全部正确、西班牙语正文冻结、讲解层为原生葡萄牙语、全部日期星期核实无误、事实逐项公开来源新鲜核实无误、8 版逐版看图无缺陷、全部机械门禁全绿。22 处 TO-FILL 为待填数占位（填数轮处理），不阻塞定稿。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-pt-round1/`（门禁日志、文字层提取、核对脚本输出均存于此）
- **工作方式说明**：本轮全程只读核验，未改任何版文件；未直接 import 任何 `content*.py`（范文词数改由 `.text.md` 文本实测，见 §三）；未取渲染锁、未 commit、未 push、未跑 lint --write、未发 Discord。临时文件一律用 workspace 下 scratch，未用 /tmp。
- **文件说明**：本次派单称“第 1 轮”、报告写 `proofread-round1.md`，但该文件已存在（2026-11-30，第 1 轮原报告，针对 fix 前旧版、发现 Q75 问题），且版目录内已有第 2/3/4 轮报告——第 4 轮（2026-12-01 11:11）针对与本轮**同一组 fix2 文件（哈希逐个一致）**已出“定稿、0 问题”结论。为不覆盖既有校对记录，本报告另存为 `proofread-round1-recheck.md`，内容为本轮独立从头全量重做；结论与第 4 轮一致，可互相印证。

---

## 一、问题清单

**无。本轮发现问题 0 项（重大 0、中等 0、轻微 0）。**

---

## 二、已知裁决项复核（不列为本版问题，本轮逐项核实）

| 项 | 内容 | 本轮核实 |
|---|---|---|
| D3 | P3「wéstern «Trinidad», de Paz Vega」导演归属错 | 属实：`Trinidad` 导演实为 **Laura Alvea 与 José F. Ortuño**（Paz Vega 为演员，饰演母亲），2026-12-04 上映（audiovisual451、cinerama.es、cineconn.es 多源一致）。错误源自核心，填数轮处理；Q42（上映日周五 4 日）本身正确，不受影响。本轮不列为问题，按任务书裁决。 |
| BREVES | P1 BREVES 框末行 `Muñoz Machado? (Página 3)` 溢出框底 +10.40px | `spill_sweep.py` 本版唯一 SPILL（+10.40px），核心同值同文同为唯一 SPILL——核心继承项，非版内回归。卡片目检：该行落在框底边缘空白处，无重叠、无压页脚。 |
| N1 | P2 框题 `EL PUENTE, COMUNIDAD A COMUNIDAD` 溢出 +102.5px | `boxtitle_check.py` 唯一 OBSERVE（+102.5px），核心同值（核心自检为 DEFECT，见 §十）——核心继承项。卡片目检：标题行越出米色框落到空白处，最近他元素为 x=1461.5 的「¿SABÍAS QUE…?」框，相距约 186px，无重叠、无裁切。 |
| TO-FILL | 待填数占位 22 处 | SVG / `.text.md` / print 文字层 / web 文字层四层各 **22 处**，一致。P1 结果框 7 处、P6 结果表 12 处、P4 赛果 3 处。填数轮处理。 |
| Q75 | 第 1 轮问题 F1（`jugando` 应为 `jugar`） | 已修复：P8 答案键 `75. jugar — deixar de + infinitivo`；`jugando` 全版 0 命中（SVG、print/web 文字层、`.text.md`、`registry.json`）；P5 题干 `La gente no deja de ___ a GTA VI. (jugar)` 与正文 `no deja de jugar` 一致；桥接注意句在位。 |
| C-1 | 国王杯 1/16 决赛日期漏 15 日 | 已落地：P1 `Los dieciseisavos, del 15 al 17.`、P4 `Los dieciseisavos son del 15 al 17 de diciembre`；旧短语 `el 16 y el 17` 四层 0 命中；15–17 日窗口经公开来源证实（Eurosport：二轮 1–3 日、1/16 决赛 15/16/17 日；mundobetis：窗口 15–17 日；四支 Supercopa 球队一致）。 |

---

## 三、150 题逐题重推（题干取 print 文字层＋卡片目检，键取注册表＋P8 印刷键双重核对）

注册表 150 条，编号 1–150 连续；`p8.py extract` 150/150；范文实测 99 词（`.text.md` 文本逐词计数，与 KIT 一致）。逐题结论：

- **P1 Q1–10**：Q1 7（4–7 日）✓；Q2 23 ✓；Q3 16（8–16 日）✓；Q4 22 ✓；Q5 350 ✓；Q6 176 ✓；Q7 C（4–7 日）✓；Q8 B（8 日）✓；Q9 A（23 日）✓；Q10 B（周二 22 日）✓。
- **P2 Q11–28**：Q11 7 ✓；Q12 8 ✓；Q13 3（Navarra 周四 3 日）✓；Q14 31 ✓；Q15 diciembre（月份小写）✓；Q16 he votado ✓；Q17 has viajado ✓；Q18 hemos visto ✓；Q19 ha encendido ✓；Q20 han comprado ✓；Q21 B（九个自治区＋Melilla）✓；Q22 A（全西班牙）✓；Q23 C（四天）✓；Q24 B（11 月 21 日）✓；Q25 c / Q26 a / Q27 b / Q28 d（配对与正文一一对应）✓。
- **P3 Q29–46**：Q29 Verdadero（第三支蜡烛周日 13 日）✓；Q30 Falso（El Gordo 22 日非 13 日）✓；Q31 Verdadero（RAE 周四 3 日投票）✓；Q32 Falso（词典 10-30 发布非 12-03）✓；Q33 Verdadero（12-08 摆 belén）✓；Q34–38 `vela / belén / décimo / sillón / estreno` ✓；Q39 B（Teatro Real）✓；Q40 B（99,990 词条；209,000 为义项数，系干扰项）✓；Q41 C（三分之二）✓；Q42 B（«Trinidad» 周五 4 日）✓；Q43–45 造句 `La tercera vela se enciende el domingo 13. / El Gordo se sortea el martes 22. / La RAE vota a su director el jueves 3.` ✓；Q46 `Todos preguntan cuándo se enciende la vela.`（间接疑问句无问号，`cuándo` 保留重音）✓。
- **P4 Q47–64**：Q47 A（11–14 日）✓；Q48 B（18:30）✓；Q49 C（21:00）✓；Q50 B（8–9 日）✓；Q51 A（1–3 日）✓；Q52 b / Q53 d / Q54 a / Q55 c（配对与正文一一对应）✓；Q56 más importante ✓；Q57 muchísimos ✓；Q58 peor ✓；Q59 mejor ✓；Q60 `El Barcelona ha sumado 12 puntos en la Champions.` ✓；Q61 `El Madrid ha ganado cinco partidos.` ✓；Q62 `La segunda ronda de la Copa ha empezado el 1 de diciembre.` ✓；Q63 `El sorteo ha enfrentado al Sestao con el Villarreal.` ✓；Q64 `El Real Madrid ha terminado primero la jornada 5.` ✓。
- **P5 Q65–82**：Q65 A（103,8 M）✓；Q66 C（11 月 19 日）✓；Q67 B（«Candy»）✓；Q68 C（Bad Bunny 与 RaiNao）✓；Q69 B（exámenes）✓；Q70 emisora ✓；Q71 canción ✓；Q72 plantilla ✓；Q73 exámenes ✓；Q74 puente ✓；Q75 jugar（见 §二）✓；Q76 estudiando ✓；Q77 cantando ✓；Q78 viajando ✓；Q79 Verdadero（#gta6 16 日当周第一）✓；Q80 Falso（Judeline 唱 «Besito»；«Candy» 是 Rosalía 的）✓；Q81 Verdadero（十二月是考试月）✓；Q82 Falso（«GTA 6 Car Wash» 是洗车视频潮流，非赛车游戏）✓。
- **P6 Q83–100**：Q83 B（176）✓；Q84 A（350）✓；Q85 C（pactar）✓；Q86 B（4 天）✓；Q87 C（24 天：11 月 29 日→12 月 23 日）✓；Q88 B（只发官方数据，带来源）✓；Q89 B（周日 29 日 20:00）✓；Q90 A（各省分别分配）✓；Q91 C（3%）✓；Q92 B（provisional）✓；Q93 B（68,2%）✓；Q94 A（比 2023 年同期高约 15 点）✓；Q95 C（稳定、有雾）✓；Q96 B（8–16 日）✓；Q97 escrutinio ✓；Q98 escaños ✓；Q99 mayoría ✓；Q100 pacto ✓。
- **P7 Q101–112**：Q101 He votado ✓；Q102 has viajado ✓；Q103 hemos visto ✓；Q104 B（Visto；Verado/Vido 为干扰项）✓；Q105 belén ✓；Q106 villancico ✓；Q107 alumbrado ✓；Q108 B（un puesto）✓；Q109 human ✓；Q110 mogging ✓；Q111 arancel ✓；Q112 B（12 月 1 日）✓。
- **P8 Q113–150**：Q113 A（brillan）✓；Q114 B（es）✓；Q115 A（empieza）✓；Q116 B（martes）✓；Q117 A（vuelve）✓；Q118 B（domingo）✓；Q119 A（enciende）✓；Q120 A（salió）✓；Q121 A（23 日）✓；Q122 B（周二 8 日）✓；Q123 A（1–3 日）✓；Q124 C（18:30）✓；Q125 B（周二 22 日）✓；Q126 C（176）✓；Q127 B（68,2%）✓；Q128 C（99.990）✓；Q129 A（Lucía）✓；Q130 B（hace puente）✓；Q131 A（con su fecha）✓；Q132 B（«Dos ciudades, un puente»）✓；Q133 `El domingo votamos en España.` ✓；Q134 `El lunes hacemos puente en Madrid.` ✓；Q135 `El viernes empieza la jornada 16.` ✓；Q136 `¿A qué hora empieza el escrutinio?` ✓；Q137 `Terça-feira é a festa da Imaculada.` ✓；Q138 `Na segunda-feira fazemos ponte em Madrid.` ✓；Q139 `El escrutinio general es del 4 al 7 de diciembre.` ✓；Q140 `Cada escaño tiene que contar.` ✓；Q141 b / Q142 c / Q143 d / Q144 a（配对与正文一一对应）✓；Q145 A（décimo）✓；Q146 A（cuesta；P8 注“20 euros por billete”）✓；Q147 A（22）✓；Q148 A（mercado）✓；Q149 A（cierra）✓；Q150 ✓（开放写作题，范文 99 词在位）。
- **P8 综合评估复测**（Q93/Q127、Q48/Q124、Q40/Q128、Q51/Q123 等）为 P8 对前版内容的复测，题干相同、选项顺序有别，属综合评估的既定做法，非编号或内容错误，不列为问题。
- **注**：本轮曾用 plain 文本解析 P8 印刷键，比对注册表出现 34 处“不符”——核查后全部为 pdftotext 多栏混排造成的解析伪影（题干说明行、跨栏断句被误认作键），在 `.text.md` P8 节与 P8 卡片上逐条复核后无一属实；`p8.py compare` CLEAN（§十）为权威结论。

---

## 四、全部日期星期核实（`date -d`，Europe/Madrid）

| 日期 | 星期（核实） | 版内写法 | 结论 |
|---|---|---|---|
| 2026-11-29 | 周日 | domingo 29（投票日、Adviento 起始） | ✓ |
| 2026-11-30 | 周一 | （建版日，未印星期） | ✓ |
| 2026-12-01 | 周二 | （Oxford 公布日，未印星期） | ✓ |
| 2026-12-03 | 周四 | jueves 3（RAE 投票） | ✓ |
| 2026-12-04 | 周五 | viernes 4（«Trinidad» 上映） | ✓ |
| 2026-12-06 | 周日 | domingo 6（宪法日、第二支蜡烛） | ✓ |
| 2026-12-07 | 周一 | lunes 7（刊期首日、桥假） | ✓ |
| 2026-12-08 | 周二 | martes 8（Inmaculada、欧冠） | ✓ |
| 2026-12-09 | 周三 | miércoles 9（欧冠） | ✓ |
| 2026-12-10 | 周四 | jueves 10（RAE 新流程预估） | ✓ |
| 2026-12-11 | 周五 | viernes 11（西甲 J16 开赛） | ✓ |
| 2026-12-13 | 周日 | domingo 13（第三支蜡烛） | ✓ |
| 2026-12-14 | 周一 | lunes 14（J16 收官） | ✓ |
| 2026-12-15/16/17 | 二/三/四 | del 15 al 17（国王杯 1/16 决赛） | ✓ |
| 2026-12-22 | 周二 | martes 22（El Gordo） | ✓ |
| 2026-12-23 | 周三 | 23 日（新议会成立；Q89 选项 A“lunes 23”为干扰项，本身即错） | ✓ |

另核：2026-11-21 为周六（马德里灯光点亮日，版内写“sábado 21”）✓；2026-12-05 为周六（桥假“sábado 5”）✓；2026-11-19 为周四（GTA VI 发售，版内未印星期）✓。

---

## 五、事实逐项核实（公开来源新鲜核实＋趋势池）

- **29-N 情景数据（本期自设情景，非外部事实）**：38,728,356 选民 ＝ 35,958,711（国内）＋ 2,769,645（海外）✓；投票 9:00–20:00（加那利 19:00）✓；18:00 投票率 68,2%、比 2023 年同期高约 15 点（趋势池 T-01）✓；Sánchez 致电 Feijóo 祝贺（趋势池 T-01）✓；计票 4–7 日、申诉 4–8 日、9 日裁决、 proclamación 8–16 日、12 月 23 日 10:00 新议会成立——与趋势池日程一致，全期内自洽（P1/P6/P8 同值）。填数轮补入真实赛果前，这些数字均以 TO-FILL 占位，未作实。
- **El Gordo**：周二 22 日 9:00、Teatro Real、2,870M 欧元（较 2025 年 +98M）、205 系列、100,000 号码、1,807 个奖球（1+1+1+2+8+1,794）、décimo 20 欧元、Gordo 400,000 欧元/ décimo、净 328,000 欧元（40,000 免税、超出部分 20% 预扣＝72,000）、全部新球——经 betbrothers / El País Aguilar / adslzone / loteriadenavidad.com.es 多源证实，逐项一致。
- **国王杯**：二轮 1–3 日 28 场单场淘汰、1/16 决赛 15–17 日、四支 Supercopa 球队（Real Madrid、Barcelona、Atlético、Real Sociedad）——Eurosport、mundobetis、betbrothers 证实。
- **西甲 J16**：11–14 日十场（Elche–Sevilla 周五 21:00；Levante–Alavés、Villarreal–Rayo、Málaga–Barcelona 18:30、Betis–Racing 周六；Atlético–Valencia 14:00、Deportivo–Athletic 16:15、Real Sociedad–Getafe 18:30、Real Madrid–Osasuna 21:00 周日；Espanyol–Celta 周一 21:00）——与趋势池（EFE 11 月 23 日通稿口径）一致。
- **欧冠 J6**：周二 8 日 Villarreal–Sabah 18:45、Barcelona–Manchester City 21:00；周三 9 日 Real Betis–Como 18:45、Arsenal–Real Madrid 21:00、PSV–Atlético 21:00；五支西班牙球队、J5 后 Real Madrid 15 分唯一全胜第一、Barcelona 12 分第四——趋势池确认（Sabah、Como 两队初看生僻，确为本季欧冠联赛阶段对阵，非笔误）。
- **GTA VI**：2026 年 11 月 19 日发售（Rockstar/Take-Two 官方口径；Kotaku、decodigo 证实已发售）✓；#gta6 16 日当周 103,8M 浏览、TikTok 西班牙第一——趋势池 T-10。
- **年度词四家全部证实**：Cambridge `human`（2026-11-18 公布）；Collins `mogging`（2026-11-03 公布）；Dictionary.com `maxxing`（2026-10-25 公布）；Oxford 2026 年度词 **`slopaganda`**、四位候选词 doomerism / microdrama / post-literate（OUP 官网 `corp.oup.com/word-of-the-year/`，2026-12-01 公布，多家媒体同日证实）——本版建版日 11 月 30 日时获奖词尚未公布，故只写候选词、不写获奖词，处理正确；Q112 答案（12 月 1 日）不受影响。FundéuRAE 2025 年度词 `arancel`（2025-12-17 公布）。
- **RAE 投票**：周四 3 日秘密投票、Muñoz Machado 续任第三任期须三分之二票、未果则下周（周四 10 日）开启新流程——EFE 通稿（elnuevodia/elfolio 转引）证实；投票结果本身在 12 月 3 日之后，本轮无法、也无需核实。
- **其余事实**（桥假九自治区＋Melilla 名单、马德里灯光 11 月 21 日点亮、37 米/22,2 米、圣诞消费 482,90 欧元、31% 用 AI、DLE 24 版 99,990 词条/约 209,000 义项、10 月 30 日发布、Belén 日期、Grijelmo 12 月 13 日就职、电影上映日）与趋势池一致，未发现出入。

---

## 六、本周金句（P7，8/8 逐字摘自本期正文）

经 print layout 文字层与 SVG 文本双重核实，8 句原文逐字在 P1–P6 正文在场，葡语译文与页码注正确：

1. «El escrutinio general es del 4 al 7 de diciembre.»（P1）✓
2. «La tercera vela se enciende el domingo 13 de diciembre.»（P3）✓
3. «Las nuevas Cortes se constituyen el 23 de diciembre.»（P1）✓
4. «La jornada 16 se juega del viernes 11 al lunes 14 de diciembre.»（P4）✓
5. «El martes 8 es festivo en toda España.»（P2）✓
6. «GTA VI salió el 19 de noviembre de 2026.»（P5）✓
7. «El mercado de la Plaza Mayor abre hasta el 31 de diciembre.»（P2）✓
8. «Leer un resultado es leer también su fecha.»（P6）✓

---

## 七、讲解层与语言质量

- **西班牙语正文冻结**：`freeze.py diff` 对照核心 rc=0；新增 CJK 字符 7（全为全角空格 U+3000 家具分隔符）；新增 Latin 字符串 445（葡语讲解层）；**长西班牙语删除串 0 条**（P1–P8 逐页核查，删除串均为中文讲解层与切分残片）。
- **葡语讲解层**：栏目副标题、词注（`Nota — `）、练习题干说明、P7 专栏讲解、易错诊所说明、金句译文、读者园地说明、下期预告、P8 答案简析全部为葡萄牙语原生撰写；逐页抽查语法正确（如 `Terça-feira é a festa da Imaculada.`、`Na segunda-feira fazemos ponte em Madrid.`、`A maioria absoluta é 176 lugares`、`Depois de quando, o futuro vai para o subjuntivo.`、`Puente é masculino.`）；`Melilha`（Melilla 葡语名）、`presépio`、`barraca`、`contagem oficial` 等译名准确一致。
- **西班牙语拼写/重音/性数**：全文精读未见拼写、重音、性数配合、变位错误；`«he» nunca va con infinitivo`、`La puente es larga → El puente es largo`、`Cuando se sabrá → Cuando se sepa` 三处易错点表述准确；`D'Hondt`、`«Trinidad»` 等专名书写正确（D3 导演归属除外，见 §二）。
- **读者园地**：Marta 来信明确标注为例文（`(ejemplo, escrito por la redacción)`），并注明无真实来信、承诺顺延至 VOL.8——无虚构读者来信问题。
- **图片与出处**：P3 Teatro Real 1853 年 Charles Clifford 照片（PD，Wikimedia Commons）✓；P1 投票箱自绘插图（注明非照片）✓；P7 中世纪手抄本（PD）✓；P8 鹅毛笔（PD，Wikimedia Commons）✓；图注与出处均为西班牙语原文。

---

## 八、`.text.md` 与 PDF 文字层对照

- `.text.md`（1,924 行，47,399 B）逐行通读：标题行 `# 2026-w50-es-pt` 正确；内容顺序与 8 版一致；TO-FILL 22 处；CJK 字符 0 个（仅 100 处全角空格 U+3000 家具分隔符），无中文讲解残留。
- print/web 文字层（plain 与 layout）**逐字节一致**（各 48,457 / 110,156 字节）；token 多重集比对：`.text.md` 独有 token 均为导出栏位拼接残片（如 `2el`、`comunidada2`）与家具词，PDF 独有 token 均为页眉页脚家具（`SEMANÁRIO ESPANHOL VOL.7`、`Página N de 8` 等）与分词残片——无内容词增删。
- P8 印刷键与注册表逐条比对（§三）：除 §三注明的解析伪影外全部一致；`p8.py compare` CLEAN 为权威结论。
- **ABSTRACT.txt**：一行（256 字符）、无 ASCII 双引号、葡萄牙语读者版摘要，含刊名、目标语名、刊期、A2–B2 分级与 150 题，事实只取本期内容；SHA-256 `b1f884d5c6e3e03f62fb992afd85bcdadae32b80adf6d9d5ae95dfd63e03f8f8` 与 KIT 一致。

---

## 九、8 版逐版看图（渲染卡目检）

- **P1**：刊头、头条、结果框 TO-FILL、葡语词注、`LA SEMANA EN CIFRAS` 框题在框内、页脚家具均正常；BREVES 框末行见 §二；Quiz 7–10 在位。
- **P2**：桥日表、葡语练习说明正常；框题溢出见 §二（继承）；「¿SABÍAS QUE…?」框与「LOS DÍAS DE LA SEMANA」表正常；Q11–28 在位。
- **P3**：Teatro Real 照片＋图说、葡语词注正常；D3 见 §二；Q29–46 在位。
- **P4**：赛程表 TO-FILL 保留、葡语练习说明正常；J16 十场表与正文一致；Q47–64 在位。
- **P5**：GTA VI 专栏、TikTok 数据框（`TIKTOK EN CIFRAS　Números` 在框内，未溢出）正常；Q75 题干在位、桥接注意句在位；Q65–82 在位。
- **P6**：计票深读、图表、结果表 TO-FILL 保留正常；176/174 两柱与 1/4/24 天三柱带数字标注（柱长为示意图，见 §十一）；Q83–100 在位。
- **P7**：三级语言专栏、易错诊所（`ERRORES TÍPICOS　Erros` 在框内）、金句葡译（8/8）、读者园地说明、`LA PALABRA　A palavra` 在框内、下期预告正常；Q101–112 在位。
- **P8**：A–H 练习、150 条葡语答案简析、8 个 PÁGINA 分隔、范文 99 词、鹅毛笔图与出处正常；最小字号 10.125pt（≥9.75pt 下限，见 §十）。

---

## 十、机械门禁复跑结果（独立复跑，非轻信构建者／fix2 组输出）

| 门禁 | 复跑结果 | 证据 |
|---|---|---|
| 文件哈希 | print `88cee8ca…`、web `d613b23e…`、`.text.md` `2a6b6814…`、`ABSTRACT.txt` `b1f884d5…` 与 KIT §9 fix2 后实测值逐个一致；尺寸一致 | `sha256sum` |
| freeze 8/8 | rc=0；新增 CJK 7（全 U+3000）、新增 Latin 445（葡语讲解层）；长西班牙语删除串 0 条 | `freeze-pt.json`、`freeze.log` |
| p8.py extract | **150/150**，编号 1–150 连续无缺重 | `p8-extract.log` |
| p8.py compare | **CLEAN**（missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]，翻译题，键本身即译文句子） | `p8-compare.log` |
| occlusion_audit.py | 自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** | `occlusion-pt.json`、`occlusion.log` |
| boxtitle_check.py | rc=0：**0 DEFECT**（30 titles，268 body lines），仅 1 OBSERVE（P2 +102.5px，核心同值继承，见 §二） | `boxtitle.log`、`boxtitle/2026-w50-es-pt.json` |
| spill_sweep.py | **1 SPILL**（P1 BREVES +10.40px），与核心唯一 SPILL 同值同文——核心继承项；其余 80 项均为 OBSERVE（栏目标题等设计位置）；与核心逐项比对**无新增 SPILL、无版内回归**（核心负值而本版正值的 BELOW 项 0 个，计入葡语新串的栏目标题除外，工具均判 OBSERVE） | `spill.log`、`spill/2026-w50-es-pt.json`、`spill-core.log` |
| print/web 文字层一致 | plain 与 layout 均逐字节一致（48,457 / 110,156 字节） | `print-plain.txt`、`web-plain.txt`、`print-layout.txt`、`web-layout.txt` |
| P8 最小字号 | **10.125 pt**（PyMuPDF 实测 print PDF P8 全部 span 最小值；SOP §1.1 下限 9.75 pt；低于 11.25 pt 目标，按 §1.1 步骤 4 放行并记录；与核心同值） | 工具 venv 实测 |
| TO-FILL | 22/22/22/22（SVG / `.text.md` / print / web） | `grep -o` 计数 |
| Q75 | `jugar` 4 处（SVG），`jugando` 0 命中 | §二 |
| C-1 | 旧短语 `el 16 y el 17` 四层 0 命中；新短语 `del 15 al 17` 各层在位（P1 因换行拆为 `del 15 al` + `17.`，与核心 fix1 本身一致） | §二 |
| registry | TOTAL 150，编号 1–150 连续；P8 印刷键与注册表逐条一致（§三） | `registry-p8-check.log` |

---

## 十一、说明与观察（不计入问题数）

- **P7 牛津年度词一句的时态（填数轮可顺带处理，不阻塞）**：P7 B2 栏写「Oxford anuncia la suya el 1 de diciembre」——建版日 11 月 30 日时 12 月 1 日未到，用现在时合理；但本期刊期 12 月 7–13 日，读者读到时公布已发生（本轮核实：2026-12-01 OUP 已公布获奖词为 `slopaganda`，四位候选词与本版所列一致）。事实本身（12 月 1 日公布、四位候选词）无误，Q112 答案（12 月 1 日）不受影响。建议填数轮若补获奖词，顺带把该句改为过去时并补 `slopaganda`；未知则保持原样。本轮不列为问题（西班牙语报刊现在时叙述近期事件属常规用法，且非事实错误）。
- **P6 图表柱长非严格按比例**：同核心 round2 记录——「EL CONGRESO」176/174 两柱与「¿CUÁNDO SE SABE EL RESULTADO?」1/4/24 天三柱均为示意长度，但每柱均带数字标注，Q87 等读图题按标注数字作答，不构成错误，不列为问题。
- **29-N 为本期自设情景**：2026 年 11 月 29 日西班牙提前大选、68,2% 投票率等数字属本期情景设定（趋势池 T-01），非外部可核事实；本轮核实的是其内部一致性（选民总数加法、日期星期、日程自洽）与 TO-FILL 占位未作实。真实赛果属填数轮范围。
- **实时外部事实中**，2026-12-03 RAE 投票结果、2026-12-07–13 刊期内赛果等尚未发生的事件未用公开网络复核——本期建版时（11 月 30 日）这些事件尚未发生，趋势池为核验依据；其结果属于填数轮／下期核对范围，不属于本轮定稿条件。已发生的年度词（Cambridge 11-18、Collins 11-03、Dictionary.com 10-25、Oxford 12-01）已于本轮用公开网络逐项复核，见 §五。
- **核心侧 boxtitle 自检**：核心 P2 同标题在核心自检中为 DEFECT（+102.5px）；本版继承为 OBSERVE（工具按“与核心同值”裁决）。属核心侧遗留，本版按任务书裁决不列为问题。

---

## 十二、结论

**本轮完整全量校对发现 0 个问题：定稿。** 150 题逐题重推全部正确（含已修复的 Q75）；C-1 两处落地正确；西班牙语正文冻结（长删除串 0 条）；讲解层为原生葡萄牙语；全部日期星期经 `date -d` 核实无误；事实逐项公开来源新鲜核实无误（Oxford `slopaganda`、Copa 15–17 日、El Gordo 全套数字、GTA VI 11 月 19 日、RAE 三分之二规则）；金句 8/8 逐字摘自正文；`.text.md` 与 PDF 文字层对照无内容增删；8 版逐版看图无缺陷；全部机械门禁全绿（freeze 8/8、p8 150/150 compare CLEAN、occlusion 0、boxtitle 0 DEFECT、spill 唯一继承项、print/web 文字层一致、P8 最小 10.125pt）。22 处 TO-FILL 为待填数占位，填数轮处理，不阻塞定稿。D3（`Trinidad` 导演归属）按已知裁决由填数轮处理。
