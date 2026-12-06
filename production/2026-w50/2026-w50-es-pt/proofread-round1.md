# 校对报告 — La Lucerna · VOL.7 · 西班牙语 × 葡萄牙语读者版（2026-W50）· 第 1 轮独立校对

- **刊期**：2026-12-07（周一）至 2026-12-13（周日），VOL.7
- **校对对象**：`production/2026-w50/2026-w50-es-pt/` — 8 张渲染卡 `cards/*.png`、print PDF `La-Lucerna-VOL7-es-pt.pdf`（2,095,693 B）、web PDF `La-Lucerna-VOL7-es-pt-web.pdf`（400,831 B）、8 页 SVG `svg/`、文本导出 `2026-w50-es-pt.text.md`（47,372 B）、`ABSTRACT.txt`、`registry.json`
- **校对员**：独立校对员（第 1 轮，与构建者、核心校对员无关），本轮只认渲染成品
- **校对日期**：2026-11-30
- **依据**：SOP 全文（本地版 commit 1462daca，尤其 §8 校对闭环、附则一几何审计、§1.1 视觉规范、§5 题量）；核心 `production/2026-w50/core-es/`（round2 定稿本）与趋势池 `hidden_files/w50/trends/es.md`；构建者 KIT 仅作参考，全部结论自行核验
- **结论：未定稿。本轮发现问题 1 项（重大），0 项中等，0 项轻微。** 按 SOP §8 循环规则：修复源码 → 整期重渲染 → 从头再做第 2 轮全量校对，直到一整轮零问题才算定稿。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-pt-proof1/`（门禁日志与文字层提取均存于此）

---

## 一、问题清单

### 重大

#### F1（重大）— P5 练习第 75 题答案键错误：`jugando` 应为 `jugar`

- **页码**：P5 练习 C「EL GERUNDIO」第 75 题；答案印在 P8「— Página 5 —」答案区。
- **原文引用**（题干，P5，PNG 目检 + PDF 文字层 + SVG 三层一致）：
  > `La gente no deja de ___ a GTA VI. (jugar)`
- **原文引用**（答案键，P8，PNG 目检 + PDF 文字层第 2189 行 + `.text.md` 第 1712 行三层一致）：
  > `75. jugando — jugar → jugando`
- **正确写法**：`75. jugar — dejar de + infinitivo`（葡语简析可写 `jugar — deixar de + infinitivo`）
  即题面完整句应为 `La gente no deja de jugar a GTA VI.`。
- **为什么错**：
  1. `dejar de` 后接动词不定式，不接动名词。`no deja de jugando` 在西班牙语里不成立（RAE《Nueva gramática》perífrasis verbales：`dejar de + infinitivo`）。
  2. 本期 P5 正文自己就是正确用法：`El juego no se apaga porque la gente no deja de jugar con él.`（`no deja de jugar`）——同一期里正文与答案键自相矛盾，读者按答案键学到的就是错句。P7 A2 专栏亦明言 `«he» nunca va con infinitivo`，同属“动词短语后接不定式/分词不可混用”的规则意识。
  3. 该题所在 C 节标题为「EL GERUNDIO / Complete com o gerúndio (-ando / -iendo)」，答案键 `jugando` 看似贴合节标题，实为误导：这道题考的正是 `dejar de + 不定式` 这一固定搭配，正确答案只能是 `jugar`。
- **核实来源**：
  - 语法规则：`dejar de + infinitivo`（RAE《Nueva gramática》perífrasis verbales；另见本版 P5 正文原句 `no deja de jugar` 的自我印证）。
  - 本版四层逐字核对：P5 题干（`cards/p5-juventud.png` 目检、`print-plain.txt` 第 1338 行、SVG）、P8 答案键（`cards/p8-ejercicios.png` 目检、`print-plain.txt` 第 2189 行、`.text.md` 第 1712 行）、登记源（`registry.json` 第 75 条 `key: "jugando"`、`content56.py` 第 90 行 `e.ex("B1", "Completar frases", "jugando", "jugar → jugando", ...)`）——错误在登记表一层，不在排版一层。
  - 机械门 `p8.py compare` 对本版判 CLEAN，正是因为核心与本版错得一致——机械比对查不出这种错，只有逐题复核题干与答案的语义才能查出（本轮已逐题重推，见 §三.1）。
- **错误来源（重要）**：该错误**源自核心**，非本版扩散引入。核心 `2026-w50-es-es.text.md` 第 1889 行同样印 `75. jugando — jugar → jugando`。核心 round1/round2 均未查出（round2 §3.1 甚至把 Q75–78 记为“动名词全部正确”——该判断是错的）。
- **核心侧已修，但本版构建于核心 fix3 之前**：核心修复员已于 2026-11-30 ~18:00 UTC 在 `core-es/content56.py` 第 90 行改好（`key: "jugar"`，`note: "dejar de + infinitivo"`；见 `scratch-es-fix3/FIX3-LOG.md`，发现方为 es-ko 版第 1 轮校对报告 F1）。本版 `content56.py` 第 90 行仍为旧值，说明本版构建于 fix3 之前，未同步该修复。**本版修复时照搬核心 fix3 的改法即可**（只改第 75 题登记键与简析，题干不动）。
- **关于 C 节标题**：核心 fix3 已裁定最小修复只改答案键，节标题不动（FIX3-LOG）。本轮同意该裁定，不另立问题；但建议修复时在 Q75 简析里点明 `dejar de + infinitivo` 为例外（即上述正确写法本身已含此说明），以免学习者被节标题误导。
- **分级理由**：答案键错误直接教错语法，且与本期正文矛盾；语言学习类出版物中答案键错误为重大。

---

## 二、机械门禁复跑结果（独立复跑，非轻信构建者输出）

| 门禁 | 复跑结果 | 证据 |
|---|---|---|
| `tools/p8.py extract --total 150` | 通过：**150/150**，编号 1–150 连续无缺重 | `scratch-es-pt-proof1/p8extract-proof1.log`、`.json` |
| `tools/p8.py compare`（freeze-baseline 复现核心 P8 vs 本版 P8） | **CLEAN**：missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138] | `p8compare-proof1.log` |
| keydiff 137/138 说明 | 非失败：两题为翻译题，键本身即译文句子，葡语版写葡萄牙语句子（137 `Terça-feira é a festa da Imaculada.`、138 `Na segunda-feira fazemos ponte em Madrid.`），属工具说明中「key diffs are informational」情形 | 同上；另见 §三.1 |
| `tools/freeze.py diff`（已发核心 SVG vs 本版 SVG） | exit 0；新增 CJK 字符 7，全部为全角空格 U+3000（家具分隔符）；新增 Latin 字符串 467（葡萄牙语讲解层，预期内） | `freeze-proof1.log`、`.json` |
| `tools/freeze.py diff`（freeze-baseline 复现核心 vs 本版 SVG） | exit 0；新增 CJK 字符 7（同上）；新增 Latin 字符串 443；长删除串 27 条逐条核查：26 条为 P8 答案切分残片（句子本身完整保留在本版 P8 文本中，如 `El domingo votamos en España`），1 条 `111. arancel — FundéuRAE 2025` 为葡语简析改写后的断片（答案 `arancel` 在场）——**无西班牙语句丢失** | `freeze-baseline-proof1.log`、`.json` |
| `tools/occlusion_audit.py svg/` | 通过：自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** | `occlusion-proof1.log`、`.json`（`flag_count: 0`） |
| `sweep_text_overflow.py`（栏头出框扫查） | 通过：**0 flags**（right>1890 或 y>2690） | `sweep-proof1.log` |
| print/web PDF 文字层 | 通过：PyMuPDF 提取均为 **47,457 字节**，与 KIT §1 所列值一致；`pdftotext`（plain）均为 48,431 字节，逐字节一致（`cmp` IDENTICAL）；`-layout` 提取均为 109,938 字节，逐字节一致 | `print-plain.txt`、`web-plain.txt`、`print1.txt`、`web1.txt` |
| PDF 页数 / 版面 | 通过：print 与 web 均为 8 页，1462.5 × 2025 pt | `pdfinfo` |
| P8 答案最小字号 | 通过：实测 **10.125 pt**（P8 全部 391 个 span 的最小值；仅 10.125 与 10.5 两档低于 11.25 pt），高于 SOP §1.1 下限 9.75 pt | `p8fontsize-proof1.log`（PyMuPDF） |
| 文件哈希与 KIT §9 核对 | 通过：print `470cb897…`、web `55d13e60…`、`.text.md` `df3c5820…`、`ABSTRACT.txt` `b1f884d5…` 与 KIT §9 所列实测值**逐个一致** | 本轮实测 |
| TO-FILL 残留 | **22 处**，SVG / PDF 文字层 / 文本导出三处一致；分布 P1 7、P4 3、P6 12 | `grep -o TO-FILL` 逐处计数 |
| 注册表 vs 印刷键 | 1–149 全部一致；唯一差异为 Q150（开放写作题：注册表键为 `(Questão aberta; modelo abaixo)`，印刷键为 `✓`），属预期表示差异，非错误 | 本轮比对 |

门禁日志存档：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-pt-proof1/`（`p8extract-proof1.log/.json`、`p8compare-proof1.log`、`freeze-proof1.log/.json`、`freeze-baseline-proof1.log/.json`、`occlusion-proof1.log/.json`、`sweep-proof1.log`、`p8fontsize-proof1.log`、`print-plain.txt`、`web-plain.txt`、`print1.txt`、`web1.txt`）。

