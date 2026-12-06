# 校对报告 — La Lucerna · VOL.7 · 西班牙语 × 繁體中文讀者版（2026-W50）· 第二轮独立校对

- **刊期**：2026-12-07（周一）至 2026-12-13（周日），VOL.7
- **校对对象**：`production/2026-w50/2026-w50-es-zh-tw/` — 8 张渲染卡 `cards/*.png`、print PDF `La-Lucerna-VOL7-es-zh-tw.pdf`（3,951,264 B）、web PDF `La-Lucerna-VOL7-es-zh-tw-web.pdf`（879,089 B）、8 页 SVG `svg/`、文本导出 `2026-w50-es-zh-tw.text.md`（45,665 B，1,892 行）、`ABSTRACT.txt`
- **校对员**：独立校对员（第 2 轮，与构建者、与第 1 轮校对员无关）
- **校对日期**：2026-12-01
- **依据**：SOP 全文（仓库 `SOP.md` 为准，尤其 §8 校对闭环、附则一几何审计、§1.1 视觉规范）；核心 `production/2026-w50/core-es/`（fix3，round2/round3 定稿）及其已发 PDF `La-Lucerna-VOL7.pdf`；构建者 KIT 仅作参考，全部结论自行核验
- **前提**：第 1 轮「0 问题」结论已被协调员撤回（两名校对员均漏查 Q75 核心级错误）。**本轮是全新的完整一轮，不信任 round1 的任何结论，逐项重做。**round1 报告只作定位参考；下文凡引 round1 结论处均已独立复核，复核不符处见 §七。

## 结论：定稿（填数前）—— 0 个内容问题

**本轮完整全量校对发现 0 个内容问题（M/m 均为 0），建议定稿（填数前版本）。**Q75 修复五处全部核验通过（§一）；150 题逐题重推全部正确（§三）；全部机械门禁通过（§二）；8 版卡片逐张目检无溢出、无重叠、无压页脚（§五）。22 处 TO-FILL 填数后须按核心 KIT §6 流程重渲染并再做完整一轮校对，见 §六。

**问题清单：无。** 仅有 3 项非阻塞观察（§六，O2/O3/O4；O1 按协调员裁定不列为问题）与 2 项对 round1 表述的订正（§七，C1/C2，皆非版面缺陷）。

---

## 一、Q75 修复核验（五处逐一确认 + 桥接句 + 全版扫查）

核心错误：P8 答案键 `jugando` 应为 `jugar`（`dejar de` 后接不定式，不接动名词）。核验结果：

| # | 位置 | 核验方法 | 结果 |
|---|---|---|---|
| 1 | P8 SVG `svg/p8-ejercicios.svg` | 文本节点拼接后检索 | ✓ 印 `75. jugar — dejar de + 不定式`（键与注释分属两个 `<text>` 节点，拼接后完整；卡片目检亦见该行在位） |
| 2 | print PDF 文字层 | PyMuPDF 逐页提取 | ✓ P8 含 `75. jugar`；全 8 页 `jugando` 0 命中 |
| 3 | web PDF 文字层 | PyMuPDF 逐页提取 | ✓ 与 print 逐页逐字节相同；P8 含 `75. jugar`；`jugando` 0 命中 |
| 4 | `.text.md` | 全文检索 | ✓ 第 1,891 行 `75. jugar — dejar de + 不定式`；全文 `jugando` 0 命中 |
| 5 | 登记表（registry） | 版内无独立 registry.json 文件（KIT §10：REG 由 run.py 全量重跑在进程内重建）；核查登记源 `content56.py` L90–91 | ✓ `e.ex("B1", …, "jugar", "dejar de + 不定式", "La gente no deja de ___ a GTA VI. (jugar)")`，键为 `jugar` |
| — | 题头桥接句（P5） | SVG 节点拼接 + 卡片目检 + `.text.md` | ✓ 在位，全文：`用動名詞（-ando / -iendo）補全句子，注意 dejar de 後接不定式。` |
| — | `jugando` 全版扫查 | 8 个 SVG + `.text.md` + 双 PDF 文字层 | ✓ 全部 0 命中 |
| — | 核心对照 | 核心 fix3 P8 | 核心印 `75. jugar — dejar de + infinitivo`（西班牙语注释），键 `jugar` 一致；本版注释按读者语写为 `不定式`，属预期重定向 |

