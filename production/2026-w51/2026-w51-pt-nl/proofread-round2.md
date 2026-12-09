# 独立校对 round-2 — 2026-w51-pt-nl（目标语 pt × 读者 nl）

**校对员：** 独立校对员（round-2，非构建者）
**日期：** 2026-12-08（UTC 23:4x–次日 00:0x）
**范围：** 全量一轮（SOP §8）：text.md 全文精读（1,333 行、150 题）+ 全部答案逐题复核 + 8 版渲染图目检 + 全部机械门重跑。
**Scratch：** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-pt-nl-r2-dec08/`（日志/脚本/中间件/PNG 均在此）

## 1. SHA 核对（4/4 相符，通过）

| 文件 | 大小 | sha256 | 结果 |
|---|---|---|---|
| `2026-w51-pt-nl.text.md` | 51,188 B | `5ffe25482b0cde67dcc9365c3cc02922f3662e7c5631c3788a10f8564d92aac2` | ✓ 相符 |
| `Lucerna-VOL8.pdf`（print） | 9,428,240 B | `87ef38cdb787021e472e1dcd42a70897288a6b88a7aba1b26af9357217bb1123` | ✓ 相符 |
| `Lucerna-VOL8.web.pdf` | 935,760 B | `12cc09c7822ab8042a46d015803ddf31f7febf8d866b69dd1e6ed1663bef5217` | ✓ 相符 |
| `ABSTRACT.txt` | 228 B | `d0a6976436b6842e35b8f0b3a4535272cb56d314df1e78d3e7028403c948e937` | ✓ 相符（未变） |

核心 p8 已恢复版本确认：`core-pt/svg/p8-avaliacao.svg` sha256 `aba91276bff825bb831611f54aad4929fd25d943b347f75c31d325ea6ffaa985`（与派单一致）；freeze baseline 8/8 字节一致（见 §3），核心未被本次校对改动。

## 2. 本轮指定复核项（全部独立重查）

### 2.1 德语 "Schreiben" 泄漏修复 — 确认已修，无残留
- `content8.py`：`Schreiben` 0 次；`Schrijven` 3 次（:111 标签、:112 `instr`、:139 类型判断），与派单一致。
- `text.md`、全部 8 个 SVG、print/web 双 PDF 文本：`Schreiben` 均为 0 次；`Schrijven` 在 print/web 文本中各 1 次（Q150 练习标签）。
- `FIX-LOG.md` / `FIX2-LOG.md` 内残留的 "Schreiben" 仅为缺陷记录文字，非读者可见内容。

### 2.2 荷兰语层其他泄漏 — 独立全扫，无其他泄漏
- map 207 条 DST 全扫（德语/英语词表）：命中仅为假阳性——`die` 2×（荷兰语关系代词：`de kandidaat die…`、`de Kerstman die…`）、`alle`（荷兰语 `alle kaartjes verkopen`）、`week`/`december`/`was`/`is`（荷兰语词）、`for`（P7 B2 讲解中引用的葡语动词原形 `for`）、`WHO`（荷兰语通用缩写）。
- `das`/`die` 在 `content*.py` 与 `text.md` 中逐处判定：`das` 全部为葡文核心正文（`mês das franquias`、`o Natal das Estrelas`、`das internações`、`das mortes` 等，`de+as` 缩合）；`die` 全部为荷兰语关系代词。无德语/英语/葡语指令残留。
- 全部练习类型与 `instr` 均为荷兰语：Zinnen aanvullen / Meerkeuze / Woorden combineren / Zinnen vormen / Herschrijven / Schrijven；instr：Beoordeel / Combineer de woorden / Herschrijf / Schrijven / Vul in / Zinnen vormen / Lees… / Gebruik…。无葡语 `Escreva`/`Complete`/`Escolha` 残留。
- text.md 全文德语词、英语指令词 grep：0 命中。

### 2.3 Q150 ✓ 与 Answers 区 raw key 暴露 — 确认已修，无同类问题
- 渲染出的 P8 上 Q150 ✓ 在位：PDF words 检出 `✓Modeltekst`（x=1102.8, y=1778.8）与 `150.`（x=1079.6, y=1783.0）同行；P8 PNG 目检亦见 `150. ✓ Modeltekst hieronder (100 woorden)`。
- text.md:1333 现为 `150. ✓ Modeltekst hieronder (100 woorden)` ✓。
- Answers 区 1–150 逐行核查：除 Q150（✓ 例外）外无任何多词葡语 raw key 暴露；多词键仅见于 44–46、133–140 的整句答案（本身就是答案句），其余键均为单词/字母/数字。
- text.md Answers 与新导出的 registry 逐项比对：150/150 一致（Q150 ✓ 例外）；`[级别] 类型 —` 前缀 150/150 一致。

### 2.4 P7 归属与金句
- P7 三栏 A2/B1/B2 荷兰语讲解紧贴各栏正文；ERROS COMUNS 4 条、A PALAVRA、CARTAS DOS LEITORES（葡文例句原文 + 荷兰语标签 `Voorbeeld van de redactie — geen echte brief.` + 荷兰语披露，VOL.9 carry-over）均在栏内；FRASES DA SEMANA 8/8，金句逐字与核心报一致、页码标注正确（P1/P1/P2/P3/P4/P5/P6/P7）。
- P7 下期预告（VOL.9）与核心一致：21 dec 周一 17h50 夏至、25 dec 周五圣诞、26 dec 周六 Encontro、31 dec 周四 Réveillon、1 jan 周五 11h 开奖。

### 2.5 事实与日期（`date -d` 核验）
- 全部星期核验通过：14 dec 周一、15 周二、16 周三、17 周四、18 周五、19 周六、20 周日、21 周一、25 周五、26 周六、31 周四、2027-01-01 周五、2027-01-24 周日、2026-12-06 周日、12-03 周四、11-21 周六、12-02 周三、12-09 周三、12-04 周五、12-13 周日、11-29 周日。
- 数字复核：Fuvest **8.147**（`8.747` 在源码/text.md/SVG/双 PDF 中均为 0 次）；50,4% + 49,6% = 100%；65.706 / 5.850；R$ 691；34%；€ 60,22 / € 22,42；363 mil；82 / 75 分；21 nov 周六、24 jan 2027 周日；夏至 21 dec 17h50（BRT）与 2026 年 12 月冬至时刻一致。
- 核心事实（Vingadores/Duna 日期、Mega 金额与开奖改期、Palmeiras 2×1、Flamengo 82 分、Supercopa 24 jan 2027、InfoGripe 3 dec、PJ.2.1 自 19 nov）与 FINAL 核心逐字一致，未改动。

## 3. 机械门重跑结果（全部本人重跑，非 builder 日志）

| 门 | 结果 |
|---|---|
| `gates_core.py` | 13/17 PASS；4 FAIL 与 round-1 相同，均为该门硬编码的葡文家具串（P1 VOL.8+日期、footer+页码行、top-strip gap、读者园地披露） |
| `gates_nl.py`（荷兰语复核） | **4/4 PASS**，top-strip gap 721.7px |
| `p8.py extract`（版 P8 SVG） | 150/150 |
| `p8.py extract`（核心 P8 SVG，恢复后） | 150/150 |
| `p8.py compare`（恢复后的核心为准） | **CLEAN**，missing=[]、extra=0、keydiff=[] |
| `freeze.py baseline`（核心构建副本重跑） | **8/8 SVG 字节一致**；核心 shipped SVG 跑后复核无变化 |
| `freeze.py diff` | 新增 CJK 共 3 字符，全部为 U+3000 分隔符；新增 Latin 418 串全部为荷兰语讲解层（家具/指令/注释/图注/答案简析）；删除串全部为葡文讲解层，无核心正文被删改 |
| `occlusion_audit.py`（真实跑，非 `--selftest`） | 自检阳性对照 6 类全触发；**0 flags** |
| `boxtitle_check.py` | 20 titles、228 body lines，**0 DEFECT**、0 OBSERVE |
| `spill_sweep.py` | 31 boxes、70 candidates，**0 SPILL**、70 OBSERVE |
| three-way（本人新导出 registry，分进程 stub，未混加载两版模块） | (a) registry keys vs core **150/150**（页/级别/键全同；类型差异均为葡→荷翻译：Complete→Zinnen aanvullen 等）；(b) registry vs P8 印刷键 **149/150**，仅 Q150 ✓ 例外（设计如此）；(c) key-in-article token-aware（整词匹配）**64/64，0 缺失**；(d) text.md Answers vs registry **150/150** |
| print vs web `pdftotext` | 字节一致，48,769 B（simple 与 `-layout` 均一致） |
| P8 真末行 baseline（实测） | PDF：版末行正文词 y1=1915.62pt（`116.`，y0=1905.5），核心 1918.46pt；页脚带起于 ~1958.6pt，净空 43pt，无侵入。SVG 文本节点最大 y：版 2550.6px（=1912.9pt），核心 2554.4px。P8 最小字号 10.125pt，与核心相同 |
| D2 交界（CJK↔Latin） | U+3000 分隔符在 PDF 中存活为空格跨度：`8` 末 116.2 → `ACHTSTE` 起 130.8（14.6pt 间隙）、`PORTUGEES` 末 683.3 → `TEKSTEN` 起 697.1（13.8pt 间隙）；无吃空格 |
| F1 家具 | 本版无中文家具（freeze 新增 CJK 仅 3 个 U+3000 分隔符）；家具全为荷兰语（`Pagina N van 8`、`PORTUGEES WEEKBLAD VOL.8`、`TEKSTEN IN HET PORTUGEES`、`UITLEG IN HET NEDERLANDS`），gates_nl 4/4 复核通过 |
| ABSTRACT.txt | 荷兰语单行，真实主题（bioscoop / 13e maand / Mega da Virada / Fuvest / covidgolf）+ 150 oefeningen（A2–B2）+ antwoorden op pagina 8 |

## 4. 8 版目检结论（print PDF 100dpi 渲染，逐页看过）
- **P1：** 干净。刊头、top-strip、头条、数字框、练习 1–6、日程、目录、每周一词、Washoe Theater 照片（荷兰语图注 + 出处）、两时段框、EM POUCAS PALAVRAS、QUIZ 7–10；无溢出/重叠/截断。
- **P2：** 干净。VOCÊ SABIA?、E VOCÊ?（荷兰语）、COMPRAR、PARA NÃO ERRAR、Uitleg 注释框、日程四格、练习 A–D（11–28）；无溢出。
- **P3：** 干净。Roberto Carlos 照片（荷兰语图注 + CC0 出处）、Advent 四周日框、E VOCÊ?、PALAVRAS DA MÚSICA、Uitleg 注释框、练习 A–D（29–46）；TO-FILL 占位见 §5 观察项。
- **P4：** 干净。OS NÚMEROS、E VOCÊ?、Uitleg 注释框、日程表、截稿注、练习 A–D（47–64）；无溢出。
- **P5：** 干净。O PLANO DA ESPERA、OS JOVENS EM NÚMEROS、E VOCÊ?、图书馆照片（与核心同一张图，已裁图逐像素比对一致；左侧窄条为照片本身的柱子/窗框）、Uitleg 注释框、练习 A–D（65–82）；无溢出。
- **P6：** 干净。O CAMINHO ATÉ A ALTA 时间线、LER OS NÚMEROS、50,4%/49,6% 条形图（比例正确）、O QUE OS NÚMEROS DIZEM、Uitleg 注释框、练习 A–D（83–100）；无溢出。
- **P7：** 干净（见 §2.4）。Santa 1881 插图 + 荷兰语图注；无溢出。
- **P8：** 干净。练习 A–H（113–150）、Copacabana 照片（荷兰语图注 + 出处）、RESPOSTAS 150 条全在、末行 `116.` 止于 y=1915.6pt、页脚净空 43pt；Q150 ✓ 在位。

## 5. 问题清单

### Issue 1（内容·荷兰语错误，阻塞）：Q123 答案简析动词错误
- **定位：**
  - `content8.py` 内 Q123 的 registry note（`note='Prijs hoopt niet op: gaat naar de quina.'`）
  - fan-out map 第 183 条：`"O prêmio não acumula: vai para a quina." → "Prijs hoopt niet op: gaat naar de quina."`
  - `2026-w51-pt-nl.text.md:1279`：`123. [B1] Meerkeuze — B (Prijs hoopt niet op: gaat naar de quina.)`
  - `svg/p8-avaliacao.svg` P8 答案区第 123 行、print PDF p8 与 web PDF p8 同文
- **问题：** 核心 note 为 `O prêmio não acumula: vai para a quina.`（奖金不累积，归 quina）。荷兰语“累积”作不及物动词须用反身形式 **zich ophopen**（bab.la 例句：`Ze zullen zich ophopen`、`deze stoffen zich ophopen`）。现写 `Prijs hoopt niet op` 缺了 `zich`，读作 `hopen op`（盼望得到），整句不通。十个兄弟版均译对（en `Prize does not roll over`、de `Preis akkumuliert nicht`、fr `Le prix ne s'accumule pas` 等），唯 nl 版错。
- **修复建议（最小改动）：** note 改为 `Prijs hoopt zich niet op: gaat naar de quina.`（仅插入 `zich`）；同步改 map 第 183 条；重导 text.md、重建、重渲染双 PDF；重跑 p8 compare + print/web 一致 + 本轮复核，SHA 将变，需重新核对。修复后 P8 该行长度仅 +1 词，不触发布局（同页答案区末行仍有 43pt 净空）。
- **其余 149 条答案简析已逐条读过，无同类动词错误**（registry 全扫 `hoop`/`hopen` 仅 Q123 一处）。

### 观察项（非新问题，不计入 verdict）
- **TO-FILL #1（自核心继承）：** P3 正文 `[TO-FILL: vencedores do Prêmio Multishow 2026, 9 de dezembro]`——Multishow 获奖名单在建版时未知，FINAL 核心原文如此；填数时机由 coordinator 定。本版未擅自填数，正确。

## 6. 未改动声明
本次校对只读版目录与核心（SHA 核对、文本提取、工具重跑、PNG 渲染均在本人 scratch 内完成）；除本报告 `proofread-round2.md` 外未改版目录任何文件，未碰核心、未做 git 操作、未发布。

**Verdict: NOT FINAL — 1 issue.**
