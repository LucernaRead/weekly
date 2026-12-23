# 独立校对报告 — W49 es-pt（La Lucerna VOL.6，西语目标 × 葡语读者）

校对员：独立校对（叶子，只读 + 跑门禁，未改源文件、未推送）
对象：`/home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-pt/`
依据：`weekly-direct/SOP.md` §8、本版 `WEEKLY-KIT.md`、核心 `weekly-git/production/2026-w49/core-es/WEEKLY-KIT.md`
方法：全文逐版精读（text.md 1,479 行）+ 150 题逐题复核键与注 + 8 版渲染图逐版目视 + 机械门禁独立重跑（工具 `weekly-direct/tools/`，venv `weekly-git/tools/venv`）。

## 结论：FAIL（2 项真缺陷，均为葡语讲解层小错；其余全量通过）

按 SOP §8「一整轮零问题才算定稿」，以下 2 项须修复后整期重渲染并从头再做一轮全量校对。

## 真缺陷（findings）

### F-01（P8 答案 135 简析句法描述错误）
- 印刷：`135. El viernes empieza la jornada 15. — Sujeito + verbo + objeto`
- 问题：该句无宾语。`El viernes` 是时间状语（句首），主语是后置的 `la jornada 15`，`empieza` 为不及物动词。注把 `El viernes` 误作主语、`la jornada 15` 误作宾语，与同组 133/134 的正确注法（`Tempo primeiro, verbo a seguir` / `Tempo primeiro`）自相矛盾，是面向学习者的语法讲解错误。
- 建议改：`Tempo primeiro, verbo a seguir`（与 133 一致）或 `Tempo + verbo + sujeito`。

### F-02（P7 及 P8 答案 109–112：欧葡术语误用 subjuntivo）
- 印刷：P7 B2 讲解注 `«cuando» + futuro pede subjuntivo; «es posible que» / «ojalá que» também; «creo que» pede indicativo.`；错误诊所注 `«cuando» + futuro: subjuntivo.`；答案 109 `cuando + subjuntivo: sepa`、110 `es posible que + subjuntivo: sea`、111 `ojalá que + subjuntivo: haya`、112 `cuando + futuro: subjuntivo sepa`（全文共 7 处）。
- 问题：本版读者为葡萄牙语读者（刊头 `PARA LEITORES PORTUGUESES`），全版其余处均用欧葡：ABSTRACT `estão a ler`、P5 答案 71 `acera = passeio`、P8 `secção`、P7 `pretérito perfeito simples`、`particípio`、`imperfeito`。欧葡语法术语为 **conjuntivo**；`subjuntivo` 是巴西葡语术语（Priberam/Infopédia 均标注为巴西用法，等同 conjuntivo）。术语与全版语体不一致。
- 建议改：7 处 `subjuntivo` → `conjuntivo`（西语栏题 `EL SUBJUNTIVO` 与正文西语 `subjuntivo` 是目标语本身，不动）。

## 全量通过项（逐项核实记录）

### 西语正文与核心一致性
- 核心 text.md 长行（>25 字符）逐行比对本版：无汉字行仅 3 条不在本版——刊头英文 tagline（按 KIT 换为葡语配对标注 `TEXTOS EM ESPANHOL　EXPLICAÇÕES EM PORTUGUÊS — PARA LEITORES PORTUGUESES`）、P5 数字框一行因葡语括注断行、Marta 示例信全角括号改半角（KIT 已披露）。其余西语正文/题干/选项/数字逐字保留。
- `freeze.py diff`（core svg vs edition svg）：新增 CJK 仅全角空格 6 个，汉字 0；text.md、print/web 文字层汉字 0、TO-FILL 0。无中文残留。

### 葡语讲解层（除 F-01/F-02 外）
- 逐版精读 P1–P8 全部葡语：拼写、重音、性数、动词变位（祈使 `Lê/escolhe/Completa/Ordena/Olha/Procura`、`envia-as`、`Escreve-nos`、`acende-se`、`constituem-se`、`joga-se` 等附着代词正确）、欧葡词形（`prémio`、`diretor`、`dérbi`、`eliminatória`、`secção`、`nomeações`、`passeio`）均正确。
- 译注词真实出现在正文：P1（elecciones generales anticipadas / escrutinio general / mayoría absoluta / puente）、P2（el puente / el festivo / pedir el día / la Inmaculada）、P3（la ópera / el premio / el director artístico / el belén / la vela）、P4（la jornada / el derbi / aplazado / la eliminatoria / en abierto）、P5（el freestyler / el dembow / el hombro / el examen / el modo estudio）逐词在同版正文核到。

### 150 题逐题复核
- 编号 1–150 连续无缺重；分版 10/18/18/18/18/18/12/38 与徽章（P1 A2/B1、P2 A2/B1、P3 A2/B1、P4–P5 B1、P6 B2、P7 A2/B1/B2 分栏、P8 混合）逐题核对无误。
- 键逐题重推与印刷键一致（仅 F-01 为注的问题，键本身 `El viernes empieza la jornada 15.` 正确）。含合计/百分比复核：44 球（10 场比分相加）、PP+Vox=184、+UPN-PP=186、350/176/174、民调差 0,3 / 6 / 约 10 点，均与正文一致。
- 137/138 翻译题葡语译文核：137 `Domingo é dia de votar.`（见观察项 O-01）、138 `Na segunda-feira compramos um livro na internet.` 语义与时态对应原文；139/140 葡→西键正确（`El escrutinio general es del 4 al 7 de diciembre.` / `Cada escaño tiene que contar.`，`tener que = ter de` 注正确）。
- 150 开放题标注 `Redação (sem resposta única); texto modelo (99 palavras) abaixo.`，范文实测 99 词。

