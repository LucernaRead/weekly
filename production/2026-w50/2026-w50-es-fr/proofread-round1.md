# 校对报告 — La Lucerna · VOL.7 · 西班牙语扩散版（W50，读者语：法语）· 第 1 轮独立校对

- **刊期**：2026-12-07（周一）至 2026-12-13（周日），VOL.7
- **校对对象**：`production/2026-w50/2026-w50-es-fr/` — print PDF `La-Lucerna-VOL7-es-fr.pdf`（2,093,344 B，SHA-256 `bf0de905c5065364fe9a910f22c0f301dd7e8315e93f9669fa5df9e6317abc04`）、web PDF `La-Lucerna-VOL7-es-fr-web.pdf`（398,475 B，SHA-256 `9385630067aecdb3e4ac0c931ef67d43f4d1ce30c1ac67e73f794e7f10562b0c`）、文本导出 `2026-w50-es-fr.text.md`（47,804 B，1,940 行，SHA-256 `78a4c60d95abd3521167dd878056876ef1b250ec8db0261a2f5d864b389de61c`）、8 张渲染卡 `cards/*.png`、8 页 SVG `svg/`（哈希与 KIT §9 逐个一致，见 §四）
- **校对员**：独立校对员（第 1 轮，与构建者、同步收尾员无关），本轮只认渲染成品；构建源码仅用于复现登记表以核对题号映射，未改任何版文件
- **校对日期**：2026-12-01（UTC）
- **依据**：SOP 全文（本地版 commit 1462daca；git fetch 隧道断，以本地版为准，尤其 §8 校对闭环、附则一几何审计、§1.1 视觉规范、§5 题量）；核心 round3 报告与趋势池仅作交叉参考，全部结论自行核验
- **结论：本轮完整全量校对发现 0 个问题——定稿。**（定稿范围：填数前本版；22 处 TO-FILL 填数后须按 KIT §6 流程重渲染并再做完整一轮校对。）

---

## 一、Q75 同步核查（五处，逐项在渲染成品上确认）

