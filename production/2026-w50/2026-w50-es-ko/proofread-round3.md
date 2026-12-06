# 校对报告 · 第 3 轮 — 2026-w50 西班牙语 × 韩语读者版（es-ko）

- 刊期：2026-12-07–2026-12-13，VOL.7
- 校对员：独立校对员（第 3 轮），2026-12-02（第十五任恢复协调员 2026-12-02 13:23 UTC 派出，补空槽位）
- 校对对象：`production/2026-w50/2026-w50-es-ko/`（print PDF / web PDF / `.text.md` / `ABSTRACT.txt` / 8 张 SVG + 8 张卡片），fix1 + C-1 同步重渲染后版本
- 对照：`production/2026-w50/core-es/`（核心 fix3 重渲染后）
- 依据：`SOP.md` 全文（本地版 commit 1462daca；git fetch 失败、隧道断，以本地 SOP 为准）§8 校对闭环；本轮为全量校对，非抽查，不信任第 1、2 轮的任何结论，逐项重做。
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-ko-round3/r3b/`
  （print.txt / web.txt、freeze-baseline.log、freeze-diff.json/.log、p8-extract.json/.log、
  p8-compare.json/.log、occlusion.json/.log、boxtitle.log、spill.log、r3b-checks.log、core-print.txt 均存于此；
  同目录下的其他文件属 2026-12-01 13:43 的上一份 round3 尝试，本轮未引用其任何结论，全部门禁与事实均为本轮独立重跑、重新检索）
- **结论：未定稿（D3 + BREVES 溢出，填数轮修）。** 除两项核心级问题（D3 导演归属错、BREVES 溢出）
  外，本轮**零新增问题**。按 SOP §8 循环规则：两项均为核心继承缺陷，须由填数轮在核心侧修、
  fan-out 同步后整期重渲染，再做第 4 轮全量校对，直到一整轮零问题才算定稿。

## 一、问题清单（2 项，均为核心级、填数轮修）

### D3（核心级）— P3 正文《Trinidad》导演归属错：写成 Paz Vega，实为 Laura Alvea 与 José F. Ortuño

- **页码**：P3 第 2 栏正文（core-es `content34.py:25`；本版同句）。
- **原文引用**（P3 正文，`.text.md`；print/web 文字层各 1 命中，一致）：
  > `el wéstern «Trinidad», de Paz Vega.`
- **证据（本轮外部核实，多源一致，2026-12-02 新检索）**：
  1. Audiovisual451（ISII Group 通稿）：「'Trinidad', un western … dirigido por Laura Alvea y José Ortuño」；
     「El reparto … encabezado por Paz Vega, Milena Smit, Gabriela Andrada y Karla Sofía Gascón」。
  2. cineconn.es：「Dirección: Laura Alvea, José F. Ortuño」「Reparto: Gabriela Andrada, Karla Sofía Gascón,
     Paz Vega, Sofía Allepuz, Milena Smit…」；上映日 2026-12-04。
  3. cinerama.es：「dirigido por José Ortuño y Laura Alvea… Paz Vega, en modo comedia, interpreta a la
     madre de la joven Trinidad」；diariodia.es 与 rinconfriki.es 同样记导演为 José Ortuño 与 Laura Alvea。
  - 结论：Paz Vega 是演员（饰演主角 Trinidad 的母亲），不是导演；导演为 Laura Alvea 与 José F. Ortuño。
    原文「de Paz Vega」事实错误。
- **来源**：核心同款句子（core-es `content34.py:25` 同行、核心 print 文字层同句 1 命中），系核心继承缺陷，
  非 ko 版引入。本版 Q42（42. B — 《Trinidad》12 月 4 日金요일 개봉）本身无误：cineconn 载上映日
  2026-12-04（周五），与答案一致；错的只是导演归属这一分句。
- **修复建议**：改为 `el wéstern «Trinidad», de Laura Alvea y José F. Ortuño.`（核心侧修，全部 fan-out
  同步；重排后复核 P3 第 2 栏行数与下方版式）。填数轮修。

### BREVES 溢出（核心级）— P1 BREVES 框 LA RAE 简讯末行基线超出奶油框底 +10.40px

- **页码**：P1 右栏 BREVES 框内 LA RAE 简讯末行。
- **原文引用**（该行全文）：
  > `Muñoz Machado? (Página 3)`
- **证据（三重独立验证，一致；本轮全部重做）**：
  1. **`tools/spill_sweep.py`（本轮重跑）**：`29 boxes, 158 candidates, 1 SPILL, 157 OBSERVE`；
     唯一 SPILL 即此行——`P1 box=(1439.5,1874.0,422.5,416.0) bottom=2290.0`，
     `BELOW +10.40px x=1461.5 y=2300.4 [SPILL] 'Muñoz Machado? (Página 3)'`。
     框底 2290 经 SVG 核实：`<rect x="1439.5" y="1874" width="422.5" height="416"`。
  2. **PDF 文字层**（本轮 PyMuPDF）：该行 bbox 下缘 2305.7px，框底 2290.0px，超出约 15.7px（含字形下延）。
  3. **像素实测**（cards/p1-portada.png，x=1461–1862 列扫描）：y=2286–2304 连续有墨迹
     （y=2300 仍有 6 像素、y=2304 仍有 4 像素），框底 y=2290 之下确有字形；y=2312 的整行墨迹为页脚线。
  4. **卡片目检**：P1 全图可见该行贴在 BREVES 框底缘之下，与框内文字脱离。
- **来源**：核心同款元素（core-es P1 BREVES 同框同行），系核心继承缺陷；本版 fix1 未动此框。
  其余 42 处 BELOW 均为 [observe]，本轮逐条过目：框题、图注、下节标题、图片说明等，未见第二处 SPILL。
- **修复建议**：缩短 LA RAE 简讯（如删「(Página 3)」或重断行）使末行基线回到 2290 以内，
  或加高 BREVES 框；核心侧修，全部 fan-out 同步。填数轮修。

## 二、fix1（round2 M1 + m1）复核——两处均已落地（五层核实）

| 项 | 源码 | SVG | .text.md | print 文字层 | web 文字层 | 几何实测 |
|---|---|---|---|---|---|---|
| M1（P1 第 4 栏韩语说明行） | `content12.py:94` 已为 `다섯 가지 핵심: 숫자 조작 없이, 결과는 이번 호에.` | 按词拆为多个 `<text>` 元素（D5 渲染特性），`다섯`/`조작` 各在位；`지어내` 0 命中 | 导出器按词拆行（L139–143），`숫자 조작` 片段在位；`지어내` 0 命中 | `숫자 조작` 1 命中；`지어내` 0 | 同 print | PyMuPDF span：句号 `.` 右缘 **1845.0px**（改前 1897.5px），末词 span 右缘 1840.3px；均收进 1862 框内，余量 17px ✓ |
| m1（P3 图注首行） | `content34.py:40` wrap 宽 CW-8 已落地 | 图注 3 行重断行在位 | L1/L2 全文在位 | L1 右缘 **1795.2px**、L2 **1845.7px**、credit 行 1819.4px，全部收进 1862 栏内 ✓ | 同 print | 卡片目检：`Charles` 的 `s` 不再探出照片右缘，图注三行齐整 ✓ |

- 旧文 `지어내`：源码 / SVG / `.text.md` / print / web 五层均为 **0 命中** ✓。
- 注：核心 P3 同款图注仍超框 4.9px（FIX1-LOG 已列入填数轮核心修复清单），核心文件本轮未动。

## 三、C-1「del 15 al 17」五层核实——全部在位

| 层 | P1 BREVES | P4 正文 | 旧串（15 al 16 / 15 al 18 / el 16 y el 17） |
|---|---|---|---|
| 源码 | `content12.py:145`：`Los dieciseisavos, del 15 al 17.` ✓ | `content34.py:132`：`Los dieciseisavos son del 15 al 17 de diciembre` ✓（注：brief 所称 :126，实测为 :132） | 0 命中 |
| SVG | `del 15 al` 1 处（栏宽折行，次行 `17.`） | `del 15 al 17` 整串 1 处 | 0 命中 |
| `.text.md` | `del 15 al` + 次行 `17.` | `del 15 al 17` 1 处 | 0 命中 |
| print 文字层 | `del 15 al` 计 1 | `del 15 al 17` 计 1 | 0 命中 |
| web 文字层 | 同 print | 同 print | 0 命中 |

- 与 RFEF 赛程（dieciseisavos 12 月 15–17 日）一致；三产物 SHA 与 KIT §9 逐字一致（见 §五.1）。

## 四、150 题逐题重推结果（150/150 核实，无其他错误）

- 方法：以 P1–P7 练习题干（`.text.md` 全文 2,652 行 + SVG）为源，逐题独立推导正确答案，
  再与 `p8.py extract` 解析出的 P8 印刷键逐一对照；不采信第 1、2 轮的任何单题结论。
- 题量：TOTAL 150；按版 P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38；
  按级别 A2 47 / B1 75 / B2 28（与 KIT 一致）。
- `tools/p8.py extract`：本版 P8 **150/150**（编号 1–150 连续无缺重）。
- `tools/p8.py compare`（vs 本轮重建的核心 baseline P8）：**CLEAN**（missing=[]、extra_count=0、
  uncertain=[]、keydiff=[137, 138]）。
- keydiff [137, 138] 已逐题核实，**重定向正确**：
  - 137. `El martes es la Inmaculada. → ___`，答案 `화요일은 성모 무염시태 대축일이다.`（译法正确）
  - 138. `El lunes hacemos puente en Madrid. → ___`，答案 `월요일에는 마드리드에서 연휴를 보낸다.`
    （`hacemos puente` = 连休，译法正确）
- 逐题重推要点（除 D3 关联的 Q42 题干分句外，全部与印刷键一致；Q42 答案 B 本身正确，见 §一 D3）：
  - P1（1–10）：填空 7 / 23 / 16 / 22 / 350 / 176 均与正文数字逐字对应；快问 7.C / 8.B / 9.A / 10.B 均与正文一致。
  - P2（11–28）：日期填空 7 / 8 / 3 / 31 / diciembre；现在完成时 he votado / has viajado / hemos visto / ha encendido / han comprado（ver→visto 不规则正确）；选择 21.B / 22.A / 23.C（5–8 日共 4 天）/ 24.B；配对 25.c / 26.a / 27.b / 28.d 全部贴合词义。
  - P3（29–46）：判断 29.V / 30.F（22 日非 13 日）/ 31.V / 32.F（10 月 30 日非 12 月 3 日）/ 33.V；词填 vela / belén / décimo / sillón / estreno；39.B / 40.B（99,990 条目，209,000 为义项数）/ 41.C（三分之二）/ 42.B（《Trinidad》周五 4 日）；造句 43/44/45 语序正确；46. 间接疑问句 `Todos preguntan cuándo se enciende la vela.`（cuándo 保留重音）正确。
  - P4（47–64）：选择 47.A / 48.B（18:30）/ 49.C（21:00）/ 50.B（8–9 日）/ 51.A；配对 52.b / 53.d / 54.a / 55.c；比较级 más importante / muchísimos / peor / mejor；现在完成时改写 60–64（ha sumado / ha ganado / ha empezado / ha enfrentado / ha terminado）变位正确。
  - P5（65–82）：65.A（103,8 M）/ 66.C（19 日）/ 67.B（«Candy»）/ 68.C（Bad Bunny y RaiNao）/ 69.B；词填 emisora / canción / plantilla / exámenes（examen→复数）/ puente；动名词 76. estudiando / 77. cantando / 78. viajando（estar + 动名词正确）；判断 79.V / 80.F（«Candy» 是 Rosalía 的）/ 81.V / 82.F（非赛车游戏）。
  - P6（83–100）：83.B（176）/ 84.A（350）/ 85.C / 86.B（4 天）/ 87.C（29 日→23 日共 24 天）/ 88.B / 89.B / 90.A / 91.C（3%）/ 92.B / 93.B（68,2%）/ 94.A（约 15 点）/ 95.C / 96.B；词填 escrutinio / escaños / mayoría / pacto。
  - P7（101–112）：101. He votado / 102. has viajado / 103. hemos visto / 104.B（visto）/ 105. belén / 106. villancico / 107. alumbrado / 108.B / 109. human / 110. mogging / 111. arancel / 112.B（12 月 1 日）。
  - P8（113–150）：113.A / 114.B / 115.A / 116.B / 117.A / 118.B（12 月 6 日周日）/ 119.A / 120.A / 121.A / 122.B / 123.A / 124.C / 125.B / 126.C / 127.B / 128.C；阅读 129.A（Lucía）/ 130.B / 131.A / 132.B；造句 133–136 语序与标点正确；翻译 139. `El escrutinio general es del 4 al 7 de diciembre.` / 140. `Cada escaño tiene que contar.`（tener que 正确）；配对 141.b / 142.c / 143.d / 144.a；对话 145.A / 146.A / 147.A / 148.A / 149.A；150. 写作题为开放题，P8 印 `✓` 指范文在 H 区。
- 范文：P8 H 区范文 `Mi puente de diciembre`，本轮从 print 文字层独立数出 **99 词**（80–100 词要求内），
  内容含 lunes 7、martes 8、domingo 13，与题干要求一致。
- 第 62 题：keycheck 解析伪报（答案折行续行）本轮确认仍为伪报：
  `p8.py` 计为 150/150，P8 印刷键 `La segunda ronda de la Copa ha empezado el 1 de diciembre.` 完整在位。非真实缺失。

## 五、已核实通过的项目（本轮全量核对，无问题）

### 1. 构建产物与 KIT §9 一致（三产物 SHA 实测）
- print PDF `La-Lucerna-VOL7-es-ko.pdf`：3,936,769 B，
  SHA-256 `c034c6fd35e9d8f96f428ef3d2967d1fff1dd1962a43ae2349583d1106d93031` ✓
- web PDF `La-Lucerna-VOL7-es-ko-web.pdf`：672,815 B，
  SHA-256 `d45eb37b6ea1f653c05e9fad00887cccae04aed099d990047c4a32d3f677ffc0` ✓
- `.text.md`：49,427 B，2,652 行，首行 `# 2026-w50-es-ko`，
  SHA-256 `ab66e631ee70c0d39ce2e31588bf73a1981accad450aa8bbfe59f97ebe9868b8` ✓
