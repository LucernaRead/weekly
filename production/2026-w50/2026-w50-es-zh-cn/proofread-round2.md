# 校对报告 — La Lucerna · VOL.7 · 西班牙语 × 简体中文读者版（2026-W50）· 第二轮独立校对

- **刊期**：2026-12-07（周一）至 2026-12-13（周日），VOL.7
- **校对对象**：`production/2026-w50/2026-w50-es-zh-cn/` — 8 张渲染卡 `cards/*.png`、print PDF `La-Lucerna-VOL7-es-zh-cn.pdf`（3,880,106 B）、web PDF `La-Lucerna-VOL7-es-zh-cn-web.pdf`（755,812 B）、8 页 SVG `svg/`、文本导出 `2026-w50-es-zh-cn.text.md`（45,637 B，1,891 行）、`ABSTRACT.txt`、`WEEKLY-KIT.md`
- **校对员**：独立校对员（第 2 轮，与构建者无关），本轮只认渲染成品
- **校对日期**：2026-12-01
- **依据**：SOP 全文；核心 `core-es/`（round2 零问题定稿，fix3）作对照；构建者 KIT 仅作参考，全部结论自行核验
- **本轮性质**：第 1 轮曾称 0 问题，但两名校对员均漏查 Q75 核心级错误（P8 答案键 `jugando` 应为 `jugar`），该 0 问题结论已被协调员撤回。**本轮是全新的完整一轮，未信任 round1 的任何结论，150 题逐题重推、门禁全部只读重跑。**
- **结论：本轮完整全量校对发现 0 个问题——定稿（填数前）。**（定稿范围：本轮校对的填数前版本；22 处 TO-FILL 填数后须按 KIT §6 流程重渲染并再做完整一轮校对，见 §七。）

---

## 一、Q75 修复核验（本轮首要任务，五处逐一确认）

round1 漏查的核心级错误：Q75 题干「La gente no deja de ___ a GTA VI. (jugar)」的答案键曾印 `jugando`。`dejar de` 后接不定式，`jugando` 属语法错误；正文 P5 本身即用「la gente no deja de jugar con él」作证。本轮五处逐一核实，**全部印新键 `75. jugar — dejar de + 不定式`**：

| 处 | 核验结果 |
|---|---|
| 1. P8 SVG `svg/p8-ejercicios.svg` | ✓ 印 `75. jugar — dejar de + 不定式`（与核心 P8 逐串比对，唯一差异即此注释语言：核心 `…dejar de + infinitivo`，本版 `…dejar de + 不定式`，见 §三） |
| 2. print PDF 文字层 | ✓ `pdftotext` 检出 `75. jugar — dejar de + 不定式` |
| 3. web PDF 文字层 | ✓ 同上，与 print 逐字节一致 |
| 4. `.text.md` 第 1890 行 | ✓ `75. jugar — dejar de + 不定式` |
| 5. 登记表（registry） | ✓ 登记源 `content56.py` L90：`e.ex("B1", "完成句子", "jugar", "dejar de + 不定式", "La gente no deja de ___ a GTA VI. (jugar)"…)`；版内无独立 registry.json 文件，登记表由 `run.py` 全量重跑在进程内重建，以 P8 SVG + 文字层为准（与 KIT §10 所述一致）；`p8.py extract` 150/150 与 `p8.py compare` CLEAN 佐证登记表与印刷键一致 |

