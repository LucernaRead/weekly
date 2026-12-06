# 校对报告 — La Lucerna · VOL.7 · 西班牙语 × 葡萄牙语读者版（2026-W50）· 第 2 轮独立校对

- **刊期**：2026-12-07（周一）至 2026-12-13（周日），VOL.7
- **校对对象**：`production/2026-w50/2026-w50-es-pt/` — 8 张渲染卡 `cards/*.png`、print PDF `La-Lucerna-VOL7-es-pt.pdf`（2,095,754 B）、web PDF `La-Lucerna-VOL7-es-pt-web.pdf`（400,898 B）、8 页 SVG `svg/`、文本导出 `2026-w50-es-pt.text.md`（47,429 B）、`ABSTRACT.txt`、`registry.json`
- **校对员**：独立校对员（第 2 轮，与构建者、核心校对员、第 1 轮校对员无关），本轮只认渲染成品；第 1 轮的全部结论均未轻信，逐项重做
- **校对日期**：2026-12-01（UTC）
- **依据**：SOP 全文（本地版，尤其 §8 校对闭环、附则一几何审计、§1.1 视觉规范、§5 题量）；核心 `production/2026-w50/core-es/`（fix3 后重渲染本）与趋势池 `hidden_files/w50/trends/es.md`；第 1 轮报告 `proofread-round1.md`（唯一问题 F1）与 KIT `WEEKLY-KIT.md`（§7/§9 同步后实测值）仅作问题清单参考，全部结论自行核验
- **结论：定稿（填数前）。本轮发现问题 0 项。** 第 1 轮唯一问题 F1（Q75）已修复并经五处逐一核验；150 题逐题重推全部正确；西班牙语正文冻结；机械门禁独立复跑全绿；8 版逐版目检无版式缺陷。22 处 TO-FILL 为待填数占位（填数轮处理），不阻塞本轮定稿。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-pt-proof2/`（门禁日志、文字层提取、复现目录均存于此）
- **校对过程说明（必读，§六）**：本轮校对中途因一次误操作覆盖了 `svg/p8-ejercicios.svg`，已按字节原样恢复并经 SHA 与门禁复验；PDF／`.text.md`／registry 全程未动。详情见 §六。

---

## 一、Q75 修复核验（第 1 轮唯一问题 F1，五处逐一确认）

第 1 轮问题：P5 练习 C 第 75 题答案键 `jugando` 应为 `jugar`（`dejar de` 后接不定式）。本轮五处逐一确认均印新键：

| 处 | 核验结果 | 证据 |
|---|---|---|
| 1. P8 SVG `svg/p8-ejercicios.svg` | ✓ `75. jugar — deixar de + infinitivo` | grep 命中；文件 SHA `6ba0a4a98a9bbe42…` 与 KIT §9 一致（见 §六恢复说明） |
| 2. print PDF 文字层 | ✓ 第 2190 行 `75. jugar — deixar de + infinitivo` | `scratch-es-pt-proof2/print-plain.txt`（pdftotext，48,485 B） |
| 3. web PDF 文字层 | ✓ 同 print，逐字节一致 | `web-plain.txt`（48,485 B），`cmp` IDENTICAL |
| 4. `.text.md` | ✓ 第 1716 行 `75. jugar — deixar de + infinitivo` | `2026-w50-es-pt.text.md`（47,429 B，SHA `633fa57f…` 与 KIT §9 一致） |
| 5. `registry.json` | ✓ `{n: 75, page: 5, level: B1, type: Completar frases, key: "jugar", note: "deixar de + infinitivo"}` | 注册表 TOTAL 150、编号 1–150 连续 |

- **题头桥接句**：P5 C 节题头已按读者母语补注意句，P5 SVG 原文 `Complete com o gerúndio (-ando / -iendo). Atenção: depois de deixar de usa-se o infinitivo.`；P5 PNG 目检亦清晰在位（见 §三.8）。
- **`jugando` 全版 0 命中**：8 个 SVG（逐文件 grep 均为 0）、print／web 文字层（0）、`.text.md`（0）、`registry.json`（0）、`content56.py`（0）。
- **正文自洽**：P5 正文仍为 `El juego no se apaga porque la gente no deja de jugar con él.`，与新答案键一致；第 1 轮指出的“正文与答案键自相矛盾”已消除。
- **第 1 轮问题清单核对**：第 1 轮共 1 项问题（F1，重大），0 项中等，0 项轻微。本轮确认 F1 已修复，无遗留；未发现新问题。

---

## 二、机械门禁复跑结果（独立复跑，非轻信构建者／同步组输出）

| 门禁 | 复跑结果 | 证据 |
|---|---|---|
| `tools/p8.py extract --total 150` | 通过：**150/150**，编号 1–150 连续无缺重 | `p8extract-proof2.log`、`.json` |
| `tools/p8.py compare`（对照已发核心 P8，fix3 后） | **CLEAN**：missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138] | `p8compare-proof2.log` |
| `tools/p8.py compare`（对照 freeze-baseline 复现核心 P8，fix3 前） | **CLEAN**，keydiff=[75, 137, 138] | `p8compare-baseline-proof2.log` |
| keydiff 说明 | 非失败：75 为本版已修复而 baseline 核心仍旧（`jugar` vs `jugando`），属预期差异；137/138 为翻译题，键本身即译文句子，葡语版写葡萄牙语句子（137 `Terça-feira é a festa da Imaculada.`、138 `Na segunda-feira fazemos ponte em Madrid.`），属工具说明中「key diffs are informational」情形 | 同上；另见 §三.1 |
| `tools/freeze.py diff`（对照已发核心 SVG） | exit 0；新增 CJK 字符 7，全部为全角空格 U+3000（家具分隔符）；新增 Latin 字符串 446（葡萄牙语讲解层，预期内） | `freeze-proof2.log`、`.json` |
| `tools/freeze.py diff`（对照 freeze-baseline 复现核心） | exit 0；结论相同（新增 CJK 7、Latin 446） | `freeze-baseline-proof2.log`、`.json` |
| freeze 长删除串核查 | 108 条 ≥15 字符非 CJK 删除串逐条核查：全部存活于印刷品（print 文字层空白归一后子串命中）或属预期改写——葡语家具（`LUCERNA SPANISH WEEKLY`→葡语刊头、`Para entender la semana`→`Para entender a semana`）、葡语简析改写（P8 答案注，如 `75. jugar — deixar de + infinitivo`、`109. human — A palavra do ano da Cambridge: human`）、换行重切分（`pretérito perfecto:`、`· mogging/maxxing` 在 print 文字层中均在场，仅被换行切开）。**无西班牙语句丢失** | 本报告 §三.4；核查脚本输出见工作日志 |
| `tools/occlusion_audit.py svg/` | 通过：自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** | `occlusion-proof2.log`、`.json`（`flag_count: 0`） |
| `sweep_text_overflow.py`（栏头出框扫查） | 通过：**0 flags**（right>1890 或 y>2690；es-pt 行） | `sweep-proof2.log` |
| print/web PDF 文字层 | 通过：`pdftotext` plain 均为 **48,485 字节**，逐字节一致（`cmp` IDENTICAL）；`-layout` 均为 110,183 字节，逐字节一致；PyMuPDF 提取均为 47,513 字节，逐字节一致 | `print-plain.txt`、`web-plain.txt`、`print-layout.txt`、`web-layout.txt` |
| print/web 逐页文字层比对（PyMuPDF 位置排序） | 通过：8 页词集合（multiset）全部相同；7 页位置排序完全一致；P1 仅 2 个词 x 坐标差 0.5 pt（刊头 `La Lucerna` 字距舍入，y 坐标差 0），非内容／版式差异 | `printweb-perpage-proof2.log` |
| PDF 页数 / 版面 | 通过：print 与 web 均为 8 页，1462.5 × 2025 pt | `p8fontsize-proof2.log` |
| P8 答案最小字号 | 通过：实测 **10.125 pt**（P8 全部 389 个 span 的最小值；仅 10.125 与 10.5 两档低于 11.25 pt），高于 SOP §1.1 下限 9.75 pt | `p8fontsize-proof2.log`（PyMuPDF；span 数 389，第 1 轮为 391，系 Q75 简析改写所致） |
| 文件哈希与 KIT §9 核对 | 通过：print `937f791a…`、web `655818fb…`、`.text.md` `633fa57f…`、`ABSTRACT.txt` `b1f884d5…` 与 KIT §9 所列实测值**逐个一致**；尺寸 print 2,095,754 B、web 400,898 B、`.text.md` 47,429 B 一致 | `gates-proof2.log` §13 |
| SVG 哈希与 KIT §9 核对 | 通过：P1–P8 全部 8 个 SVG 哈希前缀与 KIT §9 一致（P8 `6ba0a4a98a9bbe42`，见 §六恢复后复验） | 本轮实测；复现目录 `repro/svg/` |
| TO-FILL 残留 | **22 处**，SVG／PDF 文字层／文本导出三处一致；分布 P1 7、P4 3、P6 12 | `gates-proof2.log` §10 |
| 注册表 vs 印刷键 | 1–149 全部一致；唯一差异为 Q150（开放写作题：注册表键为 `(Questão aberta; modelo abaixo)`，印刷键为 `✓`），属预期表示差异，非错误 | §三.1 |
| `.text.md` 重导核验 | 通过：`extract_text2_syncB.py` 从当前 SVG 重导，与已交 `.text.md` **逐字节一致**（47,429 B）；标题行 `# 2026-w50-es-pt` 正确 | `reexport-proof2.text.md`、`reexport-proof2.log` |
| `tools/gates.py` | **不适用**：该脚本硬编码 W47 nl（`CORE = …/2026-w47/core-nl`、`De-Lucerna-VOL4-nl-*.pdf`），无法用于 W50 es-pt；其各分项门禁（occlusion、p8 extract/compare、freeze 复现、print/web 文字比对、P8 字号、§1.1 抽查）已全部如上逐项独立重跑 | `gates.py` 第 34、39–41 行 |
| §1.1 抽查 | 通过：新闻纸 `#fbfaf6` 8/8 SVG 在场；金色填充 0 处；橄榄 `#46581f` 518 处、书绿 `#37402f` 34 处；页脚全角空格分隔符在位 | 本轮实测 |

