# FINAL — 独立校对第 2 轮（W52 es-nl，VOL.9）

整轮全量复验（text.md 2,049 行逐句对冻结 core-es、8 卡逐版目检、 150 题逐题、机械门自跑、scratch 重建），零问题。前轮 2 类缺陷 （décimo 限定、presidir 金句）及同类短串修复均已落地且未引入新缺陷。

## 四 SHA 复算（与派单/KIT 一致）
- text cd2ca0ce…1f6f 54,963B；print 5b4a8ec7…51b 466,210B； web q80 896b417b…891 283,028B；ABSTRACT 5f1b1f93…534 289B （荷语单行、无 ASCII 双引号、含刊名/150 题/A2–B2）。

## 内容核验
- 核心冻结：El Gordo 12-22 9:00 Teatro Real、新 Cortes 12-23 10:00 构成、29-N 宣告 12-14 截稿未完成、无政党席位作官方结果； TO-FILL 10 处与核心逐字同（逐条比对）。
- décimo 限定：tiende lot ×12，裸 per lot / een lot 零处——P1 奖项盒 与 cifras、金句 1、合买（P3 En jij/P7 词条/答案 131）、P8 答案 3/4/87/126/145/146 全带限定；其余 hoofdprijs 金额与西语原文同为 已定义指称（per tiende lot 已在 P1/金句 1 定死），非裸 lot。
- presidir：金句 7 荷译「176 stemmen om in ronde 1 voorzitter te worden」，与 P6 正文/程序盒「eerste ronde voorzitter te worden」 范围一致；176=350/2+1。
- En jij ×4：P2 带 in het Spaans+pagina 7 刊登承诺，P3/P4/P5 带 in het Spaans；PARA SEGUIR 三处荷译与核心讲解同范围（P4 核心 本无讲解），无丢限定。来信披露同核心：编辑示例+无真实来信+ 承诺顺延 VOL.10+Schrijf ons，下期预告带 tus cartas；VOL.10/ VOL.9 均不断行（卡面核）。
- 情态/截止/时态：overweegt ×4（se plantea 未弱化）；tot en met ×6 （含 Vallecana tot en met wo 23 dec. 23.00 uur）；uiterlijk op ma 22 maart 2027；binnen vijf dagen na de constituering；alleen Catalonië en Balearen；过去/将来时态无漂移。人称全 jij/祈使， u/uw 零处（指令/框题/ABSTRACT/金句同）。荷式数字小数逗号、 千分点、9.00 uur 式时间无误。日期星期 date -d 复核全对。
- 答案 150 编号连续；计算复核 88 题 72.000、96 题 108.000、 86/127 题 328.000、概率 1/100.000、15.304/serie 全对； keydiff=[137,138]。金句 8/8 西语逐字、body+P7 各一。
- text.md 首行 slug 为 es 家族多数惯例（8/11 版同），masthead 块 含 La Lucerna/SPAANS WEEKBLAD/VOL.9/EL GORDO·LAS CORTES· LA NAVIDAD 主题，裁定合格；框题齐全，header 为西语栏目名+ 荷语练习标签（Vul in/Koppel/Herschrijf/Vertalen 等），无英文 stub。

## 机械门自跑（全绿）
- occlusion_audit selftest OK、0 flags、NEW vs core 0；boxtitle 47 titles/347 lines/0 DEFECT/0 marginal；spill 38 boxes/0 SPILL； p8 compare CLEAN missing=[] extra=0 keydiff=[137,138]（150/150 note-set 相等）；freeze diff 新增 Latin 494、新增 CJK 9（全 U+3000）；style_check rc=0（8 页、徽章 138 mismatch 0、CJK 0、 P8 最小字 10.12pt）；pdf_edge_scan 0 TOUCH/0 NEAR；checks.py PASS。
- pdftotext print/web 逐字节一致 55,931B，各 8 页；KIT 载 q80 压图 diff print 0.000098 / web 0.000150 ≤0.0005（未用 q85）。
- scratch 重建 run.py：TOTAL 150、A2 48/B1 74/B2 28、分页 10/18/18/18/18/18/12/38、题型计数、MODELO 89 词、flow 末端 与 KIT 全一致，零 FLOW OVERFLOW/HEAD TOO WIDE，重建 SVG 8/8 与版目录逐字节同（源修后卡/PDF 不陈旧）。
- 8 卡逐张目检：badge/页脚线不压图、无溢出重叠、框 subline/ header/指令右缘不触边、图注与图相符。

## Verdict FINAL：整轮零问题，可定稿（未 insert/commit/push）。