- **题头桥接句**：P5 练习 C 题头已按读者母语补注意句，SVG 与卡片均印「用动名词（-ando / -iendo）补全句子，注意 dejar de 后接不定式。」（卡片目检：第一行以「注意」结尾、第二行起「dejar de 后接不定式。」，为正常换行，无空格缺失、无视觉缺陷；与 `content56.py` L89 桥接句逐字同）。
- **`jugando` 全版 0 命中**：`svg/` 全部 8 页、`2026-w50-es-zh-cn.text.md`、print/web 双 PDF 文字层（plain 与 -layout 两版）均为 0 命中。仅有的 `jugando` 字样在 `WEEKLY-KIT.md` §10 与 `proofread-round1.md` 中，均为记录本次修复的历史文字，不是版面内容。
- **语义复核**：Q75 同组 Q76–78 的动名词键无误（`estudiando` / `cantando` / `viajando`，均为 estar + 动名词，无 `dejar de` 结构），Q75 是该组唯一的 `dejar de` 陷阱题，键 `jugar` 正确。
- **修复范围确认**：P1–P7 SVG 与核心逐字节相同（§三），本次同步只动 Q75 相关（P5/P8 卡片随重渲染更新），无其他内容变动。

## 二、构建产物与 KIT 核对

| 产物 | 本轮实测值 | KIT §9（同步后） | 结论 |
|---|---|---|---|
| print PDF | 3,880,106 B，SHA-256 `10d88c4b7eab03d44adc150ae18dc1c18a7b32865fdb0efe6fe0e79cf98cfb1c` | 3,880,106 B，`10d88c4b7eab03d44…` | 一致 |
| web PDF | 755,812 B，SHA-256 `ad659bc7e2c161c521e3af61be5bb8f49a6ec75d133775aa0cd216d45b1b6aa6` | 755,812 B，`ad659bc7e2c161c…` | 一致 |
| .text.md | 45,637 B，1,891 行，SHA-256 `c8b9e9fd6a19195ece9ddfdb10937bb7eea23db8ded8d788d21098c4e587d70d` | 45,637 B，1,891 行，`c8b9e9fd6a19195…` | 一致 |
| SVG 哈希（12 位前缀） | P1 ad4192eae508、P2 b82a012ec784、P3 8e2f211c01cc、P4 dca50e6abe00、P5 5059bce62354、P6 3a9c5eb2de8b、P7 cf3418269cbe、P8 855eec387026 | 与 KIT §9 所列 8 个前缀逐一相同 | 一致 |
| print/web PDF 文字层 | `pdftotext`（plain）均为 46,499 字节，`cmp` IDENTICAL，均为 8 页；`-layout` 版均为 106,923 字节，亦 IDENTICAL | 46,499 字节、逐页文字相同 | 一致 |
| P8 答案最小字号 | PyMuPDF 实测 **10.125 pt** | 10.125 pt | 一致，≥ SOP §1.1 下限 9.75 pt |

## 三、恒等扩散核实与 freeze baseline

- `tools/freeze.py diff`（核心已发 SVG vs 本版 SVG，本轮独立复跑，rc=0）：**P1–P7 0 差异**；P8 ＋2/－1 串，逐串比对确认唯一差异即 Q75 注释语言——核心侧 `75. jugar — dejar de + infinitivo`，本版侧 `75. jugar — dejar de + ` 与 `不定式`（SVG 分两个 text 元素印刷）；新增 CJK 仅「不定式」3 字。
- `tools/freeze.py baseline`（核心代码重跑，本轮独立复跑，rc=0）：**8/8 SVGs byte-identical**，核心已发 SVG 与重建值完全一致，核心文件未被本次运行改动（8 文件重哈希核验 unchanged）。本版 P1–P7 SVG 与核心逐字节相同（SHA 比对 IDENTICAL），P8 仅 Q75 注释语言不同。
- 简体中文讲解层：全文 1,891 行通读，语言自然、地道，无机翻痕迹；繁體探针（60 余个繁體专有字）**零命中**；`TODO`/`FIXME`/`Lorem`/`placeholder`/`SOP`/`校对` 等内部词零命中；文本导出 ASCII 双引号 0 个。
- **结论：P1–P7 与核心逐字节相同、P8 仅 Q75 注释语言不同，是恒等扩散 + Q75 同步的正确结果。**核心讲解层本身就是简体中文，扩散无内容可改。

## 四、机械门禁复跑结果（独立复跑，非轻信构建者输出）

