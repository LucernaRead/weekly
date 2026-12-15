# FINAL — W52 fr-nl 独立校对 round 2（VOL.9，目标 fr、读者 nl）

独立校对员（新派、怀疑视角），2026-12-14。只读校对，未改任何版面文件；本报告为唯一写入文件。
先读 SOP 全文（/home/hatch/workspace/weekly-direct/SOP.md）与 brief
（/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/brief-proofreader.md）。
结论：整轮全量零问题，FINAL。

## 四 SHA 复算（与派单逐一相符）

核心 core-fr（FINAL）：
- text 5a43705333a8aa4332a1b8a04b9629e6cc3ec08cf7e58ca8a044a896d7cb8760，48,082 B ✓
- print c12a1c4652985b057e76843af38f3aa6ec2a8919edcfe0244a137ac844ec4ad7，830,538 B ✓
- web d9731dd18103f7d9c96506e151340375e9d3aa520343e44bbadb411425b30099，393,579 B ✓
- ABSTRACT f2734450f7a031c0bb89d7d78ec2454c370c47b363d1e642c87f8606d18bda3a，338 B ✓

本版 2026-w52-fr-nl：
- text 4b532f864fe9e352c06c6cdc37831de4e6f6825cb13791dc6cb664bd154c9b58，47,822 B ✓
- print 46a551e5ba9c3e2fc31f1ad19da08af2a1fbf5000e678601257a1227491b37b8，833,633 B ✓
- web 6e2abdc591a1a2f008dc5480e38b2d7560e039cf98e6dec06ab169d269b7f695，411,319 B ✓
- ABSTRACT c28b6a816bb4c3f903f4fe3dd542ab5040368b821acf051104ae8b644cf726e3，414 B ✓

## 全量文本校对（P1–P8 逐行）

- 本版 text.md 全文 2,011 行逐行读完（P1 头条/quiz、P2 生活、P3 文化、P4 体育、
  P5 青年、P6 政治与数字、P7 语言、P8 评估+答案）；荷语讲解层与核心法语讲解层
  expl.py 全量 diff 逐条对读（309 键），无残留他语讲解（法语仅作被注词/例句原形、
  栏目法语题名与荷语并置，符合本版家具惯例）。
- 冻结法语逐字节：content12/34/56/7/8.py、bslib4.py、dump_reg.py、run.py 与 core-fr
  cmp 逐字节相同；svglib.py 仅 _D5_READER cjk→latin、render.py 仅 print PDF 文件名不同；
  expl.py 中 stem_e1–e5 法语改写题干与核心逐字节相同。freeze.py diff（core→本版）：
  新增 CJK 14 字全为 U+3000 全角家具分隔符、无 CJK 字形；新增 Latin 串 499（荷语层）。
- 讲解层忠实度专项（同类缺陷盯防）：
  - 无误译目标语例子、无与纠错矛盾：Q91 注「Even belangrijk (aussi importante)」与键
    aussi importante 性数一致；Q103/Q134「indicatif na il est prévu que」与键 commenceront
    一致；诊所 Q105 élu→élue、Q106 commencent、Q107 pourraient、Q108 Noël 25 déc. 均与键一致；
    gp1–gp8 法语例词（tombe/prévoient/commence/ferme/a été élue/se jouent/commenceront/étaient）
    原形保留、荷语语法说明无误。
  - 截止语义：荷语层无 vóór/voor+截止日期的严格在前表述；P2 日期框
    「Dinsdag 22 december — de laatste pakketten, uiterlijk op deze dag」uiterlijk op 含当天，
    与正文「le mardi 22 pour l'express」最后宣布日一致。
  - 首次 vs 顺序：「eerste dauphine」（May Haoues，第一伴娘/第二名）、「Eerste ronde」
    （18 apr. 2027 第一轮）、Q46 premier match=Pau–Clermont 14 h（当日首场）均无混淆。
  - 同串映射：配对题定义荷译字母不变（m_* a–e 与核心同字母；Q22 a、Q49–52 a–d、
    Q73–76 a–d、Q85–88 a–d、Q140–144 a–e 键与定义对应无误）；事实框数字无误译
    （581/340/132 €、62 %、7 cadeaux、18 u、21 u 50、1 884 ingeschrevenen）。
  - CJK↔Latin 接合：本版读者层 Latin（Newsreader），无 CJK 字形混排；U+3000 分隔符
    渲染正常，卡面无墨水重叠/负间隙（occlusion TEXTX 零标记，见下）。

