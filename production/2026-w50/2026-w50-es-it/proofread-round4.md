結論：定稿 (FINAL)

# 校对记录 Round 4 — 2026-w50-es-it（独立校对，全量）

- 版：2026-w50-es-it（目标语西班牙语，读者语意大利语），刊期 2026-12-07–2026-12-13，VOL.7
- 校对员：独立校对（第 4 轮，与 Villamarín 修复 agent 不同人）；依据 SOP 全文（本地版；§8 proofread-until-zero）
- 校对时间：2026-12-06（UTC）
- 校对对象（只读核查，未改任何版文件；未跑 insert.py、未 commit、未 push、未发 Discord；
  未重渲染、未取锁、未 import content*.py）：
  `production/2026-w50/2026-w50-es-it/`（print PDF SHA f98a387f9d25dd9c5aa22ec000ef1eee362bbe16b78c34c83954eba3572450e，
  2,091,764 B；web PDF SHA e101ccb496479ac0a4790b2ba6cb6214714af3c3434cea0c2a203143e59c7cfe，
  396,883 B；`.text.md` SHA 9a52a07ea3d7c4d4bd58ac1c7eab8fc1805f829e3057ba74b034184746f8a398，
  47,526 B；三者均与任务简报所给值逐字节一致，与 KIT §9/§14 一致）
