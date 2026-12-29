# FINAL — 2027-w01 de-ja 独立校对 round 2（零问题）

校对员：独立新派，未读构建方结论作证据；按 brief-proofreader.md + SOP.md 全文口径全量校一轮。
对象：production/2027-w01/2027-w01-de-ja/（Die Lucerna VOL.11，2027-01-04–10，德语核心+日语讲解，8版150题）。

## 四 SHA 自算复核（与派单一致）
- text bd2631e0bba280005a4e6807e0c19040dc80fd4329d4d9060d49df70365b3d87 / 46,050B ✓
- print 5c01a5e39fc41b098dc19fde7365d728465683ff922537736f6b959580c199d2 / 783,074B ✓
- web d44df01ba2bbee54ccb95446faaf926710a673068ebd1bdea22f22af52df146f / 709,679B ✓
- ABSTRACT bb01e8f9cd9db58c36ecb021ff8b4ca11cdd1727d2386d217ec7919776b691af / 574B ✓
- 核心 text 1da8cb8ec410f05b2cb570114b047eb148cfd18da2f470ed91324ae9fb4e0b90 ✓（core-de 自算一致）
- ABSTRACT：日语单行、无 ASCII 双引号，含刊名/VOL.11/A2–B2/150問，事实与本期一致 ✓

## 全文精读（P1–P8 逐版）
- 德语核心：拼写/性数/变位/标点/重复词/截断句逐段读毕，无误；与核心差分（freeze diff + text 逐行对照）缺失行全为讲解/题干说明/答案简析层，核心文章与题面无缺失、无改写。
- 日语讲解层：全读者母语，无他语讲解残留（Dry January/Veganuary 等专名除外）；注词均见于正文（P5 der Wecker 见 P2 正文与 P7 金句）；金句8条逐字出自本期文章、页码/级别标注正确，注为主题标签与核心一致。
- 目录 S.2–S.8 标题与级别徽章（A2/A2→B1/B1/B1/B2/A2→B2/alle）与各版页眉一致；页脚 1/8–8/8、VOL.11 一致；下期预告 VOL.12（英式周12–14日、Antholz 14–17日、Hessen 开学、读者来信）与承诺顺延一致。
- 读者园地：编辑示例+无真实来信披露+TO-FILL 12，未编造来信，承诺兑现 ✓。

## 答案逐题复核（1–150）
- 编号连续无缺重（reg.json 150 条 + P8 印刷键）；逐题对题面/原文/图表验算全对：16−3=13、8+2+5+1=16、66,80−63=3,80、31天/14天、31−29=2、比较级 mehr/später/früher/weniger、配对25–28/52–55/141–144、nicht 位置76–79、被动93/139、ob94、Konjunktiv II 109–112、分词101–103/134 均正确。
- 范文 MUSTER 实测100词（标注100語 ✓），80–100词要求内，内容覆盖题干四问+星歌一句。
- 翻译/写作题答案键为读者语（150 自由課題）按裁决合法；p8 keydiff 仅150 即此项。

## 事实与日期（新查，不信 KIT 自述）
- 星期 date -d 全验：2026-12-27周日、12-29周二、12-31周四、2027-01-03周日、01-04周一、01-05周二、01-06周三、01-07周四、01-08周五、01-10周日、01-11周一、01-13周三，与正文全合。
- 外核通过：最低工资14,60/小工633/Deutschlandticket 66,80（bundesregierung.de 等多源）；第69届 Dreikönigssingen 主题「Gutes Essen, starke Kinder」、示例国 Guatemala、12-29 Münster 开幕约1,000名儿童（sternsinger.de/bistum-muenster.de）。
- 其余事实（开学 8/2/5/1 州、1-6 仅 BY/BW/ST 祝日、跳台/巡回赛/冬季两项/德甲15轮与圣诞积分榜、Schindler 九镖、Fjord/Werwulf 档期、FOM 调查 5.211/5.184 与 55/44/41%）与 trend-de.md 所列来源逐项吻合，无矛盾；图表柱长与数值（55/44/41、8/2/5/1）相符。
- TO-FILL：12项/18标记与 KIT 清单一致（text/print/web 各18），按裁决设计内不阻塞 FINAL。

## 机械门自跑（共享工具，未在版目录跑 run.py）
- occlusion_audit svg/：selftest OK，0 flags ✓
- boxtitle_check：31 titles / 305 body lines，0 DEFECT / 0 OBSERVE / 0 marginal ✓
- p8 compare（core vs 本版，total 150）：CLEAN，150 noted / 150 noted，missing=[]，keydiff=[150]（读者语键，合法）✓
- freeze diff（core-de vs 本版）：新增 CJK 2,403 为日语讲解层（预期）；德语核心字符串无文章/题面级缺失 ✓
- pdftotext print/web：各 46,765B，逐字节一致，文字层非空 ✓；两 PDF 均8页 1462.5×2025pt ✓
- pdffonts（web）：Latin Newsreader + CJK Noto Sans/Serif JP 双层，无 SC 面错字形混入 ✓

## 8版看图
- cards p1–p8 逐版目检：无溢出/重叠/压页脚；图注与图相符（星歌/勃兰登堡烟火/1907跳台/国会图书馆阅览室/飞镖），出处行齐全（KF public domain、Leonhard Lenz CC0、Anders Beer Wilse 1907 public domain、Carol M. Highsmith public domain、Nick2024a CC0），与 assets/CREDITS.md 一致，均为 PD/CC0。
- 日语断行无行首标点悬挂，CJK↔Latin 交界无吃空格致义变。

结论：整轮零问题，FINAL。TO-FILL 12项/18标记按设计保留待填，不阻塞。
