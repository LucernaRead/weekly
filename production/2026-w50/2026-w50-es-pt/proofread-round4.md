# 校对报告 — La Lucerna · VOL.7 · 西班牙语 × 葡萄牙语读者版（2026-W50）· 第 4 轮独立校对

- **刊期**：2026-12-07（周一）至 2026-12-13（周日），VOL.7（台账 `production/volumes.json`：2026-W50=7，本轮核实）
- **校对对象**：`production/2026-w50/2026-w50-es-pt/` — fix2 成品：print PDF `La-Lucerna-VOL7-es-pt.pdf`（2,095,671 B，SHA-256 `88cee8cafae336da91bd23c4a813fdbfb4f428aa7152b812f41607dc7b4972e5`）、web PDF `La-Lucerna-VOL7-es-pt-web.pdf`（400,810 B，SHA-256 `d613b23ed92dc60a52336be57a5d43ff7cc8a46a40c3e9d54d1544540fb4b96e`）、文本导出 `2026-w50-es-pt.text.md`（47,399 B，1,924 行，SHA-256 `2a6b68143a609561c30a7ec106cca269b7652c5250fec0f52a1db45c5aec77ea`）、8 页 SVG `svg/`、8 张渲染卡 `cards/*.png`、`ABSTRACT.txt`、`registry.json`
- **校对员**：独立校对员（第 4 轮，与构建者、核心校对员、第 1/2/3 轮校对员、fix2 组无关），本轮只认渲染成品；第 3 轮报告与 FIX2-LOG 仅作问题清单参考，全部结论自行核验、从头全量重做
- **校对日期**：2026-12-01（UTC）
- **依据**：SOP 全文（本地版 commit 1462daca，尤其 §8 校对闭环、附则一几何审计、附则二工具化、§1.1 视觉规范、§5 题量）；核心 `production/2026-w50/core-es/`（fix1 后本）
- **结论：定稿。** 本轮完整全量校对发现 **0 个问题**：第 3 轮的 3 项框题译文出框已全部修复（§一，`boxtitle_check.py` 0 DEFECT，裁图目检确认三处标题均收进框内）；C-1 两处落地正确、Q75 正确、150 题逐题重推全部正确、西班牙语正文冻结、讲解层为原生葡萄牙语、全部机械门禁全绿、8 版逐版看图无缺陷。22 处 TO-FILL 为待填数占位（填数轮处理），不阻塞定稿。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-pt-proof4/`（门禁日志、文字层提取、重导文件均存于此）
- **工作方式说明**：本轮全程只读核验，未改任何版文件；未直接 import 任何 `content*.py`（范文词数改由 print PDF 文字层实测，见 §八）；未取渲染锁、未 commit、未 push、未跑 insert.py / lint --write、未手改 index.json、未发 Discord。临时目录一律用 workspace 下 scratch，未用 /tmp。

---

## 一、fix2 三处框题复核（第 3 轮问题 F1–F3 的修复状态，本轮重点，全部通过）

`tools/boxtitle_check.py`（W47 常设门禁，每轮必跑）本轮独立重跑：**0 DEFECT，1 OBSERVE，退出码 0**（30 titles，268 body lines）。三处旧题串全版 0 命中，新题串均已收进框内：

| 处 | 旧题串 | 新题串 | 核验 |
|---|---|---|---|
| P1「LA SEMANA EN CIFRAS」框 | `LA SEMANA EN CIFRAS　Números` | `LA SEMANA EN CIFRAS` | SVG/`.text.md`/print 文字层/web 文字层旧串 0 命中；P1 卡片目检：标题在米色框内、左右均有余量 |
| P7「ERRORES TÍPICOS」框 | `ERRORES TÍPICOS　Erros comuns` | `ERRORES TÍPICOS　Erros` | 同上 0 命中；P7 卡片目检：`Erros` 在框内 |
| P7「LA PALABRA」框 | `LA PALABRA　A palavra da semana` | `LA PALABRA　A palavra` | 同上 0 命中；P7 卡片目检：`A palavra` 在框内 |

- 未动项确认：P5 `TIKTOK EN CIFRAS　Números` 保留（`.text.md` 第 870 行 1 处；P5 卡片目检在框内，未溢出）；P2 OBSERVE（见 §十）未动；C-1、Q75 未动（见 §二、§三）。
- SVG 变化范围与 FIX2-LOG 一致：8 个 SVG 哈希前缀与 KIT §9 fix2 后实测值逐个一致（P1 `37550b213599551a`、P2 `488f2650d1b47048`、P3 `a222b749ea5eacee`、P4 `3d577a2b62078b69`、P5 `57d9bd4eeebabcdd`、P6 `f2ec04ffc7412adc`、P7 `2c1c24e88517c0bf`、P8 `6ba0a4a98a9bbe42`）；与第 3 轮记录的 fix2 前哈希比对，仅 P1、P7 变化，其余 6 页逐字节一致。
- 文件哈希与 KIT §9 核对：print `88cee8ca…`、web `d613b23e…`、`.text.md` `2a6b6814…`、`ABSTRACT.txt` `b1f884d5…` 与任务书及 KIT §9 所列 fix2 后实测值**逐个一致**；尺寸 print 2,095,671 B、web 400,810 B、`.text.md` 47,399 B 一致。

---

## 二、C-1 同步两处核验（重点，全部通过）

| 处 | 源码 | SVG | print/web 文字层 | `.text.md` |
|---|---|---|---|---|
| P1 LA COPA 简讯 | `content12.py:145` 新文（grep 核实，旧文 0 命中） | `Los dieciseisavos, del 15 al` + 次行 `17.`（与核心 fix1 同样换行） | `del 15 al` 各 2 命中 | `Los dieciseisavos, del 15 al` + 次行 `17.` |
| P4 国王杯段落 | `content34.py:126` 新文（grep 核实，旧文 0 命中） | `dieciseisavos son del 15 al 17 de` | 同 print | `dieciseisavos son del 15 al 17 de` |

- **旧短语 `el 16 y el 17` 全版 0 命中**：8 个 SVG（0）、print 文字层（0）、web 文字层（0）、`.text.md`（0）、`content12.py` / `content34.py`（0）。
- **新短语**：SVG 中 `del 15 al 17` 连续命中 1 处（P4；P1 因换行拆为两行，符合核心 fix1 本身的排版）；print/web 文字层 `del 15 al` 各 2 命中。
- **外部核实**：国王杯 1/16 决赛 15–17 日窗口经公开来源证实——futbolhorarios.com 日程表「Dieciseisavos de final | 15, 16 y 17 de diciembre de 2026」；mundobetis.com「ventana de dieciseisavos de Copa, del martes 15 al jueves 17 de diciembre」；realmadrid.com「Dieciseisavos de final de la Copa del Rey (16 o 17 de diciembre)」。四支 Supercopa 球队（Real Madrid、Barcelona、Atlético、Real Sociedad）与上述来源一致。
- **文字层字节变化与改动相符**：print/web plain 均为 48,457 字节（第 3 轮 C-1 后为 48,483 字节，−26 字节恰为三处标题缩短之差）；layout 均为 110,156 字节（第 3 轮 110,182 字节，−26 字节）。
- **P1/P4 卡片目检**：P1 LA COPA 框印 `Los dieciseisavos, del 15 al 17. (Página 4)` 清晰在位；P4 正文印 `Los dieciseisavos son del 15 al 17 de diciembre, ya con los cuatro equipos de la Supercopa: Real Madrid, Barcelona, Atlético y Real Sociedad.` 清晰在位。

---

## 三、Q75 核验（第 1 轮问题 F1 的修复状态，本轮重验，全部通过）

- **答案键 `jugar` 四处 intentional，全部正确**（`dejar de` 后接不定式；正文 `El juego no se apaga porque la gente no deja de jugar con él.` 与键一致）：
  1. P5 正文：`«sobrevivir para jugar a GTA VI»`（`para` + 不定式）；
  2. P5 正文：`la gente no deja de jugar con él`；
  3. P5 Q75 题干：`La gente no deja de ___ a GTA VI. (jugar)`；
  4. P8 答案键：`75. jugar — deixar de + infinitivo`（P8 卡片目检在位）。
- **`jugando` 全版 0 命中**：8 个 SVG（0）、print 文字层（0）、web 文字层（0）、`.text.md`（0）、`registry.json`（0）。
- **桥接注意句在位**：P5 C 节题头 `Complete com o gerúndio (-ando / -iendo). Atenção: depois de deixar de usa-se o infinitivo.`（SVG 与 P5 卡片目检均清晰在位）。
- **注册表**：`{n: 75, page: 5, level: B1, type: Completar frases, key: "jugar", note: "deixar de + infinitivo"}`。

---

## 四、机械门禁复跑结果（独立复跑，非轻信构建者／fix2 组输出）

| 门禁 | 复跑结果 | 证据 |
|---|---|---|
| `tools/boxtitle_check.py`（W47 常设门禁） | 通过：**0 DEFECT、1 OBSERVE，退出码 0**：30 titles，268 body lines；P2 `EL PUENTE, COMUNIDAD A COMUNIDAD` +102.5px 为 OBSERVE（核心同值，继承，见 §十） | `boxtitle-proof4.log`、`boxtitle-proof4/2026-w50-es-pt.json` |
| `tools/freeze.py diff`（对照已发核心 `core-es/svg`，fix1 后） | exit 0；新增 CJK 字符 7，全部为全角空格 U+3000；新增 Latin 字符串 445（葡萄牙语讲解层，预期内）；无 fix2/C-1 相关串差分 | `freeze-proof4.json`、`freeze-proof4.log` |
| `tools/p8.py extract --total 150` | 通过：**150/150**，编号 1–150 连续无缺重 | `p8extract-proof4.log` |
| `tools/p8.py compare`（对照已发核心 P8，fix1 后） | **CLEAN**：missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138] | `p8compare-proof4.log` |
| keydiff 说明 | 非失败：137/138 为翻译题，键本身即译文句子，葡语版写葡萄牙语句子（137 `Terça-feira é a festa da Imaculada.`、138 `Na segunda-feira fazemos ponte em Madrid.`），属工具说明中「key diffs are informational」情形 | §五 |
| `tools/occlusion_audit.py svg/` | 通过：自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** | `occlusion-proof4.json`、`occlusion-proof4.log` |
| `sweep_text_overflow.py`（栏头出框扫查，fanout-B 版脚本） | 通过：**0 flags**（right>1890 或 y>2690） | `sweep-proof4.log`（脚本副本 `sweep-proof4.py`） |
| print/web PDF 文字层 | 通过：`pdftotext` plain 均为 **48,457 字节**，逐字节一致（`cmp` IDENTICAL）；`-layout` 均为 110,156 字节，逐字节一致 | `print-plain.txt`、`web-plain.txt`、`print-layout.txt`、`web-layout.txt` |
| PDF 页数 / 版面 | 通过：print 与 web 均为 8 页，1462.5 × 2025 pt | `p8fontsize-proof4.log` |
| P8 答案最小字号 | 通过：实测 **10.125 pt**（P8 全部 389 个 span 的最小值；仅 10.125 与 10.5 两档低于 11.25 pt），高于 SOP §1.1 下限 9.75 pt；print 与 web 实测值相同 | `p8fontsize-proof4.log` |
| TO-FILL 残留 | **22 处**，SVG／print 文字层／web 文字层／文本导出四处计数一致；分布 P1 7、P4 3、P6 12（与 KIT §6 一致） | 本轮实测 |
| 注册表 vs 印刷键 | 150 条逐条比对**全部一致**；唯一表示差异为 Q150（开放写作题：注册表键为 `(Questão aberta; modelo abaixo)`，印刷键为 `✓`），属预期表示差异，非错误（注：本轮脚本从 plain 文本解析印刷键时 Q62 因跨行断句漏解析 1 条，已在 print 文字层第 2324 行直接核实 `62. La segunda ronda de la Copa ha empezado el 1 de diciembre.` 在位；`p8.py extract` 150/150 为权威结论） | `registry-p8-check.log` |
| `.text.md` 重导核验 | 通过：修正版 `extract_text2_syncB.py` 从当前 SVG 独立重导，与已交 `.text.md` **逐字节一致**（47,399 B，1,924 行）；标题行 `# 2026-w50-es-pt` 正确 | `reexport-proof4.text.md`、`reexport-proof4-run.log` |
| §1.1 抽查 | 通过：新闻纸 `#fbfaf6` 8/8 SVG 在场；刊头 `La Lucerna`、页脚家具（`SEMANÁRIO ESPANHOL VOL.7 TEXTOS EM ESPANHOL EXPLICAÇÕES EM PORTUGUÊS`、`Página {n} de 8`）8 版齐全；全角空格分隔符在位 | 本轮实测 + §九目检 |