| 门禁 | 复跑结果 | 证据 |
|---|---|---|
| `tools/freeze.py diff` | 通过：P1–P7 0 差异；P8 仅 Q75 注释语言不同（§三） | rc=0，日志 `freeze-diff.log` |
| `tools/freeze.py baseline` | 通过：**8/8 byte-identical**，核心完整性未变 | rc=0，日志 `freeze-baseline.log` |
| `tools/p8.py extract --total 150` | 通过：**150/150**，编号 1–150 连续无缺重 | rc=0，日志 `p8-extract.log` |
| `tools/p8.py compare`（vs 核心已发 P8 SVG，fix3） | 通过：**CLEAN**（missing=[]、extra_count=0、uncertain=[]、keydiff=[]） | rc=0，日志 `p8-compare.log` |
| `tools/occlusion_audit.py svg/` | 通过：自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** | rc=0，日志 `occlusion.log` |
| print/web PDF `pdftotext` | 通过：plain 版均为 **46,499 字节**，逐字节一致；均为 8 页 | `cmp` IDENTICAL，`print-plain.txt` / `web-plain.txt` |
| print/web PDF 文字层逐页比对 | 通过：按换页符分 8 页，逐页字节数完全相同（4436/4555/4231/4469/3630/5287/4359/9067） | 本轮终端输出 |
| P8 答案最小字号 | 通过：PyMuPDF 实测 **10.125 pt**，≥ SOP §1.1 下限 9.75 pt | 本轮终端输出 |
| 栏头溢出扫查 `sweep_text_overflow_syncC.py` | 通过：**0 flags**（right>1890 或 y>2690） | rc=0，日志 `sweep.log` |
| `head_check.py`（同步渲染 run 日志） | 通过：**HEAD CHECK PASS 0 defects**；日志无 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；ALL DONE | 日志 `run-sync-C-zh-cn.log` |
| PDF 页面越界扫查（PyMuPDF spans） | 通过：8 页均 0 个越界 span | 本轮终端输出 |
| TO-FILL 计数 | 通过：**22 处**，SVG / `.text.md` / print / web 四处一致（17 处 `[TO-FILL]` + 5 处标题标记 `TO-FILL — …`） | 本轮终端输出（分版：P1 7、P4 3、P6 12） |

## 五、本轮全量校对覆盖与结果（SOP §8，从头全量，不信任 round1）

本轮发现 **0 个问题**。以下逐项为独立核验记录：

### 5.1 全部 150 题答案逐题重推

150 题逐题对题面、原文、图表重推，并将重推结果与 P8 印刷答案键逐项比对，**150/150 一致**（比对脚本输出见工作日志 `derived-answers.json` / `parsed-keys.json`；唯一一行解析伪差为 Q62 键跨行续行「— empezar → ha empezado」，键文本本身与重推逐字相同）。要点：

