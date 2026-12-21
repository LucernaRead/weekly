FINAL

# W53 en-de 独立复校 round 4（修复后复校，2026-12-21）

对象：2026-w53-en-de（target=en, reader=de, VOL.10, 8 页, 150 题）。怀疑视角，在渲染成品（cards + print/web PDF 文字层）上核；全量，不抽查。只校对，未改源、未做 git、未发布。

## 四 SHA 核对（与派单/修复方声称一致，逐一复算）
- text 2026-w53-en-de.text.md — 64,533 B — 7f5ecd64faea4535079793a971860796d1e9f79a72d57a91a079f840832b6e3f ✓
- print The-Lucerna-VOL10-en-de.pdf — 813,488 B — 37fedac12ebe693621ed91ef72a348c6350af02bf6e3e589df080763346caf2a ✓
- web The-Lucerna-VOL10-en-de.web.pdf — 363,523 B — ff9dd722094f08620e0d4d45ce2a8ac2cb86eae9451e20c4af0b025bfb4aeff4 ✓
- ABSTRACT.txt — 520 B — 94c703c32b1027fafa1c7e29fe58ef0ea2c3ded5b8bc00da2289d6897e580d74 ✓（德语单行、无 ASCII 双引号，含 VOL.10/150 题/A2–B2/Seite 8）

## 上一轮 1 项修复核验
- P8 答案 128 印作 `128. B (das Darts-Finale ist am So., 3. Jan.)`：text.md、print PDF 文字层、P8 卡面三处一致 ✓
- 旧表述 `the darts final is Sun Jan 3` 在构建源 content*.py、text.md、svg/、ABSTRACT、print 文字层中零残留（仅历史校对报告中引用）✓
- 150 条答案注释逐条扫：全为德语讲解，或 KIT 保留的语言中立类（箭头形 read → will read、配对形 resolution c、英语词 = 德语释义形 the bells = Mitternacht / writes = dritte Person）；Q150 键保留英语、注释德语（nach Inhaltspunkten bewertet）。无其他非德语讲解残留 ✓

## 逐项清单
1. 全文精读 P1–P8（text.md 全量 + 卡面）：英语正文拼写/标点/重复词/截断句无问题；德语讲解层（HINWEIS、题干说明、图注、家具、答案注释、Readers' Corner 承诺与披露、CHECK YOURSELF、YOUR TURN/AND YOU）全德语、与正文对照成立，注释词均真实出现在正文（如 vantage point 在 P1 正文）✓
2. 150 题逐题复核：编号 1–150 连续无缺重；级别 A2 60 / B1 68 / B2 22 与 KIT/core 一致；每题键对题面/原文/图表验算无误（含图表数 1,157 / fast neun von zehn / £5m / 60h / 31 Tage / 107.；日期题、语法形、配对、完形 112–119、对话 145–149、范文 94 词口径与 core 一致）；目录 p.2–p.8 与跨版引用（page 2/3/4/6/7/8）正确 ✓
3. 星期 date -d（Europe/London）：2026-12-21 Mon、12-25 Fri、12-26 Sat、12-28 Mon、12-29 Tue、12-30 Wed、12-31 Thu、2027-01-01 Fri、01-02 Sat、01-03 Sun、01-04 Mon、01-05 Tue，与全期印出星期逐一相符 ✓
4. freeze diff（core-en vs en-de）：added Latin 365 全为德语讲解层，added CJK 30 全为 U+3000 家具分隔；removed 逐条核全为英语讲解层原文（家具/注释/图注/答案注释/说明），无文章正文、题干、标题、键被移除——英语正文零差异 ✓
5. p8 compare：CLEAN，note-set 73/150 = core 73，missing=[] extra_count=0 uncertain=[] keydiff=[] ✓；P8 页眉德语「73 mit kurzen Hinweisen」与实数一致
6. occlusion_audit.py：selftest OK（6 类阳性对照全触发），0 flags ✓；boxtitle_check.py：29 titles, 253 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal ✓
7. pdftotext print vs web：字节一致，51,744 B 各；pdfinfo 两版均 8 页 1462.5×2025 pts，文字层非空 ✓
8. 8 版逐版看图：无溢出/重叠/压页脚；P8 答案末行在页脚线之上；图与图注相符（Sky Tower、English Bay 旧明信片、Edinburgh Castle、Alexandra Palace、Sydney 夏空+桥边、Samuel Johnson），出处行齐全；德语引号 „…“（P2/P4）渲染正确 ✓
9. 徽章可见：P1 报头下「ENGLISCHER TEXT　DEUTSCHE ERKLÄRUNGEN — DIE AUSGABE FÜR DEUTSCHSPRACHIGE LESER」，kicker/页脚/Seite n von 8 德语家具齐全 ✓
10. TO-FILL T1–T8 照 core 印出：8 框集合与 core 逐字同集（T1/T2、T7、T2、T1、T6/T7、T3/T4、T5、T8），无答案依赖 TO-FILL 结果；P6 截稿行 Monday, December 21, 2026 保留 ✓
11. 零美国新闻框架：United States/America/American 全文零命中 ✓；对外无内部语义：正文无 SOP/proofread/geometry 等内部流程词（text.md 头部导出说明非印刷面）✓
12. 金句 8 条均出自本期文章（P1/P2/P3/P4/P5/P6/P1/P3），归属德语「Von Seite n dieser Ausgabe」✓；承诺兑现（VOL.9 结果框、读者来信披露+滚至 VOL.11、VOL.11 预告）与 core 一致 ✓

## 结论
问题数：0。整轮全量校对零问题，FINAL。