门禁日志存档：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-pt-proof4/`（`boxtitle-proof4.log`、`boxtitle-proof4/2026-w50-es-pt.json`、`freeze-proof4.json`、`freeze-proof4.log`、`freeze-delcheck-proof4.log`、`p8extract-proof4.log`、`p8compare-proof4.log`、`occlusion-proof4.json`、`occlusion-proof4.log`、`sweep-proof4.log`、`sweep-proof4.py`、`p8fontsize-proof4.log`、`print-plain.txt`、`web-plain.txt`、`print-layout.txt`、`web-layout.txt`、`reexport-proof4.text.md`、`reexport-proof4-run.log`、`registry-p8-check.log`）。

---

## 五、全部 150 题答案逐题复核

150 题逐题对题面、原文、图表重推，**答案全部正确（含已修复的 Q75）**。题干取 print PDF 文字层，键取注册表＋P8 印刷键双重核对；与第 3 轮逐题结论逐项比对一致（本轮为独立重推，非抄录第 3 轮）：

- **P1 Q1–10**：Q1 `7`（escrutinio 4–7 日）✓；Q2 `23`（新议会 12-23 成立）✓；Q3 `16`（proclamación 8–16 日）✓；Q4 `22`（El Gordo 周二 22 日）✓；Q5 `350` ✓；Q6 `176` ✓；Q7 C（escrutinio 4–7 日）✓；Q8 B（proclamación 自 8 日起）✓；Q9 A（新议会 23 日）✓；Q10 B（El Gordo 周二 22 日）✓。
- **P2 Q11–28**：Q11 `7`（马德里周一 7 日休假）✓；Q12 `8` ✓；Q13 `3`（Navarra 周四 3 日）✓；Q14 `31`（市场至 31 日）✓；Q15 `diciembre`（月份小写）✓；Q16–20 现在完成时 `he votado / has viajado / hemos visto / ha encendido / han comprado` 全部正确 ✓；Q21 B（周一 7 日九区＋梅利利亚休假）✓；Q22 A（Inmaculada 全国休假）✓；Q23 C（桥假四天 5–8 日）✓；Q24 B（马德里灯光 11-21 点亮）✓；配对 Q25–28（puente→c、festivo→a、Inmaculada→b、trasladar→d）与选项定义一致 ✓。
- **P3 Q29–46**：Q29 Verdadero（第三支蜡烛周日 13 日）✓；Q30 Falso（El Gordo 22 日非 13 日）✓；Q31 Verdadero（RAE 周四 3 日投票）✓；Q32 Falso（词典 10-30 发布非 12-03）✓；Q33 Verdadero（12-08 摆 belén）✓；Q34–38 `vela / belén / décimo / sillón / estreno` ✓；Q39 B（Teatro Real）✓；Q40 B（99,990 词条；209,000 为义项数，系干扰项）✓；Q41 C（三分之二）✓；Q42 B（«Trinidad» 周五 4 日）✓；Q43–45 造句 `La tercera vela se enciende el domingo 13. / El Gordo se sortea el martes 22. / La RAE vota a su director el jueves 3.` ✓；Q46 `Todos preguntan cuándo se enciende la vela.`（间接疑问句无问号，`cuándo` 保留重音）✓。
- **P4 Q47–64**：Q47 A（J16 为 11–14 日）✓；Q48 B（巴萨客战马拉加周六 18:30）✓；Q49 C（皇马–奥萨苏纳周日 21:00）✓；Q50 B（欧冠 J6 为 8–9 日）✓；Q51 A（国王杯第二轮 1–3 日）✓；配对 Q52–55（jornada→b、fase liga→d、eliminatoria→a、pleno→c）✓；比较级 Q56 `más importante`、Q57 `muchísimos`、Q58 `peor`、Q59 `mejor` ✓；现在完成时 Q60–64（`ha sumado / ha ganado / ha empezado / ha enfrentado / ha terminado`，含 Q63「El sorteo ha enfrentado al Sestao con el Villarreal」）✓。
- **P5 Q65–82**：Q65 A（#gta6 103,8M；96,6 为 #huelga、85,3 为 #mercadona）✓；Q66 C（GTA VI 11-19 发售）✓；Q67 B（Rosalía 唱 «Candy»）✓；Q68 C（Bad Bunny 与 RaiNao 主持 Cocoteo FM）✓；Q69 B（十二月为考试月）✓；Q70–74 `emisora / canción / plantilla / exámenes / puente` ✓；**Q75 `jugar`**（见 §三）✓；Q76–78 动名词 `estudiando / cantando / viajando`（均为 `estar + 动名词`）✓；Q79 Verdadero（#gta6 西班牙第一）✓；Q80 Falso（«Candy» 为 Rosalía，Judeline 唱 «Besito»）✓；Q81 Verdadero ✓；Q82 Falso（«GTA 6 Car Wash» 为洗车视频风潮，非赛车游戏）✓。
- **P6 Q83–100**：Q83 B（176）✓；Q84 A（350）✓；Q85 C（须 pactar）✓；Q86 B（escrutinio 4 天）✓；Q87 C（11-29→12-23 共 24 天，实算 24）✓；Q88 B（只发官方数据＋来源）✓；Q89 B（计票周日 29 日 20:00 开始）✓；Q90 A（各省分别分配）✓；Q91 C（3% 门槛）✓；Q92 B（29 日夜结果为 provisional）✓；Q93 B（18:00 投票率 68,2%）✓；Q94 A（比 2023 年同一时刻高约 15 个百分点）✓；Q95 C（天气稳定＋晨雾）✓；Q96 B（proclamación 8–16 日）✓；Q97–100 `escrutinio / escaños / mayoría / pacto` ✓。
- **P7 Q101–112**：Q101–103 `He votado / has viajado / hemos visto` ✓；Q104 B（ver 的分词为 visto）✓；Q105–107 `belén / villancico / alumbrado` ✓；Q108 B（caseta 为市场摊位）✓；Q109 `human`（Cambridge）✓；Q110 `mogging`（Collins，11-03）✓；Q111 `arancel`（FundéuRAE 2025）✓；Q112 B（Oxford 12-01 公布；25-10 为 Dictionary.com、12-17 为 FundéuRAE 2025，系干扰项）✓。
- **P8 Q113–150**：Q113 A（brillan）✓；Q114 B（es）✓；Q115 A（empieza）✓；Q116 B（martes）✓；Q117 A（vuelve）✓；Q118 B（domingo，12-06 周日）✓；Q119 A（enciende）✓；Q120 A（salió）✓；Q121 A（23 日）✓；Q122 B（周二 8 日）✓；Q123 A（1–3 日）✓；Q124 C（18:30）✓；Q125 B（周二 22 日）✓；Q126 C（176）✓；Q127 B（68,2%）✓；Q128 C（99,990）✓；阅读 Q129–132 与 P8 短文一致（Lucía 周日上午在 Sevilla 投票、Diego 周一 7 日连休、两人都按日期读结果、最佳标题 B「Dos ciudades, un puente」）✓；Q133–136 造句（`El domingo votamos en España. / El lunes hacemos puente en Madrid. / El viernes empieza la jornada 16. / ¿A qué hora empieza el escrutinio?`）✓；翻译 Q137–140 葡西对照准确（137 `Terça-feira é a festa da Imaculada.` ← `El martes es la Inmaculada.`；138 `Na segunda-feira fazemos ponte em Madrid.` ← `El lunes hacemos puente en Madrid.`；139 `El escrutinio general es del 4 al 7 de diciembre.` ← `A contagem oficial é de 4 a 7 de dezembro.`；140 `Cada escaño tiene que contar.` ← `Cada lugar tem de contar.`）✓；配对 Q141–144（escrutinio→b、escaño→c、mayoría→d、pacto→a）✓；对话 Q145–149（décimo / cuesta·20 欧元 / sorteo 22 日 / mercado / cierra）✓；Q150 开放写作题标注 ✓。
- P8 综合评估复测（Q93/Q127、Q48/Q124、Q40/Q128、Q51/Q123 等）为 P8 对前版内容的复测，题干相同、选项顺序有别，属综合评估的既定做法，非编号或内容错误，不列为问题。
- 易错点复算：选民总数 35,958,711＋2,769,645＝38,728,356 ✓；El Gordo 净奖 400,000－20%×(400,000－40,000)＝328,000 ✓；欧冠皇马 J5 全胜 15 分第一、巴萨 12 分第四 ✓；D'Hondt 3% 门槛、350/176 ✓；176＋174＝350 ✓；11-29→12-23 共 24 天 ✓。

### 编号、级别、按版题量

- 编号 1–150 连续无缺重（p8 extract 150/150；P8 印刷键 150/150；注册表 1–150 连续）。
- 按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38，合计 150 ✓（与 KIT 一致）。
- 按级别（注册表＋P8 印刷徽章核对）：**A2 47 / B1 75 / B2 28**，与 KIT 一致。
- 按题型（注册表）：Múltipla escolha 51、Completar frases 47、Completar o texto 13、Emparelhamento 12、Verdadeiro ou falso 9、Construir frases 7、Transformar frases 6、Traduzir 4、Redação 1，与 KIT 一致。

---

## 六、日期与星期、事实核验

### 日期与星期（全部用 `date`，Europe/Madrid 核验）

11-19 周四、11-21 周六、11-27 周五、11-29 周日、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-16 周三、12-17 周四、12-22 周二、12-23 周三、10-30 周五、11-03 周二、12-01 周二；文中全部星期表述与之相符（含：GTA VI 发售 11-19 周四、马德里灯光 11-21 周六、RAE 投票 12-03 周四、新程序 12-10 周四、32 强 12-16–17 周三–周四、El Gordo 12-22 周二、新议会 12-23 周三、Navarra 节日 12-03 周四、DLE 发布 10-30 周五、Collins 11-03 周二、市场开市 11-27 周五、Grijelmo 就职 12-13 周日）。

### 事实外部核实（本轮新做公开网络复核，非仅凭趋势池）

- **年度词四家全部证实**：Cambridge `human`（BBC，2026-11-18 公布）；Collins `mogging`（BBC，2026-11-03 公布）；Dictionary.com `maxxing`（dictionary.com，2026-10-25 公布）；Oxford 2026 年度词 `slopaganda`、四位候选词 doomerism / microdrama / post-literate（OUP 官网 `corp.oup.com/word-of-the-year/`，2026-12-01 公布）——本版写「Oxford anuncia la suya el 1 de diciembre, entre cuatro finalistas」时（建版日 11 月 30 日）获奖词尚未公布，故只写候选词、不写获奖词，处理正确；Q112 答案（12 月 1 日）不受影响。FundéuRAE 2025 年度词 `arancel`（2025-12-17 公布）与第 3 轮结论一致。
- **RAE 投票**：2026-12-03 周四秘密投票、Muñoz Machado 须三分之二票连任第三任期、未达标则新程序约 12-10（EFE 通稿，elnuevodia.com / elfolio.es）；Grijelmo 12-13 就职（同源 EFE 稿）——与正文逐字相符。
- **DLE 第 24 版**：2026-10-30 发布，99,990 词条、约 209,000 义项（rae.es 官方发布页）——与正文逐字相符。
- **GTA VI**：2026-11-19 周四发售（Rockstar 第二次延期公告 2025-11-06；Take-Two 2026-11-09 财报重申；Gamespot / insider-gaming）——与正文相符。
- **国王杯 1/16 决赛**：15–17 日窗口，见 §二。
- **正文零席位数字（大选红线）**：PDF 文字层检索 132/133/134 仅出现为题号 132–134 本身（题干＋答案键各 1 次）；184/186/187 均 0 命中。趋势池 R-01 所列流传数字无一进入正文。
- **三项待核实均未写入正文**：国王杯 1/16 抽签日未写；Doomsday 上映日未写（P3 电影段无此片）；FundéuRAE 2026 年度词公布日期未写（P7 只写「12 月选」，2026 年「aún no se conoce」）。
- **P6 正文 Sánchez 致电 Feijóo 与结果框 TO-FILL 的一致性要求**：KIT §6 已写明，填数轮填入 P1 结果框与 P6 结果表时胜者须与正文一致（PP／Feijóo 为胜者）；若官方结果与正文胜者表述冲突，须先改正文、再填数框，不得只改一边。本轮核实：P6 正文仍为「el presidente Sánchez llamó a Feijóo para felicitarle por la victoria」，结果框仍为 TO-FILL，无矛盾可犯。
- 其余事实（桥假九自治区＋梅利利亚名单、马德里灯光 11-21 点亮、El Gordo 2,870M／205 系列／100,000＋1,807、LaLiga J16 全部赛程、欧冠 J6 五场、国王杯第二轮 1–3 日 28 场、圣诞消费 482.90 欧元／31% 用 AI、29-N 18:00 投票率 68.2%、新议会 12-23 周三 10:00 成立）与趋势池一致，本轮抽查与第 3 轮 §六结论一致，未发现出入。

---

## 七、西班牙语正文冻结（核心层一字未动）

- freeze 差分对照 fix1 后核心 exit 0（见 §四）；新增 CJK 7（全角空格 U+3000）、新增 Latin 445（葡萄牙语讲解层）。
- **长删除串逐条核查**：freeze 128 条 ≥15 字符删除串，86 条在 print 文字层（空白归一后）逐字存活或按词拆分后全部在场；其余 42 条逐条定性，**无西班牙语句丢失**：
  - 中文核心家具／说明串（约 17 条，如 `五大看点，不编数字：结果在本期补填。`、`版　题目可跨级混排，按题号找答案`）：属核心中文讲解层，本版改为葡萄牙语，预期删除；
  - `LUCERNA SPANISH WEEKLY` ×8：核心英文刊头家具，本版改为葡语刊头，预期删除；
  - `Para entender la semana`：核心西语家具，本版为 `Para entender a semana`，预期改写；
  - `pretérito perfecto:`：P4 练习说明改写为葡语 `pretérito perfeito`，预期改写；
  - `· mogging/maxxing `：P7 葡语词注换行重切分（本版为 `mogging / maxxing`），内容在场；
  - `读懂一个结果，也要读懂它的日期。` → 葡语金句译文 `Ler um resultado é ler também a sua data.`，内容在场；
  - P8 核心答案注前缀约 13 条（如 `75. jugar — dejar de + infinitivo`，核心作 `dejar`、本版作葡语 `deixar`；`10. B — El Gordo 12 `、`108. B — caseta `、`141. b — escrutinio=` 等）：均为核心注改写为葡语全句注，题号与键不变——`p8.py compare` CLEAN（missing=[]）为权威结论，注文本身在 P8 印刷品中逐条在场；
  - 其余中文说明串（如 `》是洗车视频趋势，不是赛车游戏`、`月是考试季，学生已进入备考模式`、`本报只刊登官方公布的数据并注明来源`）均有对应葡语改写在场。
- `.text.md` 中 CJK 表意文字／假名／韩字 **0 个**（仅全角空格 U+3000 ×100 与全角括号 2 个，属家具分隔符）；P1 SVG 仅有的 3 个汉字在嵌入式 moth 标志的 `<title>Lucerna 三色蛾</title>` 元数据内（不渲染、核心 P1 同样含有，非讲解层残留）。
- 核心 round1 的 F1–F9 修复均已在本版印刷品中到位（抽查与第 3 轮 §七同清单）。

---

## 八、讲解层、注册表、摘要、范文

- **讲解层为原生葡萄牙语**：P1–P7 全部词注、栏目副标题、练习说明、P7 专栏讲解、易错诊所说明、金句译文、读者园地说明、下期预告、P8 答案简析均为葡萄牙语；无中文讲解残留（见 §七），无西班牙语讲解层误留（抽查：P1 家具 `SEMANÁRIO ESPANHOL VOL.7 TEXTOS EM ESPANHOL EXPLICAÇÕES EM PORTUGUÊS`、`Página {n} de {total}`；P2 `Nota — el puente = ponte (feriado prolongado)`；P7 `Depois de he vem o particípio.`／`Puente é masculino.`／`Depois de quando, o futuro vai para o subjuntivo.`；P8 `Respostas e notas — por página, procure o número`／`Uma nota por questão ✓ marca a redação`）。
- **注释的词均真实出现在正文里**（抽查与第 3 轮同清单，葡语释义无错译：`trasladar` = adiar、`laborable` = dia útil、`el décimo` = bilhete、`la mayoría absoluta` = maioria absoluta、`el pleno de victorias` = pleno de vitórias、`el modesto` = equipa modesta）。
- **P7 本周金句 8/8**：西班牙语原文逐字与 P1–P6 正文一致（P1 两句、P2 两句、P3、P4、P5、P6 各一句），葡语译文准确，页码标注正确（P1/P1/P2/P2/P3/P4/P5/P6）。注：print 文字层 plain 提取因多栏交错会把个别金句切散（如「Las nuevas Cortes…」一句在 plain 文本中被栏序拆开），已在 `.text.md`（逐栏导出，句子连续）与 P7 卡片上逐句核对无误，非缺失。
- **注册表**：TOTAL 150、编号 1–150 连续；级别 A2 47 / B1 75 / B2 28；按版 10/18/18/18/18/18/12/38；Q75 键 `jugar`（见 §三）；Q150 开放题键为 `(Questão aberta; modelo abaixo)`，印刷键为 `✓`，属预期表示差异。
- **`ABSTRACT.txt`**：一行葡萄牙语摘要，无 ASCII 双引号，含刊名、目标语、主题（29-N、ponte、El Gordo、La Liga、Champions、GTA VI）、150 题与 A2–B2 分级，事实只取本期内容；SHA `b1f884d5…` 与 KIT §9 一致。
- **P8 范文「Mi puente de diciembre」**：由 print PDF 文字层实测 **99 词**（未 import 源码：从 `Texto modelo:` 起逐词数至 `¡Qué semana!`，共 99 词）；内容自洽（周一 7 连休、周二 8 Inmaculada、周五 11 第 16 轮开赛、周日 13 第三支蜡烛、周二 22 El Gordo）。
- **目录、跨版引用、页码、级别徽章**：P1 目录 7 条版名、级别与实际各版一致；P1→P2/P3/P6、P2→P7、P3→P4、P4→P6 的版面指引均指向正确版面；P1「UNA SEMANA, TRES CITAS」三事与 P2/P4/P3 一致；P4 赛程表 10 场与正文逐场一致；页脚「Página N de 8」8 版齐全；刊头 VOL.7、刊期「SEMANA DEL 7 AL 13 DE DICIEMBRE DE 2026」正确。
- **W49 承诺兑现**：趋势池 §5 所列 W49 预告五项（29-N 正式结果、圣诞临近、读者来信、欧冠继续、El Gordo 临近）本期全部出现；P7 下期预告为 VOL.8。
- **P7 读者园地**：Marta 示例信明确标注「（ejemplo, escrito por la redacción）」，附西／葡双语编辑部说明（「sin cartas reales al cierre… la promesa pasa al VOL.8」），无编造来信。

---

## 九、8 版逐版看图

8 张 PNG 全部目检；无溢出、无重叠、无压页脚、无细线穿字（几何审计 0 flags 与出框扫查 0 flags 佐证）：

- **P1**：刊头、结果框 TO-FILL、葡语词注、页脚家具均正常；C-1 新文 `Los dieciseisavos, del 15 al 17. (Página 4)` 在 LA COPA 框内清晰在位；投票箱线描标注「Ilustración de la redacción, no una fotografía」＋「Ilustración: La Lucerna」；QUIZ Q7–10 在位。§一 F1 已修复，`LA SEMANA EN CIFRAS` 标题在框内。
- **P2**：桥日表、葡语练习说明正常；「EL PUENTE, COMUNIDAD A COMUNIDAD　Quem folga onde」标题行越出米色框落到空白处（继承核心溢出，见 §十，不计问题）；「¿SABÍAS QUE…?」框与「LOS DÍAS DE LA SEMANA」表正常；Q11–28 在位。
- **P3**：Teatro Real 1853 照片＋图说「Fotografía: Charles Clifford, 1853 — dominio público (Wikimedia Commons)」正常；「EL GORDO, EN TRES DATOS」框正常；Q29–46 在位。
- **P4**：C-1 新文 `Los dieciseisavos son del 15 al 17 de diciembre…` 在正文清晰在位；赛程表 10 场＋TO-FILL 行正常；Q47–64 在位。
- **P5**：GTA VI 专栏、TIKTOK 数据框（`TIKTOK EN CIFRAS　Números` 四行数字，标题在框内）正常；C 节桥接句与 Q75 题干清晰可读；Q65–82 在位。
- **P6**：计票深读、两图表（EL CONGRESO 176/174、「¿CUÁNDO SE SABE EL RESULTADO?」1/4/24 天，均带数字标注）、结果表 TO-FILL 12 处正常；Q83–100 在位。
- **P7**：三级语言专栏、易错诊所、金句葡译 8/8、读者园地说明、中世纪祈祷书图注「Manuscrito medieval — dominio público」均正常；§一 F2/F3 已修复，`ERRORES TÍPICOS　Erros` 与 `LA PALABRA　A palavra` 均在框内。
- **P8**：A–H 练习、150 条葡语答案简析、8 个 PÁGINA 分隔正常；「75. jugar — deixar de + infinitivo」目检在位；天鹅钢笔图注「Pluma de cisne — dominio público (Wikimedia Commons)」正常；范文 99 词在位。

---

## 十、说明与观察（不计入问题数）

- **P2 标题行继承溢出（OBSERVE）**：`EL PUENTE, COMUNIDAD A COMUNIDAD` 西班牙语标题本身溢出底框 +102.5px，核心同值，属继承而非回归；葡语译文 `Quem folga onde` 续写至 x=1275.8（工具盲区：起笔在框外，第 3 轮手工实测），落点为空白处，最近他元素为 x=1461.5 的「¿SABÍAS QUE…?」，相距约 186px，无重叠、无裁切。按工具裁决为 OBSERVE，本轮同定：观察，不计入问题数。P2 卡片目检确认标题行落于空白处，无视觉缺陷。
- **F10 留白带**：P2/P3/P5/P6/P7 中部留白带仍在（P5 第 2–4 栏中部最明显，其余四版同 pattern）；SOP 未规定版面填满率，核心 round1 本身定性为「不阻塞」的版式观察，核心 round2 按原定处理接受，第 1/2/3 轮同理。本轮同理：观察，未改（非阻塞）。
- **P7 牛津年度词一句的时态（填数轮可顺带处理，不阻塞）**：P7 B2 栏写「Oxford anuncia la suya el 1 de diciembre」——建版日 11 月 30 日时 12 月 1 日未到，用现在时合理；但本期刊期 12 月 7–13 日，读者读到时公布已发生（本轮核实：2026-12-01 OUP 已公布获奖词为 `slopaganda`，四位候选词与本版所列一致）。事实本身（12 月 1 日公布、四位候选词）无误，Q112 答案（12 月 1 日）不受影响。建议填数轮若补获奖词，顺带把该句改为过去时并补 `slopaganda`；未知则保持原样。本轮不列为问题（西班牙语报刊现在时叙述近期事件属常规用法，且非事实错误）。——与核心 round2 §五、第 1/2/3 轮 §十同一定性。
- **P6 图表柱长非严格按比例**：同核心 round2 §四记录——「EL CONGRESO」176/174 两柱与「¿CUÁNDO SE SABE EL RESULTADO?」1/4/24 天三柱均为示意长度，但每柱均带数字标注，Q87 等读图题按标注数字作答，不构成错误，不列为问题。
- **TO-FILL 22 处均诚实占位、无预写**：P1 结果框 7 处、P4 赛果 3 处、P6 结果表 12 处；SVG／print 文字层／web 文字层／文本导出四处计数一致，均为 22。无预写比分／席位／得票。

---

## 十一、未验证清单

- 实时外部事实中，2026-12-03 RAE 投票结果、2026-12-07–13 刊期内赛果等尚未发生的事件未用公开网络复核——本期建版时（11 月 30 日）这些事件尚未发生，趋势池为核验依据；其结果属于填数轮／下期核对范围，不属于本轮定稿条件。已发生的年度词（Cambridge 11-18、Collins 11-03、Dictionary.com 10-25、Oxford 12-01）已于本轮用公开网络逐项复核，见 §六。
- 网站封面（cover.json／封面块／动图）不在本版校对范围内，未核验。
- 入仓、推送、Discord 投递不在本轮范围内（本轮只校对、不修构建源码、不 commit、不 push、不发 Discord；全程未取渲染锁；未改动任何版面文件）。

---

## 十二、结论

**本轮完整全量校对发现 0 个问题：定稿。** 第 3 轮的 3 项框题译文出框（P1 `Números` +9.5px、P7 `Erros comuns` +2.7px、P7 `A palavra da semana` +11.5px）已全部修复：`boxtitle_check.py` 本轮独立重跑为 **0 DEFECT**（仅 1 OBSERVE：P2 +102.5px 核心同值继承，见 §十），三处旧题串全版 0 命中，三处新标题卡片目检均收进框内；仅 P1/P7 SVG 变化，其余 6 页逐字节一致。

其余核验全部通过：C-1 两处（P1 `Los dieciseisavos, del 15 al 17.`、P4 `Los dieciseisavos son del 15 al 17 de diciembre`）逐层落地且经公开来源外部证实，旧短语 `el 16 y el 17` 全版 0 命中；Q75 答案 `jugar` 四处 intentional、`jugando` 0 命中；150 题逐题重推全部正确；西班牙语正文冻结（freeze rc=0，长删除串 128 条逐条核查无丢失）；讲解层为原生葡萄牙语，金句 8/8，范文 99 词；TO-FILL 22 处原样保留；其余机械门禁（freeze、p8 extract 150/150、p8 compare CLEAN、occlusion 0 flags、sweep 0 flags、print/web 文字层逐字节一致 48,457 字节、P8 最小字号 10.125pt、`.text.md` 重导逐字节一致）全绿；8 版逐版看图无缺陷；年度词、RAE、DLE、GTA VI、国王杯等关键事实经公开网络逐项复核无误。

---

*校对员：独立校对员（W50 西班牙语 × 葡萄牙语读者版，第 4 轮）· 2026-12-01*
*门禁日志：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-pt-proof4/`*
*报告文件：`production/2026-w50/2026-w50-es-pt/proofread-round4.md`*
