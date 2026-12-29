FINAL

# 2027-w01 de-pt 独立校对报告（round 2，怀疑视角）

对象：VOL.11（2027-01-04–2027-01-10），target=de、native=pt（PT-PT 原生讲解），8 版、150 题。范围全量不抽查：SOP 全文、brief、WEEKLY-KIT、builder round1、trend-de、w53-promises（de 条目）；text.md 全文逐版精读（德语核心 + 葡萄牙语讲解层对照）；150 题逐题对题面/原文/图表复核；8 张卡逐版看图；机械门自跑；四 SHA 复算。未改任何生产文件（本报告除外）、未发布；run.py 未在版目录运行。

## 结论
零问题。葡萄牙语讲解层 PT-PT 一致（telemóvel、equipa、desporto、talão、dezasseis、69.ª vez、a 6 de janeiro、Redação desportiva），无他语讲解残留；注释词均见于相邻正文（Feiertag/Kreide/Ferien/Finale/Neun-Darter、Krone/Segen/Bohne/Drama/Komödie/Vorabend、Gesamtwertung/Schlussanstieg/Staffel/Verfolgung/Achtelfinale、Vorsatz/durchhalten/alkoholfrei/pflanzlich/Zettel、Bundesstaat/gesetzlich/Arbeitsort/gestaffelt/Betreuung）；图注与图相符、出处齐（KF public domain、Leonhard Lenz CC0、Anders Beer Wilse public domain、Carol M. Highsmith public domain、Nick2024a CC0）。

## 答案与数字
编号 1–150 连续（reg.json 实数），级别 A2 69 / B1 68 / B2 13，逐版 10/18/18/18/18/18/12/38，与 KIT 合；与 core reg 逐题比对 key 仅 #150 写作标签葡语化（tarefa aberta），级别/页码零差。逐题复核全对，含算术 16−3=13、8+2+5+1=16、66,80−63=3,80、31−29=2、百分比 55/44/41 与条形图一致、MUSTER 实数 100 词。目录/跨版引用/页码/级别徽章（P1 A2、P2 A2、P3 A2→B1、P4 B1、P5 B1、P6 B2、P7 A2→B2、P8 alle）与正文合。

## 事实与日期
日期星期 TZ=Europe/Berlin date -d 复算：2026-12-27 Sun、12-29 Tue、12-31 Thu；2027-01-01 Fri、01-03 Sun、01-04 Mon 至 01-10 Sun、01-11 Mon、01-13 Wed——与印出全合。事实层为 FINAL 核心冻结层，与 trend-de 来源清单逐项对照一致（6 日三 Länder Feiertag、Sternsinger 69. Aktion/Guatemala/20*C+M+B+27、Schulstart 8/2/5/1、Vierschanze Bischofshofen 女 5 日 14.15/男 6 日 16.30、Tour de Ski Oberstdorf、Biathlon Ruhpolding、Bundesliga 8 日 Dortmund–Mainz、Schindler 27 日首个德国 WM-Neun-Darter 4:2、FOM 5.211/5.184 与 55/44/41%、新价 14,60/66,80/633/259）。承诺兑现：读者园地无真实来信已披露（编辑示例 + TO-FILL 12 顺延 VOL.12），P7 下期预告已印。

## TO-FILL
12 项 / 18 标记，text.md、print PDF、web PDF 三处各 18，与 KIT 清单一致，无一填入、无一编造，设计内不阻 FINAL。

## 机械门（自跑）
- occlusion_audit.py svg：selftest OK，0 flags。
- boxtitle_check.py（版目录）：28 titles、224 body lines、0 DEFECT / 0 OBSERVE / 0 marginal。
- p8.py compare core→edition --total 150：150/150 noted，CLEAN，missing=[] extra=0，keydiff=[150]（写作标签葡语化）。
- freeze.py diff core→edition：added CJK 4（全 U+3000 分隔符），added Latin 370（葡语讲解层，预期）；核心层未动。
- pdftotext print = web 逐字节一致，各 45,970 B；两 PDF 均 8 页、1462.5×2025 pt；pdffonts 全 embedded/subset/unicode。
- 8 卡逐版看图：无溢出、重叠、压页脚、豆腐块；葡语串均落框内。

## 四 SHA 复算（与派单/KIT 一致）
- 2027-w01-de-pt.text.md — 44,906 B — 463ddf25687e44b3afd6449e4c17b709a977dfdda5fb9e3d136d777ecf968af3
- Die-Lucerna-VOL11-de-pt.pdf — 646,652 B — 4f9db970f054e38c7ce64092040c707c778b96c4f539c157e016d8b167a44ad8
- Die-Lucerna-VOL11-de-pt.web.pdf — 359,894 B — 1e3f6265cafdf37c2a90952aa00c75b12211b42aabee0579123c4d44d0b261f9
- ABSTRACT.txt — 511 B — 72c0a53bfec335350f14440f08fc3c40c21d516a0f27272f4236ab4390b3f516
- 核心 text 复算 1da8cb8ec410f05b2cb570114b047eb148cfd18da2f470ed91324ae9fb4e0b90，未动。

## 保留未改项（核心继承，非本版缺陷）
- 德语栏目头（LEBEN/KULTUR/SPORT/JUGEND/VERTIEFUNG/SPRACHE）、UND SIE? 框头、SEITE 答案分段头、TO-FILL 到期措辞（fällig …）为核心层家具，同 de-it 惯例。
- P7 导语「Tudo nesta página está em alemão: lições, exemplos, exercícios e cartas dos leitores. As explicações são curtas e simples…」为核心句直译，列举范围为德语部分、讲解句另起；de-it 同句已独立 FINAL，保留。
- P5 Nota 含 der Wecker（词出 P2 正文，核心注表原样）、P7 SÄTZE DER WOCHE 前两条话题标签顺序、P1 der Feiertag 注「quase todos」均与 FINAL 核心逐字对应，核心冻结不改。
