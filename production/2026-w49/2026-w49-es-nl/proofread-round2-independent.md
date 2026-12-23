# 独立校对报告（修复后第二轮）— W49 es-nl（西语目标、荷兰语读者）

校对员：独立校对（叶子，只读+跑门禁，未改版目录任何文件、未 insert、未推送）
日期：2026-12-23
对象：`/home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-nl/`
核心冻结版：`/home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-zh-cn/`
首轮报告：`hidden_files/w49/proof-es-nl.md`（F-01–F-04）
依据：SOP §8.4（修后从头再校一轮，全量、不抽样）

## 结论：PASS — 零缺陷

**150 题全核、8 版全看**（cards p1–p8 逐版目视 + text.md 全 1,478 行通读）。
首轮 4 项缺陷全部修复且无新缺陷引入。本版可进入 insert 流程（由协调员执行，本校对未做）。

## 哈希实测（与任务给定修复后哈希逐字一致，非 BLOCKED）

- print `La-Lucerna-VOL6-es-nl.pdf`：1,554,857 B，SHA-256 `d0176fd0cde46f1cbded9b0f459e37b00fdc2efc3fbfeecc9abbba1ba82b150c` ✓
- web `La-Lucerna-VOL6-es-nl-web.pdf`：420,644 B，SHA-256 `8d36bfdee25212cb570a1221806781f22937177bac5d11f9a2749dd294bb9d14` ✓
- text `2026-w49-es-nl.text.md`：45,547 B，SHA-256 `308ba69e391ab54b5887769f56fa6246e5a99d8eabb2cd8ef41d2a6638bff9c8` ✓
- ABSTRACT.txt：569 B，`907b81c6…d4fc49`，单行荷兰语、无 ASCII 引号，事实（PP 132 席、29-N、官方计票 4–7 dec.、6 dec. 宪法日长周末、马德里灯饰、Teatro Real、LaLiga 第 15 轮+Copa、#gta6/Dame Hombro、A2–B2、150 题）与本期一致 ✓

## 首轮 4 项复核（逐项）

- **F-01 已修**：P7 金句 1 译注现为「38,7 miljoen kiezers: 36 miljoen in Spanje, 2,8 miljoen **in het buitenland**. (Página 1)」——text.md 与 p7 渲染图均确认；旧式「2,8 miljoen buitenland」全版 0 次。
- **F-02 已修**：P8 答案 67 现为「67. B — Bulin 47 is **een Dominicaanse artiest**」——text.md 与 p8 渲染图均确认；旧式「is Dominicaans artiest」0 次。冠词与形容词屈折正确，与答案 81「een Spaanse zangeres」口径一致。
- **F-03 已修**：P8 答案 135 现为「135. El viernes empieza la jornada 15. — **tijd vooraan, werkwoord tweede**」——text.md（跨行「werkwoord / tweede」）与 p8 渲染图均确认；旧简析「onderwerp + werkwoord + lijdend voorwerp」0 次。与 133/134 口径一致，成分分析正确（El viernes 时间状语、empieza 谓语、la jornada 15 主语，无宾语）。注：核心冻结版同条中文简析仍为旧误（本版未改核心，符合冻结；核心更正另行处理，不阻塞本版）。
- **F-04 已修**：P1 目录 Pág.7 行「Tres niveles, tres herramientas」与徽章「A2→B2」之间已有明显间距——全页目视 + 目录区放大裁图双重确认，墨迹不再相贴，与其余 6 行间距观感一致。

## 全量校对覆盖与通过项

- **8 版逐版目视**（p1-portada … p8-ejercicios PNG，1950×2700）：无溢出、重叠、压页脚、徽章/标题贴碰、豆腐块。P7 金句框 8 条排版正常、出处页码标注齐；P8 答案区 150 条完整、无截断；页脚「Pagina N van 8」8 版齐全；masthead badge「TEKSTEN IN HET SPAANS　UITLEG IN HET NEDERLANDS — DE EDITIE VOOR NEDERLANDSTALIGE LEZERS」配对可见；图片与出处标注齐（P1 编辑部插图、P3 版画 PD、P7 手稿 PD、P8 天鹅钢笔 PD）。
- **西语正文 freeze 逐句比对**：源码字面量差分（content*.py AST 字面量多重集，核心 vs 本版各 804 种）——被删 245 种中 244 种含中文（讲解层替换），唯一非中文被删项为 Marta 示例信全角括号「（ejemplo…）」改半角「(ejemplo…)」，属荷兰语版正确本地化，非缺陷；无任何西语正文字面量被删改。`freeze.py diff`（核心 es-zh-cn svg vs 本版 svg）：新增 CJK 仅 U+3000 全角空格 ×7（p2–p8 家具分隔符，允许项）。
- **荷兰语讲解层全量通读**：text.md 1,478 行逐行读毕。语法、拼写、冠词/性数、用词、与西语原文对应关系均无误（首轮观察项如 P1 译注无「Uitleg — 」前缀、P7「Veel fouten」副题等仍为非缺陷不一致，未恶化，不阻塞）。H-01 双语披露在位：西语「Nota de la redacción… ambas promesas pasan al VOL.7」+ 荷兰语「Noot van de redactie… Beide beloften schuiven door naar VOL.7. Stuur je brief in!」，未编造获奖者。
- **150 题逐题核对**：题号 1–150 连续，分版 10/18/18/18/18/18/12/38。逐题重推答案字母/词 + 荷兰语简析，**150/150 全对**（含配对题 25–28/52–55/141–144、翻译题 137「Zondag is de stemdag.」/138「Maandag kopen we online een boek.」荷译正确、139/140 荷→西键正确、150 范文 99 词）。简析与西语原文对应无误。
- **数字/事实与核心一致**：选民 35.958.711+2.769.645=38.728.356、PP 132 / PP+Vox=184 / +UPN-PP=186、350/176、LaLiga 第 15 轮十场 44 球、民调差 0,3/6 个百分点、TikTok 748,6M/264.200/172,4M 等均与核心一致（数字多重集差异仅为中文万单位换算与荷兰语小数逗号，属本地化）。TO-FILL 残留 0；CJK 残留 0（U+3000 除外，text.md 中为家具分隔符）。
- **门禁独立重跑**（工具 `weekly-direct/tools/`，venv `weekly-git/tools/venv`，只读）：
  - `occlusion_audit.py svg`：自检 OK，**0 flags**（rc=0）。
  - `p8.py extract --total 150`：noted set = **150 of 150**。
  - `p8.py compare` vs 核心 es-zh-cn：**CLEAN**，missing=[]、extra_count=0、uncertain=[]、keydiff 仅 [137, 138]（翻译题预期）。
  - `freeze.py diff` vs 核心：新增 CJK 仅 U+3000 ×7（rc=0）。
  - print/web 文字层：`pdftotext -layout` 两版均 103,154 字节、词多重集 diff 双向 **0**（按空白切分 8,247 词，与 KIT §5 一致；`wc -w` 7,805 系 U+3000 连词的计数口径差，非缺陷）；web 420,644 B <7MB 且带文字层。

## 缺陷清单

无。零缺陷，PASS。
