FINAL — 0 问题（2027-w01-fr-nl，VOL.11，独立校对 round 2）

## 范围与方法
- 读 SOP 全文（weekly-direct/SOP.md）、校对 brief、本版 WEEKLY-KIT.md / proofread-round1.md（构建者自校）/ SYNC-LOG.md、trend-fr.md、w53-promises.md fr 条目。
- 全量精读 text.md 2000 行（8 版全部可见文本）；全部 150 题答案逐题对题面/原文复核；8 张 cards 逐版看图；机械门自重跑（scratch-proof-fr-nl-r2）；未改任何文件、未发布、未在版目录跑 run.py。

## 四 SHA 复核（与派单/KIT 一致）
- text 2027-w01-fr-nl.text.md — 48,402 B — 5a29263357cd0921773a55cda8d5b5955ea13205b16d14c3fb7587924aa04c1c ✓
- print La-Lucerna-VOL11-fr-nl.pdf — 645,522 B — 2b5f516addc2bf5bbe79f0add8d78426814674dffa9b5d0c0ad4fb3dd9be14d1 ✓
- web La-Lucerna-VOL11-fr-nl.web.pdf — 368,410 B — 26fcf7e216b9dbb9ae6129a9d9c39f3345915ad2a0d2cc7a6a2939679780ce09 ✓
- ABSTRACT.txt — 491 B — 362e6c58a062b7e04e299225e2d2c5d12679632dd5e704b5a111e73579861a27 ✓（荷兰语单行、无 ASCII 双引号，含刊名/VOL.11/A2–B2/150 题/本期主题）
- 核心 fr 文本 SHA 复算 6eb8493913524116ccc57fabbe1cb657e86cc1b7fa3c4f67c5a034a3d42fdd11 ✓ 与冻结基准一致。

## 文本校对
- 法语核心层：拼写/重音/性数/变位/标点无误，无重复词、无截断句；与核心 diff 仅讲解层/家具行（freeze diff 佐证）。
- 荷兰语讲解层全荷兰语、原生措辞：注释/词表/题干说明/答案简析/页眉页脚/徽章（P1 TEKSTEN IN HET FRANS　UITLEG IN HET NEDERLANDS 可见）均荷兰语；残留法语指令扫描（Complétez/Associez/Réécrivez/Lisez/Note —/Page … sur）0 命中；「Vrai ou faux ?」×5 与配对定义法语为核心题面层（已裁定保留）；MICRO-DRILLS 为核心家具词，与核心一致。
- 注释词均真实出现在正文（petit poucet/sortie/prix barré/frangipane/mercato/sondage/barème/promulgation 等逐一核到）。
- 答案 1–150 编号连续无缺重（程序核 150/150），逐题复核全对：日期/价格（5,50/16/69、174、566、93,40）、比较级、条件式、futur proche、配对 a–e 均与题面原文一致；范文 84 词（80–100 内）；目录 p.2–p.8 与跨版引用（page 2/3/4/5/7/8）正确，级别徽章与各版一致。
- 算术核：zone C/A/B 5/6/7 周课、Lorraine 早 4 天、线上晚 4 天、Smic 月薪、民调样本/百分比均自洽。

## 事实与日期（新查，不信 KIT 自述）
- TZ='Europe/Paris' date -d：2027-01-04 Mon、01-06 Wed、01-10 Sun、02-09 Tue、04-11/04-25 Sun，及 01-02 Sat、01-03 Sun、01-05 Tue、01-07 Thu、01-09 Sat、01-15 Fri、01-28 Thu、02-01 Mon、02-05 Fri、02-06/13/20 Sat、2026-12-18 Fri、12-19 Sat、12-21 Mon —— 与印刷星期全合。
- 网络新查三项关键事实属实：soldes 6 janv. 8 h 起五周至 9 févr.、arrêté 22 déc.、Lorraine/Guadeloupe 2 janv. 起至 5 févr.（多家引 Service-Public/ministère 23 déc. 更新）；présidentielle 11/25 avr. 2027（info.gouv.fr / service-public.gouv.fr，Élysée 23 déc. communiqué）；rentrée lun. 4 janv. zones A/B/C + Corse、Noël 自 sam. 19 déc.、hiver C 6 févr./A 13/B 20（官方校历转引）。
- 承诺兑现（fr）：rentrée 4 janv. ✓、soldes 6 janv.（Lorraine/Guadeloupe 更正 2 janv.、五周）✓、Ligue 1 2–3 janv. 结果 TO-FILL 2027-01-03 ✓、读者来信无真信→编辑部示例明示+点评、顺延 VOL.12 ✓（P7 LEZERSBRIEVEN，未编造）。

## 机械门（自重跑）
- occlusion_audit.py svg --core core-fr/svg：selftest OK，本版 0 flags，NEW vs core 0。
- boxtitle_check.py：30 titles、291 body lines、0 DEFECT / 0 OBSERVE / 0 marginal。
- p8.py compare --total 150：CLEAN，core 121 noted = edition 121 noted，missing=[] extra_count=0 uncertain=[]，keydiff=[150]（150 写作注荷兰语译文）。121/150 为 PRINT_NOTES 设计（已裁定）。
- freeze.py diff：新增 CJK 仅 U+3000（p1 +1、p3 +2、p4 +1、p5 +1，共 5；已裁定合法）；text.md CJK 表意字 0；新增 Latin 均为荷兰语讲解层。
- pdftotext print/web 各 48,976 B，逐字节相同；两 PDF 均 8 页；web 字体全嵌入（Newsreader/UnifrakturMaguntia/Noto CJK SC 子集/DejaVu Sans）。web JPEG q90 非缺陷（已裁定）。

## 看图（8 版）
- 无溢出、重叠、压页脚；图 P1 Galeries Lafayette 穹顶 / P2 Serre Chevalier 雪山 / P3 galette / P4 Concarneau 港，图注与图相符、出处齐（Joe deSousa CC0 / domaine public / Syced CC0 / Paul Géniaux domaine public）；P5–P8 无图为核心版式；P8 答案区完整未裁切。

## TO-FILL 与保留项（已裁定套用，不阻塞）
- TO-FILL 9 处与 KIT 清单一致（text.md 9、print 文本层 9；2027-01-03×2、01-08×2、01-10、01-11、01-21×2、02-01），设计内，无答案依赖。
- 保留非缺陷：答案注「om 21 h」荷兰语介词+法语时间；配对定义法语（核心层）；P7 留白为核心版式。

结论：整轮全量校对零问题，FINAL。