- 校对全程未改动任何版面文件（只读校对）。

### 2. 目标语正文冻结（西班牙语一字不差）
- 独立跑 `tools/freeze.py diff`（fix3 核心 SVG vs 本版 SVG）：rc=0；
  新增 CJK 3,404 字为韩语讲解层，新增拉丁串 96 条为读者语讲解＋答案注释，均在预期内。
- 独立跑 `tools/freeze.py baseline`（核心代码重跑）：**8/8 SVGs byte-identical**，
  核心已发 SVG 在重跑前后哈希不变。
- 移除串逐项核查：长于 30 字符的移除串共 12 条——P1 1 条（韩语讲解中引用的西语词重排碎片
  `4–7 — diciembre: el escrutinio general`）、P3 2 条（本次 m1 断行重排，
  `El Teatro Real en 1853, fotografiado por Charles` / `Clifford. Hoy, el sorteo de El Gordo se celebra`，
  词句一字未变）、P8 9 条（答案重编号与 137/138 翻译题重定向所致，如
  `75. jugar — dejar de + infinitivo`→韩语注释）；**无一条西班牙语正文句被移除**。
- 金句 8/8：正文各 1 次＋P7 各 1 次，逐字一致；所注页码逐条核对无误
  （escrutinio P1、Cortes P1、martes 8 P2、mercado P2、tercera vela P3、jornada 16 P4、
  GTA VI P5、leer un resultado P6）。
