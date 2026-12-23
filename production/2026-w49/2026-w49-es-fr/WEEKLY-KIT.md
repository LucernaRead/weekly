# WEEKLY-KIT — La Lucerna · VOL.6 · es-fr（W49）

刊期：2026-11-30（周一）至 2026-12-06（周日）。目标语：西班牙语（es）。读者语：
法语（fr）。构建者自查本（builder self-check），不是最终定稿——最终定稿由独立
校对员复核。核心：`weekly-git/production/2026-w49/core-es/`（zh-cn 读者版，
独立校对第四轮 PASS，`hidden_files/w49/proof-es-r4.md`）；本版整目录复制核心后
只重写讲解层，西语正文/题干/选项/数字/答案键冻结。

## 1. 规格

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿 #37402f、
  橄榄 #46581f、徽章 A2 #5c6e30 / B1 #46581f / B2 #37402f、鹅黄 #f6e08e）。
  刊名 La Lucerna。VOL.6。刊头行 HEBDOMADAIRE ESPAGNOL VOL.6；徽章
  TEXTES EN ESPAGNOL　EXPLICATIONS EN FRANÇAIS — L’ÉDITION POUR LES
  LECTEURS FRANCOPHONES；页脚 La Lucerna　HEBDOMADAIRE ESPAGNOL VOL.6
  Textes en espagnol　Explications en français + Page N sur 8（沿 W53 es-fr
  已发版模式；tables.json fr 家具同义大写版）。
- 字体：拉丁读者 Newsreader（svglib `_D5_READER="latin"`，与核心/W53 es-fr
  相同，svglib.py 未改）；讲解层 sans 同走 Newsreader 路由，无豆腐块。
- 文件：`content12.py`（P1+P2）、`content34.py`（P3+P4）、`content56.py`
  （P5+P6）、`content7.py`（P7）、`content8.py`（P8）；`bslib4.py`（页脚/
  译注前缀 Note — ）、`svglib.py`、`run.py`、`render.py`（PDF 名加 -es-fr
  后缀，沿 W53 es-fr 命名模式）。
- 练习：150 题（统一编号 1–150，注册表生成答案）。A2 47 / B1 75 / B2 28；
  分版 P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。范文 99 词。
- P8 答案最小字号：10.12 pt（PyMuPDF 实测 print/web 一致，401 spans；
  SOP §1.1 下限 9.75 pt）。
- 输出：print `La-Lucerna-VOL6-es-fr.pdf`；web `La-Lucerna-VOL6-es-fr-web.pdf`
  （`tools/webpdf.py`，文字层 >0）；文本 `2026-w49-es-fr.text.md`（SVG 生产源
  按阅读顺序导出）；`ABSTRACT.txt` 法语一行。

## 2. 逐版内容（西语核心冻结，讲解法语原生重写）

- P1 头版（A2）：«España votó el 29-N»，结果框 PP 132 席/投票率 79,52 %/
  PP+Vox=184（口径 JEC / Interior，核心填数轮已填）；本周词 «el puente»；
  五大看点、目录、快讯、闪电问答 7–10，讲解全法语。
- P2 生活（A2）：本周日历（法语日名注）、马德里圣诞灯光、El Gordo；
  «Hacer puente» 讲解与译注法语。
- P3 文化（A2→B1）：Teatro Real 再夺世界最佳歌剧院、将临期第二支蜡烛、
  belén；1890 版画图注西语冻结。
- P4 体育（B1）：西甲第 15 轮十场赛程与赛果表（44 球，来源 LaLiga）、
  国王杯第 2 轮、欧冠前瞻；译注法语。
- P5 青年（B1）：TikTok #gta6 / «Dame Hombro» / Karol G / #larevuelta /
  考试季；数字框法语注。
- P6 深读（B2）：如何读 29-N 结果（D'Hondt、3% 门槛、350/176、民调教训、
  结果表）；图表西语冻结，练习说明法语。
- P7 精讲：A2 现在完成时、B1 两过去时、B2 虚拟式，讲解桥法语；常见错误
  法语注；本周生词 «el escrutinio general» 法语释义；金句 8 句西语逐字
  冻结 + 法语译注；读者来信示例信西语冻结，H-01 双语披露为西语原文 +
  法语版（覆盖来信与最佳 P8 作文两项，顺延 VOL.7，未编造获奖者）；
  下期预告 VOL.7。
- P8 测评 + 答案（38 题）：A–H 组，翻译题 137/138 键为法语、139/140
  题干为法语（西语侧冻结，沿 W53 es-fr 模式）；答案注全部法语一句；
  范文 99 词西语冻结。

## 3. 本周金句（P7，逐字摘自本期 P1–P6，法语译注）

同核心 KIT §3 八句，一字未改；译注法语（38,7 M d’électeurs… 等）。

## 4. 趋势 / 事实来源

沿用核心 KIT §4/§6，不重查：29-N 席位正式计票（JEC Acuerdo 567/2026，
含 CERA）、得票/投票率内政部临时计票 99,99 %；西甲第 15 轮赛果 LaLiga；
民调 40dB（11-22）/ Data10（11-20）/ CIS（11 月）只作民调引用。

## 5. 图片（沿用核心，许可见核心 KIT §5）

P1 编辑部线描投票箱（已标注非照片）；P3 `assets/teatro_real1890.jpg`
1890 年 Teatro Real 版画 PD；P7 `book_hours.jpg` PD；P8 `swan_pen.jpg`
PD。assets/ 另有两张本期未用图（adviento_kepler / mercado_navidad1930，
随核心复制，未入版面）。SVG 内 moth 素材 `<title>` 含中文三字（不印刷，
核心同）。

