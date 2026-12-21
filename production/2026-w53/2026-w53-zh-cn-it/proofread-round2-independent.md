NOT FINAL

# VOL.10 zh-cn-it 独立校对 round2（2026-w53-zh-cn-it）

日期：2026-12-21。独立校对员（新派、怀疑视角），只校对、不改源、
不做 git、不发布。范围：SOP 全文、校对 brief、本版 WEEKLY-KIT +
proofread-round1、核心 core-zh-cn WEEKLY-KIT；text.md 逐行精读、
150 题逐题对题面/原文/图表复核、8 张 cards 逐版看图、机械门自跑
（scratch：hidden_files/w53/scratch-proof-zh-cn-it-ind/，run.py 只在
scratch 副本跑）。

## 问题清单（1 项）

1. **P5 词注拼音缺声调**：Nota 词注印「shàitu 晒图 — condividere
   una foto online」（text.md 第 2117–2118 行、content56.py:23、
   P5 卡面可见）。「图」为第二声，应为 **shàitú**。本版其余词注
   拼音逐音节带调（kuàniányè、hòubǔ、dàoshǔ、chāojí zhōumò 等），
   此处 tu 无调与全报体例不符、且读音标注错误。注：核心
   core-zh-cn 同处亦为 shàitu（继承自核心，核心 round6 未检出）；
   本版修复时请协调员裁定是否同步核心与同家族版。修复后须整期
   重渲染并从头再做一轮全量校对。

除此之外整轮无其他问题（见下）。

## 四 SHA（开工与收尾各复算一次，两次一致、与派单/KIT 一致）

- text 2026-w53-zh-cn-it.text.md：52,387 B
  9083a35a28617d5e2542fd97755f81a89491c8b97d7f343ad3f948233f3f503c
- print Lucerna-VOL10-zh-cn-it.pdf：888,769 B
  770c860b8003beb812882e476ff59e0d5fb497cdf64084910aab42b281fa12ad
- web Lucerna-VOL10-zh-cn-it-web.pdf：726,369 B
  37cdeb20de2e60b9abaa2c00d59da59f9315f57658b86d12236f23a5cbda8c0f
- ABSTRACT.txt：488 B
  40d3303cb348bdecdf97a69ebe4e80a933b8a08a49989f885bc40cb5877b5777

## 机械门（自跑，输出存 scratch）

- freeze diff --strict-cjk：rc=1，新增 CJK 共 107 字，逐串裁定全为
  家具配对串「　简体中文正文　意大利语讲解」（P2–P8 各 13 字、
  P1 页脚 13 + 徽章同串净 3 = 16）与同文重分段（P1 拼假/开售/日、
  P3 官/宣、P7 教学段重排、P8 范文前缀移行）；removed 另含页脚
  页码与徽章「英语讲解」。无新增目标语正文。
- p8 compare：CLEAN，core/edition 各 150 noted，missing=[]、
  extra=0、uncertain=[]、keydiff=[]（note-set equality，key 与核心
  全一致）。
- occlusion_audit（selftest 通过）：0 flags。P3 词注实测 4 行，
  无 LINEX（round1 修复成立）。
- boxtitle_check：62 titles、670 body lines，0 DEFECT / 0 OBSERVE /
  0 marginal（KIT 记 671 行，本轮实测 670，结论不变）。
- spill_sweep：39 boxes，0 SPILL（138 OBSERVE 为邻框文本）。
- style_check：rc=0，8 页，P8 min font 9.98pt，badge mismatches
  none，paper #fbfaf6 在场。
- pdf_edge_scan：8 页 0 TOUCH / 0 NEAR。
- run.py（scratch 副本）：TOTAL 150（A2 59 / B1 65 / B2 26；
  P1 10 / P2–P6 各 18 / P7 12 / P8 38），零 HEAD TOO WIDE /
  FLOW OVERFLOW；重跑 8 SVG 与出厂 SVG 逐字节相同。栏头
  「Inserisci la parola」P2–P6 各 1 处、「Leggi, rispondi」P8
  1 处，旧串「Completa con la parola / Leggi e rispondi」零残留。
