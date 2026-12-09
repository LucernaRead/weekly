# 独立校对 round-3 — 2026-w51-pt-nl（目标语 pt × 读者 nl）

**校对员：** 独立校对员（round-3，非构建者；怀疑视角）
**日期：** 2026-12-08（UTC 23:5x–次日 00:2x）
**范围：** 全量一轮（SOP §8）：text.md 全文精读（1,333 行、150 题）+ 全部答案逐题复核 + 8 版渲染图目检 + 全部机械门重跑。
**Scratch：** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-pt-nl-r3-dec08/`（日志/脚本/中间件/PNG 均在此）

## 1. SHA 核对（4/4 相符，通过）

| 文件 | 大小 | sha256 | 结果 |
|---|---|---|---|
| `2026-w51-pt-nl.text.md` | 51,193 B | `e92ce4fb671a8784b4ac50b8ba11e3cfcf60fd2f79d616a49ab22b2406e09ef2` | ✓ 相符 |
| `Lucerna-VOL8.pdf`（print） | 9,428,240 B | `f9c68d9607c3b53aa5c249832c8672221ac730c1ac526bdfd8ce9480b0aecf3e` | ✓ 相符 |
| `Lucerna-VOL8.web.pdf` | 935,754 B | `57acc5e379b6b5a489d85ecda9c7bc306a2668f452d8483932aac898e485ad87` | ✓ 相符 |
| `ABSTRACT.txt` | 228 B | `d0a6976436b6842e35b8f0b3a4535272cb56d314df1e78d3e7028403c948e937` | ✓ 相符（未变） |

核心 p8 确认：`core-pt/svg/p8-avaliacao.svg` sha256 `aba91276bff825bb831611f54aad4929fd25d943b347f75c31d325ea6ffaa985`（与 KIT §4 / 派单一致，当前磁盘文件实测；未见旧 SHA `2e39c005…`）。

## 2. 本轮指定复核项（全部独立重查）

### 2.1 Q123 荷兰语动词修复 — 确认已修，无残留
- `text.md:1279` 现为 `123. [B1] Meerkeuze — B (Prijs hoopt zich niet op: gaat naar de quina.)` ✓
- 旧串 `hoopt niet op` 在 text.md / 全部 8 个 SVG / print 全文 / web 全文 / registry notes 中均为 **0 次**（全版 grep，不只 P8）。
- P8 答案区第 123 行（print p8 文本第 520 行、web p8 同文、P8 PNG 目检）：`123. B — Prijs hoopt zich niet op: gaat naar de quina.` ✓
- Registry 新导出：Q123 note 为 `Prijs hoopt zich niet op: gaat naar de quina.` ✓

### 2.2 Q150 ✓ 与 `Schrijven`/`Schreiben` — 确认已修，同类问题全版扫过
- `text.md:1333` 现为 `150. ✓ Modeltekst hieronder (100 woorden)` ✓
- print/web P8 答案区第 150 行：`150. ✓ Modeltekst hieronder (100 woorden)` ✓（P8 PNG 目检亦见 ✓ 在位）
- `Schreiben`（德语）：content8.py / text.md / 全部 SVG / print 全文 / web 全文 / registry 均为 **0 次**（版内仅存于 FIX-LOG.md / FIX2-LOG.md 的缺陷记录文字，非读者可见内容）。
- `content8.py:111` 标签、` :112` instr、`:139` 条件均为 `Schrijven`，条件为 `== "Schrijven"` 且与 :111/:112 同步 ✓
- `Schrijven` 在 print 全文中仅 1 次（Q150 练习标签，预期）；Q150 为全版唯一的 `Schrijven` 类型题（registry：1 题）；print 全文 `✓` 共 2 处（RESPOSTAS 表头说明 + Q150），无多余 ✓。
- 模型范文实测 100 词（独立计数，standalone em-dash 不计），与 `100 woorden` 一致。

### 2.3 Q150 类同类问题 — 全版扫过，无其他 raw key 暴露
- text.md Answers 区 150 行与新导出 registry 逐项比对：**150/150 一致**（Q150 ✓ 例外为设计）。
- Answers 区除 Q150 外无任何多词葡语 raw key 暴露；多词键仅见于 44–46、133–140 的整句答案（本身就是答案句）。

### 2.4 核心继承（freeze）
- `freeze.py baseline`（核心构建副本重跑）：**8/8 SVG 字节一致**；shipped 核心 SVG 跑后复核无变化（core integrity 通过）。
- `freeze.py diff`：新增 CJK 共 3 字符，全部为 U+3000 分隔符；新增 Latin 418 串全部为荷兰语讲解层。删除串 362 条逐条读过，全部为葡文讲解层（家具/指令/注释/答案简析），无核心正文被删改。
- `freeze --strict-cjk` 不适用本版（pt-target 版，读者层荷兰语；同 pt-zh-tw 2026-12-08 裁定）。

### 2.5 F1 家具标签抽查
- 本版无中文家具标签被译掉：`三色蛾`在核心 p1 与本版 p1 各 1 次（保留原样）；新增 CJK 仅 3 个 U+3000 分隔符。
- 家具全为荷兰语（`Pagina N van 8`、`PORTUGEES WEEKBLAD VOL.8`、`TEKSTEN IN HET PORTUGEES`、`UITLEG IN HET NEDERLANDS`），gates_nl 4/4 复核通过。

### 2.6 P7 归属与金句（复核）
- P7 三栏 A2/B1/B2 荷兰语讲解紧贴各栏正文；ERROS COMUNS 4 条、A PALAVRA、CARTAS DOS LEITORES（葡文例句原文 + 荷兰语标签 `Voorbeeld van de redactie — geen echte brief.` + 荷兰语披露，VOL.9 carry-over）均在栏内；FRASES DA SEMANA 8/8，金句逐字与核心报一致、页码标注正确（P1/P1/P2/P3/P4/P5/P6/P7）。
- P7 下期预告（VOL.9）与核心一致：21 dec 周一 17h50 夏至、25 dec 周五圣诞、26 dec 周六 Encontro、31 dec 周四 Réveillon、1 jan 周五 11h 开奖。

### 2.7 事实与日期（`date -d` 独立核验）
- 全部星期核验通过：14 dec 周一、15 周二、16 周三、17 周四、18 周五、19 周六、20 周日、21 周一、25 周五、26 周六、31 周四、2027-01-01 周五、2027-01-24 周日、2026-12-06 周日、12-03 周四、11-21 周六、12-02 周三、12-09 周三、12-04 周五、12-13 周日、11-29 周日。
- 数字复核：Fuvest **8.147**（`8.747` 在源码/text.md/SVG/双 PDF 中均为 0 次）；50,4% + 49,6% = 100%；65.706 / 5.850；R$ 691；34%；€ 60,22 / € 22,42；363 mil；82 / 75 分；21 nov 周六、24 jan 2027 周日；夏至 21 dec 17h50（BRT）。
- P6 图表：50,4% 条略长于 49,6% 条，比例正确；十州名单实数 10 州 + DF。

## 3. 机械门重跑结果（全部本人重跑，非 builder 日志）

| 门 | 结果 |
|---|---|
| `gates_core.py` | 13/17 PASS；4 FAIL 与 round-1/2 相同，均为该门硬编码的葡文家具串（P1 VOL.8+日期、footer+页码行、top-strip gap、读者园地披露） |
| `gates_nl.py`（荷兰语复核） | **4/4 PASS**，top-strip gap 721.7px |
| `p8.py extract`（版 P8 SVG） | 150/150 |
| `p8.py extract`（核心 P8 SVG） | 150/150 |
| `p8.py compare`（核心为准） | **CLEAN**，missing=[]、extra=0、keydiff=[] |
| `freeze.py baseline`（核心构建副本重跑） | **8/8 SVG 字节一致**；核心 shipped SVG 跑后复核无变化 |
| `freeze.py diff` | 新增 CJK 共 3 字符，全部为 U+3000 分隔符；新增 Latin 418 串全部为荷兰语讲解层；删除串 362 条逐条读过，全部为葡文讲解层 |
| `occlusion_audit.py`（真实跑，非 `--selftest`） | 自检阳性对照 6 类全触发；**0 flags** |
| `boxtitle_check.py` | 20 titles、228 body lines，**0 DEFECT**、0 OBSERVE |
| `spill_sweep.py` | 31 boxes、70 candidates，**0 SPILL**、70 OBSERVE |
| three-way（本人新导出 registry，分进程 stub，未混加载两版模块） | (a) registry keys vs core **150/150**（页/级别/键全同；类型差异均为葡→荷翻译）；(b) registry vs P8 印刷键 **149/150**，仅 Q150 ✓ 例外（设计如此）；(c) key-in-article token-aware **74/74，0 缺失**；(d) text.md Answers vs registry **150/150**；(e) 全部 74 道 Zinnen aanvullen 逐题核对填空与答案的性数配合（见 §5 Issue 1） |
| print vs web `pdftotext` | 字节一致，48,774 B（simple 与 `-layout` 均一致） |
| P8 真末行 baseline（实测） | PDF：版末行正文词 y1=1915.62pt（`116.`，y0=1905.5），核心 1918.46pt；页脚带起于 1958.6pt，净空 43pt，无侵入。SVG 文本节点最大 y：版 2550.6px（=1912.9pt），核心 2554.4px。P8 最小字号 10.125pt，与核心相同 |
| D2 交界（CJK↔Latin） | U+3000 分隔符在 PDF 中存活为空格跨度：`8` 末 116.2 → `ACHTSTE` 起 130.8（14.6pt 间隙）、`PORTUGEES` 末 683.3 → `TEKSTEN` 起 697.1（13.8pt 间隙）；无吃空格 |
| ABSTRACT.txt | 荷兰语单行，真实主题（bioscoop / 13e maand / Mega da Virada / Fuvest / covidgolf）+ 150 oefeningen（A2–B2）+ antwoorden op pagina 8 |

注：freeze baseline 第一跑在 00:14 左右被服务重启打断（build-copy 已建、svg 为空、核心 p8 SHA 事后复核未变）；删掉未完成的 baseline 输出后完整重跑，8/8 通过。

## 4. 8 版目检结论（print PDF 100dpi 渲染，逐页看过）
- **P1：** 干净。刊头、top-strip、头条、数字框、练习 1–6、日程、目录、每周一词、Washoe Theater 照片（荷兰语图注 + 出处）、两时段框、EM POUCAS PALAVRAS、QUIZ 7–10；无溢出/重叠/截断。
- **P2：** 干净。VOCÊ SABIA?、E VOCÊ?（荷兰语）、COMPRAR、PARA NÃO ERRAR、Uitleg 注释框、日程四格、练习 A–D（11–28）；无溢出。
- **P3：** 干净。Roberto Carlos 照片（荷兰语图注 + CC0 出处）、Advent 四周日框、E VOCÊ?、PALAVRAS DA MÚSICA、Uitleg 注释框、练习 A–D（29–46）；TO-FILL 占位见 §6 观察项。
- **P4：** 干净。OS NÚMEROS、E VOCÊ?、Uitleg 注释框、日程表、截稿注、练习 A–D（47–64）；无溢出。
- **P5：** 干净。O PLANO DA ESPERA、OS JOVENS EM NÚMEROS、E VOCÊ?、图书馆照片（荷兰语图注 + CC0 出处）、Uitleg 注释框、练习 A–D（65–82）；无溢出。
- **P6：** 干净。O CAMINHO ATÉ A ALTA 时间线、LER OS NÚMEROS、50,4%/49,6% 条形图（比例正确）、O QUE OS NÚMEROS DIZEM、Uitleg 注释框、练习 A–D（83–100）；Q98 填空与答案键的性数问题见 §5 Issue 1（P6 PNG 上亦可见：`As ___ por covid-19 estão crescendo em dez estados.`）。
- **P7：** 干净（见 §2.6）。Santa 1881 插图 + 荷兰语图注；无溢出。
- **P8：** 干净（版面）。练习 A–H（113–150）、Copacabana 照片（荷兰语图注 + 出处）、RESPOSTAS 150 条全在、末行 `116.` 止于 y=1915.6pt、页脚净空 43pt；Q123 `zich` 在位、Q150 ✓ 在位；但答案区第 98 行与第 112 行有内容问题，见 §5。

## 5. 问题清单

### Issue 1（内容·答案键错误，阻塞）：Q98 答案键单数，与填空的复数限定词不合
- **定位：**
  - `content8.py` 内 Q98 的 registry（P6 D）：key=`internação`，note=`internação = een ziekenhuisopname`
  - `2026-w51-pt-nl.text.md` P6 D 练习：`As ___ por covid-19 estão crescendo em dez estados.`
  - `2026-w51-pt-nl.text.md:1229`（Answers 区第 98 行）：`98. [B2] Zinnen aanvullen — internação (internação = een ziekenhuisopname)`
  - `svg/p8-avaliacao.svg` P8 答案区第 98 行、print PDF p8 与 web PDF p8 同文：`98. internação — internação = een ziekenhuisopname`
  - 根源在核心：`core-pt/content56.py:231` 词框 `internação · linhagem · adesão · reforço`；`:234–235` `e.ex("B2", "Complete", "internação", … "As ___ por covid-19 estão crescendo em dez estados.")`；核心 P8 亦印 `98. internação`。pt-en 同版亦为 `internação`（`2026-w51-pt-en.text.md:1229`）。
- **问题：** 填空 `As ___ por covid-19 estão crescendo` 直接取自正文句 `as internações … estão crescendo em dez estados`，限定词 `As` 要求复数，正确答案只能是 **`internações`**。现印的单数 `internação` 填进去是 `As internação por covid-19 estão crescendo`——语法错误；读者若答对了 `internações`，对照答案页反而以为自己错了。
- **核查范围：** 74 道 Zinnen aanvullen 已逐题核对填空与答案的性数/人称配合——其余 73 道全部吻合（Q34–39、Q70–75、Q97、Q99–100 等名词填空均与限定词一致；Q72/Q73/Q75 的词框本身即给复数形 `convocados`/`vagas`/`portões`，与本版 P6 D 词框只给单数形的做法不一致）。唯 Q98 一处不合。
- **修复建议：** 先修核心 `core-pt/content56.py`：Q98 key 改为 `internações`（note 可保留单数词头释义 `internação = …`，先例：Q72 key `convocados`、note `convocado = …`）；P6 D 词框同步改为 `internações · linhagem · adesão · reforço`（与 P5 B 词框给确切词形的惯例一致）；核心重建重验后本版跟进改 key + 重导 text.md、重建、重渲染双 PDF；重跑 p8 compare + print/web 一致 + 本轮复核，SHA 将变，需重新核对。**注意：** 只改本版 key 会使 p8 compare 出现 keydiff（与核心不等），所以必须先修核心、再跟进本版，由 coordinator 定夺顺序。

### Issue 2（内容·答案简析术语不准，轻微）：Q112 简析把 futuro do subjuntivo 写成“toekomende tijd”
- **定位：**
  - `2026-w51-pt-nl.text.md:1257`（Answers 区第 112 行）：`112. [B2] Meerkeuze — B («quando» + toekomende tijd vraagt om «estrear»)`；P8 答案区第 112 行、print/web p8 同文。
  - 核心 note：`«quando» + futuro pede o subjuntivo «estrear»`（`futuro` 是 futuro do subjuntivo 的略写）。
  - 同组对照：Q109 note `«quando» + futuro do subjuntivo: chegar`、Q110 `«se» + futuro do subjuntivo: ganhar`、Q111 `«quem» + futuro do subjuntivo: tiver`——三条都保留了 `futuro do subjuntivo`。
- **问题：** 荷兰语 `toekomende tijd` 只是“将来时”，丢了 `do subjuntivo`（虚拟式）这个关键限定；P7 B2 栏目本身教的就是 `O FUTURO DO SUBJUNTIVO`，答案简析却把它说成普通将来时，术语错误且与同组三条不一致。答案 B 本身是对的，错的只是简析的术语。
- **修复建议（最小改动）：** note 改为 `«quando» + futuro do subjuntivo vraagt om «estrear»`（沿用 Q109–111 保留葡语术语的做法）；或荷兰语全译 `«quando» + toekomende tijd van de aanvoegende wijs vraagt om «estrear»`。同步改 map 与 registry note；重导 text.md、重建、重渲染双 PDF；重跑 p8 compare + print/web 一致 + 本轮复核，SHA 将变，需重新核对。

## 6. 观察项（非新问题，不计入 verdict）
- **TO-FILL #1（自核心继承）：** P3 正文 `[TO-FILL: vencedores do Prêmio Multishow 2026, 9 de dezembro]`——Multishow 获奖名单在建版时未知，FINAL 核心原文如此；填数时机由 coordinator 定。本版未擅自填数，正确。

## 7. 未改动声明
本次校对只读版目录与核心（SHA 核对、文本提取、工具重跑、PNG 渲染均在本人 scratch 内完成）；除本报告 `proofread-round3-independent.md` 外未改版目录任何文件，未碰核心、未做 git 操作、未发布。

**Verdict: NOT FINAL — 2 issues.**
