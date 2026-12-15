# WEEKLY-KIT — La Lucerna · VOL.9 · es-fr（W52）

刊期：2026-12-21（周一）至 2026-12-27（周日）。目标语：西班牙语（es）；
读者母语：法语（fr）。核心层与 core-es 逐字节一致，讲解层法语原生撰写。
构建者自查本，不是最终定稿——独立校对由协调员另派。接手记录见 SYNC-LOG.md。

## 1. Spec

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿
  #37402f、橄榄 #46581f、Newsreader / UnifrakturMaguntia；无 CJK 可见
  文字，CJK 字体仅承载 U+3000 等家具字符）。刊名 La Lucerna（西语冠词
  La）。VOL.9。徽章 TEXTES EN ESPAGNOL / EXPLICATIONS EN FRANÇAIS，
  页脚 HEBDOMADAIRE ESPAGNOL VOL.9 + Page N sur 8，8 版齐。
- 文件：`content12.py`（P1+P2）、`content34.py`（P3+P4）、
  `content56.py`（P5+P6）、`content7.py`（P7）、`content8.py`（P8）；
  `bslib4.py`、`svglib.py`、`run.py`、`render.py`、`dump_reg.py`、
  `checks.py`。翻译表在 scratch（map.json + apply_map.py，两阶段核次数）。
- 练习：150 题，统一编号 1–150，登记表生成 P8 答案。按级别 A2 48 /
  B1 74 / B2 28；按版 P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、
  P8 38；按题型 Compléter 47、Choix multiple 52、Associer 16、Former
  7、Transformer 6、Vrai ou faux 4、Texte à trous 13、Traduction 4、
  Écriture 1。P8 范文 89 词（题面要求 80–100）。
- P8 答案最小字号实测 10.12 pt（SOP §1.1 下限 9.75 pt，按步骤 4 记录）。

## 2. Contents（逐版，与核心同）

内容与 core-es KIT §2 逐项相同（头条 El Gordo、P2 Navidad en casa、
P3 Corazonada 与市集、P4 LaLiga 休赛与 San Silvestre、P5 二手礼物与
Stranger Things、P6 新议会与概率税、P7 将来时/compartir/cuando+虚拟式、
P8 评估 38 题），仅讲解层为法语。金句 8 句逐字摘自本期 P1–P6，法语
译文各一行（P7）。

## 3. 趋势与事实来源

同 core-es KIT §4（趋势池 hidden_files/w52/trend-es.md）。日期星期
`date -d`（Europe/Madrid）复核：12-21 周一、22 周二、23 周三、24 周四、
25 周五、26 周六、27 周日、28 周一、31 周四；2027-01-01 周五、01-05
周二、01-06 周三、03-22 周一。法语数字格式：千分空格（400 000）、
小数逗号（8,6 %）、百分比前空格。截止语义：市集 jusqu'au 31 déc.
inclus、奖金 réclamables jusqu'au 22 mars 2027 inclus、党团 dans les
cinq jours。模态：se plantea → envisage（不弱化为将来时断言）。

## 4. 图片授权（只用核心 PD/CC0，未新增）

同 core-es KIT §5：P1 teatro_real1890.jpg（PD）、P7 book_hours.jpg
（PD）、P8 swan_pen.jpg（PD）、P3/P5 编辑部线描、顶栏 lucerna-moth.svg。

## 5. TO-FILL 清单（SVG 与文本导出各 10 处，与核心同槽位，逐字保留）

1. P1 正文：El Gordo 号码与售票地点（12-22 开奖后，SELAE/Loterías 官方）。
2. P2 正文：国王致辞主题（12-24 21:00 后，Casa Real 正式文本）。
3. P2 正文：OCU 第三次价格测量（OCU 发布后）。
4. P3 正文：《Jumanji: Mundo abierto》首周末票房。
5. P4 正文 + 结果框 + 表注（3 处）：LaLiga 第 17 轮赛果含 Athletic–Betis。
6. P4 正文：San Silvestre Salmantina 成绩（12-27 赛后）。
7. P6 正文：29-N 正式宣告完成时间与官方公布（专责填数任务；本版只同步
   状态：12-14 截稿宣告未完成，不印任何党派席位为正式结果）。
8. P6 正文：Congreso 与 Senado 主席人选（12-23 会议后）。