- P8 level 芯片数与核心一致：A2 11 / B1 21 / B2 3。

### 3. 韩语讲解层
- 全文 2,652 行逐版精读：讲解层（栏名、题型名、练习说明、词汇注释、语法点、易错诊所、
  金句译注、读者园地说明、下期预告、答案简析）均为韩语原生重写，准确通顺，
  未见机翻痕迹；术语统一（`el escrutinio general` = 공식 개표、`hacer puente` = 연휴、
  `la Inmaculada` = 성모 무염시태 대축일、`el décimo` = 복권 10분의 1장）。
- 金句韩语译注 8 条逐条核对，译文准确。
- 中文残留：全版 SVG `<text>` 元素内汉字 **0 个**；`.text.md` 汉字 **0 个**。
  （P1 三色蛾 SVG `<title>` 元数据内 `三色蛾` 3 字不可见，与核心同文。）
- 注释的词均真实出现在正文里：逐版抽查词表均在场。
- ABSTRACT.txt：一行韩语摘要，无 ASCII 双引号，内容为本期真实主题（11-29 选举正式结果、
  12 月连休、El Gordo、欧冠与 GTA VI、150 题与全部答案）✓。

### 4. 西班牙语正文与事实（逐项外部核实，本轮新检索为主）
- 拼写、重音、性数配合、变位、标点逐版核对，无误。
- 日期/星期全部用 `date -d`（Europe/Madrid）独立核实：11-16 周一、11-19 周四、11-21 周六、
  11-29 周日、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、
  12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-22 周二、
  12-23 周三——与正文写法一致。
