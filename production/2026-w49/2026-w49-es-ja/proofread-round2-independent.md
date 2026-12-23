# 独立校对报告（修复后全量再校）— W49 es-ja（西语目标、日语读者）

校对员：独立校对（只读+跑门禁，未改版目录任何文件、未 insert、未推送）
日期：2026-12-23
对象：`/home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-ja/`
核心冻结版：`/home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-zh-cn/`
首轮报告：`proof-es-ja.md`（F-01–F-03，已修）；本轮为 SOP §8.4 修后从头全量再校。

## 结论：PASS — 零缺陷（150 题全核、8 版全看）

## 哈希实测（与派单给定值逐字一致）

- print `La-Lucerna-VOL6-es-ja.pdf`：8,372,309 B，SHA-256 `a4027eced83ba8c0301e329f6d57e2251c75a9cd09fa3263e7c3ea3b61e4eebc`
- web `La-Lucerna-VOL6-es-ja-web.pdf`：907,116 B，SHA-256 `4164136c52ee59c26b3ad21faad73d34ae16baff2ac6b9a1edf000eef55b1030`
- `2026-w49-es-ja.text.md`：47,795 B / 1,479 行，SHA-256 `189e02440bf1ab2b7e6e790a25e28238ef7afd6a3cc478556969714167afacf2`
- `ABSTRACT.txt`：424 B，SHA-256 `ddf083226d4c35b1ae1a1f0cb1a8908e1328bbe0e3edf0ffba06e6ac96eeb5fe`（单行日语，事实与本期一致）

## 首轮 3 项缺陷复核（全部修复到位）

- **F-01**：P8 答案 135 简析现为「時が先、動詞は2番目（時間状語＋述語＋主語）」（content8.py:65、text.md、P8 裁图三处一致），与核心冻结版现行口径「时间在前，动词第二」一致，与 133/134 口径统一；El viernes（時間状語）+ empieza（述語）+ la jornada 15（主語）、无宾语，成分分析正确。注记折行在答案栏内，无溢出。
- **F-02**：P1 目录 Pág. 7 行「Tres niveles, tres herramientas」与「A2→B2」徽章裁图复核墨迹明显分离（宽行降至 15.5 pt，间距约 28 px）；同规则 Pág. 5 行亦分离。其余 5 行间距正常。
- **F-03**：P7 框题现为「ERRORES TÍPICOS　よくある誤り」，裁图复核完整在浅底框内，右缘有余量，无出框。

## 全量校对覆盖与通过项

- **8 版渲染图逐版目视**（p1–p8 PNG 全看，另裁图复核 P1 目录、P7 框题、P4 练习栏、P8 答案 129–150）：无溢出、重叠、压页脚、徽章贴碰、豆腐块；JP 字形正确；页脚「N ページ（全8 ページ）」8 版齐全；masthead badge 配对可见（P1「スペイン語の本文・日本語の解説」+ 各版版头西/日配对）。
- **西语正文 freeze**：源码差分 content12/34/56/7/8 + bslib4 全部增删行均含 CJK（日语讲解层），纯非 CJK 增删行仅 10 行且全为 F-02/F-03 修复注释与字号代码（15.5 pt 规则），无任何西语句被改。freeze.py diff（core svg vs edition svg）：新增 CJK 2,881 字（日语讲解层，含允许项 U+3000）、新增 Latin 116 串为 CJK 边界断片/数字重排/家具，无新增西语句。读者面中文残留 0（核心中文家具词 grep 均为 0）。TO-FILL 残留 0（SVG/text.md/print/web 四处）。
- **日语讲解层全量通读**（text.md 1,479 行全读）：语法、表记、与西语对应无误。数字换算逐项核：有権者約3,873万人（35,958,711+2,769,645=38,728,356 ✓）、#gta6 7億4,860万回、264,200本=26万4,200本、#larevuelta 1億7,240万回、#universidad 3,800万回均正确。P7 双语披露（西语 Nota de la redacción + 日语編集部より）在位，两项承诺均覆盖、未编造获奖者；VOL.7 预告含 tus cartas / mejores textos de la página 8。P7 八金句与正文逐字一致、出处页码正确。
- **150 题逐题全核**：题号 1–150 连续，分版 10/18/18/18/18/18/12/38；逐题重推键与日语简析，键全对、简析无误（含 137「日曜日は投票の日です。」、138「月曜日に私たちはネットで本を1冊買います。」、139/140 日→西键）。范文实测 99 词。
- **数字/事实与核心一致**：PP+Vox=184、+UPN-PP=186 ✓；176+174=350 ✓；第 15 节十场进球合计 44 ✓；民调差 0.3/6 个百分点 ✓；日期星期以 Europe/Madrid `date` 逐项核（11-21 周六、11-23 周一、11-29 周日、11-30 周一、12-01 周二、12-06 周日、12-08 周二、12-22 周二、12-23 周三）全对。
- **门禁独立重跑**（工具 weekly-direct/tools，venv weekly-git/tools/venv）：
  - occlusion_audit.py：自检 OK（6 类 planted 全触发），**0 flags**。
  - p8.py extract：noted set = 150 of 150；compare vs 核心：**CLEAN**，missing=[]、extra=0、keydiff=[137, 138]（读者语翻译题，预期）。
  - print/web 文字层：pdftotext -layout 两版均 109,146 字节、逐字节相同，词多重集 diff 双向 0；web 907,116 B <7 MB 且带文字层。两 PDF 均 8 页、1462.5×2025 pt。
  - pdffonts：print/web 均为 Newsreader + UnifrakturMaguntia + Noto Serif/Sans CJK **JP only**，SC 0 件。

## 观察项（非缺陷，不阻塞）

1. P4 配对题选项 c/d 行尾与邻栏墨迹间距较紧（实测 c 行尾「de」与邻栏「del otoño.」墨迹间约 3 px、d 行尾与 D 栏标题线约 6 px），但墨迹分离、颜色/字号/基线均不同，occlusion_audit 0 flags，可读性无碍；属核心版式栏距，非本版引入。
2. 首轮观察项 1/2/3/5（P7 金句注省略尾句、el examen 词形、配对题注尾重复字母、万单位千分逗号）维持原状，均非误译/缺陷。