## 150 题与答案键逐题复核

编号 1–150 连续无缺重（P1:1–10、P2:11–25、P3:26–43、P4:44–61、P5:62–78、
P6:79–96、P7:97–108、P8:109–150），级别徽章逐题在位。逐题对题面/原文/图表复核全对，含：
预算 581/340/132、7 vs 9 cadeaux、62 %、Strasbourg 24 déc. 18 h、8 marchés、
rugby 27 déc. 7 matches（Pau–Clermont 14 h、derby 18 h 05、Toulouse–Toulon 21 h 05）、
Miss France samedi 12 déc. Shana Mendes 19 ans 31 candidates、Ifop 1 884、
premier tour 18 avril 2027、比较级（moins vite/plus grand/moins longue/plus long/
moins simple/aussi importante）、futur proche、否定 ne...jamais/pas、si+imparfait→conditionnel、
passé composé、reformulation 五题（déjà/plus vite/depuis/futur proche/pas encore）、
对话 145–149（quel jour/samedi 12 décembre/une couronne/devant la/réveillon）、
150 写作开放题（荷语键+注）。日期星期用 date -d（Europe/Paris）核：21 Mon–27 Sun Dec 2026、
12 Dec Sat、1 Jan 2027 Fri、4 Jan Mon、6 Jan Wed、18 Apr 2027 Sun、2 May Sun，全符。

## TO-FILL 10 处原样

text.md、SVG、pdftotext 三处各 10 处，与核心同位置同标记：
P2 La Poste [TO-FILL 2026-12-20]；P3 cinéma [TO-FILL 2026-12-28]；
P4 Coupe [TO-FILL 2026-12-20]、PSG [TO-FILL 2026-12-16]、handball [TO-FILL 2026-12-20]、
neige [TO-FILL 2026-12-21]、Top 14 [TO-FILL 2026-12-27]；P6 budget [TO-FILL 2026-12-17]、
chart-note rugby [TO-FILL 2026-12-27]；P8 Q111 [TO-FILL 2026-12-27]。无增删改。

## 机械门（自己重跑，tools/venv）

- freeze.py diff：rc=0，新增 CJK 14（全 U+3000），新增 Latin 499。
- p8.py compare：CLEAN，noted 121/150 两版相等，missing=[]、extra=0、uncertain=[]、
  keydiff=[150]（荷语写作键标签，预期）。
- occlusion_audit.py：自检 6 类全触发，0 flags。
- boxtitle_check.py：38 titles、280 body lines、0 DEFECT、0 OBSERVE、0 marginal。
- pdfinfo：print/web 均 8 页，1462.5×2025 pts；pdftotext print vs web 逐字节相同
  （48,385 B 各），文字层非空。
- 8 张卡面逐版目检：无溢出/重叠/压页脚/豆腐块；P1 配对徽章与每页页脚配对
  （TEKSTEN IN HET FRANS　UITLEG IN HET NEDERLANDS、Pagina n van 8）可见；
  图片与出处相符（P1 Colmar Tangopaso 公版、P2 Serre Chevalier 公版、
  P3 Strasbourg Orfèvres Valentin R. CC0、P4 Les Menuires Markfox2 公版）。

## ABSTRACT

荷语单行（414 B，1 个换行符结尾）、无 ASCII 双引号；真实主题（Kerstmis vrijdag
25 december、gemiddeld budget 581 euro、Strasbourg sluit 24 december 18 uur、
zeven rugbywedstrijden zondag 27 december、Miss France 2027 Shana Mendes）、
目标语名 Frans、学习短语「Frans te leren door te lezen」、150 oefeningen、A2–B2、
21–27 december 2026 齐全，事实与本期一致。

## Verdict

FINAL — 整轮全量校对零问题。
