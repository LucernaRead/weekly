FINAL — 2026-w52-fr-zh-cn (VOL.9) 独立校对整轮零问题

独立校对（新派、怀疑视角，只读；未改源、未 insert/commit/push、未碰 weekly-direct）。
先读 SOP 全文、仓 AGENTS.md、brief-proofreader.md、本版 WEEKLY-KIT.md / proofread-round1.md /
SYNC-LOG.md、core-fr WEEKLY-KIT.md。

## 四 SHA 复算（与派单/KIT 一致）
- 核心 fr（冻结）：text 5a43705333a8aa4332a1b8a04b9629e6cc3ec08cf7e58ca8a044a896d7cb8760 48,082 B；
  print c12a1c4652985b057e76843af38f3aa6ec2a8919edcfe0244a137ac844ec4ad7 830,538 B；
  web d9731dd18103f7d9c96506e151340375e9d3aa520343e44bbadb411425b30099 393,579 B；
  ABSTRACT f2734450f7a031c0bb89d7d78ec2454c370c47b363d1e642c87f8606d18bda3a 338 B。
- 本版待校：text 1bdba0fce754ee31d9a52b27c122c2533d03a266935f414d983b7dd97aff0f02 47,139 B；
  print c9f3e76c26486b41fe3d04492a2200fdb8e43cc2122a238b0df793a9ae197425 997,991 B；
  web 68e42590097321a88557c0fcc3c4a281cd64ecdcd91216d1dc2f6a5b7c50062a 755,038 B（q85，预授权：
  q80 差 0.000524 超门、q85 差 0.000141，KIT 已记）；
  ABSTRACT 8bd126707c3ee323bd678a1c2f2b398798450a9f6e21508fb3472385f921b1b5 292 B。

## 中文层逐条对法语核心（重点）
- expl.py 309 键与 core-fr 逐对全读，键集相同；与核心逐字节相同者仅冻结项 11 个
  （note_wrap、stem_e1–e5、n_futur2–4、n_neg1–2，皆法语被教形式）。content12/34/56/7/8.py、
  bslib4.py、dump_reg.py、run.py 与核心逐字节相同——法语核心未动。
- 模态：prévu =「已排定，尚未实现」/「预定日程，可能变动 — 不要当成结果」，未写成既成事实；
  décidé =「已决定，结果已知」；il est prévu que + 直陈式（gp7、n_d5、Q103/Q134 注）正确；
  prévoient =「预计送七件礼物」保留预计模态。
- 截止/含界：dernier jour / jusqu'au / avant le 24 对应中文（圣诞节前最后的包裹、24日18时关门、
  25日各地都放假/26日只有阿尔萨斯-摩泽尔、划线价过去三十天最低、写作80至100个词）无边界移位。
- 时态标签：现在时/最近将来时/复合过去时/过去被动语态/条件式/未完成过去时/直陈式逐条对核心无误
  （Q104 注「条件式：étaient」与核心注同为 si 构造简称，gp8 与 Q120/Q131 注已明 si + 未完成过去时）。
- 同串一致：une dauphine = 亚军（g5、词汇表、配对注一致；première dauphine = 第一亚军，Q65 注）；
  une séance = 一场电影 / 定时的一场电影（g3、g5、词汇表、配对注一致）。
- 误译/弱化/范围：309 对逐条核，无误译、无范围扩大或弱化到改变事实者；注释词均真实出现在正文；
  讲解全简体中文（繁体判别字扫描 0 命中），残留法语仅核心层（正文/题面/图注/配对选项/双语栏名）。
- 数字格式：中文日期/时间/版号无空格（12月25日、21时50分、第6版）；答案注中 62 %、1 884、581 €
  沿核心法语排字（与正文法语数字同式），记观察不记缺陷。
- ABSTRACT：简体中文单行（292 B，末尾换行）、无 ASCII 双引号、含刊名/学法语/150道以本周话题为素材的
  练习题/A2–B2/2026年12月21日至12月27日，话题（圣诞节在星期五、礼物更少却更贵、斯特拉斯堡圣诞集市、
  12月27日橄榄球、法国小姐2027、2027年总统大选民调）皆本期真实内容。
- 日期星期 TZ='Europe/Paris' date -d 复核：12-12 周六、12-21 周一、12-23 周三、12-24 周四、
  12-25 周五、12-26 周六、12-27 周日、12-31 周四、2027-01-01 周五、01-04 周一、01-06 周三、
  04-18 周日、05-02 周日，与中文层全合。

## 题量/答案/TO-FILL
- scratch 副本重跑 run.py：TOTAL 150（10/15/18/18/17/18/12/42；A2 51/B1 76/B2 23），零
  FLOW OVERFLOW / HEAD TOO WIDE / BOX 警告；重跑 8 SVG 与交付 SVG 逐字节相同（cards/PDF 不过期）。
- 登记表与核心差分：仅 note 145 处（中文简析）+ #150 key（开放题标签译文）；150 题号连续 1–150，
  其余答案键/题面/级别/页码全同，逐题键对题面/原文复核无误。
- p8.py compare 自跑：CLEAN，noted 121/150 两边同，missing=[] extra=0，keydiff=[150]。
- TO-FILL 10 原样：text.md 10、SVG 10、pdftotext 10，与核心 KIT 8 项/10 标记清单一致，未填未丢。

## 机械门自跑
- occlusion_audit：selftest 6 类全发火，本版 0 flags。
- boxtitle_check：42 titles、398 body lines、0 DEFECT（框题齐）；spill_sweep：33 boxes、0 SPILL/118 OBSERVE。
- freeze.py diff core→本版：added CJK 2,483（简体讲解层），与 KIT 一致。
- pdftotext print = web 逐字节相同（47,231 B，sha256 f8afbb37…）；两 PDF 均 8 页、1462.5×2025 pt。
- pdffonts：Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC 子集（print/web 皆 SC 面，
  0 TC/JP/KR）；svglib _D5_READER=cjk、-kern 测量 + 中文 kinsoku 在位。
- CJK↔Latin 交界：8 卡目检 + SVG 同行相邻 run 负间隙扫描 0 候选，无吃字/负间隙、无豆腐块。
- P8 答案最小字号实测 11.25 pt，末行 bbox 底 1971.7 pt / 2025 pt，不压页脚。

## 8 卡目检
p1–p8 全尺寸逐版看：无溢出、重叠、压页脚；P1 徽章配对可见、每版页脚配对；图片与出处同核心
（Colmar/Serre Chevalier/Les Menuires 公版、Strasbourg CC0，图注与图相符）；框题齐全。

## 观察项（非缺陷，不拦 FINAL）
- P8 副行中文在法语前（综合评估 ÉVALUATION，答案在本版下方），与其余栏法语在前不同；可读、无歧义。
- 答案注数字沿法语排字（62 %、1 884、581 €），见上。

Verdict: FINAL — 一整轮全量校对零问题。
