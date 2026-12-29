# WEEKLY-KIT — La Lucerna · VOL.11 · es-it（2027-w01）

刊期：2027-01-04（周一）至 2027-01-10（周日）。目标语：西班牙语（es）；
读者母语：意大利语（it）。核心层与 core-es 逐字一致，讲解层意语原生撰写。
构建者自查本，不是最终定稿——独立校对由协调员另派。接手记录见 SYNC-LOG.md。

## 1. Spec

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿
  #37402f、橄榄 #46581f、Newsreader / UnifrakturMaguntia；无 CJK 可见
  文字，CJK 字体仅承载 U+3000 等家具字符）。刊名 La Lucerna（西语冠词
  La）。VOL.11。徽章 TESTI IN SPAGNOLO / SPIEGAZIONI IN ITALIANO —
  L'EDIZIONE PER I LETTORI ITALIANI，页脚 SETTIMANALE SPAGNOLO
  VOL.11 + Pagina N di 8，8 版齐。
- 文件：`content12.py`（P1+P2）、`content34.py`（P3+P4）、
  `content56.py`（P5+P6）、`content7.py`（P7）、`content8.py`（P8）；
  `bslib4.py`、`svglib.py`、`run.py`、`render.py`、`dump_reg.py`、
  `checks.py`。翻译表在 scratch（map.json + apply_map.py，两阶段核次数）。
- 练习：150 题，统一编号 1–150，登记表生成 P8 答案。按级别 A2 43 /
  B1 79 / B2 28；按版 P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、
  P8 38；按题型 Completare frasi 51、Scelta multipla 52、Abbinare
  parole 12、Trasformare frasi 9、Vero o falso 4、Cloze (scelta) 13、
  Formare frasi 4、Traduci 4、Scrivi 1。P8 范文 83 词（题面要求 80–100）。
- P8 答案最小字号实测 10.12 pt（SOP §1.1 下限 9.75 pt，按步骤 4 记录）；
  P8 答案末行 baseline 实测 y=2550.38 px，页脚线 y=2596，间距 45.62 px。

## 2. Contents（逐版，与核心同）

内容与 core-es KIT §2 逐项相同（P1 cabalgata 头条、P2 roscón 与返校、
P3 Alcoy 最古老巡游、P4 Copa 十六强与 Liga J19、P5 写信与退换货、
P6 El Niño 与 rebajas 数字、P7 ir a/carroza-me gustaría/aunque-para que、
P8 评估 38 题），仅讲解层为意大利语。金句 8 句逐字摘自本期 P1–P6，
意语译文各一行（P7）。

## 3. 趋势与事实来源

同 core-es KIT §4（趋势池 hidden_files/w01/trend-es.md）。日期星期
`date -d`（Europe/Madrid）复核：2027-01-04 周一、01-05 周二、01-06
周三、01-07 周四、01-08 周五、01-09 周六、01-10 周日、01-11 周一、
01-14 周四。截止/状态语义：rebajas 日期为往年惯例（per consuetudine，
不写成已公告）、roscón 价格为 12 月快照、El Niño 与比赛结果均为
TO-FILL，不预写。核心西语数字保持原样（200.000、37.922）。

## 4. 图片授权（只用核心 PD/CC0，未新增）

同 core-es KIT §5：P1 velazquez_magos.jpg（PD，Velázquez 1619）、
P3 alcoy_vista.jpg（CC0，Zarateman）、P5 编辑部线描话筒、
P7 book_hours.jpg（PD）、P8 swan_pen.jpg（PD）、顶栏 lucerna-moth.svg。

## 5. TO-FILL 清单（SVG 与文本导出各 11 处，与核心同槽位，逐字保留）

1. P1 正文：cabalgata 出席与天气（1-5 晚后，市政来源）。
2. P3 正文：Alcoy 巡游氛围与出席（1-5 晚后）。
3. P4 正文×2+侧栏×2+日程表+表注（6 处）：Copa 十六强 1-5–1-7 与
   LaLiga 第 19 轮 1-8–1-10 比分（赛后，官方来源）。
4. P6 正文×2+时间线（3 处）：El Niño 中奖号码（1-6 12:00 后官方名单）
   与 rebajas 确认日期/首日销售（1-7 起）。

## 6. Build 复现命令

```sh
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-es-it
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python checks.py
# 渲染前：free -m（available ≥500MB）+ 原子 mkdir tools/render.lock.d 写 owner.txt，前台紧轮询，渲染完释放自己的锁
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2027-w01/core-es --core-svg production/2027-w01/core-es/svg --out <scratch>/freeze-base
tools/venv/bin/python tools/freeze.py diff --core-svg production/2027-w01/core-es/svg --edition-svg production/2027-w01/2027-w01-es-it/svg --json <scratch>/freeze-diff.json
tools/venv/bin/python tools/p8.py compare --core-p8 production/2027-w01/core-es/svg/p8-ejercicios.svg --edition-p8 production/2027-w01/2027-w01-es-it/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2027-w01/2027-w01-es-it/svg --json <scratch>/occlusion.json
tools/venv/bin/python tools/boxtitle_check.py production/2027-w01/2027-w01-es-it --json-dir <scratch>
tools/venv/bin/python tools/spill_sweep.py production/2027-w01/2027-w01-es-it --json-dir <scratch>
tools/venv/bin/python tools/style_check.py production/2027-w01/2027-w01-es-it/La-Lucerna-VOL11-es-it.pdf production/2027-w01/2027-w01-es-it/svg
tools/venv/bin/python tools/pdf_edge_scan.py production/2027-w01/2027-w01-es-it
pdftotext production/2027-w01/2027-w01-es-it/La-Lucerna-VOL11-es-it.pdf - | wc -c
pdftotext production/2027-w01/2027-w01-es-it/La-Lucerna-VOL11-es-it-web.pdf - | wc -c
```

