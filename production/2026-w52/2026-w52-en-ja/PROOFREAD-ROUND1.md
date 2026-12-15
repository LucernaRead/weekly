# FINAL — W52 en-ja 独立校对 round1（2026-12-15）

整轮全量校对零问题。只读核查，未改任何构建文件。

## 四 SHA 复算（与派单/KIT 一致）
- text `d3640e6b9600f85847b9fbdceb936af249145ee0e8c2f24f4f14b5982734973f` 57,987 B，首行含 The Lucerna / VOL.9
- print `b90090e2d97349dbdb3e23e207a26f638342e4b7338f457618ffd810a39e4b56` 940,466 B
- web `3054908691429ffd31673d0443d9fd39e6915e785d4df839fa0b15041e2f1f32` 749,456 B
- ABSTRACT `74cd784ce69867eff91130eaa12ef3854c7ad147529028034181fdb9b8d8f145` 583 B，日语单行、无 ASCII 双引号，含刊名/目标语/A2–B2/150 問/真实主题
- core-en 四 SHA 亦复算与 KIT 一致

## 核查结果
- 8 张卡逐张看过：徽章/页脚（The Lucerna 英語週刊 VOL.9 英語テキスト 日本語解説、N/8 ページ）对图，框边无贴边溢出，VOL.9/VOL.10 无断行拆分，图注与图相符（Sydney/Stonehenge/Rialto/Wembley 1923/Ally Pally/Johnson），无压页脚/重叠。
- 字体：SVG Newsreader 1996 / Noto Sans CJK JP 552 / Noto Serif CJK JP 191 / UnifrakturMaguntia 1，JP 面唯一、无 SC/TC/KR；pdffonts 两 PDF 均为 Newsreader + Noto Sans/Serif CJK jp + UnifrakturMaguntia，全嵌入子集带 unicode。JP 字形无简体默认面。
- 日语讲解层全量对照 core-en diff 精读（含 SVG 全部日语串、题型标、页脚家具）：原生、无他语讲解残留，人称一致（あなた/〜しましょう、无 君）。限定保留：約2490万台、全部で128人、7試合うち4試合は午後3時、集計終了日、男女/范围无误译（優勝/風物詩/冬至式问题无）。Q149 evening＝午後6時以降 与 core after 6 p.m. 用法相符（18:00 可说 Good evening），裁定保留。fixture「試合が入った日付」与冻结英文 "A fixture is a date with a game on it" 逐字对应，保留。
- 英文正文冻结：freeze baseline 8/8 字节一致、core 未动；freeze diff 新增 CJK 2,721（日语层）、Latin 122 为 CJK 边界 run 碎片（fixture/VOL.10/数字等），裁定预期。Q150 key 为冻结英文，keydiff=[]。
- P7 读者角披露完整：VOL.8 承诺、未收到真信、示例信为编辑所写非读者信、无名无城、真信仅许可时带名与都市、VOL.10 起刊登。金句 8 条各在 text.md 出现恰 2 次，出处页码对。星期 date -d 全核（12/21 Mon、22 Tue、25 Fri、26 Sat、27 Sun、28 Mon、31 Thu、1/3 Sun、1/5 Tue 等）。
- TO-FILL 7 逐字与 core 一致（T1×2 Christmas Number One、T2×2 英超比分、T3/T4 Test+Sydney–Hobart、T5 Canada v Switzerland、T6 飞镖 R3），text.md/print/web 文字层各 7，无答案依赖。
- 150 题编号连续，A2 60/B1 68/B2 22，页分布 10/17/18/18/18/18/12/39，题型计数与 KIT 一致；150 答案逐题对题面/原文复核无误。P8 noted 75/75。
- 机械门自跑全绿：occlusion 0 flags（selftest 6 类齐发，NEW vs core 0）；boxtitle 22 titles/262 body lines/0 DEFECT/0 OBSERVE/0 marginal；spill 36 boxes/149 candidates/0 SPILL/149 OBSERVE；p8 compare CLEAN missing=[] extra=0 uncertain=[] keydiff=[]。
- PDF：两版均 8 页 1462.5×2025 pts；pdftotext print/web 逐字节一致（47,372 B）；最小字号 P1–P5/P7 11.62pt、P6 12.75pt、P8 11.25pt，P8 末 bbox 底 1971.7/2025，与 KIT 一致；cards 8 张合计 9,604,544 B 与 KIT 一致。KIT 其余可测数（题量/等级/题型/TO-FILL/字体计数）全对。

结论：FINAL，可入仓。
