# 独立校对 round-4 — 2026-w51-pt-nl（目标语 pt × 读者 nl）

**校对员：** 独立校对员（round-4，非构建者；怀疑视角）
**日期：** 2026-12-09（UTC 01:0x–01:3x）
**范围：** 全量一轮（SOP §8）：text.md 全文精读（1,333 行、150 题）+ 全部答案逐题复核 + 8 版渲染图目检 + 全部机械门重跑 + FIX3 三项指定复核。
**Scratch：** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-pt-nl-r4-dec08/`（日志/脚本/中间件/PNG 均在此）

## 1. SHA 核对（4/4 相符，通过）

| 文件 | 大小 | sha256 | 结果 |
|---|---|---|---|
| `2026-w51-pt-nl.text.md` | 51,201 B | `6cdecb8f551223278c117d278e73b2fe2deddcf047ec06107d964ec986a4d937` | ✓ 相符 |
| `Lucerna-VOL8.pdf`（print） | 9,428,238 B | `5b9931684a167f2d6e66d3c7430bc47480ef91e81caceda2ae29ea569383c61c` | ✓ 相符 |
| `Lucerna-VOL8.web.pdf` | 935,741 B | `3cc3aee389af946f4a605b82b4e1b313cd2f9f7b9f4ed3aee96602b99bc6ab6c` | ✓ 相符 |
| `ABSTRACT.txt` | 228 B | `d0a6976436b6842e35b8f0b3a4535272cb56d314df1e78d3e7028403c948e937` | ✓ 相符（未变） |

核心 p8 确认：`core-pt/svg/p8-avaliacao.svg` sha256 `aba91276bff825bb831611f54aad4929fd25d943b347f75c31d325ea6ffaa985`（与 R3 / FIX3-LOG 一致，当前磁盘文件实测；freeze baseline 前后复核无变化）。

## 2. FIX3 三项指定复核（全部独立重查）

### 2.1 Q98 答案键单数 → 复数 — 确认已修，无残留
- `text.md:1229` 现为 `98. [B2] Zinnen aanvullen — internações (internações = een ziekenhuisopname)` ✓
- print/web P8 答案区第 98 行：`98. internações — internações = een ziekenhuisopname`（双 PDF 全文 grep 各 1 次；P8 高清裁切图目检亦见复数在位）✓
- 旧串 `98. internação — internação` 在 text.md / 全部 8 个 SVG / print 全文 / web 全文 / registry 中均为 **0 次** ✓
- 填空 `As ___ por covid-19 estão crescendo em dez estados.` 与复数键一致；正文句 `as internações … estão crescendo em dez estados` 一致 ✓
- 词框 `internação · linhagem · adesão · reforço`（`text.md:669`）与 gloss 行 `:773` 按设计保留单数引用形，未动 ✓

### 2.2 Q112 答案简析术语 — 确认已修
- `text.md:1257` 现为 `112. [B2] Meerkeuze — B («quando» + futuro do subjuntivo vraagt om «estrear»)` ✓
- print/web P8 答案区第 112 行同文，各 1 次；P8 高清裁切图目检在位 ✓
- 旧串 `toekomende tijd vraagt` 在 text.md / 全部 SVG / 双 PDF 全文均为 **0 次** ✓
- 与同组 Q109–Q111 一致（均保留 `futuro do subjuntivo`）✓

### 2.3 P4 strip 两个比赛日期 — 本人用全新网络检索独立核实通过
- `text.md` strip 现为 7 行、严格按时间顺序：`Sáb 21.11` Palmeiras–Flamengo；`Qua 02.12` Flamengo–Chapecoense；`Qua 02.12` **Grêmio 1 × 0 Mirassol**；`Sáb 05.12` Braga/Porto；`Sáb 05.12` **Benfica 4 × 0 Nacional**；`Dom 06.12` Palmeiras–Grêmio；`Dom 24.01` Supercopa ✓
- 计数：`Qua 02.12` ×2、`Sáb 05.12` ×2、`Dom 06.12` ×1（text.md、P4 SVG、双 PDF 全文一致）；其余 5 行与 R3 逐字节相同 ✓
- **Benfica–Nacional（Sáb 05.12）独立核实：** Sky Sports 直播页 `05.12.2026`（CD Nacional 0, Benfica 4）；sportmetrics.org「Kick-off Saturday 5 December 2026, 15:30 UTC · Nacional 0–4 Benfica」，Primeira Liga matchday 13；Wikipedia 2026–27 S.L. Benfica season「5 December 2026 · Nacional 0–4 Benfica」；OneFootball 2026-12-05 报道 Pavlidis 帽子戏法。`date -d`：2026-12-05 = Saturday ✓
- **Grêmio–Mirassol（Qua 02.12）独立核实：** Sportradar「Matchday 38 on Wednesday, 2 December 2026 · Winner: Gremio 1-0」；OneFootball「beat Mirassol 1-0 on Wednesday」（2026-12-03 报道，38 轮收官）；FIFA 比赛中心「Regular Season · 02 Dec 2026 · Grêmio 1 · 0 Mirassol」；pitchlabstats「Grêmio won 1–0 … on Wednesday 2 December」。开球为当地时间 21:30 BRT（UTC 12 月 3 日 00:30），strip 用当地日期，`Qua 02.12` 正确。`date -d`：2026-12-02 = Wednesday ✓
- P4 正文无需改动：`Na jornada do fim de semana de 5 e 6 de dezembro … o Benfica goleou o Nacional por 4 a 0` 仍为真（周六 5 日）；Grêmio 句无日期；strip 注「os jogos de novembro e de 2 de dezembro já tinham acontecido」与新日期一致 ✓

### 2.4 Q150 / Schrijven — 确认无回归
- `text.md:1333` 仍为 `150. ✓ Modeltekst hieronder (100 woorden)` ✓；print/web P8 第 150 行同文，各 1 次 ✓
- 模型范文独立重数：**100 词**（standalone em-dash 不计；与 R3 独立计数一致）✓
- `content8.py:139` 仍为 `== "Schrijven"`，与 `:111`/`:112` 同步 ✓
- `Schreiben`（德语）：text.md / 全部 SVG / 双 PDF 全文均为 **0 次** ✓；`Schrijven` 在双 PDF 全文中各仅 1 次（Q150 练习标签）✓；`✓` 在 print 全文中共 2 处（RESPOSTAS 表头说明 + Q150）✓
- Q123 `text.md:1279` 仍为 `123. [B1] Meerkeuze — B (Prijs hoopt zich niet op: gaat naar de quina.)`，双 PDF 各 1 次 ✓

## 3. 全量 150-key token-aware key-in-article 检查（本人新写脚本，非 fix agent 的 check (c)）

**FLAG 已处理：** fix agent 的 three-way check (c) 只覆盖了 64 个 Zinnen-aanvullen 键、且在全 text.md（含 Answers 区）里搜——每个键在自己的答案行里必然出现，是 vacuous 的。本轮重写了检查（`key_in_article_r4.py`，registry 由本人新导出 `registry-r4.json`，150 条）：

- 语料 = 仅文章正文：text.md 在 `## Answers` 之前、再去掉全部 `EXERCISE:`/`MATCH:` 题干行（题干含选项，不能算作 grounding）与 RESPOSTAS 表头。
- 每个键的待查内容：词/词组/整句键 → 其 tokens；Meerkeuze 字母键 → 从 text.md 对应题干解析出的被选选项文本；Woorden combineren 字母键 → note 的葡语词头；Waar of niet waar → 题干陈述的 content tokens；Q150 → 模型范文词数（另计）。
- 匹配：整词、大小写/重音不敏感；停用词跳过；每处缺失逐条打印以便人工裁定。

