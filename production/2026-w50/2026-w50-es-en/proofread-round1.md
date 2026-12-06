# 校对记录 Round 1 — 2026-w50-es-en（独立校对，第 1 轮）

- 版：`2026-w50-es-en`（es 核心 × 英语读者），VOL.7，刊期 2026-12-07–2026-12-13
- 校对员：独立校对（第 1 轮），2026-12-01 UTC
- 校对对象：`production/2026-w50/2026-w50-es-en/`（8 SVG + print/web PDF + `.text.md` + 构建源码）
- 依据：SOP 全文（本地版 commit 1462daca；git fetch 隧道断，以本地版为准）；es 核心 round3 零问题定稿，西班牙语正文以 freeze 冻结核验为准
- 红线遵守：只读核查，未改任何版文件；未跑 insert.py、未 commit、未 push、未发 Discord；未重渲染、未取锁；临时文件均在 `hidden_files/w50/scratch-es-en-proof1/`，未用 /tmp

## 结论：未定稿 — 1 个问题（B 级，版式）

全量校对查出 **1 个问题**：P1 顶栏横幅西语口号与英语注释无间距相撞（见 §1）。其余全部通过。
按 SOP §8「一整轮全量校对零问题才算定稿」，本版**未定稿**；修后须重渲染并从头再做一轮全量校对。

## 1. 问题清单

### B-1（版式，P1 顶栏横幅：西语口号与英语注释相撞）

- 现象：P1 顶栏绿底横幅内，西语口号 `¡EL RESULTADO OFICIAL LLEGA ESTA SEMANA!` 与右侧英语注释
  `COUNT WEEK　RESULT TO FOLLOW` 同基线、无分隔，视觉上连成一串 `SEMANA!COUNT WEEK`。
  3× 放大裁图（`scratch-es-en-proof1/p1-junction-zoom.png`）可见 `!` 的点与 `C` 几乎相接。
- 实测：SVG 内口号 `x=118.0`、46pt/700；`COUNT WEEK` `x=1307.1`、27pt/700。
  Newsreader SemiBold 实测口号宽 1175.4px，口号右缘 ≈1293，离 `COUNT WEEK` 左缘仅约 14px
 （版宽 1950px，46pt 字号下约 0.3 倍字高）；`RESULT TO FOLLOW` 另起节点 `x=1536.5`。
- 对照：核心同位置中文注释 `正式计票周　结果待填` 起于 `x=1562.0`，与口号间隔约 270px，泾渭分明；
  de 版同类注释 `ZÄHLWOCHE` 起于 `x=1352.2`，间距亦明显大于 en 版。en 版为四版中最紧。
- 定性：字形未重叠（occlusion 0 flags，sweep 0 flags），文字均可读，属版式瑕疵而非文字错误；
  但在头版最显眼横幅处，两种语言连读成串，读者第一眼即见。建议：英语注释右移 / 缩短 /
  移至第二行其一，修后重渲染复验。
- 证据：`cards/p1-portada.png` 全版目检 + `p1-banner-zoom.png` 横幅放大 + SVG 坐标实测。

## 2. Q75 专项核查（五处，均已改 jugar）

任务书列五处中，`registry.json` 在 es-en（A 组）目录内不存在——A 组 7 版（de/en/fr/it/ko/zh-cn/zh-tw）
均无此文件，只有 B 组 4 版（ja/nl/pt/ru）有；A 组登记表即构建源码 `content56.py`。五处核查如下，
另以 B 组 ja 版 `registry.json` 为旁证：

| 处 | 结果 |
|---|---|
| P8 卡片（`svg/p8-ejercicios.svg`） | `75. jugar — dejar de + infinitivo`，`jugando` 0 命中 ✓ |
| print 文字层（`La-Lucerna-VOL7-es-en.pdf`） | `jugar` 4 处、`jugando` 0 命中；SHA 与 KIT 一致 `bacf2657…` ✓ |
| web 文字层（`La-Lucerna-VOL7-es-en-web.pdf`） | `jugar` 4 处、`jugando` 0 命中；与 print 逐字一致 ✓ |
| `.text.md`（行 1940） | `75. jugar — dejar de + infinitivo`；全文件 `jugar` 4 处、`jugando` 0 命中 ✓ |
| 登记源 `content56.py:90-91` | `key="jugar"`, `note="dejar de + infinitivo"`；题干 `La gente no deja de ___ a GTA VI. (jugar)` ✓ |
| 旁证：ja 版 `registry.json` Q75 | `key: jugar`, `note: dejar de + 不定詞`，与 en 版一致 ✓ |
| 题头桥接句（P5，`svg/p5-juventud.svg` + `.text.md` 行 1031） | 全文在位：`Complete the sentences with the gerund (-ando / -iendo). Note that dejar de takes the infinitive.`——即「用动名词补全、注意 dejar de 后接不定式」，与 Q75 的不定式答案自洽（该节为动名词填空，Q75 是 dejar de 例外，桥接句已明示）✓ |
| 全版 SVG `jugando` | 8 版合计 0 命中 ✓ |

