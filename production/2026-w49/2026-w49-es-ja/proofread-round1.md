# 独立校对报告 — W49 es-ja（西语目标、日语读者）

校对员：独立校对（叶子，只读+跑门禁，未改源文件、未推送）
日期：2026-12-23
对象：`/home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-ja/`
依据：SOP §8、该版 WEEKLY-KIT.md、核心 KIT `weekly-git/production/2026-w49/core-es/WEEKLY-KIT.md`

## 结论：FAIL — 3 项真缺陷（西语正文与 150 题键无误）

修完须整期重渲染并从头再做一轮全量校对（SOP §8.4）。

## 真缺陷 findings

### F-01 P8 答案 135 日语简析句子成分分析错误（源自核心，fan-out 照译）
- 位置：P8 答案区 135（content8.py:65；核心 content8.py 同条「主语 + 动词 + 宾语」同误）
- 原文：「135. El viernes empieza la jornada 15. — 主語＋動詞＋目的語」
- 问题：该句结构为时间状语（El viernes）+ 谓语（empieza）+ 主语（la jornada 15），无宾语；简析把主语说成目的語，与答案 133/134「時が先、動詞は2番目」的正确口径自相矛盾，读者面讲解错误。
- 建议：改为「時が先、動詞は2番目」（与 133/134 一致）；核心版同条建议同步更正。

### F-02 P1 目录 Pág. 7 行标题与级别徽章相贴、无间距
- 位置：P1「EN ESTA EDICIÓN」目录第 7 行（渲染图 p1-portada.png，裁图复核确认）
- 原文：「Pág. 7 Tres niveles, tres herramientasA2→B2」
- 问题：标题末字与「A2→B2」墨迹相贴，视觉上连成一词；其余 6 行均有明显间距。occlusion_audit 0 flags 未检出（相贴未达重叠阈值），属目视缺陷。
- 建议：该行标题再降字号或徽章右移，重渲染后目视复核间距。

### F-03 P7「ERRORES TÍPICOS　よくある間違い」框题末字出框
- 位置：P7 右栏易错框框题（content7.py:83，渲染图 p7-lengua.png，裁图复核确认）
- 原文：「ERRORES TÍPICOS　よくある間違い」
- 问题：末字「い」整体探出浅底框右缘之外（框右缘约 x=1862，「い」墨迹在其外侧、纸面上），其余框题均在框内。occlusion_audit 0 flags 未检出（框题未被 BOXTITLE 覆盖到），属目视缺陷。
- 建议：框题缩短（如「よくある誤り」）或降字号，重渲染后目视复核。

## 全量校对覆盖与通过项

