# FINAL — VOL.10 2026-w53-zh-cn-nl 独立校对 round2（整轮零问题）

日期：2026-12-21。校对员：新派独立校对（怀疑视角），只校本版，
未改任何版文件、未发布、未 git、未 insert、未改 index.json。
本报告为版目录唯一写入文件；机械门输出与抽取文本在 scratch
`hidden_files/w53/scratch-proof-zh-cn-nl/`（含 qc/）。

范围：SOP 全文、brief-proofreader.md、本版 WEEKLY-KIT.md /
ABSTRACT.txt / proofread-round1.md / SYNC-LOG.md、核心 core-zh-cn
WEEKLY-KIT.md；8 页全部可见文本逐页精读（SVG 文本抽取 + .text.md
+ 8 卡逐张目检）；150 题键与荷兰语简析逐题对核心；家具、冻结、
TO-FILL、字体面、机械门全部自跑复算。

## 四 SHA 复算（与派单/KIT 一致）

本版：
- text 51,955 B `06e53e6b5fed96ee5390288348669141296b62523f710e71e96ba1064e1c8ed6`
- print 890,690 B `83f689558d5d4c62ef2a3ef7231839788dfdac14a06b341c60756dc7a69534d0`
- web 728,278 B `affdd2f8b2333894c1fd51bd4189bca04d48c189c80f84c2966b0d1af79fc700`
- ABSTRACT 503 B `4078106df761101c7dc34a552466dd97c81a6f8acfd4930606effa31442f333b`
  （荷兰语单行、无 ASCII 双引号，含刊名/目标语/A2–B2/150 题与本期主题）

核心（与核心 KIT 全值一致）：
- text 51,379 B `0b288a82fb8e58d01c96ad41a6b283e302bf7d6b2d9d32b80a9e538d3d78b4ed`
- print 895,331 B `c3257558e07cdbd68127cc859581e395cae796772f13e0b908834ae2fc29c182`
- web 732,926 B `6d7becb6738d1622fc1263544f08bc76a18838b629d7a5e0619665e5e489ddbc`
- ABSTRACT 418 B `c29cd4dc98a6aabfed5c557c488ff048af2f9e2e804b50a8ed1695f9782b2830`

## 荷兰语讲解层（逐页精读，无问题）

- P1–P8 讲解全荷兰语：刊头/徽章、栏头副题（Leven / Cultuur /
  Sport / Jongeren / Verdieping / Taal in focus / Toets en
  antwoorden）、Uitleg 词注、题干说明、En jij? 段、P7 教学段/
  易错诊所/句式框/金句注/读者园地披露、图注 Foto: 署名、P6 图表注、
  P8 150 条简析。英文残留 grep（Fill in / Match the / New Year /
  Photo: / Notes / English / Read & / choose / answer / Dec / Jan）
  在 .text.md 零命中；Token / Dune 3 / CBA / Bilibili / CCTV 等
  专名与核心一致，非残留讲解。
- de/het 与性数：het Chinees / de feestdag / de terugreis /
  de rekenbasis / het gala / de kamer / het kaartje / de berg /
  het jaar / de vorm 等均正确；动词位置原生（bijzin 尾置，如
  「wie koos het, en hoe」「dat …」类结构、「er is geen
  eenduidig antwoord」桥句在 P8 F）；介词（aan een feestdag
  plakken / op oudejaarsavond / om middernacht / vanaf 17 dec /
  tot en met 2026 / vóór middernacht）正确。P2 词语卡
  「verlof aan feestdag plakken / wachtlijst kaartjes」为卡面
  电报式 gloss，与同卡其余三格体例一致，正文与词注处均为完整式
  「verlofdagen aan een feestdag plakken」，不作缺陷。
- 荷式格式：日期短式 31 dec / 1-3 jan / 28 dec–3 jan；讲解层时间
  19.30 uur / 21.00 uur / 08.00 uur（正文与键中 19:30 为冻结
  核心层，未动）；千分位点 43.000；小数逗号 1,25 miljoen；
  口径限定词逐项保留（ruim / ongeveer / vanaf / tot en met /
  maand-op-maand / jaar-op-jaar / procentpunten /
  boekingsdrukte ≠ reizigersstroom），平台名 Tongcheng /
  Meituan / CCTV 与核心口径一致，未把预订热度写成客流。
- gloss 词均在正文出现（逐词计数：跨年夜/售罄/拼假/零点/候补/
  返程/晚会/官宣/收官/登高/主会场/对阵/峰值/词元/盘点/晒图/
  口径/百分点等，计数均 ≥2，含词注本身以外正文出处）。

## 家具逐字（tables.py furniture nl --target zh-cn --week 2026-w53）