- **大选（本轮新检索，多源）**：La Moncloa 10 月 5 日内阁会议纪要与 BOE 10 月 6 日
  Real Decreto 806/2026：解散议会、11 月 29 日周日大选、竞选 11 月 13–27 日、
  新议会 12 月 23 日 10:00 组成；INE 选民总数 38,728,356 = 35,958,711 + 2,769,645 ✓；
  投票 9:00–20:00、加那利至 19:00 ✓。临时计票（99%+ 已计票，多源一致）：
  PP 胜选 132 席（32.5%）、PSOE 116、Vox 52；PP+Vox 184 席，超 176 绝对多数 8 席；
  Sánchez 已致电 Feijóo 祝贺（superdeporte 载「ha llamado a Alberto Núñez Feijóo para
  felicitarle por su victoria」）——P6 正文胜者句与临时计票相符 ✓。
  **官方最终结果尚未产生**：escrutinio general 为 12 月 4–7 日，今日（12-02）尚未开始；
  本版 22 处 TO-FILL 原样保留、未预写任何最终数字，正确。填数轮须待 12 月 4–7 日官方最终
  结果（JEC / Interior）出炉后填入，并复核与 P6 胜者句的一致性（注：个别媒体标题写 PP 134 席，
  与正文 132 席的临时计票口径不同，填数只认 JEC / Interior 最终公布）。
