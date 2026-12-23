# 独立校对报告 — W49 es-it（西语目标 × 意语读者）

校对员：独立叶子（只读 + 跑门禁，未改源文件、未推送）。日期：2026-12-23。
对象：`/home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-it/`
依据：SOP.md §8、该版 WEEKLY-KIT.md、核心 `weekly-git/production/2026-w49/core-es/WEEKLY-KIT.md`。

## 结论：FAIL（5 项真缺陷，均在讲解层/排版层，西语冻结层与答案键无误）

## 真缺陷（findings，须改构建源码后整期重渲、从头全量复校）

1. **P8 答案 2 注拼写**：「Seggi chiusi alle 20:00 (Peninsula)」——意语应为
   「Penisola」；现为西语词混入意语注。
2. **P8 答案 85 注混语**：「Senza maggioranza bisogna pactar」——`pactar` 非意语
   （意语 pattare / fare un patto），意语句中混入西语不定式。
3. **P8 答案 135 注语序说明错误**：「El viernes empieza la jornada 15. —
   Soggetto + verbo + oggetto」。该句为时间状语 + 动词 + 主语（la jornada 15
   是主语、非宾语），说明与 133/134 的「Tempo all'inizio, verbo secondo」
   口径亦不一致。此注译自核心同题中文注（核心亦误），但在本版讲解层仍为错注。
4. **P7 来信框全角括号残留**：「— Marta （ejemplo, escrito por la redacción）」
   使用全角 （） （U+FF08/U+FF09，text.md/print/web 均在，P7 渲染图可见），
   为中文排版残留，意语版应为半角括号。
5. **P1「LA SEMANA EN CIFRAS」括号前缺空格**：「en el 29-N(38,7 milioni di
   elettori)」——同框其余意语括注均有空格（如「20:00 (domenica 29…)」），
   此处缺失（渲染图可见）。

## 观察项（非缺陷，不阻断；供构建者斟酌）

- 答案 34/35 注「premio = premio」「teatro = teatro」：意西同形，正确但无信息量。
- 答案 56 注「más importante di un'amichevole」西意混排，可读作 gloss 式说明。
- P5 Nota 末尾无句号（「modalità studio」），其余各版 Nota 均以句号收尾；
  系核心删孤字句号的遗留。
- P1 目录 P8 级别标「todos」为西语（核心冻结），意语读者面或作「tutti」更一致。
- Q140 意语题干「Ogni seggio deve contare」中 seggio 兼有「席位/投票站」义，
  键「Cada escaño tiene que contar」与核心语义（每个席位都必须算数）一致，无误。
- KIT §6 称 print/web 文字层「8,080 词」，实测 `pdftotext -layout` 两版均
  105,236 字节、wc 词数 7,632（字节数与词级 diff 结论不受影响，疑计数口径差）。

## 全量核查记录（SOP §8）

- **逐版精读**：text.md 全 1,476 行逐版读完（P1–P8）。意语讲解（Nota 译注、
  ¿Y TÚ? 译文、练习说明/instr、P7 语言栏与金句译文、P8 每题意语简析、
  ABSTRACT.txt）逐项核对拼写/性数/正确性，除上列 findings 外无误；
  译注词逐个核实在正文真实出现（P1 elecciones generales anticipadas /
  escrutinio general / mayoría absoluta / puente；P2 puente / festivo /
  pedir el día / Inmaculada；P3 ópera / premio / director artístico / belén /
  vela；P4 jornada / derbi / aplazado / eliminatoria / en abierto；P5
  freestyler / dembow / hombro / examen / modo estudio）。
- **西语冻结一致性**：与核心逐文件 diff（content12/34/56/7/8、bslib4、
  svglib、run、render）：被删行中无中文者仅 P1 刊头配对行（换意语配对标注）
  与 render.py 文件名/注释；svglib.py、run.py 零改动。西语正文、题干、选项、
  数字、图注冻结一字未改。`freeze.py diff`：added CJK 仅全角空格 U+3000
  共 7 处，无新增汉字；print/web/text.md 汉字出现次数均为 0（全角括号见
  finding 4）。