**结果：149 项受查（Q150 除外），134 项 tokens 全数在正文中，15 项有缺失 token，逐一人工裁定后全部为合法形态/转述，无一为内容缺失：**

| 缺失项 | 裁定 |
|---|---|
| Q16 `compara`、Q18 `recebemos`、Q40 `anunciaram` | 动词变位形；不定式/词干在正文中（`compare`/`receber`/`anunciar`） |
| Q76/77 `sairá`、Q78 `sairão`、Q79 `começará`、Q140 `começará` | 将来时；现在时形在正文中（`sai`/`saem`/`começa`） |
| Q48 `títulos`、Q126 `velas` | 复数形；单数 `título`/`vela` 在正文中 |
| Q112/Q138 `estrear` | 不定式；`estreia` 遍布正文 |
| Q130 `confere` | 现在时；过去时 `conferiu` 在 P8 C 节正文 |
| Q128 `desenhista` | `desenho` 的施事名词；正文「Thomas Nast, no desenho da página 7」+ 通识识别 |
| Q81 `faltou` | 假陈述的转述词（「para todo mundo que faltou」）；正文限定「só para quem teve o pedido aprovado」可证其为假 |

- **Answers 区 vs registry：150/150 一致**（Q150 的 ✓ 形式为例外，属设计；其余 149 行 key/note/级别/类型逐项比对，0 不符）。
- **Registry vs core registry：keydiff = [98] 仅一项**（deliberate，见 §5）。其余 149 项 page/level/key 全同。
- 全部 74 道 Zinnen aanvullen 已在逐题精读中核对填空与答案的性数/人称配合（Q98 修复后全数吻合）；其余 76 题的答案亦逐题对题面、原文、图表复核（见 §6）。

