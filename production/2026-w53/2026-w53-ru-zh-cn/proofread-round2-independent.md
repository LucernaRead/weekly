NOT FINAL — 2 问题（俄语核心题干漂移），其余各门零问题。

## 问题（逐条一行）
1. P2 #26 连线题左项印面/text.md「12月31日」≠核心「31 декабря」（content12.py:262；同组 25/27/28 皆俄语日期）— 应恢复俄语，答案注「12月31日 d」不变。
2. P5 #76 连线题左项印面/text.md「12月30日」≠核心「30 декабря」（content56.py 左列；同组 75/77/78 皆俄语日期）— 应恢复俄语，答案注「12月30日 d」不变。

## 各门（独立重跑）
- seam 双向字符几何（print/web 同）：1809 行、21203 西里尔字、370 交界、负间隙 0、双空格/括号多空格/粘词/吞句号 0；29 flag 全在 P1 报头字距行（y=55–266，SPACE-W 0.43–0.57em + VOL .10），裁定为字距设计、非缺陷；放大裁图 qc/crop-p1-gloss、p2-match、p5-match、p7-clinic、p8-answers 已看（scratch-proof-ru-zh-cn-r2/qc/，无 f 前缀）。
- kinsoku=0（双 PDF 视觉行首尾）；SC 汉字非 SC=0：pdffonts 双 PDF 仅 NotoSerif/SansCJKsc/SC 面、无 TC/JP/KR，繁体探针 {}（text.md+ABSTRACT）。
- freeze：diff added CJK 2186=简体讲解层、added Latin 124=交界碎片/重排；正文长段与核心逐字同、150 题干逐题比对仅上列 2 处漂移；#1 key「одиннадцать」修复属实（P8+text.md）；限定半句全在：约520万、联邦数字依法制定/养老金1月不变、还没有真正的来信：这里是编辑部的示例。承诺留到 VOL.11。
- .text.md：150 题干/金句 8 条出处第1–7版/TOC Стр.2–8 齐；内部 grep（serif/sans/hex/字体名/SOP/proofread/lint/scratch/W53/TODO 等）=0；俄语讲解残留（Пояснение/Страница/Фото:/Образец）=0，讲解全简体。
- P8 note-set：p8 compare CLEAN，noted 150/150、missing=[]、extra=0、keydiff=[]；150 答案逐题对核心键 diff=[]、与 text.md 答案行一致（137/139 为整句键截断显示、150 开放题）；P8 最小字 9.75pt、150 基线 1619.77pt。
- occlusion 0（selftest OK）；boxtitle 81 题/883 行 0 DEFECT；spill 37 框 0 SPILL；pdftotext print/web 逐字节一致（plain 63509B、layout 116807B）；双 PDF 8 页 1462.5×2025pt；run.py 未在版目录跑。
- TO-FILL 10：text.md/print/web 各 10，与 KIT 清单一致、未编造。
- 8 页逐版看图：无溢出/重叠/压页脚，图注出处与图相符；徽章配对每页页脚「俄语周报 VOL.10 正文俄语 讲解简体中文 第N版／共8版」+报头同语；excerpt 与 donor ru-en 逐字同（text.md 头条段）；ABSTRACT 单行无 ASCII 双引号、无「读新闻学」类框架语、繁探针 {}；星期 date -d（Europe/Moscow）全对。

## 四 SHA 复算（与 KIT 一致）
- text 68611B e4656e2e49fe1abf7f917c0542236311413a6a66735b0cdd00fcc6b6a146349e
- print 756530B 04802fde42c5c38ceb0696489d275a7b0c3141c7a2b6e312ebae3bb5d0d30904
- web 932751B a4ea83c32707ef4dac38818578c607684b5b97661ecf2363c55bba5208c7d64b
- ABSTRACT 475B 3a5016504572a5d13c42e8f3a11b6a9430102f76702527032e4a950aed1d9519
