# Proofread round 1（构建者自校）— La Lucerna VOL.10 西班牙语周报（简体中文讲解版，W53）

范围：SOP 全文、fanout brief、核心 KIT + round6 FINAL、W52 同 slug
家具/ABSTRACT 框架；content12/34/56/7/8 全源逐版精读（西语正文、
简体讲解、150 题题面/键/简析）；8 卡逐版看图；机械门全跑
（freeze baseline+diff、p8 extract+compare、occlusion、boxtitle、
spill、style、pdf_edge、pdftotext、pdffonts）；日期星期 date -d；
TO-FILL 与内部语义 grep。不自认证 FINAL。

## 核查结论

- 西语正文与核心逐字节冻结：源 diff 仅 7 处（家具 3、题 148 简析 1、
  render 命名 3）；freeze diff 删除/新增串逐条裁定全为家具与题 148
  简析，新增 Latin 1 为 Puerta del Sol 讲解引用，西语正文零漂移。
- 题 148：题干「¿Dónde está la ___ del Sol? (A. Puerta · B. Liga)」
  冻结，键 A，简析已改「Puerta del Sol 太阳门」，P8 印刷确认；
  核心旧简析「¿dónde está la plaza? 广场在哪」全文 0 残留。
- 讲解全简体中文：繁体独有字 0，简繁不混排；无西语讲解残留（西语
  仅正文、题面、词条引用与图说署名）；限定词保留——往年惯例
  （rebajas 1-6/1-7）、待国会追认（养老金/交通）、农户个人说法非
  官方均价（产地价 1,50）、12 月 20 日价（Aledo 3,99）、上限
  40,000（大众组）、预估非定版（IPC）、上届收视标注（5,97 millones
  为去年数）、DGT 预计口径（espera 23,9 millones）。
- 答案三方 150/150：登记表与核心 diff 仅题 148 简析一行，键不变；
  p8 extract 150/150，compare CLEAN（missing/extra/uncertain/
  keydiff 全空）。
- 字体双层：Newsreader 拉丁核心层 + Noto Serif/Sans CJK SC 简体
  讲解层，汉字全上 SC 面，pdffonts 无 TC/JP/KR；刊头
  UnifrakturMaguntia；web 为 Lucerna* 子集。
- .text.md 内部语义全类 grep 0，连续重复行 0；TO-FILL 11 处与核心
  一致（设计内待填）；金句 8/8 各 2 次逐字；日期星期全对。
- 8 卡目检：无溢出/重叠/压页脚，图注与图相符（P1 Paret 1773 PD、
  P3 圣门关闭 CC0、P5 线描标注非照片、P7/P8 PD），P6 两图条形与
  数值相符，页脚配对「正文西班牙语　讲解简体中文」8 版齐。

## 问题清单

零新问题（构建者自校）。TO-FILL 11 处为设计内待填，填数后残留须
为 0 并复校。待独立校对整轮，不自认证 FINAL。
