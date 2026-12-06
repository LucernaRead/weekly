# 校对报告 — La Lucerna · VOL.7 · 西班牙语 × 葡萄牙语读者版（2026-W50）· 第 3 轮独立校对

- **刊期**：2026-12-07（周一）至 2026-12-13（周日），VOL.7
- **校对对象**：`production/2026-w50/2026-w50-es-pt/` — C-1 同步后产物：print PDF `La-Lucerna-VOL7-es-pt.pdf`（2,095,752 B，SHA-256 `3c71263b9f8ec4d77f53ff9c8ccd3ed7ac67515b26e4e994db06bcb6767a0b02`）、web PDF `La-Lucerna-VOL7-es-pt-web.pdf`（400,890 B，SHA-256 `87ba35af0600e69b857d704d4d2a45e8be7728cd6b332a96d86a21986fab0eb7`）、8 页 SVG `svg/`、8 张渲染卡 `cards/*.png`、文本导出 `2026-w50-es-pt.text.md`（47,427 B，1,924 行，SHA-256 `b794c6a29a39a4d56c2eeb4051713e27bfab86607000116892be38bccba1c831`）、`ABSTRACT.txt`、`registry.json`
- **校对员**：独立校对员（第 3 轮，与构建者、核心校对员、第 1/2 轮校对员、C-1 同步组无关），本轮只认渲染成品；第 2 轮结论与同步组输出均未轻信，逐项重做
- **校对日期**：2026-12-01（UTC）
- **依据**：SOP 全文（本地版，尤其 §8 校对闭环、附则一几何审计、附则二工具化、§1.1 视觉规范、§5 题量）；核心 `production/2026-w50/core-es/`（fix1 后本）；趋势池 `hidden_files/w50/trends/es.md`；第 2 轮报告 `proofread-round2.md` 与 C-1 同步日志 `scratch-es-c1-sync-B/SYNC-LOG.md` 仅作问题清单参考，全部结论自行核验
- **结论：未定稿 + 3 个问题。** 本轮发现 3 项版式问题（§一，均为 `tools/boxtitle_check.py` 常设门禁报 DEFECT，裁图目检确认为真缺陷，非测量伪报）；其余全部核验通过：C-1 两处落地正确、Q75 正确、150 题逐题重推全部正确、西班牙语正文冻结、讲解层为原生葡萄牙语、其余机械门禁全绿、8 版目检除 §一三处外无缺陷。22 处 TO-FILL 为待填数占位（填数轮处理），不阻塞本轮结论之外的定稿。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-pt-proof3/`（门禁日志、文字层提取、裁图均存于此）
- **工作方式说明**：本轮全程只读核验，未改任何版文件；未直接 import 任何 `content*.py`（范文词数改由 print PDF 文字层实测，见 §八）；未取渲染锁、未 commit、未 push、未跑 insert.py / lint --write、未手改 index.json、未发 Discord。

---

## 一、问题清单（3 项，均为版式问题，阻塞定稿）

三项均为葡语讲解层框题译文（gloss）超出其米色底框（`#f0eee5`）右缘：`tools/boxtitle_check.py`（W47 常设门禁，见 SOP 附则二与工具头注）报 3 DEFECT、1 OBSERVE，退出码 1。本轮对每项做了两重独立核验：（1）不经该工具、直接读 SVG 核对底框 rect 与文本节点坐标，并用 PIL 同款字体实测墨迹宽度；（2）裁图目检（`scratch-es-pt-proof3/crop-*.png`）。三项测量均属实：译文墨迹确实越过底框右缘落到白纸上，无遮挡、无裁切、无与他元素重叠，但属相对核心的新增溢出（核心同位置标题均在框内，余量 −18/−22px），按该工具的 STRADDLE 裁决规则（溢出 = 裁切 / 重叠 / 相对核心回归，三者居一即 DEFECT）判定为缺陷。**三项均非 C-1 同步引入**（C-1 只改 P1 LA COPA 简讯行与 P4 国王杯段落，见 §二；三处框题自 fanout-B 起即如此），**第 1/2 轮均未跑过 `boxtitle_check.py`**（两轮报告、KIT、同步门禁日志中均无此工具记录，仅 occlusion 自检提及 BOXTITLE 类名），故第 2 轮「0 问题」结论未覆盖本门禁。

| 编号 | 位置 | 溢出量 | 核心对照 | 证据 |
|---|---|---|---|---|
| F1 | P1「LA SEMANA EN CIFRAS」框，葡语译文 `Números` | **+9.5px**（约 7.1pt，约 2.5mm） | 核心同框标题余量 −18.0px（在框内） | 底框 `x=538.5 w=422.5` 右缘 961.0；`Números` 墨迹至 970.5；裁图 `crop-p1-numeros.png`：`Números` 末字母骑在框缘上 |
| F2 | P7「ERRORES TÍPICOS」框，葡语译文 `Erros comuns` | **+2.7px**（约 2.0pt，约 0.7mm） | 核心同框标题余量 −22.0px（在框内） | 底框 `x=1439.5 w=422.5` 右缘 1862.0；`Erros comuns` 墨迹至 1864.7；裁图 `crop-p7-erros.png`：末字母贴框缘外 |
| F3 | P7「LA PALABRA」框，葡语译文 `A palavra da semana` | **+11.5px**（约 8.6pt，约 3.0mm） | 核心同框标题余量 −22.0px（在框内） | 底框 `x=1439.5 w=422.5` 右缘 1862.0；`A palavra da semana` 墨迹至 1873.5；裁图 `crop-p7-palavra.png`：末字母明显出框 |

