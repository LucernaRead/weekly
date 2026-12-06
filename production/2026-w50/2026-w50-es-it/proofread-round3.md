# 校对记录 Round 3 — 2026-w50-es-it（独立校对，全量）

結論：定稿 (FINAL)

- 版：2026-w50-es-it（目标语西班牙语，读者语意大利语），刊期 2026-12-07–2026-12-13，VOL.7
- 校对员：独立校对（第 3 轮）；依据 SOP 全文（本地版；§8 proofread-until-zero）
- 校对时间：2026-12-06（UTC）
- 校对对象（只读核查，未改任何版文件；未跑 insert.py、未 commit、未 push、未发 Discord；
  未重渲染、未取锁、未 import content*.py）：
  `production/2026-w50/2026-w50-es-it/`（print PDF SHA f62d6ffe9e78bfbd52d058ca8ce05f60a01caeec1314d10339292ff7ca6c263c，
  2,091,767 B；web PDF SHA 8b03f0ae9776dcb8e2e8e1ad5ae7a2ad32e0bce1d1edc1a83b868d2696af993b，
  396,885 B；`.text.md` SHA 9b462dd79a9dda2058434e3828121bd35563eeeaeebf8069639601c9f2ea7045，
  47,530 B；三者均与任务简报所给值逐字节一致，与 KIT §9/§13 一致）
