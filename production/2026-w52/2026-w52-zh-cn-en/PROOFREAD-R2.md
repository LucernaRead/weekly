# PROOFREAD-R2 — 2026-w52-zh-cn-en VOL.9 独立校对

FINAL — 完整一轮零问题，可定稿。

对象：简体中文目标 × 英语读者（核心形态版，核心 core-zh-cn 冻结）。
方法：SOP.md、weekly-git/AGENTS.md、W52 校对 brief、核心与本版
WEEKLY-KIT.md、builder 自校 proofread-round1.md 全文；8 张 cards
逐张目检（含 Notes/P7 交界放大裁切）；英语讲解层逐句对简中正文；
150 题逐题复核；机械门自跑。未改任何构建文件（本报告除外），
未 insert/commit/push，未在版目录跑 run.py，未碰 weekly-direct。

## 四 SHA 复核（sha256sum 自测，与派单/KIT 一致）

- text 2026-w52-zh-cn-en.text.md：44,888 B
  61f6a388d6ebc04b072796e3debc39538646e8abb6cc327f7bcdaa8227f74bf7
- print Lucerna-VOL9-zh-cn-en.pdf：889,824 B
  fd5f67fa822721bb3d857bfec4c7e901c0e57a825e73f529b28dd9f9fc6fbf98
- web q80 Lucerna-VOL9-zh-cn-en-web.pdf：739,616 B
  bef599b010c35c1e81c91f1162df588ecc3f020f04569556379f4bd406d860c9
- ABSTRACT.txt：307 B
  a911424af79983f7823a471d2efd5f31f0b54bc874b00eeea0d7aca454dabd1a

## 逐项结论（全过）

- **与核心逐字一致**：8/8 SVG 与核心逐字节相同（diff -rq 无差），
  text.md 与核心逐字节相同（cmp 通过），assets 8 件与核心相同；
  content*.py 与核心仅 OUT 路径一行不同，svglib.py/bslib4.py 无差。
  freeze diff --strict-cjk 自跑：8 页均 +0/−0 串，新增 CJK 0、
  新增 Latin 串 0（unexpected 0），逐页 CJK 1156/1158/1148/983/
  1075/1036/942/935 与核心相等。
- **英语讲解层逐句对简中正文**：刊头徽章、栏头（Front page / Life /
  Culture / Sport / Youth / Deep read / Language focus /
  Test & keys）、Notes 词注（注释词均真实出现在正文）、题干说明、
  P7 三级教学段/易错诊所/句式框、金句 8 条（逐字出自本期文章，
  英译与页码 p.1–p.6 正确）、And-you 五处、预告栏头
  Next week (VOL.10)、图注、P8 150 条简析全英语原生，无他语讲解
  残留（Photo: 署名照惯例）。限定不丢：哈尔滨第 28 届 12-16 10:00
  开园、标准成人票 298 元 12-16 至 12-23、328 元 12-24 起
  （Q9/Q122 简析「328 yuan from Dec 24 (298 until Dec 23)」对偶
  表述含当日无歧义；Q84/Q85/Q90/Q130/Q137 题面均带「12月24日起」，
  P6 正文与预算段同带限定，图注「Practice data only; tickets at
  328 yuan x 3」与中文图注对应）；vivo S70 3399 元起、12-18 开售
  （正文与青年小日历一致）；冬至 12-22；法定假日作 public holiday
  （Q14/Q115/Q148、易错诊所一致）；截至作 by Dec 10 / by Dec 14、
  近 70 作 Nearly 70、破/超作 Over、报告口径非官方统计、练习数据
  非真实价格均保留。人称统一 you/your。
