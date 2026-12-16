# PROOFREAD-R2 — 2026-w52-zh-cn-de VOL.9 独立校对

NOT FINAL — 完整一轮发现 3 处德语讲解层问题（见下），其余全过。
修复后须整期重渲染并从头再做一轮全量校对。

对象：简体中文目标 × 德语读者，核心 core-zh-cn 冻结。
方法：SOP.md、weekly-git/AGENTS.md、W52 校对 brief、builder 自校
proofread-round1.md、WEEKLY-KIT.md 全文；版面 text.md 与核心 text.md
全量 diff 逐行精读德语层并逐句对简中核心；8 张 cards 逐张目检
（含 Hinweise 交界、P1 徽章、P7 教学段放大裁切）；机械门自跑；
未改任何构建文件（本报告除外），未 insert/commit/push，
未在版目录跑 run.py，未碰 weekly-direct。

## 问题清单（3 处）

1. **P2 你知道吗栏头称呼不一致。**
   原文：「Wussten Sie schon?」
   问题：全版德语讲解层统一 du 称呼（Und du? / Lies Seite 2 /
   Setze … ein / Merke dir den Satz / Schreib zwei Sätze 等），
   此处独用 Sie，同一读者面称呼跳变。
   建议：「Wusstest du schon?」（更短，栏宽无碍）。

2. **P7 易错诊所第 2 条丢「法定」限定，范围变宽。**
   原文：中文正句「大陆圣诞节不是法定假日。」德语注
   「Weihnachten: kein Feiertag auf dem Festland.」
   问题：kein Feiertag 读作「根本不是节日/假日」，丢了 gesetzlicher
   限定；本版 Q14/Q115/Q148 简析均正确作「kein gesetzlicher
   Feiertag」，此处与之不一致且与中文口径不符。
   建议：「Weihnachten: kein gesetzlicher Feiertag auf dem Festland.」
   （多一词换行，诊所框内有余量，修复后须目检框内行数）。

3. **P7 读者园地编辑注期限含当日未标明。**
   原文：中文「截至12月14日，仍未收到，顺延至VOL.10。延期不是取消」
   德语注「Anmerkung: keine echten Briefe bis 14. Dezember; auf
   VOL.10 verschoben, nicht gestrichen.」
   问题：「nicht gestrichen」已正确对应「延期不是取消」；但裸
   「bis 14. Dezember」含/不含 14 日当日有歧义，中文「截至12月14日」
   为含当日口径。本版其余期限均已标明含当日（Q9/Q122/ABSTRACT/
   易错诊所「bis einschließlich 23. Dezember」、Q29「bis
   einschließlich 31. Dezember」），此处独缺。
   建议：「keine echten Briefe bis einschließlich 14. Dezember」
   或「Stand 14. Dezember: noch keine echten Briefe」，
   其余「auf VOL.10 verschoben, nicht gestrichen」不变。

## 四 SHA 复核（sha256sum 自测，与 builder 报告/KIT 一致）

- text 46,454 B
  addb6321f2d0fa8b547ac1778238aca483af5324ea993f8b9503004a6b197c62
- print 893,944 B
  68612791adfe6e77e797583fdcbd554204e72f6177cc0f9167dc9acc8533b8b4
- web q80 743,745 B
  55f9fd4f725a73ffa2c19fb879fc7cc25df255e0364fc0b9854a3dcb338b9032
- ABSTRACT 603 B
  e15689f73a1ac240cf5bd3c324aa831a6780818821826efa77ba84cd70882279

## 其余逐项结论（全过）

- **核心冻结/无繁体残留**：freeze diff --strict-cjk 新增 CJK 共 89 字，
  逐页新增字集恰为家具配对串「　简体中文正文　德语讲解」
  （P1 12 字含刊头徽章，其余各页 11 字），无新目标语正文；
  繁体特征字扫描（麼這裡國學門開關書語講讀寫測試題等）0 命中。
  红线：无中国国内政治、无国际政治。
