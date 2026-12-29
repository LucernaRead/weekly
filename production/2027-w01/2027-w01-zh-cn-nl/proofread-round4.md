FINAL — 2027-w01 zh-cn-nl 独立校对 round 4（2026-12-28，修复后全轮重校，零问题）

round3 修复复核（均已落地且正确）：
- P7 A2 栏题/首句已改 "Maatwoorden" / "Deze week heb je maatwoorden
  nodig:"，例词 een wedstrijd / een editie van een festival / een set
  nieuwjaarswaren / een kom Laba-pap 与一场/一届/一份/一碗对应无误。
- P7 B2 已改 "Bij het ene gaat er aan de kassa geld van het totaal af,
  bij het andere krijg je later geld terug."，满减/返利区分准确。
- 同类 sweep 两处 "geen directe korting"（P7 金句、P6 练习注及答案
  86/92/96）与正文直降义一致；round2 五处修复（Morgen wordt het
  beter. / Eerste werkdag… / scores 注 / naar de CBA / 答案135）仍在位。

四 SHA 自算与派单/KIT 一致：text 47397fb5…bb4d6/50,272B，print
75985207…d4f73d/876,384B，web 52d5f415…ff745/714,026B，ABSTRACT
e0c54804…8c16/465B；核心 text 9a90fed8…fcc 复核一致。

全量已核无误：
- 荷兰语讲解层逐行精读（620 行拉丁文本）：拼写/性数/变位/标点/重复词
  无误；Uitleg 注释词均真实出现在正文；无英文讲解残留（the/and/with
  等 0 命中）；ABSTRACT 荷兰语单行、无 ASCII 双引号、内容属实。
- 核心中文层冻结未动，无中国国内政治内容；目录/跨版引用/级别徽章/
  页码（Pagina n van 8）一致；本周金句 8 条均出自本期文章且页码对。
- 答案 1–150 编号连续，逐题对题面/原文复核无误：30/200=15%、满400
  减60实付340、满200实付170、4%−1%=3个百分点、阶梯 1/1.5/2/3/4%
  （500返5…30000返1200）、100/5000=2%、上限40,000、35天（11/27–
  12/31）、春节假9天（2/5–2/13）、范文133字实数133。
- 日期星期 date -d（Asia/Shanghai）全对：1/4周一、1/5周二、1/6周三、
  1/7周四、1/8周五、1/9周六、1/10周日、1/14周四、1/15周五、1/20
  周三、2/5周五、2/6周六；荷兰语缩写 di/do/vr 正确。
- 机械门自跑：occlusion_audit 自检 OK、0 flags；boxtitle_check 62题/
  632行 0 DEFECT/0 OBSERVE/0 marginal；freeze diff --strict-cjk
  added CJK = 0、added Latin 531；p8 compare --total 150 CLEAN，
  150/150 noted，keydiff []。
- pdftotext print = web 逐字节一致（各49,628B），均8页1462.5×2025pt；
  pdffonts 仅 CJK SC 面 + Newsreader + UnifrakturMaguntia，无 TC/JP/KR。
- 8版逐版看图：无溢出/重叠/压页脚，8图图注与图相符、CC0出处齐，
  P6条形图比例与标注（1/1.5/2/3/4%）一致。
- TO-FILL 共8处（1×2、2–7各1）与 KIT 一致，按裁决设计内不阻塞 FINAL。

结论：本轮全量校对零问题，FINAL（TO-FILL 按裁决不阻塞）。
