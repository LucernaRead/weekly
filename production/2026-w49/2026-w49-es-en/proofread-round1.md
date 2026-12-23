# W49 es-en 独立校对报告

对象：`/home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-en/`
（西语目标、英语读者，VOL.6，8 版，150 题）
核心：`/home/hatch/workspace/weekly-git/production/2026-w49/core-es/`
依据：SOP §8（全量校对、逐题复核、8 版看图、机械门禁共享工具）、本版 WEEKLY-KIT、核心 KIT。
校对方式：只读 + 跑门禁，未改源文件、未推送。一整轮全量，不抽样。

## 结论：FAIL（2 项真缺陷）

其余全部通过（见下）。修掉 F-01、F-02 后须整期重渲染并从头再做一轮全量校对（SOP §8.4）。

### F-01 P8 答案 135 英文简析句子成分分析错误（源自核心，fan-out 照译）
- 位置：P8 答案区 135；`content8.py:65`（核心 `content8.py:65` 同条「主语 + 动词 + 宾语」同误）。
- 印刷：「135. El viernes empieza la jornada 15. — Subject + verb + object」
- 问题：`El viernes` 是时间状语，`empieza` 是动词，`la jornada 15` 是主语（empezar 此处不及物，无宾语）。简析把三者说成主语+动词+宾语，语法分析错误，英语读者会被误导。同组 133「Time first, verb second」、134「Time first」均正确，唯 135 错。
- 建议改法（供协调员裁定，本校对未改）：简析改为「Time first, verb second」（与 133 同式）或「Time + verb + subject」。键本身（El viernes empieza la jornada 15.）正确，不动。注：此误在核心及各 fan-out 版同源，协调员宜统一处置。

### F-02 P7 Marta 示例信残留全角括号（中文标点残留）
- 位置：P7「CARTAS DE LOS LECTORES」；text.md / print / web 文字层各 1 对。
- 印刷：「— Marta （ejemplo, escrito por la redacción）」（左、右均为全角 U+FF08/U+FF09）。
- 问题：西语正文中的全角括号是核心中文排版残留；英语读者版应为半角「(ejemplo, escrito por la redacción)」。同族 es-nl、es-pt 版构建时已改半角（见其校对报告），本版未改。汉字残留为 0，但全角标点残留与「无中文残留」口径不符。
- 建议改法：改半角括号，西语词句不动。

## 通过项（逐项实测）

- **8 版逐版精读**：text.md 全 1,473 行通读。西语正文与核心一致性：源码差分（content12/34/56/7/8.py，core vs 本版）删除 329 行中含汉字 323 行（中文讲解层），其余 6 行仅文件头注释与 P1 刊头英文 tagline（换为英语读者配对标注）；无西语正文/题干/选项被删改（F-02 全角括号为保留未改项，见上）。freeze.py diff（core svg vs edition svg）：新增 CJK 仅 U+3000 全角空格 ×7（家具分隔符），汉字新增 0；text.md、print、web 汉字均为 0，TO-FILL 均为 0。
- **英语讲解正确性**：译注（P1 snap general election / official count / absolute majority / long weekend；P2 public holiday / book a day off / feast of the Immaculate Conception；P3 opera / prize / artistic director / nativity scene / candle；P4 matchday / derby / postponed / knockout tie / free to air；P5 freestyle rapper / dembow beat / shoulder / exam / study mode）、各版英文副题、¿Y TÚ? 英文、P7 三栏英文桥与四条错误诊所英文、P8 题型说明与 150 条英文简析逐条读过，除 F-01 外无误。译注词均真实出现在正文（el festivo / la eliminatoria / el examen 以词形变化出现：es festivo、eliminatorias、exámenes，属正常词目注释，与核心一致）。
- **150 题逐题复核**：题号 1–150 连续无缺重（分版 10/18/18/18/18/18/12/38 与 KIT 一致）；键与核心一致——p8.py compare CLEAN，keydiff 仅 [137, 138]（es→en 翻译键按读者语重瞄，合法）。137「Sunday is voting day.」、138「On Monday we buy a book online.」译文正确；139 英文题干→西语键「El escrutinio general es del 4 al 7 de diciembre.」、140「Every seat has to count.」→「Cada escaño tiene que contar.」均正确。算术复核：选民 35.958.711+2.769.645=38.728.356；PP+Vox=184、+UPN-PP=186；民调差 31,9−31,6=0,3、32,5−26,5=6；第 15 轮十场合计 44 球。日期星期用 Europe/Madrid 核验：11-21 周六、11-29 周日、11-30 周一、12-04 周五、12-06 周日、12-07 周一、12-08 周二、12-22 周二、12-23 周三，与纸面一致。范文实测 99 词。
- **H-01 双语披露**：P7 西语「Nota de la redacción: sin cartas reales ni textos de la página 8 al cierre, publicamos este ejemplo; ambas promesas pasan al VOL.7.」+ 英语「From the editors: no real letters and no page-8 texts by press time, so this is an example; both promises move to VOL.7. Write to us!」双语在位，同时覆盖来信与最佳 P8 文本两项；Marta 信标注 ejemplo/编辑部撰写；P7 下期预告含「tus cartas y los mejores textos de la página 8」。未编造获奖者。
- **目录/页码/徽章/金句**：P1 目录 Pág.2–8 标题与级别（A2 / A2→B1 / B1 / B1 / B2 / A2→B2 / todos）与各版版面一致；页脚 Page 1–8 of 8、配对徽章「TEXT IN SPANISH　EXPLANATIONS IN ENGLISH — THE EDITION FOR ENGLISH-SPEAKING READERS」与页脚「Spanish text　English explanations」在位；跨版引用（P1→P2/P6、P4→P6、P2 ¿Y TÚ?→P7）指向正确。P7 金句 8 句与核心 KIT §3 逐字一致，程序核查每句在 text.md 恰出现 2 次（正文+P7），英文 gloss 正确，页码标注（Página 1/1/2/2/3/4/5/6）正确。
- **机械门禁独立重跑**（工具 `/home/hatch/workspace/weekly-direct/tools/`，venv 用 weekly-git/tools/venv）：
  - `occlusion_audit.py svg`：自检 OK（6 类 planted 全触发），**0 flags**。
  - `p8.py extract --total 150`：noted set 150/150。`p8.py compare`（core vs edition）：**CLEAN**，missing=[]、extra=0、keydiff=[137,138]。
  - `freeze.py diff`：新增 CJK 7 个，全部 U+3000；汉字 0。
  - print/web 文字层：pdftotext -layout 两版均 103,849 字节，词多重集差双向均为 0（8,192 词）；web 418,075 字节 <7MB 且带文字层。
  - P8 最小字号：PyMuPDF 实测 print/web 均为 **10.12pt**（403 spans；≥9.75pt SOP §1.1 下限，低于 11.25pt 目标，KIT 已记录）。
  - 两 PDF 均为 8 页，1462.5×2025pt。
