FINAL — La Lucerna VOL.10 es-fr（W53）独立校对 round2，整轮零问题

范围：SOP 全文、proofreader brief、es-fr KIT + builder 自校 round1、
core-es KIT（冻结基准）；全部可见文本逐版精读（.text.md 全文 8 版）、
150 题逐题对照题面/正文/图表复算、日期星期 date -d（Europe/Madrid）、
机械门自跑、8 版 cards 逐版看图。只校对，未改源、未做 git、未发布。

## 四 SHA 核对（与 builder 声称逐一一致）
- text 52,392 B sha256 4cff3974cd02399c77e829e219e6a5eb1c4253e46960fc802ef0a74c2a63c6ff ✓
- print 548,836 B sha256 8ad3684d4ca980c1cb6336267522dc00c3a68ad2475a0378721cad453f1e9ecb ✓
- web 301,134 B sha256 cfcfb43af68017bc257412d19dcf53db3f19f38ec8dcb31fc10fa446f9de32a5 ✓
- ABSTRACT.txt 348 B sha256 35a7835bdd49f449c57bc3f5a73e911e01fd7a1a3f02a40bde62069639d350af ✓

## 扩散版门
- freeze diff（自跑 tools/freeze.py diff core-es/svg vs es-fr/svg）：
  added CJK 共 8，全部 U+3000（每页 1，家具分隔），无汉字；
  added Latin strings 445（法语讲解层）。
- 源级冻结核：content12/34/56/7/8.py + bslib4.py 与 core 逐行 diff，
  变更行除 P1 顶栏家具行（西语→法语家具）外全部为含中文讲解的行；
  render.py 仅输出文件名。西语正文/题面/答案键逐字冻结，例外仅
  137/138 法语参考答案、139/140 法语题干（西语键不变）、150 登记键。
  freeze removed 纯 Latin 片段逐一回查：均为混合行重排（西语词+法语注）、
  法语数字格式（1,29 / 40 000 / 5,3 % 等）或家具（LUCERNA SPANISH
  WEEKLY→HEBDOMADAIRE ESPAGNOL），无西语核心内容丢失。
- p8.py compare（自跑）：core 150 noted / edition 150 noted，
  status CLEAN，missing=[] extra_count=0 uncertain=[]，
  keydiff=[137, 138]（预期，翻译题法语参考答案）。
- occlusion_audit（自跑）：阳性对照自检 OK（6 类 planted 全触发），0 flags。
- boxtitle_check：48 titles / 305 body lines，0 DEFECT / 0 OBSERVE / 0 marginal。
- spill_sweep：38 boxes，0 SPILL（151 OBSERVE）。
- style_check：8 页，纸色 #fbfaf6，徽章 141（A2 40 / B1 76 / B2 25）
  错配 0，CJK 可见字符 0，P8 最小字号 10.12pt（≥9.75 下限）。
- pdftotext print/web 各 53,419 B，cmp 逐字节一致；两 PDF 均 8 页。
- checks.py PASS：8 SVG、徽章 ×1、页脚 ×8、TO-FILL 11、CJK 汉字 0、
  ABSTRACT 单行无 ASCII 双引号。

## 内容逐项
- 讲解层全法语，无中文残留（CJK 汉字 0）；徽章 TEXTES EN ESPAGNOL /
  EXPLICATIONS EN FRANÇAIS P1 可见；页脚 HEBDOMADAIRE ESPAGNOL VOL.10
  + Page N sur 8 ×8。ABSTRACT 法语单行，含刊名/目标语/150 题/A2–B2
  与本期真实主题，无 ASCII 双引号。
- 法语数字格式：千分空格（42 000、40 000、200 000、1 286、18 004）、
  小数逗号（5,3 %、3,5 %、28,67 €）、百分比前空格；西语核心数字原样
  （42.000、1.286、5,3 %）。状态语义保留：养老金/交通待追认
  （en attente de validation）、rebajas 往年惯例（selon l’usage）、
  产地价农户说法（pas officiel / dit par un agriculteur）。
- 150 题逐题复核全对：编号 1–150 连续（P8 答案区程序核 150/150 顺序）；
  含图表读数 83–88（65/5,3 %、18 004、28,67、3,99、农户价）、
  48 A（popular 40.000 上限）、49 C（精英女子 19:55/其余 19:56）、
  配对 25–28/52–55/141–144、完形/变换/判断/对话各组、
  137 Un raisin par coup de cloche / 138 Jeudi, la Porte Sainte s’ouvre /
  139 El salario mínimo sube a 1.286 euros / 140 Adelantado no es
  definitivo；150 范文实测 83 词（要求 80–100）。
- 日期星期 date -d Europe/Madrid 复核：2026-12-28 周一、12-30 周三、
  12-31 周四；2027-01-01 周五、01-02 周六、01-03 周日、01-05 周二、
  01-06 周三、01-07 周四、01-14 周四、2027-07-25 周日——与正文/
  目录/日程表/答案全部一致。目录页码与级别（P2 A2、P3 A2→B1、P4/P5 B1、
  P6 B2、P7 A2→B2、P8 todos）与各版一致。
- gloss 文章级：P1–P6 Note 词表逐词回查正文，均在本期文章中出现
  （acreditar/cotizar 以 acredita/cotizados 词形出现，与 core 词表同）；
  P7 金句 8 句西语逐字摘自 P1–P6，法语译文各一行（与 core 中文注同为
  节译）；读者来信西语原文 + 法语披露（无真实来信、顺延 VOL.11）在位。
- TO-FILL 共 11 处，与 core 同槽位逐字印出、未预写结果：P1×1、P3×2、
  P4×6（正文×2+侧栏×2+日程表+表注）、P6×2；text 与 SVG 计数一致。
- 对外无内部语义：可见文本无 SOP/proofread/freeze/lint/周次代码等
  （TO-FILL 为 core 冻结槽位本身，填数轮处理）；图片与图注相符
  （P1 Paret 1773 PD、P3 圣门关闭 CC0 August Dominus、P5 线描标注
  非照片、P7/P8 PD），P6 两图数值与条形相符。
- 8 版看图：无溢出、重叠、压页脚；P1 CINCO CLAVES 绿条为 core 原设计。

## 观察项（保留未改，不构成缺陷）
- P7 读者来信披露全角括号（ejemplo…）为 core 冻结原文。
- P2/P4 Note 词表省冠词（inocentada, blague 等），其余版带冠词；
  词义无误，为版面缩短。
- P8 答案 148 注「¿Dónde está la plaza ?」问号前空格为法语排字习惯。
- P2 练习 B 题干、P4 练习 B 标题跨栏续排，属 flow 布局，无遮挡。

结论：FINAL。问题数 0。
