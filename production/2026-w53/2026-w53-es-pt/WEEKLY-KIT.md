# WEEKLY-KIT — La Lucerna · VOL.10 · es-pt（W53）

刊期：2026-12-28（周一）至 2027-01-03（周日）。目标语：西班牙语（es）；
读者母语：葡萄牙语（pt，欧葡）。核心层与 core-es 逐字节一致，讲解层葡语
原生撰写。构建者自查本，不是最终定稿——独立校对由协调员另派。
接手记录见 SYNC-LOG.md。

## 1. Spec

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、
  书绿 #37402f、橄榄 #46581f、Newsreader / UnifrakturMaguntia；无
  CJK 可见文字，CJK 字体仅承载 U+3000 等家具字符）。刊名
  La Lucerna（西语冠词 La）。VOL.10。徽章 TEXTOS EM ESPANHOL /
  EXPLICAÇÕES EM PORTUGUÊS，页脚 SEMANÁRIO ESPANHOL VOL.10 +
  Página N de 8，8 版齐。家具/ABSTRACT 框架照 W52 es-pt（VOL.9→VOL.10）。
- 文件：`content12.py`（P1+P2）、`content34.py`（P3+P4）、
  `content56.py`（P5+P6）、`content7.py`（P7）、`content8.py`（P8）；
  `bslib4.py`、`svglib.py`、`run.py`、`render.py`、`dump_reg.py`、
  `checks.py`。翻译表在 scratch（map.json + apply_map.py，两阶段
  核次数，281 条）。
- 练习：150 题，统一编号 1–150，登记表生成 P8 答案。按级别
  A2 43 / B1 79 / B2 28；按版 P1 10、P2 18、P3 18、P4 18、P5 18、
  P6 18、P7 12、P8 38；按题型 Completar frases 51、Múltipla
  escolha 52、Emparelhamento 12、Transformar frases 9、Verdadeiro
  ou falso 4、Completar o texto 13、Construir frases 4、Traduzir 4、
  Redação 1。P8 范文 83 词（题面要求 80–100）。
- P8 答案最小字号实测 10.12 pt（SOP §1.1 下限 9.75 pt，按步骤 4
  记录）。P8 答案末行 baseline 实测 y=2552.04 px，页脚线 y=2596，
  间距 43.96 px。
- P8 note 148 讲解层 in-map 更正为 Puerta del Sol（核心层 la plaza
  同错已裁定）：「¿dónde está la Puerta del Sol? Onde fica a Puerta
  del Sol?」，不写 la plaza。
- excerpt（入仓时逐字抄已发布 donor es-en frontmatter，exercises=150）：
  "El jueves 31 de diciembre, España come doce uvas a medianoche. Una
  uva por cada campanada, un deseo por cada mes."

## 2. Contents（逐版，与核心同）

内容与 core-es KIT §2 逐项相同（头条 Doce uvas、P2 Inocentes y uvas、
P3 Puerta Santa、P4 San Silvestre 与双德比、P5 Bromas y propósitos、
P6 El 1 de enero cambian los números、P7 将来时 / campanada·brindar·
tomar el pelo / cuando+虚拟式、P8 评估 38 题），仅讲解层为葡语。
金句 8 句逐字摘自本期 P1–P6，葡语译文各一行（P7），程序核查
.text.md 中每句出现 2 次（正文+P7），8/8。

## 3. 趋势与事实来源

同 core-es KIT §4（趋势池 hidden_files/w53/trend-es.md）。日期星期
`date -d`（Europe/Madrid）复核：2026-12-28 周一、12-30 周三、12-31
周四；2027-01-01 周五、01-02 周六、01-03 周日、01-05 周二、01-06
周三、01-07 周四、01-14 周四、07-25 周日。葡语数字格式：小数逗号
（5,3%、3,5%、4,0%、2,6%、28,67）、千分点与西语原文同形（1.286、
40.000、18.004）、百分比葡语注内无空格（+3,5%）。日期葡语写法
31 de dezembro / quinta-feira；金额 200 mil euros、15 milhões de
quilos。时态讲解：ir a + infinitivo 对 vou/vais/vamos/vão/vai、
futuro（abrirá/veremos/chegará/comerei）、pretérito perfeito composto
（pretérito perfecto）、cuando + conjuntivo、condicional de cortesia
（gostaria de）。cuesta de enero → a subida de janeiro（节后紧日子）；
tomar el pelo → gozar com alguém；campanada → badalada（与葡语
badalada 同形提示）；cabalgata → cortejo。

## 4. 图片授权（只用核心 PD/CC0，未新增）