- **成因（同一类）**：fanout 把葡语译文追加在西班牙语框题同一行（`LA SEMANA EN CIFRAS　Números`、`ERRORES TÍPICOS　Erros comuns`、`LA PALABRA　A palavra da semana`）；底框宽度按西班牙语标题设计，追加译文后总宽超框。P5 同类框题（`TIKTOK EN CIFRAS　Números`）因西班牙语标题较短未溢出，工具未报。
- **修复方向（供构建者定）**：三处译文缩短、改行或去译文，使墨迹回到框内；改后按 SOP §8.4 整期重渲染并从头再做一轮全量校对。本轮不指定具体措辞。
- **不计入问题数的相关项**：P2「EL PUENTE, COMUNIDAD A COMUNIDAD」框题，工具报 OBSERVE（西班牙语标题本身溢出 +102.5px，**核心同值，属继承**，非回归）；葡语译文 `Quem folga onde` 自 x=1086.9 起续写至 1275.8（工具盲区：起笔在框外故未纳入扫描，本轮手工实测），同一行落点为空白处，最近他元素为 x=1461.5 的「¿SABÍAS QUE…?」，相距约 186px，无重叠、无裁切。按工具裁决为 OBSERVE，本轮同定：观察，不计入问题数（见 §十）。

---

## 二、C-1 同步两处核验（重点，全部通过）

核心 fix1（国王杯 1/16 决赛漏 12 月 15 日，四源一致为 15–17 日窗口）同步到本版的两处改动逐层核验：

| 处 | 源码 | SVG | print 文字层 | web 文字层 | `.text.md` |
|---|---|---|---|---|---|
| P1 LA COPA 简讯 | `content12.py:145` 新文（grep 核实，旧文 0 命中） | `Los dieciseisavos, del 15 al` + 次行 `17.`（与核心 fix1 同样换行） | 第 210 行 `diciembre. Los dieciseisavos, del 15 al`（续行 `17.`） | 同 print | `Los dieciseisavos, del 15 al` + 次行 `17.` |
| P4 国王杯段落 | `content34.py:126` 新文（grep 核实，旧文 0 命中） | `dieciseisavos son del 15 al 17 de` | 第 893 行 `dieciseisavos son del 15 al 17 de` | 同 print | 第 703 行 `dieciseisavos son del 15 al 17 de` |

- **旧短语 `el 16 y el 17` 全版 0 命中**：8 个 SVG（0）、print 文字层（0）、web 文字层（0）、`.text.md`（0）、`content12.py` / `content34.py`（0）。
- **新短语**：print/web 文字层 `del 15 al` 各 2 命中；SVG 中 `del 15 al 17` 连续命中 1 处（P4；P1 因换行拆为两行，符合核心 fix1 本身的排版）。
- **仅 P1/P4 SVG 变化**：当前 8 个 SVG 哈希前缀与 KIT §9 逐个一致（P1 `39d510237d81`、P2 `488f2650d1b4`、P3 `a222b749ea5e`、P4 `3d577a2b6207`、P5 `57d9bd4eeeba`、P6 `f2ec04ffc741`、P7 `f530f3e9a43b`、P8 `6ba0a4a98a9b`）；与第 2 轮记录的同步前哈希比对，P2/P3/P5/P6/P7/P8 逐字节一致，仅 P1（`d1a23ba5…`→`39d51023…`）、P4（`2f3fff1c…`→`3d577a2b…`）变化，与 SYNC-LOG 一致。
- **文字层字节变化与改动相符**：print/web plain 均为 48,483 字节（第 2 轮为 48,485 字节，−2 字节恰为两处改动字符数之差）；layout 均为 110,182 字节（第 2 轮 110,183 字节，−1 字节）。
- **P1/P4 卡片目检**：P1 LA COPA 框印 `Los dieciseisavos, del 15 al 17. (Página 4)` 清晰在位；P4 正文印 `Los dieciseisavos son del 15 al 17 de diciembre, ya con los cuatro equipos de la Supercopa: Real Madrid, Barcelona, Atlético y Real Sociedad.` 清晰在位。

---

## 三、Q75 核验（第 1 轮问题 F1 的修复状态，本轮重验，全部通过）

- **答案键 `jugar` 四处 intentional，全部正确**（`dejar de` 后接不定式；正文 `El juego no se apaga porque la gente no deja de jugar con él.` 与键一致）：
  1. P5 正文：`«sobrevivir para jugar a GTA VI»`（`para` + 不定式）；
  2. P5 正文：`la gente no deja de jugar con él`；
  3. P5 Q75 题干：`La gente no deja de ___ a GTA VI. (jugar)`；
  4. P8 答案键：`75. jugar — deixar de + infinitivo`（print 文字层第 2190 行；P8 卡片目检在位）。
