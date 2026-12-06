# 校对记录 Round 2 — 2026-w50-es-it（独立校对，全量）

- 版：2026-w50-es-it（目标语西班牙语，读者语意大利语），刊期 2026-12-07–2026-12-13，VOL.7
- 校对员：独立校对（第 2 轮）；依据 SOP 全文（本地版 commit 1462daca；git fetch 隧道断，以本地版为准）
- 校对时间：2026-12-01（UTC 12:xx–13:xx 区间内完成；以本文件写入为准）
- 校对对象（只读核查，未改任何版文件；未跑 insert.py、未 commit、未 push、未发 Discord；
  未重渲染、未取锁、未 import content*.py）：
  `production/2026-w50/2026-w50-es-it/`（print PDF SHA ab4d528b7178c85de95e2d7ded9745353c6598c4b7f2dd1db6f2fdb88a947321；
  web PDF SHA 81b883321261f4ecdd5dae211c2538a39ecda43e93fc97ee2c90a2c3ce7c73c1；
  `.text.md` SHA 06ca03c72906a3b273786e8f51686b9fa51019bf83b2931ad00db444225349e0；
  三者均与任务简报所给 sync-A 产物一致，与 KIT §9/§11 一致）
- 工作日志与门禁输出：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-it-round2/`
  （`freeze-diff.log`、`p8-extract.log`、`p8-compare.log`、`occlusion.log`、`occlusion-it.json`、
  `boxtitle.log`、`spill.log`、`print.txt`、`web.txt`）

## 结论：未定稿（D3 + BREVES 溢出待填数轮）

本轮全量校对（SOP §8）除两项已知问题外**零新增问题**。两项已知问题（D3 核心级导演归属错、
BREVES 溢出）均已逐项核实存在，属填数轮修，不另派 fix：

1. **D3（核心级，填数轮修）**：P3 正文「el wéstern «Trinidad», de Paz Vega」导演归属错。
   位置：`content34.py:25`、P3 SVG、`2026-w50-es-it.text.md` P3 节、print/web 文字层。
   外部核实：Audiovisual451 / CineConn / Cinerama 等一致——《Trinidad》导演为 Laura Alvea
   与 José F. Ortuño，Paz Vega 饰演母亲 Claudia（主演为 Gabriela Andrada），2026-12-04 上映。
   修法：改为「el wéstern «Trinidad», de Laura Alvea y José F. Ortuño」（填数轮改核心 + 同步各版）。
2. **BREVES 溢出（核心级，填数轮修）**：P1 BREVES 框 LA RAE 简讯末行「Muñoz Machado? (Página 3)」
   基线超出奶油框底 +10.40px。位置：P1 右下 BREVES 框 `(1439.5,1874.0,422.5,416.0)`，框底
   y=2290.0，末行基线 y=2300.4。`spill_sweep.py` 本轮实测 1 SPILL 即此项；P1 卡片目检亦见末行
   骑在奶油框底边上。修法：缩短该简讯或抬高框底（填数轮改核心 + 同步各版）。

其余全部核查通过（§一–§六）。按任务要求，不为 D3 / BREVES 另派 fix。

## 一、已知项逐项核实

| 项 | 核查 | 结果 |
|---|---|---|
| D3 Trinidad | `content34.py:25`、P3 SVG、`.text.md`、双 PDF 文字层 | 「de Paz Vega」在位，确认存在；外部来源确认导演为 Alvea / Ortuño、Paz Vega 为演员 |
| BREVES 溢出 | `spill_sweep.py`（SPILL 计数为准）+ P1 卡片目检 | 1 SPILL：+10.40px「Muñoz Machado? (Página 3)」；目检末行骑框底边，确认存在 |
| C-1 同步 | 源码 + SVG + `.text.md` + 双 PDF 文字层 | 「del 15 al 17」P1/P4 各 1 处；旧串「el 16 y el 17」全版 0 命中 |
| Q75 | P8 SVG、print/web 文字层、`.text.md`、P8 卡片目检 | 「75. jugar — dejar de + infinitivo」在位；`jugando` 全版 0 命中；P5 桥接句「Attenzione: dopo dejar de si usa l'infinito.」在位 |
| round1 定稿 | 本轮为独立重做，非复用 round1 结论 | round1 的 0 问题结论与本轮一致（除两项已知问题外） |

## 二、150 题逐题独立重推

- 编号：p8 extract 150/150，集合恰为 1–150，无缺重；级别 A2 47 / B1 75 / B2 28；
  按版 P1 10、P2–P6 各 18、P7 12、P8 38，与 KIT 一致。
- 登记表答案键 vs P8 印刷答案键：149/150 逐字一致；唯一差异 Q150（写作题，登记表为占位句、
  P8 印「✓」指向范文），属预期表示差异（与 round1 同）。
- P8 印刷答案 vs 核心 P8（`p8.py compare`，§四）：CLEAN，keydiff 仅 [137, 138]（翻译题答案按
  读者语重定向为意大利语，预期差异）。
- 逐题复核（全部 150 题题干、选项、答案、简析均已核对；以下为重推要点，全过）：
  - 填空/变位：Q1–6（7/23/16/22/350/176）、Q11–20（7/8/3/31/diciembre/he votado/has viajado/
    hemos visto/ha encendido/han comprado）、Q34–38（vela/belén/décimo/dos tercios/estreno）、
    Q56–64（más importante/muchísimos/peor/mejor/ha sumado/ha ganado/ha empezado/ha enfrentado/
    ha terminado）、Q70–78（emisora/canción/plantilla/exámenes/puente/jugar/estudiando/cantando/
    viajando）、Q94–100（escrutinio/escaños/mayoría/pacto）、Q101–111（he votado/has viajado/
    hemos visto/visto/belén/villancico/alumbrado/caseta/human/mogging/arancel）全部正确。
  - 选择：Q7–10、Q21–24、Q39–42、Q47–51、Q65–69、Q83–93、Q113–128 选项与正文/事实一致，
    干扰项无第二正确答案（如 Q40 99,990 词条 vs 209,000 义项区分、Q42 «Trinidad» 周五 4 日、
    Q51/Q123 国王杯 1–3 日、Q91 3% 门槛、Q89 干扰项「el lunes 23」本身即错——12 月 23 日是周三）。
  - 配对：Q25–28（c/a/b/d）、Q52–55（b/d/a/c）、Q141–144（b/c/d/a）字母–释义全部正确。
  - 判断：Q29–33、Q79–82 与正文一致（Q30/Q32 为 Falso：El Gordo 22 日非 13 日；
    词典 10 月 30 日非 12 月 3 日；Q80 Falso：«Candy» 是 Rosalía 的，Judeline 唱 «Besito»；
    Q82 Falso：「GTA 6 Car Wash」是洗车视频模板，非赛车游戏）。
  - 造句/改写：Q43–46、Q133–136 语序与标点正确（Q46 间接疑问句保留 cuándo 重音、无问号；
    Q133–136「El domingo votamos en España.」「El lunes hacemos puente en Madrid.」
    「El viernes empieza la jornada 16.」「¿A qué hora empieza el escrutinio?」）。
  - 翻译：Q137「Martedì è l'Immacolata Concezione」、Q138「Lunedì facciamo il ponte a Madrid」、
    Q139「El escrutinio general es del 4 al 7 de diciembre」、
    Q140「Cada escaño tiene que contar」，四句翻译均正确。
  - 对话：Q145–149（décimo / cuesta / 22 / mercado / cierra）全部正确。
  - 阅读：Q129–132（Lucía 周日上午投票、Diego 周一桥假、标题 «Dos ciudades, un puente»）与 C 节
    短文一致。
  - 范文：`MODELO` 实数 99 词（本轮从 `.text.md` 逐词重数 99），在 80–100 词要求内。
- P8 复测（Q40＝Q128、Q93＝Q127、Q83≈Q114、Q48≈Q124、Q125≈Q10）与核心版逐项同数，
  属「la gran prueba」复测设计，非重复出题缺陷（与 round1 同）。

## 三、全量精读（.text.md 1932 行逐行读完 + 8 张卡片逐版目检）

- 西班牙语正文：拼写、重音、性数配合、变位、标点均无问题（D3 除外）；freeze 差分证实正文
  与核心冻结一致（§四）。
- 意大利语讲解层：逐项对照正文核查——
  - 各版 Nota 词表：P2（el puente / trasladar / laborable / la Inmaculada）、P3（la vela /
    la corona / el belén / el sillón / el estreno）、P4（la jornada / la fase liga /
    el pleno de victorias / la eliminatoria / el modesto）、P5（la emisora / la plantilla /
    el lavado de coches / repasar / el modo estudio）所注之词**全部真实出现在当版正文**里，
    释义正确。
  - P7 语法讲解：«he» + 过去分词、«puente» 阳性、日期格式 «el 7 de diciembre»、
    cuando + 将来虚拟式，四条纠错与意大利语说明均正确。
  - P7 本周金句 8 条：逐字与 P1–P6 正文核对一致（P1×2、P2×2、P3×1、P4×1、P5×1、P6×1），
    意大利语译文准确，页码标注正确。
  - P8 每题一句意大利语简析：150 题全部读过，释义与答案一致。
  - 读者园地 Marta 来信：示例信标注（ejemplo、编辑部撰写）与双语披露俱全，承诺顺延 VOL.8，
    与 P7 下期预告（VOL.8）一致。
- 事实与算术（独立重算 + 外部核实，见 §五）：
  - 选民 38,728,356 ＝ 35,958,711 ＋ 2,769,645 ✓；350 席 / 绝对多数 176 / 176＋174＝350 ✓；
    11-29→12-23 共 24 天 ✓；29 日 18:00 投票率 68.2%（外部实测 68.15%，四舍五入一致；
    比 2023 同时刻高约 15 个百分点）✓；Sánchez 致电 Feijóo 祝贺（外部多源证实）✓；
    El Gordo €400,000 扣 20%（€40,000 以上部分）净 €328,000 ✓（20%×360,000＝72,000）。
  - 日期星期（`date -d`，Europe/Madrid）：12-03 周四、12-04 周五、12-05 周六、12-06 周日、
    12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-13 周日、12-14 周一、
    12-16 周三、12-22 周二、12-23 周三、11-29 周日、11-21 周六、11-19 周四、11-16 周一、
    10-25 周日、10-30 周五、11-03 周二、11-18 周三、12-01 周二、12-17 周四、11-27 周五、
    11-26 周四、12-31 周四——文中所有「星期＋日期」组合（RAE 周四 3 日、Dune 周五 4 日、
    宪法日周日 6 日、桥假周一 7 日、Inmaculada 周二 8 日、欧冠周二 8 / 周三 9 日、J16
    周五 11–周一 14、第三支蜡烛周日 13、El Gordo 周二 22、灯光周六 21 日）**全部正确**；
    无星期文字的日期（10-25、10-30、11-03、11-18、12-01、12-17）亦无矛盾。
  - P6 时间线与正文一致：29 NOV 投票、4–7 正式计票、4–8 申诉、9 日裁决、8–16 公布、23 日
    新议会成立、1 月国王磋商；正文胜者表述（Sánchez 致电 Feijóo 祝贺）与 KIT §6 填数一致性
    要求一致，P1/P6 结果框胜者槽位仍为 TO-FILL，待填数。注：外部 29-N 临时席位数字互相矛盾
    （PP 132/133/134），正文不写任何席位数字的做法正确，全部结果槽位待官方正式计票后填入。
- 8 版目检（cards/*.png，1950×2700）：
  P1 头版（BREVES 溢出除外，见结论）、P2 生活、P3 文化（Teatro Real 1853 照片 + PD 署名在位）、
  P4 体育（10 场赛程表）、P5 青年（Q75 页）、P6 深读（350 席图 176/174、24 天图）、P7 精讲、
  P8 答案——均无溢出、重叠、压页脚、细线穿字、栏头出框；页脚「Pagina N di 8」8 版俱全；
  P8 答案区止于页脚线之上，无侵入。P5 中栏下半与 P7 左栏下半留白较大，系栏目题量所致版式留白，
  与核心结构一致，非缺陷。
- TO-FILL：SVG 内 22 处（P1 7、P4 3、P6 12）、`.text.md` 22 处、print/web 文字层各 22 处，
  四处一致；22 处均为填数槽位，原样保留，符合刊期前状态。
- 残留中文扫查：`.text.md` 与 print 文字层可见中文 0（CJK 仅 U+3000 表格分隔符 107 个）；
  P1 SVG 仅有蛾标 `<title>Lucerna 三色蛾</title>`（非渲染元素，核心同款，PDF 文字层 0 汉字）。

## 四、机械门禁（独立重跑，全部通过；BREVES 溢出为已知项，见结论）

| 门禁 | 命令 / 方法 | 结果 |
|---|---|---|
| freeze 差分 | `tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-es/svg --edition-svg production/2026-w50/2026-w50-es-it/svg` | rc=0；8/8 页；新增拉丁串 430（读者语讲解＋答案注释，预期内），新增 CJK 13 个全为 U+3000 表格分隔符；西班牙语正文冻结 |
| p8 extract（本版） | `tools/p8.py extract --p8 …/svg/p8-ejercicios.svg --total 150` | rc=0，150/150 |
| p8 compare | `tools/p8.py compare --core-p8 core-es/svg/p8-ejercicios.svg --edition-p8 …/svg/p8-ejercicios.svg --total 150` | rc=0，**CLEAN**（missing=[]、extra=[]、keydiff=[137, 138]，预期） |
| 几何遮挡审计 | `tools/occlusion_audit.py production/2026-w50/2026-w50-es-it/svg` | 自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** |
| boxtitle 检查 | `tools/boxtitle_check.py production/2026-w50/2026-w50-es-it` | rc=0；31 titles，266 body lines，**0 DEFECT**，1 OBSERVE（P2 标题超框 +102.5px，核心同值，继承；目检该标题干净无重叠，非缺陷） |
| 溢出扫查 | `tools/spill_sweep.py production/2026-w50/2026-w50-es-it` | **1 SPILL**（即已知 BREVES 溢出 +10.40px）、80 OBSERVE（逐项审过：均为框题/图注/邻栏正文等设计内排布，非缺陷） |
| print/web 文字层 | `pdftotext` 双 PDF ＋ PyMuPDF 逐页比对 | 各 48262 字节，逐字节相同；8 页，每页字符数逐页相同 |
| P8 最小字号 | PyMuPDF 取 P8 全部 span | **10.125 pt**（≥ SOP §1.1 下限 9.75 pt，低于 11.25 pt 目标，按 §1.1 步骤 4 放行并记录） |
| 期号 | `production/volumes.json` | 2026-W50 = 7，与 VOL.7 一致 |
| ABSTRACT.txt | 读文件 | 一行意大利语摘要，无 ASCII 双引号，含 150 esercizi 与 A2–B2 |

注：`boxtitle_check.py` 与 `spill_sweep.py` 须以版目录（`production/2026-w50/2026-w50-es-it`）
为参数调用；误传 `svg/` 子目录会报 FileNotFoundError（本轮初次误调即如此，改版目录后正常出结果）。

## 五、事实逐项外部核实

| 事实 | 外部来源 | 结果 |
|---|---|---|
| RAE 12-03 周四秘密投票，Muñoz Machado 需三分之二票连任第三届，否则新程序约 12-10 | EFE via El Nuevo Día / elfolio / El Descomunal | ✓ 全符：周四 3 日、秘密投票、两届已满、两票三分之二、新程序 12 月 10 日 |
| DLE 第 24 版 10-30 发布，99,990 词条、约 209,000 义项 | RAE 官网 / ASALE | ✓ 全符 |
| Álex Grijelmo 12-13 周日就座 | EFE via El Nuevo Día | ✓（silla «o」，就座定于 12 月 13 日） |
| El Gordo：12-22 周二 09:00 Teatro Real、€2,870M（比 2025 多 €98M）、205 系列、每注 €20、Gordo €400,000、净 €328,000、新球（100,000 号码＋1,807 奖） | SELAE 报道多源 | ✓ 全符 |
| 马德里灯光 11-21 点亮、1,400 万＋LED、250＋处、Sol 树约 37 米、Cibeles 冷杉 22.2 米；Plaza Mayor 市场 11-27–12-31、104 摊；Cibeles 冰场 12-13 起 | 市政报道 / 趋势池 T-04（visitmadrid 等） | ✓ 全符（Sol 树「约 35 米、带星近 37 米」，正文「casi 37 metros」一致） |
| Belén del Palacio Real 12-04–01-10；Belén Comunidad de Madrid 11-26–01-06、500＋人物、约 130 m² | 趋势池 T-04/T-05（4umadrid 等） | ✓ |
| 桥假：九个自治区＋梅利利亚挪假至周一 7 日；其余周一上班；Navarra 周四 3 日 San Francisco Javier | 趋势池 T-02（BOE 2026 劳动日历） | ✓（9＋1 地区与 8＋1 地区相加为 17 自治区＋2 自治市，全数对上） |
| 西甲第 16 轮 10 场赛程＋时间（11 日 21:00 Elche–Sevilla … 14 日 21:00 Espanyol–Celta） | EFE / LaLiga 官方赛程 | ✓ 10 场逐场对上 |
| 欧冠第 6 轮 5 支西班牙球队＋时间（Villarreal–Sabah 周二 18:45、Barcelona–Man City 21:00、Betis–Como 周三 18:45、Arsenal–Real Madrid 21:00、PSV–Atlético 21:00） | UEFA 官网 / Eurosport | ✓ 全符；皇马 J5 后 15 分全胜第一、巴萨 12 分第四亦与 J5 赛果一致 |
| 国王杯第 2 轮 12-01–03、28 场单场淘汰、弱队主场；Sestao–Villarreal | RFEF 抽签报道（11 月 23 日抽签） | ✓ 全符（Sestao 为 Copa Federación 冠军、首轮淘汰西班牙人，再遇 Villarreal） |
| 国王杯 32 强 12-15–17（含 4 支超级杯队） | C-1 同步项；32 强窗口与赛程报道一致 | ✓（C-1 已落地，见 §一） |
| GTA VI 2026-11-19 发售；Cocoteo FM（Bad Bunny＋RaiNao 主持），Rosalía «Candy»、Judeline «Besito»、Bb trickz «Malvada» | Rockstar / 游戏媒体 | ✓ 全符（30 首歌单内三首俱在） |
| 年度词：Cambridge «human» 11-18、Collins «mogging» 11-03、Dictionary.com «maxxing» 10-25、Oxford 12-01 公布、候选 doomerism / microdrama / post-literate / slopaganda；FundéuRAE 2025 «arancel» 12-17 公布 | 各词典年度词追踪 / FundéuRAE 官网 | ✓ 全符（注：个别聚合页把 Cambridge 写作 11 月 17 日，多数来源与 Cambridge 报道为 11 月 18 日，正文取 18 日无误） |
| 电影：12-04 周五 Dune 重映、Ray Gunn、Noche de paz 2、Trinidad；12-11 周五 En nombre de otro（Oriol Paulo）、Jasmine & Jambo | 西班牙院线排期 | ✓ 全符（D3 导演归属错除外，见结论；Vengadores: Doomsday 日期未核实，正文未写，处理正确） |
| 圣诞消费：家庭平均 €482.90、31% 用 AI 工具 | 趋势池 T-14（Sensormatic《Navidad 2026》报告，1,000＋西班牙消费者） | ✓（有源） |
| 29-N：投票 9:00–20:00 半岛、加那利 19:00 关门；18:00 投票率 68.2%、比 2023 同时刻高约 15 点；Sánchez 致电 Feijóo 祝贺 | Ministerio del Interior 18:00 进度（68.15%）、El Español 等多源 | ✓（68.15% 四舍五入为 68.2%；致电祝贺多源证实；席位数字各源互斥，正文不写数字正确） |

## 六、观察项（非问题，不阻碍定稿）

1. **版内无 `registry.json`**（与 round1 同）：登记表内容已由 p8 extract（150/150）与逐题
   重推核实为正确；缺文件不影响版面内容。兄弟版均有该文件，如需对齐可由后续同步轮补一份
   （非本轮校对改动范围）。
2. **P2 框题 OBSERVE**（boxtitle_check，+102.5px，核心同值继承）：「EL PUENTE, COMUNIDAD A
   COMUNIDAD」标题墨迹超出其下奶油框右缘；目检标题干净、无重叠、无压字，属框题排布观察项，
   非缺陷。
3. **核心 P8 的 Q137/138 答案键为中文**（与 round1 同）：核心遗留状态；本版已正确重定向为
   意大利语，`p8 compare` CLEAN。非本版问题，记此备查。
4. **P8 复测与 P1–P7 事实重叠**（§二末）：核心同构设计，非缺陷。
5. **Q133 简析「Tempo, verbo dopo」、Q46 简析「indirette.」、P7「«cuando» + futuro:
   il congiuntivo」等个别简析措辞极简**，但意思正确、无歧义，非问题（与 round1 同）。

## 问题清单

- 阻碍级（Blocker）：0 新增；已知 2 项（D3、BREVES 溢出）待填数轮
- 须改级（Major）：0 新增
- 建议级（Minor）：0
- 观察项：见 §六，共 5 项，均非问题

## 门禁结果汇总

freeze rc=0（8/8）· p8 extract 150/150 · p8 compare CLEAN（keydiff=[137,138]）·
occlusion 0 flags（自检 OK）· boxtitle 0 DEFECT / 1 OBSERVE · spill_sweep 1 SPILL（已知 BREVES
溢出）/ 80 OBSERVE · print/web 文字层逐字节相同（48262 字节）· P8 最小字号 10.125 pt ·
TO-FILL 22 处四处一致 · C-1 已落地（旧串 0 命中）· Q75 正确（jugando 0 命中）。