另核：其余 6 页 SVG 哈希与 round1（改前）逐个相同（P1 `d0daf0f89011`、P2 `e769d3b4f290`、P3 `79e039fd498d`、P4 `0b7f3ab73361`、P6 `01a3e44cff45`、P7 `a597194a8b73`）；仅 P5（`1f6cceaff4ed`）、P8（`e7961bccb446`）变化，与 KIT §9 同步后记录一致。

---

## 二、机械门禁复跑结果（独立复跑，非轻信 KIT 输出）

| 门禁 | 复跑结果 | 证据 |
|---|---|---|
| 文件哈希与 KIT §9 核对 | 通过：print `19a04aeebad9ab3bbc5d901be3bb1b6deee8d7f0de56146d391c25d3de3de479`（3,951,264 B）、web `1c0dad0751f57c60719372a579a5615036fe519bb70cab94fbce92c2e2456a9f`（879,089 B）、text.md `c5cc32d4419bc5465ef1b8f6780ec65ace93655f82bdad001c1a4679f62db33a`（45,665 B，1,892 行）与 KIT §9 **逐个一致** | 本轮实测 |
| `tools/freeze.py diff`（vs 核心 fix3 已发 SVG） | 通过，rc=0：新增 CJK 1,015 字，新增拉丁串 6 条（见 §四逐条说明，均为节点重切分与 Q75 注释语种）；P1–P7 移除的拉丁串仅页眉 `LUCERNA SPANISH WEEKLY` 与重切分碎片；西班牙语正文冻结成立 | 日志 `scratch-es-zh-tw-proof2/freeze-diff.log`、`.json` |
| `tools/freeze.py baseline`（核心重建） | 通过：**8/8 SVGs byte-identical**；核心已发 SVG 在重建前后哈希不变（未动核心任何文件） | 日志 `scratch-es-zh-tw-proof2/freeze-baseline.log` |
| `tools/p8.py extract --total 150` | 通过：**150/150**，编号 1–150 连续无缺重 | 日志 `scratch-es-zh-tw-proof2/p8-extract.log`、`.json` |
| `tools/p8.py compare`（vs 核心 fix3 已发 P8） | **CLEAN**：missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]（翻译题答案按读者语重定向，见 §三末） | 日志 `scratch-es-zh-tw-proof2/p8-compare.log`、`.json` |
| `tools/occlusion_audit.py svg/` | 通过：自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** | 日志 `scratch-es-zh-tw-proof2/occlusion.log`、`.json` |
| print/web PDF 文字层 | 通过：PyMuPDF 逐页相同，合计各 **45,438 字节**；`pdftotext` 各 **46,706 字节**，逐字节相同（与 KIT §10 的 46,706 B 一致）；均为 8 页，1462.5 × 2025 pt；TO-FILL 各 22 处 | 本轮实测 |
| P8 答案最小字号 | 通过：实测 **10.125 pt**（P8 全页最小 span，841 个 span），≥ SOP §1.1 下限 9.75 pt；与核心同值 | 本轮实测（PyMuPDF） |
| TO-FILL 残留 | **22 处**，SVG / 文本导出 / print / web 四处一致；分布 P1 7、P4 3、P6 12 | `grep -o` 逐 SVG、逐 PDF 页计数 |
| 文本导出重导比对 | 通过：`extract_text2_fanout.py` 从当前 SVG 重导，与已发 `2026-w50-es-zh-tw.text.md` **逐字节一致**（SHA-256 `c5cc32d4…`） | 日志 `scratch-es-zh-tw-proof2/reexport.log`、`.text.md` |
| 栏头溢出扫查 | 通过：**0 flags**（right>1890 或 y>2690） | `scratch-es-sync-C/sweep-sync-C.log`（复跑输出） |
| 级别/题量分布（SVG 级别徽标实测） | 通过：A2 **47** / B1 **75** / B2 **28**（单题徽标 138 个 + 配对题组 25–28/52–55/141–144 各共用 1 个组徽标）；按版 P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38；与 KIT §1 逐项一致 | 本轮实测 |
| 范文词数 | 通过：范文全文 `len(split()) == 99`（在 80–100 词任务范围内，与「99 詞」标注一致） | 本轮实测 |