### H-01 双语披露
- P7 读者来信：示例信标注 `(ejemplo, escrito por la redacción)`；西语披露 `Nota de la redacción: sin cartas reales ni textos de la página 8 al cierre, publicamos este ejemplo; ambas promesas pasan al VOL.7.` 与葡语披露 `Nota da redação: ao fechar, sem cartas reais nem textos da página 8, publicamos este exemplo; as duas promessas passam para o VOL.7. Escreve-nos!` 双语在位，两项承诺（来信 + 最佳 P8 作文）均覆盖并顺延 VOL.7，未编造获奖者。下期预告含 `tus cartas y los mejores textos de la página 8`，与披露一致。

### 目录 / 页码 / 徽章 / 金句
- P1 目录 7 条（Pág.2–8）标题与各版版面标题逐字一致，级别标注 A2 / A2→B1 / B1 / B1 / B2 / A2→B2 / todos 与各版页眉一致；跨版引用（página 2/3/4/6/7、Respostas na página 8）指向正确。
- 页脚 `Página N de 8` 逐版正确；刊头/页脚配对标注 8 版一致。
- P7 金句 8 句逐字摘自本期 P1–P6，程序核查每句在全文恰出现 2 次（正文 + P7），葡语释义与页码标注（Página 1/1/2/2/3/4/5/6）正确。

### 机械门禁（独立重跑，2026-12-23）
- `occlusion_audit.py svg`：自检 OK（6 类 planted 全触发、clean controls 静默），**0 flags**。
- `p8.py extract --total 150`：noted set = 150 of 150。
- `p8.py compare`（core vs edition）：status CLEAN，missing=[]，extra_count=0，uncertain=[]，keydiff=[137, 138]（翻译题键随读者语，符合预期）。
- print/web 文字层：`pdftotext -layout` 两版均 102,164 字节、8,117 词，词级多重集 diff 双向 0；web 420,165 字节 < 7 MB 且带文字层。
- P8 最小字号：PyMuPDF 实测 print/web 均为 10.12 pt（≥9.75 pt 下限），与 KIT 一致。
- 两 PDF 均 8 页，1462.5×2025 pt。

### 8 版渲染图目视
- cards/p1–p8（1950×2700）逐版看过：无溢出、重叠、压页脚、豆腐块；P3 版画、P7 手稿、P8 天鹅图及出处标注在位；P1 投票箱线描标注非照片。紧凑处见观察项 O-04/O-05，均无接触、无遮挡（与 occlusion 0 flags 一致）。

### 哈希实测（与 KIT / 派单一致）
- print `La-Lucerna-VOL6-pt.pdf`：1,551,432 字节，SHA-256 `c13036963e14822ad01a2529e1e8ed66a38daf13f736ee40956cf6c88c08a282`
- web `La-Lucerna-VOL6-pt-web.pdf`：420,165 字节，SHA-256 `f5bb8755bc7cf858656e43899f01b17b1ed3109172132bad845a3269f3f6fab5`
- text.md：45,376 字节，1,479 行，SHA-256 `2d8cff09414cd41e949614819b30d7e5e9dfba2e8a9c9dcdf08f1f3a9a87fc73`
- ABSTRACT.txt：442 字节，一行葡语，无 ASCII 双引号，SHA-256 `cab806cb26fe11ef92a814913dab14a56474ac9432da5beff78aa1e5466c425a`；含刊名、目标语、A2–B2、150 题与本期主题词，葡语正确。

## 观察项（非缺陷，不阻定稿，供构建者酌情）

- O-01 答案 137 译文 `Domingo é dia de votar.` 省去原文定冠词（`El domingo es el día de votar.`）；泛指读法成立，但 `O domingo é o dia de votar.` 与原文逐字对应更紧。
- O-02 答案 41 注 `Quatro nomeações nesta edição` 中 `nesta edição` 可读作「本期（周报）」，实指本届奖项；`nesta edição dos prémios` 更明确。
- O-03 答案 66 注 `nasceu numa rua de Madrid` 把正文 `acera`（人行道，答案 71 注 `passeio`）简化为 `rua`，不误导但与 71 口径不一。
- O-04 P1 目录 Pág.7 行标题与 `A2→B2` 徽章间距极小（目视近乎相贴，无重叠）；P4 练习 B 组选项 c/d 与相邻栏文字间距同样紧凑。occlusion 0 flags，属版式紧凑非缺陷。
- O-05 P2/P3/P5/P7 中部留白较大，为核心版式原样，非本版引入。
- O-06 ABSTRACT `para leitores portugueses VOL.6` 中 VOL.6 前无逗号，属标点风格，可接受。
- O-07 答案 2 注 `Assembleias fecham às 20:00` 省略 `de voto`，语境可懂；`Assembleias de voto` 更完整。

## 修复后要求
改 F-01、F-02（仅葡语讲解层，不动西语核心与键）→ 整期重渲染 → 从头全量校对一轮零问题后方可定稿；KIT 哈希与校对记录同步更新。
