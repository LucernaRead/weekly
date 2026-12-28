FINAL — 2027-w01 es-fr 独立校对 round 3（VOL.11，刊期 2027-01-04–01-10）

独立校对员全量一轮（round2 修复后）：SOP 与 brief 全文、KIT/FIX-LOG/SYNC-LOG/round2 报告/trend-es/承诺清单、text.md 全文精读（西语核心+法语讲解层）、150 题逐题对题面/原文/图表复算、8 张 cards 逐版看图、事实与日期新查、机械门自重跑。未改任何文件（本报告除外）、未发布、未 git；run.py 只在 scratch 副本跑。整轮零问题。

## round2 六项逐项核修复

1. 可复现性：scratch 副本重跑 run.py，零 FLOW OVERFLOW/HEAD TOO WIDE，TOTAL 150（A2 43/B1 79/B2 28；P1 10、P2–P6 各 18、P7 12、P8 38），MODELO 83 词；8/8 SVG 与版目录逐字节一致，SVG SHA 与 KIT §7 一致。已修复。
2. P6 法语注：成品作「20 — euros, el décimo del Niño (le dixième à 20 euros)」，与正文「El décimo cuesta 20 euros y el billete entero…200」相符。已修复。
3. P8 简析 ×4：24/83「200 000 euros par dixième」、91「au bureau de loterie」、126「Le dixième coûte 20 euros」，卡片与 text.md 均已改；答案字母不变且正确。已修复。
4. P7 Marta 括号：成品半角「(ejemplo, escrito por la redacción)」，无全角残留。已修复。
5. P1 CINCO CLAVES 框底行：改为「Mardi chars, mer. couronne, jeu. soldes.」，P1 卡片目检整行在米色框内、未压框底。已修复。
6. KIT §7/§9 已同步新成品四 SHA 与 SVG SHA（复算见下），机械门对新成品重跑全绿（见下）。已修复。

## 全量核查（零问题）

- **文本精读**：西语核心拼写/重音/性数/变位/标点无误，与 core-es 冻结一致；法语讲解层全法语、CJK 可见汉字 0，译注词均在正文真实出现，无他语讲解残留；金句 8 句逐字摘自 P1–P6 且页码正确；目录/跨版引用/级别徽章（141 枚，style_check 错配 0）无误；法语千分空格与百分比前空格正确。
- **150 题逐题复算**：编号 1–150 连续，答案与题面/原文/图表逐题相符（含配对 25–28/52–55/141–144、翻译 137–140、范文 83 词∈80–100）；数字复算：200.000−40.000=160.000、20%=32.000、净 168.000，二等净 68.000，大衣例真原价 64、「antes 100」为假且标注 EJEMPLO。
- **日期星期**：Europe/Madrid `date -d` 复核 2027-01-03 周日、01-04 周一、01-05 周二、01-06 周三、01-07 周四、01-08 周五、01-09 周六、01-10 周日、01-11 周一、01-14 周四，正文与法语注逐一相符。
- **事实新查**：El Niño 2027（1-6 周三 12:00、décimo 20 欧元/billete 200、55 系列、37.922 奖/系列、头奖 200.000/décimo 净 168.000、三 reintegros、10:00 停售、三月兑奖）与 Alcoy（1866 首记 Diario de Alcoy、1885 连续 El Panerot、Bando 1924、BOE-A-2011-3415/BOE-A-2012-1450）新查来源与正文一致；Copa/Liga 对阵时刻、rebajas 标 costumbre、roscón 价格标 12 月快照，状态语义正确，未预写结果。
- **8 版看图**：无溢出/重叠/压页脚；图片与出处、图注相符（P1 Velázquez 1619 PD、P3 Alcoy CC0 Zarateman、P5 线描标注非照片、P7/P8 PD）。P7 中栏下半留白为核心版式密度。
- **TO-FILL 与承诺**：SVG 与 text.md 各 11 处（P1×1、P3×1、P4×6、P6×3），与 KIT §5 清单及核心同槽位一致，不阻 FINAL；读者来信示例+披露、承诺顺延 VOL.12，兑现方式与承诺清单一致。
- **机械门自重跑**（scratch：hidden_files/w01/scratch-proof-es-fr-r3）：occlusion_audit 阳性对照 OK、0 flags；boxtitle_check 48 titles/287 行、0 DEFECT/0 OBSERVE/0 marginal；spill_sweep 38 框、0 SPILL（147 OBSERVE）；p8.py compare core 150/edition 150、CLEAN、keydiff=[137,138]（法语参考答案，预期）；freeze diff 新增 CJK 8 全 U+3000、新增 Latin 431（法语讲解层）；style_check 8 页、纸色 #fbfaf6、徽章 141 错配 0、CJK 可见 0；pdf_edge_scan 0 TOUCH/0 NEAR；pdftotext print/web 各 52,470 B、cmp 逐字节一致；pdffonts 双 PDF 全部 emb/sub/uni（web 为 Lucerna* 改名子集）。
- **四 SHA 复算**（与派单及 KIT 一致）：text `c4f6ea9240dfa8131f34fa76b135b36b4260cc60d2aa17e431346b8032f40c71`（51,459 B）；print `4b8b97e201b8181e183b5d60f55ece38baaddfb1457f1df67f1101c13706adc8`（496,360 B，8 页）；web `89119b880d84158ba9fdc58dc1032c0c26be4bf96467805655743b9eaa93b846`（299,926 B，8 页）；ABSTRACT `e2a831652619544a492166e0893cec07a75d26c8512a2424d26ed1aee5d14597`（311 B，法语单行）。核心 core-es text `be1c71f8238f647d14d6280e35878346d98a4b89a6fa9029b3920a7cbfe05976` 复算一致。

结论：FINAL。整轮零问题，TO-FILL 11 处按清单保留待到期填写。