- **150 题逐题复核**：题号 1–150 连续；分版 10/18/18/18/18/18/12/38；
  级别 A2 47 / B1 75 / B2 28（徽章实测 + 配对题组折算）；范文实测 99 词。
  `p8.py extract`：noted set = 150 of 150。`p8.py compare`（对核心 P8）：
  **CLEAN**，missing=[]、extra=0、keydiff=[137, 138]——仅 E 组西→it 翻译键
  合法改向，其余 148 键与核心逐字一致。137 键「La domenica è il giorno del
  voto」、138 键「Il lunedì compriamo un libro su internet」意语正确；
  139 题干「Lo scrutinio ufficiale: 4–7 dicembre」/ 140 题干「Ogni seggio
  deve contare」与核心语义一致，键为西语原文无误。逐题键与题面/正文再验算
  （含 44 球、176/350、民调差 0,3/6/约 10 点）无误；注的问题仅 findings 1–3。
- **H-01 双语披露**：P7 来信框西语「Nota de la redacción」+ 意语「Nota della
  redazione」双语在位，覆盖来信与 P8 文本两项、顺延 VOL.7、示例信 Marta
  标注 ejemplo/编辑部撰写、未编造获奖者；VOL.7 预告含 tus cartas 与
  mejores textos de la página 8。
- **目录/页码/徽章/金句**：P1 目录页码与级别（Pág.2 A2、3 A2→B1、4 B1、5 B1、
  6 B2、7 A2→B2、8）与各版实际一致；页脚「Pagina N di 8」逐版正确；刊头/
  页脚配对标注（SETTIMANALE SPAGNOLO / TESTI IN SPAGNOLO / SPIEGAZIONI IN
  ITALIANO）齐全。金句 8 句程序核查在 SVG 文本中各出现恰 2 次（正文 + P7），
  逐字一致，意语译文逐句对应、页码标注正确。日期/星期以 Europe/Madrid
  `date` 复核（11-29 周日、11-30 周一、12-06 周日、12-07 周一、12-08 周二、
  12-22 周二、12-23 周三）与纸面一致。
- **机械门禁独立重跑**（weekly-git/tools/venv + weekly-direct/tools）：
  `occlusion_audit.py svg` 自检 OK、**0 flags**；`p8.py extract/compare`
  如上；print/web `pdftotext -layout` 均 105,236 字节，词级多重集 diff
  双向均为 0；P8 最小字号 PyMuPDF 实测 print/web 均 10.125 pt（各 407
  spans，≥9.75 pt 下限）；web 414,838 字节 <7 MB 且带文字层（42,889 字符）；
  print/web 均 8 页 1462.5×2025 pt；TO-FILL 在 print/web/text.md 均为 0。
- **8 版渲染图逐版目视**（cards/*.png）：无溢出、无重叠、无压页脚、无豆腐块；
  P1 刊头配对与目录、P3 版画与图注、P4 十场赛果表、P6 两图表、P7 披露双语
  与金句、P8 答案区逐项看过（findings 4、5 在图上可见）。
- **哈希实测与 KIT 一致**：
  - print `La-Lucerna-VOL6-es-it.pdf` 1,546,137 字节
    SHA-256 2638100eb47d05b26fffa342b7f10227bf0387454a70828a23037882d12a473c
  - web `La-Lucerna-VOL6-es-it-web.pdf` 414,838 字节
    SHA-256 e23c89e5216d0e5600d14e395adac57c93ff46e0de3309d46573ff0874966818
  - `2026-w49-es-it.text.md` 45,044 字节 / 1,476 行
    SHA-256 0b3f0bffff013f991ea888c3a22be9cdf702f40e7862110cec8a876dece542a2
  - `ABSTRACT.txt` 427 字节，一行意语，无 ASCII 双引号
    SHA-256 c6f7c911ee55e3ee55018f105c0f59658618a78f301ed6e4a7f59a5d6b87ea52
  - 8 个 SVG 哈希与 KIT §7 前缀逐一吻合（p1 dbfc6132…、p2 23c7ff9c…、
    p3 90ab3bd6…、p4 0976096c…、p5 a0cb7d1d…、p6 c3e3c80e…、p7 97848599…、
    p8 c4a69f40…）。

## 处置

FAIL：5 项 findings 全在讲解/排版层，修复不触西语冻结层与答案键。按 SOP §8
循环规则，改构建源码 → 整期重渲 → 从头再做一整轮全量校对，零问题才定稿。
本校对未改任何源文件、未 insert、未推送。
