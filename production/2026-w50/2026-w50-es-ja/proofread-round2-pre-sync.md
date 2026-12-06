# 校对报告 — La Lucerna · VOL.7 · 西班牙语周报 × 日语读者版（2026-W50）· 第二轮独立校对

- **刊期**：2026-12-07（周一）至 2026-12-13（周日），VOL.7
- **校对对象**：`production/2026-w50/2026-w50-es-ja/` — 8 张渲染卡 `cards/*.png`、print PDF `La-Lucerna-VOL7-es-ja.pdf`（7,268,334 B）、web PDF `La-Lucerna-VOL7-es-ja-web.pdf`（867,046 B）、8 页 SVG `svg/`、文本导出 `2026-w50-es-ja.text.md`（49,342 B）、`ABSTRACT.txt`、`registry.json`
- **校对员**：独立校对员（第 2 轮，与构建者无关），本轮只认渲染成品；对第 1 轮的全部结论不信任、逐项重做
- **校对日期**：2026-11-30
- **依据**：SOP 全文（以仓库 `SOP.md` 为准）；第 1 轮报告 `proofread-round1.md`（仅作问题清单来源，其结论全部重验）；本版 KIT `WEEKLY-KIT.md` §1/§7/§9（Q75 同步后更新版）
- **结论：定稿（填数前）。本轮完整全量校对发现 0 个新问题。第 1 轮唯一问题 F1（Q75 答案键错误）已修复并经五处逐一核验，`jugando` 全版 0 命中。TO-FILL 22 处原样保留，待填数轮另行重校。**

---

## 一、Q75 修复核验（第 1 轮 F1 的闭环，五处逐一确认）

第 1 轮唯一问题：P5 Q75 `dejar de` 后必须接不定式，旧键 `jugando` 错误；修复方案 B 已执行（答案改为 `jugar`，题头桥接句补注意句）。

| # | 核验处 | 结果 | 证据 |
|---|---|---|---|
| 1 | P8 SVG | ✓ 印 `75. jugar — dejar de + 不定詞` | `svg/p8-ejercicios.svg` 文本节点拼接：`…74. puente — puente = 連休 75. jugar — dejar de + 不定詞 76. estudiando — estudiar → estudiando…` |
| 2 | print PDF 文字层 | ✓ 印 `75. jugar — dejar de + 不定詞` | `pdftotext` 提取：`75. jugar — dejar de + 不定詞`（P8 文字层）；`jugando` 0 命中 |
| 3 | web PDF 文字层 | ✓ 与 print 逐字相同 | `pdftotext` 两文件均为 50,418 B，`cmp` IDENTICAL；`75. jugar` 各 1 处，`jugando` 0 命中 |
| 4 | `.text.md` | ✓ 第 1883 行 `75. jugar — dejar de + 不定詞` | 与 SVG 重导逐字节一致（见 §二） |
| 5 | `registry.json` | ✓ `n=75, key='jugar', note='dejar de + 不定詞'` | 注册表 150 条，编号 1–150 连续；Q76–78 仍为 `estudiando / cantando / viajando`（estar + 动名词，对照无误） |
| — | `jugando` 全版扫查 | ✓ **0 命中** | `grep -c jugando`：8 个 SVG 各 0、`.text.md` 0、`registry.json` 0；两份 PDF 文字层各 0 |
| — | 题头桥接句（读者母语注意句） | ✓ 已补 | P5 卡片与 SVG 一致：`動名詞（-ando / -iendo）で補おう。ただし dejar de の後は不定詞。` |
| — | 题干未动 | ✓ | P5 题干仍为 `La gente no deja de ___ a GTA VI. (jugar)`，与新键 `jugar` 自洽；P5 正文 `la gente no deja de jugar con él` 与答案一致，不再自相矛盾 |
| — | 核心一致性 | ✓ | 已修复核心 `core-es/svg/p8-ejercicios.svg` 印 `75. jugar — dejar de + infinitivo`，`jugando` 0 命中；`p8.py compare` CLEAN（见 §二） |