| # | 核查处 | 本轮验证 | 结论 |
|---|---|---|---|
| Q1 | P8 卡片（`cards/p8-ejercicios.png`） | 目检 PÁGINA 5 栏印 `75. jugar — dejar de + infinitivo` | **通过** |
| Q2 | print PDF 文字层 | `pdftotext -f 8 -l 8` 含 `75. jugar — dejar de + infinitivo`；全卷 `jugando` 0 命中 | **通过** |
| Q3 | web PDF 文字层 | 同上，含该行；`jugando` 0 命中；print/web 文字层逐字节一致（见 §四） | **通过** |
| Q4 | `.text.md` | 第 1939 行 `75. jugar — dejar de + infinitivo`；全文 `jugando` 0 命中 | **通过** |
| Q5 | P8 SVG | `svg/p8-ejercicios.svg` 含 `75. jugar — dejar de + infinitivo`；8 页 SVG `jugando` 0 命中 | **通过** |
| Q6 | 题头桥接句（法语版） | P5 卡片 C 节题头完整印出「Complète les phrases avec le gérondif (-ando / -iendo). Attention : après dejar de, on emploie l'infinitif.」；print 文字层含 `emploie l'infinitif.`；`content56.py` 桥接句原文一致 | **通过** |
| Q7 | 登记源 | 见下注 | **通过** |

**注（registry.json）**：`2026-w50-es-fr/` 目录内**没有 `registry.json` 文件**——A 组四版（de/en/fr/it）均无该文件，只有 B 组（ja/nl/pt/ru）有 `registry.json` 导出件（其 Q75 均为 `key: jugar`，与本版一致）。本版的等价登记源是构建源码内的登记表：`content56.py:90` 的 `e.ex(..., "jugar", "dejar de + infinitivo", "La gente no deja de ___ a GTA VI. (jugar)", ...)`。本轮在 scratch 副本中重跑 `run.py`（不碰版文件）复现完整登记表 150 条：Q75 `{n: 75, page: 5, level: B1, key: "jugar", note: "dejar de + infinitivo"}`，与 P8 印刷一致。另：`content56.py` 全文 `jugando` 0 命中；题干仍为原形提示 `(jugar)`，未动。

---

## 二、机械门禁复跑结果（独立复跑，非轻信构建者/收尾员输出）

| 门禁 | 复跑结果 |
|---|---|
| `tools/freeze.py diff`（核心 SVG vs 本版 SVG） | rc=0；新增拉丁串 427 条（读者语讲解＋答案注释，预期内）；新增 CJK 8 个，全为 U+3000 表格分隔符；西班牙语正文冻结 |
| `tools/p8.py extract --total 150` | **150/150**，编号 1–150 连续无缺重 |
| `tools/p8.py compare`（vs live fix3 核心 P8 `core-es/svg/p8-ejercicios.svg`） | **CLEAN**：missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]（翻译题注释按读者语重定向，预期差异，与同步收尾一致）。注：若对旧 freeze-baseline 复现基线比对，keydiff 会多出 75——该基线 P8 仍印旧键 `75. jugando — jugar`，属基线陈旧，非本版问题；live 核心 P8 已是 fix3 版（印 `75. jugar`，extract 150/150） |
| `tools/occlusion_audit.py svg/` | 自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** |
| `sweep_text_overflow.py`（栏头/右缘出框扫查） | **0 flags**（right>1890 或 y>2690） |
| print/web PDF `pdftotext` | plain 模式均为 **48,829 字节**，逐字节一致；-layout 模式均为 107,058 字节，亦逐字节一致；均为 8 页，1462.5 × 2025 pt |
| P8 答案最小字号（PyMuPDF） | **10.125 pt**（≥ SOP §1.1 下限 9.75 pt；低于 11.25 pt 目标，按 §1.1 步骤 4 放行并记录；与核心同值） |
| TO-FILL 残留 | **22 处**，SVG / `.text.md` / print / web 四处一致；分布 P1 7、P4 3、P6 12（`.text.md` grep -c 得 18 系行数，22 处分在 18 行，4 行一行两处，与 KIT §10 订正一致） |
| 登记表复现（scratch 副本跑 `run.py`） | TOTAL **150**；级别 A2 47 / B1 75 / B2 28；按版 P1 10、P2–P6 各 18、P7 12、P8 38；MODELO 99 词；与 KIT §1 一致 |
| 文件哈希与 KIT §9 核对 | 8 个 SVG、print/web PDF、文本导出的 SHA-256 与 KIT §9 所列**逐个一致** |

门禁日志存档：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-fr-proof1/`（`freeze-diff-fr.log`、`p8-extract-fr.json`、`p8-compare-fr-livecore.log`、`occlusion-fr.json`、`occlusion-fr.log`、`sweep-fr.log`、`sweep_text_overflow_fr.py`、`print-web-text.log`、`registry-reconstructed.txt`、`reg-dump.log`、`regcopy/registry-dump.json`、`p8-print.txt`）。

---

## 三、本轮全量校对覆盖与结果（SOP §8，从头全量，非只验 Q75）

本轮发现 **0 个问题**。以下逐项为独立核验记录（非复述 KIT）：

### 3.1 全部 150 题逐题复核