- **德语讲解层逐句对核心**：刊头徽章、栏头（中文栏名照核心未改 +
  德语副题 Leben/Kultur/Sport/Jugend/Tiefenlektüre/Sprachfokus/
  Test und Lösungen）、Hinweise 词注、题干说明、P7 教学段/诊所/
  句式框/金句注、And-you、预告栏头、图注讲解部、P8 150 条简析、
  页脚全德语原生；英文残留仅 Photo: 署名行与 Level 标签（照核心惯例）。
  shorten 未丢关键限定：哈尔滨第 28 届 12-16 10:00 开园、标准成人票
  298 元 12-16 至 12-23（含当日，bis einschließlich）、328 元
  12-24 起（ab dem 24. Dezember，含 Q84/Q85/Q90/Q130/Q137 简析与
  P6 图注、易错诊所、ABSTRACT）；vivo S70 3399 元起（ab 3.399 Yuan）、
  12-18 开售（Verkauf ab 18. Dezember，Q68/Q77 简析与 ABSTRACT 均带）；
  冬至 12-22；延期不是取消作 nicht gestrichen（期限标明问题见上第 3 条）；
  范围/分母/情态/总数/期限锚点保留（如 Q83/Q88/Q129
  「10.053 × 100 Mio. Yuan … laut Bericht/Berichtszahl」、
  Q86 报告数字非官方统计、Q29 35 天含起止日、Q51 等官方 Paarungen
  und Berichte、P4 赛程注 Ergebnisse … nie geraten）；
  时态正确（如 Q48 eröffnete、Q59 eröffneten、Q116 Bekannt gegeben
  am 14. Dezember）；金句 8 条德语注限定词不丢、页码 S.1–S.6 正确；
  And-you 五处与中文问句对应；预告栏头 Nächste Woche (VOL.10) 无误。
  德语数字格式正确：千分点 3.399/10.053/1.200/3.284/1.074，
  小数逗号 1,25/6,3/2,8/62,5（键面 2.8/62.5 为中文核心键，未改）。
- **150 题与键**：p8 compare 自跑 CLEAN，150/150 noted，
  missing=[] extra_count=0 uncertain=[] keydiff=[]（note-set 与核心相等）；
  键抽核 Q2=16、Q4=328、Q7=C、Q9=B、Q113=A、Q116=A、Q121=A、Q122=B
  与核心一致；算术 358−328=30、328×3=984、1.074−984=90、
  125/2=62,5、240−125=115、预算合计 3.284、数九 81、贺岁档 35 天均对。
- **TO-FILL 9**：text.md 与 print 文字层中 TO-FILL-1…9 各恰出现 1 次，
  到期日与核心/KIT 表一致（1:12-28、2:12-27、3:12-21、4:12-28、
  5:12-28、6:12-21、7:12-21、8:12-31、9:12-28），未编数。
- **ABSTRACT**：德语单行 603 B，无 ASCII 双引号，含刊名/目标语/
  A2–B2/150 题与真实主题，票价与 vivo 限定齐全（见上）。
- **KIT 本版自有、计数实测**：8 版/150 题/页分布与级别题型分布、
  56 titles/634 body lines、36 boxes、pdftotext 45,911 B、
  渲染差均值 0.000426/P1 0.001861 均自测复现（见下），与 KIT 一致；
  assets 8 件与核心逐字节相同（md5 核对），图注与图面相符、授权小字齐全。
- **几何/目检**：occlusion_audit 正跑（venv python，版目录，
  不带 --selftest）0 flags；boxtitle_check 56 titles、634 body lines，
  0 DEFECT/0 OBSERVE/0 marginal；spill_sweep 36 boxes，0 SPILL
  （105 OBSERVE 为邻框文本）；8 张 cards 逐张目检无溢出/重叠/压页脚，
  盒标题、栏头右缘、指令右端（Antworten auf Seite 8 等）均在版心内、
  不贴边；CJK↔Latin 交界墨迹放大核查（Hinweise pinyin↔汉字、
  P7 Muster:越、栏头中德交界）有间隙、不粘连、无豆腐块。
- **CJK 字体**：pdffonts print 为 NotoSerifCJKsc/NotoSansCJKsc +
  Newsreader + UnifrakturMaguntia，web 为 LucernaNotoSerifCJKSC/
  LucernaNotoSansCJKSC + LucernaNewsreader +
  LucernaUnifrakturMaguntia；SC 面齐全，无 TC/JP/KR 面。
- **网页 PDF 文字层**：print/web 均 8 页、1462.5×2025 pt；
  pdftotext 各 45,911 B 且逐字节一致（cmp 通过），文字层合格。
  web vs print 渲染差自测（pdftoppm 72 dpi 逐页平均绝对差/255）：
  P1 0.001861、其余 ≤0.000352、8 页均值 0.000426，与 KIT 同值，
  q80 保留成立。
- **日期星期**：date -d（Asia/Shanghai）复核 12-16 周三、12-18 周五、
  12-20 周日、12-21 周一至 12-27 周日、12-22 周二、12-24 周四、
  12-25 周五、12-31 周四、2027-01-01 周五至 01-03 周日，与版面一致。

结论：NOT FINAL。仅上列 3 处德语层问题；修复后重渲染、更新四 SHA
与 KIT，再做一整轮独立校对，零问题才可定稿。