---

## 三、本轮全量校对覆盖与结果（SOP §8，从头全量，非只验已知点）

### 3.1 全部 150 题答案逐题复核

150 题逐题对题面、原文、图表重推，**除 F1（Q75）外全部正确**。其中易错点：

- 选民总数加法 35,958,711＋2,769,645＝38,728,356 ✓；11-29→12-23 共 24 天 ✓；El Gordo 净奖 400,000－20%×(400,000－40,000)＝328,000 ✓；欧冠皇马 5 胜 15 分第一、巴萨 12 分第四 ✓；D'Hondt 3% 门槛、350/176 ✓；68.2%（18:00）与「比 2023 年同一时刻高约 15 个百分点」✓。
- 配对题：Q25–28（puente→c、festivo→a、Inmaculada→b、trasladar→d）、Q52–55（jornada→b、fase liga→d、eliminatoria→a、pleno→c）、Q141–144（escrutinio→b、escaño→c、mayoría→d、pacto→a）全部与选项定义一致。
- 比较级/最高级：Q56 más importante、Q57 muchísimos、Q58 peor、Q59 mejor ✓；现在完成时 Q16–20、Q60–64、Q101–103 变位全部正确（he votado / has viajado / hemos visto / ha encendido / han comprado；ha sumado / ha ganado / ha empezado / ha enfrentado / ha terminado）。
- 动名词 Q76–78 正确：Q76 `están estudiando`、Q77 `está cantando`、Q78 `están viajando`，题干均为 `estar + 动名词` 结构 ✓。**只有 Q75 例外**（`dejar de` 后必须是不定式，见 F1）。
- 阅读题 Q129–132 与 P8 短文一致：Lucía 周日上午在 Sevilla 投票、Diego 周一 7 日连休、两人都按日期读结果、最佳标题 B「Dos ciudades, un puente」✓。
- 翻译 Q137–140：葡西对照准确（137 `Terça-feira é a festa da Imaculada.` ← `El martes es la Inmaculada.`；138 `Na segunda-feira fazemos ponte em Madrid.` ← `El lunes hacemos puente en Madrid.`；139 `El escrutinio general es del 4 al 7 de diciembre.` ← `A contagem oficial é de 4 a 7 de dezembro.`；140 `Cada escaño tiene que contar.` ← `Cada lugar tem de contar.`）✓。
- 对话 Q145–149（décimo / cuesta·20 欧元 / sorteo 22 日 / mercado / cierra）✓；范文题 Q150 标注 ✓。
- P8 综合评估复测 P1–P7 事实属设计：Q93/Q127（18:00 投票率 68.2%）、Q48/Q124（巴萨客战马拉加 18:30）、Q40/Q128（词典 99,990 词条）、Q51/Q123（国王杯第二轮 12 月 1–3 日）等为 P8 对前版内容的复测，题干相同、选项顺序有别，属综合评估的既定做法，非编号或内容错误，不列为问题。