## 3. 150 题逐题独立重推（登记表 AST 抽取 + P8 印刷答案逐项比对）

- 方法：AST 静态抽取 `content*.py` 全部 `e.ex()` / `match_set()` 登记（150 条，`scratch-es-en-proof1/registry-en.txt`），
  逐题对照正文/图表重推；再把 P8 印刷答案（SVG 文本节点拼接）与登记表逐项比对。
- 结果：150/150 答案正确；P8 印刷键与登记表逐项一致（拼接比对仅 Q150 为登记占位键，印刷为 `✓ See the model text…`，属预期）；
  配对题字母-释义全部正确（Q25–28：c/a/b/d；Q52–55：b/d/a/c；Q141–144：b/c/d/a）。
- 逐类复核要点：
  - 日期填空 Q1–6、11–15：7 / 23 / 16 / 22 / 350 / 176；7 / 8 / 3 / 31 / diciembre——与正文一致。
  - 现在完成时 Q16–20、60–64、101–103：he votado / has viajado / hemos visto / ha encendido / han comprado；
    ha sumado / ha ganado / ha empezado / ha enfrentado / ha terminado——变位与主语数一致（Barcelona/Madrid 单数用 ha）。
  - 比较级 Q56–59：más importante / muchísimos / peor / mejor——性数配合正确（la peor/mejor noticia）。
  - 动名词 Q75–78：jugar（dejar de + 不定式例外）/ estudiando / cantando / viajando——正确。
  - P6 图表读数 Q83–96：176 / 350 / pactar / 4 天 / 24 天（11-29→12-23 实算 24 天）/ 官方数据有来源 /
    周日 29 日 20:00 / 省级 D'Hondt / 3% / provisional / 68.2% / 高约 15 点 / 稳定有雾 / 8–16 日——与正文、图表一致。
  - P7 Q101–112：he votado / has viajado / hemos visto / visto / belén / villancico / alumbrado / un puesto /
    human / mogging / arancel / 12 月 1 日——与 P7 专栏一致；Q104 干扰项 Verado/Vido 均为非词，可用。
  - P8 Q113–120 完形、Q121–128 常识、Q129–132 阅读（Lucía 周日上午投票、Diego 周一 puente、两人均按日期读结果、
    最佳标题 «Dos ciudades, un puente»——与 P8 阅读短文逐句核对一致）、Q133–136 造句、Q137–140 翻译
    （Q139 `escrutinio general = general count`、Q140 `tener que = must`）、Q141–144 配对、Q145–149 对话
    （décimo / cuesta / 22 / mercado / cierra）、Q150 写作（80–100 词）——全部正确。
  - 范文 99 词：实数 `len(split()) == 99` ✓；内容点（周一 7 puente、周二 8 Inmaculada、周五 11 第 16 轮开赛、
    周日 13 第三支蜡烛、周二 22 El Gordo）与正文一致。
  - 级别分布：A2 47 / B1 75 / B2 28；按版 P1 10、P2–P6 各 18、P7 12、P8 38；与 KIT 一致。

## 4. 逐版精读（`.text.md` 全文 1940 行 + 8 张卡片目检）

- P1：头条、五要点、目录（Pág. 2–8 与版序一致）、本周词、快讯、QUIZ Q7–10 均与正文一致；
  选民数 38,728,356 = 35,958,711 + 2,769,645 加法已验；「UNA SEMANA, TRES CITAS」三事日期星期均对。
  除 §1 横幅问题外无溢出/重叠。
- P2：九自治区 + 梅利利亚挪假至周一 7 日、其余地区周一上班、周二 8 日全国假、Navarra 周四 3 日——
  两栏（正文与「EL PUENTE, COMUNIDAD A COMUNIDAD」表）一致；马德里灯光 11-21、约 37 米、22.2 米、
  482.90 欧元 / 31% 用 AI（趋势池 T-12：Sensormatic «Navidad 2026»，有来源）均有据；
  词汇注释 el puente / trasladar / laborable / la Inmaculada 均真实出现于正文。卡片干净。
