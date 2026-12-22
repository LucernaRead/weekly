# WEEKLY-KIT — La Lucerna · VOL.10 · es-fr（W53）

刊期：2026-12-28（周一）至 2027-01-03（周日）。目标语：西班牙语（es）；
读者母语：法语（fr）。核心层与 core-es 逐字一致，讲解层法语原生撰写。
构建者自查本，不是最终定稿——独立校对由协调员另派。接手记录见 SYNC-LOG.md。

## 1. Spec

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿
  #37402f、橄榄 #46581f、Newsreader / UnifrakturMaguntia；无 CJK 可见
  文字，CJK 字体仅承载 U+3000 等家具字符）。刊名 La Lucerna（西语冠词
  La）。VOL.10。徽章 TEXTES EN ESPAGNOL / EXPLICATIONS EN FRANÇAIS，
  页脚 HEBDOMADAIRE ESPAGNOL VOL.10 + Page N sur 8，8 版齐。
- 文件：`content12.py`（P1+P2）、`content34.py`（P3+P4）、
  `content56.py`（P5+P6）、`content7.py`（P7）、`content8.py`（P8）；
  `bslib4.py`、`svglib.py`、`run.py`、`render.py`、`dump_reg.py`、
  `checks.py`。翻译表在 scratch（map.json + apply_map.py，两阶段核次数）。
- 练习：150 题，统一编号 1–150，登记表生成 P8 答案。按级别 A2 43 /
  B1 79 / B2 28；按版 P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、
  P8 38；按题型 Compléter des phrases 51、Choix multiple 52、Associer
  les mots 12、Transformer des phrases 9、Vrai ou faux 4、Texte à trous
  (choix) 13、Former des phrases 4、Traduction 4、Écriture 1。P8 范文
  83 词（题面要求 80–100）。
- P8 答案最小字号实测 10.12 pt（SOP §1.1 下限 9.75 pt，按步骤 4 记录）；
  P8 答案末行 baseline 实测 y=2535.64 px，页脚线 y=2596，间距 60.36 px。

## 2. Contents（逐版，与核心同）

内容与 core-es KIT §2 逐项相同（头条 Doce uvas、P2 Inocentes 与葡萄、
P3 Puerta Santa 与电视/电影、P4 San Silvestre 与双德比、P5 群聊玩笑与
propósitos、P6 1 月 1 日改数、P7 将来时/campanada/cuando+虚拟式、
P8 评估 38 题），仅讲解层为法语。金句 8 句逐字摘自本期 P1–P6，法语
译文各一行（P7）。

## 3. 趋势与事实来源

同 core-es KIT §4（趋势池 hidden_files/w53/trend-es.md）。日期星期
`date -d`（Europe/Madrid）复核：2026-12-28 周一、12-30 周三、12-31
周四；2027-01-01 周五、01-02 周六、01-03 周日、01-05 周二、01-06
周三、01-07 周四、01-14 周四。法语数字格式：千分空格（42 000、
40 000、200 000）、小数逗号（5,3 %、3,5 %、28,67 €）、百分比前空格；
西班牙语核心数字保持原样（42.000、1.286、5,3 %）。截止/状态语义：
养老金与交通法令待 Congreso 追认（法语注 en attente de validation，
不写成已定）、rebajas 日期为往年惯例（selon l’usage）、产地价为农户
个人说法（pas officiel）。

## 4. 图片授权（只用核心 PD/CC0，未新增）

同 core-es KIT §5：P1 puerta_sol1773.jpg（PD）、P3 santiago_quintana.jpg
（CC0，August Dominus）、P5 编辑部线描话筒、P7 book_hours.jpg（PD）、
P8 swan_pen.jpg（PD）、顶栏 lucerna-moth.svg。

## 5. TO-FILL 清单（SVG 与文本导出各 11 处，与核心同槽位，逐字保留）