### 3.2 编号、级别、按版题量

- 编号 1–150 连续无缺重（p8 extract 150/150；P8 印刷键 150/150）。
- 按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38，合计 150 ✓（与 KIT 一致；P8 印刷分栏实测 A 113–120、B 121–128、C 129–132、D 133–136、E 137–140、F 141–144、G 145–149、H 150）。
- 按级别（按 8 张 PNG 逐题徽章人工点数）：**A2 47 / B1 75 / B2 28**，与 KIT 一致。

### 3.3 日期与星期（全部用 `date`，Europe/Madrid 核验）

11-19 周四、11-21 周六、11-29 周日、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-16 周三、12-17 周四、12-22 周二、12-23 周三；文中全部星期表述与之相符（含：RAE 投票 12-03 周四、新程序 12-10 周四、32 强 12-16–17 周三–周四、El Gordo 12-22 周二、新议会 12-23 周三、Navarra 节日 12-03 周四、GTA VI 发售 11-19 周四、马德里灯光 11-21 周六）。

### 3.4 西班牙语正文冻结（核心层一字未动）

- freeze 差分 exit 0（两路对照，见 §二）；长删除串逐条核查，无西班牙语句丢失；新增串均为葡萄牙语讲解层与版式重切分残片。
- `.text.md` 中 CJK 表意文字/假名/韩字 **0 个**（仅全角空格 U+3000 ×101 与全角括号 2 个，属家具分隔符）；源码 `content*.py`／`bslib4.py` 中汉字 **0 个**（`svglib.py` 的 20 个汉字全在注释/文档字符串中，与核心同文件逐字一致，不印刷）。
- 核心 round1 的 F1–F9 修复均已在本版印刷品中到位：Q63「El sorteo enfrenta al Sestao con el Villarreal」（P4 PNG 目检）、Q73 答案 `exámenes`（P8）、P2「22,2 metros.」、P3「EL GORDO, EN TRES DATOS」第三条为 El Gordo 新球数据、P5 标题与正文均为「tres semanas después」、Q62 含「La segunda ronda de la Copa」、Q60/Q64 为欧冠 J5 已赛事实、P6 正文「el escrutinio en cada mesa」与 Q89「El escrutinio en las mesas empieza…」。