- **`jugando` 全版 0 命中**：8 个 SVG（0）、print 文字层（0）、web 文字层（0）、`.text.md`（0）、`registry.json`（0）。
- **桥接注意句在位**：P5 C 节题头 `Complete com o gerúndio (-ando / -iendo). Atenção: depois de deixar de usa-se o infinitivo.`（SVG 与 P5 卡片目检均清晰在位）。
- **注册表**：`{n: 75, page: 5, level: B1, type: Completar frases, key: "jugar", note: "deixar de + infinitivo"}`。

---

## 四、机械门禁复跑结果（独立复跑，非轻信构建者／同步组输出）

| 门禁 | 复跑结果 | 证据 |
|---|---|---|
| `tools/freeze.py diff`（对照已发核心 `core-es/svg`，fix1 后） | exit 0；新增 CJK 字符 7，全部为全角空格 U+3000；新增 Latin 字符串 446（葡萄牙语讲解层，预期内）；无 C-1 相关串差分 | `freeze-proof3.json`、`gates-proof3.log` §1 |
| `tools/p8.py extract --total 150` | 通过：**150/150**，编号 1–150 连续无缺重 | `p8extract-proof3.json` |
| `tools/p8.py compare`（对照已发核心 P8，fix1 后） | **CLEAN**：missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138] | `p8compare-proof3.json` |
| keydiff 说明 | 非失败：137/138 为翻译题，键本身即译文句子，葡语版写葡萄牙语句子（137 `Terça-feira é a festa da Imaculada.`、138 `Na segunda-feira fazemos ponte em Madrid.`），属工具说明中「key diffs are informational」情形 | §五 |
| `tools/occlusion_audit.py svg/` | 通过：自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** | `occlusion-proof3.json` |
| `tools/boxtitle_check.py`（W47 常设门禁） | **3 DEFECT、1 OBSERVE，退出码 1**：F1 P1 `Números` +9.5px、F2 P7 `Erros comuns` +2.7px、F3 P7 `A palavra da semana` +11.5px（均为相对核心的回归）；P2 `EL PUENTE, COMUNIDAD A COMUNIDAD` +102.5px 为 OBSERVE（核心同值，继承） | `boxtitle-proof3/2026-w50-es-pt.json`、§一 |
| `sweep_text_overflow.py`（栏头出框扫查，C-1 同步版脚本） | 通过：**0 flags**（right>1890 或 y>2690） | `gates-proof3.log` §6 |
| print/web PDF 文字层 | 通过：`pdftotext` plain 均为 **48,483 字节**，逐字节一致（`cmp` IDENTICAL）；`-layout` 均为 110,182 字节，逐字节一致 | `print-plain.txt`、`web-plain.txt`、`print-layout.txt`、`web-layout.txt` |
| PDF 页数 / 版面 | 通过：print 与 web 均为 8 页，1462.5 × 2025 pt | `p8fontsize-proof3.log` |
| P8 答案最小字号 | 通过：实测 **10.125 pt**（P8 全部 389 个 span 的最小值；仅 10.125 与 10.5 两档低于 11.25 pt），高于 SOP §1.1 下限 9.75 pt；print 与 web 实测值相同 | `p8fontsize-proof3.log` |
| 文件哈希与 KIT §9 核对 | 通过：print `3c71263b…`、web `87ba35af…`、`.text.md` `b794c6a2…`、`ABSTRACT.txt` `b1f884d5…` 与 KIT §9 所列 C-1 同步后实测值**逐个一致**；尺寸 print 2,095,752 B、web 400,890 B、`.text.md` 47,427 B 一致 | §二、本轮实测 |
| SVG 哈希与 KIT §9 核对 | 通过：P1–P8 全部 8 个 SVG 哈希前缀与 KIT §9 一致（见 §二） | 本轮实测 |
| TO-FILL 残留 | **22 处**，SVG／PDF 文字层／文本导出三处计数一致；分布 P1 7、P4 3、P6 12（与 KIT §6 一致） | 本轮实测 |
| 注册表 vs 印刷键 | 1–149 全部一致；唯一差异为 Q150（开放写作题：注册表键为 `(Questão aberta; modelo abaixo)`，印刷键为 `✓`），属预期表示差异，非错误 | §八 |
| `.text.md` 重导核验 | 通过：修正版 `extract_text2_syncB.py` 从当前 SVG 独立重导，与已交 `.text.md` **逐字节一致**（47,427 B，1,924 行）；标题行 `# 2026-w50-es-pt` 正确 | `reexport-proof3.text.md`、`reexport-proof3.log` |
| `tools/gates.py` | **不适用**：该脚本硬编码 W47 nl，无法用于 W50 es-pt；其各分项门禁已全部如上逐项独立重跑 | 第 2 轮报告 §二同结论 |
| §1.1 抽查 | 通过：新闻纸 `#fbfaf6` 8/8 SVG 在场；P1 栏头 `La Lucerna` 刊头与页脚家具在位；页脚全角空格分隔符在位 | 本轮实测 |

