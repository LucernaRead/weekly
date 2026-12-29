FINAL — 2027-w01 zh-tw-pt 独立校对 round 2，整轮零问题（TO-FILL 31 处设计内，不阻塞）。

范围：SOP 全文 + 校对 brief + 本版 KIT/自校 round1 + 核心 KIT + trend-zh-tw.md；
8 版可见文本全量精读（繁中核心对照核心版、葡语讲解层逐句对照核心英文讲解层），
150 题答案逐题复核（题面/原文/图表/算术），8 张 cards 逐版目检，机械门自跑。
简繁独立、未参 zh-cn（按裁决）。

四 SHA 自算复核（与派单/KIT 一致）：
- text 49,410B a7cab1cd40ec451319cac4016907e24db1f01a6a553b9d4859713664fc9af4dc
- print 1,101,891B b6253be2e019fb51bc693be86a266c45567af2eb70fff71c43d823aa9e34b43c
- web 904,509B 56b2926ab118ea0fbbbdd0d640e04cb9ee4106467ad8c648bb5525568cbd9a45
- ABSTRACT 534B 4ff42e289a27ad4e10b8b6ae56a8322b4cb9a782f9eaef20f4600f813e1fd1ad
- 核心 text 233cceba…e34 自算一致。

机械门（自跑）：occlusion_audit 0 flags（阳性对照触发，NEW vs core 0）；
boxtitle_check 46 titles/576 body lines，0 DEFECT/0 OBSERVE/0 marginal；
p8 compare CLEAN 150/150 missing=[] extra=0 keydiff=[]；
freeze diff --strict-cjk added CJK 0（每页仅家具标签 CJK 减少）；
checks.py PASS（金句 8 条各 2×、SIMP_ONLY_HITS []、P4 时间轴点/P6 条宽精确）；
pdftotext -layout print vs web 逐字节一致 106,467B；8 页 1462.5×2025pt；
pdffonts 仅 Noto Serif/Sans CJK TC + Newsreader（+DejaVu bold），无 SC 面。

内容核查：
- 葡语层全量（家具/栏题/Notas 框/图注/P7 诊所·句式·读者园地·金句译文/150 条答案简析/
  ABSTRACT）：欧葡一致（comboio、bilhetes、desporto、equipa、alinhamento、Taipé、
  húmido、prémios、espetáculo，tu 式祈使全程一致）；巴西葡语词扫描零命中；
  英文残留扫描零命中；无截断句、无重复词；注释词均真实见于正文。
- 答案：编号 1–150 连续，键与核心逐题同（p8 keydiff=[]），简析与键相符；
  算术复核全对（7/10/11/21 天、10−7=3、21−11=10、1/23–2/4 共13天、
  小寒→大寒15天、1/4→1/22 共18天、18h−15h=3h、光影5h、1/4–1/10 相隔6天）。
- 日期星期 date -d Asia/Taipei 全核：1/4 周一…1/10 周日、1/20 周三、1/21 周四、
  1/22 周五、1/23 周六、1/31 周日、2/4 周四、2/10 周三，与正文/答案一致；
  事实（台铁/高铁开卖与付款、学测查/看试场、WinterFest、网球、YOASOBI、职篮、
  小寒/大寒、尾牙、迪化街含末日 22:30 例外）与 trend 来源/KIT 一致，无新事实。
- 目检 8 版：无溢出/重叠/压页脚/框题截断；图与图注相符且均标资料照片+出处
  （train/tennis/concert/harbour/books/notes CC0/PD）；P1 徽章配对可见
  （繁體中文版/台灣　香港/TAIWAN E HONG KONG + Notas em português）；
  P6 条形图 7/10/11/21 成比例、P4 时间轴点位精确；P7 金句 8 条逐字取自本期标题、版号对。
- TO-FILL text.md 内 31 处（12-27×4、01-01×6、01-03×9、01-05×2、01-10×10），
  与 KIT 清单一致，设计内保留；承诺兑现（抢票/学测更正/WinterFest/读者来信顺延 VOL.12）
  与核心 KIT 一致。ABSTRACT 葡语单行、无 ASCII 双引号，含刊名/VOL.11/A2–B2/150 题。

结论：FINAL，零问题。未改任何文件（除本报告），未 git。
