verdict: FINAL（整轮全量零问题；TO-FILL 7项/8处按设计待填，不阻 FINAL）
# proofread-round2-independent — 2027-w01 zh-cn-it（VOL.11，target=zh-cn，native=it）
对象刊期 2027-01-04–01-10；核心 zh-cn round3 FINAL text
9a90fed8c0285543a4fbc6f9de5bda3ba1739bad9e2662af1bb752fffd509fcc（本轮复算一致）。
## 全量校对记录（零问题）
- 文本：P1–P8 全部可见文本逐版精读（text.md 3,936 行对照 8 张 cards）；
  简体核心冻结、无简繁互译痕迹；意语讲解层原生（Nota/Parole chiave/
  Pagina/图注/题干说明/答案简析），无英语讲解残留（家具/星期/月份
  英文词 grep 零命中）；各版 Nota 注释词（小寒/冰雪节/年货/返岗、腊月、
  上映/排片/选座/收官、主场/客场/对阵/开幕、祈愿/截止/报告/晒图、
  满减/返利/实付/百分点）均真实出现在正文；意语拼写/重音/性数/标点
  无误（1,25 milioni、40.000、43ª 等意式数字格式正确）。
- 答案：150 题逐题对题面/正文/图表复核，编号 1–150 连续，目录/跨版
  引用（导读 pp.1 e 4 / pp.2 e 6、快讯第5/3/4版）与级别徽章无误；
  图表复算返利 1%/1.5%/2%/3%/4%、差 3 个百分点、满200减30实付170、
  满400减60实付340、15% 均正确；范文 133 字（要求 120–180）。
- 事实日期：TZ=Asia/Shanghai date -d 复核 1/1周五、1/4周一、1/5周二、
  1/7周四、1/8周五、1/9周六、1/10周日、1/14周四、1/15周五、1/18周一、
  1/20周三、1/22周五、1/26周二、1/31周日、2/1周一、2/5周五、2/6周六、
  2/13周六、2/14周日及 12/16、12/24、12/26、12/28、12/31、11/27，
  与版面及意语层（mar./gio./ven.、gen./dic.）一致；核心事实承 trend-zh-cn
  与核心 round3 核验，意语层未引入新事实；红线合规（无中国国内政治、
  无国际政治）。
- 看图：cards 8 版逐版目检，无溢出/重叠/压页脚；图注与图相符
  （烟花/陆家嘴/爆米花/山/手机/毛笔/书写），CC0 出处齐全。
- CJK：pdffonts print+web 仅 Noto Serif/Sans CJK SC 面 + Newsreader +
  UnifrakturMaguntia，无 TC/JP/KR 面；freeze --strict-cjk 新增 CJK=0
  （减少为图注/家具中译意所致）；D2 交界无吃空格（CJK↔Latin 直接相邻
  grep 零命中，括号前无空格为核心冻结排版）；kinsoku 视觉行首无
  。，等禁则违例（》行首为核心同版冻结排版）。
- TO-FILL：正文 TO-FILL-1×2（P1/P6）、2–7 各×1，共 7 项/8 处，
  与 KIT 清单及到期日一一对应，未预填；W53 承诺（读者园地/最佳作文
  顺延 VOL.12 披露 P7、冰雪节预告兑现 P1/P4）已兑现。
- ABSTRACT：意语单行、无 ASCII 双引号，刊名/级别/150 题/主题与本期一致。
## 机械门自重跑
- freeze.py diff --strict-cjk：added CJK=0（全页），added Latin 559 strings。
- p8.py compare --total 150：CLEAN，150/150 noted 两侧，keydiff=[]。
- occlusion_audit.py：selftest OK，0 flags。boxtitle_check.py：62 titles、
  631 body lines，0 DEFECT/0 OBSERVE/0 marginal。spill_sweep.py：39 boxes，
  0 SPILL（137 OBSERVE）。
- pdftotext print=web 逐字节一致，各 50,118 B；pdfinfo 两版均 8 页
  1462.5×2025pt。
## 四 SHA 复算（与派单/KIT 一致）
- text 50,815 B 7ddd012d69a0e91a9f973f5bc727f053d00cfdda3a2a973e9e77da8b6d7d69cc
- print 866,571 B 11ef09d77c4f0f88bcd4e95159519d3f659df3c21a2af4c85925f185487df421
- web 704,219 B 6aefad00a220e6f87e54b754696c7d17c2ee7faf5a7d3ad4443c8d2ebf4f9810
- ABSTRACT 497 B 9537737e682457c6aad24b1217c91d3eb533cf8d1e98a43f77c9db478864d5da
未改任何文件（本报告除外）、未发布、未 git。
