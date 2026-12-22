FINAL
# proofread-round2-independent — W53 ko-ja（KO 目标 × JA 讲解）独立校对

整轮全量校对零问题。只校对、未改版文件（本报告除外）、未发布。scratch：
/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-proof-ko-ja/
（run.py 只在 scratch 副本 build-copy 跑，路径重指向副本，版目录未跑构建）。

## 四 SHA 复算（与 builder 一致）
- text 41,707 B b201f0ae82e75dc3e6c97cb700c02e429459cc091fb97990b18fba1bd433762e ✓
- print 820,464 B 0e72f65bfc61e8c6ddaa6ae92f7552f6549c4719f9659f6d09cc2547ca1b1fde ✓
- web 1,649,001 B 25752c0efe2a6c2671b7a37fcb6079b9d6737766b900d4992817fc439efc9cd0 ✓
- ABSTRACT 617 B 274d53a6097b30877d1e097a8f05b3a22fd1f7d63c8e0668985824ae406748a9 ✓

## 全文精读
- 8 页 .text.md 全量逐页读 + 与 core-ko .text.md 逐行 diff：韩语核心逐字冻结，
  差异仅讲解层/家具/练习指示的日语化与 Q140 题干（见下）；无中文讲解残留、
  无韩语讲解残留、核心简体讲解未照译（日语原生重写：連休不使用、全程
  「連続した休み」；의사환자=「医師が疑う患者」且分母「外来患者1,000人あたり」
  在 P6 译注与 Q90/95/127 note 均明记；제야=大晦日の夜、신정=元日、
  설날=旧正月（ソルラル）、떡국=トックク（餅のスープ）、보신각=普信閣、
  간절곶=艮絶岬（カンジョルゴッ）、독도=独島、정동진=正東津 用法全册一致）。
- 家具与 W52 ko-ja 同槽（页脚「Lucerna　韓国語週刊 VOL.10　LUCERNA KOREAN
  WEEKLY　韓国語本文　日本語解説」、页码「第{n}ページ／全8ページ」、訳注｜、
  题型/指示日语名），仅 VOL.9→10；P8 作文「正解は一つではありません。
  モデル文は下記。」为 W52 *-ja 发行形，H 区另有「下に161字の例があります」。
- 注释词均真实出现在同页正文（check_core gloss fails 0、check_gloss fails 0）；
  P7 金句 8 句逐字摘自本期（check_core 全 ok，页码 1/2/2/3/4/5/6/7 对）；
  读者手纸为编辑部例文并明示、VOL.11 顺延，承诺兑现与核心一致；
  下期预告（1/9–10 哈诺伊 Golden Disc）与 P5 一致。
- 事实/数字与 trend-ko 及册内互核：钟 33、艮絶岬 07:31（独島 07:26、호미곶
  07:32、성산일출봉 07:36、정동진 07:39、서울 07:47）、3 日休、放送 6、
  가요대제전 37 队、가요대전 44 队、烟花 28,000、最低工资 10,700（+380、
  3.7%、月 2,236,300）、国民年金 10%（本人 5%）、流感 50 周 48.6/1,000
  （65+ 19.3→20.1、住院 1,580）、人流 21/11.5/10.5/3 万（差 9.5、和 43 万
  验算对）、重点管理 17 处/11 日。TO-FILL 结果无预写。
- 日期星期 date -d（Asia/Seoul）复核：12-28 Mon、12-29 Tue、12-30 Wed、
  12-31 Thu、2027-01-01 Fri、01-02 Sat、01-03 Sun、01-09 Sat、01-10 Sun、
  01-15 Fri、02-04 Thu、02-07 Sun，与册内全对。

## 答案 150 逐题
- scratch 副本 run.py：TOTAL 150、警告 0（FLOW OVERFLOW/HEAD TOO WIDE/
  BOX TITLE TOO WIDE 无），分级 A2 50/B1 73/B2 27、分页 10/18/18/18/18/18/
  12/38、题型与 KIT 一致；重跑 8 SVG 与版目录逐字节 identical；
  模型文 161 字（显示 150–200）。