## 7. Measurements（实测）

- run.py：零 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；MODELO 83 词。
  Flow ends P1-headline 1715/1828、P1-citas 2227/2300、P1-quiz
  2491/2560、P2-feature 1535/1540、P2-ex 2290/2580、P3-main
  1537/1560、P3-ex col2 2260/2580、P4-main 1000/1080、P4-ex
  1865/2580、P5-main 1403/1560、P5-ex col2 2288/2580、P6-main
  1322/1540、P6-ex 2434/2580、P7 a2/b1/b2 1388/1355/1477
  （bottom 1850）、P8-ex 970/1252、P8-keys 2411/2560。
- freeze baseline：8/8 SVG byte-identical（核心完整性复核通过）。
- freeze diff：新增 CJK 字符 7，全部为 U+3000 全角空格（家具分隔），
  无汉字；新增 Latin 串 446（意语讲解层）。
- p8.py compare：core 150 noted / edition 150 noted，status CLEAN，
  missing=[] extra=0 uncertain=[]，keydiff=[137, 138]（翻译题意语
  参考答案，预期）；p8 extract 150/150。
- occlusion_audit：阳性对照自检 OK（6 类 planted 全触发）；0 flags，
  NEW vs core 0。boxtitle_check：47 titles / 295 body lines，
  0 DEFECT / 0 OBSERVE / 0 marginal。spill_sweep：38 boxes，
  145 candidates，0 SPILL（145 OBSERVE）。
- style_check：8 页，纸色 #fbfaf6，徽章 141（A2 40 / B1 76 / B2 25）
  错配 0，CJK 可见字符 0；字号下限 P1/P3/P5/P7 11.62pt、P2/P4/P6
  12.75pt、P8 10.12pt。pdf_edge_scan：8 页，0 TOUCH 0 NEAR。
- checks.py PASS：8 SVG、徽章 ×1、页脚 ×8、TO-FILL 11、CJK 汉字 0、
  ABSTRACT 单行无 ASCII 双引号。
- pdftotext print 与 web 逐字节一致，52,501 字节。
- 字体：Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC 子集
  （仅家具字符）；web 版 Lucerna* 子集改名版，pdffonts 全部 emb/sub/uni。
- print PDF `La-Lucerna-VOL11-es-it.pdf`：532,549 B，8 页（raw
  2,163,499 → flate_to_jpeg q80）。
- web PDF `La-Lucerna-VOL11-es-it-web.pdf`：297,364 B，8 页（raw
  703,919 → flate_to_jpeg q80），文字层 52,501 B。
- text `2027-w01-es-it.text.md`：51,486 B。
- ABSTRACT.txt：282 B，意语单行，无 ASCII 双引号。
- SHA-256：text
  `c93d0d6c1232875bd8c0d08c09e9a386bbbe8a373813e2e2ca7e3358c40ef350`；
  print `5763680bfeb0d87a9139c1d2c6bf6c990a87c67b437dfdf791022490ba84f549`；
  web `d5d4ef743c108ed4b8368f060b19211f06c5dfdaeb9c2eaff75463c01ebac411`；
  ABSTRACT `de425714b867a8359d3431a6b48442566fa3c364d365b0b6f79c75ccdca4155b`。
- 核心四 SHA（core-es，FINAL）：text
  `be1c71f8238f647d14d6280e35878346d98a4b89a6fa9029b3920a7cbfe05976`
  （51,131 B）；print
  `7d568f062ac854a046e6f0ce35e160c4200fa408951fe53d80b711de6c41b89c`
  （2,474,576 B）；web
  `ae987e3ee205de049491b3068f9194dc4b92853603321b744eade2a43e8639d7`
  （702,615 B）；ABSTRACT
  `e0fb7a23968bf71b0fec0801b5ee0614e6a7089e4d9b0f52843b6093cd8a2783`
  （244 B）。
- SVG SHA-256：p1 8255d1b609d455ed92ebbaf04ccf292678c02c96d29eb6a1d297997c27867058；
  p2 bb212a01356342605f7cbf034939d6a6c565c0dcf1d203835242cb7231f77e32；
  p3 67b8e9aba7bbb97647d24737e761ce82c2786378b564fb95dbfed26e32ccb058；
  p4 2b9dec2893225f81fb5910500f937fbe426eed2132798f8477b1f3d7de6ff960；
  p5 f37ac510e18307de877fa3ddf402669efdacc71fcded9f690b6bd2f887ef22de；
  p6 6e546c63feffb9c7505df369f0182efce40118b229d5d35af85ba4553e7324d1；
  p7 321a990bb894333aaf806354cbe4c122eff39560f9a705aadfef06e96d5db102；
  p8 4e05f5bd88f7222748400b1a87466adfb333db41ece05facb1a9ec146543530c。

## 8. Proofread record

见 `proofread-round1.md`（构建者自校：全文本精读、150 答案逐题复算、
8 卡看图）。不自认证 FINAL，独立校对由协调员另派。

## 9. 观察项（保留未改）

- P7 读者来信披露保留西语原文 + 意语注；Marta 示例信西语正文冻结
  （含 Pekín 与全角括号）。
- P2 ¿SABÍAS QUE…?、HABLAR DE LA SEMANA、Ojo 日期说明、P4 PARA
  SEGUIR 等西语框为核心层，与 es-fr/es-de 同法保留。
- P7 中栏下半留白较大，核心版式密度，非缺陷。
- P1 目录 Pág. 8 级别标 todos，核心原样。