- **方法**：scratch 副本重跑 `run.py` 复现登记表（题号→题干→答案键→注释），再逐题对题面、原文、图表重推；P8 印刷答案与登记表逐项比对——150 个答案键在 P8 print 文字层**全部逐字命中**，注释除 1 处换行空格外全部逐字命中（Q63 注释 `enfrentar → ha enfrentado` 在 P8 印为两行 `enfrentar→` / `ha enfrentado`，内容一致）；配对题 Q25–28、Q52–55、Q141–144 字母-释义全部与选项定义一致。
- **Q75 类陷阱专查**：动名词 C 节 Q75–78：Q75 `jugar`（dejar de + 不定式，例外已由桥接句明示）、Q76 `estudiando`、Q77 `cantando`、Q78 `viajando`（estar + 动名词）——对照成立，无误导。另查全部填空题题干动词提示与答案键的时态/人称一致，未发现第二处 stem 与答案注不一致。
- **易错点抽查**：Q60 `ha sumado`（巴萨 12 分）、Q61 `ha ganado`（皇马 5 胜）、Q62 `ha empezado`（国王杯第 2 轮 12-01）、Q63 `ha enfrentado`（抽签 Sestao–Villarreal）、Q64 `ha terminado`（皇马 J5 第一）；比较级 Q56 `más importante`、Q57 `muchísimos`、Q58 `peor`、Q59 `mejor`；现在完成时 Q16–20、Q60–64、Q101–103 变位全部正确；Q46 间接疑问句不用问号（`Todos preguntan cuándo se enciende la vela`）正确；Q89/Q97 `escrutinio en las mesas` 与 Q86 `escrutinio general` 术语区分一致。
- **阅读题**：Q129–132 与 P8 短文一致（Lucía 周日上午在 Sevilla 投票、Diego 周一 7 日连休、两人都按日期读结果、最佳标题 B「Dos ciudades, un puente」）；Q133–136 组句、Q137–140 翻译（双向）全部正确；Q145–149 市场对话全部正确；Q150 写作题范文 99 词（`len(MODELO.split()) == 99`），内容与各版日期一致（周一 7 日连休、周二 8 日 Inmaculada、周五 11 日第 16 轮开赛、周日 13 日第三支蜡烛、周二 22 日 El Gordo）。

### 3.2 法语讲解层逐项对照正文

- P1–P7 全部注释词均真实出现在正文里：P1 el escrutinio general / el voto exterior (CERA) / la proclamación / la mayoría absoluta；P2 el puente / trasladar / laborable / la Inmaculada；P3 la vela / la corona / el belén / el sillón / el estreno；P4 la jornada / la fase liga / el pleno de victorias / la eliminatoria / el modesto；P5 la emisora / la plantilla / el lavado de coches / repasar / el modo estudio；P7 belén / villancico / alumbrado / caseta / pista de hielo、human / mogging / maxxing。法语释义无错译（抽查：`trasladar` 挪假、`laborable` 工作日、`el décimo` 彩票（十分之一张）、`la mayoría absoluta` 绝对多数、`el pleno` sans-faute）。
- 全部法语桥接句、题型名、题干说明、答案简析通读无拼写/性数/变位错误；P8 答案注释法语正确（如 Q80 `Falso — Judeline chante « Besito » ; « Candy », c'est Rosalía`；Q139 `escrutinio general = dépouillement général`）。
- P7 金句 8 句逐字核对与 P1–P6 正文一致（每句正文 1 次＋P7 1 次），法语译文准确，页码标注正确；下期预告 VOL.8、读者园地示例信＋双语披露（承诺顺延 VOL.8）与 W49 承诺一致。

### 3.3 事实、日期、算术

- 日期/星期全部用 `date`（Europe/Madrid）核实：12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-13 周日、12-14 周一、12-22 周二、12-23 周三、11-19 周四、11-21 周六、11-26 周四、11-27 周五、11-29 周日、11-30 周一、10-25 周日、10-30 周五、11-03 周二、11-18 周三、12-17 周四——正文与练习所涉星期全部正确。
- 算术：选民总数 35,958,711＋2,769,645＝38,728,356 ✓；11-29→12-23 共 24 天 ✓；El Gordo 净奖 400,000－20%×(400,000－40,000)＝328,000 ✓；350＝176＋174 ✓；68.2%（18:00）与「比 2023 年同一时刻高约 15 个百分点」一致；D'Hondt 3% 门槛、350/176 ✓。
- 事实来源抽查（趋势池）：P2 482,90 € / 31% 用 IA 工具（Sensormatic《Navidad 2026》，marketingnews.es 2026-10-26）；P7「la pista abre el 13 de diciembre」（趋势池 T-04：Cibeles 冰场 12-13–01-06）；P5「tres semanas después」（11-19 至 12-07/10 为 18–21 天）成立；Q63 Sestao–Villarreal 为出版前已完成事实（核心 round3 已核）。以上四点核心 round3 均已核实，本轮复核一致，不再展开。

### 3.4 8 版逐版看图