- P3：将临期（11-29 周日开始、12-6 第二支、12-13 第三支）、RAE 12-3 周四投票、三分之二票、
  DLE 10-30 发布 99,990 条 / 约 209,000 义项、Grijelmo 12-13 就座、电影 12-4 / 12-11 两档期、
  El Gordo 12-22 9:00、400,000 欧元（扣 20% 后 328,000 净额：仅对超 40,000 部分扣税，算式已验）、
  2,870M / 205 系列 / 100,000 号码 / 1,807 奖——与趋势池一致；照片署名 Charles Clifford 1853、PD、
  出处 Wikimedia Commons 齐全；注释 la vela / la corona / el belén / el sillón / el estreno 均出自正文。
- P4：第 16 轮 10 场赛程表（日期、时间、主客队）与 KIT §2 逐场核对一致；欧冠第 6 轮 12-8/9 五场
  （Villarreal–Sabah、Barça–City、Betis–Como、Arsenal–Madrid、PSV–Atlético）与趋势池 T-09 一致；
  皇马第 5 轮后唯一全胜 15 分第一、巴萨第四 12 分一致；国王杯第 2 轮 12-01–03、28 场单场淘汰、
  32 强 12-16–17 含 4 支超级杯队一致（抽签日未核实、正文未写，处理正确）；
  注释 la jornada / la fase liga / el pleno de victorias / la eliminatoria / el modesto 均出自正文。
  Q63 题面 Sestao–Villarreal 配对见趋势池 T-10（第 2 轮对阵表），有据。
- P5：GTA VI 11-19 发售、三周后仍居首、#gta6 103.8M 领先 #huelga 96.6M 与 #mercadona 85.3M、
  Cocoteo FM（Bad Bunny + RaiNao）、Rosalía «Candy» / Judeline «Besito» / Bb trickz «Malvada»、
  «GTA 6 Car Wash» 模板 11-14 起、12 月考试季——与趋势池一致；注释 la emisora / la plantilla /
  el lavado de coches / repasar / el modo estudio 均出自正文。桥接句与 Q75 见 §2。
- P6：时间线 11-29 → 12-23（ reclamaciones 12-04–08、9 日裁决、proclamación 12-08–16、
  新议会 12-23 10:00 成立、1 月国王磋商）与 P1 一致；「Sánchez 致电 Feijóo 祝贺胜利」与 KIT §6
  一致性要求一致（填数时胜者须填 PP/Feijóo）；68.2% / 高约 15 点 / AEMET 稳定偏暖多雾少雨一致；
  350 席图 176/174 加法正确；1/4/24 天日历图正确。TO-FILL 12 处原样（见 §5）。
- P7：A2 现在完成时（he + 过去分词，he 后不接原形）、易错四例（he votar / la puente / diciembre 7 /
  cuando + 将来虚拟式→sepa）纠正均正确；B1 圣诞五词 + 三动词正确，「la pista abre el 13 de diciembre」
  有趋势池来源（T-04：Cibeles 冰场 12-13–01-06，核心 round3 已核）；B2 年度词 human / mogging / maxxing /
  Oxford 12-01 四候选 / FundéuRAE 2025 arancel（12-17）/ 2026 日期未写——与 KIT 一致；
  本周词 el décimo 正确；读者园地 Marta 示例信 + 双语披露（无真实来信、承诺顺延 VOL.8）齐全；
  本周金句 8 条逐字核对：每句在 P1–P6 正文出现 1 次、P7 出现 1 次，英译准确（见 §6）。
  下期预告 VOL.8（El Gordo、街头圣诞、读者来信、欧冠、年终电影）与 KIT 一致。
- P8：A–H 八组题面与登记表一致；答案区 150 条按版排列（P1 1–10、P2 11–28、P3 29–46、P4 47–64、
  P5 65–82、P6 83–100、P7 101–112、P8 113–150），每题一句英语简析；范文 99 词；天鹅钢笔图
  PD 署名齐全。答案区末行距页脚有余量，无压页脚。
- 英语讲解层：全部题干、题型名、注释、桥接句、P8 简析逐项读过，无拼写/语法错；英译与西语正文一致，
  未引入正文外事实；未见中文残留（SVG 内 CJK 仅 P1 蛾标 `<title>Lucerna 三色蛾</title>` 不可见元数据 +
  U+3000 表格分隔符 8 个，见 §5）。
- 刊头/页脚：VOL.7（台账 `production/volumes.json`：2026-W50=7）✓；刊期 `SEMANA DEL 7 AL 13 DE DICIEMBRE DE 2026` ✓；
  8 版页脚 `Page N of 8` 齐全；`ABSTRACT.txt` 英语单行、无 ASCII 双引号、含刊名/目标语/分级/题数，事实取自本期 ✓。