- P1（Q1–10）：Q1 7、Q2 23、Q3 16、Q4 22、Q5 350、Q6 176、Q7 C、Q8 B、Q9 A、Q10 B，全部与正文（正式计票 4–7 日、新议会 12-23、宣布当选 8–16 日、El Gordo 周二 22 日、350/176）一致。
- P2（Q11–28）：日期填空 Q11 7、Q12 8、Q13 3、Q14 31、Q15 diciembre；现在完成时 Q16 he votado、Q17 has viajado、Q18 hemos visto、Q19 ha encendido、Q20 han comprado；单选 Q21 B、Q22 A、Q23 C、Q24 B；配对 Q25 c、Q26 a、Q27 b、Q28 d，全部与选项定义一致。
- P3（Q29–46）：判断 Q29 V、Q30 F、Q31 V、Q32 F、Q33 V；填空 Q34 vela、Q35 belén、Q36 décimo、Q37 sillón、Q38 estreno；单选 Q39 B（Teatro Real）、Q40 B（99.990 词条）、Q41 C（三分之二）、Q42 B（Trinidad 周五 4 日）；造句 Q43–45 与间接疑问 Q46（「Todos preguntan cuándo se enciende la vela」，不用问号）全部正确。
- P4（Q47–64）：单选 Q47 A、Q48 B、Q49 C、Q50 B、Q51 A；配对 Q52 b、Q53 d、Q54 a、Q55 c；比较级 Q56 más importante、Q57 muchísimos、Q58 peor、Q59 mejor；现在完成时 Q60「El Barcelona ha sumado 12 puntos en la Champions」、Q61「El Madrid ha ganado cinco partidos」、Q62「La segunda ronda de la Copa ha empezado el 1 de diciembre」、Q63「El sorteo ha enfrentado al Sestao con el Villarreal」、Q64「El Real Madrid ha terminado primero la jornada 5」——五题全部为出版前已完成事实（欧冠 J5、皇马 5 胜、国王杯第二轮 12-01 已开始、11-23 抽签 Sestao–Villarreal、皇马 J5 第一），无编造赛果。Q63 对阵来源见 §五 5.7。
- P5（Q65–82）：单选 Q65 A（103,8M）、Q66 C（11-19）、Q67 B（Candy）、Q68 C（Bad Bunny y RaiNao）、Q69 B；填空 Q70 emisora、Q71 canción、Q72 plantilla、Q73 exámenes（examen 的复数，题干已注明「有的词要变位」）、Q74 puente；动名词 Q75 **jugar**（dejar de + 不定式，本轮重点复核，见 §一）、Q76 estudiando、Q77 cantando、Q78 viajando；判断 Q79 V、Q80 F、Q81 V、Q82 F，全部正确。
- P6（Q83–100）：读图 Q83 B（176）、Q84 A（350）、Q85 C（pactar）、Q86 B（4 天）、Q87 C（24 天）、Q88 B（只登官方数据并注明来源）；理解 Q89 B（周日 29 日 20:00）、Q90 A（各省分配）、Q91 C（3%）、Q92 B（临时的）；Q93 B（68,2%）、Q94 A（比 2023 年高约 15 个百分点）、Q95 C（稳定、多雾）、Q96 B（8–16 日）；填空 Q97 escrutinio、Q98 escaños、Q99 mayoría、Q100 pacto，全部正确。
- P7（Q101–112）：Q101 He votado、Q102 has viajado、Q103 hemos visto、Q104 B（visto）；Q105 belén、Q106 villancico、Q107 alumbrado、Q108 B（caseta 是市场摊位）；Q109 human、Q110 mogging、Q111 arancel、Q112 B（Oxford 12 月 1 日），全部正确。
- P8（Q113–150）：Q113 A、Q114 B、Q115 A、Q116 B、Q117 A、Q118 B、Q119 A、Q120 A；Q121 A、Q122 B、Q123 A、Q124 C、Q125 B、Q126 C、Q127 B、Q128 C；阅读 Q129 A（Lucía）、Q130 B（Diego 周一连休）、Q131 A（按日期读结果）、Q132 B（「Dos ciudades, un puente」）；造句 Q133「El domingo votamos en España」、Q134「El lunes hacemos puente en Madrid」、Q135「El viernes empieza la jornada 16」、Q136「¿A qué hora empieza el escrutinio?」；翻译 Q137–140 中西对照准确（「周二是圣母节」「周一我们在马德里连休」「El escrutinio general es del 4 al 7 de diciembre」「Cada escaño tiene que contar」）；配对 Q141 b、Q142 c、Q143 d、Q144 a；对话 Q145 A（décimo）、Q146 A（cuesta）、Q147 A（22）、Q148 A（mercado）、Q149 A（cierra）；Q150 范文题标注 ✓，范文实测 99 词。
- 答案键 150/150：文本导出答案区编号 1–150 无缺无重（程序核对：unique 150、missing []）；P8 印刷答案与注册表一致（`p8.py extract` 150/150 与 `p8.py compare` CLEAN 佐证；Q62 键跨行续行「— empezar → ha empezado」P8 卡目检确认在列）。

