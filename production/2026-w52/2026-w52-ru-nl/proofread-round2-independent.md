# FINAL — 2026-w52-ru-nl 独立校对 round2（完整一轮，零问题）

范围：SOP/仓指南/校对 brief 全文；text.md 910 行逐版精读对 core-ru；
ABSTRACT、KIT、8 卡逐张目检；机械门全部自跑；未 insert/commit/push。

## 内容核对
- 俄语冻结：SVG 西里尔串对 core 新增 0；金句 8/8（check_core BAD 0）；
  TO-FILL 19 与 core 逐字同表（text 与 web 文字层均 19），未填未译。
- 事实口径：主树 12-22 装饰完成、主克里姆林宫儿童 ёлка 12-25、
  12-28–30 上班/上学、假期 12-31 起 11 天至 1-10、圣诞 1-7 且
  12-25 工作日、ёлка 为新年树；日期星期 date -d（Europe/Moscow）全合。
- P1 图注 December in de stad 与「Декабрь — в городе」相符，未误译圣诞。
- 荷兰讲解层全原生、无他语讲解残留；gloss 词均在正文出现
  （check_core gloss fails 0、orphan []、collisions 0）。
- 短串限定：金句/EN JIJ/teaser 保留日期地点（20 januari、Tsjeljabinsk、
  65 steden in twee maanden）；P6 图表俄题保留 НА ЧЕТВЕРЫХ 分母，
  荷注保留两法（officiële statistiek vs lage prijzen van grote ketens），
  日历条 werkdagen 21–25 / vrije dagen 26–27；нишевый 只作
  voor een kleine groep，未加强排他；31-12 为 verplaatste rustdag。
- person 全版 jij/je 一致（NU JIJ、EN JIJ?、je naam、je eigen mensen），
  无 u/uw；指令/框题/ABSTRACT/金句同口径。
- 来信：两例均标 (пример от редакции)，荷兰披露无真实来信、示例为编辑
  所作、承诺刊於 VOL.10；P2/P5 征稿与 P7 预告 VOL.10 完整不断行。
- text.md 首行含 Lucerna + VOL.9 + 荷兰主题；51 个 ### 与 core 齐平；
  练习标签/框题/页眉页脚荷兰语（Pagina N van 8、ANTWOORDEN PER PAGINA）。

## 计数与答案（实测，非信 KIT）
- 150 题连续无缺重；页分布与 KIT 同；A2 41 / B1 84 / B2 25；
  Aanvullen 54、Meerkeuze 55、Koppelen 20、Zinnen maken 12、
  Herschrijven 4、Anders zeggen 4、Opstel 1（范文 84 词）。
- 答案逐题对题面/原文/图表复核；610−357=253；p8 compare CLEAN，
  150 noted 双侧，missing=[] extra=0 keydiff=[]。

## 机械门（自跑）
- occlusion_audit svg：selftest OK，0 flags；boxtitle 80 题 0/0/0；
  spill 39 框 0 SPILL（174 OBSERVE）；freeze diff 新增 CJK 51 全 U+3000，
  新增 Latin 461 为荷兰讲解层。
- 8 卡逐张目检：badge/页脚不压图、无溢出重叠、框题/指令右缘不触边、
  西里尔词距与 core 同口径（Noto Serif 度量）、VOL.9/VOL.10 不断行。
- PDF 均 8 页；pdftotext print/web 逐字节同（63,954 B）；web 真渲染
  （荷兰层在文字层、字体嵌入）；q85 压图对 raw web 实测 max diff
  0.000190（p1）≤0.0005，与 KIT 记录一致。
- ABSTRACT 单行荷兰语、无 ASCII 双引号、603 B，主题/分级/150 题齐。

## 四 SHA 复算（与派单/KIT 一致）
- text c9d1e2f693470aa28855bfc3de9b50e646ea6ac81c3ce8be3f5d5fb2504770d4 69,261B
- print 899512b4732efd582ec2ad57aa0b657e8b29368461b4ed1323b935fd7b7904fb 597,687B
- web e90e73f71c3c078c54dffa8096322812319858748f48faa2e87be021bd66e5a8 595,933B
- ABSTRACT 6c2b652e9a4116ee673748179e9f3d2c43e878a38b5b6f462ae2efe592ac71d6 603B

结论：FINAL。整轮零问题。