- 18:00 参与率 68,2%（最终参与率约 79.5%，与 18:00 时点数不矛盾）、较 2023 同一时段高约 15 点 ✓；
  350 席 = 176 + 174 ✓；11-29→12-23 共 24 天 ✓。
- El Gordo：2,870 百万欧元、205 series、100,000 个号码、1,807 个奖、每注 20 欧元、
  头奖 400,000 欧元、净得 328,000 欧元（40,000 以上部分扣 20%：400,000 − 72,000）✓；
  2026 年全部摇奖球换新 ✓。
- RAE：12 月 3 日周四秘密投票、Muñoz Machado 连任第三任期须三分之二票、未过则新程序约 12 月 10 日 ✓；
  Álex Grijelmo 12 月 13 日就任 o 席 ✓；DLE 第 24 版 10 月 30 日发布、99,990 条目、约 209,000 义项 ✓；
  新词 «turistificación»«basuraleza»«influencer» ✓。
- 年度词汇：Cambridge «human» 11 月 18 日、Collins «mogging» 11 月 3 日、Dictionary.com «maxxing»
  10 月 25 日、Oxford 候选 doomerism / microdrama / post-literate / slopaganda、12 月 1 日公布 ✓；
  FundéuRAE 2025 年 «arancel»、2025 年 12 月 17 日公布 ✓。