## 5. 日期星期核验（`date -d`，Europe/Madrid）

2026-11-19 周四、11-21 周六、11-26 周四、11-27 周五、11-29 周日、11-30 周一、12-01 周二、
12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、
12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-16 周三、12-17 周四、
12-22 周二、12-23 周三、10-30 周五——与版内全部星期表述一致，零不符。

## 6. 本周金句逐字核对（P7「FRASES DE LA SEMANA」，SOP §4：须摘自本期文章）

1. «El escrutinio general es del 4 al 7 de diciembre.»（P1）✓
2. «Las nuevas Cortes se constituyen el 23 de diciembre.»（P1）✓
3. «El martes 8 es festivo en toda España.»（P2）✓
4. «El mercado de la Plaza Mayor abre hasta el 31 de diciembre.»（P2）✓
5. «La tercera vela se enciende el domingo 13 de diciembre.»（P3）✓
6. «La jornada 16 se juega del viernes 11 al lunes 14 de diciembre.»（P4）✓
7. «GTA VI salió el 19 de noviembre de 2026.»（P5）✓
8. «Leer un resultado es leer también su fecha.»（P6）✓
英译 8 条逐条核对准确；页码标注（Página 1/1/2/2/3/4/5/6）正确。

## 7. 机械门禁（独立重跑，2026-12-01）

| 门禁 | 结果 |
|---|---|
| `tools/freeze.py diff`（core-es SVG vs 本版 SVG） | rc=0；新增拉丁串 427 条（英语讲解 + 答案注释，预期内）；新增 CJK 8 个，全为 U+3000 表格分隔符；西班牙语正文冻结 ✓ |
| `tools/p8.py extract`（本版 P8，total 150） | 150/150 ✓ |
| `tools/p8.py compare`（fix3 核心 P8 vs 本版 P8，total 150） | **CLEAN**，missing=[]、extra=[]、keydiff=[137, 138]（翻译题注释按读者语重定向，预期差异，与 B 组同值）✓ |
| `tools/occlusion_audit.py`（本版 svg/） | 自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** ✓ |
| 栏头出框扫查（`sweep_text_overflow_proof1.py`，右缘 >1890 或 y>2690） | en 版 **0 flags**（同脚本顺带 de/fr/it 亦 0 flags）✓ |
| print/web PDF 文字层 | `pdftotext` 各 47900 字节，逐字 diff 0 行 ✓ |
| P8 答案最小字号（PyMuPDF，P8 y>900 区） | 10.125 pt ≥ SOP §1.1 下限 9.75 pt ✓ |
| TO-FILL 22 处原样 | SVG 22 处（P1 7、P4 3、P6 12）= `.text.md` 22 处 = print 22 处 = web 22 处，四处一致 ✓ |
| print SHA | `bacf2657f6aa1da449ceafc3cbb40f3f7275be788285383095a57f670ddba445`，与 KIT §9 一致 ✓ |
| web SHA / `.text.md` SHA | `d713ac79…` / `6100b540…`，与 KIT §9 一致 ✓ |
| SVG SHA | 8 张与 KIT §9 逐一一致（p1 f437fd04…、p2 26926e52…、p3 688f2d2f…、p4 022c0f79…、p5 5ea09f5c…、p6 db0d74ee…、p7 fc3a4c31…、p8 eb75d6d6…）✓ |

注：freeze baseline（核心 8/8 复现）未重跑——属核心重渲染，超出本轮收尾范围（KIT §10 同注）；
p8 compare 已对 fix3 实测核心 P8 做对照，extract 150/150。

## 8. 门禁日志与工作文件

- 本轮门禁日志：`hidden_files/w50/scratch-es-en-proof1/`（`freeze-diff-en.log`、`p8-extract-en.json`、
  `p8-compare-en.json`、`p8-compare-en.log`、`occlusion-en.json`、`occlusion-en.log`、`sweep-proof1.log`、
  `print.txt`、`web.txt`、`print-web.diff`、`registry-en.txt`、`p8-vs-registry.json`、
  `p1-banner-zoom.png`、`p1-junction-zoom.png`、`extract_registry.py`、`sweep_text_overflow_proof1.py`）
- 未做：未改任何版文件；未跑 insert.py、未 commit、未 push、未发 Discord；`production/volumes.json` 未动；核心文件未动。

## 9. 后续

修 B-1（P1 横幅间距）后，按 SOP §8 循环规则整期重渲染并从头再做一轮全量校对，直至一整轮零问题方可定稿。
