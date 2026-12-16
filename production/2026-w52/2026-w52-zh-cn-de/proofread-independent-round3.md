# proofread-independent-round3 — 2026-w52-zh-cn-de VOL.9 独立校对

FINAL — 整轮全量校对零问题。

对象：简体中文正文（core-zh-cn 冻结）× 德语讲解，VOL.9，
2026-12-21–27。方法：SOP.md、weekly-git/AGENTS.md、W52 校对 brief、
WEEKLY-KIT.md、proofread-round1.md、PROOFREAD-R2.md 全文；text.md
8 版逐页精读、德语讲解逐句对简中正文、150 题与 150 条简析逐题复核；
8 张 cards 逐张目检；机械门自跑。未改任何构建文件（本报告除外），
未 insert/commit/push，未在版目录跑 run.py。

## R2 三处修复复核（均在位，无回归）

1. P2 你知道吗栏头「Wusstest du schon?」；全版 Sie/Ihnen 扫描 0 命中，
   du 人称一致（含指令 Lies/Setze/Schreib/Merke dir/Bilde/Probier/
   Benutze/Denk nach、五处 Und du?、P7 金句注与盒标题）。
2. P7 易错诊所「Weihnachten: kein gesetzlicher Feiertag auf dem
   Festland.」，gesetzlicher 在位，与 Q14/Q115/Q148 一致；诊所框内
   换行正常、无溢出。法定限定全版 4 处（诊所 + 三条简析）齐全。
3. P7 读者园地「keine echten Briefe bis einschließlich 14. Dezember;
   auf VOL.10 verschoben, nicht gestrichen.」，含当日标明、延期不是
   取消保留；框内行数正常。

## 德语讲解逐句对简中

- 限定词不丢：哈尔滨第 28 届 12-16 10:00 开园；标准成人票 298 元
  12-16 至 12-23 含当日（bis einschließlich 23. Dezember，见
  Q9/Q122/诊所/ABSTRACT）、328 元 12-24 起（ab dem 24. Dezember，
  见 Q4/Q84/Q85/Q90/Q130/Q137、P6 图注、诊所、ABSTRACT）；
  vivo S70 ab 3.399 Yuan、Verkauf ab 18. Dezember（Q68/Q77/ABSTRACT）；
  冬至 12-22；贺岁档 35 天含起止日（Q29 bis einschließlich
  31. Dezember）；报告数字非官方统计（Q83/Q86/Q129 laut Bericht/
  Berichtszahl/keine amtliche Statistik）；练习数据非真实价格
  （P6 图注、Q87/Q120、诊所）；官方 Paarungen und Berichte、
  Ergebnisse … nie geraten（P4/Q51）；金句 8 条德语注限定完整、
  页码 S.1–S.6 正确；预告 Nächste Woche (VOL.10) 无误。
- 德语拼写/性数/变位/标点/数字格式（千分点 3.399/10.053/1.200/
  3.284/1.074、小数逗号 1,25/2,8/6,3/62,5）无误；英文残留仅
  Photo: 署名行与 Level 标签（照核心惯例）；繁体特征字扫描 0 命中。
- 红线：无中国国内政治、无国际政治；简繁独立。

## 150 题、键、TO-FILL

- p8 compare 自跑 CLEAN：core/edition 各 150 noted，missing=[]
  extra_count=0 uncertain=[] keydiff=[]（P8 note-set 与核心相等）。
- 键抽核与派单一致：Q2=16、Q4=328、Q7=C、Q9=B、Q113=A、Q116=A、
  Q121=A、Q122=B；算术 358−328=30、328×3=984、1.074−984=90、
  125/2=62,5、240−125=115、预算合计 3.284、数九 81、贺岁档 35 天均对；
  编号 1–150 连续，页分布与级别徽章（A2/B1/B2）与 KIT 一致，
  首行标题「## 头版　Titelseite」无误。
- TO-FILL-1…9 在 text.md 与 print 文字层各恰出现 1 次，到期日与
  KIT 表一致，未编数。

## 机械门（自跑）

- occlusion_audit（selftest 通过）：0 flags。
- boxtitle_check：56 titles、634 body lines，0 DEFECT / 0 OBSERVE /
  0 marginal；盒标题与右缘（栏头、Antworten auf Seite 8 等指令右端）
  目检均在版心内、不贴边。
- spill_sweep：36 boxes，0 SPILL（105 OBSERVE 为邻框文本）。
- freeze diff --strict-cjk：新增 CJK 89 字逐页裁定，恰为家具配对串
  「　简体中文正文　德语讲解」（P1 12 字含刊头徽章、其余各页 11 字），
  无新目标语正文，核心冻结成立。
- 8 张 cards 逐张目检：无溢出/重叠/压页脚；刊头徽章
  「简体中文正文　德语讲解 — VEREINFACHTER CHINESISCHER TEXT
  ERKLÄRUNGEN AUF DEUTSCH」完整；7 图图注与图面相符、授权小字齐全，
  assets 8 件与核心逐字节相同（cmp 核对）。
- CJK 字体：pdffonts print 为 NotoSerifCJKsc/NotoSansCJKsc +
  Newsreader + UnifrakturMaguntia，web 为 LucernaNotoSerifCJKSC/
  LucernaNotoSansCJKSC + LucernaNewsreader +
  LucernaUnifrakturMaguntia；SC 面齐全，无 TC/JP/KR 面。
  CJK↔Latin 交界（Hinweise 词注、栏头、P7 Muster: 越…越…、Q103 张）
  目检有间隙、不粘连、无豆腐块。
- print/web 均 8 页、1462.5×2025 pt；pdftotext 各 45,940 B 且
  cmp 逐字节一致，文字层合格。
- 日期星期 date -d（Asia/Shanghai）复核：12-16 周三、12-18 周五、
  12-20 周日、12-21 周一至 12-27 周日、12-22 周二、12-24 周四、
  12-25 周五、12-31 周四、2027-01-01 周五至 01-03 周日，与版面一致。
- ABSTRACT：德语单行 603 B，无 ASCII 双引号，含刊名/目标语/
  A2–B2/150 题与真实主题，票价与 vivo 限定齐全。
- KIT 实测计数（8 版/150 题/56 titles/634 body lines/36 boxes/
  pdftotext 45,940 B）自测复现，与 KIT 一致。

## 四 SHA 复核（sha256sum 自测，与派单/KIT 一致）

- text 2026-w52-zh-cn-de.text.md：46,483 B
  0d52d7a4ff9f4463da8f5a670101481b382f9f8925a8838028a2824a1e00a52c
- print Lucerna-VOL9-zh-cn-de.pdf：893,800 B
  bdd945c5009e67acf83531ed1cc25040bdefdd56f7fac81b6263172b8f526a62
- web Lucerna-VOL9-zh-cn-de-web.pdf：743,592 B
  c671459be7f09f7451ce472b481cf89a505ef7e4290d5ee8c87a9e5ef9367c7d
- ABSTRACT.txt：603 B
  e15689f73a1ac240cf5bd3c324aa831a6780818821826efa77ba84cd70882279

结论：FINAL。整轮零问题，可定稿。