同 core-es KIT §5：P1 puerta_sol1773.jpg（PD）、P3
santiago_quintana.jpg（CC0）、P5 编辑部线描话筒、P7 book_hours.jpg
（PD）、P8 swan_pen.jpg（PD）、顶栏 lucerna-moth.svg。图注与出处行
保留西语核心层（与同家族 es-de/es-en 一致）。

## 5. TO-FILL 清单（SVG 与文本导出各 11 处，与核心等值同序，逐字保留）

1. P1 正文：campanadas 收视（各台观众/份额）——2027-01-01 至 01-02。
2. P3 正文：Puerta Santa 开启仪式实况——12-31 11:30 后。
3. P3 正文：元旦档首周末票房——1-3 后。
4. P4 正文+侧栏+日程表+表注（5 处，同一组）：San Silvestre 成绩与
   LaLiga 第 18 轮 1-2/1-3 比分——赛后官方。
5. P6 正文+时间线（2 处，同一组）：12 月 IPC 预估——12-30 9:00 INE，
   定版 2027-01-14。

## 6. Build 复现命令

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-es-pt
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py <scratch>/reg.tsv
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text.py . 2026-w53-es-pt 2026-w53-es-pt.text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python checks.py
# 渲染前：available ≥500MB + 原子 mkdir tools/render.lock.d 写 owner.txt，渲染完释放自己的锁
/home/hatch/workspace/weekly-git/tools/venv/bin/python -u <scratch>/render_driver.py
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w53/core-es --core-svg production/2026-w53/core-es/svg --out <scratch>/freeze
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w53/core-es/svg --edition-svg production/2026-w53/2026-w53-es-pt/svg --json <scratch>/freeze-diff.json
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w53/core-es/svg/p8-ejercicios.svg --edition-p8 production/2026-w53/2026-w53-es-pt/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w53/2026-w53-es-pt/svg --core production/2026-w53/core-es/svg --json <scratch>/occlusion.json
tools/venv/bin/python tools/boxtitle_check.py production/2026-w53/2026-w53-es-pt --json-dir <scratch>
tools/venv/bin/python tools/spill_sweep.py production/2026-w53/2026-w53-es-pt --json-dir <scratch>
tools/venv/bin/python tools/style_check.py production/2026-w53/2026-w53-es-pt/La-Lucerna-VOL10-es-pt.pdf production/2026-w53/2026-w53-es-pt/svg
tools/venv/bin/python tools/pdf_edge_scan.py production/2026-w53/2026-w53-es-pt
pdftotext production/2026-w53/2026-w53-es-pt/La-Lucerna-VOL10-es-pt.pdf - | wc -c
pdftotext production/2026-w53/2026-w53-es-pt/La-Lucerna-VOL10-es-pt-web.pdf - | wc -c
```

scratch：/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-es-pt/

## 7. Measurements（实测）

- 核心 core-es FINAL（proofread-round6-independent），四 SHA 与 KIT
  一致：text
  `d4e937a0a0d109f972ad16dbed5f4562b83ccd6772f33c363b5b2b6a3cb8d58f`
  （51,241 B）；print
  `27a784aaa089b18b1f5bc589abf5a64b8174de3803c0899ca9fa7722c671d361`
  （2,087,228 B）；web
  `aef7041d6d0e9ff646b8a7f5885e02b9e8e43cdbfb518fb2dc1e8b08e5de13cd`
  （675,636 B）；ABSTRACT
  `14518432373d90e7f7579b2b70b1462fc87e3d977d214b808955f297cd6361ac`
  （270 B）。
- run.py：零 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE；
  TOTAL 150；MODELO 83 词。Flow ends P1-headline 1772/1828、
  P1-citas 2262/2300、P1-quiz 2491/2560、P2-feature 1519/1540、
  P2-ex 2290/2580、P3-main 1500/1560、P3-ex 2289/2580、
  P4-main 1071/1080、P4-ex 1983/2580、P5-main 1438/1560、
  P5-ex 2288/2580、P6-main 1315/1540、P6-ex 2434/2580、
  P7 a2/b1/b2 1322/1447/1509（bottom 1850）、P8-ex 899/1252、
  P8-keys 2550/2560。
- freeze baseline：8/8 SVG byte-identical（核心完整性复核通过）。
- freeze diff：新增 CJK 字符 9，全部为 U+3000 全角空格（家具
  分隔），无汉字；新增 Latin 串 463（葡语讲解层）。
- p8.py extract 150/150；compare：core 150 noted / edition 150
  noted，status CLEAN，missing=[] extra=0 uncertain=[]，
  keydiff=[137, 138]（翻译题葡语参考答案 Uma uva por badalada. /
  Na quinta-feira abre a Porta Santa.，预期）。
- occlusion_audit：阳性对照自检 OK（6 类 planted 全触发）；
  0 flags，NEW vs core 0。boxtitle_check：48 titles / 307 body
  lines，0 DEFECT / 0 OBSERVE / 0 marginal。spill_sweep：38 boxes，
  148 candidates，0 SPILL（148 OBSERVE）。
- style_check rc=0：8 页，纸色 #fbfaf6，徽章 141（A2 40 / B1 76 /
  B2 25）错配 0，CJK 可见字符 0；字号下限 P1/P3/P5/P7 11.62pt、
  P2/P4/P6 12.75pt、P8 10.12pt。pdf_edge_scan：8 页，0 TOUCH
  0 NEAR。
- checks.py PASS：8 SVG、徽章/页脚葡语、TO-FILL 11、CJK 汉字 0、
  note148 Puerta del Sol、ABSTRACT 单行无 ASCII 双引号。
  .text.md 内部语义 grep（SOP/proofread/occlusion/freeze/geometry/
  internal）= 0。
- pdftotext print 与 web 逐字节一致，54,291 字节（cmp identical）。
- 字体：Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC
  子集（仅家具字符）；web 版 Lucerna* 子集改名版，pdffonts
  全部 emb/sub/uni。
- print PDF `La-Lucerna-VOL10-es-pt.pdf`：550,125 B，8 页（raw
  2,373,174 → flate_to_jpeg q80）。
- web PDF `La-Lucerna-VOL10-es-pt-web.pdf`：302,408 B，8 页（raw
  705,803 → flate_to_jpeg q80），文字层 54,291 B。
- text `2026-w53-es-pt.text.md`：53,286 B。
- ABSTRACT.txt：304 B，葡语单行，无 ASCII 双引号。
- SHA-256：text
  `cf797625e80dc205d718bb7d1610c2da0153a792c91cfa406012b7791ee8ffd9`；
  print
  `9ac4768ecdf6d6009fb7f772c2a2b687331f1f35ed14b480a3d4ebf46e8ffb07`；
  web
  `f51058720e71b2f1de47bdfda5342cc7b07bd576afb8500c57a4824397d8895b`；
  ABSTRACT
  `eca3e532fb10bc0423765abe6a5987a6e771ac9af87c70b4c94cd34b73925a3f`。
- SVG SHA-256：p1
  d1641c76c8d6d8f12a4535ad81b980829cbec1ec6c5d6aba060ccb994a599766；
  p2 29b7eaeeecc3bf78f5452ae56851be91114b62b4d65e3eb6a87b21619aa0866f；
  p3 957b92aee95d9d24f58a9fa2e0e7846ccde0eba3fbe7935130f00bc57f199b6a；
  p4 9372218c9b66a2287b54a9b63e9e722766ef8dd237a053cf425cdf8aa32a8b3c；
  p5 8f0d5c99367b47474b5a0c26d4c47e39fc9aaf62d08bcf79fb9be281a3392c24；
  p6 f94ee6c2db5e0e0a8f43a432812d27b7093fa8df3830f9b227dcc5b11b816b09；
  p7 9beda2918eb2fd4450ee665826297745defc8018e68b21aebd43e5d1e46780be；
  p8 4896d1d5055cc22050ee6fc0b7b5a14506f598cbebd426f6d107f47b408c1abf。
- 8 卡目检：无溢出、重叠、压页脚；图与出处齐。P1 顶部中央行初版
  与日期行重叠，已缩短为「Todas as semanas　O que Espanha lê」
  并重渲复检。

## 8. Proofread record

见 `proofread-round1.md`（构建者自校：核心对葡语层全 diff 精读、
150 答案逐题核、缺陷类专项、8 卡看图）。不自认证 FINAL，独立
校对由协调员另派。
- round2 独立校对 NOT FINAL 3 处已修（2026-12-22，见
  FIX-LOG-round2.md）：P4 框括注改 elite em duas vagas de
  partida、P8 注 96 改 uma diferença de 0,1 pontos … é normal、
  P2 框括注改 a branca mais barata online；整期重渲、各门全重跑
  （§7 为修复后实测），待新一轮独立校对。

## 9. 观察项（保留未改）

- P7 示例信 Marta estudio español en Pekín 为核心原文（编辑部
  示例，已明示 exemplo），讲解层葡语。
- 图注/出处行西语核心层，与同家族 es-de/es-en 一致。
- 框题为排版缩短的葡语短题（Cinco chaves、Jovens、Três planos、
  Os números、Preços、A evitar），boxtitle 门驱动，非内容删减；
  完整语义在框内正文/注中保留。
