# NOT FINAL — proofread-round2-independent（2026-w53-zh-cn-fr，VOL.10）

独立校对（怀疑视角，只校对、未改文件、未发布）。范围：SOP 全文、
brief-proofreader、WEEKLY-KIT、proofread-round1、core-zh-cn 对照；
8 张 cards 逐版看图 + P1 报头顶行/日期串/徽章行放大裁图；
.text.md 法语层逐行精读并与核心英文讲解层逐条对译核；
150 题编号/答案/算术复核；机械门自跑。

## 问题（1 条）

1. **P8 答案简析 Q58 法语事实偏移**：印作「58. 31 — 31 éditions
   déjà tenues en 2026 ; 2027 sera la 32e.」核心原文为「31 editions
   already held by 2026; 2027 is the 32nd」，正文为「自1996年以来
   已连续举办31届，2027年元旦这一届是第32届」——「tenues en 2026」
   在法语里把 31 届定位在 2026 一年内，与事实不符（限定半句
   「截至」丢失）。**裁决（怎么改）**：改为「58. 31 — 31 éditions
   déjà tenues à ce jour ; 2027 sera la 32e.」（或「d'ici à 2026」），
   整期重渲染、更新四 SHA 与 KIT，再做一整轮独立校对；其余不动。

## 已核无问题项

- **P1 报头**：顶行「VOL. 10　第10号 / 每周读中文 LISEZ LE VRAI
  CHINOIS, CHAQUE SEMAINE / 2026年12月28日—2027年1月3日」三串
  放大裁图无 text-text 碰撞、日期串完整；徽章行「简体中文正文
  法语讲解 — TEXTES EN CHINOIS SIMPLIFIÉ EXPLICATIONS EN
  FRANÇAIS」在橄榄线下、与核心同位，线不穿字。8 版逐版看图无
  溢出/重叠/压页脚，图注与图面相符、Photo/CC0 署名齐。
- **中文冻结**：freeze diff --strict-cjk 新增 CJK 89 字，逐页构成
  恰为家具配对串「简体中文正文　法语讲解」（P1 12、其余各 11），
  无新目标语正文；.text.md CJK 差分同理（新增仅家具串，删去为
  页脚「第N版／共8版」+「英」）。matching/cloze 题干中文冻结。
  拼音 shàitú 晒图声调全，shàitu 零残留（text/PDF）。
- **字体面**：pdffonts print = NotoSerifCJKsc / NotoSansCJKsc +
  Newsreader + UnifrakturMaguntia，web = LucernaNotoSerifCJKSC /
  LucernaNotoSansCJKSC + LucernaNewsreader +
  LucernaUnifrakturMaguntia；无 TC/JP/KR 面，全部
  embedded/subset/unicode。print/web 均 8 页 1462.5×2025pt，
  pdftotext 逐字节一致（各 52,428 B）。
- **讲解层**：全法语原生，残留英文家具 0（the/and/with/answers/
  level/reading/exercise/complete/choose 均 0；Photo/CC0 照核心
  惯例）；gloss 词均在正文出现；来源限定半句保留（Tongcheng
  sur un mois、Meituan sur un an、plus de +225 %、environ
  +10 %、vers le 17 déc.、au 17 déc. (CCTV)、dès le 24 déc.）。
  除上条 Q58 外未见法语拼写/性数/变位/标点错误。
- **.text.md 内部语义**：standalone serif/sans 行、色值、字体名
  （Newsreader/Noto/Unifraktur）、构建日志碎片
  （FLOW/OVERFLOW/HEAD/TOTAL/.svg/.png）、流标签 P*-col* 均为 0
  （句中法语介词 sans 非字体 token）；题干齐、TOC 页码 2–8 版齐、
  金句来源 (p. 1/2/3/4/5/6/6/1) 8 条齐。
- **ABSTRACT**：法语单行、无 ASCII 双引号，含框架「150 exercices
  à partir des thèmes de cette semaine」，事实与本期一致。
- **题量/答案**：P8 note-set 150/150，p8 compare CLEAN
  （missing=[] extra_count=0 uncertain=[] keydiff=[]）；答案编号
  1–150 连续；算术复核 430+487=917、337−325=12、337−316=21、
  Q91 界 100、2+4+3=9、贺岁档 35 天、春节假 9 天、范文 126 字。
- **几何**：occlusion_audit 自检通过，0 flags（core 亦 0，NEW 0）；
  boxtitle_check 62 titles / 673 body lines，0 DEFECT / 0 OBSERVE /
  0 marginal。
- **TO-FILL**：7 项原样携带，计数与核心一致（TO-FILL-1 两处、
  其余各一处），未预写结果。
- **日期星期**：date -d（Asia/Shanghai）复核 12-17 周四、12-21
  周一、12-26 周六、12-28 周一、12-31 周四、2027-01-01 周五、
  01-02 周六、01-03 周日、01-04 周一、01-05 周二、02-06 周六，
  与版面全对。
- **四 SHA 复算与 KIT/派单一致**：
  - text 2026-w53-zh-cn-fr.text.md：4a8fe511…ef58（53,070 B）
  - print Lucerna-VOL10-zh-cn-fr.pdf：662d6be5…2912（894,269 B）
  - web Lucerna-VOL10-zh-cn-fr-web.pdf：e4af51a0…75f6（731,849 B）
  - ABSTRACT.txt：54de5c8e…fa37（578 B）

## 结论

NOT FINAL：仅 Q58 一条法语简析限定丢失。按上裁决改一句、整期
重渲染并更新 SHA/KIT 后，须再做一整轮独立校对零问题才可 FINAL。
