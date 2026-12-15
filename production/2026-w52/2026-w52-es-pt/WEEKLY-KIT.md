# WEEKLY-KIT — La Lucerna · VOL.9 · es-pt（W52）

刊期：2026-12-21（周一）至 2026-12-27（周日）。目标语：西班牙语（es）；
读者母语：葡萄牙语（pt）。核心层与 core-es 逐字节一致，讲解层葡语
原生撰写。构建者自查本，不是最终定稿——独立校对由协调员另派。
接手记录见 SYNC-LOG.md。

## 1. Spec

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、
  书绿 #37402f、橄榄 #46581f、Newsreader / UnifrakturMaguntia；无
  CJK 可见文字，CJK 字体仅承载 U+3000 等家具字符）。刊名
  La Lucerna（西语冠词 La）。VOL.9。徽章 TEXTOS EM ESPANHOL /
  EXPLICAÇÕES EM PORTUGUÊS，页脚 SEMANÁRIO ESPANHOL VOL.9 +
  Página N de 8，8 版齐。
- 文件：`content12.py`（P1+P2）、`content34.py`（P3+P4）、
  `content56.py`（P5+P6）、`content7.py`（P7）、`content8.py`（P8）；
  `bslib4.py`、`svglib.py`、`run.py`、`render.py`、`dump_reg.py`、
  `checks.py`。翻译表在 scratch（map.json + apply_map.py，两阶段
  核次数）。
- 练习：150 题，统一编号 1–150，登记表生成 P8 答案。按级别
  A2 48 / B1 74 / B2 28；按版 P1 10、P2 18、P3 18、P4 18、P5 18、
  P6 18、P7 12、P8 38；按题型 Completar frases 47、Múltipla
  escolha 52、Emparelhamento 16、Construir frases 7、Transformar
  frases 6、Verdadeiro ou falso 4、Completar o texto 13、
  Traduzir 4、Redação 1。P8 范文 89 词（题面要求 80–100）。
- P8 答案最小字号实测 10.12 pt（SOP §1.1 下限 9.75 pt，按步骤 4
  记录）。P8 答案流末行 y=2519（bottom 2560）。

## 2. Contents（逐版，与核心同）

内容与 core-es KIT §2 逐项相同（头条 El Gordo、P2 Navidad en
casa、P3 Corazonada 与市集、P4 LaLiga 休赛与 San Silvestre、
P5 二手礼物与 Stranger Things、P6 新议会与概率税、P7 将来时 /
compartir / cuando+虚拟式、P8 评估 38 题），仅讲解层为葡语。
金句 8 句逐字摘自本期 P1–P6，葡语译文各一行（P7）。

## 3. 趋势与事实来源

同 core-es KIT §4（趋势池 hidden_files/w52/trend-es.md）。日期
星期 `date -d`（Europe/Madrid）复核：12-21 周一、22 周二、23
周三、24 周四、25 周五、26 周六、27 周日、28 周一、31 周四；
2027-01-01 周五、01-05 周二、01-06 周三、03-22 周一。葡语数字
格式：小数逗号（8,6%、42,7%、24,6%）、千分点与西语原文同形
（400.000、2.870 milhões）、百分比葡语注内无空格（56% pondera）。
截止语义：市集 até 31 dez. / fecha a 23 dez.、报名 inscripción
hasta el miércoles 23 a las 23:00（核心原文）、奖金 Prazo para
levantar: até 22 de março de 2027、党团 formam-se em cinco dias。
模态：se plantea → pondera（考虑，不弱化为将来时断言；P5 框、
题 65/79/128 简析一致）。presentimiento / corazonada →
pressentimento（P1/P3/P7/P8 一致，含 corazón/coração 词内提示）。
时态讲解：ir a + infinitivo 对 vou/vais/vamos/vão/vai、pretérito
perfeito composto、futuro（jantarei/escreveremos）、cuando +
conjuntivo、condicional de cortesia（gostaria de ter）。

## 4. 图片授权（只用核心 PD/CC0，未新增）