### 3.5 讲解层为原生葡萄牙语（非机器翻译腔，逐项对照正文）

- P1–P7 全部词注、栏目副标题、练习说明、P7 专栏讲解、易错诊所说明、金句译文、读者园地说明、下期预告、P8 答案简析均为葡萄牙语；无中文讲解残留（见 §3.4），无西班牙语讲解层误留（抽查：P1 家具 `SEMANÁRIO ESPANHOL VOL.7 TEXTOS EM ESPANHOL EXPLICAÇÕES EM PORTUGUÊS`、`Página {n} de {total}`；P2 `Nota — el puente = ponte (feriado prolongado)`；P7 `Depois de he vem o particípio.`／`Puente é masculino.`／`Depois de quando, o futuro vai para o subjuntivo.`；P8 `Respostas e notas — por página, procure o número`／`Uma nota por questão ✓ marca a redação`）。
- 注释的词均真实出现在正文里（抽查与核心 round2 §3.5 同清单，葡语释义无错译：`trasladar` = adiar、`laborable` = dia útil、`el décimo` = bilhete、`la mayoría absoluta` = maioria absoluta、`el pleno de victorias` = pleno de vitórias、`el modesto` = equipa modesta）。
- P7 本周金句 8/8：西班牙语原文逐字与 P1–P6 正文一致，葡语译文准确，页码标注正确（P1/P1/P2/P2/P3/P4/P5/P6）。
- `ABSTRACT.txt`：一行葡萄牙语摘要，无 ASCII 双引号，含刊名、目标语、主题（29-N、ponte、El Gordo、La Liga、Champions、GTA VI）、150 题与 A2–B2 分级，事实只取本期内容。

### 3.6 目录、跨版引用、页码、级别徽章

- P1 目录 7 条版名、级别与实际各版一致（P2 A2、P3 A2→B1、P4 B1、P5 B1、P6 B2、P7 A2→B2、P8 todos）。
- P1→P2/P3/P6、P2→P7（「las mejores salen en la página 7, Cartas de los lectores」）、P3→P4、P4→P6 的版面指引均指向正确版面；P1「UNA SEMANA, TRES CITAS」三事（周一 7 桥假、周二 8 Inmaculada＋Barça–City、周日 13 第三支蜡烛＋Atlético–Valencia）与 P2/P4/P3 一致。
- P4 赛程表 10 场与正文逐场一致（日期、时间、球场：La Cerámica、Villamarín、Riazor、Anoeta、Bernabéu 均正确；周一 14 日 Espanyol–Celta 标注「fuera de esta semana」正确）。
- 页脚「Página N de 8」8 版齐全；刊头 VOL.7、刊期「SEMANA DEL 7 AL 13 DE DICIEMBRE DE 2026」正确。
- P8 范文「Mi puente de diciembre」：`content8.py` MODELO 实测 **99 词**（本轮按源码字面重数亦为 99 词）；内容自洽（周一 7 连休、周二 8 Inmaculada、周五 11 第 16 轮开赛、周日 13 第三支蜡烛、周二 22 El Gordo）。