门禁日志存档：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-pt-proof2/`（`gates-proof2.log`、`freeze-proof2.log/.json`、`freeze-baseline-proof2.log/.json`、`p8extract-proof2.log/.json`、`p8compare-proof2.log`、`p8compare-baseline-proof2.log`、`occlusion-proof2.log/.json`、`sweep-proof2.log`、`p8fontsize-proof2.log`、`printweb-perpage-proof2.log`、`print-plain.txt`、`web-plain.txt`、`print-layout.txt`、`web-layout.txt`、`reexport-proof2.text.md`、`repro-run.log`、`repro/`）。

---

## 三、本轮全量校对覆盖与结果（SOP §8，从头全量，非只验已知点）

### 3.1 全部 150 题答案逐题复核

150 题逐题对题面、原文、图表重推，**全部正确（含已修复的 Q75）**。按版逐题核验记录（题干取 print PDF 文字层，键取注册表＋P8 印刷键双重核对）：

- **P1 Q1–10**：Q1 `7`（escrutinio 4–7 日）✓；Q2 `23`（新议会 12-23 成立）✓；Q3 `16`（proclamación 8–16 日）✓；Q4 `22`（El Gordo 周二 22 日）✓；Q5 `350` ✓；Q6 `176` ✓；Q7 C（escrutinio 4–7 日）✓；Q8 B（proclamación 自 8 日起）✓；Q9 A（新议会 23 日）✓；Q10 B（El Gordo 周二 22 日）✓。
- **P2 Q11–28**：Q11 `7`（马德里周一 7 日休假）✓；Q12 `8` ✓；Q13 `3`（Navarra 周四 3 日）✓；Q14 `31`（市场至 31 日）✓；Q15 `diciembre`（月份小写）✓；Q16–20 现在完成时 `he votado / has viajado / hemos visto / ha encendido / han comprado` 全部正确 ✓；Q21 B（周一 7 日九区＋梅利利亚休假）✓；Q22 A（Inmaculada 全国休假）✓；Q23 C（桥假四天 5–8 日）✓；Q24 B（马德里灯光 11-21 点亮）✓；配对 Q25–28（puente→c、festivo→a、Inmaculada→b、trasladar→d）与选项定义一致 ✓。
- **P3 Q29–46**：Q29 Verdadero（第三支蜡烛周日 13 日）✓；Q30 Falso（El Gordo 22 日非 13 日）✓；Q31 Verdadero（RAE 周四 3 日投票）✓；Q32 Falso（词典 10-30 发布非 12-03）✓；Q33 Verdadero（12-08 摆 belén）✓；Q34–38 `vela / belén / décimo / sillón / estreno` ✓；Q39 B（Teatro Real）✓；Q40 B（99,990 词条；209,000 为义项数，系干扰项）✓；Q41 C（三分之二）✓；Q42 B（«Trinidad» 周五 4 日）✓；Q43–45 造句 `La tercera vela se enciende el domingo 13. / El Gordo se sortea el martes 22. / La RAE vota a su director el jueves 3.` ✓；Q46 `Todos preguntan cuándo se enciende la vela.`（间接疑问句无问号，`cuándo` 保留重音）✓。
- **P4 Q47–64**：Q47 A（J16 为 11–14 日）✓；Q48 B（巴萨客战马拉加周六 18:30）✓；Q49 C（皇马–奥萨苏纳周日 21:00）✓；Q50 B（欧冠 J6 为 8–9 日）✓；Q51 A（国王杯第二轮 1–3 日）✓；配对 Q52–55（jornada→b、fase liga→d、eliminatoria→a、pleno→c）✓；比较级 Q56 `más importante`、Q57 `muchísimos`、Q58 `peor`、Q59 `mejor` ✓；现在完成时 Q60–64（`ha sumado / ha ganado / ha empezado / ha enfrentado / ha terminado`，含 Q63「El sorteo ha enfrentado al Sestao con el Villarreal」）✓。
- **P5 Q65–82**：Q65 A（#gta6 103,8M；96,6 为 #huelga、85,3 为 #mercadona）✓；Q66 C（GTA VI 11-19 发售）✓；Q67 B（Rosalía 唱 «Candy»）✓；Q68 C（Bad Bunny 与 RaiNao 主持 Cocoteo FM）✓；Q69 B（十二月为考试月）✓；Q70–74 `emisora / canción / plantilla / exámenes / puente` ✓；**Q75 `jugar`（`dejar de + infinitivo`，已修复，见 §一）**✓；Q76–78 动名词 `estudiando / cantando / viajando`（均为 `estar + 动名词`）✓；Q79 Verdadero（#gta6 西班牙第一）✓；Q80 Falso（«Candy» 为 Rosalía，Judeline 唱 «Besito»）✓；Q81 Verdadero ✓；Q82 Falso（«GTA 6 Car Wash» 为洗车视频风潮，非赛车游戏）✓。
- **P6 Q83–100**：Q83 B（176）✓；Q84 A（350）✓；Q85 C（须 pactar）✓；Q86 B（escrutinio 4 天）✓；Q87 C（11-29→12-23 共 24 天，实算 24）✓；Q88 B（只发官方数据＋来源）✓；Q89 B（计票周日 29 日 20:00 开始）✓；Q90 A（各省分别分配）✓；Q91 C（3% 门槛）✓；Q92 B（29 日夜结果为 provisional）✓；Q93 B（18:00 投票率 68,2%）✓；Q94 A（比 2023 年同一时刻高约 15 个百分点）✓；Q95 C（天气稳定＋晨雾）✓；Q96 B（proclamación 8–16 日）✓；Q97–100 `escrutinio / escaños / mayoría / pacto` ✓。
- **P7 Q101–112**：Q101–103 `He votado / has viajado / hemos visto` ✓；Q104 B（ver 的分词为 visto）✓；Q105–107 `belén / villancico / alumbrado` ✓；Q108 B（caseta 为市场摊位）✓；Q109 `human`（Cambridge）✓；Q110 `mogging`（Collins，11-03）✓；Q111 `arancel`（FundéuRAE 2025）✓；Q112 B（Oxford 12-01 公布；25-10 为 Dictionary.com、12-17 为 FundéuRAE 2025，系干扰项）✓。
- **P8 Q113–150**：Q113 A（brillan）✓；Q114 B（es）✓；Q115 A（empieza）✓；Q116 B（martes）✓；Q117 A（vuelve）✓；Q118 B（domingo，12-06 周日）✓；Q119 A（enciende）✓；Q120 A（salió）✓；Q121 A（23 日）✓；Q122 B（周二 8 日）✓；Q123 A（1–3 日）✓；Q124 C（18:30）✓；Q125 B（周二 22 日）✓；Q126 C（176）✓；Q127 B（68,2%）✓；Q128 C（99,990）✓；阅读 Q129–132 与 P8 短文一致（Lucía 周日上午在 Sevilla 投票、Diego 周一 7 日连休、两人都按日期读结果、最佳标题 B「Dos ciudades, un puente」）✓；Q133–136 造句（`El domingo votamos en España. / El lunes hacemos puente en Madrid. / El viernes empieza la jornada 16. / ¿A qué hora empieza el escrutinio?`）✓；翻译 Q137–140 葡西对照准确（137 `Terça-feira é a festa da Imaculada.` ← `El martes es la Inmaculada.`；138 `Na segunda-feira fazemos ponte em Madrid.` ← `El lunes hacemos puente en Madrid.`；139 `El escrutinio general es del 4 al 7 de diciembre.` ← `A contagem oficial é de 4 a 7 de dezembro.`；140 `Cada escaño tiene que contar.` ← `Cada lugar tem de contar.`）✓；配对 Q141–144（escrutinio→b、escaño→c、mayoría→d、pacto→a）✓；对话 Q145–149（décimo / cuesta·20 欧元 / sorteo 22 日 / mercado / cierra）✓；Q150 开放写作题标注 ✓。
- P8 综合评估复测（Q93/Q127、Q48/Q124、Q40/Q128、Q51/Q123 等）为 P8 对前版内容的复测，题干相同、选项顺序有别，属综合评估的既定做法，非编号或内容错误，不列为问题。
- 易错点复算：选民总数 35,958,711＋2,769,645＝38,728,356 ✓；El Gordo 净奖 400,000－20%×(400,000－40,000)＝328,000 ✓；欧冠皇马 J5 全胜 15 分第一、巴萨 12 分第四 ✓；D'Hondt 3% 门槛、350/176 ✓；176＋174＝350 ✓。

### 3.2 编号、级别、按版题量

- 编号 1–150 连续无缺重（p8 extract 150/150；P8 印刷键 150/150；注册表 1–150 连续）。
- 按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38，合计 150 ✓（与 KIT 一致；P8 印刷分栏实测 A 113–120、B 121–128、C 129–132、D 133–136、E 137–140、F 141–144、G 145–149、H 150）。
- 按级别（注册表＋P8 印刷徽章核对）：**A2 47 / B1 75 / B2 28**，与 KIT 一致。

### 3.3 日期与星期（全部用 `date`，Europe/Madrid 核验）

11-19 周四、11-21 周六、11-29 周日、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-16 周三、12-17 周四、12-22 周二、12-23 周三；文中全部星期表述与之相符（含：RAE 投票 12-03 周四、新程序 12-10 周四、32 强 12-16–17 周三–周四、El Gordo 12-22 周二、新议会 12-23 周三、Navarra 节日 12-03 周四、GTA VI 发售 11-19 周四、马德里灯光 11-21 周六）。

### 3.4 西班牙语正文冻结（核心层一字未动）

- freeze 差分两路对照均 exit 0（见 §二）；108 条长删除串逐条核查，无西班牙语句丢失；新增串均为葡萄牙语讲解层、葡语家具与版式重切分残片。
- `.text.md` 中 CJK 表意文字／假名／韩字 **0 个**（仅全角空格 U+3000 ×101 与全角括号 2 个，属家具分隔符）；P2–P8 SVG 中同类字符 0 个；P1 SVG 仅有的 3 个汉字在嵌入式 moth 标志的 `<title>Lucerna 三色蛾</title>` 元数据内（不渲染、核心 P1 同样含有，非讲解层残留）。
- 源码 `content*.py`／`bslib4.py` 中汉字 **0 个**（`svglib.py` 的汉字全在注释／文档字符串中，与核心同文件一致，不印刷）——本轮沿用第 1 轮核查结论并复验 `.text.md` 与 SVG。
- 核心 round1 的 F1–F9 修复均已在本版印刷品中到位（抽查与第 1 轮 §3.4 同清单：Q63「El sorteo enfrenta al Sestao con el Villarreal」、Q73 答案 `exámenes`、P2「22,2 metros.」、P3「EL GORDO, EN TRES DATOS」第三条为 El Gordo 新球数据、P5 标题与正文均为「tres semanas después」、Q62 含「La segunda ronda de la Copa」、Q60/Q64 为欧冠 J5 已赛事实、P6 正文「el escrutinio en cada mesa」与 Q89「El escrutinio en las mesas empieza…」）。

### 3.5 讲解层为原生葡萄牙语（非机器翻译腔，逐项对照正文）

- P1–P7 全部词注、栏目副标题、练习说明、P7 专栏讲解、易错诊所说明、金句译文、读者园地说明、下期预告、P8 答案简析均为葡萄牙语；无中文讲解残留（见 §3.4），无西班牙语讲解层误留（抽查：P1 家具 `SEMANÁRIO ESPANHOL VOL.7 TEXTOS EM ESPANHOL EXPLICAÇÕES EM PORTUGUÊS`、`Página {n} de {total}`；P2 `Nota — el puente = ponte (feriado prolongado)`；P7 `Depois de he vem o particípio.`／`Puente é masculino.`／`Depois de quando, o futuro vai para o subjuntivo.`；P8 `Respostas e notas — por página, procure o número`／`Uma nota por questão ✓ marca a redação`）。
- 注释的词均真实出现在正文里（抽查与第 1 轮同清单，葡语释义无错译：`trasladar` = adiar、`laborable` = dia útil、`el décimo` = bilhete、`la mayoría absoluta` = maioria absoluta、`el pleno de victorias` = pleno de vitórias、`el modesto` = equipa modesta）。
- P7 本周金句 8/8：西班牙语原文逐字与 P1–P6 正文一致（逐句比对 P1 两句、P2 两句、P3、P4、P5、P6 各一句），葡语译文准确，页码标注正确（P1/P1/P2/P2/P3/P4/P5/P6）。
- `ABSTRACT.txt`：一行葡萄牙语摘要，无 ASCII 双引号，含刊名、目标语、主题（29-N、ponte、El Gordo、La Liga、Champions、GTA VI）、150 题与 A2–B2 分级，事实只取本期内容；SHA `b1f884d5…` 与 KIT §9 一致。

### 3.6 目录、跨版引用、页码、级别徽章

- P1 目录 7 条版名、级别与实际各版一致（P2 A2、P3 A2→B1、P4 B1、P5 B1、P6 B2、P7 A2→B2、P8 todos）。
- P1→P2/P3/P6、P2→P7（「las mejores salen en la página 7, Cartas de los lectores」）、P3→P4、P4→P6 的版面指引均指向正确版面；P1「UNA SEMANA, TRES CITAS」三事（周一 7 桥假、周二 8 Inmaculada＋Barça–City、周日 13 第三支蜡烛＋Atlético–Valencia）与 P2/P4/P3 一致。
- P4 赛程表 10 场与正文逐场一致（日期、时间、球场：La Cerámica、Villamarín、Riazor、Anoeta、Bernabéu 均正确；周一 14 日 Espanyol–Celta 标注「fuera de esta semana」正确）。
- 页脚「Página N de 8」8 版齐全；刊头 VOL.7、刊期「SEMANA DEL 7 AL 13 DE DICIEMBRE DE 2026」正确。
- P8 范文「Mi puente de diciembre」：`content8.py` MODELO 实测 **99 词**（本轮按源码字面重数亦为 99 词）；内容自洽（周一 7 连休、周二 8 Inmaculada、周五 11 第 16 轮开赛、周日 13 第三支蜡烛、周二 22 El Gordo）。

### 3.7 事实抽查（对照趋势池 T-01…T-16）

桥假九自治区＋梅利利亚名单与 T-02 一致；马德里灯光 11-21 点亮、1,400 万＋LED、250＋处、Sol 树约 37 米、Cibeles 22.2 米（T-04）；Plaza Mayor 市场 11-27–12-31、104 摊（T-04）；Belén 500＋人物、约 130 m²（T-04）；El Gordo 2,870M（比 2025 年多 98M）、205 系列、100,000＋1,807 新球（T-06）；LaLiga J16 全部赛程（T-07）；欧冠 J6 五场（T-08，皇马 J5 全胜 15 分第一、巴萨第四 12 分）；RAE 12-03 投票、三分之二、DLE 10-30、99,990 词条、约 209,000 义项（T-11）；年度词 human/mogging/maxxing 与 Oxford 12-01、FundéuRAE 2025 年 arancel 12-17（T-12）；圣诞消费 482.90 欧元、31% 用 AI（T-14）；GTA VI 11-19 发售、#gta6 103.8M、#huelga 96.6M、#mercadona 85.3M、Cocoteo FM 与三位西班牙歌手（T-10）；29-N 18:00 投票率 68.2%、Sánchez 致电 Feijóo 祝贺（T-15）；新议会 12-23 周三 10:00 成立。

### 3.8 8 版逐版看图

8 张 PNG 全部目检，无溢出、无重叠、无压页脚、无细线穿字（几何审计 0 flags 与出框扫查 0 flags 佐证）；图片与出处：P1 投票箱线描标注「Ilustración de la redacción, no una fotografía」＋「Ilustración: La Lucerna」；P3 Teatro Real 1853 照片标注「Fotografía: Charles Clifford, 1853 — dominio público (Wikimedia Commons)」；P7 中世纪祈祷书图注「Manuscrito medieval — dominio público」；P8 天鹅钢笔「Pluma de cisne — dominio público (Wikimedia Commons)」。P5 C 节桥接句与 Q75 题干在版面上清晰可读；P8 答案区「75. jugar — deixar de + infinitivo」目检在位。

---

## 四、核实通过清单

- **TO-FILL 22 处均诚实占位、无预写**：P1 结果框 7 处、P4 赛果 3 处、P6 结果表 12 处；SVG／PDF 文字层／文本导出三处计数一致，均为 22。无预写比分／席位／得票。
- **正文零席位数字（大选红线）**：PDF 文字层检索 132/133/134 仅出现为题号 132–134 本身（题干＋答案键各 1 次）；184/186/187 均 0 命中。趋势池 R-01 所列流传数字（PP 132/133/134 等）无一进入正文。
- **P6 正文 Sánchez 致电 Feijóo 与结果框 TO-FILL 的一致性要求已写入 KIT §6**：填数轮填入 P1 结果框「得票胜者／席位胜者」与 P6 结果表时，胜者须与正文一致（PP／Feijóo 为胜者）；若官方结果与正文胜者表述冲突，须先改正文、再填数框，不得只改一边。本轮核实：P6 正文仍为「el presidente Sánchez llamó a Feijóo para felicitarle por la victoria」，与 KIT §6 表述一致；结果框仍为 TO-FILL，无矛盾可犯。
- **W49 承诺兑现**：趋势池 §5 所列 W49 预告五项（29-N 正式结果、圣诞临近、读者来信、欧冠继续、El Gordo 临近）本期全部出现：P1/P6 结果（TO-FILL 待填）、P2/P3 圣诞（灯光／市场／将临期）、P7 读者园地（Marta 示例信＋双语披露，承诺顺延 VOL.8）、P4 欧冠 J6、P1/P3 El Gordo。P7 下期预告为 VOL.8。
- **三项待核实均未写入正文**：国王杯 1/16 抽签日未写（只写 32 强比赛日 12-16–17）；Doomsday 上映日未写（P3 电影段无此片）；FundéuRAE 年度词公布日期未写（P7 只写「12 月选」，2026 年「aún no se conoce」）。处理符合「核实不了就不用或只写已确认的部分」。
- **P7 读者园地**：Marta 示例信明确标注「（ejemplo, escrito por la redacción）」，附西／葡双语编辑部说明（「sin cartas reales al cierre… la promesa pasa al VOL.8」），无编造来信。
- **P6 图表柱长非严格按比例**：同核心 round2 §四记录——「EL CONGRESO」176/174 两柱与「¿CUÁNDO SE SABE EL RESULTADO?」1/4/24 天三柱均为示意长度，但每柱均带数字标注，Q87 等读图题按标注数字作答，不构成错误，不列为问题。

---

## 五、说明（不计入问题数）

- **F10 留白带**：P2/P3/P5/P6/P7 中部留白带仍在（P5 第 2–4 栏中部最明显，其余四版同 pattern）；SOP 未规定版面填满率，核心 round1 本身定性为「不阻塞」的版式观察，核心 round2 按原定处理接受，第 1 轮同理。本轮同理：观察，未改（非阻塞）。
- **P7 牛津年度词一句的时态（填数轮可顺带处理，不阻塞）**：P7 B2 栏写「Oxford anuncia la suya el 1 de diciembre」——建版日 11 月 30 日时 12 月 1 日未到，用现在时合理；但本期刊期 12 月 7–13 日，读者读到时公布已发生。事实本身（12 月 1 日公布、四位候选词）无误，Q112 答案（12 月 1 日）不受影响。建议填数轮若已知获奖词，顺带把该句改为过去时并补获奖词；未知则保持原样。本轮不列为问题（西班牙语报刊现在时叙述近期事件属常规用法，且非事实错误）。——与核心 round2 §五、第 1 轮 §五同一定性。

---

## 六、校对过程事故披露：P8 SVG 误覆盖与按字节恢复（已复验，无残留影响）

- **发生了什么**：本轮校对中，为核数 P8 范文词数，我执行了 `sys.path` 指向本版目录后 `import content8`。`content8.py` 无 `if __name__ == "__main__"` 保护，顶层代码会直接构建 P8 并执行 `p.save(f"{OUT}/p8-ejercicios.svg")`。该次导入时注册表 REG 为空（仅 content8 自身 38 题），于是 `svg/p8-ejercicios.svg` 被覆写为只含 38 条答案的版本——与 KIT §8 记录的核心侧旧事故（单文件重跑覆盖致 P8 只含 38 条）同一失效模式。覆写发生在 2026-12-01 02:43:45 UTC；除该文件与 `__pycache__/content8.cpython-312.pyc`（可再生缓存，非版文件）外，无其他版文件被触动（`find -newermt` 核实；PDF／`.text.md`／registry／其余 7 个 SVG 的 mtime 与哈希均未变）。
- **如何发现**：覆写后复核 SVG 哈希时，P8 哈希 `4e1995a0…` 与 KIT §9 记录的 `6ba0a4a98a9bbe42…` 不符；随即对覆写文件重跑 `p8.py extract` 得 PARSE_FAIL（lines-split-fail），确认文件已非发版态。**此前已跑完的全部门禁（§二）均在覆写前对原版文件执行，结果有效，不受此次事故影响。**
- **如何恢复**：按 `tools/freeze.py` 的 baseline 复现机制，在工作目录 `scratch-es-pt-proof2/repro/` 内复制本版 `*.py`＋`assets/`，运行 `run.py`（一进程内 content12→34→56→7→8，REG 累积 150 题），复现的 8 个 SVG 哈希与 KIT §9 **逐个一致**（P1 `d1a23ba5…`、P2 `488f2650…`、P3 `a222b749…`、P4 `2f3fff1c…`、P5 `57d9bd4e…`、P6 `f2ec04ff…`、P7 `f530f3e9…`、P8 `6ba0a4a98a9bbe42…`），证明构建确定性、复现文件即原版文件按字节相等。随后把复现的 `p8-ejercicios.svg` 拷回版目录；拷回后 SHA-256 为 `6ba0a4a98a9bbe42b999474e32f26c40e82e37bbbc17432b214c5d1ea68d4cfb`，与 KIT §9 完全一致。
- **恢复后复验**：对恢复后的文件重跑 `p8.py extract`（150/150）、`p8.py compare`（CLEAN，keydiff=[137, 138]）、`freeze.py diff`（rc=0，新增 CJK 7／Latin 446）、`occlusion_audit.py`（0 flags），全部恢复绿灯；P1–P7 SVG 哈希在事故前后均与 KIT 一致，未受影响。`.text.md` 重导核验（§二）在恢复后文件上同样成立。
- **教训**：绝不直接 `import` 本版 `content*.py`（顶层即构建＋落盘）；需读源码常量时用文本方式读取，或在隔离复现目录内运行。本事故已记入工作日志，供后续校对员避坑。

---

## 七、未验证清单

- 实时外部事实（如 Oxford 12 月 1 日公布结果、RAE 12 月 3 日投票结果）未用公开网络复核——本期建版时（11 月 30 日）这些事件尚未发生，趋势池为核验依据；其结果属于填数轮／下期核对范围，不属于本轮定稿条件。
- 网站封面（cover.json／封面块／动图）不在本版校对范围内，未核验。
- 入仓、推送、Discord 投递不在本轮范围内（本轮只校对、不修构建源码、不 commit、不 push、不发 Discord；除 §六披露的一次误覆盖及按字节恢复外，本轮未改动任何版面文件；全程未取渲染锁）。

---

## 八、结论

**本轮完整全量校对发现 0 个问题：定稿（填数前）。** 第 1 轮唯一问题 F1（Q75 答案键 `jugando`→`jugar`）已修复，五处（P8 SVG、print 文字层、web 文字层、`.text.md`、registry.json）逐一核验均印新键，桥接注意句已补，`jugando` 全版 0 命中；150 题逐题重推全部正确；西班牙语正文冻结（freeze 两路 rc=0，长删除串逐条核查无丢失）；讲解层为原生葡萄牙语；TO-FILL 22 处原样保留；几何审计与出框扫查 0 标记；8 版逐版看图无版式缺陷；机械门禁独立复跑全绿；文件哈希与 KIT §9 逐个一致。

---

*校对员：独立校对员（W50 西班牙语 × 葡萄牙语读者版，第 2 轮）· 2026-12-01*
*门禁日志：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-pt-proof2/`*