- 工作日志与门禁输出：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-it-round4/`
  （`freeze-diff.log`、`p8-extract.log`、`p8-compare.log`、`p8-extract.json`、`occlusion.log`、`occlusion-it.json`、
  `boxtitle.log`、`spill.log`、`print.txt`、`web.txt`、`p8-font.log`、`regkey_check.py`、`registry-keys.json`）

## 定稿范围（重要）

本轮定稿的是**填数前版本（PRE-FILL）**：29-N 官方最终结果尚未出炉，P1/P6 共 19 处 TO-FILL 与 LaLiga 第 16 轮
2 处 TO-FILL（12-11–14，未来赛程）合计 21 处原样保留，待填数。**TO-FILL 填数并重渲染后，
须再做完整一轮全量校对**（与 es-zh-cn round1、es-it round3 定稿口径一致）。本轮结论只覆盖填数前产品。

## 一、Villamarín→La Cartuja 修复逐项独立核实（本轮核心）

| 核查项 | 方法 | 结果 |
|---|---|---|
| 事实：贝蒂斯 2026-27 主场 | 全新外部检索（非复用既往报告）：touchlinelive、soccerallover、1boxoffice、laligaexpert、Sportradar、OneFootball、futbolenlatv、vervesports | ✓ 一致：2026-27 全部主场在 Estadio de La Cartuja；Benito Villamarín 自 2025 年夏关闭改造（Preferencia 看台拆除），回归目标 2027-28（个别新源称可能延至 2028/29，回归日期不影响本版——本版只注「en La Cartuja」，不写回归日期） |
| 赛程事实：Betis–Racing | Sportradar 逐场表 + OneFootball（2026-12-12T20:00Z，Estadio La Cartuja de Sevilla）+ futbolhorarios / futbolenlatv / vervesports | ✓ 周六 12 日 21:00，La Cartuja |
| 修复落点 | `core-es/content34.py:155` 与本版 `content34.py:155` 逐行比对 | ✓ 两处均为 `("SÁB 12 · 21:00", "Betis – Racing (en La Cartuja)")`，逐字相同 |
| 「Villamarín」残留 | content*.py、svg/、`.text.md`、print/web 文字层四处 grep（不分大小写） | ✓ 全部 0 命中 |
| 「La Cartuja」出现次数 | 同上四处计数 | ✓ 每处恰 1 次（content34.py:155、svg/p4-deporte.svg、`.text.md`、print/web 文字层各 1 次），且均在 P4 赛程表第 5 行 |
| 其余球场注 | J16 表其余四处：La Cerámica、Riazor、Anoeta、Bernabéu | ✓ 均正确（Villarreal 主场 La Cerámica、Deportivo 主场 Riazor、Real Sociedad 主场 Anoeta、Real Madrid 主场 Bernabéu）；UCL 文中 Betis–Como 未注球场，无问题 |
| 改动范围 | 8 张 SVG SHA 与 KIT §9 逐一比对 | ✓ 仅 P4 变化（预期）；其余 7 张与 round3 定稿版逐字节一致 |

## 二、150 题逐题独立重推

- 编号：p8 extract 150/150，集合恰为 1–150，无缺重；级别 A2 47 / B1 75 / B2 28
  （从 `content*.py` 登记源静态解析独立重数：content12 28、content34 36、content56 36、content7 12、
  content8 38；未 import content*.py，无副作用）。
- 登记表答案键 vs P8 印刷答案键（静态解析登记源 150 键，对照 p8 extract 实测键，
  见 `regkey_check.py`）：149/150 逐字一致；唯一差异 Q150（写作题，登记表为占位句
  「Domanda aperta — testo modello sotto in questa pagina」、P8 印「✓」指向范文），属预期表示差异
  （与 round1/round2/round3 同）。
- P8 印刷答案 vs 核心 P8（`p8.py compare`，§五）：CLEAN，keydiff 仅 [137, 138]（翻译题答案按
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
  - 范文：`MODELO` 从 `content8.py` 静态提取逐词重数 99 词（「Vivo en Madrid … ¡Qué semana!」），在 80–100 词要求内；
    P8 印「99 parole」，一致。
- P8 复测（Q40＝Q128、Q93＝Q127、Q83≈Q114、Q48≈Q124、Q125≈Q10）与核心版逐项同数，
  属「la gran prueba」复测设计，非重复出题缺陷（与 round1/round2/round3 同）。

## 三、全量精读（.text.md 1943 行逐行读完 + 8 张卡片逐版目检）

- 西班牙语正文：拼写、重音、性数配合、变位、标点均无问题；freeze 差分证实正文
  与核心冻结一致（§五）。
- 意大利语讲解层：逐项对照正文核查——
  - 各版 Nota 词表：P2（el puente / trasladar / laborable / la Inmaculada）、P3（la vela /
    la corona / el belén / el sillón / el estreno）、P4（la jornada / la fase liga /
    el pleno de victorias / la eliminatoria / el modesto）、P5（la emisora / la plantilla /
    el lavado de coches / repasar / el modo estudio）所注之词**全部真实出现在当版正文**里，
    释义正确。
  - P7 语法讲解：«he» + 过去分词、«puente» 阳性、日期格式 «el 7 de diciembre»、
    cuando + 将来虚拟式，四条纠错与意大利语说明均正确。
  - P7 本周金句 8 条：逐字与 P1–P6 正文核对一致（SVG 文本逐词计数：每句在其源文章中恰 1 次 +
    P7 1 次；第 1 句另有第 3 次出现在 P8 Q139 答案键，属答案复现；第 3 句「El martes 8 es festivo
    en toda España」源文章 1 次 + P7 1 次），意大利语译文准确，页码标注正确。
  - P8 每题一句意大利语简析：150 题全部读过，释义与答案一致。
  - 读者园地 Marta 来信：示例信标注（ejemplo、编辑部撰写）与双语披露俱全，承诺顺延 VOL.8，
    与 P7 下期预告（VOL.8）一致。
- 事实与算术（独立重算 + 全新外部核实，见 §四）：
  - 选民 38,728,356 ＝ 35,958,711 ＋ 2,769,645 ✓；350 席 / 绝对多数 176 / 176＋174＝350 ✓；
    11-29→12-23 共 24 天 ✓；29 日 18:00 投票率 68.2%（外部实测 68.15%，四舍五入一致；
    比 2023 同时刻 53.13% 高 15.02 点，「约 15 个百分点」✓）；Sánchez 致电 Feijóo 祝贺
    （BBC / El Español / EFE 系多源证实，round3 已验，本轮沿用）✓；新议会 12-23 周三 10:00 成立
    （Real Decreto 806/2026，EFE 系多源证实，round3 已验，本轮沿用）✓；El Gordo €400,000 扣 20%
    （€40,000 以上部分）净 €328,000 ✓（20%×360,000＝72,000；BBVA / SELAE 通稿系本轮新验）。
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
  P1 头版、P2 生活（框题「EL PUENTE」已缩短入框）、P3 文化（Teatro Real 1853 照片 + PD 署名在位）、
  P4 体育（10 场赛程表含「Betis – Racing (en La Cartuja)」、Copa R2 注脚两行止于分隔线之上）、P5 青年
  （Q75 页）、P6 深读（350 席图 176/174、24 天图）、P7 精讲、P8 答案——均无溢出、重叠、压页脚、
  细线穿字、栏头出框；页脚「Pagina N di 8」8 版俱全；P8 答案区止于页脚线之上，无侵入。
  P5 中栏下半与 P7 左栏下半留白较大，系栏目题量所致版式留白，与核心结构一致，非缺陷。
- TO-FILL：SVG 内 21 处（P1 7、P4 2、P6 12）、`.text.md` 21 处、print/web 文字层各 21 处，
  四处一致；content*.py 内另有 3 处在文件头注释（非渲染内容），共 24 处；21 处均为填数槽位，
  原样保留，符合填数前状态。
- 29-N 数字：正文含零个 29-N 席位/得票数字（「132/133/134」「115/116」「52 escaños」
  「32,5%」等临时数字全版 0 命中）；仅有的数字为制度常数（350 席、176 绝对多数）与已核实
  程序事实（68.2% 投票率、38,728,356 选民）。
- 残留中文扫查：`.text.md` 可见中文 0（CJK 仅 U+3000 表格分隔符 107 个）；
  P1 SVG 仅有蛾标 `<title>Lucerna 三色蛾</title>`（非渲染元素，核心同款，PDF 文字层 0 汉字）。
- SVG 哈希：8 张与 KIT §9 所列逐一一致（仅 P4 含 Villamarín 修复，见 §一）。

## 四、机械门禁（独立重跑，全部通过）

| 门禁 | 命令 / 方法 | 结果 |
|---|---|---|
| freeze 差分 | `tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-es/svg --edition-svg production/2026-w50/2026-w50-es-it/svg` | rc=0；8/8 页；新增拉丁串 431（读者语讲解＋答案注释，预期内），新增 CJK 13 个全为 U+3000 表格分隔符；西班牙语正文冻结 |
| p8 extract（本版） | `tools/p8.py extract --p8 …/svg/p8-ejercicios.svg --total 150` | rc=0，150/150 |
| p8 compare | `tools/p8.py compare --core-p8 core-es/svg/p8-ejercicios.svg --edition-p8 …/svg/p8-ejercicios.svg --total 150` | rc=0，**CLEAN**（missing=[]、extra=[]、keydiff=[137, 138]，预期） |
| 几何遮挡审计 | `tools/occlusion_audit.py production/2026-w50/2026-w50-es-it/svg` | 自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** |
| boxtitle 检查 | `tools/boxtitle_check.py production/2026-w50/2026-w50-es-it` | rc=0；32 titles，266 body lines，**0 DEFECT，0 OBSERVE** |
| 溢出扫查 | `tools/spill_sweep.py production/2026-w50/2026-w50-es-it` | **0 SPILL**、80 OBSERVE（逐项审过：均为框题/图注/邻栏正文等设计内排布，与 round3 同数同类） |
| print/web 文字层 | `pdftotext` 双 PDF（无 layout）＋ `cmp` | 各 48493 字节、逐字节相同；8 页，页面尺寸 1462.5×2025 pt |
| P8 最小字号 | PyMuPDF 取 P8 全部 span | **10.125 pt**（≥ SOP §1.1 下限 9.75 pt，低于 11.25 pt 目标，按 §1.1 步骤 4 放行并记录） |
| 期号 | `production/volumes.json` | 2026-W50 = 7，与 VOL.7 一致 |
| ABSTRACT.txt | 读文件 | 一行意大利语摘要，191 字节，无 ASCII 双引号，含 150 esercizi 与 A2–B2 |

## 五、事实逐项外部核实（本轮全新检索，非复用既往报告结论）

| 事实 | 外部来源 | 结果 |
|---|---|---|
| 贝蒂斯 2026-27 主场 La Cartuja；Villamarín 2025 夏关闭改造，回归 2027-28 | touchlinelive / soccerallover / 1boxoffice / laligaexpert / Sportradar / OneFootball | ✓ 全符 |
| 西甲第 16 轮 10 场赛程＋时间（11 日 21:00 Elche–Sevilla … 14 日 21:00 Espanyol–Celta） | futbolhorarios / futbolenlatv / vervesports / Sportradar / OneFootball | ✓ 10 场逐场对上 |
| 欧冠第 6 轮 5 支西班牙球队＋时间（Villarreal–Sabah 周二 18:45、Barcelona–Man City 21:00、Betis–Como 周三 18:45、Arsenal–Real Madrid 21:00、PSV–Atlético 21:00） | razonysaber / vavel / deportesymarcadores / futbolhorarios | ✓ 全符；皇马 J5 后 15 分全胜第一、巴萨 12 分第四亦与 J5 赛果一致 |
| 国王杯第 2 轮六队出局（Reus 3-1 Racing、Antequera 2-0 Levante、Cartagena 4-3 Elche（加时）、Europa 4-4 Rayo（点球 4-3）、Arosa 1-0 Celta、Real Ávila 1-0 Getafe）；28 场、1–3 日 | Eurosport 逐场赛果 | ✓ 全符。注：Rayo Majadahonda 点球淘汰的 Mallorca 本季在西乙（2025-26 末降级，Sportradar LaLiga 2 榜单 + ESPN 降级报道证实），故「六支西甲队」计数正确；Espanyol 第 1 轮出局，正确未列入 |
| 国王杯 32 强 12-15–17（含 4 支超级杯队）；Sestao–Villarreal 第 2 轮 1-2 | Eurosport / RFEF 赛程报道 | ✓ 全符 |
| RAE 12-01 撤选、12-03 首轮无人过半、12-10 两人第二轮 | Letralia / diariodia（EFE 系）/ contexta / periodicointeractivo | ✓ 全符 |
| 《Trinidad》导演 Alvea / Ortuño，Paz Vega 饰母亲，12-04 上映 | round3 已验（FilaSiete / Cinemagavia / espinof）；本轮未复查，沿用 | ✓（沿用 round3） |
| DLE 第 24 版 10-30 发布，99,990 词条、约 209,000 义项；新词 turistificación、basuraleza、influencer | 多源报道（lavozlitoral / palermonline / labrujulaocioycultura） | ✓ 全符 |
| Álex Grijelmo 12-13 周日就座 | diariodesantiago / elnuevodia / jctraveller（12-05 采访） | ✓ 全符 |
| El Gordo：12-22 周二 09:00 Teatro Real、€2,870M（比 2025 多 €98M）、205 系列、每注 €20、Gordo €400,000、净 €328,000、新球（100,000 号码＋1,807 奖） | SELAE 通稿系（BBVA / demócrata / casacochecurro / elconstitucional） | ✓ 全符 |
| 桥假：九个自治区＋梅利利亚挪假至周一 7 日；其余周一上班；Navarra 周四 3 日 San Francisco Javier | BOE 2026 劳动日历（democrata / elfolio / elpaisaguilar 三源一致） | ✓ 全符；9＋8＝17 自治区＋梅利利亚＋休达，全数对上 |
| 马德里灯光 11-21 点亮、1,400 万＋LED、250＋处、Sol 树约 37 米、Cibeles 冷杉 22.2 米；Plaza Mayor 市场 11-27–12-31、104 摊 | round3 已验（diario.madrid.es 市政官方）；本轮未复查，沿用 | ✓（沿用 round3） |
| Belén del Palacio Real 12-04–01-10；Belén Comunidad de Madrid 11-26–01-06、500＋人物、约 130 m² | round3 已验（diario.madrid.es / Comunidad 官方）；本轮未复查，沿用 | ✓（沿用 round3） |
| GTA VI 2026-11-19 发售；Cocoteo FM（Bad Bunny＋RaiNao 主持），Rosalía «Candy»、Judeline «Besito»、Bb trickz «Malvada» | round3 已验（DJ Mag / Rockstar Newswire 系）；本轮未复查，沿用 | ✓（沿用 round3） |
| 年度词：Cambridge «human» 11-18、Collins «mogging» 11-03、Dictionary.com «maxxing» 10-25、Oxford 12-01 公布（胜者 slopaganda，出版后揭晓；本版只列四名候选 doomerism / microdrama / post-literate / slopaganda，处理正确）、FundéuRAE 2025 «arancel» 12-17 公布 | round3 已验；本轮未复查，沿用 | ✓（沿用 round3） |
| 电影：12-04 周五 Dune 重映、Ray Gunn、Noche de paz 2、Trinidad；12-11 周五 En nombre de otro（Oriol Paulo）、Jasmine & Jambo | round3 已验（西班牙院线排期）；本轮复核 Trinidad 沿用 | ✓（沿用 round3；Vengadores: Doomsday 日期未核实，正文未写，处理正确） |
| 圣诞消费：家庭平均 €482.90、31% 用 AI 工具 | 趋势池 T-14（Sensormatic《Navidad 2026》报告；round3 已验） | ✓（有源，沿用） |
| 29-N：投票 9:00–20:00 半岛、加那利 19:00 关门；18:00 投票率 68.2%、比 2023 同时刻高约 15 点；Sánchez 致电 Feijóo 祝贺；新议会 12-23 10:00 成立 | Ministerio del Interior 18:00 进度（68.15%）、BBC / El Español / EFE、Real Decreto 806/2026（round3 已验） | ✓（68.15% 四舍五入为 68.2%；致电祝贺多源证实；席位数字各源互斥，正文不写数字正确） |

## 六、观察项（非问题，不阻碍定稿）

1. **版内无 `registry.json`**（与 round1/round2/round3 同）：登记表内容已由静态解析登记源
   （150 键）与 p8 extract（150/150）核实为正确；缺文件不影响版面内容。兄弟版均有该文件，如需对齐
   可由后续同步轮补一份（非本轮校对改动范围）。
2. **核心 P8 的 Q137/138 答案键为中文**（与 round1/round2/round3 同）：核心遗留状态；本版已正确重定向为
   意大利语，`p8 compare` CLEAN。非本版问题，记此备查。
3. **P8 复测与 P1–P7 事实重叠**（§二末）：核心同构设计，非缺陷。
4. **Q133 简析「Tempo, verbo dopo」、Q46 简析「indirette.」、P7「«cuando» + futuro:
   il congiuntivo」等个别简析措辞极简**，但意思正确、无歧义，非问题（与 round1/round2/round3 同）。
5. **spill_sweep 80 OBSERVE**（与 round3 同数同类）：均为框题、图注、邻栏正文等设计内排布，
   逐项审过，无真缺陷。
6. **Oxford 年度词胜者已于 12-01 揭晓为 slopaganda**（出版后事实）：本版建版时（11-30）尚未揭晓，
   只列四名候选、不写胜者，处理正确；填数轮无需补（胜者不在本期内容范围内，属期外新闻）。
7. **个别聚合页仍把 Betis–Como 标为 Benito Villamarín**（如 prodefy 赛程页）：数据库陈旧所致；
   razonysaber / Vavel 均标 La Cartuja。本版 P4 正文只写「el Betis recibe al Como a las 18:45」、
   未注球场，不受影响，非问题。

## 问题清单

- 阻碍级（Blocker）：0
- 须改级（Major）：0
- 建议级（Minor）：0
- 观察项：见 §六，共 7 项，均非问题

## 门禁结果汇总

freeze rc=0（8/8）· p8 extract 150/150 · p8 compare CLEAN（keydiff=[137,138]）·
occlusion 0 flags（自检 OK）· boxtitle 0 DEFECT / 0 OBSERVE · spill_sweep 0 SPILL / 80 OBSERVE ·
print/web 文字层逐字节相同（48493 字节）· P8 最小字号 10.125 pt ·
TO-FILL 21 处四处一致（P1 7、P4 2、P6 12）· 29-N 席位/得票数字 0 处 ·
Villamarín 全版 0 命中、La Cartuja 每层恰 1 次 · Q75 正确（jugando 0 命中）·
D3/BREVES/RAE/Copa R2/J16/UCL/DLE/桥假/El Gordo 全部全新外部核实通过 ·
8 版卡片逐版目检通过 · SVG 哈希 8/8 与 KIT §9 一致（仅 P4 含修复）。

## 后续

- 本轮定稿范围为填数前版本。29-N 填数（P1/P6 19 处）与 LaLiga 第 16 轮填数（P4 2 处）完成后
  重渲染，须再做完整一轮全量校对，方可最终交付。
