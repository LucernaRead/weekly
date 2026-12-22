FINAL — 整轮零问题（round2 的 2 条已关闭）。

- 2条关闭：P2 #26 印面/text.md「31 декабря」、P5 #76「30 декабря」，答案注「12月31日 d／12月30日 d」不变，同组皆俄语日期。
- seam双向：双PDF 1809行、21217西里尔字、232交界（脚本转换计）、负间隙0、双空格（报头字距外）/括号多空格/粘词/吞句号0；放大裁图 qc/crop-p1-gloss、p2-match、p5-match、p7-clinic、p8-answers 已看（scratch-proof-ru-zh-cn-r3b/qc/，无f前缀），双向无塌空格。
- kinsoku=0（双PDF视觉行首尾）；SC非SC=0：pdffonts双PDF仅Noto Serif/Sans CJK SC面、无TC/JP/KR，繁体探针{}（text.md+ABSTRACT）。
- freeze限定：diff added CJK 2182=简体讲解层、added Latin 124=交界碎片/重排；限定半句全在：约520万、联邦数字依法制定/养老金1月不变、还没有真正的来信：这里是编辑部的示例。承诺留到VOL.11；#1 key「одиннадцать」属实。
- .text.md完整：150题干+150答案行齐、金句8条出处第1–7版、TOC Стр.2–8齐；内部grep（serif/sans/hex/字体名/SOP/proofread/lint/scratch/W53/TODO等）=0，俄语讲解残留（Пояснение/Фото:/Образец）=0（страница仅核心正文/P8双语标题）。
- P8 note-set：p8 compare CLEAN，noted 150/150、missing=[]、extra=0、keydiff=[]；150答案逐题对核心键diff=[]、与text.md答案行一致（150开放题）。
- occlusion 0（selftest OK）；boxtitle 81题/883行0 DEFECT；spill 37框0 SPILL；pdftotext print/web逐字节一致（plain 63523B、layout 116817B）；双PDF 8页1462.5×2025pt；run.py未在版目录跑。
- TO-FILL 10：text.md/print/web各10，与KIT清单一致、未编造。
- 8页逐版看图：无溢出/重叠/压页脚，图注出处与图相符，徽章配对每页页脚「俄语周报 VOL.10 正文俄语 讲解简体中文 第N版／共8版」；星期date -d（Europe/Moscow）全对。
- abstract合规：单行475B、无ASCII双引号、无「读新闻学」类框架语、含Lucerna/俄语/A2–B2/150题；excerpt与核心逐字同（В четверг, 31 декабря…Калининград.）。

## 四SHA复算（与KIT一致）
- text 68625B 202ae981e96d89e4aafc7a9d05b369ba971ef001133957823a55a8d1585ba7b8
- print 756499B 8415da8d40d5de39bd6227a66bbdd6e4c4b38c32089b5d2cc6f320bd9a0820e5
- web 932445B e853026e76f33ab00c916a6f2bacb3dde195aa632d7727b5158f95f7b6b78cad
- ABSTRACT 475B 3a5016504572a5d13c42e8f3a11b6a9430102f76702527032e4a950aed1d9519
