FINAL — W53 zh-cn-de 更正独立复校整轮零问题（P5 拼音 shàitu→shàitú）

# W53 zh-cn-de 更正独立复校报告（新派怀疑视角，全量）

对象：/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-cn-de/
依据：SOP /home/hatch/workspace/weekly-direct/SOP.md 全文、brief-proofreader.md、
版目录 WEEKLY-KIT.md + FIX-LOG.md。复校员未改任何生产文件、未发布；
run.py 只在 scratch 副本跑（跑完已删 scratch）。

## 更正核验

- 旧文零残留、新文在位：源 content56.py、.text.md、svg/p5-qingnian.svg、
  print 与 web PDF 文本层中，旧文 shàitu 各 0 处、新文 shàitú 各 1 处。
  P5 整页卡图目检：Hinweise 词注「shàitú 晒图 — ein Bild online teilen.」
  声调在位，词注框行数不变，无溢出/重叠。拼音正确：晒 shài + 图 tú。
- 与已发版 diff 仅该字：已发 tracked
  /home/hatch/workspace/weekly-direct/issues/2026-w53/2026-w53-zh-cn-de/2026-w53-zh-cn-de.text.md
  对新 .text.md 做 diff，唯一 hunk 为 P5 词注一行 shàitu→shàitú，无其他差异。

## 全量精读与答案

- 全部可见文本逐版精读（.text.md 3961 行全读 + 8 页卡图对照）：简体正文
  拼写/标点/重复词/截断句无问题；德语讲解层全德语、无他语讲解残留，
  Hinweise 注释词（跨年夜/售罄/拼假/零点、候补/返程/返岗、晚会/官宣/
  锁房/收官、登高/主会场/对阵/峰值、词元/盘点/爱你老己/晒图、口径/
  月环比/同比/百分点）均真实出现在正文。平台名、口径与限定词
  （über/etwa/bis zum/ab dem/gegenüber dem Vormonat/Vorjahr）逐项保留。
- 150 答案逐题复核：编号 1–150 连续无缺重，页分布 P1 10 / P2–P6 各 18 /
  P7 12 / P8 38，级别 A2 59 / B1 65 / B2 26；逐题对题面/原文/图表验算
  全对（含 430+487=917、2+4+3=9、337−325=12、337−316=21、
  325 对「超过225」高不到 100、贺岁档 11-27 至 12-31 共 35 天、
  登高 1996 年以来已办 31 届/2027 年第 32 届、范文 126 字在 120–180 内）。
  目录页码/级别、跨版引用（第 3/4/5/6/8 版）与版面一致。
- 日期星期 date -d（Asia/Shanghai）复核：12-17 周四、12-21 周一、
  12-26 周六、12-28 周一、12-31 周四、2027-01-01 周五、01-02 周六、
  01-03 周日、01-04 周一、01-05 周二、02-06 周六，与版面一致。

## 机械门（自跑）

- scratch 副本 run.py：rc=0，TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE；
  重跑产出的 8 个 SVG 与版目录 svg/ 逐字节相同。
- freeze diff core-zh-cn → 本版 --strict-cjk：added CJK 89（P1 12、其余
  各 11），逐字构成仅家具配对串「　简体中文正文　德语讲解」（P1 另含徽章
  同串），无新目标语正文，与 KIT 裁定相同。
- p8 compare（core vs 本版）：CLEAN，150/150 noted，missing=[] extra=0
  uncertain=[] keydiff=[]（P8 note-set 与核心相等）。
- occlusion_audit（selftest 通过）：0 flags。
- boxtitle_check：62 titles、684 body lines，0 DEFECT / 0 OBSERVE / 0 marginal。
- spill_sweep：39 boxes，0 SPILL（140 OBSERVE 为邻框文本）。
- pdftotext：print = web 逐字节一致，各 52,150 B（>0，文字层合格）；
  pdfinfo 两版均 8 页、1462.5×2025pt。
- .text.md 内部语义 grep（SOP/proofread/geometry/occlusion/insert.py/
  lint/weekly-git/scratch/内部/校对记录）：0 命中。
- TO-FILL 与 KIT 一致：正文 8 处字面标记（TO-FILL-1 两处 P1/P6，
  TO-FILL-2 至 TO-FILL-7 各一处），到期日与 KIT 清单逐项相同。

## CJK 字体 / 断行 / 看图

- pdffonts 双层：print 为 NotoSerifCJKsc / NotoSansCJKsc（核心简体层）
  + Newsreader（德语讲解层）+ UnifrakturMaguntia；web 为
  LucernaNotoSerifCJKSC / LucernaNotoSansCJKSC + LucernaNewsreader +
  LucernaUnifrakturMaguntia。无 TC/JP/KR 面，无错字形面。
- kinsoku 与 CJK↔Latin 交界：8 页卡图逐页目检，行首无闭合标点、
  Hinweise/栏头/P7 教学段/P8 简析接缝无粘连、无吃空格、无豆腐块。
- 8 页看图：无溢出/重叠/压页脚；7 图图注与图面相符、Photo 署名与 CC0
  小字齐全；P6 条形图「全部出发」轮廓条+延伸段与注明一致。
- P1 masthead zoom（卡图顶部 1950×520 裁图）：Lucerna 刊头、简体中文版
  VOL.10、徽章行、蛾标与橄榄线均干净，无压字/截断。
- VOL.11 不破行：P7 四处（读者园地「顺延至VOL.11。」、德语注
  「Auf VOL.11 verschoben」、下期预告标题「Nächste Woche (VOL.11)」、
  正文「下期是VOL.11：」）均在同一行内。

## 四 SHA 复算（sha256sum 实测，与派单/KIT 一致）

- text 2026-w53-zh-cn-de.text.md：52,812 B
  4e217fc84af66e4c3a650884ce5944078e960ebbfa5a0eb5c77316cf0c7cfa25
- print Lucerna-VOL10-zh-cn-de.pdf：898,413 B
  d4bdcd1e44fea306ad9b2faaf50629412f7a2f9327ecf6609a6e8faece31c46a
- web Lucerna-VOL10-zh-cn-de-web.pdf：735,981 B
  159bd51247f800554a130a47c4bb767d270a563b8da667ac1534132823ab09e4
- ABSTRACT.txt：505 B（未变，德语单行，无 ASCII 双引号）
  9f5ed5af191194da03cc788b15a68cbe0593e98928bd12f1f97fc46a63e4e0c7

## 结论

问题 0 项。verdict：FINAL。更正 commit 与发布由 publisher 做，
本复校未动 index.json、未发布。
