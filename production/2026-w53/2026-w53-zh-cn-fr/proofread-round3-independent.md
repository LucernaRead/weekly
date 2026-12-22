NOT FINAL

# proofread-round3-independent — 2026-w53-zh-cn-fr（VOL.10，fix 后整轮独立重校）

独立校对（新派、怀疑视角，只校对、未改任何构建文件、未发布）。
范围：SOP 全文、brief-proofreader、WEEKLY-KIT / SYNC-LOG /
proofread-round1 / proofread-round2-independent / FIX-LOG、
core-zh-cn WEEKLY-KIT、trend-zh-cn.md；.text.md 全文逐版精读；
150 题逐题对题面/原文/图表复算；8 张 cards 逐版看图 + P1 报头
zoom 裁图 + P6/P8 裁图（scratch qc/ 子目录，非 f 前缀名）；
机械门自跑；事实新查来源抽核 + 日期 date -d 全核。

## 问题（1 条 ambiguity，待协调员裁决；其余零问题）

1. **ambiguity：核心冻结中文断行 2 处（核心继承，非本版法语层引入）**
   - 位置/原文：P6 深读正文「还要看单位：超过225%、10%、75」行末
     断开，次行行首为「%、677%，都是百分比……」（SVG y=477.6
     行首 run 为「%」，cards 目检确认）；P7 读者园地
     「（TO-FILL-7，到期2027-01-0」行末断开，次行「4）。」。
   - 应为：75% 不拆行、% 不居行首；日期 2027-01-04 不拆行。
   - 证据（缺陷侧）：派单要求全书 kinsoku 扫描须 0（行首禁则
     标点）；按含 % 的禁则集扫描，P6 该处为全书唯一命中
     （中文标点禁则集扫描为 0，行末孤「（」0、纯标点行 0）。
   - 证据（接受侧）：两处与 core-zh-cn 逐字同位（核心 SVG 同
     坐标行首「%」、同日期拆行），核心 round6 独立校对 FINAL；
     同 target sibling zh-cn-de 含同类 % 行首且已 FINAL 并发布。
     本版 freeze diff 证明中文正文未新增、未改动，修此二处须动
     核心冻结段落的断行（in-map 断行修复或家族统一裁定），
     非法语讲解层问题。
   - 不替协调员裁决：若裁定家族接受（禁则集不含 %、日期拆行
     接受），本轮其余为零问题，可转 FINAL；若裁定须修，修后
     整期重渲并再做一整轮独立校对。

## 已核无问题项

- **Q58 fix**：新句「58. 31 — 31 éditions déjà tenues à ce jour ;
  2027 sera la 32e.」在 content34.py 源、.text.md、PDF
  pdftotext 三处一致各 1 处；旧句「tenues en 2026」三处零残留；
  P8 该注单行完整（SVG 单行 run、cards 目检），不溢出。
- **四 SHA 复算与派单/KIT 一致**：
  - text 2026-w53-zh-cn-fr.text.md：283923e26a0eace6dd2213cd538adc3e7b9c4e88f2efb694fc5c94a11178d4aa（53,073 B）
  - print Lucerna-VOL10-zh-cn-fr.pdf：43bc539063bb11e44632077544d2d36b4be0f66f0f62dbf23c7aa17ace2d890b（894,267 B）
  - web Lucerna-VOL10-zh-cn-fr-web.pdf：14863dc471e9174478333c125ba45b621daa8176ce32c9cdf336d592aa64ab20（731,844 B）
  - ABSTRACT.txt：54de5c8e454cc62671f95c819475f2de353f14430a28ec1afd2b06c43315fa37（578 B，未变）
- **机械门自跑**：occlusion_audit selftest 通过，0 flags，
  NEW vs core 0；boxtitle_check 62 titles / 673 body lines，
  0 DEFECT / 0 OBSERVE / 0 marginal；p8 compare CLEAN，
  note-set 150/150，missing=[] extra_count=0 uncertain=[]
  keydiff=[]；freeze diff --strict-cjk 新增 CJK 89 字，逐页构成
  恰为家具配对串（P1 12、其余各 11），无其他新增目标语正文
  （rc=1 为既裁定）；pdftotext print/web 逐字节一致，各
  52,431 B；pdfinfo print/web 均 8 页 1462.5×2025pt。