### 5.2 编号、级别、按版题量

- 编号 1–150 连续无缺重（答案区程序核对 + `p8.py extract` 150/150）。
- 按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38，合计 150 ✓（答案区「— PÁGINA N —」分区逐一核对）。
- 按级别（本轮按构建源码 `content*.py` 的 `e.ex` / `match_set` 注册调用独立点数，含配对题 1 调 4 题的折算）：**A2 47 / B1 75 / B2 28**，与 KIT 一致；分版：P1+P2 A2 22/B1 6；P3+P4 A2 10/B1 26；P5 B1 18、P6 B2 18；P7 A2 4/B1 4/B2 4；P8 A2 11/B1 21/B2 6。P8 练习 A–H 分栏题号与答案分区（— PÁGINA 1–8 —）对应无误。

### 5.3 日期与星期（全部用 `date`，Europe/Madrid 核验）

11-19 周四（GTA VI 发售）、11-21 周六（马德里灯光点亮）、11-29 周日（29-N 大选）、12-03 周四（RAE 投票）、12-04 周五、12-05 周六、12-06 周日（宪法日）、12-07 周一、12-08 周二（Inmaculada）、12-09 周三、12-10 周四（RAE 新程序）、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-16 周三（dieciseisavos）、12-22 周二（El Gordo）、12-23 周三（新议会成立）；10-30 周五（DLE 发布）、11-14 周六（洗车模板）、11-16 周一（#gta6 当周）、10-25 周日（Dictionary.com 年度词）、11-18 周三（Cambridge 年度词）。文中全部星期表述与之相符。

### 5.4 西班牙语全文精读（文本导出 1,891 行 + 8 张 PNG）

拼写、重音、性数配合、变位、标点、重复词、截断句逐版精读，**无问题**。抽查要点：`dieciseisavos`、`previsiblemente`、`wéstern`、`turistificación`/`basuraleza` 拼写正确；`el puente` 阳性（P7 诊所「La puente es larga」→「El puente es largo」正确）；日期格式「el 7 de diciembre」（P2「LOS DÍAS」专栏与 P7 诊所一致）；`cuando + 将来虚拟式`（「Cuando se sepa el resultado」正确）；间接疑问句 Q46 不用问号正确；`la 24.ª edición`、`el tercer mandato` 正确；西语数字格式一致（38.728.356、99.990、2.870、103,8、68,2%、482,90）。

### 5.5 讲解层逐项对照正文（SOP §8.1）

P1–P7 全部译注/词表程序核对，注释词均真实出现在当页正文里：P1 el escrutinio general / el voto exterior (CERA) / la proclamación / la mayoría absoluta；P2 el puente / trasladar / laborable / la Inmaculada；P3 la vela / la corona / el belén / el sillón / el estreno；P4 la jornada / la fase liga / el pleno de victorias / la eliminatoria / el modesto；P5 la emisora / la plantilla / el lavado de coches / repasar / el modo estudio；P7 belén / villancico / alumbrado / caseta / pista de hielo、human / mogging / maxxing / arancel / turistificación / basuraleza / influencer。中文释义无错译（抽查：`trasladar` 挪假、`laborable` 工作日、`el décimo` 彩票（十分之一张）、`la mayoría absoluta` 绝对多数、`la Inmaculada` 圣母无染原罪节）。

### 5.6 目录、跨版引用、页码、级别徽章