自跑工具输出与源文件逐字一致：badge「TEKSTEN IN HET CHINEES
(VEREENVOUDIGD)　UITLEG IN HET NEDERLANDS — DE EDITIE VOOR
NEDERLANDSTALIGE LEZERS」（content12.py，12px，P1 卡目检全串可见、
右端避开报头蛾图、无遮挡）；footer「Lucerna　CHINEES WEEKBLAD
VOL.10　TEKSTEN IN HET CHINEES (VEREENVOUDIGD)　UITLEG IN HET
NEDERLANDS」（bslib4.py，8 页）；page「Pagina {n} van 8」1–8 各
恰 1 处；gloss 前缀「Uitleg — 」6 处（P1–P6）。P8 分隔
「— Pagina N —」与 KIT 一致。VOL.10 与台账一致。

## 简体冻结与字体面

- freeze diff --strict-cjk 自跑：rc=1 仅因新增 CJK 7 字，逐页
  裁定 P1 +0、P2–P8 各 +1，全部为 U+3000 全角空格（家具 footer
  分隔符比核心多一个），无汉字新增；汉字净减少为 badge/footer/
  page 家具串按 tables 换荷兰语。简体正文、题面、选项、范文、
  图表标签冻结未动。
- P5 注音修正为协调员裁定 in-map 修正，不算冻结破坏：旧串
  「shàitu」全版 0 处、新串「shàitú」恰 1 处（.text.md 复算；
  核心仍为旧串 1 处，核心源未动）。
- pdffonts：print 为 NotoSerifCJKsc / NotoSansCJKsc + Newsreader
  + UnifrakturMaguntia，web 为 LucernaNotoSerifCJKSC /
  LucernaNotoSansCJKSC + LucernaNewsreader +
  LucernaUnifrakturMaguntia；SC 面仅核心层，无 TC/JP/KR 面，
  全部 embedded/subset/unicode。8 卡目检简体字形（这/国/时/车/
  门/简体中文版等）为 SC 面，无错字形、无豆腐块；CJK↔Latin
  接缝（Uitleg 词注、栏头、P7 教学段、P8 简析）无粘连/吃空格。
  简繁独立，未见繁體转换痕迹。

## 题、键、TO-FILL、算术与日期

- p8 compare 自跑：CLEAN，core 150 / edition 150，
  missing=[] extra_count=0 uncertain=[] keydiff=[]；编号 1–150
  连续无缺重，页分布与级别徽章与 KIT 一致（style_check badges
  135、mismatches none，P8 min font 9.98pt ≥9.75pt）。
- TO-FILL 等值同序未预写：TO-FILL-1 两处（P1/P6）、TO-FILL-2..7
  各一处，与核心计数逐项相同，到期日与 KIT 清单一致；正文未
  预写任何结果（无编造比分/票房/来信，P7 编辑示例 + 荷兰语
  披露句齐全）。
- 算术复核：430+487=917、337−325=12、337−316=21 个百分点、
  Q91 不等式界 100（325 − ruim 225）、2+4+3=9、贺岁档 35 天、
  春节假 9 天、范文 126 字，均与版面一致。
- 日期星期 date -d（Asia/Shanghai）复核：2026-12-01 周二、
  12-16 周三、12-17 周四、12-21 周一、12-24 周四、12-26 周六、
  12-27 周日、12-28 周一、12-31 周四、2027-01-01 周五、
  01-02 周六、01-03 周日、01-04 周一、01-05 周二、02-06 周六，
  与版面（含 P4 赛程 1月2日 4 场、P1 日历）一致。

## 机械门自跑（全部绿）

- occlusion_audit（selftest 通过）：0 flags。
- boxtitle_check：62 titles、669 body lines，0 DEFECT /
  0 OBSERVE / 0 marginal。
- spill_sweep：39 boxes，0 SPILL（140 OBSERVE 为邻框文本，
  逐类为栏头/下一节标题，非溢出）。
- style_check rc=0（P1 min 9.00pt 为 badge 家具行，P8 min
  9.98pt，badge mismatches none）。
- pdf_edge_scan：8 页 0 TOUCH / 0 NEAR。
- pdftotext：print = web 逐字节一致，各 51,310 B（>0）；
  pdfinfo print/web 均 8 页、1462.5×2025pt。

## 8 卡目检与对外面

逐张看图：无溢出、重叠、压页脚；7 图图注与图面相符、CC0 署名
齐全（fireworks/shanghai/popcorn/mountain/phone/brush/writing）；
P6 条形图「全部出发」轮廓条 + 延伸段 + 荷兰语注正确标注
ruim 225% 与 boekingsdrukte ≠ reizigersstroom；P7 金句中文
逐字保留 + 荷兰语注 + blz. 页码。读者面无内部结构语义
（SOP/proofread/occlusion/zh-cn/W53/cover/insert/lint 在
.text.md 零命中；TO-FILL 与 VOL 为既定读者面标记，照核心惯例）。
红线：无中国国内政治、无国际政治，讲解层未引入新事实。

## 结论

整轮全量校对零问题：FINAL。无 ambiguity，无保留未改项。
