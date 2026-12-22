# FINAL — W53 zh-tw-ru VOL.10 独立校对 round 2

整轮全量校对零问题（SOP §8）。构建方自校未采信；以下均为本轮
在渲染成品（8 卡 + print/web PDF + SVG）上自跑/目检结果。

## 四 SHA 复算（与派单/KIT 一致）

- text `2026-w53-zh-tw-ru.text.md` 58,345 B
  `20bef069b556b9d035d49e7bcba59f65082a9831d96e461cb765ab4874012fb3`
- print `Lucerna-VOL10.pdf` 1,369,901 B
  `4c162e612e2e41f0a8d708809c4730399702f36c22028642af4d16fd7d0aea94`
- web `Lucerna-VOL10-web.pdf` 1,131,467 B
  `655225946146160b0af2d58040fc326c63f88c56afba950bee5b70072b8efe22`
- ABSTRACT `ABSTRACT.txt` 1,068 B
  `4d55efb03e481d6ccde50dfe869126069dad036a429e2231ba956f0282c4015d`

## 俄语讲解层（逐页精读）

- P1–P8 全部俄语（栏题/导读/Прим. 注/练习指令/图注/А вы?/
  P7 诊所与金句/P8 150 条 note）逐页精读：格/体/介词无误，
  вы-称呼一致；俄式日期（31 декабря、с 1 по 3 января）、
  24 小时冒号时间（20:27、6:28、19:00、1:30）、数字俄式
  分隔与小数逗号（30 900、2,61 млн、4,745 процента、1,3 км；
  答案键 1.3/30,900 为核心冻结键面，不改）。
- «по 5 января включительно» P3、P5 两处均在且正确。
- 无英文讲解残留：与核心 Latin 词频差分，新增仅 pinyin
  sanchang 一处（P7 词表注）；其余 Latin 均为核心专名
  （Taipei 101、GSAT、Mayday、WinterFest、Ultimate Song
  Chart、E-Da、TPBL、P. LEAGUE+、NT$、TO-FILL、VOL.）。
- 家具与 W52 zh-tw-ru 逐字核对：badge「繁體中文正文　俄語講解
  Текст на традиционном китайском, пояснения на русском」、
  页脚、Прим.｜、Жизнь/Культура/Спорт/Молодёжь/Глубокое
  чтение/Фокус на языке/Тест и ключи、Заполните/Сопоставьте/
  Письмо、Ключи по порядку страниц…、Заметки на русском
  ✓ = образец письма、— Страница N — 均同 W52（VOL.9→VOL.10，
  VOL.9 残留 0、VOL.11 仅下期预告与承诺两处）。

## 西里尔接缝

- 全册字符扫描：双空格 0；标点前空格仅 P7「xian ... zai ...」
  省略号一处（同核心）；西里尔↔汉字/数字/Latin 粘连 0。
- PDF span 几何扫（同基线相邻 span 间距）：大间距均为栏间/
  全角空格家具（18.8pt），Прим.｜后 0.0 为注前缀设计；
  重叠仅 TO-FILL+。 −1.2pt、A-Lin、 三处，同核心排法，
  无标点被吞。放大裁图目检 P1 badge、P3/P6 gloss（含 NT$、
  «базовая зарплата»）、P7 诊所引号、P8 全部 note（左右两半）：
  接缝干净，无粘连/多空格。

## CJK 分层与冻结

- pdffonts print+web：CJK 仅 Noto Serif/Sans CJK TC
  （tc/TC），无 SC/JP 面；俄语 Noto Sans，拉丁 Newsreader。
- checks.py PASS，SIMP_ONLY_HITS []，简体字零混入；
  PHRASE 8 条各 2 次，CHART p4/p6 与期望一致。
- freeze baseline 8/8 SVG 逐字节相同（核心未动）；
  freeze diff --strict-cjk：逐页 CJK 总数与核心相等
  （997/1325/1323/1012/1246/840/1041/957），新增 CJK
  恰 18 字 = 「俄語」×9（P1 badge 1 + 8 页页脚），
  对应移除核心「英語」×9；繁體正文零改动。