## 4. 机械门重跑结果（全部本人重跑，非 builder 日志）

| 门 | 结果 |
|---|---|
| `gates_core.py` | 13/17 PASS；4 FAIL 与 R1/R2/R3 相同，均为该门硬编码的葡文家具串（P1 VOL.8+日期、footer+页码行、top-strip gap、读者园地披露）——荷兰语等价项见下行 |
| `gates_nl.py`（荷兰语复核，本人 scratch 内重跑） | **4/4 PASS**，top-strip gap 721.7px |
| `p8.py extract`（版 P8 SVG） | 150/150 |
| `p8.py extract`（核心 P8 SVG） | 150/150 |
| `p8.py compare`（核心为准） | **CLEAN**，missing=[]、extra=0、keydiff=[98]（deliberate，见 §5） |
| `freeze.py baseline`（核心构建副本重跑） | **8/8 SVG 字节一致**；核心 shipped SVG 跑后复核无变化（p8 SHA 前后均为 `aba91276…`） |
| `freeze.py diff` | 新增 CJK 共 3 字符，全部为 U+3000 分隔符（p1 ×2、p8 ×1，与 R3 相同）；新增 Latin 420 串（R3：418；+2 = strip 两日期）；与 R3 的 diff 逐页比对：除 p4（+33/−33 vs +31/−31，delta 恰为 `Qua 02.12`/`Sáb 05.12` 各 +1、`Dom 06.12` −2）与 p8（新增两条修正后的答案行、去掉两条旧行）外，其余 6 页 added/removed 与 R3 逐字相同。删除串全部为葡文讲解层（R3 已逐条读过；本轮 delta 仅上述两处） |
| `occlusion_audit.py`（真实跑，非 `--selftest`） | 自检阳性对照 6 类全触发；**0 flags** |
| `boxtitle_check.py` | 20 titles、228 body lines，**0 DEFECT**、0 OBSERVE |
| `spill_sweep.py` | 31 boxes、70 candidates，**0 SPILL**、70 OBSERVE（与 R3 相同；OBSERVE 均为相邻正文，非溢出，目检确认） |
| print vs web `pdftotext` | 字节一致，48,782 B（simple 与 `-layout` 均一致）；两 PDF 各 **8 页**，1462.5×2025 pt |
| P8 真末行 baseline（实测） | PDF：版末行正文词 bbox y1=1915.62pt（`116. A — Palmeiras vijfvoudig bekerwinnaar: 5 titels.`，y0=1905.50，字号 10.125pt，与核心相同）；页脚带起于 1958.63pt，净空 **43.0pt**，无侵入。SVG 文本节点最大 y（正文）：2550.6px（=1912.9pt，与 R3 一致；2624px 为页脚基线，豁免） |
| D2 交界（CJK↔Latin） | U+3000 分隔符在 PDF 中存活为空格跨度：`8` 末 116.2 → `ACHTSTE` 起 130.8（14.6pt 间隙）、`PORTUGEES` 末 683.3 → `TEKSTEN` 起 697.1（13.8pt 间隙）；无吃空格 |
| ABSTRACT.txt | 荷兰语单行，真实主题（bioscoop / 13e maand / Mega da Virada / Fuvest / covidgolf）+ 150 oefeningen（A2–B2）+ antwoorden op pagina 8 + 刊期 14–20 december 2026 |

## 5. Deliberate deviation — p8 compare keydiff=[98]（预期内，接受）

- `p8.py compare` 显示 keydiff=[98]，是 FIX1 的 in-map 修正（本版 key `internações` 纠正核心的单数 `internação`，与该填空的复数限定词 `As … estão` 一致），与 FIX3-LOG 记载一致；noted set 仍为 150/150，双方无缺无多。
- 本轮独立确认：核心 `content56.py:234` 仍为单数（核心未动，符合 parent 裁定）；其他 pt 版/核心是否跟进修正为 PARENT 定夺，不属本版问题。

## 6. 全文精读与答案逐题复核（摘要）