## 6. 构建命令与门禁输出（2026-12-23 实测，日志 scratch-es-fr/）

```sh
cd /home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-fr
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
# text.md 由 scratch-es-fr/extract_text.py 从 SVG 生产源导出
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/occlusion_audit.py svg --json <scratch>/occlusion.json
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/p8.py extract --p8 svg/p8-ejercicios.svg --total 150
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/p8.py compare --core-p8 <core-es>/svg/p8-ejercicios.svg --edition-p8 svg/p8-ejercicios.svg --total 150
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/freeze.py diff --core-svg <core-es>/svg --edition-svg svg
```

- 渲染锁：`hidden_files/w49/render.lock.d/owner.txt` 原子创建 + 读回 pid，
  只删自己的锁；三次构建可用内存实测 1,258 / 1,071 / 1,185 MB（≥500 MB 门）。
- `run.py`：exit 0，零 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150
  （A2 47 / B1 75 / B2 28；分版 10/18/18/18/18/18/12/38）；MODELO 99 词。
- `occlusion_audit.py`：阳性对照自检 OK，**0 flags**（首轮 3 标记：
  P1 本周词法语注压行、P7 金句 3/4 法语注与下行重叠、P8 写作说明两行
  压图注——缩短法语后重渲清零；另目视修 P1 数字框题超宽、法语括号前空格）。
- `p8.py extract`：noted set = **150 of 150**；`compare` **CLEAN**
  （missing=[]，extra=0，keydiff=[137, 138]——翻译题法语键，预期内）。
- 150 键逐键核对（p8 extract json 与核心比对）：148 键与核心逐字一致，
  137/138 为法语译文键（Dimanche, c’est le jour du vote. / Lundi, nous
  achetons un livre sur internet.）。
- 冻结核查：源码 diff 核心 vs 本版——被删行除 P1 西语标语（换法语徽章，
  W53 模式）与 render.py 两个 PDF 文件名外，全部含中文讲解；西语正文/
  题干/选项/数字零改动。`freeze.py diff`：新增 CJK 仅 7 个全角空格
  （工具计 U+3000），无新增汉字。
- print/web 文字层：`pdftotext -layout` 两版均 101,293 字节、8,109 词，
  逐字节一致，词级多重集 diff 双向 0；web 419,029 字节 <7 MB 且带真实
  文字层。TO-FILL 两版均为 0；CJK 字符 print/web/text.md 均为 0。
- §1.1 抽查（SVG 计数）：纸 #fbfaf6 ×8、书绿 #37402f、橄榄 #46581f、
  徽章三色齐、鹅黄 #f6e08e；VOL.6 ×9、VOL.7 ×3（披露+预告）；徽章与
  Page 1/8 sur 8 齐。P8 最小字 10.12 pt ≥9.75 pt。
- 8 版渲染图逐版目视（cards/*.png）：无溢出/重叠/压页脚/豆腐块；
  P1 刊头徽章、P7 披露双语、P8 答案区逐项看过。第三栏留白与核心同构。
- 全文自读：`2026-w49-es-fr.text.md` 1,461 行逐版读完，讲解全法语，
  无中文讲解残留、无西语讲解残留（西语仅正文/被注词/例句）。
- 门禁日志：`goals/lucernaread-social-media-operations/hidden_files/w49/scratch-es-fr/`
  （apply.log、run.log、render.log、extract.log、occlusion.log/json、
  p8extract/p8compare/p8core.log、freeze-diff.log/json、gates.log、
  keycheck.log、source-diff-check.log、print.txt、web.txt）。

## 7. 自校记录（构建者自查，SOP §8）

- 讲解层法语原生重写：词汇译注、Notes 框、P7 三栏讲解桥、练习说明/
  instr（Compléter / Vrai ou faux / Former la phrase / Réécrire /
  Traduire / Associer / Écrire）、P8 答案注 150 条、刊头徽章/页脚/
  页码、H-01 披露法语版、ABSTRACT 法语一行（461 字节，无 ASCII 双引号，
  含刊名/目标语名/A2–B2/150 题与本期主题词）。
- 修掉的问题（均重渲复验）：occlusion 3 标记（见 §6）；P1「LA SEMANA
  EN CIFRAS」框题法语后缀超框宽，去后缀；数字/日历/TikTok 框法语括号
  前补空格。
- 未 insert、未推送、未改核心、未改其他目录；定稿待独立校对全量复核。

## 8. 最终文件（实测字节 / SHA-256）

- `La-Lucerna-VOL6-es-fr.pdf`（print）：1,553,247 字节，
  SHA-256 88f41e64b0363e7af0d5ff3cf92d3ec14ad5a6843ee26d1fb75ef8bb3ab37ae4
- `La-Lucerna-VOL6-es-fr-web.pdf`（web）：419,029 字节，
  SHA-256 42d41c00507593c6fba78a0f7c92a1664603b92d1bd46d91c74a6aa2bd9ffd8c
- `2026-w49-es-fr.text.md`：44,595 字节，1,461 行，
  SHA-256 3a13337c0f08f3e38e32516c1be90912e5564207978f5d368be332753877ca75
- `ABSTRACT.txt`：461 字节，一行法语，无 ASCII 双引号，
  SHA-256 3c4d53f19a445021214342f7bef9220b7e4ffd6aed2a61da369cebd0f0fd29c4
- 8 SVG（svg/）+ 8 PNG（cards/，1950×2700）+ 构建源码 + assets/ + 本 KIT，
  均在 `production/2026-w49/2026-w49-es-fr/`。
