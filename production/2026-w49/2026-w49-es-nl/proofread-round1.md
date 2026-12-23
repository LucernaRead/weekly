# 独立校对报告 — W49 es-nl（西语目标、荷兰语读者）

校对员：独立校对（叶子，只读+跑门禁，未改源文件、未推送）
日期：2026-12-23
对象：`/home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-nl/`
依据：SOP §8、该版 WEEKLY-KIT.md、核心 KIT `weekly-git/production/2026-w49/core-es/WEEKLY-KIT.md`

## 结论：FAIL — 4 项真缺陷（均为荷兰语讲解层/版面小瑕，西语正文与 150 题键无误）

修完须整期重渲染并从头再做一轮全量校对（SOP §8.4）。

## 真缺陷 findings

### F-01 P7 金句第 1 句荷兰语译注缺介词+冠词，不合语法
- 位置：P7「FRASES DE LA SEMANA」第 1 条译注（content7.py:117）
- 原文：「38,7 miljoen kiezers: 36 miljoen in Spanje, 2,8 miljoen buitenland. (Página 1)」
- 问题：「2,8 miljoen buitenland」缺「in het」，荷兰语不成立（其余 7 条译注均为完整/电报体可接受句，唯此条缺成分）。
- 建议：「38,7 miljoen kiezers: 36 miljoen in Spanje, 2,8 miljoen in het buitenland.」

### F-02 P8 答案 67 荷兰语简析缺冠词、形容词未屈折
- 位置：P8 答案区 67（content56.py:69）
- 原文：「67. B — Bulin 47 is Dominicaans artiest」
- 问题：系动词后裸用「形容词+名词」不合荷兰语语法；artiest 为 de-词，须「een Dominicaanse artiest」。对照答案 81「Judeline is een Spaanse zangeres」写法正确，本条为漏写。
- 建议：「67. B — Bulin 47 is een Dominicaanse artiest」

### F-03 P8 答案 135 简析句子成分分析错误（源自核心，fan-out 照译）
- 位置：P8 答案区 135（content8.py:65；核心 content8.py:65「主语 + 动词 + 宾语」同误）
- 原文：「135. El viernes empieza la jornada 15. — onderwerp + werkwoord + lijdend voorwerp」
- 问题：该句结构为时间状语（El viernes）+ 谓语（empieza）+ 主语（la jornada 15），无宾语；简析把主语说成宾语，与答案 133/134「tijd vooraan, werkwoord tweede」的正确口径自相矛盾，读者面讲解错误。
- 建议：改为「tijd vooraan, werkwoord tweede」（与 133/134 一致）；核心版同条建议同步更正。

### F-04 P1 目录 Pág. 7 行标题与级别徽章相贴、无间距
- 位置：P1「EN ESTA EDICIÓN」目录第 7 行（渲染图 p1-portada.png，裁图复核确认）
- 原文：「Pág. 7 Tres niveles, tres herramientasA2→B2」
- 问题：标题末字与「A2→B2」徽章墨迹相贴，视觉上连成一词；其余 6 行均有明显间距。occlusion_audit 0 flags 未检出（相贴未达重叠阈值），属目视缺陷。核心版 F-08 修复时称 17pt 下无接触，本版实测相贴。
- 建议：该行标题再降字号或徽章右移/标题缩短，重渲染后目视复核间距。

## 全量校对覆盖与通过项