### 3.7 事实抽查（对照趋势池 T-01…T-16）

桥假九自治区＋梅利利亚名单与 T-02 一致；马德里灯光 11-21 点亮、1,400 万＋LED、250＋处、Sol 树约 37 米、Cibeles 22.2 米（T-04）；Plaza Mayor 市场 11-27–12-31、104 摊（T-04）；Belén 500＋人物、约 130 m²（T-04）；El Gordo 2,870M（比 2025 年多 98M）、205 系列、100,000＋1,807 新球（T-06）；LaLiga J16 全部赛程（T-07）；欧冠 J6 五场（T-08，皇马 J5 全胜 15 分第一、巴萨第四 12 分）；RAE 12-03 投票、三分之二、DLE 10-30、99,990 词条、约 209,000 义项（T-11）；年度词 human/mogging/maxxing 与 Oxford 12-01、FundéuRAE 2025 年 arancel 12-17（T-12）；圣诞消费 482.90 欧元、31% 用 AI（T-14）；GTA VI 11-19 发售、#gta6 103.8M、#huelga 96.6M、#mercadona 85.3M、Cocoteo FM 与三位西班牙歌手（T-10）；29-N 18:00 投票率 68.2%、Sánchez 致电 Feijóo 祝贺（T-15）；新议会 12-23 周三 10:00 成立（趋势池 T-15 正文与 §6 决策行均有此时间）。

### 3.8 8 版逐版看图

8 张 PNG 全部目检，无溢出、无重叠、无压页脚、无细线穿字（几何审计 0 flags 与出框扫查 0 flags 佐证）；图片与出处：P1 投票箱线描标注「Ilustración de la redacción, no una fotografía」＋「Ilustración: La Lucerna」；P3 Teatro Real 1853 照片标注「Fotografía: Charles Clifford, 1853 — dominio público (Wikimedia Commons)」；P7 中世纪祈祷书图注「Manuscrito medieval — dominio público」；P8 天鹅钢笔「Pluma de cisne — dominio público (Wikimedia Commons)」。

---

## 四、核实通过清单

- **TO-FILL 22 处均诚实占位、无预写**：P1 结果框 7 处、P4 赛果 3 处、P6 结果表 12 处；SVG / PDF 文字层 / 文本导出三处计数一致，均为 22。无预写比分/席位/得票。
- **正文零席位数字（大选红线）**：PDF 文字层检索 132/133/134/184/186/187 均无命中——仅有的 132/133/134 出现为题号 132–134 本身。趋势池 R-01 所列流传数字（PP 132/133/134 等）无一进入正文。
- **P6 正文 Sánchez 致电 Feijóo 与结果框 TO-FILL 的一致性要求已写入 KIT §6**：填数轮填入 P1 结果框「得票胜者 / 席位胜者」与 P6 结果表时，胜者须与正文一致（PP / Feijóo 为胜者）；若官方结果与正文胜者表述冲突，须先改正文、再填数框，不得只改一边。本轮核实：P6 正文仍为「el presidente Sánchez llamó a Feijóo para felicitarle por la victoria」，与 KIT §6 表述一致；结果框仍为 TO-FILL，无矛盾可犯。
- **W49 承诺兑现**：趋势池 §5 所列 W49 预告五项（29-N 正式结果、圣诞临近、读者来信、欧冠继续、El Gordo 临近）本期全部出现：P1/P6 结果（TO-FILL 待填）、P2/P3 圣诞（灯光/市场/将临期）、P7 读者园地（Marta 示例信＋双语披露，承诺顺延 VOL.8）、P4 欧冠 J6、P1/P3 El Gordo。P7 下期预告为 VOL.8。
- **三项待核实均未写入正文**：国王杯 1/16 抽签日未写（只写 32 强比赛日 12-16–17）；Doomsday 上映日未写（P3 电影段无此片）；FundéuRAE 年度词公布日期未写（P7 只写「12 月选」，2026 年「aún no se conoce」）。处理符合「核实不了就不用或只写已确认的部分」。
- **P7 读者园地**：Marta 示例信明确标注「（ejemplo, escrito por la redacción）」，附西/葡双语编辑部说明（「sin cartas reales al cierre… la promesa pasa al VOL.8」），无编造来信。
- **P6 图表柱长非严格按比例**：同核心 round2 §四记录——「EL CONGRESO」176/174 两柱与「¿CUÁNDO SE SABE EL RESULTADO?」1/4/24 天三柱均为示意长度，但每柱均带数字标注，Q87 等读图题按标注数字作答，不构成错误，不列为问题。

