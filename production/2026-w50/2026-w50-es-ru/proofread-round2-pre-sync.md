# 校对报告 — La Lucerna · VOL.7 · 西班牙语 × 俄语读者版（2026-W50）· 第二轮独立校对

- **刊期**：2026-12-07（周一）至 2026-12-13（周日），VOL.7
- **校对对象**：`production/2026-w50/2026-w50-es-ru/` — 8 张渲染卡 `cards/*.png`、print PDF `La-Lucerna-VOL7-es-ru.pdf`（2,264,858 B）、web PDF `La-Lucerna-VOL7-es-ru-web.pdf`（545,580 B）、8 页 SVG `svg/`、文本导出 `2026-w50-es-ru.text.md`（54,105 B，1,973 行）、`ABSTRACT.txt`、`WEEKLY-KIT.md`
- **校对员**：独立校对员（第 2 轮，与构建者无关），本轮只认渲染成品
- **校对日期**：2026-12-01
- **依据**：SOP 全文；核心 `core-es/`（round2 零问题定稿）作对照；第 1 轮报告（`proofread-round1.md`，2 个问题：F1 Q75、F2 词注桥 `(CERA)`）仅作问题清单来源，全部结论本轮独立重做、逐项重验
- **结论：本轮发现 0 个问题——定稿（填数前）。**第 1 轮的 2 个问题均已修复落地（见 §一）；150 题逐题重推全部正确；全部机械门禁复跑通过；P1–P8 逐页目检无溢出、无重叠。22 处 TO-FILL 仍待填数轮执行，填数后按 SOP 须再做完整一轮校对。
- **门禁日志**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-ru-proof2/`（`q75-f2-check.log`、`q75-f2-check2.log`、`pdf-layers.log`、`bridge-check.log`、`p8extract-proof2.log`、`p8compare-proof2.log`、`occlusion-proof2.log/.json`、`freeze-proof2.log/.json`、`freeze-check.log`、`freeze-long-del.log`、`sweep-proof2.log`、`keycheck-proof2.log`、`headers-proof2.log`、`counts-proof2.log`、`modelo-proof2.log`、`ru-print.txt`、`ru-web.txt`、`ru-print-pdftotext.txt`、`ru-web-pdftotext.txt`）

---

## 一、第 1 轮问题修复核验（逐项确认）

### F1（主要）Q75 答案键 `jugando` → `jugar`：已修复，五处逐一确认

| 位置 | 核验结果 |
|---|---|
| P8 SVG（`svg/p8-ejercicios.svg`） | 印 `75. jugar — dejar de + инфинитив`（剥离标签后全文检索确认） |
| print PDF 文字层 | 印 `75. jugar — dejar de + инфинитив`（PyMuPDF 提取，上下文：`74. puente — puente = длинные выходные 75. jugar — dejar de + инфинитив 76. estudiando — estudiar → estudiando`） |
| web PDF 文字层 | 同 print，逐字节一致（见 §二） |
| `.text.md` | 第 1736 行：`75. jugar — dejar de + инфинитив` |
| `registry.json` | 第 75 条：`"n": 75, "page": 5, "level": "B1", "key": "jugar", "note": "dejar de + инфинитив"` |
| 题头桥接句（读者母语注意句） | P5 卡片、C 节标题下印 `Внимание: после dejar de употребляется инфинитив.`（P5 SVG 剥离文本、`.text.md` 第 1039 行、print 文字层三处均确认）；题干仍为 `La gente no deja de ___ a GTA VI. (jugar)`，与答案键一致 |
| `jugando` 全版命中 | **0**：8 张 SVG、`.text.md`、`registry.json`、7 个源码文件（`content*.py`、`bslib4.py`）均为 0；print/web 两 PDF 文字层均为 0 |

语法复核：`dejar de + 不定式`，本期 P5 正文原句 `El juego no se apaga porque la gente no deja de jugar con él.` 与答案键现已一致，无自相矛盾。

### F2（次要）P1 词注桥补 `(CERA)`：已修复，正文两处未动

- 词注桥：`.text.md` 第 48 行印 `el voto exterior (CERA) = голоса из-за рубежа`（行内换行，`el voto` 在第 47 行末）；print/web 文字层第 53 行同文；P1 卡片目检同文。
- 正文两处 `el voto exterior, el CERA` 均未动：P1 正文（print 文字层第 36–37 行跨行：`…también el voto / exterior, el CERA.`）、P6 正文（print 文字层第 1012 行：`incorporan el voto exterior, el CERA,`）。
- P1 SVG 中 `CERA` 出现 2 次（词注桥 1 次＋正文 1 次），与修复后状态一致。

---

## 二、机械门禁复跑结果（独立复跑，非轻信 KIT 输出）

| 门禁 | 复跑结果 | 证据 |
|---|---|---|
| 文件哈希与 KIT §9 核对 | 通过：print PDF `228f9957…`（2,264,858 B）、web PDF `0cd90a36…`（545,580 B）、`.text.md` `450b9758…`（54,105 B）、`ABSTRACT.txt` `82b30ed4…`，与 KIT §9 所列**逐个一致**；8 张 SVG 哈希与 KIT §9 所列逐个一致（P1 `2e41d2be…`、P2 `691126d3…`、P3 `68bea91a…`、P4 `2f218188…`、P5 `08eb2bff…`、P6 `52d055be…`、P7 `754d2376…`、P8 `1761f8f6…`） | 本轮实测 |
| `tools/p8.py extract --total 150` | 通过：**150/150**，编号 1–150 连续无缺重 | `p8extract-proof2.log` |
| `tools/p8.py compare`（vs 已修复核心 P8，150 条） | **CLEAN**：missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]（翻译题，见 §三） | `p8compare-proof2.log` |
| `tools/freeze.py diff`（vs 已修复核心 SVG） | exit 0；新增 CJK 字符 8，全部为全角空格 U+3000；新增 Latin 字符串 136；**长西班牙语删除串（>40 字符）0 条**（P1–P8 逐页核查）；P8 新增 Latin 串均为答案键切分残片（含 `75. jugar — dejar de + `），无内容丢失 | `freeze-proof2.log/.json`、`freeze-long-del.log` |
| `tools/occlusion_audit.py svg/` | 通过：自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** | `occlusion-proof2.log/.json` |
| `sweep_text_overflow.py`（出框扫查） | **0 flags**（right>1890 或 y>2690），ru 版 | `sweep-proof2.log` |
| print/web PDF 文字层 | 通过：PyMuPDF 提取均为 54,698 字节，逐字节一致；`pdftotext` 均为 **55,755 字节**（与 KIT §7 一致），逐字节一致；均为 8 页，1462.5 × 2025 pt | `ru-print.txt`、`ru-web.txt`、`ru-print-pdftotext.txt`、`ru-web-pdftotext.txt` |
| P8 答案最小字号 | 通过：PyMuPDF 实测 **10.125 pt**（P8 全部 span 最小值；860 个 span），高于 SOP §1.1 下限 9.75 pt | `pdf-layers.log` |
| REG vs P8 印刷键（复用 round1 `keycheck_ru.py`） | **KEY DIFFS 0**（150/150 键与页码均与 `registry.json` 一致；137/138 全句在 P8 SVG 文本中确认完整，见 §三） | `keycheck-proof2.log` |
| TO-FILL 残留 | **22 处**，SVG / PDF 文字层 / 文本导出三处一致；分布 P1 7、P4 3、P6 12 | 逐 SVG 计数 + PyMuPDF 逐页计数 |

注：PyMuPDF 提取 54,698 字节与 round1 的 54,588 字节之差，系同步后重渲染的文字层变化（Q75/F2 两处改动），print 与 web 两版提取值相同、逐字节一致，`pdftotext` 55,755 字节与 KIT §7 一致，无异常。

### P1/P7 栏头溢出重点复核（fanout-B 已知缺陷点）

用扫查脚本同款字体实测（PIL 按声明字体测宽）：

| 栏头 | 字号 | 实测右缘 | 栏右缘 | 结论 |
|---|---|---|---|---|
| P1 `EN ESTA EDICIÓN　В этом выпуске` | 20.5 pt | **1843.9 px** | 1861 px | 在框内（余 17.1 px） |
| P7 `ERRORES TÍPICOS　Типичные ошибки` | 18.5 pt | **1843.8 px** | 1861 px | 在框内（余 17.2 px） |

与 round1 实测（1843.9 / 1843.8）逐值一致；P1、P7 卡片目检栏头完整在栏内，无出框残留。

---

## 三、本轮全量校对覆盖与结果（SOP §8，从头全量，不信任 round1 任何结论）

### 3.1 全部 150 题答案逐题重推：**150/150 正确，0 问题**

逐题对题面、原文、图表重推（题干与答案键均逐字核对，非只看答案栏）。易错点复核：

- **Q75 `jugar`**（本轮修复点）：`dejar de + 不定式`，与 P5 正文 `no deja de jugar` 一致 ✓。
- Q73 `exámenes` ✓；Q60–Q64 现在完成时五题全部为出版前已完成事实（欧冠 J5、皇马 5 胜、国王杯第二轮 12-01 已开始、11-23 抽签、皇马 J5 第一）；Q62/Q63 限定词齐全（「La segunda ronda de la Copa…」「El sorteo ha enfrentado al Sestao con el Villarreal」）；Q76–Q78 `estar + 动名词`（estudiando / cantando / viajando）正确。
- 配对题 Q25–28（puente→c、festivo→a、Inmaculada→b、trasladar→d）、Q52–55（jornada→b、fase liga→d、eliminatoria→a、pleno→c）、Q141–144（escrutinio→b、escaño→c、mayoría→d、pacto→a）全部与选项定义一致。
- 比较级/最高级 Q56 más importante、Q57 muchísimos、Q58 peor、Q59 mejor ✓；现在完成时 Q16–20、Q101–103 变位全部正确。
- 阅读题 Q129–132 与 P8 短文一致（Lucía 周日上午在 Sevilla 投票、Diego 周一 7 日连休、两人都按日期读结果、最佳标题 B「Dos ciudades, un puente」）✓。
- 翻译 Q137–140：Q137 `El martes es la Inmaculada. → Вторник — праздник Непорочного Зачатия.`、Q138 `El lunes hacemos puente en Madrid. → В понедельник у нас длинные выходные в Мадриде.` 俄语译文准确；Q139/Q140 回译准确。**p8.py 提取键 `Вторник` 系解析残影属实**：键内本身含 ` — `，工具按首个破折号切分所致；印版（P8 卡片、PDF 文字层、`.text.md` 第 1882 行、SVG 文本、`registry.json` 137 号键）均为完整句 `137. Вторник — праздник Непорочного Зачатия. — Сверься с оригиналом`，印版正确，非缺陷。Q138 全句亦完整在印。
- 对话 Q145–149（décimo / 20 欧元 / sorteo 22 日 / mercado / cierra）✓；范文题 Q150 标注 ✓；范文 `Mi puente de diciembre` 从 `content8.py` 的 MODELO 字符串实测 **99 词**（逐词点数：`Vivo(1)…semana(99)`），内容自洽（周一 7 连休、周二 8 Inmaculada、周五 11 第 16 轮开赛、周日 13 第三支蜡烛、周二 22 El Gordo）。

### 3.2 编号、级别、按版题量

- 编号 1–150 连续无缺重（p8 extract 150/150；REG vs 印刷键 150/150，页码归属 1–8 页全对）。
- 按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38，合计 150 ✓（`registry.json` 实测）。
- 按级别：A2 47 / B1 75 / B2 28（`registry.json` 实测）。按题型（俄语）：Дополнить предложения 47、Выбрать ответ 51、Подобрать пары 12、Верно или неверно 9、Составить предложения 7、Преобразовать предложения 6、Заполнить пропуски 13、Перевести 4、Сочинение 1。

### 3.3 日期与星期（全部用 `date`，Europe/Madrid 重验）

11-19 周四、11-21 周六、11-29 周日、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-16 周三、12-17 周四、12-22 周二、12-23 周三、10-30 周五、11-03 周二、11-18 周三、10-25 周日、11-26 周四；文中全部星期表述与之相符。另核：11-29 至 12-23 为 24 天（Q87 C 正确）；12-06 周日为 Día de la Constitución（Q118 B 正确）。

### 3.4 西班牙语正文冻结核查

- `freeze.py diff` exit 0：新增 CJK 仅 8 个全角空格 U+3000；**长西班牙语删除串（>40 字符）0 条**；删除串均为中文讲解层与版式重切分残片。
- 金句 8/8：正文各 1 次＋P7 各 1 次，卡片目检逐条确认（P7 每句附俄语译文与页码注 `Страница {n}` 正确；`.text.md` 栏交错导出致 naive 计数偏低，已用卡片目检与逐行 grep 排除假象——P3 `La tercera vela…` 与 P6 `Leer un resultado…` 两句正文原句在卡片与 `.text.md` 分行中均在场）。
- 核心 round1 的 F1–F9 修复点在本版全部落地（Q63、答案 73、P2「22,2 metros」、P5「tres semanas después」、Q60–Q64 已完成事实、P6「el escrutinio en cada mesa」与术语区分、P3「EL GORDO, EN TRES DATOS」第三条新球数据）；旧错句在 SVG、PDF 文字层、文本导出中均为 0 命中。
- 数字复核：El Gordo 净奖 400,000 − 20% × (400,000 − 40,000) = 328,000 ✓；P6 两图柱长带数字标注（176/174、1/4/24 天），Q87 等按标注作答 ✓；P4 赛程表 10 场与正文逐场一致。

### 3.5 俄语讲解层逐项对照正文

`.text.md` 全 1,973 行逐版精读：讲解层均为俄语原生重写，准确通顺，未见机器翻译腔；术语统一（`el escrutinio general` = официальный подсчёт、`hacer puente` = длинные выходные、`la Inmaculada` = Непорочное Зачатие、`el décimo` = билет（десятая часть）、`trasladar` = переносить（праздник）、`laborable` = рабочий день）。

- 金句俄语译注 8 条逐条核对，译文准确。
- 注释的词均真实出现在正文里（SOP §8.1）：逐版抽查词表均在场。
- 中文残留：`.text.md` 中统一汉字 **0 个**（仅全角空格 U+3000 与一对全角括号（），括号为核心原文继承）；SVG 中汉字仅 **3 个**——`三` `色` `蛾`，均在 P1 三色蛾 SVG `<title>Lucerna 三色蛾</title>` 元数据内，**不可见**，与核心同文。其余无中文残留。
- P1 顶栏俄语注 `НЕДЕЛЯ ПОДСЧЁТА　ИТОГОВ НЕТ` 与 ko/zh-cn 版映射一致，属同一 gloss 的各语翻译，非误译。

### 3.6 目录、跨版引用、页码、级别徽章

- P1 目录 7 条版名、级别与实际各版一致（P2 A2、P3 A2→B1、P4 B1、P5 B1、P6 B2、P7 A2→B2、P8 todos）。
- P1→P2/P3/P6、P2→P7、P3→P4、P4→P6 的版面指引均指向正确版面；P1「UNA SEMANA, TRES CITAS」三事与 P2/P4/P3 一致。
- P4 赛程表 10 场与正文逐场一致（日期、时间、球场均正确；周一 14 日 Espanyol–Celta 标注「fuera de esta semana」正确）。
- 页脚 `Страница {n} из 8` 8 版齐全；刊头 VOL.7、刊期「SEMANA DEL 7 AL 13 DE DICIEMBRE DE 2026」正确；页脚家具正确。

### 3.7 事实抽查

桥假九自治区＋梅利利亚名单与核心一致；马德里灯光 11-21 点亮、1,400 万＋LED、250＋处、Sol 树约 37 米、Cibeles 22.2 米；Plaza Mayor 市场 11-27–12-31、104 摊；Belén 500＋人物、约 130 m²；El Gordo 2,870M（比 2025 年多 98M）、205 系列、100,000＋1,807 新球、净奖 328,000 ✓；LaLiga J16 全部赛程；欧冠 J6 五场；RAE 12-03 投票、三分之二、DLE 10-30、99,990 词条、约 209,000 义项；年度词 human/mogging/maxxing 与 Oxford 12-01、FundéuRAE 2025 年 arancel 12-17；圣诞消费 482.90 欧元、31% 用 AI；GTA VI 11-19 发售、#gta6 103.8M、#huelga 96.6M、#mercadona 85.3M、Cocoteo FM 与三位西班牙歌手；29-N 18:00 投票率 68.2%、Sánchez 致电 Feijóo 祝贺。

### 3.8 8 版逐版看图

8 张 PNG 全部目检，无溢出、无重叠、无压页脚、无细线穿字（occlusion 0 flags 与出框扫查 0 flags 佐证）；图片与出处：P1 投票箱线描标注「Ilustración de la redacción, no una fotografía」＋「Ilustración: La Lucerna」；P3 Teatro Real 1853 照片标注「Fotografía: Charles Clifford, 1853 — dominio público (Wikimedia Commons)」；P7 中世纪祈祷书图注「Manuscrito medieval — dominio público」；P8 天鹅钢笔「Pluma de cisne — dominio público (Wikimedia Commons)」。

- **P1/P7 栏头**：实测右缘 1843.9 / 1843.8 px，均在 1861 px 栏内（见 §二），卡片目检完整在栏内。
- **P5**：C 节标题下桥接句 `Внимание: после dejar de употребляется инфинитив.` 清晰在印；Q75 题干 `La gente no deja de ___ a GTA VI. (jugar)` 在印。
- **P8**：答案栏 `75. jugar — dejar de + инфинитив` 卡片目检确认；全部 150 条答案在印，与 `.text.md` 一致。

---

## 四、核实通过清单

- **TO-FILL 22 处均诚实占位、无预写**：P1 结果框 7 处、P4 赛果 3 处、P6 结果表 12 处；SVG / PDF 文字层 / 文本导出三处计数一致，均为 22。无预写比分/席位/得票。
- **正文零席位数字（大选红线）**：print 文字层检索 184/186/187 均无命中；132/133/134 仅有的出现为题号 132–134 本身（题干与答案键）。P6 正文 Sánchez 致电 Feijóo 与结果框 TO-FILL 的一致性要求（KIT §6：填数时胜者须为 PP / Feijóo）仍待填数轮执行。
- **P7 读者园地**：Marta 示例信明确标注「（ejemplo, escrito por la redacción）」，附俄语编辑部说明，无编造来信，承诺顺延 VOL.8 已写。下期预告为 VOL.8。
- **三项待核实均未写入正文**：国王杯 1/16 抽签日未写（只写 32 强比赛日 12-16–17）；Doomsday 上映日未写（P3 电影段无此片）；FundéuRAE 年度词公布日期未写（P7 只写「12 月选」，2026 年「aún no se conoce」）。处理符合「核实不了就不用或只写已确认的部分」。
- **P6 图表柱长非严格按比例**（核心 round2 已说明，仍成立）：示意长度，但每柱均带数字标注，Q87 等读图题按标注数字作答，不构成错误，不列为问题。
- **ABSTRACT.txt**：一行俄语摘要，无 ASCII 双引号，含刊名、目标语、主题（29-N 正式结果、12 月连休、El Gordo、欧冠与 GTA VI）、150 题与 A2–B2 分级及「объяснениями на русском」，事实只取本期内容。
- **字体**：print/web PDF 字体均已嵌入；俄语讲解层正常渲染（卡片目检西里尔字母无豆腐块）。

## 五、说明（不计入问题数）

- **P7 牛津年度词一句的时态（继承核心 round2 的处置，不阻塞）**：P7 B2 栏写「Oxford anuncia la suya el 1 de diciembre」——建版日 11 月 30 日时 12 月 1 日未到，用现在时合理；事实本身（12 月 1 日公布、四位候选词）无误，Q112 答案（12 月 1 日）不受影响。
- **P2/P3/P5/P6/P7 中部留白带（继承核心 round1 F10 的处置，不阻塞）**：留白带仍在（P5 第 2–4 栏中部最明显），SOP 未规定版面填满率，核心 round1 本身定性为「不阻塞」的版式观察，按原定处理未改，不计入问题。
- **P8 综合评估复测 P1–P7 事实属设计**：Q93/Q127、Q48/Q124、Q40/Q128、Q51/Q123 等为 P8 对前版内容的复测，题干相同、选项顺序有别，属综合评估的既定做法，非编号或内容错误，不列为问题。
- **Q135 等三条造句题的答案简析措辞**：P8 答案 43/44/45/135 的简析用「подлежащее + глагол + 时间/补语」概括句式，Q135「El viernes empieza la jornada 16」中主语在动词之后，该概括略显笼统；属通用造句提示模板（核心同文），非事实或答案错误，不列为问题。
- **P1 刊头 kicker**：`EL 29-N` / `EL PUENTE` 译为俄语 `29 НОЯБРЯ` / `МОСТ`（ko 版保留西语原文），`EL GORDO` 作为专名保留原文；含义无损，属本地化措辞差异，不计问题。

## 六、未验证清单

- 实时外部事实（如 Oxford 12 月 1 日公布结果、RAE 12 月 3 日投票结果）未用公开网络复核——本期建版时（11 月 30 日）这些事件尚未发生，趋势池为核验依据；其结果属于填数轮/下期核对范围，不属于本轮定稿条件。
- 网站封面（cover.json / 封面块 / 动图）不在本版校对范围内，未核验。
- 入仓、推送、Discord 投递不在本轮范围内（本轮只校对、不修构建源码、不 commit、不 push、不发 Discord、不动核心文件）。

## 七、结论

**本轮发现 0 个问题：定稿（填数前）。**

第 1 轮的 2 个问题（F1 Q75 答案键、F2 词注桥 `(CERA)`）均已修复落地并经本轮五处/多源逐一核验；150 题逐题重推全部正确；全部机械门禁复跑通过；P1/P7 栏头复核在框内；P1–P8 逐页目检无版式缺陷。22 处 TO-FILL 填数后按 SOP 须再做完整一轮校对。

---

*校对员：独立校对员（W50 西班牙语 × 俄语读者版，第二轮）· 2026-12-01*
*门禁日志：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-ru-proof2/`*