- P1 目录 7 条版名、级别与实际各版一致（P2 A2、P3 A2→B1、P4 B1、P5 B1、P6 B2、P7 A2→B2、P8 todos）。
- P1→P2/P3/P6、P2→P7（「las mejores salen en la página 7, Cartas de los lectores」）、P3→P4、P4→P6 的版面指引均指向正确版面；P1「UNA SEMANA, TRES CITAS」三事（周一 7 桥假、周二 8 Inmaculada＋Barça–City、周日 13 第三支蜡烛＋Atlético–Valencia）与 P2/P4/P3 一致。
- P4 赛程表 10 场与正文逐场一致（日期、时间、球场：La Cerámica、Villamarín、Riazor、Anoeta、Bernabéu 均正确；周一 14 日 Espanyol–Celta 标注「fuera de esta semana」正确）。
- P7 本周金句 8/8：逐字核对正文与 P7——8 句均在 P1–P6 正文原句出现且与 P7 引用逐字一致，页码标注正确（P1/P1/P2/P2/P3/P4/P5/P6）。本轮以 SVG 文本核实其中 2 句（P3 句、P6 句）在导出文本中因跨栏断行而计数为 1 的情形，实为导出断行 artifact，正文与 P7 均在位。
- 页脚「第 N 版／共 8 版」8 版齐全；刊头 VOL.7、刊期「SEMANA DEL 7 AL 13 DE DICIEMBRE DE 2026」正确。
- P8 范文「Mi puente de diciembre」：`content8.py` MODELO 实测 **99 词**（本轮按源码字符串复数亦为 99 词）；内容自洽（周一 7 连休、周二 8 Inmaculada、周五 11 第 16 轮开赛、周日 13 第三支蜡烛与正式计票、周二 22 El Gordo）。

### 5.7 事实与来源抽查

- **Q63 对阵来源（本轮独立核实）**：趋势池 `trends/es.md` T-09（RFEF 2026-11-23 抽签，28 场第二轮对阵）首列即 Sestao–Villarreal；核心 KIT 与核心 round1/round2 记录该题曾由错误的「El Sestao elimina al Espanyol」修正为本次抽签事实。Q63 题干为已发生抽签事实，非编造赛果。
- **LaLiga 第 16 轮 10 场赛程**：与 round1 公开网络复核结论一致（EFE、besoccer、minutonoventa 三处一致），本轮以正文＋赛程表逐场复核无出入；欧冠第 6 轮五场（futbolhorarios、TyC Sports、Kirolbet、Eurosport 四处一致）亦与本版一致；J5 赛后皇马 5 胜 15 分第一、巴萨 12 分第四与来源一致。
- 其余事实与核心 round2 核验一致（桥假九自治区＋梅利利亚名单、马德里灯光 11-21 点亮/1,400 万＋LED/250＋处/Sol 树约 37 米/Cibeles 22.2 米、Plaza Mayor 市场 11-27–12-31/104 摊、Belén 500＋人物/约 130 m²、El Gordo 2,870M/205 系列/100,000＋1,807 新球、RAE 12-03 投票/三分之二/DLE 10-30/99,990 词条/约 209,000 义项、年度词 human/mogging/maxxing 与 Oxford 12-01/FundéuRAE 2025 年 arancel 12-17、圣诞消费 482.90 欧元/31% 用 AI、GTA VI 11-19 发售/#gta6 103.8M/#huelga 96.6M/#mercadona 85.3M/Cocoteo FM 与三位西班牙歌手、29-N 18:00 投票率 68.2%/Sánchez 致电 Feijóo 祝贺）：本轮通读未发现与趋势池矛盾之处。
- 算术复核：选民总数 35,958,711＋2,769,645＝38,728,356 ✓；11-29→12-23 共 24 天 ✓；正式计票 12-04→12-07 共 4 天 ✓；El Gordo 净奖 400,000－20%×(400,000－40,000)＝328,000 ✓（40,000 以上部分征 20%，非全额征税）；68.2% 比 2023 年同一时刻（53.2%）高约 15 个百分点 ✓；176＋174＝350 ✓。

### 5.8 8 版逐版看图