---

## 五、说明（不计入问题数）

- **F10 留白带**：P2/P3/P5/P6/P7 中部留白带仍在（P5 第 2–4 栏中部最明显，其余四版同 pattern）；SOP 未规定版面填满率，核心 round1 本身定性为「不阻塞」的版式观察，核心 round2 按原定处理接受。本轮同理：观察，未改（非阻塞）。
- **P7 牛津年度词一句的时态（填数轮可顺带处理，不阻塞）**：P7 B2 栏写「Oxford anuncia la suya el 1 de diciembre」——建版日 11 月 30 日时 12 月 1 日未到，用现在时合理；但本期刊期 12 月 7–13 日，读者读到时公布已发生。事实本身（12 月 1 日公布、四位候选词）无误，Q112 答案（12 月 1 日）不受影响。建议填数轮若已知获奖词，顺带把该句改为过去时并补获奖词；未知则保持原样。本轮不列为问题（西班牙语报刊现在时叙述近期事件属常规用法，且非事实错误）。——与核心 round2 §五同一定性。
- **核心侧附带发现（非本版问题，记录在案）**：已发核心 `core-es/svg/p8-ejercicios.svg` 只含 P8 本版练习的 38 条答案（编号 1–38，实为 P8 练习 113–150 的重编号），与核心 KIT §9 记录的 P8 哈希 e8c7d98ffd46b208… 不符、与核心 print PDF（150 条答案）不一致；系先前单文件重跑覆盖所致（本版 KIT §8 已记录；es-ko 版第 1 轮校对报告 §二.2 亦有相同发现）。本版 P8（150 条）对照 freeze-baseline 复现核心为 CLEAN，不受该覆盖影响；修复该 SVG 属核心侧工作，未在本任务内处理。本轮 freeze 差分对照已发核心时 P8 出现大额增减串即由此造成，已逐条核查并排除（见 §二 freeze-baseline 行）。
- **核心 fix3 的重渲染状态**：FIX3-LOG（`scratch-es-fix3/FIX3-LOG.md`）在“重渲染与门禁（待补）”处截断，本轮未核实核心 fix3 是否已重渲染并复跑门禁；本版修复不依赖该状态（照搬其源码改法即可），但协调员在合并核心 fix3 前应补齐该日志。

---

## 六、未验证清单

- 实时外部事实（如 Oxford 12 月 1 日公布结果、RAE 12 月 3 日投票结果）未用公开网络复核——本期建版时（11 月 30 日）这些事件尚未发生，趋势池为核验依据；其结果属于填数轮/下期核对范围，不属于本轮定稿条件。
- 网站封面（cover.json / 封面块 / 动图）不在本版校对范围内，未核验。
- 入仓、推送、Discord 投递不在本轮范围内（本轮只校对、不修构建源码、不 commit、不 push、不发 Discord；本轮全程未改动任何版面文件）。

---

## 七、结论

**本轮完整全量校对发现 1 个问题（重大）：F1，P5 第 75 题答案键 `jugando` 应为 `jugar`。其余全部通过：150 题中其余 149 题逐题重推正确；西班牙语正文冻结；讲解层为原生葡萄牙语；TO-FILL 22 处原样保留；几何审计与出框扫查 0 标记；8 版逐版看图无版式缺陷；机械门禁独立复跑全绿。**

修复路径（按 SOP §8）：修 `2026-w50-es-pt/content56.py` 第 90 行登记键（`jugando` → `jugar`，简析 `jugar → jugando` → `deixar de + infinitivo`，与核心 fix3 的 `dejar de + infinitivo` 对应）并同步 `registry.json` → 整期重渲染 → 从头再做第 2 轮全量校对，直到一整轮零问题才算定稿。另注意：es-ko、zh-cn、zh-tw 等同题同错的扩散版须同步核查（核心 fix3 发现方 es-ko 报告已有此建议；本版只负责 es-pt，不越界修他版）。

---

*校对员：独立校对员（W50 西班牙语 × 葡萄牙语读者版，第 1 轮）· 2026-11-30*
*门禁日志：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-pt-proof1/`*