## 6. Build 复现命令

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-es-fr
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python checks.py
# 渲染前：free -m（available ≥500MB）+ 原子 mkdir tools/render.lock.d 写 owner.txt，前台紧轮询，渲染完释放自己的锁
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w52/core-es --core-svg production/2026-w52/core-es/svg --out <scratch>/freeze-base
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w52/core-es/svg --edition-svg production/2026-w52/2026-w52-es-fr/svg --json <scratch>/freeze-diff.json
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w52/core-es/svg/p8-ejercicios.svg --edition-p8 production/2026-w52/2026-w52-es-fr/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w52/2026-w52-es-fr/svg --json <scratch>/occlusion.json
tools/venv/bin/python tools/boxtitle_check.py production/2026-w52/2026-w52-es-fr --json-dir <scratch>
tools/venv/bin/python tools/spill_sweep.py production/2026-w52/2026-w52-es-fr --json-dir <scratch>
tools/venv/bin/python tools/style_check.py production/2026-w52/2026-w52-es-fr/La-Lucerna-VOL9-es-fr.pdf production/2026-w52/2026-w52-es-fr/svg
tools/venv/bin/python tools/pdf_edge_scan.py production/2026-w52/2026-w52-es-fr
pdftotext production/2026-w52/2026-w52-es-fr/La-Lucerna-VOL9-es-fr.pdf - | wc -c
pdftotext production/2026-w52/2026-w52-es-fr/La-Lucerna-VOL9-es-fr-web.pdf - | wc -c
```

## 7. Measurements（实测，接手后全量复跑）

- run.py：零 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；MODELO 89 词；
  8 SVG 与接手前逐字节一致（可复现）。Flow ends P1-headline 1743/1828、
  P1-citas 2296/2300、P1-quiz 2491/2560、P2-ex 2356/2580、P3-ex col2
  2554/2580、P4-ex 1954/2580、P5-ex col2 2406/2580、P6-ex 2463/2580、
  P7 a2/b1/b2 1385/1477/1605（bottom 1850）、P8-ex 1054/1252、
  P8-keys 2533/2560。
- freeze baseline：8/8 SVG byte-identical（核心完整性复核通过）。
- freeze diff：新增 CJK 字符 9，全部为 U+3000 全角空格（家具分隔），
  无汉字；新增 Latin 串 480（法语讲解层）。
- p8.py compare：core 150 noted / edition 150 noted，status CLEAN，
  missing=[] extra=0 uncertain=[]，keydiff=[137, 138]（翻译题法语
  参考答案，预期）。
- occlusion_audit：阳性对照自检 OK（6 类 planted 全触发）；0 flags，
  NEW vs core 0。boxtitle_check：47 titles / 337 body lines，0 DEFECT /
  0 OBSERVE / 0 marginal。spill_sweep：38 boxes，172 candidates，
  0 SPILL（172 OBSERVE）。
- style_check rc=0：8 页，纸色 #fbfaf6，徽章 138（A2 42 / B1 71 /
  B2 25）错配 0，CJK 可见字符 0；字号下限 P1/P3/P5/P7 11.62pt、
  P2/P4/P6 12.75pt、P8 10.12pt。pdf_edge_scan：8 页，0 TOUCH 0 NEAR。
- checks.py PASS：8 SVG、徽章 ×1、页脚 ×8、TO-FILL 10、CJK 汉字 0、
  ABSTRACT 单行无 ASCII 双引号。
- pdftotext print 与 web 逐字节一致，55,810 字节。
- 字体：Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC 子集
  （仅家具字符）；web 版 Lucerna* 子集改名版，pdffonts 全部 emb/sub/uni。
- print PDF `La-Lucerna-VOL9-es-fr.pdf`：464,180 B，8 页（raw
  1,041,069 → flate_to_jpeg q80）。
- web PDF `La-Lucerna-VOL9-es-fr-web.pdf`：281,081 B，8 页（raw
  418,352 → flate_to_jpeg q80），文字层 55,810 B。
- text `2026-w52-es-fr.text.md`：54,838 B。
- ABSTRACT.txt：315 B，法语单行，无 ASCII 双引号。
- SHA-256：text
  `e4d357e40dc08639bc91975156959ea8a3f98ddc1205330ea8c24d5e73b333a2`；
  print `c24db70e04d8ab8733f2cccd9e717d85fa6ae7ce5e1bad0320cbfba232f1bb3e`；
  web `fbdffdf3167c9b4f32867126c59f8c75cd2bc6f64c1417de6365fcb0658c4a1c`；
  ABSTRACT `42d217eecbfce207d3ef87e60fdde72e7d0f94a4b582355c92943a0b49af33b5`。
- SVG SHA-256：p1 857712925ee628f7ffe6bd8d2df3891bd71ec25639f121350f703db6922c906e；
  p2 f8553d20cb6116809a5d31ba1de49e63f69c42228c5f9f35420399a9f70b8065；
  p3 63003224312e600a3bdf762b35e45fa9841d5149aa0bc613aa0dc3f2c5f176dc；
  p4 3a82404215ac5941336e87e585c32c060b1fd7b5891deb605d9fa0d19435d87f；
  p5 6ba267dc873a834b15f806b039b4b42fcb1dc8031391ec9ca1bbec87b456e9ff；
  p6 b12a648db1080bf11cb40ae6c4bb9235c91f12896a2df9c0076eb02760c31bc9；
  p7 f7c55b2f7695e2dbafb9b5c1ec8fc2e4efaba9310a539c58766b0b89e73f0179；
  p8 fa176f2da082fcba7be87f7f758e12fca799ae3901ee4eb2117c85c4f81e4380。

## 8. Proofread record

见 `proofread-round1.md`（构建者自校：全文本精读、150 答案逐题复算、
缺陷类专项；接手方复核法语层 482 行变更 + 8 卡看图）。不自认证
FINAL，独立校对由协调员另派。

## 9. 观察项（保留未改）

- P1 数字框法语注「205 séries ; 100 000 numéros」未译 1.807 奖金球
  （西语原文同框有 1.807 bolas de premios）；非错误，信息略省。
- P1 CINCO CLAVES 绿条为核心原设计，非遮挡。
- FIX-LOG.md 为核心副本（核心第 2 轮修复记录），随核心源一同拷入，
  内容指核心而非本版。