- 体育：欧冠第 6 轮 12 月 8–9 日全部对阵与时间核实无误（Villarreal–Sabah 周二 18:45、
  Barça–Man City 周二 21:00、Betis–Como 周三 18:45、Arsenal–Real Madrid 周三 21:00、
  PSV–Atlético 周三）✓；第 5 轮后皇马唯一全胜 15 分第一、巴萨 12 分第四 ✓；
  西甲第 16 轮 10 场对阵与时间逐场核实无误（Elche–Sevilla 周五 21:00、Málaga–Barça 周六 18:30、
  Real Madrid–Osasuna 周日 21:00、Espanyol–Celta 周一 21:00 等）✓；
  国王杯第二轮 12 月 1–3 日、28 场单场淘汰、Sestao–Villarreal 周三 21:00、
  dieciseisavos 12 月 15–17 日、四支超级杯球队（Real Madrid、Barcelona、Atlético、Real Sociedad）✓。
- 十二月桥：周一 7 日休假的 9 个自治区 + Melilla 名单与 BOE 逐一一致
  （Andalucía、Aragón、Asturias、Cantabria、Castilla y León、Extremadura、Madrid、Murcia、La Rioja
  + Melilla；其余地区 + Ceuta 周一上班）✓；Navarra 12 月 3 日 San Francisco Javier ✓；
  桥期 12 月 5–8 日共 4 天 ✓。
- 马德里圣诞：灯光 11 月 21 日周六点亮、超 1,400 万 LED 灯泡、250 余处 ✓；
  Sol 圣诞树近 37 米、Cibeles 冷杉 22.2 米 ✓；Plaza Mayor 市场至 12 月 31 日 ✓；
  Palacio Real 马槽 12 月 4 日–1 月 10 日、Comunidad de Madrid 马槽 11 月 26 日–1 月 6 日、
  500 余人物、128 平方米（「近 130 平方米」）✓。
- 电影：12 月 4 日周五《Dune》《Dune: Parte Dos》重映、《Ray Gunn》《Noche de paz 2》《Trinidad》上映 ✓；
  12 月 11 日《En nombre de otro》（Oriol Paulo）、动画《Jasmine & Jambo》✓。
- GTA VI：2026 年 11 月 19 日发售 ✓；Cocoteo FM 由 Bad Bunny（El Martillo）与 RaiNao（La Gata）主持，
  Rosalía «Candy»、Judeline «Besito»、Bb trickz «Malvada» ✓。
- TO-FILL **22 处原样保留**，SVG / `.text.md` / print 与 web PDF 文字层四处计数一致
  （P1 7 处、P4 3 处、P6 12 处）；未预写任何选举正式结果。
- P6 正文胜者表述（Sánchez 致电 Feijóo 祝贺）与核心一致，且与 29-N 临时计票结果
  （PP 胜选）相符；正文零席位数字（红线遵守）。