同 core-es KIT §5：P1 teatro_real1890.jpg（PD）、P7
book_hours.jpg（PD）、P8 swan_pen.jpg（PD）、P3/P5 编辑部线描、
顶栏 lucerna-moth.svg。图注与出处行保留西语核心层（与 es-fr /
es-en 同家族惯例）。

## 5. TO-FILL 清单（SVG 与文本导出各 10 处，与核心同槽位，逐字保留）

1. P1 正文：El Gordo 号码与售票地点（12-22 开奖后，
   SELAE/Loterías 官方）。
2. P2 正文：国王致辞主题（12-24 21:00 后，Casa Real 正式文本）。
3. P2 正文：OCU 第三次价格测量（OCU 发布后）。
4. P3 正文：《Jumanji: Mundo abierto》首周末票房。
5. P4 正文 + 结果框 + 表注（3 处）：LaLiga 第 17 轮赛果含
   Athletic–Betis。
6. P4 正文：San Silvestre Salmantina 成绩（12-27 赛后）。
7. P6 正文：29-N 正式宣告完成时间与官方公布（专责填数任务；
   本版只同步状态：12-14 截稿宣告未完成，不印任何党派席位为
   正式结果，P6 明文 no imprime escaños por partido como
   resultado oficial）。
8. P6 正文：Congreso 与 Senado 主席人选（12-23 会议后）。

