FINAL

# VOL.10 zh-cn-it 独立复校 round4（2026-w53-zh-cn-it）

日期：2026-12-21。独立复校员（新派、怀疑视角），只校对、不改源、
不做 git、不发布。范围：SOP 全文、校对 brief、本版 WEEKLY-KIT、
round2 报告与 FIX-round3、trend-zh-cn、w52-promises（zh-cn 4 项）；
text.md 逐行精读（3951 行）、150 题逐题对题面/原文/图表复核、
8 张 cards 逐版看图、机械门自跑（scratch：
hidden_files/w53/scratch-proof-zh-cn-it-r4/，QC 抽帧目录 qc/）。
整轮零问题。

## 修复核实（round2 唯一 1 项）

- P5 词注「shàitú 晒图 — condividere una foto online」在位：
  content56.py:23、svg/p5-qingnian.svg、text.md 第 2117–2118 行、
  P5 卡面目检调号可见。
- 旧串 shàitu：构建源 .py、svg/、text.md、pdftotext 提取文本
  全版 0 处。
- 其余词注拼音逐音节带调复扫（6 处 Nota 共 24 词 + 词语卡/P7
  拼音）：kuàniányè、shòuqìng、pīnjià、língdiǎn、hòubǔ、
  fǎnchéng、fǎngǎng、wǎnhuì、guānxuān、suǒfáng、shōuguān、
  dēnggāo、zhǔhuìchǎng、duìzhèn、fēngzhí、cíyuán、pándiǎn、
  ài nǐ lǎo jǐ、shàitú、kǒujìng、yuè huánbǐ、tóngbǐ、
  bǎifēndiǎn、dàoshǔ、chēpiào、chāojí zhōumò——逐音节声调
  全部正确，无缺调/错调。

## 四 SHA（开工与收尾各复算一次，两次一致、与派单/KIT 一致）

- text 2026-w53-zh-cn-it.text.md：52,388 B
  8e8221bbd7845e6fe2f2f8ecde9494d9dae00fb6c6ea75829f9ac09673694d55
- print Lucerna-VOL10-zh-cn-it.pdf：888,815 B
  0da40dc9b48bf96ec197066b90136904566341a0cc9e8f374b733f38165f0a45
- web Lucerna-VOL10-zh-cn-it-web.pdf：726,423 B
  3433f1d6502c8824d0fd6f4600bedd5ce915549852edddda2b84230c1a535f24
- ABSTRACT.txt：488 B
  40d3303cb348bdecdf97a69ebe4e80a933b8a08a49989f885bc40cb5877b5777

## 机械门（自跑，输出存 scratch）

- freeze diff --strict-cjk：rc=1，新增 CJK 共 107 字，逐串裁定
  全为家具配对串「　简体中文正文　意大利语讲解」（P2–P8 各 13、
  P1 页脚 13 + 徽章同串净 3 = 16）与同文重分段（P1 拼假/开售/日、
  P3 官/宣、P7 教学段重排、P8 范文前缀移行）；removed 另含页脚
  页码与徽章「英语讲解」。无新增目标语正文。
- p8 compare（--total 150）：CLEAN，core/edition 各 150 noted，
  missing=[]、extra=0、uncertain=[]、keydiff=[]（note-set
  equality，key 与核心全一致）。
- occlusion_audit（selftest 通过）：0 flags。
- boxtitle_check：62 titles、670 body lines，0 DEFECT / 0 OBSERVE /
  0 marginal。spill_sweep：39 boxes，0 SPILL（138 OBSERVE 为
  邻框文本）。
- style_check：rc=0，8 页，P8 min font 9.98pt，badge mismatches
  none，paper #fbfaf6 在场。
- pdf_edge_scan：8 页 0 TOUCH / 0 NEAR。
- pdftotext：print = web 逐字节一致，各 51,737 B（>0，文字层
  合格）；pdfinfo 两版均 8 页、1462.5×2025pt。
- pdffonts：print 为 NotoSerifCJKsc / NotoSansCJKsc + Newsreader +
  UnifrakturMaguntia；web 为 LucernaNotoSerifCJKSC /
  LucernaNotoSansCJKSC + LucernaNewsreader +
  LucernaUnifrakturMaguntia；SC 面，无 TC/JP/KR，全部
  embedded/subset/unicode。assets 与核心 diff -rq 一致，
  svglib.py 与核心逐字节相同。