P1–P8 渲染卡逐版目检：无溢出、无重叠、无压页脚、无细线穿字、无栏头出框（与 sweep 0 flags、occlusion 0 flags 一致）。逐版要点：P1 头版、结果框、五要点栏、快讯栏完整；P2 桥假对照表、日期表、练习 A–D 完整；P3 Teatro Real 1853 年照片＋图注＋PD 出处完整；P4 赛程表 10 场与正文逐场一致，练习 47–64 编号与登记表一致；P5 桥接句完整印出、Q75 题干原形提示 (jugar)、Q80 题干确为 Judeline/Candy（与 P8 答案 80 一致）；P6 350 席图（176/174）与 1/4/24 天日历图正确；P7 三栏＋诊所＋本周词＋读者园地＋金句＋下期预告完整；P8 38 题＋范文＋天鹅钢笔图＋150 条答案（按版分组 PÁGINA 1–8）完整，答案区止于页脚带之上。页脚 VOL.7、页码 1–8/8 全部正确。

### 3.5 其他核实

- **摘要**：`ABSTRACT.txt` 一行、法语读者版、无 ASCII 双引号，含刊名、目标语名、真实主题（29-N 结果、十二月桥假、El Gordo、欧冠、GTA VI）、A2–B2 分级与 150 题；事实只取本期内容。
- **图片授权**：P3 Teatro Real 1853（Charles Clifford，PD，Commons API 已核）；P7 祈祷书、P8 天鹅钢笔均为复用 PD 图，署名在位；P1 投票箱为编辑部线描，已标注非照片。
- **TO-FILL**：22 处原样保留（P1 7、P4 3、P6 12），正文无任何席位/得票数字；P6 正文胜者表述（Sánchez 致电 Feijóo 祝贺）与 KIT §6 填数一致性要求一致，填数时胜者须为 PP/Feijóo。
- **级别徽章与目录**：P1 目录页码与级别（P2 A2、P3 A2→B1、P4 B1、P5 B1、P6 B2、P7 A2→B2、P8 todos）与各版刊头一致；150 题级别分布 A2 47 / B1 75 / B2 28 与 KIT 一致。

---

## 四、问题清单

**阻塞问题：0 个。**

### 非阻塞观察（不构成问题，不改版，留协调员酌定）

1. **O1 — P7 读者园地全角括号**：Marta 来信署名后的 `（ejemplo, escrito por la redacción）` 用全角括号（U+FF08/U+FF09）。核查：核心 es 版及 es-en/es-de 等各语版同一位置均为全角括号，系全周共享模板产物，非本版独有；渲染清晰可读。核心 round3 已过。建议未来在模板层统一改半角括号，不必为本版单独重渲染。
2. **O2 — Q69 与 Q81 考同一事实**：Q69（选择题「Diciembre es mes de... A. vacaciones · B. exámenes · C. elecciones」）与 Q81（判断题「Diciembre es mes de exámenes.」）考同一事实，但题型不同、答案均无歧义（B / Verdadero），不构成错误。建议未来选题时避免重复设点。
3. **O3 — P6 D 节桥接句未写「conjugue si nécessaire」**：Q98 需复数 `escaños`（框内词为单数 `escaño`），桥接句只写「Complète avec un mot de l'encadré」，不及 P5 B 节的「conjugue si nécessaire」周全；但题干 `sus` 已明示复数，学习者不会做错。建议未来统一补上该提示。
4. **O4 — Q11 答案注表述略松**：P8 `11. 7 — Le jour de la Constitution déplacé au lundi 7`；严格说宪法日本身是 12-06 周日，顺延至周一的是假期。答案数字 7 正确，注释不影响做题，仅表述可更精确。

---

## 五、结论

**定稿。** 本轮完整全量校对（150 题逐题重推、法语讲解层逐项对照、8 版逐版看图、机械门禁独立复跑）发现 0 个阻塞问题；Q75 五处核查全部通过（登记源以源码登记表为准，见 §一注）。TO-FILL 22 处按 KIT §6 流程待填数后重渲染并再做完整一轮校对。

未做：未改任何版文件、未跑 insert.py、未 commit、未 push、未发 Discord；未重渲染（只在 scratch 副本中重跑 `run.py` 复现登记表以核对题号映射）。