- **150 题全部逐题复核**（题面 ↔ 原文/图表 ↔ 答案）：P1 1–10、P2 11–28、P3 29–46、P4 47–64、P5 65–82、P6 83–100、P7 101–112、P8 113–150；编号连续无缺重，级别徽章与题面一致，目录页码（Pág. 2–8）与各版栏目对应。
- **事实与日期（`date -d` 独立核验，America/Sao_Paulo）：** 14 周一、15 周二、16 周三、17 周四、18 周五、19 周六、20 周日、21 周一、25 周五、26 周六、31 周四、2027-01-01 周五、2027-01-24 周日、12-06 周日、12-03 周四、11-21 周六、12-02 周三、12-09 周三、12-04 周五、12-13 周日、11-29 周日、11-30 周一、12-07 周一、12-05 周六——全部与文中星期说法一致。
- **数字复核：** Fuvest 8.147（`8.747` 全版 0 次）；50,4% + 49,6% = 100%；65.706 / 5.850；R$ 691；34%；€ 60,22 / € 22,42；82 / 75 分；21 nov 周六、24 jan 2027 周日；夏至 21 dec 17h50；P6 图表 50,4% 条略长于 49,6% 条，比例正确；十州名单实数 10 州 + DF。
- **P7 归属与金句：** 三栏 A2/B1/B2 荷兰语讲解紧贴各栏正文；ERROS COMUNS 4 条、A PALAVRA、CARTAS DOS LEITORES（葡文例句原文 + 荷兰语标签 `Voorbeeld van de redactie — geen echte brief.` + 荷兰语披露，VOL.9 carry-over）均在栏内；FRASES DA SEMANA 8/8，金句逐字与核心报一致、页码标注正确（P1/P1/P2/P3/P4/P5/P6/P7）；下期预告（VOL.9）与核心一致。
- **家具：** 无中文家具标签被译掉（`三色蛾`在核心 p1 与本版 p1 各 1 次，保留原样）；新增 CJK 仅 3 个 U+3000 分隔符；家具全为荷兰语（`Pagina N van 8`、`PORTUGEES WEEKBLAD VOL.8`、`TEKSTEN IN HET PORTUGEES`、`UITLEG IN HET NEDERLANDS`），gates_nl 4/4 复核通过。

## 7. 8 版目检结论（print PDF 100dpi 渲染，逐页看过；P4 strip 与 P8 答案区另有 150dpi 裁切图）
- **P1：** 干净。刊头、top-strip、头条、数字框、练习 1–6、日程、目录、每周一词、Washoe Theater 照片（荷兰语图注 + 出处）、两时段框、EM POUCAS PALAVRAS、QUIZ 7–10；无溢出/重叠/截断。
- **P2：** 干净。VOCÊ SABIA?、E VOCÊ?（荷兰语）、COMPRAR、PARA NÃO ERRAR、Uitleg 注释框、日程四格、练习 11–28；无溢出。
- **P3：** 干净。Roberto Carlos 照片（荷兰语图注 + CC0 出处）、Advent 四周日框、E VOCÊ?、PALAVRAS DA MÚSICA、Uitleg 注释框、练习 29–46；TO-FILL 占位见 §8 观察项。
- **P4：** 干净。OS NÚMEROS、E VOCÊ?、Uitleg 注释框、练习 47–64；**strip 7 行按时间顺序、两修正日期在位、无溢出**（150dpi 裁切图已看）；press-time 注与 strip 新日期一致。
- **P5：** 干净。O PLANO DA ESPERA、OS JOVENS EM NÚMEROS、E VOCÊ?、图书馆照片（荷兰语图注 + CC0 出处）、Uitleg 注释框、练习 65–82；无溢出。
- **P6：** 干净。O CAMINHO ATÉ A ALTA 时间线、LER OS NÚMEROS、50,4%/49,6% 条形图（比例正确）、O QUE OS NÚMEROS DIZEM、Uitleg 注释框、练习 83–100；Q98 填空 `As ___ por covid-19 estão crescendo em dez estados.` 与复数答案键一致。
- **P7：** 干净（见 §6）。Santa 1881 插图 + 荷兰语图注；无溢出。
- **P8：** 干净。练习 A–H（113–150）、Copacabana 照片（荷兰语图注 + 出处）、RESPOSTAS 150 条全在、末行 `116.` 止于 y=1915.62pt、页脚净空 43.0pt；Q98/Q112/Q123/Q150 在 150dpi 答案区裁切图上逐行确认正确、一行一条、邻行未变。

## 8. 观察项（非新问题，不计入 verdict）
- **TO-FILL #1（自核心继承）：** P3 正文 `[TO-FILL: vencedores do Prêmio Multishow 2026, 9 de dezembro]`——Multishow 获奖名单在建版时未知（本版 12 月 7 日截稿，颁奖 12 月 9 日），FINAL 核心原文如此；填数时机由 coordinator 定。本版未擅自填数，正确。

## 9. 未改动声明
本次校对只读版目录与核心（SHA 核对、文本提取、工具重跑、PNG 渲染均在本人 scratch 内完成）；除本报告 `proofread-round4-independent.md` 外未改版目录任何文件，未碰核心、未做 git 操作、未发布。

**Verdict: FINAL — 0 issues.**
