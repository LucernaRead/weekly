FINAL — 2027-w01 zh-tw-pt 独立校对 round 3，整轮零问题（TO-FILL 31 处设计内，不阻塞）。
四 SHA 自算复核（与派单/KIT/FIX-LOG 逐字一致）：
- text 49,431B d68684f2504156e410946940d37ae3f3c599fb4eb71593622b37a678edbdbff7
- print 897,051B fc65670182d8c50156633c6cd81424498b36668ebfff18b3fee0457c568154e0
- web 904,530B f72fc4537d4f2f2942d429eddef73fc11b9013872535c2ba3e77df41d72c860f
- ABSTRACT 534B 4ff42e289a27ad4e10b8b6ae56a8322b4cb9a782f9eaef20f4600f813e1fd1ad
- 修复后核心 text 4da8b7f99be6fbef477c225143a6709c2e26cd73e7e6cef1d1b1f6ce043cbf9d 自算一致。
范围：SOP 全文 + 校对 brief + 本版 KIT/FIX-LOG/SYNC-LOG/自校 round1/独立 round2
+ 核心 KIT + trend-zh-tw.md；8 版可见文本全量精读，150 题答案逐题复核，8 张
cards 逐版目检，机械门自跑。简繁独立、未参 zh-cn（按裁决）。
机械门（自跑）：freeze diff --strict-cjk 对修复后核心 added CJK 0（每页仅家具
标签「英文講解」移除，核心繁中层逐字未动）；p8 compare CLEAN 150/150
missing=[] extra=0 keydiff=[]；occlusion_audit 0 flags（阳性对照触发，NEW vs
core 0）；boxtitle_check 46 titles/576 body lines，0 DEFECT/0 OBSERVE/0
marginal；checks.py PASS（金句 8 条各 2×、SIMP_ONLY_HITS []、P4 时间轴点/
P6 条宽精确）；pdftotext -layout print vs web 逐字节一致 106,482B；两 PDF
均 8 页 1462.5×2025pt；pdffonts 仅 Noto Serif/Sans CJK TC + Newsreader
（+DejaVu bold/刊头面），无 SC/JP/KR 面。
内容核查：
- 同步句 P6「比連假前多兩天、後多一天，共多三天」逐字在位（text.md 与
  p6 card 均见，换行干净）；算术自洽：連假 2/4–2/10 共7天，高鐵疏運
  2/2–2/11 共10天，前多2天（2、3日）后多1天（11日）共多3天；台鐵東部
  2/1–2/11 共11天、西部 2/2–2/11 共10天，全对。旧句「比連假前後各多
  一天多」全版无残留。
- 繁中核心全量精读：繁体台湾/香港用法一致（行事曆、機台、訂位代號、作客、
  收官、揮春/春聯分列），无简体字形、无大陆词汇混入；无截断句/重复词；
  P7 金句 8 条逐字取自本期标题、版号对；注释词均真实见于正文。
- 葡语讲解层全量逐条对照核心英文讲解层（家具/栏题/Notas 框/图注/P7 诊所·
  句式·读者园地·金句译文/150 条答案简析/ABSTRACT）：全葡萄牙语、无英文
  残留；欧葡一致（comboio、bilhetes、desporto、equipa、alinhamento、Taipé、
  húmido、prémios、espetáculo，tu 式祈使全程一致）；巴西葡语词扫描零命中；
  翻译题答案键读者语、反向题干合法（按裁决）。
- 答案：编号 1–150 连续无缺重，键与核心逐题同（p8 keydiff=[]），简析与键
  相符；算术复核全对（7/10/11/21 天、10−7=3、21−11=10、1/23–2/4 共13天、
  小寒→大寒15天、1/4→1/22 共18天、15h→18h 共3h、光影5h、1/4–1/10 相隔
  6天）；范文实数 126 字（120–180 内）。
- 日期星期 date -d Asia/Taipei 全核：1/3 周日、1/4 周一、1/5 周二、1/9 周六、
  1/10 周日、1/17 周日、1/20 周三、1/21 周四、1/22 周五、1/23 周六、
  1/24 周日、1/31 周日、2/4 周四、2/5 周五、2/6 周六、2/7 周日、2/10 周三、
  2/11 周四，与正文/答案一致；事实（台铁/高铁开卖与付款、学测查/看试场、
  WinterFest、网球、YOASOBI、职篮、小寒/大寒、尾牙、迪化街含末日 22:30
  例外）与 trend 来源/KIT 一致，无新事实。
- 目检 8 版：无溢出/重叠/压页脚/框题截断；图与图注相符且均标资料照片+出处
  （train/tennis/concert/harbour/books/notes CC0/PD）；P1 徽章配对可见
  （繁體中文版/台灣　香港/TAIWAN E HONG KONG + Notas em português）；
  P6 条形图 7/10/11/21 成比例、P4 时间轴点位精确。
- TO-FILL text.md/SVG 内各 31 处，与 KIT 清单一致（12-27×4、01-01×6、
  01-03×9、01-05×2、01-10×10），设计内保留；承诺兑现（抢票/学测更正/
  WinterFest/读者来信顺延 VOL.12）与核心 KIT 一致。ABSTRACT 葡语单行、
  无 ASCII 双引号，含刊名/VOL.11/A2–B2/150 题。 结论：FINAL，零问题。未改任何文件（除本报告），未发布，未 git。