- **150 题与键**：编号 1–150 连续，页分布 P1 10 / P2–P6 各 18 /
  P7 12 / P8 38，级别 A2 59 / B1 65 / B2 26，题型完成句子 69、
  单选 49、词汇配对 20、完形单选 11、写作 1（范文 142 字，
  120–180 内），均自测复现。键 Q2=16、Q4=328、Q7=C、Q9=B、
  Q113=A、Q116=A、Q121=A、Q122=B 与正文一致；算术 358−328=30、
  328×3=984、1074−984=90、125/2=62.5、240−125=115、预算合计
  3284、数九 81、贺岁档 35 天均对。p8 compare 自跑 CLEAN，
  150/150 noted，missing=[] extra_count=0 uncertain=[]
  keydiff=[]（P8 note-set 与核心相等）。
- **TO-FILL 9**：text.md 中 TO-FILL-1…9 各恰出现 1 次、10/11 为 0，
  到期日与 KIT 表一致（1:2026-12-28、2:12-27、3:12-21、
  4:12-28、5:12-28、6:12-21、7:12-21、8:12-31、9:12-28），
  未编数。红线：无中国国内政治、无国际政治（政治/选举/政府/主席/
  战争/外交/台湾/香港/澳门词扫均 0）；简繁独立，无繁体混入。
- **几何/目检**：occlusion_audit 自跑（selftest 通过）0 flags；
  boxtitle_check 56 titles、624 body lines，0 DEFECT / 0 OBSERVE /
  0 marginal；spill_sweep 36 boxes，0 SPILL（100 OBSERVE 为邻框
  文本，与核心同）。8 张 cards 逐张目检无溢出/重叠/压页脚，盒标题、
  栏头、指令右缘 ink 均在版心内；CJK↔Latin 交界放大核查（Notes
  pinyin↔汉字含 P5 gōngsī↔一人公司墨迹间隙 4px、P7 快照↔(a、
  栏头中英交界）有间隙、不粘连、无豆腐块；7 图图注与图面相符、
  授权小字齐全。P8 答案字号 13.3px = 9.975pt（≥9.75pt），答案
  基线最高 y=2523.7px、「— Page 8 —」y=2537.1px，均在页脚带
  y>2580 之外。
- **CJK 字体**：pdffonts print 为 NotoSerifCJKsc/NotoSansCJKsc +
  Newsreader + UnifrakturMaguntia，web 为 LucernaNotoSerifCJKSC/
  LucernaNotoSansCJKSC + LucernaNewsreader +
  LucernaUnifrakturMaguntia；仅 SC 面，无 TC/JP/KR 面。
- **PDF 文字层**：print/web 均 8 页、1462.5×2025pt；pdftotext
  各 44,372 B 且逐字节一致（cmp 通过），web 文字层合格。
  web vs print 渲染差自测（pdftoppm 72dpi 逐页平均绝对差/255）：
  P1 0.001861、其余 ≤0.000352、8 页均值 0.000426，与 KIT 同值，
  q80 保留成立。
- **ABSTRACT**：英语单行 307 B，无 ASCII 双引号，含刊名/目标语/
  VOL.9/A2–B2/150 题与真实主题（冰雪大世界/冬至/平安果/贺岁档/
  滑雪/CBA/流行语/冰雪经济）。
- **text.md 标题**：首节标题「## 头版　Front page」，开头刊头行含
  Lucerna、简体中文版 VOL.9 与主题「冰雪大世界　冬至　贺岁档」；
  8 节标题（头版/生活/文化/体育/青年/深读/词语/测验与答案 +
  英语副题）齐全，与核心 FINAL 版逐字节相同。
- **KIT 本版自有计数实测**：8 版/150 题/页分布/级别题型分布、
  freeze +0/−0 与新增 CJK/Latin 0、p8 150/150 keydiff=[]、
  56 titles/624 body lines、36 boxes、pdftotext 44,372 B、
  渲染差均值 0.000426/P1 0.001861、四 SHA 均自测复现，与 KIT 一致。
- **日期星期**：date -d（Asia/Shanghai）复核 12-16 周三、12-18 周五、
  12-20 周日、12-21 周一至 12-27 周日、12-22 周二、12-24 周四、
  12-25 周五、12-31 周四、2027-01-01 周五至 01-03 周日，与版面一致。

结论：FINAL。整轮零问题，可定稿。