- **字体/CJK**：pdffonts print = NotoSerifCJKsc / NotoSansCJKsc +
  Newsreader + UnifrakturMaguntia，web = LucernaNotoSerifCJKSC /
  LucernaNotoSansCJKSC + LucernaNewsreader +
  LucernaUnifrakturMaguntia；无 TC/JP/KR 面，全部
  embedded/subset/unicode；简体字形目检无错面；CJK↔Latin 交界
  SVG 行内粘连扫描 0；拼音 shàitú 晒图声调全（源/text/PDF），
  shàitu 零残留。
- **讲解层**：全法语原生，残留英文家具 0（Photo/CC0 署名照核心
  惯例；句中法语介词 sans 3 处非字体 token）；gloss 词
  （跨年夜/售罄/拼假/零点/候补/返程/返岗/晚会/官宣/锁房/收官/
  登高/主会场/对阵/峰值/词元/盘点/爱你老己/晒图/口径/月环比/
  同比/百分点）均真实出现在正文；法语重音/性数/变位逐处核，
  未见错误；来源限定半句保留（Tongcheng sur un mois、Meituan
  sur un an、plus de +225 %、environ +10 %、vers le 17 déc.、
  au 17 déc. (CCTV)、dès le 24 déc.、43 000、1,25 million）。
  matching/cloze 题干保持冻结简体中文，未译成法语。
- **150 答案逐题复核**：编号 1–150 连续，页分布与级别徽章与
  KIT 一致；算术 430+487=917、337−325=12、337−316=21 个
  百分点、Q91 界 100、2+4+3=9、贺岁档 35 天、春节假 9 天、
  范文实测 126 字；配对题 25–28/43–46/61–64/79–82/97–100
  逐项对题面无误；目录页码 2–8 版齐，跨版引用（第3/4/5/6/8版）
  正确。
- **事实与日期**：date -d（Asia/Shanghai）复核 12-17 周四、
  12-21 周一、12-26 周六、12-28 周一、12-31 周四、
  2027-01-01 周五、01-02 周六、01-03 周日、01-04 周一、
  01-05 周二、02-06 周六，与版面全对。新查来源抽核：
  汉语盘点2026 12-21 揭晓国内字「智」/国内词「词元（token）」
  （商务印书馆 cp.com.cn 原文）；2027 元旦 1-01 至 1-03 放假
  3 天无调休、春节 2-05 至 13 共 9 天（国务院办公厅
  国办发明电〔2026〕10号，政府网转引）；其余数字与 trend/
  核心 KIT 口径逐项一致，未引入新事实。VOL.11 预告行整行
  一行（「下期是VOL.11：1月4日返岗……下周见！」），未在
  VOL.1 后断行。
- **8 版看图**：无溢出/重叠/压页脚；7 图图注与图面相符、
  Photo/CC0 署名齐；P6 条形图（337/325/316、全部出发轮廓条
  +延伸段+同程口径法语注）与正文一致。P1 报头 zoom 裁图：
  顶行三串（VOL. 10 第10号 / 每周读中文 LISEZ LE VRAI
  CHINOIS, CHAQUE SEMAINE / 2026年12月28日—2027年1月3日）
  无文字-文字碰撞、日期串完整；徽章行在线下、线不穿字。
- **.text.md 内部语义 grep 须 0 项全 0**：standalone serif/sans
  行、色值 hex、字体名、build-log/registry 碎片、saved, /
  exercises so far / TOTAL exercises / MODEL words、flow tags
  （含 P*-col*）、wrap 字面量重复行、SOP/proofread/lint/
  scratch、英文家具残留均为 0；cloze/dialogue 题干齐，金句
  来源 (p. 1/2/3/4/5/6/6/1) 8 条齐，TOC 页码齐。
- **ABSTRACT**：法语单行、无 ASCII 双引号，框架为「150
  exercices à partir des thèmes de cette semaine」，无「读新闻
  学」类表述，限定词（selon la plateforme et la base de
  calcul）保留；无千位数字需转换。excerpt 与 donor zh-cn-de
  已发布 frontmatter 逐字一致，exercises=150。
- **TO-FILL**：7 项与 KIT 清单逐字一致（TO-FILL-1 两处、其余
  各一处），未填实，到期日正确（01-04 / 12-31 / 01-01 /
  01-03 / 01-02 / 12-28 / 01-04）。

## 结论

NOT FINAL：仅 1 条 ambiguity（核心继承断行 2 处，证据见上），
待协调员裁决家族口径；Q58 fix 已确认关闭，其余整轮零问题。