---

## 二、机械门禁复跑结果（独立复跑，非轻信 KIT 或同步组输出）

| 门禁 | 复跑结果 | 证据 |
|---|---|---|
| 文件哈希与 KIT §9 核对 | 通过：print `605b3752…`（7,268,334 B）、web `7cfa6249…`（867,046 B）、`.text.md` `80a160c0…`（49,342 B）、ABSTRACT `b9095664…` 与 KIT §9 **逐个一致** | 本轮实测 `sha256sum` |
| SVG 哈希与 KIT §9 核对 | 通过：P1 `87037672…`、P2 `2b0179eb…`、P3 `05e81a5e…`、P4 `4e3e0c55…`、P5 `34b46b7d…`（Q75 同步后）、P6 `d8097c0a…`、P7 `0cfb2e2b…`、P8 `ea8b1f8b…`（Q75 同步后），与 KIT §9 一致 | 本轮实测 |
| `tools/freeze.py diff`（对照已发核心 SVG） | 通过，exit 0；新增 CJK 3,240 字符（日语讲解层）、新增 Latin 字符串 89，与 KIT §7 同步后数值**完全一致** | 日志 `scratch-es-ja-proof2/freeze-proof2.log`、`freeze-proof2.json` |
| `tools/freeze.py baseline`（复现核心构建） | 通过，exit 0；核心 8/8 SVG 逐字节复现，核心文件完整性校验通过（运行前后哈希不变） | `freeze-baseline-proof2.log` |
| freeze 删除串逐条核查 | 通过：**无任何 ≥40 字符的西班牙语正文删除串**；唯一 >40 字符删除串为 P8 `57. muchísimos — muchísimos aficionados `，系答案重切分残片，该答案完整保留在本版 P8（卡片与 SVG 均印 `57. muchísimos — muchísimos aficionados`） | `freeze-proof2.json` 全量遍历 |
| `tools/p8.py extract --total 150` | 通过：**150/150**，编号 1–150 连续无缺重 | `p8extract-proof2.log`、`.json` |
| `tools/p8.py compare`（核心 P8 vs 本版 P8） | **CLEAN**：missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]（翻译题，键即译文句子，日语版写日语句子，属工具说明的 informational 情形） | `p8compare-proof2.json` |
| `tools/occlusion_audit.py svg/` | 通过：自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** | `occlusion-proof2.log`、`.json`（`flag_count: 0`） |
| 栏头出框扫查（`sweep_text_overflow.py`，B 组脚本复用） | 通过：**es-ja 0 flags**（right>1890 或 y>2690；同批 pt/nl/ru 亦 0） | `sweep-proof2.log` |
| print/web PDF `pdftotext` | 通过：均为 **50,418 字节**，逐字节一致（`cmp` IDENTICAL）；均为 8 页，1462.5 × 2025 pt；TO-FILL 各 22 处 | `print-pdftotext.txt`、`web-pdftotext.txt` |
| print/web 逐页位置比对（PyMuPDF span 级） | 通过：P2–P8 逐页 span 完全一致；P1 仅 1 处 span 的 x 坐标差 0.5 pt（刊头 `La Lucerna` 404.8 vs 404.3，CairoSVG 与 webpdf 渲染舍入），**文字多重集逐页一致**，且 `pdftotext` 已证两文件逐字节一致（见 §五注 2） | 本轮实测 |
| P8 答案最小字号 | 通过：实测 **10.125 pt**（P8 全部 span 的最小值），高于 SOP §1.1 下限 9.75 pt | 本轮实测（PyMuPDF，891 spans；见 §五注 3） |
| TO-FILL 残留 | **22 处**，SVG / print 文字层 / web 文字层 / 文本导出四处一致；分布 P1 7、P4 3、P6 12 | `grep -o TO-FILL` 逐处计数 |
| 文本导出与当前 SVG 一致性 | 通过：同步 B 组修正版导出器（`extract_text2_syncB.py`，标题按版目录名取 slug）从当前 SVG 重导，与已交 `.text.md` **逐字节一致**（49,342 B） | `reexport-proof2.text.md`、`reexport-proof2.log` |
| 注册表 vs P8 印刷键逐条比对 | 通过：150 条中仅 Q150 形式不同——注册表键为 `（自由記述、模範文は下）`，P8 印 `✓`，为作文题的既定标注惯例（与第 1 轮一致）；其余 149 条逐字一致，含 Q75 `jugar` 与 Q137/138 日语译文键 | 本轮实测（`p8extract-proof2.json` × `registry.json`） |