- 工作日志与门禁输出：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-it-round3/`
  （`freeze-diff.log`、`p8-extract.log`、`p8-compare.log`、`occlusion.log`、`occlusion-it.json`、
  `boxtitle.log`、`spill.log`、`print.txt`、`web.txt`、`p8-font.log`）

## 定稿范围（重要）

本轮定稿的是**填数前版本（PRE-FILL）**：29-N 官方最终结果尚未出炉（内政部官方门户仍为
临时计票 99.99%，正式计票 12-04–07 进行中），P1/P6 共 19 处 TO-FILL 与 LaLiga 第 16 轮
2 处 TO-FILL（12-11–14，未来赛程）合计 21 处原样保留，待填数。**TO-FILL 填数并重渲染后，
须再做完整一轮全量校对**（与 es-zh-cn round1 定稿口径一致）。本轮结论只覆盖填数前产品。

## 一、本轮改动项逐项核实（Dec 6 同步）

| 项 | 核查 | 结果 |
|---|---|---|
| Copa R2 填数 | `content34.py:167`、P4 SVG、`.text.md`、双 PDF 文字层 | 新句「seis equipos de Primera caen: Levante, Racing, Elche, Rayo, Celta y Getafe, ante Antequera, Reus, Cartagena, Europa, Arosa y Real Ávila (fuente: RFEF)」四处各 1 处；旧槽位 0 命中；P4 卡片目检：注脚两行止于练习区分隔线之上，无溢出 |
| Copa R2 事实 | Eurosport 逐场赛果 + EFE（7 队出局通稿） | ✓ 全符：Reus 3-1 Racing、Antequera 2-0 Levante、Cartagena 4-3 Elche（加时）、Europa 4-4 Rayo（点球 4-3）、Arosa 1-0 Celta、Real Ávila 1-0 Getafe；六队均为第 2 轮出局（Espanyol 第 1 轮出局，正确未列入）；28 场、1–3 日亦符 |
| D3 Trinidad | 源码 + SVG + `.text.md` + 双 PDF 文字层 + 外部 | 「de Laura Alvea y José F. Ortuño」在位，「de Paz Vega」0 命中；FilaSiete / Cinemagavia / espinof 等一致：导演 Alvea / Ortuño，Paz Vega 饰母亲，12-04 上映 ✓ |
| D4 RAE | 源码 + SVG + `.text.md` + 双 PDF 文字层 + 外部 | 「no se presenta a la reelección」「segunda votación entre Inés Fernández-Ordóñez y Juan Luis Cebrián」「El jueves 10, nuevo director. (Página 3)」在位，7 处旧串 0 命中；Letralia / EFE 系报道证实：Muñoz Machado 12-01 宣布不连任、12-03 首轮秘密投票无人过半、12-10 两人第二轮 ✓ |
| BREVES 溢出 | `spill_sweep.py`（0 SPILL）+ P1 卡片目检 | LA RAE 简讯「El jueves 10, nuevo director. (Página 3)」完全在奶油框内，末行不骑框底边；round2 的 +10.40px 溢出已消除 ✓ |
| C-1 同步 | 源码 + SVG + `.text.md` + 双 PDF 文字层 | 「del 15 al 17」P1/P4 各 1 处；旧串「el 16 y el 17」全版 0 命中 |
| Q75 | P8 SVG、print/web 文字层、`.text.md`、P5 卡片目检 | 「75. jugar — dejar de + infinitivo」在位；`jugando` 全版 0 命中；P5 桥接句「Attenzione: dopo dejar de si usa l'infinito.」在位 |
| round2 定稿 | 本轮为独立重做，非复用 round2 结论 | round2 的两项已知问题（D3、BREVES 溢出）均已确认修复；其余结论一致 |

## 二、150 题逐题独立重推

- 编号：p8 extract 150/150，集合恰为 1–150，无缺重；级别 A2 47 / B1 75 / B2 28
  （从 `content*.py` 登记源独立重数：`.ex("A2"` 43 + `qf.ex("A2"` 4 + `match_set A2` 4 = 47；
  B1 71 + 4 = 75；B2 24 + 4 = 28；合计 150）；
  按版 P1 10、P2–P6 各 18、P7 12、P8 38（登记源分文件计数：content12 28、content34 36、
  content56 36、content7 12、content8 38）。
- 登记表答案键 vs P8 印刷答案键：149/150 逐字一致；唯一差异 Q150（写作题，登记表为占位句、
  P8 印「✓」指向范文），属预期表示差异（与 round1/round2 同）。
- P8 印刷答案 vs 核心 P8（`p8.py compare`，§四）：CLEAN，keydiff 仅 [137, 138]（翻译题答案按
  读者语重定向为意大利语，预期差异）。
- 逐题复核（全部 150 题题干、选项、答案、简析均已核对；以下为重推要点，全过）：
  - 填空/变位：Q1–6（7/23/16/22/350/176）、Q11–20（7/8/3/31/diciembre/he votado/has viajado/
    hemos visto/ha encendido/han comprado；注：Q18–20 为 B1 级）、Q34–38（vela/belén/décimo/
    sillón/estreno）、Q56–64（más importante/muchísimos/peor/mejor/ha sumado/ha ganado/
    ha empezado/ha enfrentado/ha terminado）、Q70–78（emisora/canción/plantilla/exámenes/
    puente/jugar/estudiando/cantando/viajando）、Q94–100（escrutinio/escaños/mayoría/pacto）、
    Q101–111（he votado/has viajado/hemos visto/visto/belén/villancico/alumbrado/caseta/human/
    mogging/arancel）全部正确。
  - 选择：Q7–10、Q21–24、Q39–42、Q47–51、Q65–69、Q83–93、Q113–128 选项与正文/事实一致，
    干扰项无第二正确答案（如 Q40 99,990 词条 vs 209,000 义项区分、Q42 «Trinidad» 周五 4 日、
    Q51/Q123 国王杯 1–3 日、Q91 3% 门槛、Q89 干扰项「el lunes 23」本身即错——12 月 23 日是周三、
    Q65 干扰项 96,6/85,3 为 #huelga/#mercadona 当周数据、Q128 干扰项 2.870 为奖金总额非词条数）。
  - 配对：Q25–28（c/a/b/d）、Q52–55（b/d/a/c）、Q141–144（b/c/d/a）字母–释义全部正确。
  - 判断：Q29–33、Q79–82 与正文一致（Q30/Q32 为 Falso：El Gordo 22 日非 13 日；
    词典 10 月 30 日非 12 月 3 日；Q80 Falso：«Candy» 是 Rosalía 的，Judeline 唱 «Besito»；
    Q82 Falso：「GTA 6 Car Wash」是洗车视频模板，非赛车游戏；Q31 Verdadero：RAE 确于周四 3 日投票）。
  - 造句/改写：Q43–46、Q133–136 语序与标点正确（Q46 间接疑问句保留 cuándo 重音、无问号；
    Q133–136「El domingo votamos en España.」「El lunes hacemos puente en Madrid.」
    「El viernes empieza la jornada 16.」「¿A qué hora empieza el escrutinio?」）。
  - 翻译：Q137「Martedì è l'Immacolata Concezione」、Q138「Lunedì facciamo il ponte a Madrid」、
    Q139「El escrutinio general es del 4 al 7 de diciembre」、
    Q140「Cada escaño tiene que contar」，四句翻译均正确。
  - 对话：Q145–149（décimo / cuesta / 22 / mercado / cierra）全部正确。
  - 阅读：Q129–132（Lucía 周日上午投票、Diego 周一桥假、标题 «Dos ciudades, un puente»）与 C 节
    短文一致。
  - 范文：`MODELO` 从 `content8.py` 逐词重数 99 词（「Vivo en Madrid … ¡Qué semana!」），在 80–100 词要求内；
    P8 印「99 parole」，一致。
- P8 复测（Q40＝Q128、Q93＝Q127、Q83≈Q114、Q48≈Q124、Q125≈Q10）与核心版逐项同数，
  属「la gran prueba」复测设计，非重复出题缺陷（与 round1/round2 同）。

## 三、全量精读（.text.md 1943 行逐行读完 + 8 张卡片逐版目检）

- 西班牙语正文：拼写、重音、性数配合、变位、标点均无问题；freeze 差分证实正文
  与核心冻结一致（§四）。
- 意大利语讲解层：逐项对照正文核查——
  - 各版 Nota 词表：P2（el puente / trasladar / laborable / la Inmaculada）、P3（la vela /
    la corona / el belén / el sillón / el estreno）、P4（la jornada / la fase liga /
    el pleno de victorias / la eliminatoria / el modesto）、P5（la emisora / la plantilla /
    el lavado de coches / repasar / el modo estudio）所注之词**全部真实出现在当版正文**里
    （SVG 文本逐词计数均 ≥1），释义正确。
  - P7 语法讲解：«he» + 过去分词、«puente» 阳性、日期格式 «el 7 de diciembre»、
    cuando + 将来虚拟式，四条纠错与意大利语说明均正确。
  - P7 本周金句 8 条：逐字与 P1–P6 正文核对一致（SVG 文本拼接核查，每句在其源文章中恰 1 次；
    P1×2、P2×2、P3×1、P4×1、P5×1、P6×1），意大利语译文准确，页码标注正确。
    （注：`.text.md` 导出因栏位换行会把个别金句拆散，逐字核对以 SVG 为准。）
  - P8 每题一句意大利语简析：150 题全部读过，释义与答案一致。
  - 读者园地 Marta 来信：示例信标注（ejemplo、编辑部撰写）与双语披露俱全，承诺顺延 VOL.8，
    与 P7 下期预告（VOL.8）一致。
- 事实与算术（独立重算 + 外部核实，见 §五）：
  - 选民 38,728,356 ＝ 35,958,711 ＋ 2,769,645 ✓；350 席 / 绝对多数 176 / 176＋174＝350 ✓；
    11-29→12-23 共 24 天 ✓；29 日 18:00 投票率 68.2%（外部实测 68.15%，四舍五入一致；
    比 2023 同时刻 53.13% 高 15.02 点，「约 15 个百分点」✓）；Sánchez 致电 Feijóo 祝贺
    （BBC / El Español / EFE 系多源证实）✓；新议会 12-23 周三 10:00 成立（Real Decreto
    806/2026，EFE 系多源证实）✓；El Gordo €400,000 扣 20%（€40,000 以上部分）净 €328,000 ✓
    （20%×360,000＝72,000）。
  - 日期星期（`date -d`，Europe/Madrid）：12-03 周四、12-04 周五、12-05 周六、12-06 周日、
    12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-13 周日、12-14 周一、
    12-16 周三、12-17 周四、12-22 周二、12-23 周三、11-29 周日、11-21 周六、11-19 周四、
    11-16 周一、10-25 周日、10-30 周五、11-03 周二、11-18 周三、12-01 周二、12-17 周四、
    11-27 周五、11-26 周四、12-31 周四——文中所有「星期＋日期」组合（RAE 周四 3 日、Dune 周五
    4 日、宪法日周日 6 日、桥假周一 7 日、Inmaculada 周二 8 日、欧冠周二 8 / 周三 9 日、J16
    周五 11–周一 14、第三支蜡烛周日 13、El Gordo 周二 22、灯光周六 21 日）**全部正确**；
    无星期文字的日期（10-25、10-30、11-03、11-18、12-01、12-17）亦无矛盾。
  - P6 时间线与正文一致：29 NOV 投票、4–7 正式计票、4–8 申诉、9 日裁决、8–16 公布、23 日
    新议会成立（10:00）、1 月国王磋商；正文胜者表述（Sánchez 致电 Feijóo 祝贺）与 KIT §6
    填数一致性要求一致，P1/P6 结果框胜者槽位仍为 TO-FILL，待填数。注：外部 29-N 临时席位数字
    互相矛盾（PP 132/133/134），正文不写任何席位数字的做法正确，全部结果槽位待官方正式计票后填入。
- 8 版目检（cards/*.png，1950×2700）：
  P1 头版（BREVES 已修，见 §一）、P2 生活（框题「EL PUENTE」已缩短入框）、P3 文化（Teatro Real
  1853 照片 + PD 署名在位）、P4 体育（10 场赛程表 + Copa R2 注脚两行止于分隔线之上）、P5 青年
  （Q75 页）、P6 深读（350 席图 176/174、24 天图）、P7 精讲、P8 答案——均无溢出、重叠、压页脚、
  细线穿字、栏头出框；页脚「Pagina N di 8」8 版俱全；P8 答案区止于页脚线之上，无侵入。
  P5 中栏下半与 P7 左栏下半留白较大，系栏目题量所致版式留白，与核心结构一致，非缺陷。
- TO-FILL：SVG 内 21 处（P1 7、P4 2、P6 12）、`.text.md` 21 处、print/web 文字层各 21 处，
  四处一致；21 处均为填数槽位，原样保留，符合填数前状态。
- 29-N 数字：正文含零个 29-N 席位/得票数字（「132/133/134」「115/116」「52 escaños」
  「32,5%」等临时数字全版 0 命中）；仅有的数字为制度常数（350 席、176 绝对多数）与已核实
  程序事实（68.2% 投票率、38,728,356 选民）。
- 残留中文扫查：`.text.md` 可见中文 0（CJK 仅 U+3000 表格分隔符 107 个）；
  P1 SVG 仅有蛾标 `<title>Lucerna 三色蛾</title>`（非渲染元素，核心同款，PDF 文字层 0 汉字）。
- SVG 哈希：8 张与 KIT §9 所列逐一一致（仅 P4 含 Copa 填数，见 §一）。

## 四、机械门禁（独立重跑，全部通过）

| 门禁 | 命令 / 方法 | 结果 |
|---|---|---|
| freeze 差分 | `tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-es/svg --edition-svg production/2026-w50/2026-w50-es-it/svg` | rc=0；8/8 页；新增拉丁串 431（读者语讲解＋答案注释，预期内），新增 CJK 13 个全为 U+3000 表格分隔符；西班牙语正文冻结 |
| p8 extract（本版） | `tools/p8.py extract --p8 …/svg/p8-ejercicios.svg --total 150` | rc=0，150/150 |
| p8 compare | `tools/p8.py compare --core-p8 core-es/svg/p8-ejercicios.svg --edition-p8 …/svg/p8-ejercicios.svg --total 150` | rc=0，**CLEAN**（missing=[]、extra=[]、keydiff=[137, 138]，预期） |
| 几何遮挡审计 | `tools/occlusion_audit.py production/2026-w50/2026-w50-es-it/svg` | 自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** |
| boxtitle 检查 | `tools/boxtitle_check.py production/2026-w50/2026-w50-es-it` | rc=0；32 titles，266 body lines，**0 DEFECT，0 OBSERVE**（round2 的 P2 标题 +102.5px OBSERVE 已随 fix2 框题缩短消除） |
| 溢出扫查 | `tools/spill_sweep.py production/2026-w50/2026-w50-es-it` | **0 SPILL**、80 OBSERVE（逐项审过：均为框题/图注/邻栏正文等设计内排布，与 round2 同类；P1 BREVES 溢出已消除） |
| print/web 文字层 | `pdftotext` 双 PDF（无 layout）＋ `-layout` 版比对 | 各 48497 字节（无 layout）；`-layout` 版各 110263 字节、逐字节相同；8 页，页面尺寸 1462.5×2025 pt |
| P8 最小字号 | PyMuPDF 取 P8 全部 span | **10.125 pt**（≥ SOP §1.1 下限 9.75 pt，低于 11.25 pt 目标，按 §1.1 步骤 4 放行并记录） |
| 期号 | `production/volumes.json` | 2026-W50 = 7，与 VOL.7 一致 |
| ABSTRACT.txt | 读文件 | 一行意大利语摘要，191 字节，无 ASCII 双引号，含 150 esercizi 与 A2–B2 |

注：`boxtitle_check.py` 与 `spill_sweep.py` 须以版目录（`production/2026-w50/2026-w50-es-it`）
为参数调用；误传 `svg/` 子目录会报 FileNotFoundError（round2 已记，本轮直接用版目录）。

## 五、事实逐项外部核实

| 事实 | 外部来源 | 结果 |
|---|---|---|
| 国王杯第 2 轮六队出局（见 §一） | Eurosport 逐场赛果 / EFE 通稿 | ✓ 全符 |
| RAE 12-01 撤选、12-03 首轮无人过半、12-10 两人第二轮 | Letralia / diariodia（EFE 系）/ contexta | ✓ 全符 |
| 《Trinidad》导演 Alvea / Ortuño，Paz Vega 饰母亲，12-04 上映 | FilaSiete / Cinemagavia / espinof / APPA | ✓ 全符 |
| DLE 第 24 版 10-30 发布，99,990 词条、约 209,000 义项 | RAE 官网 | ✓ 全符 |
| Álex Grijelmo 12-13 周日就座 | round2 已验（EFE）；本轮未复查，沿用 | ✓（沿用 round2） |
| El Gordo：12-22 周二 09:00 Teatro Real、€2,870M（比 2025 多 €98M）、205 系列、每注 €20、Gordo €400,000、净 €328,000、新球（100,000 号码＋1,807 奖） | SELAE 报道多源（BBVA / SELAE 通稿系） | ✓ 全符 |
| 马德里灯光 11-21 点亮、1,400 万＋LED、250＋处、Sol 树约 37 米、Cibeles 冷杉 22.2 米；Plaza Mayor 市场 11-27–12-31、104 摊；Cibeles 冰场 12-13 起 | diario.madrid.es（市政官方）/ 趋势池 T-04 | ✓ 全符 |
| Belén del Palacio Real 12-04–01-10；Belén Comunidad de Madrid 11-26–01-06、500＋人物、约 130 m²（实 128 m²） | diario.madrid.es / es por madrid / Comunidad 官方节目 | ✓ 全符（「casi 130」与实测 128 一致） |
| 桥假：九个自治区＋梅利利亚挪假至周一 7 日；其余周一上班；Navarra 周四 3 日 San Francisco Javier | BOE 2026 劳动日历（round2 已验）；本轮内部核对：9＋8＝17 自治区＋梅利利亚＋休达，全数对上 | ✓ |
| 西甲第 16 轮 10 场赛程＋时间（11 日 21:00 Elche–Sevilla … 14 日 21:00 Espanyol–Celta） | futbolhorarios / partidos-de-hoy / futbolenlatv | ✓ 10 场逐场对上 |
| 欧冠第 6 轮 5 支西班牙球队＋时间（Villarreal–Sabah 周二 18:45、Barcelona–Man City 21:00、Betis–Como 周三 18:45、Arsenal–Real Madrid 21:00、PSV–Atlético 21:00） | UEFA 赛程（razonysaber / vavel / primedeportes） | ✓ 全符；皇马 J5 后 15 分全胜第一、巴萨 12 分第四亦与 J5 赛果一致 |
| 国王杯 32 强 12-15–17（含 4 支超级杯队）；Sestao–Villarreal 第 2 轮 | RFEF 赛程报道 / Eurosport 赛果（Sestao 1-2 Villarreal，12-02） | ✓ 全符 |
| GTA VI 2026-11-19 发售；Cocoteo FM（Bad Bunny＋RaiNao 主持），Rosalía «Candy»、Judeline «Besito»、Bb trickz «Malvada» | DJ Mag / Rockstar Newswire 系 / La Voz de Galicia 系 | ✓ 全符 |
| 年度词：Cambridge «human» 11-18、Collins «mogging» 11-03、Dictionary.com «maxxing» 10-25、Oxford 12-01 公布（胜者 slopaganda，出版后揭晓；本版只列四名候选 doomerism / microdrama / post-literate / slopaganda，处理正确）、FundéuRAE 2025 «arancel» 12-17 公布 | 各词典年度词追踪 | ✓ 全符（注：个别聚合页把 Cambridge 写作 11 月 17 日，出版方自定日期为 11 月 18 日，正文取 18 日无误；Dictionary.com 文章日期 10-25、次日见报，正文取 25 日无误） |
| 电影：12-04 周五 Dune 重映、Ray Gunn、Noche de paz 2、Trinidad；12-11 周五 En nombre de otro（Oriol Paulo）、Jasmine & Jambo | 西班牙院线排期（round2 已验）；本轮复核 Trinidad（见上） | ✓ 全符（Vengadores: Doomsday 日期未核实，正文未写，处理正确） |
| 圣诞消费：家庭平均 €482.90、31% 用 AI 工具 | 趋势池 T-14（Sensormatic《Navidad 2026》报告，1,000＋西班牙消费者；round2 已验） | ✓（有源，沿用） |
| 29-N：投票 9:00–20:00 半岛、加那利 19:00 关门；18:00 投票率 68.2%、比 2023 同时刻高约 15 点；Sánchez 致电 Feijóo 祝贺；新议会 12-23 10:00 成立 | Ministerio del Interior 18:00 进度（68.15%）、BBC / El Español / EFE、Real Decreto 806/2026 | ✓（68.15% 四舍五入为 68.2%；致电祝贺多源证实；席位数字各源互斥，正文不写数字正确） |

## 六、观察项（非问题，不阻碍定稿）

1. **版内无 `registry.json`**（与 round1/round2 同）：登记表内容已由 p8 extract（150/150）与登记源
   重数（A2 47 / B1 75 / B2 28）核实为正确；缺文件不影响版面内容。兄弟版均有该文件，如需对齐
   可由后续同步轮补一份（非本轮校对改动范围）。
2. **核心 P8 的 Q137/138 答案键为中文**（与 round1/round2 同）：核心遗留状态；本版已正确重定向为
   意大利语，`p8 compare` CLEAN。非本版问题，记此备查。
3. **P8 复测与 P1–P7 事实重叠**（§二末）：核心同构设计，非缺陷。
4. **Q133 简析「Tempo, verbo dopo」、Q46 简析「indirette.」、P7「«cuando» + futuro:
   il congiuntivo」等个别简析措辞极简**，但意思正确、无歧义，非问题（与 round1/round2 同）。
5. **spill_sweep 80 OBSERVE**（与 round2 同数同类）：均为框题、图注、邻栏正文等设计内排布，
   逐项审过，无真缺陷；本轮新增变化是 0 SPILL（BREVES 溢出已修）与 boxtitle 0 OBSERVE
   （P2 框题 OBSERVE 已随 fix2 消除）。
6. **Oxford 年度词胜者已于 12-01 揭晓为 slopaganda**（出版后事实）：本版建版时（11-30）尚未揭晓，
   只列四名候选、不写胜者，处理正确；填数轮无需补（胜者不在本期内容范围内，属期外新闻）。

## 问题清单

- 阻碍级（Blocker）：0
- 须改级（Major）：0
- 建议级（Minor）：0
- 观察项：见 §六，共 6 项，均非问题

## 门禁结果汇总

freeze rc=0（8/8）· p8 extract 150/150 · p8 compare CLEAN（keydiff=[137,138]）·
occlusion 0 flags（自检 OK）· boxtitle 0 DEFECT / 0 OBSERVE · spill_sweep 0 SPILL / 80 OBSERVE ·
print/web 文字层逐字节相同（48497 字节）· P8 最小字号 10.125 pt ·
TO-FILL 21 处四处一致（P1 7、P4 2、P6 12）· 29-N 席位/得票数字 0 处 ·
C-1 已落地（旧串 0 命中）· Q75 正确（jugando 0 命中）· D3/BREVES/RAE/Copa R2 全部外部核实通过 ·
8 版卡片逐版目检通过 · SVG 哈希 8/8 与 KIT §9 一致。

## 后续

- 本轮定稿范围为填数前版本。29-N 填数（P1/P6 19 处）与 LaLiga 第 16 轮填数（P4 2 处）完成后
  重渲染，须再做完整一轮全量校对，方可最终交付。
