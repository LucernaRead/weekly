# 校对报告 — La Lucerna · VOL.7 · 西班牙语 × 俄语读者版（2026-W50）· 第一轮独立校对

- **刊期**：2026-12-07（周一）至 2026-12-13（周日），VOL.7
- **校对对象**：`production/2026-w50/2026-w50-es-ru/` — 8 张渲染卡 `cards/*.png`、print PDF `La-Lucerna-VOL7-es-ru.pdf`（2,264,636 B）、web PDF `La-Lucerna-VOL7-es-ru-web.pdf`（545,344 B）、8 页 SVG `svg/`、文本导出 `2026-w50-es-ru.text.md`（54,001 B，1,969 行）、`ABSTRACT.txt`、`WEEKLY-KIT.md`
- **校对员**：独立校对员（第 1 轮，与构建者无关），本轮只认渲染成品
- **校对日期**：2026-11-30
- **依据**：SOP 全文（本地版 commit 1462daca，尤其 §8 校对闭环、附则一几何审计、§1.1 视觉规范、§5 题量）；核心 `core-es/`（round2 零问题定稿）作对照；构建者 KIT 仅作参考，全部结论自行核验
- **结论：本轮发现 2 个问题（主要 1 个、次要 1 个）——未定稿。**按 SOP §8 循环规则：修复源码 → 整期重渲染 → 从头再做完整一轮校对，直到一整轮零问题才算定稿。
- **门禁日志**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-ru-proof1/`（`freeze-proof1.log/.json`、`p8extract-proof1.log`、`p8compare-proof1.log`、`occlusion-proof1.log/.json`、`keycheck_ru.py`、`keycheck-proof1.log/.json`、`ru-print.txt`、`ru-web.txt`）

---

## 一、发现的问题

### F1（主要）P5 第 75 题答案键错误：`jugando` 应为 `jugar`

- **位置**：P5 练习 C「EL GERUNDIO」第 75 题；答案印在 P8「— СТРАНИЦА 5 —」。
- **原文引用**（题干，P5 卡片与 `.text.md` 第 1056 行）：
  > `La gente no deja de ___ a GTA VI. (jugar)`
- **原文引用**（答案键，P8 卡片、`.text.md` 第 1732 行、print PDF 文字层）：
  > `75. jugando — jugar → jugando`
- **正确写法**：`75. jugar — dejar de + infinitivo`，即完整句应为 `La gente no deja de jugar a GTA VI.`
- **为什么错**：
  1. `dejar de` 后接动词不定式，不接动名词。`no deja de jugando` 在西班牙语里不成立。
  2. 本期 P5 正文自己就是正确用法：`El juego no se apaga porque la gente no deja de jugar con él.`（P5 卡片正文末段；`.text.md` 第 945 行）——同一期里正文与答案键自相矛盾，读者按答案键学到的就是错句。
  3. 该题所在 C 节标题为「EL GERUNDIO / Дополни герундием (-ando / -iendo)」，答案键 `jugando` 看似贴合节标题，实为误导：这道题考的正是 `dejar de + 不定式` 这一固定搭配，正确答案只能是 `jugar`。
- **核实来源**：
  - 语法规则：`dejar de + infinitivo`（RAE《Nueva gramática》，perífrasis verbales）；另见本期 P5 正文原句 `no deja de jugar` 的自我印证。
  - 本版 P8 SVG、P8 卡片、print PDF 文字层、`.text.md` 四处均印 `75. jugando`（已逐字核对，非导出误差）；`registry.json` 第 75 条登记键本身即 `"key": "jugando", "note": "jugar → jugando"`——错误在登记表一层，不在排版一层（独立复跑 REG vs 印刷键：除 F1 外 0 差异，见 §二）。
  - `tools/p8.py compare` 对本版判 CLEAN，正是因为核心与本版错得一致——机械比对查不出这种错，只有逐题复核题干与答案的语义才能查出。核心 round2 报告 §3.1 亦曾把 Q75–78 误判为「动名词 ✓」。
- **错误来源（重要）**：该错误**源自核心**，非本版扩散引入。核心 `2026-w50-es-es.text.md` 第 1889 行、核心 print PDF 文字层同样印 `75. jugando — jugar → jugando`。同批其他 es 扩散版（es-ko、es-zh-cn、es-zh-tw 的 `.text.md`）亦同错——其中 es-ko round1 已发现并报出（F1，唯一问题），es-zh-cn / es-zh-tw round1 称「0 个问题」，其结论在 Q75 这一点上是错的，协调员应视为已被推翻。
- **核心侧修复进展（本轮核实）**：核心 `content56.py` 第 90 行已由 fix3 改为 `"jugar", "dejar de + infinitivo"`（2026-11-30 ~18:00 UTC，见 `scratch-es-fix3/FIX3-LOG.md`），但该 FIX3-LOG 的「重渲染与门禁」一节仍为空，且核心 print PDF（13:23 渲染，SHA-256 `1b275fac…`）文字层仍印 `jugando`——核心 fix3 尚未落地到核心 PDF。本版构建于 fix3 之前，仍带旧错。
- **修复建议**：先确认核心 fix3 的重渲染与门禁落地，再按 fix3 的登记源重做全部 es 扩散版（含本版），整期重渲染后做第 2 轮全量校对。修复时一并考虑 C 节标题与该题的关系：若保留 `dejar de` 题干，节说明「Дополни герундием (-ando / -iendo)」对该题不适用，可在节说明或题干处点明 `dejar de + 不定式` 为例外；最小修复是只改答案键为 `jugar`（与 fix3 一致）。
- **分级理由**：答案键错误直接教错语法，且与本期正文矛盾；语言学习类出版物中答案键错误为重大。

### F2（次要）P1 词注桥漏了缩写 `(CERA)`

- **位置**：P1 词注桥（`Пояснение — …`），P1 卡片中栏与 `.text.md` 第 46 行。
- **原文引用**（本版）：
  > `el escrutinio general = подсчёт · el voto exterior = голоса из-за рубежа · la proclamación = провозглашение · la mayoría absoluta = большинство.`
- **核心原文**（核心 `.text.md` 第 49 行；es-ko / es-zh-cn 扩散版均保留）：
  > `el voto exterior (CERA) …`
- **问题**：核心词注桥明确写出 `el voto exterior (CERA)`，ko 版（`exterior (CERA) 해외 투표`）、zh-cn 版（`exterior (CERA) 海外选票`）均保留了该缩写；本版俄语词注把 `(CERA)` 丢了。缩写 CERA（Censo Electoral de Residentes Ausentes）在正文 P1（「también el voto exterior, el CERA」）与 P6（「incorporan el voto exterior, el CERA」）两次出现，读者首次在词注桥遇到该词时无从得知缩写含义。
- **影响有限**：正文两处均以「el voto exterior, el CERA」并列出现，缩写所指可从上下文推断，故列为次要。
- **修复建议**：词注桥改为 `el voto exterior (CERA) = голоса из-за рубежа`。

---

## 二、机械门禁复跑结果（独立复跑，非轻信 KIT 输出）

| 门禁 | 复跑结果 | 证据 |
|---|---|---|
| `tools/p8.py extract --total 150` | 通过：**150/150**，编号 1–150 连续无缺重 | `p8extract-proof1.log`（parse: lines） |
| `tools/p8.py compare`（vs freeze-baseline 复现核心 P8） | **CLEAN**：missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138] | `p8compare-proof1.log` |
| `tools/freeze.py diff`（核心已发 SVG vs 本版 SVG） | exit 0；新增 CJK 字符 8，全部为全角空格 U+3000；新增 Latin 字符串 235（与 KIT 所述一致）；**长西班牙语删除串 0 条**；全部删除串逐条核查均为重切分残片或已译家具（见 §三） | `freeze-proof1.log/.json` |
| `tools/occlusion_audit.py svg/` | 通过：自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** | `occlusion-proof1.log/.json` |
| `sweep_text_overflow.py`（出框扫查，构建方脚本复跑） | **0 flags**（right>1890 或 y>2690）；P1/P7 两处已修栏头实测右缘约 1844 px，栏内（见 §三） | 本报告 §三 |
| print/web PDF 文字层 | 通过：PyMuPDF 提取均为 **54,588 字节**（与 KIT 一致），逐字节一致；`pdftotext` 均为 55,662 字节，逐字节一致；均为 8 页，1462.5 × 2025 pt | `ru-print.txt`、`ru-web.txt` |
| P8 答案最小字号 | 通过：PyMuPDF 实测 **10.125 pt**（P8 全部 span 最小值；608 个 span 为 10.125 pt），高于 SOP §1.1 下限 9.75 pt | 本轮实测 |
| REG vs P8 印刷键（自写 `keycheck_ru.py`，复用 `tools/p8.py` 解析） | **KEY DIFFS 0**（150/150 键与页码均与 `registry.json` 一致；137/138 按键内破折号头匹配 + 全句另验，见 §三） | `keycheck-proof1.log/.json` |
| 文件哈希与 KIT §9 核对 | 通过：print PDF `64b1e41e…`、web PDF `d7782c39…`、`.text.md` `ccad1c42…`、`ABSTRACT.txt` `82b30ed4…`、8 个 SVG 哈希与 KIT §9 所列**逐个一致** | 本轮实测 |
| TO-FILL 残留 | **22 处**，SVG / PDF 文字层 / 文本导出三处一致；分布 P1 7、P4 3、P6 12 | 逐 SVG 计数 + PyMuPDF 逐页计数 |

注：`p8.py compare` 对照已发核心 P8 SVG 会 PARSE_FAIL（核心 P8 SVG 陈旧、只含 38 条，见 KIT §7 注），本轮与 KIT 做法一致，改对照 freeze-baseline 复现核心 P8（150 条），结果 CLEAN。

---

## 三、本轮全量校对覆盖与结果（SOP §8，从头全量）

### 3.1 全部 150 题答案逐题复核

150 题逐题对题面、原文、图表重推。**除 F1（Q75）外全部正确**。其中易错点：

- Q73 `exámenes`（核心 round1 F2 已修，本版正确）；Q60–Q64 现在完成时五题全部为出版前已完成事实（欧冠 J5、皇马 5 胜、国王杯第二轮 12-01 已开始、11-23 抽签、皇马 J5 第一）；Q62/Q63 限定词齐全（「La segunda ronda de la Copa…」「El sorteo ha enfrentado al Sestao con el Villarreal」）；Q76–Q78 `estar + 动名词`（estudiando / cantando / viajando）正确。
- 配对题 Q25–28（puente→c、festivo→a、Inmaculada→b、trasladar→d）、Q52–55（jornada→b、fase liga→d、eliminatoria→a、pleno→c）、Q141–144（escrutinio→b、escaño→c、mayoría→d、pacto→a）全部与选项定义一致。
- 比较级/最高级 Q56 más importante、Q57 muchísimos、Q58 peor、Q59 mejor ✓；现在完成时 Q16–20、Q101–103 变位全部正确。
- 阅读题 Q129–132 与 P8 短文一致（Lucía 周日上午在 Sevilla 投票、Diego 周一 7 日连休、两人都按日期读结果、最佳标题 B「Dos ciudades, un puente」）✓。
- 翻译 Q137–140：Q137 `El martes es la Inmaculada. → Вторник — праздник Непорочного Зачатия.`、Q138 `El lunes hacemos puente en Madrid. → В понедельник у нас длинные выходные в Мадриде.` 俄语译文准确；Q139/Q140 回译准确。**KIT 所述 p8.py 提取键 `Вторник` 系解析残影属实**：键内本身含 ` — `，工具按首个破折号切分所致；印版（P8 卡片、PDF 文字层、`.text.md` 第 1882 行、SVG 文本、`registry.json` 137 号键）均为完整句 `137. Вторник — праздник Непорочного Зачатия. — Сверься с оригиналом`，印版正确，无需改动。Q138 全句亦完整在印。
- 对话 Q145–149（décimo / 20 欧元 / sorteo 22 日 / mercado / cierra）✓；范文题 Q150 标注 ✓；范文 `Mi puente de diciembre` 从 `content8.py` 的 MODELO 字符串实测 **99 词**，与 KIT 一致，内容自洽（周一 7 连休、周二 8 Inmaculada、周五 11 第 16 轮开赛、周日 13 第三支蜡烛、周二 22 El Gordo）。

### 3.2 编号、级别、按版题量

- 编号 1–150 连续无缺重（p8 extract 150/150；REG vs 印刷键 150/150，页码归属 1–8 页全对）。
- 按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38，合计 150 ✓（与 KIT 一致；REG 的 `page` 字段与 P8 印刷分区逐题核对无误）。
- 按级别：A2 47 / B1 75 / B2 28，与 KIT 一致（按 8 张卡片逐题徽章人工点数，并与核心 round2 的分版统计交叉核对）。

### 3.3 日期与星期（全部用 `date`，Europe/Madrid 核验）

11-19 周四、11-21 周六、11-29 周日、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-16 周三、12-17 周四、12-22 周二、12-23 周三、10-30 周五、11-03 周二、11-18 周三、10-25 周日；文中全部星期表述与之相符（含：RAE 投票 12-03 周四、新程序 12-10 周四、32 强 12-16–17 周三–周四、El Gordo 12-22 周二、新议会 12-23 周三、Navarra 节日 12-03 周四、Belén Comunidad de Madrid 11-26–01-06）。

### 3.4 西班牙语正文冻结核查

- `freeze.py diff` exit 0：新增 CJK 仅 8 个全角空格 U+3000；删除串中**长西班牙语串（>40 字符）0 条**。
- 删除串逐条核查：全部为重切分残片（如 `el escrutinio general `、`· la Inmaculada `、`el voto exterior (CERA) ` 的切分形式）或已译家具（`LUCERNA SPANISH WEEKLY` → `ИСПАНСКИЙ ЕЖЕНЕДЕЛЬНИК`、`RESPUESTAS` → `ОТВЕТЫ`、`EL 29-N` → `29 НОЯБРЯ`）；逐项在 ru SVG 中 grep 核实原文均在场（仅 F2 的 `(CERA)` 在词注桥一处缺失，正文两处仍在）。
- 金句 8/8：正文各 1 次＋P7 各 1 次，逐字一致，页码标注正确（P1/P1/P2/P2/P3/P4/P5/P6）。
- 核心 round1 的 F1–F9 修复点在本版全部落地：Q63「El sorteo ha enfrentado al Sestao con el Villarreal」、答案 73 `exámenes`、P2「22,2 metros」、P5 标题与正文均为「tres semanas después」、Q60–Q64 全部为已完成事实、P6「el escrutinio en cada mesa」与 Q89/Q94/Q97/Q86 术语区分一致、P3「EL GORDO, EN TRES DATOS」框第三条为新球数据。旧错句（「El Sestao elimina al Espanyol」「22,2.」「El Barça ha visitado Málaga」「un mes después」）在 SVG、PDF 文字层、文本导出中均为 0 命中。

### 3.5 俄语讲解层逐项对照正文

`.text.md` 全 1,969 行逐版精读：讲解层（栏名、题型名、练习说明、词汇注释、语法点、易错诊所、金句译注、读者园地说明、下期预告、答案简析）均为俄语原生重写，准确通顺，未见机器翻译腔；术语统一（`el escrutinio general` = официальный подсчёт、`hacer puente` = длинные выходные、`la Inmaculada` = Непорочное Зачатие、`el décimo` = билет（десятая часть）、`trasladar` = переносить（праздник）、`laborable` = рабочий день）。

- 金句俄语译注 8 条逐条核对，译文准确（如 `Leer un resultado es leer también su fecha.` → `Читать результат — значит читать и его дату.`）。
- 注释的词均真实出现在正文里（SOP §8.1）：逐版抽查词表——P1（`el escrutinio general` / `el voto exterior` / `la proclamación` / `la mayoría absoluta`）、P2（`el puente` / `trasladar` / `laborable` / `la Inmaculada`）、P3（`la vela` / `la corona` / `el belén` / `el sillón` / `el estreno`）、P4（`la jornada` / `la fase liga` / `el pleno de victorias` / `la eliminatoria` / `el modesto`）、P5（`la emisora` / `la plantilla` / `el lavado de coches` / `repasar` / `el modo estudio`）、P7（`belén` / `villancico` / `alumbrado` / `caseta` / `pista de hielo` / `el décimo`）——均在场。
- 中文残留：`.text.md` 中统一汉字 **0 个**（仅全角空格 U+3000 与一对全角括号（），括号为核心原文继承，核心 `.text.md` 第 1413 行同文）；SVG 中汉字仅 **3 个**——`三` `色` `蛾`，均在 P1 三色蛾 SVG `<title>Lucerna 三色蛾</title>` 元数据内，**不可见**，与核心同文。其余无中文残留。
- P1 顶栏俄语注 `НЕДЕЛЯ ПОДСЧЁТА　ИТОГОВ НЕТ` 与 ko 版（`공식 개표 주간　결과는 아직`）、zh-cn 版（`正式计票周　结果待填`）映射一致，属同一 gloss 的各语翻译，非误译。
- P1 刊头 kicker `ИСПАНСКИЙ ЕЖЕНЕДЕЛЬНИК　VOL.7　29 НОЯБРЯ　МОСТ　EL GORDO`：其中 `EL 29-N` / `EL PUENTE` 译为俄语 `29 НОЯБРЯ` / `МОСТ`（ko 版保留西语原文），`EL GORDO` 作为专名保留原文；含义无损，属本地化措辞差异，不计问题。

### 3.6 目录、跨版引用、页码、级别徽章

- P1 目录 7 条版名、级别与实际各版一致（P2 A2、P3 A2→B1、P4 B1、P5 B1、P6 B2、P7 A2→B2、P8 todos）。
- P1→P2/P3/P6、P2→P7（「las mejores salen en la página 7, Cartas de los lectores」）、P3→P4、P4→P6 的版面指引均指向正确版面；P1「UNA SEMANA, TRES CITAS」三事（周一 7 桥假、周二 8 Inmaculada＋Barça–City、周日 13 第三支蜡烛＋Atlético–Valencia）与 P2/P4/P3 一致。
- P4 赛程表 10 场与正文逐场一致（日期、时间、球场：La Cerámica、Villamarín、Riazor、Anoeta、Bernabéu 均正确；周一 14 日 Espanyol–Celta 标注「fuera de esta semana」正确）。
- 页脚 `Страница {n} из 8` 8 版齐全；刊头 VOL.7、刊期「SEMANA DEL 7 AL 13 DE DICIEMBRE DE 2026」正确；页脚家具 `La Lucerna　ИСПАНСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.7　ТЕКСТЫ НА ИСПАНСКОМ　ОБЪЯСНЕНИЯ НА РУССКОМ` 正确。

### 3.7 事实与来源抽查（对照核心 KIT §4 与趋势池要点）

桥假九自治区＋梅利利亚名单与核心一致；马德里灯光 11-21 点亮、1,400 万＋LED、250＋处、Sol 树约 37 米、Cibeles 22.2 米；Plaza Mayor 市场 11-27–12-31、104 摊；Belén 500＋人物、约 130 m²；El Gordo 2,870M（比 2025 年多 98M）、205 系列、100,000＋1,807 新球、净奖 400,000－20%×(400,000－40,000)＝328,000 ✓；LaLiga J16 全部赛程；欧冠 J6 五场；RAE 12-03 投票、三分之二、DLE 10-30、99,990 词条、约 209,000 义项；年度词 human/mogging/maxxing 与 Oxford 12-01、FundéuRAE 2025 年 arancel 12-17；圣诞消费 482.90 欧元、31% 用 AI；GTA VI 11-19 发售、#gta6 103.8M、#huelga 96.6M、#mercadona 85.3M、Cocoteo FM 与三位西班牙歌手；29-N 18:00 投票率 68.2%、Sánchez 致电 Feijóo 祝贺。

### 3.8 8 版逐版看图

8 张 PNG 全部目检，无溢出、无重叠、无压页脚、无细线穿字（几何审计 0 flags 与出框扫查 0 flags 佐证）；图片与出处：P1 投票箱线描标注「Ilustración de la redacción, no una fotografía」＋「Ilustración: La Lucerna」；P3 Teatro Real 1853 照片标注「Fotografía: Charles Clifford, 1853 — dominio público (Wikimedia Commons)」；P7 中世纪祈祷书图注「Manuscrito medieval — dominio público」；P8 天鹅钢笔「Pluma de cisne — dominio público (Wikimedia Commons)」。

- **P1/P7 栏头溢出修正复核**：构建方已修的两处（P1 `EN ESTA EDICIÓN　В этом выпуске`、P7 `ERRORES TÍPICOS　Типичные ошибки`）——本轮用 `sweep_text_overflow.py` 复跑 0 标记，并用 PIL 按声明字体实测末词右缘：P1 `выпуске` 右缘 1843.9 px、P7 `ошибки` 右缘 1843.8 px，均在栏右缘 1861 px 之内（与 KIT 所称 1845/1843 在测量误差内一致）；P1/P7 卡片目检栏头完整在栏内。**修正已落实，无残留出框。**

---

## 四、核实通过清单

- **TO-FILL 22 处均诚实占位、无预写**：P1 结果框 7 处、P4 赛果 3 处、P6 结果表 12 处；SVG / PDF 文字层 / 文本导出三处计数一致，均为 22。无预写比分/席位/得票。
- **正文零席位数字（大选红线）**：PDF 文字层检索 132/133/134/184/186/187 均无命中——仅有的 132/133/134 出现为题号 132–134 本身。P6 正文 Sánchez 致电 Feijóo 与结果框 TO-FILL 的一致性要求（KIT §6：填数时胜者须为 PP / Feijóo）仍待填数轮执行。
- **P7 读者园地**：Marta 示例信明确标注「（ejemplo, escrito por la redacción）」，附俄语编辑部说明（「настоящих писем к сдаче номера не пришло， публикуем этот пример； обещание переносится в VOL.8」），无编造来信，承诺顺延 VOL.8 已写。下期预告为 VOL.8。
- **三项待核实均未写入正文**：国王杯 1/16 抽签日未写（只写 32 强比赛日 12-16–17）；Doomsday 上映日未写（P3 电影段无此片）；FundéuRAE 年度词公布日期未写（P7 只写「12 月选」，2026 年「aún no se conoce」）。处理符合「核实不了就不用或只写已确认的部分」。
- **P6 图表柱长非严格按比例**（核心 round2 已说明，仍成立）：「EL CONGRESO」176/174 两柱与「¿CUÁNDO SE SABE EL RESULTADO?」1/4/24 天三柱均为示意长度，但每柱均带数字标注，Q87 等读图题按标注数字作答，不构成错误，不列为问题。
- **ABSTRACT.txt**：一行俄语摘要，无 ASCII 双引号，含刊名、目标语、主题（29-N 正式结果、12 月连休、El Gordo、欧冠与 GTA VI）、150 题与 A2–B2 分级及「объяснениями на русском」，事实只取本期内容。
- **字体**：print/web PDF 字体均已嵌入；俄语讲解层正常渲染（卡片目检西里尔字母无豆腐块）。

## 五、说明（不计入问题数）

- **P7 牛津年度词一句的时态（继承核心 round2 的处置，不阻塞）**：P7 B2 栏写「Oxford anuncia la suya el 1 de diciembre」——建版日 11 月 30 日时 12 月 1 日未到，用现在时合理；但本期刊期 12 月 7–13 日，读者读到时公布已发生。事实本身（12 月 1 日公布、四位候选词）无误，Q112 答案（12 月 1 日）不受影响。核心 round2 已定性为不列为问题；本版西班牙语冻结继承，同样不列为问题。
- **P2/P3/P5/P6/P7 中部留白带（继承核心 round1 F10 的处置，不阻塞）**：留白带仍在（P5 第 2–4 栏中部最明显），SOP 未规定版面填满率，核心 round1 本身定性为「不阻塞」的版式观察，按原定处理未改，不计入问题。
- **P8 综合评估复测 P1–P7 事实属设计**：Q93/Q127（18:00 投票率 68.2%）、Q48/Q124（巴萨客战马拉加 18:30）、Q40/Q128（词典 99,990 词条）、Q51/Q123（国王杯第二轮 12 月 1–3 日）等为 P8 对前版内容的复测，题干相同、选项顺序有别，属综合评估的既定做法，非编号或内容错误，不列为问题。
- **Q135 等三条造句题的答案简析措辞**：P8 答案 43/44/45/135 的简析用「подлежащее + глагол + 时间/补语」概括句式，Q135「El viernes empieza la jornada 16」中主语在动词之后，该概括略显笼统；属通用造句提示模板（核心同文），非事实或答案错误，不列为问题。

## 六、未验证清单

- 实时外部事实（如 Oxford 12 月 1 日公布结果、RAE 12 月 3 日投票结果）未用公开网络复核——本期建版时（11 月 30 日）这些事件尚未发生，趋势池为核验依据；其结果属于填数轮/下期核对范围，不属于本轮定稿条件。
- 网站封面（cover.json / 封面块 / 动图）不在本版校对范围内，未核验。
- 入仓、推送、Discord 投递不在本轮范围内（本轮只校对、不修构建源码、不 commit、不 push、不发 Discord、不动核心文件）。

## 七、结论与修复后要求

**本轮发现 2 个问题：主要 1 个（F1 Q75 答案键 `jugando` 应为 `jugar`）、次要 1 个（F2 P1 词注桥漏 `(CERA)`）。未定稿。**

修复要求：

1. 先确认核心 fix3（`content56.py` 第 90 行已改为 `jugar`）的重渲染与门禁落地（其 FIX3-LOG 的重渲染一节仍待补，核心 print PDF 仍印 `jugando`）；再按 fix3 的登记源重做全部 es 扩散版（含本版；es-ko / es-zh-cn / es-zh-tw 同错须同步核查），整期重渲染。
2. F2 随同修复：P1 词注桥补回 `(CERA)`。
3. 按 SOP §8 循环规则，修复后**从头再做完整一轮全量校对**（不得只复核 Q75），直到一整轮零问题才算定稿。22 处 TO-FILL 填数后亦须按核心 KIT §6 流程重渲染并再做完整一轮校对。

---

*校对员：独立校对员（W50 西班牙语 × 俄语读者版，第一轮）· 2026-11-30*
*门禁日志：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-ru-proof1/`*