8 张 PNG（均为 1950×2700）全部目检，无溢出、无重叠、无压页脚、无细线穿字（几何审计 0 flags、栏头溢出 0 flags、PDF 越界 span 0 佐证）。逐版记录：P1 头版完整（TO-FILL 结果框、五大看点、目录、闪电问答 Q7–10 均清晰）；P2 各地放假一览与 LOS DÍAS 专栏、Q11–28 清晰；P3 Teatro Real 1853 照片标注「Fotografía: Charles Clifford, 1853 — dominio público (Wikimedia Commons)」、Q29–46 清晰；P4 十场赛程表与 TO-FILL 行、Q47–64 清晰，Q63 题干「El sorteo enfrenta al Sestao con el Villarreal」在位；P5 桥接句「注意 dejar de 后接不定式」正常换行印刷、Q65–82 清晰，Q75 题干「La gente no deja de ___ a GTA VI. (jugar)」在位；P6 结果表、两张图表（176/174 柱、1/4/24 天柱，均带数字标注）与 Q83–100 清晰；P7 三级精讲、易错诊所、金句 8 条、Marta 示例信与 VOL.8 预告、Q101–112 清晰；P8 38 题与 150 题答案键全部清晰，**「75. jugar — dejar de + 不定式」在答案区在位**，Q62 键跨行续行在位，范文 99 词标注与天鹅钢笔图注「Pluma de cisne — dominio público (Wikimedia Commons)」在位。

---

## 六、核实通过清单

- **TO-FILL 22 处均诚实占位、无预写**：P1 结果框 7 处、P4 赛果 3 处、P6 结果表 12 处；SVG / PDF 文字层 / 文本导出 / print / web 五处计数一致，均为 22。无预写比分/席位/得票；通读全文无任何席位数字（仅题号 132–134 本身）。
- **P6 正文 Sánchez 致电 Feijóo 与结果框 TO-FILL 的一致性**：核心 KIT §6 一致性要求已写入版本 KIT §6——填数轮填入 P1 结果框「得票胜者 / 席位胜者」与 P6 结果表时，胜者须与正文一致（PP / Feijóo 为胜者）；若官方结果与正文胜者表述冲突，须先改正文、再填数框，不得只改一边。本轮核实：P6 正文仍为「el presidente Sánchez llamó a Feijóo para felicitarle por la victoria」，结果框仍为 TO-FILL，无矛盾可犯。
- **W49 承诺兑现**：P1/P6 结果（TO-FILL 待填）、P2/P3 圣诞（灯光/市场/将临期）、P7 读者园地（Marta 示例信＋双语披露，承诺顺延 VOL.8）、P4 欧冠 J6、P1/P3 El Gordo；P7 下期预告为 VOL.8。
- **三项待核实均未写入正文**：国王杯 1/16 抽签日未写（只写 32 强比赛日 12-16–17）；Doomsday 上映日未写（P3 电影段无此片）；FundéuRAE 年度词公布日期未写（P7 只写「12 月选」，2026 年「aún no se conoce」）。
- **P7 读者园地**：Marta 示例信明确标注「（ejemplo, escrito por la redacción）」，附中西双语编辑部说明（「sin cartas reales al cierre… la promesa pasa al VOL.8」/「截稿时未收到真实来信…承诺顺延至 VOL.8」），无编造来信。
- **ABSTRACT.txt**：一行简体中文读者版摘要，无 ASCII 双引号，含刊名、目标语、主题（29-N、puente、El Gordo、Champions、GTA VI）、150 题与 A2–B2 分级，事实只取本期内容。
- **P6 图表柱长非严格按比例**：与核心 round2 记录一致——「EL CONGRESO」176/174 两柱与「¿CUÁNDO SE SABE EL RESULTADO?」1/4/24 天三柱均为示意长度，但每柱均带数字标注，Q87 等读图题按标注数字作答，不构成错误，不列为问题。
- **P2/P5/P7 中部留白带**：与核心 round1/round2 记录一致——留白带仍在（P5 第 2–4 栏中部最明显），但 SOP 未规定版面填满率，本身定性为「不阻塞」的版式观察，按原定处理未改，不计入问题。

## 七、说明（不计入问题数）