- run.py（scratch 副本）：TOTAL 150（A2 59 / B1 65 / B2 26；
  P1 10 / P2–P6 各 18 / P7 12 / P8 38），零 FLOW OVERFLOW /
  HEAD TOO WIDE。注：源内输出路径为绝对路径，该次运行按源路径
  重写了版目录 svg/ 8 张（确定性重建）；事后复跑 freeze/p8/
  occlusion 结果与重写前逐项相同，四 SHA 未变，内容无损。

## 内容全量（零问题）

- text.md 逐行精读：简体正文与核心冻结一致（freeze 证）；
  讲解层全意大利语，英文残留扫零命中（Photo:/CC0 署名照核心
  惯例）；汉字仅正文与冻结引用，讲解层无汉字残留；平台名/
  口径/限定词（Tongcheng/Meituan、CCTV、oltre/circa/entro il/
  sul mese/sull'anno/punti percentuali）逐项保留，未把预订
  热度写成客流；事实数字与 trend-zh-cn 口径一致（同程超过
  225%/337%/325%/316%、美团约+10%/75%/677%、去哪儿约13倍、
  央视截至12-17票房超10亿/年度超332亿/超70部、BGM 4.3万份、
  上海 917=430+487、冰雪大世界 125万㎡/约40万m³/328元、
  登高已办31届/2027年第32届、CBA 12-31 2场/1-01 6场/1-02
  4场，对阵与比分由 TO-FILL-4 官方复核兜底）。
- 150 题逐题复核：编号 1–150 连续（答案区逐号核，150 条齐），
  题面/选项/图表与 key 全对（p8 keydiff=[]）；算术 430+487=917、
  337−325=12、337−316=21 个百分点、Q91 界 100（325−超过225
  高不到 100）、2+4+3=9、贺岁档 11-27 至 12-31 共 35 天、
  春节假 2-05 至 2-13 共 9 天、4.3 万 = 43.000、125 万平方米 =
  1,25 milioni、范文 126 字（120–180 内）均复算无误。
- 日期星期 date -d（Asia/Shanghai）：12-01 周二、12-16 周三、
  12-17 周四、12-21 周一、12-24 周四、12-26 周六、12-27 周日、
  12-28 周一、12-29 周二、12-30 周三、12-31 周四、2027-01-01
  周五、01-02 周六、01-03 周日、01-04 周一、01-05 周二、
  01-07 周四、02-05 周五、02-06 周六、02-13 周六，与版面
  全部一致。
- TO-FILL 序列与核心逐字同序等值（1,2,3,4,5,6,1,7；TO-FILL-1
  两处、其余各一处），到期日齐全，未预写任何结果；读者园地
  编辑示例披露 + 顺延 VOL.11 保留。
- W52 承诺（zh-cn 4 项）逐条兑现：跨年夜《沙丘3》P1/P3 覆盖、
  元旦放假 3 天全报覆盖、1月5日冰雪节开幕 P4/P7 预告（VOL.11
  周日期，只预告）、来信/最佳作文示例+披露顺延 VOL.11。
- P7 金句 8 条与本期文章逐字一致（每条在正文与金句区各至少
  出现一次）、页码标注（pag. 1/2/3/4/5/6/6/1）正确，
  意大利语注译无新事实。
- ABSTRACT.txt：意大利语单行、无 ASCII 双引号，含刊名/目标语/
  A2–B2/150 题与本期真实主题，事实只取本期内容。
- 词注 24 词均真实出现在正文/练习语境（晒图见 Q82 配对），
  意大利语释义与正文义项相符。
- 对外无内部结构语义（SOP/proofread/scratch/freeze/lint/zh-cn/
  W53 等扫查零命中；VOL.10/版号/TO-FILL 照惯例）。
- 8 张 cards 逐版看图：无溢出/重叠/压页脚；CJK↔Latin 接缝
  （Nota 词注、栏头、P7 教学段、P8 简析）无粘连/豆腐块、SC
  字形无误；P5 词注卡面「shàitú 晒图」调号清晰；7 图（烟花/
  上海陆家嘴夜景/爆米花/登山/手机/毛笔/写字）图注与图面相符、
  Photo 署名 + CC0 出处齐全；P4 赛程（含 1 月 2 日 4 场）、
  P6 图表（全部出发轮廓条 + 延伸段、超过 225% 注明、意大利语
  图注）核对无误。
- 红线：中国为目标国，正文与意大利语讲解层均未引入中国国内
  政治或国际政治；简繁独立，未参考/转换繁體版。

## 结论

FINAL：整轮全量独立复校零问题。round2 的 1 项（shàitu→shàitú）
已修复并核实，其余词注拼音逐音节复扫无误；四 SHA 开工与收尾
一致，全部硬门通过。