- pdftotext：print = web 逐字节一致，各 51,736 B（>0，文字层合格）；
  pdfinfo 两版均 8 页、1462.5×2025pt。
- pdffonts：print 为 NotoSerifCJKsc / NotoSansCJKsc + Newsreader +
  UnifrakturMaguntia；web 为 LucernaNotoSerifCJKSC /
  LucernaNotoSansCJKSC + LucernaNewsreader +
  LucernaUnifrakturMaguntia；无 TC/JP/KR 面，全部
  embedded/subset/unicode。assets 与核心 diff -rq 一致，
  svglib.py 与核心逐字节相同。

## 内容全量（除上列 1 项外无问题）

- text.md 逐行精读：简体正文与核心冻结一致（freeze 证）；讲解层
  全意大利语，英文残留扫零命中（Photo:/CC0 署名照核心惯例）；
  汉字仅正文与冻结引用，讲解层无汉字残留；平台名/口径/限定词
  （Tongcheng/Meituan、CCTV、oltre/circa/entro il/sul mese/
  sull'anno/punti percentuali）逐项保留，未把预订热度写成客流。
- 150 题逐题复核：编号 1–150 连续（答案区逐号核），题面/选项/
  图表与 key 全对（p8 keydiff=[]）；算术 430+487=917、
  337−325=12、337−316=21 个百分点、Q91 界 100（325−超过225
  高不到 100）、2+4+3=9、贺岁档 35 天、春节假 9 天、4.3 万 =
  43.000、125 万平方米 = 1,25 milioni、范文 126 字均复算无误。
- 日期星期 date -d（Asia/Shanghai）：12-17 周四、12-21 周一、
  12-26 周六、12-28 周一、12-29 周二、12-30 周三、12-31 周四、
  2027-01-01 周五、01-02 周六、01-03 周日、01-04 周一、
  01-05 周二、01-07 周四、02-05 周五、02-06 周六、02-13 周六，
  与版面全部一致。
- TO-FILL 序列与核心逐字同序等值（1,2,3,4,5,6,1,7；TO-FILL-1
  两处、其余各一处），到期日齐全，未预写任何结果；读者园地
  编辑示例披露 + 顺延 VOL.11 保留。
- P7 金句 8 条与本期文章逐字一致、页码标注（pag. 1/2/3/4/5/6/6/1）
  正确，意大利语注译无新事实。
- ABSTRACT.txt：意大利语单行、无 ASCII 双引号，含刊名/目标语/
  A2–B2/150 题与本期真实主题，事实只取本期内容。
- 词注 24 词均真实出现在正文/练习语境（晒图见 Q82 配对），
  意大利语释义与正文义项相符（拼音问题见问题 1）。
- 对外无内部结构语义（SOP/proofread/scratch/freeze/lint/zh-cn/
  W53 等扫查零命中；VOL.10/版号/TO-FILL 照惯例）。
- 8 张 cards 逐版看图：无溢出/重叠/压页脚；CJK↔Latin 接缝
  （Nota 词注、栏头、P7 教学段、P8 简析）无粘连/豆腐块、SC
  字形无误；7 图（烟花/上海陆家嘴夜景/爆米花/登山/手机/毛笔/
  写字）图注与图面相符、Photo 署名 + CC0 出处齐全；P4 赛程
  （含 1 月 2 日 4 场）、P6 图表（全部出发轮廓条 + 延伸段、
  超过 225% 注明）核对无误。
- 红线：中国为目标国，正文与意大利语讲解层均未引入中国国内
  政治或国际政治；简繁独立，未参考/转换繁體版。

## 结论

NOT FINAL：1 项（P5 词注 shàitu 应为 shàitú，继承自核心）。
修复并整期重渲染后，须从头再做一轮全量独立校对，零问题才 FINAL。