- **8 版逐版精读**：text.md 全 1,478 行通读。西语正文与核心一致性：源码差分 content12/34/56/7/8 + bslib4 共 324 行增/删，增删行全部含 CJK（讲解层），无纯西语行被改；SVG 拉丁词多重集差分仅家具（LUCERNA SPANISH WEEKLY 页脚移除）、日语注内数字格式（3,873万人等）与注内省略（belén/David Broncano/D'Hondt 在注中未复述，正文均在），无新增西语句。freeze.py diff：新增 CJK 2,868 字 = 日语讲解层，新增 Latin 116 串为 CJK 边界断片/数字重排/家具。读者面中文残留 0（「西班牙语周报/讲解/即学即练/本期目录」等核心中文家具词 grep 均为 0；SVG p1 蛾标 `<title>Lucerna 三色蛾</title>` 为非渲染元数据，见观察项）。TO-FILL 残留 0（SVG/text.md/print/web）。
- **日语讲解**：逐条核对——除 F-01 外无误。译注词真实出现在正文：P1–P5 五组译注 21 词逐词核对均在正文出现（el examen 以 #examen/exámenes 形式，见观察项）。数字换算逐项核：有権者 3,873万人（35,958,711+2,769,645=38,728,356，3,596万+277万=3,873万 ✓）、#gta6 7億4,860万回、264,200本=26万4,200本、#larevuelta 1億7,240万回、#universidad 3,800万回均正确。
- **150 题逐题复核**：题号 1–150 连续，分版 10/18/18/18/18/18/12/38，分级 A2 47 / B1 75 / B2 28，与 KIT 一致。逐题重推键与注：键全对，注除 F-01 外无误。p8.py extract：noted set = 150 of 150。p8.py compare vs 核心：CLEAN，missing=[]、extra=0、keydiff 仅 [137, 138]（预期）。137「日曜日は投票の日です。」、138「月曜日に私たちはネットで本を1冊買います。」日语译文正确；139/140 日→西键正确。范文实测 99 词。
- **H-01 双语披露**：P7 西语「Nota de la redacción: sin cartas reales ni textos de la página 8 al cierre, publicamos este ejemplo; ambas promesas pasan al VOL.7.」+ 日语「編集部より：締切までに実際の手紙も8ページの優秀作文も届かなかったため、今号は見本の手紙を掲載し、2つの約束はVOL.7に延期します。お便りをお待ちしています！」双语在位，两项承诺（来信+最佳 P8 作文）均覆盖，未编造获奖者；VOL.7 预告含「tus cartas y los mejores textos de la página 8」。
- **目录/页码/徽章/金句**：目录 7 行页码与级别（A2 / A2→B1 / B1 / B1 / B2 / A2→B2 / todos）与各版版头一致（Pág.7 行间距见 F-02）；页脚「N ページ（全8 ページ）」8 版齐全；P7 八金句逐字核对，程序计数每句恰出现 2 次（正文 1 + P7 1），出处页码标注正确。
- **事实与算术**：PP+Vox=184、+UPN-PP=186 ✓；176+174=350 ✓；第 15 轮十场进球合计 44 ✓；民调差 0,3/6 个百分点 ✓；日期星期以 Europe/Madrid `date` 逐项核（11-21 周六、11-29 周日、11-30 周一、12-01 周二、12-06 周日、12-08 周二、12-22 周二、12-23 周三）全对。
- **机械门禁独立重跑**（工具 weekly-direct/tools，venv weekly-git/tools/venv）：
  - occlusion_audit.py：自检 OK（6 类 planted 全触发），**0 flags**（F-02/F-03 为阈值外相贴/出框，目视检出）。
  - p8.py extract / compare：见上，CLEAN。
  - freeze.py diff：见上，新增 CJK 2,868、Latin 116 串。
  - print/web 文字层：pdftotext -layout 两版均 109,359 字节，diff 0 行；web 908,369 字节 <7MB 且带文字层。两 PDF 均 8 页、1462.5×2025 pt。
  - P8 最小字：print/web 均 10.125 pt（PyMuPDF，847 spans）≥9.75 pt 下限。
  - pdffonts：print/web 均为 Newsreader + UnifrakturMaguntia + Noto Serif/Sans CJK **JP only**，SC 0 件。
- **8 版渲染图逐版目视**：p1–p8 PNG（1950×2700）全看。JP 字形正确，无豆腐块、无压页脚；图片与出处标注齐（P1 编辑部插图非照片标注、P3 版画 PD、P7 手稿 PD、P8 天鹅钢笔 PD）。版面问题仅 F-02、F-03。
- **哈希实测与 KIT 一致**：print 8,371,884 字节 `f69b8d2931a5d52c4e698ffb4a56bc7b039853fbc9ddb2d8d957426c71bc1c2f`；web 908,369 字节 `6a3fbf038d979db5b41298acd88138289875fb36050d3e0627f39bf4dd1b9d11`；text.md 47,757 字节/1,478 行 `b2fdc4e1fa6d3137ae40999819a3863a20ab78ffc698e13da42e975d0438b2f0`；ABSTRACT.txt 424 字节 `ddf083226d4c35b1ae1a1f0cb1a8908e1328bbe0e3edf0ffba06e6ac96eeb5fe`（单行日语、无 ASCII 双引号、事实与本期一致）。

## 观察项（非缺陷，不阻塞；修 F-01–F-03 时可顺手处理）

1. P7 金句第 3 句日语注省略尾句「para cerrar la semana del Black Friday」（「11月30日（月）はサイバーマンデー、ネットセールの日。」），所述内容正确、非误译，完整度不及核心注。
2. P5 译注「el examen 試験」：正文只有 #examen 与 exámenes，无「el examen」原形；词根真实出现，可接受。P2 配对题 28. el sorteo：名词形见 P1「Sorteo el lunes 23」，P2 正文为动词 se sortea。
3. 配对题答案注尾重复字母（25–28、52–55、141–144，如「puente=連休c」），为核心格式照译，无碍理解。
4. SVG p1 内嵌蛾标 `<title>Lucerna 三色蛾</title>` 含中文，为非渲染元数据，print/text.md 无此字，核心版同；读者面无中文残留。
5. 日语注内万单位数字用千分逗号（3,873万人、7億4,860万回），日语惯例多不加逗号，但可读、无歧义。