1. P1 正文：campanadas 收视（2027-01-01 至 01-02 数据）。
2. P3 正文：Puerta Santa 开启仪式实况（12-31 11:30 后）。
3. P3 正文：元旦档首周末票房（1-3 后）。
4. P4 正文×2+侧栏×2+日程表+表注（6 处）：San Silvestre 成绩与 LaLiga
   第 18 轮 1-2/1-3 比分。
5. P6 正文+时间线（2 处）：12 月 IPC 预估（12-30 9:00 INE）。

## 6. Build 复现命令

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-es-fr
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python checks.py
# 渲染前：free -m（available ≥500MB）+ 原子 mkdir tools/render.lock.d 写 owner.txt，前台紧轮询，渲染完释放自己的锁
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w53/core-es --core-svg production/2026-w53/core-es/svg --out <scratch>/freeze-base
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w53/core-es/svg --edition-svg production/2026-w53/2026-w53-es-fr/svg --json <scratch>/freeze-diff.json
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w53/core-es/svg/p8-ejercicios.svg --edition-p8 production/2026-w53/2026-w53-es-fr/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w53/2026-w53-es-fr/svg --json <scratch>/occlusion.json
tools/venv/bin/python tools/boxtitle_check.py production/2026-w53/2026-w53-es-fr --json-dir <scratch>
tools/venv/bin/python tools/spill_sweep.py production/2026-w53/2026-w53-es-fr --json-dir <scratch>
tools/venv/bin/python tools/style_check.py production/2026-w53/2026-w53-es-fr/La-Lucerna-VOL10-es-fr.pdf production/2026-w53/2026-w53-es-fr/svg
tools/venv/bin/python tools/pdf_edge_scan.py production/2026-w53/2026-w53-es-fr
pdftotext production/2026-w53/2026-w53-es-fr/La-Lucerna-VOL10-es-fr.pdf - | wc -c
pdftotext production/2026-w53/2026-w53-es-fr/La-Lucerna-VOL10-es-fr-web.pdf - | wc -c
```

## 7. Measurements（实测）

- run.py：零 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；MODELO 83 词。
  Flow ends P1-headline 1772/1828、P1-citas 2262/2300、P1-quiz
  2491/2560、P2-feature 1519/1540、P2-ex 2290/2580、P3-main
  1500/1560、P3-ex col2 2200/2580、P4-main 1043/1080、P4-ex
  1983/2580、P5-main 1468/1560、P5-ex col2 2199/2580、P6-main
  1386/1540、P6-ex 2434/2580、P7 a2/b1/b2 1322/1447/1480
  （bottom 1850）、P8-ex 870/1252、P8-keys 2443/2560。
- freeze baseline：8/8 SVG byte-identical（核心完整性复核通过）。
- freeze diff：新增 CJK 字符 8，全部为 U+3000 全角空格（家具分隔），
  无汉字；新增 Latin 串 445（法语讲解层）。
- p8.py compare：core 150 noted / edition 150 noted，status CLEAN，
  missing=[] extra=0 uncertain=[]，keydiff=[137, 138]（翻译题法语
  参考答案，预期）。
- occlusion_audit：阳性对照自检 OK（6 类 planted 全触发）；0 flags。
  boxtitle_check：48 titles / 305 body lines，0 DEFECT / 0 OBSERVE /
  0 marginal。spill_sweep：38 boxes，151 candidates，0 SPILL
  （151 OBSERVE）。
- style_check：8 页，纸色 #fbfaf6，徽章 141（A2 40 / B1 76 / B2 25）
  错配 0，CJK 可见字符 0；字号下限 P1/P3/P5/P7 11.62pt、P2/P4/P6
  12.75pt、P8 10.12pt。pdf_edge_scan：8 页，0 TOUCH 0 NEAR。
- checks.py PASS：8 SVG、徽章 ×1、页脚 ×8、TO-FILL 11、CJK 汉字 0、
  ABSTRACT 单行无 ASCII 双引号。
- pdftotext print 与 web 逐字节一致，53,402 字节。
- 字体：Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC 子集
  （仅家具字符）；web 版 Lucerna* 子集改名版，pdffonts 全部 emb/sub/uni。
- print PDF `La-Lucerna-VOL10-es-fr.pdf`：548,827 B，8 页（raw
  2,371,876 → flate_to_jpeg q80）。
- web PDF `La-Lucerna-VOL10-es-fr-web.pdf`：301,125 B，8 页（raw
  704,520 → flate_to_jpeg q80），文字层 53,402 B。
- text `2026-w53-es-fr.text.md`：52,375 B。
- ABSTRACT.txt：348 B，法语单行，无 ASCII 双引号。
- SHA-256：text
  `3e14b288b1ec5d75fcaf839734ed2cad84789003b16a8a211f162e85067c5e19`；
  print `f0b8a40cafe49914f7b460d418161de133bf05e67c9e676ad08e9f5ec9ae4bb3`；
  web `913916171af1b5e838a07102de6cc662977aae0657c6f3ef92e9c51c259e8535`；
  ABSTRACT `35a7835bdd49f449c57bc3f5a73e911e01fd7a1a3f02a40bde62069639d350af`。
- SVG SHA-256：p1 c1ad9c47411e6c84236b1e0db0e4cd47c9be8e99c31bbff864086c8c59b88e94；
  p2 c65551ea0adf97049e54bff6220f6c7e9864cc5171b5bf4a6c52253abc8f3aed；
  p3 ccca823011c492da8f9af7337edcc55bec14a0e0f91074c11c6f75b9d2be5dd0；
  p4 cfaa15de30b03c679daaf75f35baaee5b46c77bdae9d2c6a9155117181456791；
  p5 e1668d595ad9dc9d42409f7ecf598a0c3108a3fadfa4a1176d17621d79d2ec98；
  p6 6a79055b1490fc8724328e6130cc0a7704ffe7716a87a0dd1deae4ead00687e2；
  p7 af3548ad9caab2cce2b0de8b735b4eeeeec0afad1647246714d0a9715991317a；
  p8 df7858db8825e7cc6c72ec44930c3e6b0e1e1076e06233fd2346e0367aa68cae。

## 8. Proofread record

见 `proofread-round1.md`（构建者自校：全文本精读、150 答案逐题复算、
缺陷类专项、8 卡看图）。不自认证 FINAL，独立校对由协调员另派。

## 9. 观察项（保留未改）

- P7 读者来信披露保留西语原文 + 法语注（与 W52 同法）；Marta 示例信
  西语正文冻结。
- P1 CINCO CLAVES 绿条为核心原设计，非遮挡。

## 更正 2026-12-22（已发版 fix，P8 note 148）

- 题干 "— ¿Dónde está la ___ del Sol? (A. Puerta · B. Liga)"，答案 A。
  Note "¿Dónde está la plaza ? Où est la place ?" →
  "Où est la Puerta del Sol ?"（名词错误，正确为 Puerta del Sol，
  对照已发正确 es-de 同 note；讲解层法语原生）。content8.py 与
  .text.md 各 count 断言 replace（==1）；core 不动，无其他改动。
  见 FIX-LOG.md。
- 重建（TOTAL 150、零警告、P8-keys 2443/2560），渲染锁下整期重渲
  print/web（avail 1,064 MB，自有锁已释）。门：freeze baseline
  8/8、diff 新增 CJK 8 全 U+3000、新增 Latin 445；p8 extract
  150/150、compare CLEAN keydiff [137, 138]；occlusion 0（NEW vs
  core 0）；boxtitle 48/305 0 DEFECT；spill 38 boxes 0 SPILL；
  checks PASS（TO-FILL 11）；style rc=0；edge 0；pdftotext
  print/web 逐字节一致 53,402 B；旧 note 在 content8.py/.text.md/
  P8 SVG/PDF 文本 grep 0；P8 卡目检（全页+尾部裁图），note 148
  单行、无重叠。
- 新四 SHA 见 §7（text/print/web 已更新，ABSTRACT 不变）。
  不自认证 FINAL，待独立复校。未 insert、未动 index.json、未发布。