- **8 版逐版精读**：text.md 全 1,478 行通读。西语正文与核心一致性：源码字面量差分（content*.py AST 字面量多重集）——被删字面量 246 种中含中文 245 种（讲解层），唯一非中文被删项为 Marta 示例信全角括号「（ejemplo…）」改半角「(ejemplo…)」，属荷兰语版正确本地化，非缺陷。freeze.py diff：新增 CJK 仅 U+3000 全角空格 ×7（家具分隔符）；text.md 与 print 文字层 CJK 字符 0、TO-FILL 0。
- **荷兰语讲解**：逐条核对拼写/性数/冠词——除 F-01、F-02 外无误。译注词真实出现在正文：P1–P5 五组译注 21 词逐词核对均在正文出现（el examen 以 #examen/exámenes 形式出现，见观察项）。
- **150 题逐题复核**：题号 1–150 连续，分版 10/18/18/18/18/18/12/38，分级 A2 47 / B1 75 / B2 28（徽章实测，含 3 组配对题展开），与 KIT 一致。逐题重推键与注：键全对。p8.py extract：noted set = 150 of 150；p8.py compare vs 核心：CLEAN，missing=[]、extra=0、keydiff 仅 [137, 138]（预期）。137「Zondag is de stemdag.」、138「Maandag kopen we online een boek.」荷兰语译文正确；139/140 荷→西键正确。范文实测 99 词。
- **H-01 双语披露**：P7 西语「Nota de la redacción: sin cartas reales ni textos de la página 8 al cierre, publicamos este ejemplo; ambas promesas pasan al VOL.7.」+ 荷兰语「Noot van de redactie: bij het sluiten van dit nummer waren er geen echte brieven en geen teksten voor pagina 8; daarom dit voorbeeld. Beide beloften schuiven door naar VOL.7. Stuur je brief in!」双语在位，两项承诺（来信+最佳 P8 作文）均覆盖，未编造获奖者；VOL.7 预告含「tus cartas y los mejores textos de la página 8」。VOL.7 全文出现 3 次，均为披露/预告。
- **目录/页码/徽章/金句**：目录 7 行页码与级别（A2 / A2→B1 / B1 / B1 / B2 / A2→B2 / todos）与各版版头一致（Pág.7 行间距见 F-04）；页脚「Pagina N van 8」8 版齐全，徽章/页脚与 tables.json nl 列 es 行（derived）逐字一致；P7 八金句逐字核对，每句正文 1 次 + P7 1 次（程序计数各 2 次），出处页码标注正确。
- **事实与算术**：选民合计 35.958.711+2.769.645=38.728.356 ✓；PP+Vox=184、+UPN-PP=186 ✓；176+174=350 ✓；第 15 轮十场进球合计 44 ✓；民调差 0,3/6 个百分点 ✓；日期星期以 Europe/Madrid `date` 逐项核（11-29 周日、11-30 周一、12-06 周日、12-08 周二、12-22 周二、12-23 周三等）全对。
- **机械门禁独立重跑**（工具 weekly-direct/tools，venv weekly-git/tools/venv，日志在 hidden_files/w49/scratch-proof-es-nl/）：
  - occlusion_audit.py：自检 OK，**0 flags**（F-04 为阈值外相贴，目视检出）。
  - p8.py extract / compare：见上，CLEAN。
  - freeze.py diff：见上，新增 CJK 仅 U+3000 ×7。
  - print/web 文字层：pdftotext -layout 两版均 103,142 字节，词多重集 diff 双向 0；web 420,649 字节 <7MB 且带文字层。
  - P8 最小字：print/web 均 10.12 pt（PyMuPDF，411 spans）≥9.75 pt 下限。
- **8 版渲染图逐版目视**：p1–p8 PNG 全看。无溢出、重叠、压页脚、豆腐块；图片与出处标注齐（P1 编辑部插图、P3 版画 PD、P7 手稿 PD、P8 天鹅钢笔 PD）。唯一版面问题 F-04。
- **哈希实测与 KIT 一致**：print 1,554,860 字节 eec6f7073436904d…fac；web 420,649 字节 87a74ea66878f42a…fcf；text.md 45,542 字节 2f94bdd48029563d…b31；ABSTRACT.txt 569 字节 907b81c6…c49（单行荷兰语、无 ASCII 引号，事实与本期一致）；8 SVG 哈希前 16 位与 KIT §6 逐一相符。

## 观察项（非缺陷，不阻塞；修 F-01–F-04 时可顺手处理）

1. P1 译注无「Uitleg — 」前缀（P2–P5 均有，KIT §1 称 gloss-prefix 为「Uitleg — 」）；核心 P1 用「讲解｜」前缀，本版整段去掉。读者凭「=」可辨，属不一致而非错误。
2. P2「¿Y TÚ?」荷兰语「Wat doe je met vier vrije dagen」用现在时，西语原文为条件式「¿Qué harías…?」，语气略弱；P3「¿Y TÚ?」荷兰语末句「Schrijf twee zinnen.」省去「in het Spaans」（P2/P4/P5 均保留）。
3. P7「ERRORES TÍPICOS」荷兰语副题「Veel fouten」（很多错误）与原意「常见错误」略偏，「Veelgemaakte fouten」更准。
4. 配对题答案注尾重复字母（25–28、52–55、141–144，如「puente = lang weekend c」）及答案 73/74 键词重复（「exámenes — exámenes — meervoud van examen」），均为核心格式照译，无碍理解。
5. P5 译注「el examen = examen」：正文只有 #examen 与 exámenes，无「el examen」原形；词根真实出现，可接受。
6. SVG p1 内嵌蛾标 `<title>Lucerna 三色蛾</title>` 含中文，为非渲染元数据，print/text.md 无此字，核心版同；读者面无中文残留。
7. KIT §5 称 print/web 文字层 8,246 词，本轮 `wc -w` 实测 7,804 词（字节数 103,142 与 KIT 一致，词多重集 diff 为 0）；系计数口径差，KIT 数字建议订正或注明口径。
