# WEEKLY-KIT — La Lucerna · VOL.6 · 西班牙语 × 意大利语读者版（W49 es-it）

刊期：2026-11-30（周一）至 2026-12-06（周日）。目标语：西班牙语（es）。读者语：
意大利语（it）。核心：`production/2026-w49/core-es/`（zh-cn 读者版，已定稿
PASS，见 proof-es-r4.md；填数轮 2026-12-23 完成）。本版为 fan-out：西语正文、
题干、选项、数字、事实、答案键冻结一字不改，讲解层全部按 it 原生重写。
构建者自查本，不是最终定稿——最终定稿由独立校对员复核。未 insert、未推送。

## 1. 规格

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿 #37402f、
  橄榄 #46581f、徽章 A2 #5c6e30 / B1 #46581f / B2 #37402f）。刊名 La Lucerna，
  VOL.6。刊头配对标注「SETTIMANALE SPAGNOLO　VOL.6　EL 29-N　LA
  CONSTITUCIÓN　LA LIGA」＋「TESTI IN SPAGNOLO　SPIEGAZIONI IN ITALIANO —
  L'EDIZIONE PER I LETTORI ITALIANI」；页脚「La Lucerna　SETTIMANALE
  SPAGNOLO VOL.6　TESTI IN SPAGNOLO　SPIEGAZIONI IN ITALIANO」＋
  「Pagina N di 8」（全角空格分隔，沿 W53 es-it 模式）。
- 字体：拉丁读者语 Newsreader（svglib `_D5_READER = "latin"`，与核心一致；
  讲解层 Newsreader，正文 Newsreader，刊头 UnifrakturMaguntia）。
- 文件：`content12.py`（P1+P2）、`content34.py`（P3+P4）、`content56.py`
  （P5+P6）、`content7.py`（P7）、`content8.py`（P8）；`bslib4.py`（页脚/
  gloss 前缀「Nota — 」改 it）、`svglib.py`（未改）、`run.py`、`render.py`
  （PDF 名加 -es-it 后缀，沿 W53 es-it 命名模式）。
- 练习：实测 150 题（统一编号 1–150）。按级别 A2 47 / B1 75 / B2 28；按版
  P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。范文 99 词。
  题型标注 it：Completare frasi 47、Scelta multipla 51、Cloze (scelta) 13、
  Abbinare parole 12、Vero o falso 9、Formare frasi 7、Trasformare frasi 6、
  Traduci 4、Scrivi 1。P8 E 组翻译题读者语侧改为 it（137/138 键为 it 译文，
  139/140 题干为 it、键为西语原文，与核心语义一致）。
- P8 答案最小字号：10.125 pt（PyMuPDF 实测，print/web 一致，P8 各 406 spans；
  SOP §1.1 下限 9.75 pt）。
- 输出：print PDF `La-Lucerna-VOL6-es-it.pdf`（CairoSVG 全量渲染，8 页，
  1462.5×2025 pt）；web PDF `La-Lucerna-VOL6-es-it-web.pdf`
  （`tools/webpdf.py`，文字层 45,481 字节，<7 MB）；文本导出
  `2026-w49-es-it.text.md`（SVG 生产源按阅读顺序导出，45,067 字节，
  1,477 行）；`ABSTRACT.txt`（it 一行，427 字节，无 ASCII 双引号）。

## 2. 逐版内容（西语核心冻结，讲解 it）

内容与核心 KIT §2 完全一致（P1 29-N 大选结果 PP 132 席/投票率 79,52 %、
P2 日历与宪法日连休、P3 Teatro Real 再夺最佳歌剧院、P4 西甲第 15 轮赛果
44 球、P5 TikTok #gta6 与 Dame Hombro、P6 如何读 29-N 结果与民调、
P7 三级语言栏＋金句＋读者来信、P8 38 题＋150 答案）。本版改动仅讲解层：
词汇译注（Nota —）、Notes/bridge、P7 语言栏讲解与练习说明、练习说明与
instr（Completa / Vero o falso / Formare frasi / Riscrivi / Abbina le
parole / Traduci / Scrivi）、P8 答案注（每题一句 it 简析）、刊头徽章/
页脚配对标注、¿Y TÚ? 框 it 译文、金句 it 译文、ABSTRACT.txt it。
H-01 双语披露改为西＋it（P7 来信框：西语 Nota de la redacción 冻结 +
it Nota della redazione，覆盖来信与最佳 P8 作文两项，顺延 VOL.7，
未编造获奖者；示例信 Marta 冻结）。

## 3. 本周金句（P7，逐字摘自本期 P1–P6）

与核心 KIT §3 八句相同；程序核查每句在源码出现 2 次（正文＋P7），8/8。
it 译文逐句对应（见 content7.py quotes）。

## 4. 趋势 / 事实来源

沿用核心 KIT §4 与 §6（填数轮）：29-N 席位正式计票（JEC Acuerdo 567/2026，
含 CERA）、得票/投票率内政部临时计票 99,99 %、西甲第 15 轮赛果 LaLiga；
民调 40dB（11-22）、Data10（11-20）、CIS（11 月）均标注为民调。本版未重查、
未改任何事实与数字。

## 5. 图片（沿用核心，PD/CC0）

P1 编辑部线描投票箱（非照片，已标注）；P3 `assets/teatro_real1890.jpg`
1890 年 Teatro Real 版画（PD，Narciso Méndez Bringa 绘）；P7
`book_hours.jpg` 中世纪祈祷书（PD）；P8 `swan_pen.jpg` 天鹅钢笔（PD）。
图注西语冻结。