### 5. 版面（8 版卡片逐张目检）
- P1–P8 逐张看过（除 §一两处核心级问题外）：无其他溢出、无重叠、无压页脚、无细线穿字；
  页脚 `제 N 면／총 8 면` 完整；TO-FILL 框完整；图片（P1 投票箱线描、P3 1853 年 Teatro Real 照片及 PD 署名、
  P7 祈祷书、P8 天鹅钢笔）与出处齐全。
- P8 答案最小字号 PyMuPDF 实测 **10.125 pt**（≥ SOP §1.1 下限 9.75 pt）✓。

### 6. 几何审计与文字层
- 独立跑 `tools/occlusion_audit.py`：自检 OK（6 类 planted 全部触发，clean controls 静默），
  **0 flags** ✓。（注：该审计不判奶油框底部溢出，故 BREVES 溢出不在其检查范围内——
  由 §七的 spill_sweep 裁定。）
- `tools/boxtitle_check.py`：40 titles / 536 body lines，**0 DEFECT，1 OBSERVE**
  （P2 框题 `EL PUENTE, COMUNIDAD A COMUNIDAD` +102.5px，核心同款，见 §六.3）。
- `tools/spill_sweep.py`：29 boxes / 158 candidates，**1 SPILL**（即 §一 BREVES 溢出），157 OBSERVE。
- print / web PDF 文字层：`pdftotext` 各 **49,874 字节，逐字节一致**；
  PyMuPDF 位置排序后逐页比对，8 页全部相同；均为 8 页 ✓。
  字体：Newsreader / Noto Sans CJK KR / Noto Serif CJK KR / UnifrakturMaguntia ✓。
- 右缘全扫（PyMuPDF span bbox，阈值 1862.5px）：3 个候选，逐一像素裁定——
  P1 刊头日期 `2026` 墨迹至 1865px（核心同款刊头家具，见 §六.1）、P1 Q10 行 span 右缘 1862.8px
  但像素扫描 y=2380–2580 在 x>1862 无墨迹（advance 余量，非溢出）、
  P8 行 span 右缘 1862.8px 但全页像素扫描 x>1862 零墨迹；均非溢出。

## 六、观察项（不计问题）

1. **P1 刊头日期墨迹至 1865px**：span bbox 右缘 1865.6px，卡片像素实测墨迹最右 1865px，
   超内容缘 1862 约 3px。裁定为观察项：与核心 es（同 bbox 1865.6px）及 fr、it 核心完全同款，
   属全周共用的刊头家具几何；距纸边 85px，无裁切、无重叠。
2. **P8 范文行墨迹恰触内容右缘**（x=1862，0px）：贴边但未出框，不列为问题；重排时可顺带留 1–2px 余量。
3. **P2 框题 `EL PUENTE, COMUNIDAD A COMUNIDAD` +102.5px**：boxtitle_check OBSERVE，
   核心同款（+102.5px），按 STRADDLE 规则为继承观察项，非本版缺陷。
4. **P2 / P5 / P6 / P7 中部留白带**：与第 1、2 轮观察项相同（与核心同版式；SOP 未规定填满率，不阻塞）。
5. **P6 胜者句与填数的一致性**：P6 正文「Sánchez 致电 Feijóo 祝贺」写的是临时计票已知的胜选事实，
   与 29-N 临时结果相符（本轮新检索确认）；P1/P6 结果框仍为 TO-FILL。填数轮填入官方最终数字时
   须复核此句与 [TO-FILL] 数字无矛盾（如官方最终席位与「胜选」表述一致），且只认 JEC / Interior
   最终公布（个别媒体标题的 PP 134 席与正文 132 席口径不一，不可直接采用）。
6. **Dictionary.com «maxxing» 公布日**：正文写 10 月 25 日；二手来源有 25 日与 26 日两种写法，
   本版写法有来源支撑，不列为问题。
