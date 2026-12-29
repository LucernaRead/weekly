# FIX-LOG — 2027-w01-fr-zh-cn (round2 kinsoku fix, not FINAL)

- proofread-round2 2 项: P1 g1 «节日的蛋糕。»→«节日蛋糕。» (孤行句号回行);
  P7 courrier_disclosure «并已注明»→«并注明» (句号回上一行末)。
- 同类全扫 (SVG 按基线分组查行首标点): 另修 P4 g4 «两个相近对手的比赛»→
  «相近对手的比赛» (……孤行回行); P8 注 n_vendredi18 «新书：7日星期四»→
  «新书7日星期四» (：行首); n_buts21 删「就」 (两处 ) 行首/孤行);
  n_chart1 «1月2日：洛林打折季»→«1月2日洛林打折季» () 行首)。
  修后中文讲解层行首标点 0; 余 5 处法语核心原文 :/? 行首 (P2×2 P4 P7 P8),
  核心层冻结未动。仅 expl.py 改动, 核心 text 6eb84939…dd11 复算一致, TO-FILL 9 保留。
- 重建 scratch fix-fr-zh-cn-r2/build; 渲染锁原子 mkdir+owner, avail 2878MB, 自有锁已释放。
- 全门: run TOTAL 150 零警告; freeze baseline 8/8 + diff 新增 CJK 2733;
  p8 CLEAN 121/150 keydiff=[150]; occlusion 0 flags; boxtitle 49/390 0/0/0;
  spill 33 boxes 0 SPILL/111 OBSERVE; pdftotext print=web 48,451 B;
  pdffonts SC 面 (无 TC/JP/KR); 8 页 1462.5×2025pt; 8 卡目检无溢出。
- 四 SHA: text 4b06556a536924eef00d4e5ab4b83f588e83a8a61afcb8688b9976cca358b68a (48,400 B);
  print 532968d02f275816a48d037b83991ee933cdfc7f0cf5592c99bf47a2ba3a6956 (837,672 B);
  web 77f7f37f1d78ea04c20f6d58ee9225e8801253d689aeac0233b2c6fbf529e4a9 (738,224 B);
  ABSTRACT 5e87a8609e04fc7b7bf53dae17279c39abe547545e152f8dba8a287261a9f7b1 (370 B, 未变)。
- 未发布, 未 git, 不自认证 FINAL; 待 round3 独立全量校对。