门禁日志存档：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-zh-tw-proof2/`（`verify1.py`、`verify1.txt`、`freeze-diff.log`、`.json`、`freeze-baseline.log`、`p8-extract.log`、`.json`、`p8-compare.log`、`.json`、`occlusion.log`、`.json`、`reexport.log`、`.text.md`、`keys.txt`、`print.txt`、`web.txt`）。

**注（`tools/gates.py`）**：该脚本硬编码 W47/nl（`CORE=2026-w47/core-nl`），不适用于 W50 es-zh-tw，未直接运行；本轮改用 W50 同步批的等价门禁组合（`run_gates_syncC.py` 所用的逐项工具）+ `freeze.py baseline` 逐项复跑，覆盖其全部检查项（occlusion、p8 extract/compare、freeze 重建、print/web 文字层、P8 字号）。

---

## 三、150 题逐题重推（题干→正文事实→印刷键，全部正确）

重推方法：题干以 SVG 节点顺序为准（`.text.md` 为栏位交错导出，题干与题号的对应须以 SVG 为准，见 §七 C2）；答案逐题用正文事实独立推导，再与 P8 印刷键（`p8.py extract`，`keys.txt`）逐项比对。**150/150 正确。** 分组小结如下（印刷键全文见 `keys.txt`；答案区简析与键一致，抽查无误）：

- **P1 Q1–10**：Q1 7（正式計票 4–7 日）、Q2 23（新國會 12 月 23 日成立）、Q3 16（宣布當選 8–16 日）、Q4 22（El Gordo 週二 22 日）、Q5 350、Q6 176、Q7 C（4–7 日）、Q8 B（宣布當選自 8 日起）、Q9 A（23 日）、Q10 B（週二 22 日）。均与 P1 正文逐字对应。
- **P2 Q11–28**：填空 Q11 7、Q12 8、Q13 3、Q14 31、Q15 diciembre、Q16 he votado、Q17 has viajado、Q18 hemos visto、Q19 ha encendido、Q20 han comprado；单选 Q21 B、Q22 A、Q23 C（四天）、Q24 B（11 月 21 日）；配对 Q25–28 c/a/b/d（puente=連假、festivo=假日、Inmaculada=聖母節、trasladar=調假）。九区名单数过：週一放假 9 區＋梅利利亞，週一上班 8 區＋休達，合计 19 个自治区/自治市，无遗漏、无重复。
- **P3 Q29–46**：判断 Q29 Verdadero、Q30 Falso（El Gordo 22 日非 13 日）、Q31 Verdadero、Q32 Falso（词典 10 月 30 日发布非 12 月 3 日）、Q33 Verdadero；填空 Q34 vela、Q35 belén、Q36 décimo、Q37 sillón、Q38 estreno；单选 Q39 B（Teatro Real）、Q40 B（99.990 條）、Q41 C（三分之二）、Q42 B（週五 4 日）；造句 Q43–45 与改写 Q46 逐字正确（Q46 间接问句不用问号）。
- **P4 Q47–64**：单选 Q47 A（11–14 日）、Q48 B（18:30）、Q49 C（21:00）、Q50 B（8–9 日）、Q51 A（1–3 日）；配对 Q52–55 b/d/a/c；比较级 Q56 más importante、Q57 muchísimos、Q58 peor、Q59 mejor；现在完成式改写 Q60–64 全为已完成事实（巴萨 12 分、皇马 5 胜、国王杯第二轮 12-01 已开始、11-23 抽签 Sestao–Villarreal、皇马 J5 第一），与 P4 正文（15 分第一、巴萨第四 12 分）一致。赛程表 10 场逐场核对（日期、时间、球场备注均与正文一致）。
- **P5 Q65–82**：单选 Q65 A（103,8M）、Q66 C（11 月 19 日）、Q67 B（Rosalía 唱 «Candy»）、Q68 C（Bad Bunny 与 RaiNao）、Q69 B（考试季）；填空 Q70 emisora、Q71 canción、Q72 plantilla、Q73 exámenes、Q74 puente；**Q75 jugar**（`dejar de` + 不定式，见 §一）；动名词 Q76 estudiando、Q77 cantando、Q78 viajando；判断 Q79 Verdadero、Q80 Falso（«Candy» 是 Rosalía 的）、Q81 Verdadero、Q82 Falso（洗車影片风潮非赛车游戏）。
- **P6 Q83–100**：单选 Q83 B（176）、Q84 A（350）、Q85 C（须谈判结盟）、Q86 B（4 天）、Q87 C（24 天）、Q88 B（只登官方数据并注明来源）、Q89 B（週日 29 日 20:00）、Q90 A（各省分别分配）、Q91 C（3%）、Q92 B（临时的）、Q93 B（68,2%）、Q94 A（比 2023 年高约 15 个百分点）、Q95 C（稳定、多雾）、Q96 B（8–16 日）；填空 Q97 escrutinio、Q98 escaños、Q99 mayoría、Q100 pacto。P6 图表「1 天 / 4 天 / 24 天」「176 / 174」与正文一致。
- **P7 Q101–112**：Q101 He votado、Q102 has viajado、Q103 hemos visto、Q104 B（visto）、Q105 belén、Q106 villancico、Q107 alumbrado、Q108 B（市场摊位）、Q109 human、Q110 mogging、Q111 arancel、Q112 B（12 月 1 日）。易错诊所四例改法均正确（he + 过去分词；puente 阳性；el 7 de diciembre；cuando + 虚拟式）。
- **P8 Q113–150**：Q113 A（brillan）、Q114 B（es）、Q115 A（empieza）、Q116 B（週二）、Q117 A（vuelve）、Q118 B（週日）、Q119 A（enciende）、Q120 A（salió）、Q121 A（23 日）、Q122 B（週二 8 日）、Q123 A（1–3 日）、Q124 C（18:30）、Q125 B（週二 22 日）、Q126 C（176）、Q127 B（68,2%）、Q128 C（99.990）、Q129 A（Lucía）、Q130 B（Diego 週一連假）、Q131 A（按日期读结果）、Q132 B（«Dos ciudades, un puente»）；造句 Q133–136 语序正确；翻译 Q137/138 繁体译句正确（见下）；Q139/140 西班牙语句子正确；配对 Q141–144 b/c/d/a；对话 Q145–149 全 A；Q150 写作题，范文 99 词，内容与本周事实一致（週一連假、週二 Inmaculada、週五第 16 輪、週日 13 日、正式計票 4–7 日、El Gordo 週二 22 日、20 欧元一张）。
- **Q137/138（keydiff 说明）**：`p8.py compare` keydiff=[137, 138]。已逐条核对：核心 137/138 的答案是简体中文译句，本版按读者语重定向为繁体中文译句（「週二是聖母始胎無玷瞻禮。」「週一我們在馬德里連假。」），译句本身正确；139/140 两版同为西班牙语句子，完全一致。keydiff 属预期重定向，不判失败。
- **跨行续行键**：Q62（`62. La segunda ronda de la Copa ha empezado el 1 de diciembre. —` + 续行 `empezar → ha empezado`）、Q60/63/64、Q139、Q97 等键在 P8 卡上跨行续行，`p8.py` 计为 150/150，卡片目检确认键完整。

---

## 四、西班牙语正文冻结核查（freeze，逐句级）

`freeze.py diff`（`--json` 全量移除/新增串逐条核对，vs 核心 fix3 已发 SVG）：

- **P1、P2、P4、P5、P6**：唯一移除的拉丁串是每页页眉 `LUCERNA SPANISH WEEKLY`（译为「西班牙語週報」，见 §六 O1）；新增拉丁串为 0。西班牙语正文、标题、表格、练习题干在 SVG 文本节点级**逐字节未动**。
- **P3**：另有移除 `belén `、`· el estreno `、新增 `estreno `、`· el`——均为同一行重排造成的节点切分变化。已核对：`belén`（P3 核心 7 次→本版 6 次，见 §七 C1，系讲解层译法所致，非脱词）、`estreno`（两版各 3 次）完整存在，词本身未动。
- **P7**：另有移除 `(Página N)` ×8（8 处金句页码引用，改为繁体 `（第N頁）`）、`hielo `、`· alumbrado `、`· mogging/maxxing `、`· pista de`，新增 `alumbrado `、`mogging/maxxing `、`· pista de hielo`——同为节点切分变化。已核对：`pista de hielo`、`alumbrado`、`mogging/maxxing` 在本版完整存在。
- **P8**：移除的拉丁串含 `75. jugar — dejar de + infinitivo`、8 个 `— PÁGINA N —` 分隔符与 `belén `（1 次，见 §七 C1）；新增含 `75. jugar — dejar de + `（+ 另节点 `不定式`）、8 个 `— 第N版 —` 分隔符；其余增减均为中文讲解层简→繁重写。句子本身与核心 fix3 baseline 逐条相同（`p8.py compare` CLEAN，见 §二）。

结论：西班牙语正文冻结成立；扩散层只动了中文讲解层、页眉、P8 答案分隔符与 Q75 注释语种。

---

## 五、8 版卡片目检（逐张看过，非只看数字）

| 版 | 目检结果 |
|---|---|
| P1 | 顶栏、头条、五大看点、结果框（7 处 TO-FILL）、本周词、BREVES、闪电问答 Q7–10 均完整，无溢出、重叠、压页脚；「講解｜…」两行完整；投票箱插图与图注完整 |
| P2 | 各地放假一览、¿SABÍAS QUE…?、HABLAR DEL PUENTE、譯註、¿Y TÚ?、日期表、练习 A–D（Q11–28）均完整；「22,2 metros」在图上；中部留白带见 §六 O4；右括号独行见 §六 O3 |
| P3 | Teatro Real 1853 照片与图注、EL GORDO 三数据框、EL GORDO 剧院框（328.000 netos）、¿Y TÚ?（「你在家擺馬槽嗎？」）、练习 A–D（Q29–46）均完整 |
| P4 | 十场赛程表完整（10 场＋时间＋球场备注）、赛果 TO-FILL 注完整、练习 A–D（Q47–64）均完整；Q60–64 题干为已完成事实 |
| P5 | 标题与正文「tres semanas después」、TIKTOK 数字框、PUENTE O EXÁMENES、¿Y TÚ?、练习 A–D（Q65–82）均完整；桥接句「用動名詞（-ando / -iendo）補全句子，注意 dejar de 後接不定式。」在图上；Q75 题干在图上；中部留白带最明显，见 §六 O4 |
| P6 | 结果表（12 处 TO-FILL）、350 席图（176/174）、1/4/24 天图、时间线、LEER UN RESULTADO、练习 A–D（Q83–100）均完整；「el escrutinio en cada mesa」在图上 |
| P7 | 三级语言点、易错诊所、本周单字、读者园地（含编辑部说明与 VOL.8 承诺）、8 条金句＋繁体译注＋页码引用、下期预告、祈祷书图片与图注均完整；金句 8/8（正文 1 次＋P7 1 次，逐字相同） |
| P8 | A–H 测评区、范文（99 词）＋天鹅钢笔图、答案区 150 题＋「— 第N版 —」分隔符均完整；答案 62/63/64/75/137/138/150 在图上逐行核对无误；无溢出、压页脚 |

另核：**日期/星期**（`date`，Europe/Madrid）：12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-13 周日、12-22 周二、12-23 周三、11-29 周日、11-19 周四、12-01 周二、12-14 周一、12-31 周四、11-14 周六、12-10 周四——与正文、练习、时间线全部一致。**算术**：35,958,711＋2,769,645＝38,728,356；11-29→12-23 共 24 天；350−176＝174；400,000 欧元扣税后 328,000 净额（20% 仅对超 40,000 部分计征：400,000−72,000）；2,870M 奖金＝发行额 4,100M 的 70%（100,000 号 × 205 期 × 200 欧元）。**跨版引用**：P1→P2/P3/P4/P6、P2→P7（读者园地）、P1 BREVES→P3/P4 均指向正确版面；P7 金句 8 条页码引用（第1頁×2、第2頁×2、第3頁、第4頁、第5頁、第6頁）与正文位置逐条一致。**繁体中文讲解层**：通读无误，用词为台港惯用写法（連假、調假、梅利利亞、聖母始胎無玷瞻禮、馬槽、彩券、罪惡城市、年度代表字、即學即練、頭條、正式計票週、結果待填）。**简体探针**：80 个简体专用字扫描文本导出＋全部 8 个 SVG，**零命中**。**ABSTRACT.txt**：一行，繁体中文读者版摘要，无 ASCII 双引号，内容与本期一致。

---

## 六、观察（非阻塞，不计入问题）

- **O1（页眉，协调员已裁定接受现状，不列为问题）**：本版把每页页眉 `LUCERNA SPANISH WEEKLY` 译为「西班牙語週報」（8 页全部），而姊妹版 zh-cn 保留了英文页眉。协调员已裁定接受现状，不为此重渲染；本轮不列为问题。
- **O2（KIT 措辞不精确，仍存在）**：KIT §2 称 P8「題型名為繁體中文」，实际 P8 的 A–H 分区标题（COMPLETA LA CRÓNICA、PREGUNTAS GENERALES 等）仍为西班牙语，与核心、zh-cn 一致；为繁体中文的是各题题型标注（填空/造句/翻譯/寫作等）、说明文字、答案简析与分隔符。P1–P7 同为「西语分区标题＋中文说明」的设计，非内容问题，只需 KIT 措辞日后写准。
- **O3（排版小瑕，仍存在）**：P2「各地放假一覽」框内「（週一上班：其餘地區）」换行后右括号单独成行（卡片目检确认）。纯外观，不阻塞。
- **O4（留白带，继承核心）**：P2/P3/P5/P6/P7 中部留白带仍在（P5 最明显）。核心 round2 已定性为非阻塞版式观察、按原定处理未改；本版同 pattern，不阻塞。

---

## 七、对 round1 表述的订正（非版面缺陷，本轮复核发现）

- **C1（`belén` 计数）**：round1 称「`belén`、`estreno` 出现次数与上下文在核心与本版完全相同」，严格计数不成立：P3 `belén` 核心 7 次→本版 6 次，P8 5 次→4 次（PDF 文字层计数亦同）。原因已逐节点核实，**不是脱词**：两处都是讲解层把嵌入中文句中的西班牙语词 `belén` 译成了释义 `馬槽`——P3 ¿Y TÚ? 句「你在家擺馬槽嗎？」（核心为「你在家摆 belén 吗？」）、P8 Q33 答案简析「12 月 8 日是傳統擺馬槽的日子」（核心为「12月8日是传统摆 belén 的日子」）。属正当的读者语重写，句义完整，卡片目检确认在位。本项不构成问题，仅订正 round1 的计数表述。
- **C2（题干与题号的对应）**：`.text.md` 为栏位交错导出，题干与题号按栏混排，直接按导出顺序配对会错配（如 P6 §B/§C 的 Q93/Q94）。本轮全部题干均以 SVG 节点顺序重新配对，并以 P8 答案简析逐题交叉验证；§三的 150 题结论以 SVG 顺序为准，不受导出交错影响。

---

## 八、备注

- **未做**：未改任何版文件、未重渲染、未跑 insert.py、未 commit、未 push、未发 Discord、未取渲染锁、未动核心文件、未手改 index.json、未预写 TO-FILL；`production/volumes.json` 未动；只在 `production/2026-w50/` 与 `hidden_files/w50/scratch-es-zh-tw-proof2/` 内工作，未碰其它周。
- **磁盘**：本轮未遇配额报错；全部写盘正常。

---

**定稿建议**：本轮 0 个内容问题，建议本版（填数前）定稿。填数轮按核心 KIT §6 流程填入 P1 结果框（胜者须与 P6 正文一致：PP / Feijóo）、P6 结果表、P4 赛果后，重渲染并再做完整一轮独立校对，确认 TO-FILL 残留为 0。