- scratch 副本重跑 run.py：TOTAL 150、零 OVERFLOW/HEAD TOO
  WIDE，8 SVG 与版目录逐字节相同。级别 A2 44/B1 74/B2 32，
  页分布 10/18/18/18/18/18/12/38。

## 答案 150 逐题

- p8 compare CLEAN：core/edition 均 noted 150/150，
  missing=[] extra_count=0 uncertain=[] keydiff=[]；
  p8 extract 两边 keys 全等（含 Q150 ✓，note 俄语
  «Открытое задание; образец выше, 136 знаков»）。
- 逐题对题面/正文/图表复核，算术重算：999−360=639、
  13分14秒=794秒、30,900−29,500=1,400、
  30,900−20,008=10,892、106分=1小時46分、360秒=6分鐘、
  10−3=7、12/28→1/22=25天、12/30→1/3=4天、
  12/31→1/3=3天；范文 136 字（120–180）。编号连续无缺重，
  MCQ A27/B29/C23，配对 a/b/c/d 各 4。

## TO-FILL / 日期 / 对外文本

- TO-FILL 24 处，逐页 2/2/1/13/6/0/0/0，与核心同值同序
  （逐页序列比对全等），无预写结果、无答案依赖。
- date -d（Asia/Taipei）复核：12/25 周五、12/28 周一、
  12/30 周三、12/31 周四、1/1 周五、1/2 周六、1/3 周日、
  1/4 周一、1/5 周二、1/21 周四、1/22 周五、1/24 周日、
  2/4 周四、2/10 周三、2/25 周四、3/27 周六，与印面一致。
- ABSTRACT 俄语单行、无 ASCII 双引号、练习框架
  （150 упражнений…материалом служат темы этой недели），
  事实只取本期；excerpt 种子逐字在 P1 正文与 KIT 中核到：
  「12月31日星期四午夜，台北101放360秒煙火，香港維港放15分鐘。一個午夜，兩座城市用兩種煙火迎接2027年；倒數結束，台灣和香港一起放三天連假。」
  exercises=150。对外无内部语义（无 SOP/proofread/geometry/
  周次码/cover 字样；TO-FILL 为既定标记）。

## 机械门（自跑）

- occlusion_audit：自检阳性对照触发，0 flags。
- boxtitle_check：46 titles，0 DEFECT/0 OBSERVE/0 marginal。
- spill_sweep：46 boxes，0 SPILL（155 OBSERVE 为邻栏观察项）。
- style_check：8 页，P8 最小字 9.75pt，纸色 #fbfaf6，
  badges 138（A2 41/B1 65/B2 32）填充与级别全对、无非
  ASCII badge；palette 外填充 8 色与核心逐一相同（蛾图）。
- pdf_edge_scan：8 页 0 TOUCH/0 NEAR，边距 ≥54pt。
- pdfinfo：print/web 均 8 页 1462.5×2025 pt。
- pdftotext：-layout print/web 逐字节相同（108,543 B），
  -raw 亦相同（53,214 B）；默认模式仅差 2 个空行。

## 渲染差裁定（构建方标记项）

raw vs final print mean 0.002768 / web 0.002822 集中照片页
（flate_to_jpeg q80 既定链），文字层逐字节相同（上）。
本轮目检最终 print PDF 照片页：P2 日出、P5 笔记本放大裁图
与 P2 整页 A4 尺寸渲染，照片无可见 JPEG 块劣化、图注与
正文干净；图片 XObject print 700px 宽、web 303px 宽，
与既定链一致。按先例可过，不构成缺陷。

## 看图

8 卡逐版全图看过：无溢出/重叠/压页脚，图片与图注相符
（P2 日出 CC0、P3 维港旧照公版、P4 篮球旧照公版、
P5/P8 笔记本 CC0、P7 旧书 CC0），出处齐全。

结论：FINAL。
