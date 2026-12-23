# 独立复校报告 — W49 es-it（西语目标 × 意语读者）第 2 轮

校对员：独立叶子（只读 + 跑门禁，未改版目录任何文件、未 insert、未推送）。
日期：2026-12-23。依据 SOP §8.4：修复后从头全量再校一轮。
对象：`/home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-it/`
核心冻结版：`2026-w49-es-zh-cn/`。首轮报告：`proof-es-it.md`（5 项缺陷）。

## 结论：PASS（零缺陷；150 题全核、8 版全看）

## 哈希实测（与任务给定逐字一致）

- print `La-Lucerna-VOL6-es-it.pdf` 1,546,002 B
  SHA-256 `1f8789514267592d805d461b7e0c8d4d96d90d168d3afa2e6a9d94c7a4890210`
- web `La-Lucerna-VOL6-es-it-web.pdf` 414,694 B
  SHA-256 `7e6add60501728e2ccdc85e90e4024bbc52db565a887e72a004f154238ac8bca`
- `2026-w49-es-it.text.md` 45,067 B / 1,477 行
  SHA-256 `c89b911c1f4012b2f193e4bfb3b26245c199542e94d0b57fb73ec75e917c7857`
- `ABSTRACT.txt` 427 B，一行意语，无 ASCII 双引号。

## 首轮 5 项复核（全部修好，text.md 与渲染图双验）

1. 答案 2：「Seggi chiusi alle 20:00 (Penisola)」✓（旧串 Peninsula 为 0）
2. 答案 85：「Senza maggioranza bisogna fare un patto」✓（bisogna pactar 为 0）
3. 答案 135：「El viernes empieza la jornada 15. — Tempo all'inizio, verbo
   secondo, soggetto dopo」✓ 与 133/134 口径一致、与核心「时间在前，动词第二」
   一致；la jornada 15 为主语，说明正确。
4. P7 Marta 示例信半角括号「(ejemplo, escrito por la redacción)」✓
   全角括号 U+FF08/U+FF09 在 print/web/text.md 均为 0，P7 图上可见。
5. P1「en el 29-N (38,7 milioni di elettori)」括号前空格 ✓ 图上可见。

## 全量核查记录

- **8 版 cards/*.png 逐版目视**：P1–P8 全看。无溢出、无重叠、无压页脚、
  无徽章贴碰、无豆腐块；P1 刊头配对（SETTIMANALE SPAGNOLO / TESTI IN
  SPAGNOLO / SPIEGAZIONI IN ITALIANO）与目录、P3 版画图注、P4 十场赛果表、
  P6 两图表、P7 框题（ERRORES TÍPICOS / CARTAS DE LOS LECTORES / FRASES DE
  LA SEMANA）与双语披露、P8 答案区逐项看过，页脚「Pagina N di 8」逐版正确。
- **西语冻结**：与核心逐文件 diff（content12/34/56/7/8、bslib4、svglib、
  run、render）：被删行中无中文者仅 2 行——P1 刊头配对行（换意语标注）与
  P7 Marta 行（仅全角→半角括号，西语词未动）；svglib.py、run.py 零改动。
  西语正文、题干、选项、数字、图注与核心逐句一致，无任何西语差异。
- **意语讲解层全量通读**：text.md 全 1,477 行逐版读完。Nota 译注、¿Y TÚ?
  译文、练习说明、P7 语言栏/金句译文、ABSTRACT 逐项核拼写/性数/与西语
  对应，无误。金句 8 句意语译文逐句对应、页码标注正确。
- **150 题逐题核键与简析**：题号 1–150 连续，分版 10/18/18/18/18/18/12/38；
  每题键对题面/正文再验算（含 44 球、176/350、民调差 0,3/6/约 10 点、
  范文 99 词），150 题全核无误，意语简析逐条无误。137/138 意语翻译键
  正确，139/140 意语题干与核心语义一致、键为西语原文无误。
- **数字/事实**：与核心一致（38.728.356、PP 132、79,52 %、748,6 M 等）。
  TO-FILL 在 print/web/text.md 均为 0；汉字残留 0（U+3000 仅 text.md 204
  处、PDF 文字层 0，属允许项）；abstract 意语、masthead badge 配对可见。
- **门禁复核（只读，独立重跑）**：
  - `occlusion_audit.py svg`：自检 OK，**0 flags**。
  - `p8.py extract`：noted set = 150 of 150；`p8.py compare` 对核心 P8：
    **CLEAN**，missing=[]、extra=0、keydiff=[137, 138]（E 组西→it 合法改向）。
  - print/web `pdftotext -layout` 均 103,758 字节、7,636 词，词多重集
    diff 双向均为 0。

## 观察项（非缺陷，不阻断，沿首轮）

- 答案 34/35 注「premio = premio」「teatro = teatro」同形无信息量；
  答案 56 注西意混排可读作 gloss；P5 Nota 末尾无句号（核心遗留）；
  P1 目录 P8 级别标「todos」为西语（核心冻结）。均不构成本版缺陷。

## 处置

PASS：零缺陷，可定稿。本校对未改版目录任何文件、未 insert、未推送。
