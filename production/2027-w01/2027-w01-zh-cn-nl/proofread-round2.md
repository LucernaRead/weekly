NOT FINAL — 2027-w01 zh-cn-nl 独立校对 round 2（2026-12-28）

问题清单（4 条，均为荷兰语讲解层；核心中文层无问题）：
1. P7 本周金句「明天，会更好」译文 "Morgen wordt beter." 缺形式主语 het。
   应改："Morgen wordt het beter."
2. P7 本周金句「返岗第一天晚上，球赛先到」译文
   "Weer aan het werk, en de games gaan voor." 中 games 指电子游戏，
   球赛应为 wedstrijden，且漏译「第一天晚上」。
   应改如 "Eerste werkdag: 's avonds eerst de wedstrijden."
3. P8 答案 51 注 "Wacht op officiële wedstrijden en verslagen."
   与题面（CBA 比分等官方公布后补填）不符。
   应改："Wacht op de officiële scores en vul ze daarna in."
4. P8 答案 143 注 "Draagt een dikke jas en kijkt CBA." 缺介词与冠词。
   应改："Draagt een dikke jas en kijkt naar de CBA."

已核无误（全量）：
- 四 SHA 自算与派单/KIT 一致：text 6147aa32…/50,211B，
  print 7abc9530…/876,231B，web fc1669c9…/713,887B，
  ABSTRACT e0c54804…/465B；核心 text 9a90fed8… 复核一致。
- freeze diff --strict-cjk：added CJK = 0，added Latin 531；
  核心层未动，无中国国内政治内容。
- p8 compare --total 150：CLEAN，150/150 noted，keydiff []；
  编号 1–150 连续，逐题答案复核无误（15%、1%–4%、3 个百分点、
  35 天、9 天、两段合计 50 天、范文实测 133 字）。
- occlusion_audit 自检 OK、0 flags；boxtitle_check 62 题/632 行
  0 DEFECT/0 OBSERVE/0 marginal；8 版看图无溢出/重叠/压页脚，
  图注与图相符、CC0 出处齐，P6 条形图比例与标注一致。
- pdftotext print = web 逐字节一致（各 49,570B），均 8 页
  1462.5×2025pt；pdffonts 仅 CJK SC 面 + Newsreader +
  UnifrakturMaguntia，无 TC/JP/KR。
- 日期星期 date -d (Asia/Shanghai) 复核与正文一致
  （1/4 周一、1/5 周二、1/7 周四、1/8 周五、1/9 周六、1/10 周日、
  1/14 周四、1/15 周五、1/20 周三、2/5 周五、2/6 周六）。
- 事实抽核新查来源：第 43 届哈尔滨国际冰雪节 1/5 开幕、冰雪大世界
  第 28 届 12/16 开园、328 元、125 万㎡/40 万 m³；京东年货节
  1/14 20:00–2/13、每满 200 减 30 上限 40,000、多买多返五档，
  均与正文一致。
- TO-FILL 共 8 处（1×2、2–7 各 1）与 KIT 一致，按裁决不阻塞；
  ABSTRACT 荷兰语单行、无 ASCII 双引号、内容属实。
- Uitleg 注释词均真实出现在正文；除上列 4 条外无英文讲解残留。

结论：修上列 4 条荷兰语后重渲，再做一轮全量校对方可 FINAL。