7. **趋势快照类数字无法事后重验**：TikTok 标签浏览量（#gta6 103.8M / #huelga 96.6M / #mercadona 85.3M）、
   圣诞消费调查（482.90 欧元、31% 用 AI 工具）为核心采编时的趋势池快照数据，无公开回溯口径；
   本轮核对了其内部一致性（与题干、答案键一致），未发现矛盾；不列为问题。
8. **`tools/gates.py` 不适用于本版**：该脚本硬编码 W47 nl，无法对 W50 es-ko 运行；本轮已用其等价单项门禁
   逐项覆盖（freeze diff / baseline、p8 extract / compare、occlusion、boxtitle、spill_sweep、
   print-web 文字层、P8 字号、TO-FILL、右缘扫查），不缺项。
9. **KIT §1 历史值**：KIT §7 仍列 C-1 同步前旧渲染值（print 3,936,088 B 等）为历史记录，
   §9 产物表为当前值且与实测一致；不属版面问题，定稿时可顺手统一。

## 七、门禁结果汇总

| 门禁 | 本轮独立重跑结果 |
|---|---|
| freeze.py baseline（核心代码重跑） | 8/8 byte-identical；核心 SVG 重跑前后不变 |
| freeze.py diff（fix3 核心 vs 本版） | rc=0；新增 CJK 3,404 字（韩语讲解层），新增拉丁串 96 条（预期内）；移除长串 12 条逐项核实，无西班牙语正文句 |
| p8.py extract | 150/150 |
| p8.py compare（vs 本轮重建核心 baseline P8） | CLEAN；keydiff=[137, 138]（翻译题重定向，预期） |
| occlusion_audit.py | 自检 OK，0 flags |
| boxtitle_check.py | 0 DEFECT，1 OBSERVE（核心同款） |
| spill_sweep.py | **1 SPILL**（P1 BREVES，+10.40px；见 §一），157 OBSERVE 逐条过目无第二处 |
| print/web 文字层 | pdftotext 各 49,874 B 逐字节一致；PyMuPDF 逐页相同（8/8） |
| P8 最小字号 | 10.125 pt（≥ 9.75 pt） |
| TO-FILL | SVG / .text.md / print / web = 22 / 22 / 22 / 22 |
| Q75 `jugando` 命中 | SVG / .text.md / print / web = 0 / 0 / 0 / 0；P8 印刷键 `75. jugar — dejar de + 부정사` ✓ |
| C-1「del 15 al 17」 | 源码 / SVG / .text.md / print / web 五层在位；旧串五层 0 命中 |
| fix1 M1/m1 | 五层落地（见 §二）；旧文 `지어내` 五层 0 残留；M1 句号右缘 1845.0px，m1 图注 L1 1795.2px / L2 1845.7px |
| 右缘扫查（PyMuPDF + 像素） | 3 候选逐一裁定：无溢出（§五.6、§六.1–2） |
| 构建产物哈希 | 与 KIT §9 逐一一致（print c034c6fd…、web d45eb37b…、.text.md ab66e631…） |
| 8 卡目检 | P1–P8 全看过；除 §一两项外无溢出/重叠/压页脚 |

## 八、修复后要求

1. 填数轮修 D3（P3 «Trinidad» 导演改为 Laura Alvea 与 José F. Ortuño）与 BREVES 溢出
   （P1 LA RAE 简讯末行收进奶油框底 2290 以内），核心侧修、全部 fan-out 同步，整期重渲染。
2. 填数时（12 月 4–7 日官方最终结果出炉后）复核 P6 胜者句与官方最终数字的一致性（见 §六.5），
   只认 JEC / Interior 最终公布。
3. 按 SOP §8 循环规则，从头再做第 4 轮全量校对（不得只复核两处），直到一整轮零问题才算定稿。
4. 本报告不改源码、不重渲染、不 commit、不 push、不发 Discord、不跑 insert.py、不取渲染锁——
   修复工作由构建方/协调员执行。