## 6. 构建命令与门禁输出（2026-12-23 实测）

```sh
cd /home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-it
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/occlusion_audit.py svg --json <scratch>/occlusion.json
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/p8.py extract --p8 svg/p8-ejercicios.svg --total 150
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/p8.py compare --core-p8 /home/hatch/workspace/weekly-git/production/2026-w49/core-es/svg/p8-ejercicios.svg --edition-p8 svg/p8-ejercicios.svg --total 150
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-direct/tools/freeze.py diff --core-svg /home/hatch/workspace/weekly-git/production/2026-w49/core-es/svg --edition-svg svg
```

- 渲染锁：`hidden_files/w49/render.lock.d/owner.txt` 原子创建＋读回 pid，
  只删自己的锁；渲染前可用内存实测 901–1,735 MB（≥500 MB 门槛）。
  绝不在同一 Python 进程连建两版（run.py / render.py 分开进程）。
- `run.py`：exit 0，0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150
  （A2 47 / B1 75 / B2 28；分版 10/18/18/18/18/18/12/38）；MODELO 99 词。
- `occlusion_audit.py`：自检 OK（6 类 planted 全部触发）；**0 flags**。
  首轮曾 4 标记（P1 claves 行出页、P1 本周词压行、P7 金句 4 译文压下期框、
  P8 图注压答案线），缩短 it 译文后清零并复验。
- `p8.py extract`：noted set = 150 of 150。`p8.py compare`：**CLEAN**，
  missing=[] extra=0，keydiff=[137, 138]（E 组西→it 翻译键，读者语侧
  合法改向；其余 148 键与核心逐字一致，150 题逐题核键完成）。
- `freeze.py diff`：added CJK 仅全角空格 U+3000（7 处计数），无新增汉字；
  print/web/text.md 汉字出现次数均为 0（P1 SVG 内蛾图资产 title
  「Lucerna 三色蛾」为不可见元数据，与核心相同）。
- 源码冻结差分：与核心逐文件 diff，被删行除 P1 刊头配对行外全部含中文
  （即只动讲解层）；svglib.py 零改动。西语正文/题干/选项/数字冻结。
- print/web 文字层：`pdftotext -layout` 两版均 103,758 字节、7,636 词，
  词级多重集 diff 双向均为 0；web 414,694 字节 <7 MB，文字层 >0。
- TO-FILL 残留：print / web / text.md 均为 0。
- §1.1 颜色实测（SVG）：纸 #fbfaf6×8、书绿 #37402f、橄榄 #46581f、
  徽章三色齐全，无金/砖红/近黑底、无双线外框。
- 8 版渲染图逐版目视（cards/*.png，1950×2700）：无溢出、无重叠、
  无压页脚、无豆腐块；P1 刊头配对、P7 披露双语、P8 答案区逐项看过。
  括号前空格已补（意文括注）后重建重渲复验。
- 全文自读：text.md 1,477 行，讲解层 it 正确、无中文讲解残留、
  无西语讲解残留（西语仅正文/题干/图注/金句原文）。
- 门禁日志：`goals/lucernaread-social-media-operations/hidden_files/w49/scratch-es-it/`
  （run.log、render.log、extract.log、occlusion.log/json、p8extract.log、
  p8compare.log、freeze-diff.log/json、freeze-source.log、gates.log、
  keycheck.log、cjk-scan.log、colors.log、sha256.log、print.txt、web.txt、
  apply_it.py、extract_text.py）。

- 修复轮（2026-12-23，独立校对 proof-es-it.md FAIL 5 项）：P8 答案 2 注
  Peninsula→Penisola、答案 85 注 bisogna pactar→bisogna fare un patto、
  答案 135 注改为「Tempo all'inizio, verbo secondo, soggetto dopo」、
  P7 Marta 示例信全角括号→半角、P1 cifras 框 29-N 括号前补空格；
  整期重渲染后门禁全跑（见 FIX-LOG.md），哈希已按实测更新（§7）。

## 7. 最终文件（实测字节 / SHA-256）

- `La-Lucerna-VOL6-es-it.pdf`（print）：1,546,002 字节，
  SHA-256 1f8789514267592d805d461b7e0c8d4d96d90d168d3afa2e6a9d94c7a4890210
- `La-Lucerna-VOL6-es-it-web.pdf`（web）：414,694 字节，
  SHA-256 7e6add60501728e2ccdc85e90e4024bbc52db565a887e72a004f154238ac8bca
- `2026-w49-es-it.text.md`：45,067 字节，1,477 行，
  SHA-256 c89b911c1f4012b2f193e4bfb3b26245c199542e94d0b57fb73ec75e917c7857
- `ABSTRACT.txt`：427 字节，一行 it，无 ASCII 双引号，
  SHA-256 c6f7c911ee55e3ee55018f105c0f59658618a78f301ed6e4a7f59a5d6b87ea52
- 8 个 SVG：p1 9a2d0c80…（35,181 B）、p2 23c7ff9c…（34,145 B）、
  p3 90ab3bd6…（482,257 B）、p4 0976096c…（31,834 B）、
  p5 a0cb7d1d…（29,099 B）、p6 c3e3c80e…（35,101 B）、
  p7 a3f9aace…（93,746 B）、p8 39ed969b…（260,512 B）。
- 8 张 `cards/*.png`（1950×2700）；构建源码、assets/、本 KIT 均在
  `production/2026-w49/2026-w49-es-it/`。未 insert、未推送、未改核心。