- **8 版渲染图逐版目视**（cards/*.png）：无溢出、重叠、压页脚、豆腐块；P1 刊头徽章与结果框、P3 版画与图注（Narciso Méndez Bringa 1890，PD 出处在位）、P4 十场赛果表、P6 结果框与两图表、P7 披露/金句/预告、P8 答案 1–150 均实际看过。图片出处标注在位（P1 编辑部插图非照片已标注、P3/P7/P8 dominio público）。
- **哈希实测与 KIT 一致**：
  - print `La-Lucerna-VOL6-es-en.pdf` 1,549,376 字节，SHA-256 `bfcd283b8310b87f28a74637e5480b46ebc8256c14c5b97434aaeac5500bb403`
  - web `La-Lucerna-VOL6-es-en-web.pdf` 418,075 字节，SHA-256 `ee6918a4a87546454c02262539f6c9de7f73baaeaa6e1a10040b722e9c26544a`
  - text.md 44,459 字节 / 1,473 行，SHA-256 `1dd53e276eb3b09fb2d3327b1ea6e30f931930aacb41733e5742454e0580189e`
  - ABSTRACT.txt 405 字节一行英文、无 ASCII 双引号，SHA-256 `e45723a255e09e182f82bb2521d65847c80a5a458cf2320b1936efadb030ef0b`；内容含刊名 VOL.6、真实主题、A2–B2、150 题，与本期一致。
  - 8 SVG 哈希与 KIT 所列前缀逐一相符（p1 4a7da2be…、p2 87deb14d…、p3 a2f1394c…、p4 053135c1…、p5 aed62fa9…、p6 dc347475…、p7 c4872756…、p8 2c758249…）。

## 观察项（非缺陷，不阻塞；与真缺陷分开）

1. P1 译注前缀作「Note |」，P2–P5 作「Note —」，全期不一致（核心同式差异照译）；建议统一，不阻塞。
2. Q2 键 20:00，题干未限定半岛（正文另述加那利 19:00 关门）；简析已注 (mainland)，与核心同题同键，属可接受的出题口径。
3. 答案 137/138 简析「As in the text」：两句并非正文逐字原句，属宽松表述；译文本身正确。
4. 答案 82 简析「#larevuelta is a TV show」：正文只说 el programa de David Broncano，TV 为简析补入（事实无误，核心简析作「访谈节目」）。
5. 答案 150 印刷「✓Model text…」勾与文字间无空格；P1 目录 Pág.7 行标题与 A2→B2 徽章相贴无空格。均为排版紧贴，目视可读，occlusion 0 flags。
6. P2「Ojo: para el futuro…」语言提示、P6 边框与图表、P8 各组标题仅西语（核心西语教学层保留），英语桥在其余位置齐全；与同族版式一致。
7. P3/P5/P7 中栏下半大面积留白为核心版式继承，非本版引入。

## 处置建议

协调员修 F-01（135 简析）与 F-02（全角括号改半角）后整期重渲染，复跑全部门禁，并派新一轮独立全量校对；本报告的 FAIL 在新一轮零问题前不撤销。F-01 与核心同源，建议核心与各 fan-out 版一并核对同条简析。