## 6. Build 复现命令

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-es-pt
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python checks.py
# 渲染前：available ≥500MB + 原子 mkdir tools/render.lock.d 写 owner.txt，前台紧轮询，渲染完释放自己的锁
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w52/core-es --core-svg production/2026-w52/core-es/svg --out <scratch>/freeze-base
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w52/core-es/svg --edition-svg production/2026-w52/2026-w52-es-pt/svg --json <scratch>/freeze-diff.json
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w52/core-es/svg/p8-ejercicios.svg --edition-p8 production/2026-w52/2026-w52-es-pt/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w52/2026-w52-es-pt/svg --json <scratch>/occlusion.json
tools/venv/bin/python tools/boxtitle_check.py production/2026-w52/2026-w52-es-pt --json-dir <scratch>
tools/venv/bin/python tools/spill_sweep.py production/2026-w52/2026-w52-es-pt --json-dir <scratch>
tools/venv/bin/python tools/style_check.py production/2026-w52/2026-w52-es-pt/La-Lucerna-VOL9-es-pt.pdf production/2026-w52/2026-w52-es-pt/svg
tools/venv/bin/python tools/pdf_edge_scan.py production/2026-w52/2026-w52-es-pt
pdftotext production/2026-w52/2026-w52-es-pt/La-Lucerna-VOL9-es-pt.pdf - | wc -c
pdftotext production/2026-w52/2026-w52-es-pt/La-Lucerna-VOL9-es-pt-web.pdf - | wc -c
```

scratch：/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-es-pt/

## 7. Measurements（实测，接手后全量复跑）

- 核心 core-es 四 SHA 与派单一致：text
  `57d9c792bc17a8eaffed6ba498c9e71b91292115230386fb1b37d2d1b20ede5f`；
  print
  `b0b9ba23aa110bccb6ee51c4ec0d2f7c37c8cfc45970235587d2abbd894a9c57`；
  web
  `be76b5d67fc5e7172164686d1b8d77dd6e0e96989926e2cd90f0a84ef2927e86`；
  ABSTRACT
  `4d55d5eb1ba4064da3cf2415c33486a6e30af5c0bc7538f3248f7e995a1ae988`。
- run.py：零 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；MODELO
  89 词。Flow ends P1-headline 1743/1828、P1-citas 2296/2300、
  P1-quiz 2491/2560、P2-ex 2356/2580、P3-ex col2 2554/2580、
  P4-ex 1954/2580、P5-ex col2 2406/2580、P6-ex 2463/2580、
  P7 a2/b1/b2 1385/1477/1605（bottom 1850）、P8-ex 1054/1252、
  P8-keys 2519/2560。
- freeze baseline：8/8 SVG byte-identical（核心完整性复核通过）。
- freeze diff：新增 CJK 字符 9，全部为 U+3000 全角空格（家具
  分隔），无汉字；新增 Latin 串 489（葡语讲解层）。
- p8.py compare：core 150 noted / edition 150 noted，status
  CLEAN，missing=[] extra=0 uncertain=[]，keydiff=[137, 138]
  （翻译题葡语参考答案 Partilhar dá-nos a vida / Na quarta-feira
  constituem-se as novas Cortes，预期）。
- occlusion_audit：阳性对照自检 OK（6 类 planted 全触发）；
  0 flags。boxtitle_check：47 titles / 337 body lines，
  0 DEFECT / 0 OBSERVE / 0 marginal。spill_sweep：38 boxes，
  167 candidates，0 SPILL（167 OBSERVE）。
- style_check rc=0：8 页，纸色 #fbfaf6，徽章 138（A2 42 /
  B1 71 / B2 25）错配 0，CJK 可见字符 0；字号下限 P1/P3/P5/P7
  11.62pt、P2/P4/P6 12.75pt、P8 10.12pt。pdf_edge_scan：8 页，
  0 TOUCH 0 NEAR。
- checks.py PASS：8 SVG、徽章/页脚葡语、TO-FILL 10、CJK 汉字
  0、ABSTRACT 单行无 ASCII 双引号。
- pdftotext print 与 web 逐字节一致，55,525 字节（cmp identical）。
- 字体：Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC
  子集（仅家具字符）；web 版 Lucerna* 子集改名版，pdffonts
  全部 emb/sub/uni。
- print PDF `La-Lucerna-VOL9-es-pt.pdf`：465,196 B，8 页（raw
  1,042,085 → flate_to_jpeg q80）。
- web PDF `La-Lucerna-VOL9-es-pt-web.pdf`：282,062 B，8 页（raw
  419,333 → flate_to_jpeg q80），文字层 55,525 B。
- text `2026-w52-es-pt.text.md`：54,550 B。
- ABSTRACT.txt：280 B，葡语单行，无 ASCII 双引号。
- SHA-256：text
  `140b2fd0411b88085bda5bcf3b38da2efe6c4ede789a33b1bc0362c77b1eb28b`；
  print
  `73c21900ab56a1e0d3f215a00c4aa5317d460e63a2734a83d8777cb997b2aa73`；
  web
  `daf149e40477c351d1ab6dcd296c7fddda3a95e4ba251f8297056cdc346dec6d`；
  ABSTRACT
  `a6b70301133bc7e43408444405f7740c0e12ed18e006cc3d01c04a8f6062e0ce`。
- SVG SHA-256：p1
  471f20c57216ed36c719c940c029f2d2e97eeba69ccb966c219e3eafdc2f37cd；
  p2 af8c833257c9e08efce7b80d16e287b87d0363cb3bcff3f2923596b678ca86c7；
  p3 516cb7a9c632e9f7bfee70eed39ac1693bb5ecb9ea02eba762c1d7a45dd15754；
  p4 078929c7a15845fdbf93e004f1f35f3f94b4bbfaa3a1b48024fc122ca8728aba；
  p5 4117853a601f94275d06c4929e0c872b6a9bcde38a01c7357b193e4d0a1e3991；
  p6 9166879dc3dea2d82a908f228c529ad1fb70fdb64730350513d1ef2ec228bb9c；
  p7 af097792349c80ff7bed66c0fe0f6470588092a68e576794b43bcbf0f182999c；
  p8 cc083e31a7dd8ba04f7591620ca332b3286729dcbc57f5b11b266f9553991e71。
- 8 卡目检：无溢出、重叠、压页脚；图与出处齐。

## 8. Proofread record

见 `proofread-round1.md`（构建者自校：核心对葡语层全 diff 精读、
150 答案逐题核、缺陷类专项、8 卡看图）。不自认证 FINAL，独立
校对由协调员另派。

## 9. 观察项（保留未改）

- P1 数字框葡语注「205 séries; 1.807 bolas de prémios」未译
  100.000 号码（西语原文同框有）；非错误，信息略省。
- P7 示例信 Marta estudio español en Pekín 为核心原文（编辑部
  示例，已明示 exemplo），讲解层葡语。
- 图注/出处行西语核心层，与同家族 es-fr/es-en 一致。
