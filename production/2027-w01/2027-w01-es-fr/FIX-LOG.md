# FIX-LOG — 2027-w01 es-fr（独立校对 round2 NOT FINAL 6 项修复）

- 核源码：content56/content7/content8 已含 2–4 修正（P6「le dixième à
  20 euros」、P8 简析 24/83 par dixième、91 au bureau de loterie、126
  Le dixième coûte 20 euros、P7 Marta 半角括号），旧成品为未重渲旧版。
- P1 溢出修复（只动法语讲解层，西语核心与答案键不变）：content12.py
  CINCO CLAVES 框底行「Chars mardi, couronne mercredi, soldes jeudi.」
  （399px > 框内可用 378.5px）改为「Mardi chars, mer. couronne, jeu.
  soldes.」（343px），基线 byy+102 → byy+94，离框底（y=1308）16px。
- 整期重渲：tools/run_build.py scratch 副本 --steps run,render（渲染锁
  原子 mkdir + owner.txt，可用内存 1118MB，渲后释放自己的锁），
  svg/cards/print+web PDF 装回版目录，text.md 按 SVG 可见文本源序重生
  （算法先逐字节复现旧 text.md 验证）。print 经 run_build font-dedup
  535,120 → 496,360 B。
- 可复现性：fresh scratch --steps run 重跑，8/8 SVG 与版目录逐字节一致；
  零 FLOW OVERFLOW / HEAD TOO WIDE，TOTAL 150，MODELO 83 词。
- 机械门（版目录实测）：freeze baseline 核心 8/8 一致；freeze diff 新增
  CJK 8（全 U+3000）、Latin 431；p8 compare 150/150 CLEAN、
  keydiff=[137,138]；occlusion 阳性对照 OK、0 flags；boxtitle 48/287
  0 DEFECT/0 OBSERVE；spill 38 框 0 SPILL（147 OBSERVE）；style 8 页
  纸色 #fbfaf6、徽章 141 错配 0、CJK 可见 0、P8 最小字号 10.12pt；
  pdf_edge_scan 0 TOUCH/0 NEAR；checks.py PASS；pdftotext print=web
  逐字节一致 52,470 B；pdffonts 双 PDF 全 emb/sub/uni；8 版 cards
  逐版看图（含 P1 框）无溢出/重叠/压页脚。
- 四 SHA-256 / 字节：text c4f6ea9240dfa8131f34fa76b135b36b4260cc60d2aa17e431346b8032f40c71
  （51,459 B）；print 4b8b97e201b8181e183b5d60f55ece38baaddfb1457f1df67f1101c13706adc8
  （496,360 B，8 页）；web 89119b880d84158ba9fdc58dc1032c0c26be4bf96467805655743b9eaa93b846
  （299,926 B，8 页）；ABSTRACT e2a831652619544a492166e0893cec07a75d26c8512a2424d26ed1aee5d14597
  （311 B，未动）。WEEKLY-KIT.md §7/§9 已同步。
- 未发布、未 git。待独立校对整轮复核。
