NOT FINAL — 2027-w01 zh-cn-nl 独立校对 round 3（2026-12-28，修复后全轮重校）

问题清单（2 条，均为荷兰语讲解层；核心中文层无问题）：
1. P7 A2 栏题与首句把「量词」译作 "Telwoorden" / "Deze week heb je
   telwoorden nodig"（例：一场球赛、一届冰雪节、一份年货、一碗腊八粥）。
   荷兰语语法术语中 telwoord 是数词（一、二、第一），量词是 maatwoord
   （nl.wikipedia「Chinees maatwoord」：maatwoorden 插入 telwoord 与
   名词之间）；本刊 W52/W53 zh-cn-nl 同类栏题亦用 "Maatwoorden"。
   应改：栏题 "Maatwoorden"，首句 "Deze week heb je maatwoorden nodig:"。
2. P7 B2 栏 "Het ene haalt geld af aan de kassa, het andere geeft later
   geld terug." 中 geld afhalen 指取现/提款，与满减（结账时从总额扣除）
   不符，易误读为在收银台取钱。
   应改如 "Bij het ene gaat er aan de kassa geld van het totaal af, bij
   het andere krijg je later geld terug."

已核无误（全量）：
- round2 四处 + 同类一处修复均已落地且正确：P7 "Morgen wordt het beter."
  / "Eerste werkdag: 's avonds eerst de wedstrijden."；P8 答案51
  "Wacht op de officiële scores en vul ze daarna in."、143 "Draagt een
  dikke jas en kijkt naar de CBA."、135 "Morgen wordt het beter, 8 jan."。
- 四 SHA 自算与派单/KIT 一致：text 962d4cfd…09f8/50,238B，print
  0d96bb2f…40c1/876,265B，web 7631b4ab…b666/713,914B，ABSTRACT
  e0c54804…8c16/465B；核心 text 9a90fed8…fcc 复核一致。
- freeze diff --strict-cjk：added CJK = 0，added Latin 531，核心层未动，
  无中国国内政治内容；p8 compare --total 150：CLEAN，150/150 noted，
  keydiff []，编号1–150连续，逐题答案复核无误（30/200=15%、400减60、
  实付170、4%−1%=3个百分点、100/5000=2%、35天、9天、范文133字）。
- occlusion_audit 自检 OK、0 flags；boxtitle_check 62题/632行
  0 DEFECT/0 OBSERVE/0 marginal；8版逐版看图无溢出/重叠/压页脚，
  图注与图相符、CC0出处齐（8图），P6条形图比例与标注一致。
- pdftotext print = web 逐字节一致（各49,597B），均8页1462.5×2025pt；
  pdffonts 仅 CJK SC 面 + Newsreader + UnifrakturMaguntia，无 TC/JP/KR。
- 日期星期 date -d (Asia/Shanghai) 复核一致：1/4周一、1/5周二、1/7周四、
  1/8周五、1/9周六、1/10周日、1/14周四、1/15周五、1/20周三、
  2/5周五、2/6周六；荷兰语星期缩写 di/do/vr 正确。
- 荷兰语讲解层逐行精读（613行拉丁文本）：除上列2条外拼写/性数/变位/
  标点无误，Uitleg 注释词均真实出现在正文，无英文讲解残留；
  ABSTRACT 荷兰语单行、无 ASCII 双引号、内容属实。
- TO-FILL 共8处（1×2、2–7各1）与 KIT 一致，按裁决不阻塞 FINAL；
  翻译键/反向题干按裁决合法。

结论：修上列2条荷兰语后重渲，再做一轮全量校对方可 FINAL。