门禁日志存档：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-ja-proof2/`（`freeze-proof2.log/.json`、`freeze-baseline-proof2.log`、`p8extract-proof2.log/.json`、`p8compare-proof2.json`、`occlusion-proof2.log/.json`、`sweep-proof2.log`、`sweep-proof2.py`、`print.txt`、`web.txt`、`print-pdftotext.txt`、`web-pdftotext.txt`、`reexport-proof2.text.md`、`qstems.txt`、各页 SVG 文本节点 `p*.txt`）。

**关于 `tools/gates.py` 的说明**：仓库内 `gates.py` 为 W47 nl 版硬编码（核心路径、VOL.4、PDF 文件名均写死），无法直接用于 W50 es-ja；本轮按其构成步骤逐项单独重跑（freeze / p8 extract / p8 compare / occlusion / print-web 文字层比对 / P8 字号 / 注册表核对），与同步 B 组 `run_gates.sh` 的 W50 适配流程覆盖相同。`freeze.py baseline` 另行重跑（见上表）。

---

## 三、本轮全量校对覆盖与结果（SOP §8，第 2 轮从头全量）

除已修复的 F1 外，本轮发现 **0 个新问题**。以下逐项为独立核验记录（非复述 KIT 或第 1 轮）：

### 3.1 全部 150 题答案逐题复核

150 题逐题对题面、原文、图表重推，**全部正确**。按版复核要点（题号—重推结论）：

- **P1（Q1–10）**：Q1 7（正式集計 12月4～7日）、Q2 23（新議会 12月23日）、Q3 16（当選宣言 12月8～16日）、Q4 22（エル・ゴルド火曜日 12月22日）、Q5 350、Q6 176、Q7 C、Q8 B、Q9 A、Q10 B——全部与 P1 正文及「LA SEMANA EN CIFRAS」一致。
- **P2（Q11–28）**：Q11 7、Q12 8、Q13 3（ナバラ木曜 3 日）、Q14 31、Q15 diciembre（月名小写，正文 Ojo 栏明文规定）、Q16 he votado、Q17 has viajado、Q18 hemos visto、Q19 ha encendido、Q20 han comprado（现在完成时变位全对）、Q21 B、Q22 A、Q23 C（连休 12月5～8日共 4 天：周六 5 日～周二 8 日）、Q24 B（马德里灯光 11月21日点亮）、配对 Q25–28 puente→c、festivo→a、Inmaculada→b、trasladar→d——全部与正文及选项定义一致。
- **P3（Q29–46）**：Q29 Verdadero（第三支蜡烛周日 13 日）、Q30 Falso（El Gordo 是周二 22 日抽签，非 13 日）、Q31 Verdadero（RAE 周四 3 日投票选院长）、Q32 Falso（新版辞书 10月30日发布，非 12月3日）、Q33 Verdadero（12月8日为摆 belén 的传统日子）、Q34 vela、Q35 belén、Q36 décimo、Q37 sillón、Q38 estreno、Q39 B（Teatro Real）、Q40 B（99,990 词条）、Q41 C（连任需三分之二票）、Q42 B（《Trinidad》周五 11 日上映）、Q43 `La tercera vela se enciende el domingo 13.`、Q44 `El Gordo se sortea el martes 22.`、Q45 `La RAE vota a su director el jueves 3.`、Q46 `Todos preguntan cuándo se enciende la vela.`（间接疑问句无问号，正确）。
- **P4（Q47–64）**：Q47 A（第16节 12月11～14日）、Q48 B 18:30、Q49 C 21:00、Q50 B（欧冠第6节 12月8～9日）、Q51 A（国王杯第2轮 12月1～3日）、配对 Q52–55 jornada→b、fase liga→d、eliminatoria→a、pleno→c、Q56 más importante、Q57 muchísimos、Q58 peor、Q59 mejor、现在完成时改写 Q60 ha sumado、Q61 ha ganado、Q62 ha empezado、Q63 ha enfrentado（对手 Villarreal）、Q64 ha terminado——全部正确。
- **P5（Q65–82）**：Q65 A 103,8、Q66 C 19 日、Q67 B «Candy»、Q68 C Bad Bunny y RaiNao、Q69 B exámenes、Q70 emisora、Q71 canción、Q72 plantilla、Q73 exámenes、Q74 puente、**Q75 jugar**（已修复；estar 系 Q76 estudiando、Q77 cantando、Q78 viajando 均正确，唯 Q75 的 `dejar de` 要求不定式）、Q79 Verdadero、Q80 Falso（Judeline 唱 «Besito»）、Q81 Verdadero、Q82 Falso（«GTA 6 Car Wash» 是洗车视频潮流，非赛车游戏）。另核查同类陷阱：全卷动词短语后接形式仅此一处例外，无同类问题。
- **P6（Q83–100）**：Q83 B 176、Q84 A 350、Q85 C pactar、Q86 B 4 天、Q87 C 24 天（11月29日→12月23日，见 §3.3）、Q88 B（只登官方数据并注出处）、Q89 B（投票所集计周日 29 日 20:00 后开始）、Q90 A（各省分别分配）、Q91 C 3%、Q92 B provisional、Q93 B 68,2%、Q94 A（比 2023 年同一时刻高约 15 个百分点）、Q95 C（12月初天气稳定、多雾）、Q96 B（12月8～16日）、Q97 escrutinio、Q98 escaños、Q99 mayoría、Q100 pacto——全部与 P6 正文及图表一致。
- **P7（Q101–112）**：Q101 He votado、Q102 has viajado、Q103 hemos visto、Q104 B Visto（ver 的过去分词不规则）、Q105 belén、Q106 villancico、Q107 alumbrado、Q108 B un puesto（caseta = 市场摊位）、Q109 human（Cambridge 11月18日）、Q110 mogging（Collins 11月3日）、Q111 arancel（FundéuRAE 2025 年）、Q112 B 12月1日（Oxford）——全部正确。
- **P8（Q113–150）**：Q113 A brillan、Q114 B es、Q115 A empieza、Q116 B martes、Q117 A vuelve、Q118 B domingo（宪法日 12月6日周日）、Q119 A enciende、Q120 A salió、Q121 A、Q122 B、Q123 A、Q124 C 18:30、Q125 B、Q126 C 176、Q127 B 68,2%、Q128 C 99,990、阅读 Q129 A Lucía（周日上午在 Sevilla 投票）、Q130 B hace puente（Diego 周一 7 日连休）、Q131 A con su fecha、Q132 B «Dos ciudades, un puente»、造句 Q133 `El domingo votamos en España.`、Q134 `El lunes hacemos puente en Madrid.`、Q135 `El viernes empieza la jornada 16.`、Q136 `¿A qué hora empieza el escrutinio?`、翻译 Q137–140 日西对照准确（火曜日は無原罪の御宿りの祝日です／月曜日、私たちはマドリードで連休にします／El escrutinio general es del 4 al 7 de diciembre／Cada escaño tiene que contar）、配对 Q141–144 escrutinio→b、escaño→c、mayoría→d、pacto→a、对话 Q145 A décimo、Q146 A cuesta、Q147 A 22、Q148 A mercado、Q149 A cierra、Q150 作文题标注 ✓，范文实测 **99 词**（print PDF P8 文字层划界重算，`len(essay.split()) == 99`；与卡片印文 `El texto modelo tiene 99 palabras` 一致）。
- 编号 1–150 连续无缺重（p8 extract 150/150；P8 印刷键 150/150）；按版 P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38，合计 150；按级别 A2 47 / B1 75 / B2 28，与 KIT 一致。

### 3.2 日期与星期（全部用 `date`，Europe/Madrid 重验）

11-16 周一、11-19 周四、11-21 周六、11-29 周日、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-16 周三、12-17 周四、12-22 周二、12-23 周三；文中全部星期表述与之相符（含：RAE 投票 12-03 周四、Adviento 三支蜡烛 11-29／12-06／12-13 均为周日、32 强 12-16–17 周三–周四、El Gordo 12-22 周二、新议会 12-23 周三、Navarra 节日 12-03 周四、灯光点亮 11-21 周六、Dune 重映周五 12-04）。

### 3.3 数字逐项重算

- 选民总数 35,958,711＋2,769,645＝**38,728,356** ✓；El Gordo 净奖 400,000－20%×(400,000－40,000)＝**328,000** ✓；350＝176＋174 ✓（绝对多数 176、其余 174）；11月29日→12月23日共 **24 天** ✓；正式集计 12月4～7日共 4 天 ✓；GTA VI 11月19日＋三周＝12月10日，落在刊期内 ✓；68.2% 与「比 2023 年同一时刻高约 15 个百分点」自洽（68.2－15≈53.2，即 Q93/Q127 选项 A 数值）✓；正文零席位数字（P1/P6 结果框、P4 赛果一律 TO-FILL，未编造、未拿民调当结果）。

### 3.4 事实抽查（公开信源复核，本轮独立重查两项最关键事实）

- **GTA VI 2026-11-19 发售**：Rockstar 官网（rockstargames.com）确认 "Grand Theft Auto VI will now release on Thursday, November 19, 2026"；11-19 为周四，与本轮 `date` 核验一致。
- **DLE 第 24 版**：RAE 官网（rae.es）确认 2026-10-30（周五）发布，99,990 词条、约 209,000 义项，院长 Santiago Muñoz Machado 主持发布——与 P3 正文逐字相符。
- 其余事实与第 1 轮引用的趋势池出处一致，未发现矛盾：选举时间线（投票 11-29、正式集计 12-04–07、 reclamaciones 12-04–08、proclamación 12-08–16、新议会 12-23 10:00）、P6 正文「Sánchez 致电 Feijóo 祝贺」（填数轮按 KIT §6 填 PP/Feijóo 为胜者与正文无矛盾）、桥假九个自治区＋梅利利亚、马德里灯光 11-21 点亮、Belén 11-26–01-06、Plaza Mayor 市场 11-27–12-31、El Gordo 12-22 周二 09:00 Teatro Real、€2,870M、205 系列、每注 €20、LaLiga J16 与欧冠 J6 赛程、#gta6 103.8M / #huelga 96.6M / #mercadona 85.3M、年度词 Cambridge «human» 11-18、Collins «mogging» 11-03、Dictionary.com «maxxing» 10-25、Oxford 12-01 公布、FundéuRAE 2025 年 «arancel» 12-17。

### 3.5 日语讲解层逐项对照正文

- P1–P7 全部译注/词表逐项核对，注释词均真实出现在正文里；日语为原生表述，无机器翻译腔、无中文残留：简体中文特有字扫查命中全部为日语标准词内共享汉字——在（在外投票／現在完了形）、有（有権者）、都（都市）、的（目的語）、会（新議会／司会）、国（全国／国王杯），**中文残留 0 处**。
- 页脚家具「スペイン語週刊 VOL.7」「{n} ページ（全 8 ページ）」8 版全部正确；词注前缀「解説 — 」、P7 金句页码注「— {n} ページ —」均正确。
- P7 本周金句 8 句与正文逐字一致，日语译文准确、页码注正确（1/1/2/2/3/4/5/6 页）。
- ABSTRACT.txt：一行日语摘要，无 ASCII 双引号，含刊名、目标语、A2–B2、150 問与本期真实主题（29-N 正式集計、連休、エル・ゴルド、リーガ第16節、チャンピオンズリーグ、GTA VI），事实只取本期内容。
- P7 易错诊所 4 条全部正确：«He votar el 29» → «He votado el 29»；«La puente es larga» → «El puente es largo»（puente 为阳性）；«En diciembre 7 es festivo» → «El 7 de diciembre es festivo»；«Cuando se sabrá el resultado» → «Cuando se sepa el resultado»（cuando 后接虚拟式）。

### 3.6 8 版逐版看图（渲染卡全量目检）

- P1–P8 逐版看过：无溢出、无重叠、无压页脚、无细线穿字、无栏头出框；图片与出处齐全（P1 编辑部线描投票箱、P3 1853 年 Teatro Real 照片 Charles Clifford PD、P7 中世纪祈祷书、P8 天鹅钢笔）；P4 赛程表 10 场对齐、TO-FILL 注完整；P6 图表（350/176/174、1/4/24 天）与正文一致；P8 答案区 150 条完整、范文与图片位置正确；P5 桥接句与 Q75 新键位置正确。
- 第 1 轮报告 §3.7 所列核心 round1 F1–F9 的修复点在本版均已体现；F10（P2/P3/P5/P6/P7 中部留白带）仍在，属核心 round1/round2 已接受的非阻塞版式观察，SOP 未规定填满率，本轮不重复计入问题。

### 3.7 跨版引用、目录与页码

- 目录（P1「EN ESTA EDICIÓN」）页码与栏目名与各版一致；P1→P2（连休）、P1→P3（El Gordo）、P1→P6（正式集计）、P2→P7（读者来信）、P3→P4（国王杯）、P4→P6（集计读法）的跨版引用均指向正确版面；P1 简讯三条的页码注（LA COPA→4 页、EL GORDO→3 页、LA RAE→3 页）全部正确；页脚与 VOL.7 与台账一致。

---

## 四、问题清单

**无。本轮新发现问题 0 项。**

## 五、非阻塞观察（不计入问题，供协调员知悉）

1. **P1 刊头标语日译略拗口**（第 1 轮观察 1，原样承接）：「毎週　スペイン人が読むスペイン語を読む」。意思可懂，措辞可打磨，不阻塞定稿。
2. **P1 逐页位置比对 0.5 pt 舍入差**：print 与 web 的 P1 刊头 `La Lucerna` span 横坐标差 0.5 pt（404.8 vs 404.3），系 CairoSVG 与 webpdf 渲染舍入；两文件 `pdftotext` 逐字节一致（50,418 B），文字内容无差异，不阻塞。
3. **P8 span 计数 891 vs 第 1 轮 892**：本轮 PyMuPDF 实测 P8 共 891 个 span（第 1 轮记 892），最小字号同为 10.125 pt；差 1 个 span 属提取器版本/切分差异，最小字号——即门禁所核之值——一致，不阻塞。
4. **KIT 文字层字节数口径已统一**：KIT §7/§9 现记 print/web 文字层 50,418 字节，本轮 `pdftotext` 实测与之完全一致；第 1 轮所记的口径差异（49,264）已随 KIT 更新消除。PyMuPDF 提取为 49,306 字节，系另一提取器的计数口径，不影响结论。

---

## 六、定稿条件

- 第 1 轮 F1 已修复并经本轮五处核验（§一），无残留。
- 本轮全量重校 150 题、日期、数字、事实、日语层、8 版目检、全部机械门禁：**0 新问题**。
- **结论：定稿（填数前）。**TO-FILL 22 处待填数轮按 KIT §6 流程填入并另行重校；填数不改变本轮已核验的任何内容。