- dump_reg 150 条 key+note 逐题对题面/原文/图表复核，编号连续无缺重，
  目录与跨版引用（2/3/4/5/6 面、答えは8ページ）对；Q137–139 韩→日键
  （12月31日木曜日の夜、普信閣の鐘が鳴ります。／トッククの本場は旧正月
  です。／バスケットボール場で新年を迎えます。）、Q140 日题干
  「金曜日から日曜日までは3日間の連続した休みです。→ ___」→韩键
  「금요일부터 일요일까지 사흘 연휴예요。」冻结裁定型，note 页参照对。

## 机械门（自跑）
- freeze baseline（core-ko）：8/8 byte-identical，core SVG 未变。
- freeze diff rc0：新增 CJK 3,369 全为日语讲解/家具/note；新增 Latin 12
  全为核心 Latin 再折行碎片（MBC/TO-FILL/选项/Stray Kids/H 区类）；
  韩语删除仅练习指示日语化 + Q137–140 授权分。
- p8 extract noted 150/150；p8 compare CLEAN missing=[] extra=0
  uncertain=[] keydiff=[137,138,139]（翻译键，预期）。
- occlusion_audit 0 flags（core 比 NEW 0，自检阳性对照过）；
  boxtitle 80 titles 0 DEFECT/0 OBSERVE；spill 0 SPILL（406 OBSERVE）。
- pdftotext print/web 逐字一致 55,210 B；两 PDF 均 8 页 1462.5×2025pt；
  TO-FILL 各 14。
- TO-FILL 14 与 core 同值同序（text.md 出现 14 次，逐条比对一致），与 KIT 清单一致。
- excerpt 种子逐字在 P1 正文（「12월 31일 목요일 밤, 보신각 종이 울려요.
  자정에 서른세 번 울려요. 1월 1일 금요일 아침에는 첫 해가 떠요.」），
  exercises=150。

## CJK 分层 / 接缝 / 版面
- SVG 字体面仅 Newsreader/UnifrakturMaguntia/Noto Serif・Sans CJK KR/
  Noto Serif・Sans CJK JP；pdffonts print/web 均 KR+JP、无 SC/TC、全嵌入
  subset unicode。字形抽查全量：汉字 295 种全在 JP 面、KR 面汉字 0；
  假名在 KR 面 0；谚文在 JP 面 0（KR 面「」为韩语引文标点，属韩语层）。
- 接缝双向几何扫（自写 seam_scan.py，同基线相邻 run kern-off advance）：
  3,766 边界、advance 负（<-0.5px）0 件；Latin→CJK 与 JP→Latin 间距
  目检正常（P8 note/H 区放大裁图 qc/note-half1.png、note-half2.png、
  note-harea.png，非 f 前缀）。kinsoku 行首候选（闭标点/小假名/长音）0。
- 最小字号实测 P1–P4/P7 11.62pt、P5–P6 12.75pt、P8 9.98pt，与 KIT 一致。
- 8 卡逐版看图：无溢出、重叠、截断、压页脚；图与图注相符（P1 日出 CC0、
  P2 DDP CC0、P3 演唱会 CC0、P4 Siena 篮球场 PD、P7 1893 Victoria Rink
  PD、P8 龙平滑雪 CC0，均标资料照片与出处）。
- assets/flu.jpg（420×360，PD）确未入印刷面：源码无引用（仅 CREDITS/KIT
  记录）、SVG data:image 仅 P1/P2/P3/P4/P7/P8 各 1、pdfimages print 6 图
  （900×675/420×280/520×347/520×390/900×494/420×132）无 420×360。
  未删，记录于此（统括裁定项）。
- .text.md 内部语义 0（SOP/proofread/occlusion/lint/scratch/serif/sans/
  VOL.9/連休 均 0，U+FFFD 0；Slug/Page 导出头与 W52 已发行版同式）；
  对外正文无内部结构语义。
- ABSTRACT 逐项：日语单行、无 ASCII 双引号、刊名/目标语/A2–B2/150 问/
  「今週の話題を素材にした150問の練習」框齐，事实（12/31 木夜普信閣 33、
  1/1 金艮絶岬 7:31、3 日休、放送 6、37 队、篮球场迎新年、10,700、
  国民年金 10%）与本号逐项对。

问题：无。verdict FINAL。