门禁日志存档：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-pt-proof3/`（`gates-proof3.log`、`freeze-proof3.json`、`freeze-delcheck-proof3.log`、`p8extract-proof3.json`、`p8compare-proof3.json`、`occlusion-proof3.json`、`boxtitle-proof3/2026-w50-es-pt.json`、`p8fontsize-proof3.log`、`print-plain.txt`、`web-plain.txt`、`print-layout.txt`、`web-layout.txt`、`reexport-proof3.text.md`、`reexport-proof3.log`、`final-checks-proof3.log`、裁图 `crop-*.png`）。

---

## 五、全部 150 题答案逐题复核

150 题逐题对题面、原文、图表重推，**除 §一 3 项版式问题外，答案全部正确（含已修复的 Q75）**。题干取 print PDF 文字层，键取注册表＋P8 印刷键双重核对；与第 2 轮逐题结论逐项比对一致（本轮为独立重推，非抄录第 2 轮）：

- **P1 Q1–10**：Q1 `7`（escrutinio 4–7 日）✓；Q2 `23`（新议会 12-23 成立）✓；Q3 `16`（proclamación 8–16 日）✓；Q4 `22`（El Gordo 周二 22 日）✓；Q5 `350` ✓；Q6 `176` ✓；Q7 C（escrutinio 4–7 日）✓；Q8 B（proclamación 自 8 日起）✓；Q9 A（新议会 23 日）✓；Q10 B（El Gordo 周二 22 日）✓。
- **P2 Q11–28**：Q11 `7`（马德里周一 7 日休假）✓；Q12 `8` ✓；Q13 `3`（Navarra 周四 3 日）✓；Q14 `31`（市场至 31 日）✓；Q15 `diciembre`（月份小写）✓；Q16–20 现在完成时 `he votado / has viajado / hemos visto / ha encendido / han comprado` 全部正确 ✓；Q21 B（周一 7 日九区＋梅利利亚休假）✓；Q22 A（Inmaculada 全国休假）✓；Q23 C（桥假四天 5–8 日）✓；Q24 B（马德里灯光 11-21 点亮）✓；配对 Q25–28（puente→c、festivo→a、Inmaculada→b、trasladar→d）与选项定义一致 ✓。
- **P3 Q29–46**：Q29 Verdadero（第三支蜡烛周日 13 日）✓；Q30 Falso（El Gordo 22 日非 13 日）✓；Q31 Verdadero（RAE 周四 3 日投票）✓；Q32 Falso（词典 10-30 发布非 12-03）✓；Q33 Verdadero（12-08 摆 belén）✓；Q34–38 `vela / belén / décimo / sillón / estreno` ✓；Q39 B（Teatro Real）✓；Q40 B（99,990 词条；209,000 为义项数，系干扰项）✓；Q41 C（三分之二）✓；Q42 B（«Trinidad» 周五 4 日）✓；Q43–45 造句 `La tercera vela se enciende el domingo 13. / El Gordo se sortea el martes 22. / La RAE vota a su director el jueves 3.` ✓；Q46 `Todos preguntan cuándo se enciende la vela.`（间接疑问句无问号，`cuándo` 保留重音）✓。
- **P4 Q47–64**：Q47 A（J16 为 11–14 日）✓；Q48 B（巴萨客战马拉加周六 18:30）✓；Q49 C（皇马–奥萨苏纳周日 21:00）✓；Q50 B（欧冠 J6 为 8–9 日）✓；Q51 A（国王杯第二轮 1–3 日）✓；配对 Q52–55（jornada→b、fase liga→d、eliminatoria→a、pleno→c）✓；比较级 Q56 `más importante`、Q57 `muchísimos`、Q58 `peor`、Q59 `mejor` ✓；现在完成时 Q60–64（`ha sumado / ha ganado / ha empezado / ha enfrentado / ha terminado`，含 Q63「El sorteo ha enfrentado al Sestao con el Villarreal」）✓。
- **P5 Q65–82**：Q65 A（#gta6 103,8M；96,6 为 #huelga、85,3 为 #mercadona）✓；Q66 C（GTA VI 11-19 发售）✓；Q67 B（Rosalía 唱 «Candy»）✓；Q68 C（Bad Bunny 与 RaiNao 主持 Cocoteo FM）✓；Q69 B（十二月为考试月）✓；Q70–74 `emisora / canción / plantilla / exámenes / puente` ✓；**Q75 `jugar`**（见 §三）✓；Q76–78 动名词 `estudiando / cantando / viajando`（均为 `estar + 动名词`）✓；Q79 Verdadero（#gta6 西班牙第一）✓；Q80 Falso（«Candy» 为 Rosalía，Judeline 唱 «Besito»）✓；Q81 Verdadero ✓；Q82 Falso（«GTA 6 Car Wash» 为洗车视频风潮，非赛车游戏）✓。
- **P6 Q83–100**：Q83 B（176）✓；Q84 A（350）✓；Q85 C（须 pactar）✓；Q86 B（escrutinio 4 天）✓；Q87 C（11-29→12-23 共 24 天，实算 24）✓；Q88 B（只发官方数据＋来源）✓；Q89 B（计票周日 29 日 20:00 开始）✓；Q90 A（各省分别分配）✓；Q91 C（3% 门槛）✓；Q92 B（29 日夜结果为 provisional）✓；Q93 B（18:00 投票率 68,2%）✓；Q94 A（比 2023 年同一时刻高约 15 个百分点）✓；Q95 C（天气稳定＋晨雾）✓；Q96 B（proclamación 8–16 日）✓；Q97–100 `escrutinio / escaños / mayoría / pacto` ✓。
- **P7 Q101–112**：Q101–103 `He votado / has viajado / hemos visto` ✓；Q104 B（ver 的分词为 visto）✓；Q105–107 `belén / villancico / alumbrado` ✓；Q108 B（caseta 为市场摊位）✓；Q109 `human`（Cambridge）✓；Q110 `mogging`（Collins，11-03）✓；Q111 `arancel`（FundéuRAE 2025）✓；Q112 B（Oxford 12-01 公布；25-10 为 Dictionary.com、12-17 为 FundéuRAE 2025，系干扰项）✓。
- **P8 Q113–150**：Q113 A（brillan）✓；Q114 B（es）✓；Q115 A（empieza）✓；Q116 B（martes）✓；Q117 A（vuelve）✓；Q118 B（domingo，12-06 周日）✓；Q119 A（enciende）✓；Q120 A（salió）✓；Q121 A（23 日）✓；Q122 B（周二 8 日）✓；Q123 A（1–3 日）✓；Q124 C（18:30）✓；Q125 B（周二 22 日）✓；Q126 C（176）✓；Q127 B（68,2%）✓；Q128 C（99,990）✓；阅读 Q129–132 与 P8 短文一致（Lucía 周日上午在 Sevilla 投票、Diego 周一 7 日连休、两人都按日期读结果、最佳标题 B「Dos ciudades, un puente」）✓；Q133–136 造句（`El domingo votamos en España. / El lunes hacemos puente en Madrid. / El viernes empieza la jornada 16. / ¿A qué hora empieza el escrutinio?`）✓；翻译 Q137–140 葡西对照准确（137 `Terça-feira é a festa da Imaculada.` ← `El martes es la Inmaculada.`；138 `Na segunda-feira fazemos ponte em Madrid.` ← `El lunes hacemos puente en Madrid.`；139 `El escrutinio general es del 4 al 7 de diciembre.` ← `A contagem oficial é de 4 a 7 de dezembro.`；140 `Cada escaño tiene que contar.` ← `Cada lugar tem de contar.`）✓；配对 Q141–144（escrutinio→b、escaño→c、mayoría→d、pacto→a）✓；对话 Q145–149（décimo / cuesta·20 欧元 / sorteo 22 日 / mercado / cierra）✓；Q150 开放写作题标注 ✓。
- P8 综合评估复测（Q93/Q127、Q48/Q124、Q40/Q128、Q51/Q123 等）为 P8 对前版内容的复测，题干相同、选项顺序有别，属综合评估的既定做法，非编号或内容错误，不列为问题。
- 易错点复算：选民总数 35,958,711＋2,769,645＝38,728,356 ✓；El Gordo 净奖 400,000－20%×(400,000－40,000)＝328,000 ✓；欧冠皇马 J5 全胜 15 分第一、巴萨 12 分第四 ✓；D'Hondt 3% 门槛、350/176 ✓；176＋174＝350 ✓。

### 编号、级别、按版题量

- 编号 1–150 连续无缺重（p8 extract 150/150；P8 印刷键 150/150；注册表 1–150 连续）。
- 按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38，合计 150 ✓（与 KIT 一致）。
- 按级别（注册表＋P8 印刷徽章核对）：**A2 47 / B1 75 / B2 28**，与 KIT 一致。

---

## 六、日期与星期、事实核验

### 日期与星期（全部用 `date`，Europe/Madrid 核验）

11-19 周四、11-21 周六、11-27 周五、11-29 周日、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-16 周三、12-17 周四、12-22 周二、12-23 周三；文中全部星期表述与之相符（含：GTA VI 发售 11-19 周四、马德里灯光 11-21 周六、RAE 投票 12-03 周四、新程序 12-10 周四、32 强 12-16–17 周三–周四、El Gordo 12-22 周二、新议会 12-23 周三、Navarra 节日 12-03 周四、DLE 发布 10-30 周五、Collins 11-03 周二、市场开市 11-27 周五）。

### 事实抽查（对照趋势池 T-01…T-16 与 R-01…R-09）

- 桥假九自治区＋梅利利亚名单与 T-02 一致；马德里灯光 11-21 点亮、1,400 万＋LED、250＋处、Sol 树约 37 米、Cibeles 22.2 米、Plaza Mayor 市场 11-27–12-31、104 摊（T-04）；Belén 500＋人物、约 130 m²（T-04）。
- El Gordo 2,870M（比 2025 年多 98M）、205 系列、100,000＋1,807 新球（T-06）；LaLiga J16 全部赛程（T-07；与 EFE 通稿版一致，ant-co.in 的异版已按 R-08 排除）；欧冠 J6 五场（T-08：Villarreal–Sabah、Barcelona–Manchester City、Betis–Como、Arsenal–Real Madrid、PSV–Atlético，皇马 J5 全胜 15 分第一、巴萨第四 12 分）。
- 国王杯：第二轮 1–3 日 28 场单场淘汰（T-09，RFEF 23 Nov 通稿）；**1/16 决赛 15–17 日窗口为 C-1 修复内容，四源核实（RFEF、Eurosport、mundobetis、futbolhorarios），已裁决**；四支 Supercopa 球队（Real Madrid、Barcelona、Atlético、Real Sociedad）与趋势池 T-09 一致；抽签日未写（R-09 未核实，处理符合「核实不了就不用」）。
- RAE 12-03 投票、三分之二、DLE 10-30、99,990 词条、约 209,000 义项（T-11）；年度词 human/mogging/maxxing 与 Oxford 12-01、FundéuRAE 2025 年 arancel 12-17（T-12）；圣诞消费 482.90 欧元、31% 用 AI（T-14）；GTA VI 11-19 发售、#gta6 103.8M、#huelga 96.6M、#mercadona 85.3M、Cocoteo FM 与三位西班牙歌手（T-10）；29-N 18:00 投票率 68.2%、Sánchez 致电 Feijóo 祝贺（T-15）；新议会 12-23 周三 10:00 成立（T-01）。
- **正文零席位数字（大选红线）**：PDF 文字层检索 132/133/134 仅出现为题号 132–134 本身（题干＋答案键各 1 次）；184/186/187 均 0 命中。趋势池 R-01 所列流传数字（PP 132/133/134 等）无一进入正文。
- **三项待核实均未写入正文**：国王杯 1/16 抽签日未写；Doomsday 上映日未写（P3 电影段无此片）；FundéuRAE 年度词公布日期未写（P7 只写「12 月选」，2026 年「aún no se conoce」）。
- **P6 正文 Sánchez 致电 Feijóo 与结果框 TO-FILL 的一致性要求**：KIT §6 已写明，填数轮填入 P1 结果框与 P6 结果表时胜者须与正文一致（PP／Feijóo 为胜者）；若官方结果与正文胜者表述冲突，须先改正文、再填数框，不得只改一边。本轮核实：P6 正文仍为「el presidente Sánchez llamó a Feijóo para felicitarle por la victoria」，结果框仍为 TO-FILL，无矛盾可犯。

---

## 七、西班牙语正文冻结（核心层一字未动）

- freeze 差分对照 fix1 后核心 exit 0（见 §四）；新增 CJK 7（全角空格 U+3000）、新增 Latin 446（葡萄牙语讲解层）。
- **长删除串逐条核查**：freeze 128 条 ≥15 字符删除串，68 条在 print 文字层（空白归一后）逐字存活；其余 60 条逐条定性，**无西班牙语句丢失**：
  - 中文核心家具／说明串（约 17 条，如 `五大看点，不编数字：结果在本期补填。`、`版　题目可跨级混排，按题号找答案`）：属核心中文讲解层，本版改为葡萄牙语，预期删除；
  - `LUCERNA SPANISH WEEKLY` ×8：核心英文刊头家具，本版改为葡语刊头，预期删除；
  - `Para entender la semana`：核心西语家具，本版为 `Para entender a semana`，预期改写；
  - `pretérito perfecto:`：P4 练习说明改写为葡语 `pretérito perfeito`，预期改写；
  - `· mogging/maxxing `：P7 葡语词注换行重切分（本版为 `mogging / maxxing`），内容在场；
  - P8 核心答案注前缀约 31 条（如 `75. jugar — dejar de + infinitivo`，核心作 `dejar`、本版作葡语 `deixar`；`10. B — El Gordo 12 `、`108. B — caseta ` 等）：均为核心注改写为葡语全句注，题号与键不变——`p8.py compare` CLEAN（missing=[]）为权威结论，注文本身在 P8 印刷品中逐条在场。
- `.text.md` 中 CJK 表意文字／假名／韩字 **0 个**（仅全角空格 U+3000 ×101 与全角括号 2 个，属家具分隔符）；P1 SVG 仅有的 3 个汉字在嵌入式 moth 标志的 `<title>Lucerna 三色蛾</title>` 元数据内（不渲染、核心 P1 同样含有，非讲解层残留）。
- **P5「OS JOVENS EM NÚMEROS」裁决不适用本版**：任务书已知裁决所指为葡语目标语核心（core-pt）P5 的数字框；本版（es-pt）P5 数字框标题为西班牙语核心原文 `TIKTOK EN CIFRAS`＋葡语副题 `Números`，四行数字（103,8M／19／3／14）与核心一致；`OS JOVENS EM NÚMEROS` 在本版 SVG／`.text.md`／源码中 0 命中，无可核验项，不列为问题。
- 核心 round1 的 F1–F9 修复均已在本版印刷品中到位（抽查与第 2 轮 §3.4 同清单）。

---

## 八、讲解层、注册表、摘要、范文

- **讲解层为原生葡萄牙语**：P1–P7 全部词注、栏目副标题、练习说明、P7 专栏讲解、易错诊所说明、金句译文、读者园地说明、下期预告、P8 答案简析均为葡萄牙语；无中文讲解残留（见 §七），无西班牙语讲解层误留（抽查：P1 家具 `SEMANÁRIO ESPANHOL VOL.7 TEXTOS EM ESPANHOL EXPLICAÇÕES EM PORTUGUÊS`、`Página {n} de {total}`；P2 `Nota — el puente = ponte (feriado prolongado)`；P7 `Depois de he vem o particípio.`／`Puente é masculino.`／`Depois de quando, o futuro vai para o subjuntivo.`；P8 `Respostas e notas — por página, procure o número`／`Uma nota por questão ✓ marca a redação`）。
- **注释的词均真实出现在正文里**（抽查与第 2 轮同清单，葡语释义无错译：`trasladar` = adiar、`laborable` = dia útil、`el décimo` = bilhete、`la mayoría absoluta` = maioria absoluta、`el pleno de victorias` = pleno de vitórias、`el modesto` = equipa modesta）。
- **P7 本周金句 8/8**：西班牙语原文逐字与 P1–P6 正文一致（P1 两句、P2 两句、P3、P4、P5、P6 各一句），葡语译文准确，页码标注正确（P1/P1/P2/P2/P3/P4/P5/P6）。注：print 文字层 plain 提取因多栏交错会把个别金句切散（如「Las nuevas Cortes…」一句在 plain 文本中被栏序拆开），已在 `.text.md`（逐栏导出，句子连续）与 P7 卡片上逐句核对无误，非缺失。
- **注册表**：TOTAL 150、编号 1–150 连续；级别 A2 47 / B1 75 / B2 28；按版 10/18/18/18/18/18/12/38；Q75 键 `jugar`（见 §三）；Q150 开放题键为 `(Questão aberta; modelo abaixo)`，印刷键为 `✓`，属预期表示差异。
- **`ABSTRACT.txt`**：一行葡萄牙语摘要，无 ASCII 双引号，含刊名、目标语、主题（29-N、ponte、El Gordo、La Liga、Champions、GTA VI）、150 题与 A2–B2 分级，事实只取本期内容；SHA `b1f884d5…` 与 KIT §9 一致。
- **P8 范文「Mi puente de diciembre」**：由 print PDF 文字层实测 **99 词**（未 import 源码，见工作方式说明）；内容自洽（周一 7 连休、周二 8 Inmaculada、周五 11 第 16 轮开赛、周日 13 第三支蜡烛、周二 22 El Gordo）。
- **目录、跨版引用、页码、级别徽章**：P1 目录 7 条版名、级别与实际各版一致；P1→P2/P3/P6、P2→P7、P3→P4、P4→P6 的版面指引均指向正确版面；P1「UNA SEMANA, TRES CITAS」三事与 P2/P4/P3 一致；P4 赛程表 10 场与正文逐场一致；页脚「Página N de 8」8 版齐全；刊头 VOL.7、刊期「SEMANA DEL 7 AL 13 DE DICIEMBRE DE 2026」正确。
- **W49 承诺兑现**：趋势池 §5 所列 W49 预告五项（29-N 正式结果、圣诞临近、读者来信、欧冠继续、El Gordo 临近）本期全部出现；P7 下期预告为 VOL.8。
- **P7 读者园地**：Marta 示例信明确标注「（ejemplo, escrito por la redacción）」，附西／葡双语编辑部说明（「sin cartas reales al cierre… la promesa pasa al VOL.8」），无编造来信。

---

## 九、8 版逐版看图

8 张 PNG 全部目检；除 §一三处框题译文出框外，无溢出、无重叠、无压页脚、无细线穿字（几何审计 0 flags 与出框扫查 0 flags 佐证）：

- **P1**：刊头、结果框 TO-FILL、葡语词注、页脚家具均正常；C-1 新文 `Los dieciseisavos, del 15 al 17. (Página 4)` 在 LA COPA 框内清晰在位；投票箱线描标注「Ilustración de la redacción, no una fotografía」＋「Ilustración: La Lucerna」；QUIZ Q7–10 在位。§一 F1（`Números` 出框 +9.5px）除外。
- **P2**：桥日表、葡语练习说明正常；「EL PUENTE, COMUNIDAD A COMUNIDAD　Quem folga onde」标题行越出米色框落到空白处（继承核心溢出，见 §十，不计问题）；「¿SABÍAS QUE…?」框与「LOS DÍAS DE LA SEMANA」表正常；Q11–28 在位。
- **P3**：Teatro Real 1853 照片＋图说「Fotografía: Charles Clifford, 1853 — dominio público (Wikimedia Commons)」正常；「EL GORDO, EN TRES DATOS」框正常；Q29–46 在位。
- **P4**：C-1 新文 `Los dieciseisavos son del 15 al 17 de diciembre…` 在正文清晰在位；赛程表 10 场＋TO-FILL 行正常；Q47–64 在位。
- **P5**：GTA VI 专栏、TIKTOK 数据框（`TIKTOK EN CIFRAS　Números` 四行数字）正常；C 节桥接句与 Q75 题干清晰可读；Q65–82 在位。
- **P6**：计票深读、两图表（EL CONGRESO 176/174、「¿CUÁNDO SE SABE EL RESULTADO?」1/4/24 天，均带数字标注）、结果表 TO-FILL 12 处正常；Q83–100 在位。
- **P7**：三级语言专栏、易错诊所、金句葡译 8/8、读者园地说明、中世纪祈祷书图注「Manuscrito medieval — dominio público」均正常；§一 F2/F3（`Erros comuns` +2.7px、`A palavra da semana` +11.5px）除外。
- **P8**：A–H 练习、150 条葡语答案简析、8 个 PÁGINA 分隔正常；「75. jugar — deixar de + infinitivo」目检在位；天鹅钢笔图注「Pluma de cisne — dominio público (Wikimedia Commons)」正常。

---

## 十、说明与观察（不计入问题数）

- **P2 标题行继承溢出（OBSERVE）**：`EL PUENTE, COMUNIDAD A COMUNIDAD` 西班牙语标题本身溢出底框 +102.5px，核心同值，属继承而非回归；葡语译文 `Quem folga onde` 续写至 x=1275.8（工具盲区：起笔在框外，本轮手工实测），落点为空白处，无重叠、无裁切。按工具裁决为 OBSERVE，本轮同定。修 §一三处时可顺带评估是否收短此行，但不阻塞。
- **F10 留白带**：P2/P3/P5/P6/P7 中部留白带仍在（P5 第 2–4 栏中部最明显，其余四版同 pattern）；SOP 未规定版面填满率，核心 round1 本身定性为「不阻塞」的版式观察，核心 round2 按原定处理接受，第 1/2 轮同理。本轮同理：观察，未改（非阻塞）。
- **P7 牛津年度词一句的时态（填数轮可顺带处理，不阻塞）**：P7 B2 栏写「Oxford anuncia la suya el 1 de diciembre」——建版日 11 月 30 日时 12 月 1 日未到，用现在时合理；但本期刊期 12 月 7–13 日，读者读到时公布已发生。事实本身（12 月 1 日公布、四位候选词）无误，Q112 答案（12 月 1 日）不受影响。建议填数轮若已知获奖词，顺带把该句改为过去时并补获奖词；未知则保持原样。本轮不列为问题（西班牙语报刊现在时叙述近期事件属常规用法，且非事实错误）。——与核心 round2 §五、第 1/2 轮 §五同一定性。
- **P6 图表柱长非严格按比例**：同核心 round2 §四记录——「EL CONGRESO」176/174 两柱与「¿CUÁNDO SE SABE EL RESULTADO?」1/4/24 天三柱均为示意长度，但每柱均带数字标注，Q87 等读图题按标注数字作答，不构成错误，不列为问题。
- **TO-FILL 22 处均诚实占位、无预写**：P1 结果框 7 处、P4 赛果 3 处、P6 结果表 12 处；SVG／PDF 文字层／文本导出三处计数一致，均为 22。无预写比分／席位／得票。

---

## 十一、未验证清单

- 实时外部事实（如 Oxford 12 月 1 日公布结果、RAE 12 月 3 日投票结果）未用公开网络复核——本期建版时（11 月 30 日）这些事件尚未发生，趋势池为核验依据；其结果属于填数轮／下期核对范围，不属于本轮定稿条件。
- 网站封面（cover.json／封面块／动图）不在本版校对范围内，未核验。
- 入仓、推送、Discord 投递不在本轮范围内（本轮只校对、不修构建源码、不 commit、不 push、不发 Discord；全程未取渲染锁；未改动任何版面文件）。

---

## 十二、结论

**本轮完整全量校对发现 3 个问题：未定稿。** 全部 3 项均为 `tools/boxtitle_check.py` 常设门禁报 DEFECT 的框题译文出框（P1 `Números` +9.5px、P7 `Erros comuns` +2.7px、P7 `A palavra da semana` +11.5px），裁图目检与 SVG 直读复核均确认为真缺陷（相对核心的回归，核心同位置均在框内），非测量伪报；第 1/2 轮未跑过该门禁，故其「0 问题」结论未覆盖本项。修复后（缩短三处译文或改行／去译文）须按 SOP §8.4 整期重渲染并从头再做一轮全量校对，至一整轮零问题方可定稿。

除上述 3 项外，本轮其余核验全部通过：C-1 两处（P1 `Los dieciseisavos, del 15 al 17.`、P4 `Los dieciseisavos son del 15 al 17 de diciembre`）逐层落地，旧短语 `el 16 y el 17` 全版 0 命中，仅 P1/P4 SVG 变化；Q75 答案 `jugar` 四处 intentional、`jugando` 0 命中；150 题逐题重推全部正确；西班牙语正文冻结（freeze rc=0，长删除串 128 条逐条核查无丢失）；讲解层为原生葡萄牙语，金句 8/8；TO-FILL 22 处原样保留；其余机械门禁（freeze、p8 extract/compare CLEAN、occlusion 0 flags、sweep 0 flags、print/web 文字层逐字节一致、P8 最小字号 10.125pt）全绿；8 版逐版看图除 §一三处外无缺陷。

---

*校对员：独立校对员（W50 西班牙语 × 葡萄牙语读者版，第 3 轮）· 2026-12-01*
*门禁日志：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-pt-proof3/`*