1. **P8 G 对话 Q145–149 五题正确答案全为 A**（décimo / cuesta / 22 / mercado / cierra）。五题答案本身全部正确（本轮逐题重推）；SOP §8 无答案分布均衡要求；核心 round2（独立、零问题）亦未将此列为问题。本轮不计入问题，仅作记录：建议未来版本打乱该组选项顺序，避免可猜测的模式。不阻塞定稿。
2. **P1 Q7 选项 A/B 省略「de diciembre」**（A. 29 al 30 · B. 8 al 16 · C. 4 al 7 de diciembre）：省略式写法，题干「El escrutinio general es del...」已限定语境，无歧义，不构成错误。
3. **ABSTRACT 措辞「11 月 29 日大选官方结果」**：摘要为本期主题概括；本期正文对官方结果的处理是程序性事实＋TO-FILL 待填，填数轮补填后摘要逐字成立。填数前版本的摘要按惯例写给填数后的成品，不构成错误。
4. **P7「Oxford anuncia la suya el 1 de diciembre」现在时**：与核心 round2 记录一致——建版日 11 月 30 日时 12 月 1 日未到，用现在时合理；西班牙语报刊现在时叙述近期事件属常规用法，非事实错误。填数轮若已知获奖词可顺带改为过去时并补获奖词，未知则保持原样。
5. **P8 综合评估复测 P1–P7 事实属设计**：Q93/Q127（18:00 投票率 68.2%）、Q48/Q124（巴萨客战马拉加 18:30）、Q40/Q128（词典 99,990 词条）、Q51/Q123（国王杯第二轮 12 月 1–3 日）等为 P8 对前版内容的复测，题干相同、选项顺序有别，属综合评估的既定做法，非编号或内容错误。
6. **round1 的 0 问题结论已被撤回，本轮不沿用**：round1 报告与本轮重推结果在 149 题上一致，仅 Q75 一题 round1 称正确（`jugando`）而本轮证实为错误——该错误已在同步批 C 组修复，本轮五处核验确认修复到位（§一）。除 Q75 外，本轮未发现 round1 漏查的其他问题。

## 八、未验证清单

- 实时外部事实（如 Oxford 12 月 1 日公布结果、RAE 12 月 3 日投票结果）未用公开网络复核——本期建版时（11 月 30 日）这些事件尚未发生，趋势池为核验依据；其结果属于填数轮/下期核对范围，不属于本轮定稿条件。已用公开网络复核的事实见 §五 5.7（LaLiga J16、欧冠 J6，沿用 round1 复核结论并以正文逐场复核）。
- 网站封面（cover.json / 封面块 / 动图）不在本版校对范围内，未核验。
- 入仓、推送、Discord 投递不在本轮范围内（本轮只校对、不改源码、不重渲染、不 commit、不 push、不发 Discord、不跑 insert.py）。
- 本轮未取渲染锁（未渲染）；未动核心任何文件；未手改 index.json。
- 工作日志与中间文件：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-zh-cn-proof2/`（freeze-diff.log、freeze-baseline.log、p8-extract.log、p8-compare.log、occlusion.log、sweep.log、print-plain.txt、web-plain.txt、print.txt、web.txt、derived-answers.json、parsed-keys.json、freeze-base-proof2/）。

## 九、结论

**本轮完整全量校对发现 0 个问题：问题总数 0（重大 0 / 中等 0 / 轻微 0）。结论：定稿（填数前）。**

定稿范围说明：本次定稿的是**填数前版本**（22 处 TO-FILL 诚实占位；Q75 同步修复已核验到位）。按 KIT §6 填数流程，填数轮填入官方结果并重渲染后，须再做完整一轮全量校对（SOP §8 循环规则：任何内容变更 → 重渲染 → 从头再做一轮全量校对，直到一整轮零问题），填数后的版本不得以本轮结论直接交付。

---

*校对员：独立校对员（W50 西班牙语 × 简体中文，第 2 轮）· 2026-12-01*
*校对日志：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-zh-cn-proof2/`*
