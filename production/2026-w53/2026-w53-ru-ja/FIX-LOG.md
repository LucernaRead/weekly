# FIX-LOG — 2026-w53-ru-ja（独立校对 round2 NOT FINAL 3 项）

修法：exec Python replace（count 断言各 1 处）→ run.py TOTAL 150 零警告 →
ru_textmd.py 重导出（与旧 .text.md diff 恰 3 行）→ 渲染锁内 render.py +
tools/webpdf.py（owner ru-ja-fix，avail 1598/1615MB，只释放自己锁）→
锁外 jpeg_passthrough（A4 150PPI）+ font_dedup（print）、
flate_to_jpeg q80（web）。未发布。

## 1. P8 答案 46 note（印刷 + .text.md 练习 key note 同步）
- 位置：content34.py 练习 46 note（P8 答案由 registry 生成，.text.md 两处同步）
- 原文：「46. «Песню года» покажут 1 января. — 主語＋動詞＋時間」
- 改文：「46. «Песню года» покажут 1 января. — 目的語＋動詞＋時間」
- 讲解层 in-map 修正；俄语冻结正文/题干/答案键不动。核心版同误
  （подлежащее + глагол + время）不回改核心，仅在此与 KIT 记录。

## 2. ABSTRACT.txt
- 原文：「…今週の話題を素材にした150問の練習と8ページの答え付き。」
- 改文：「…今週の話題を素材にした150問の練習問題（答えは8ページ）。」
- 单行、日语原生、真实话题、A2–B2、搜索短语（ロシア語を学ぶ日本語読者）、
  无 ASCII 双引号；整行自读无歧义（150 问练习、答案在第 8 页）。

## 3. P2 图注（印刷 + .text.md 同步）
- 位置：content12.py 博洛特纳亚冰场照片图注
- 原文：「モスクワ、ボロトナヤ広場のスケートリンクのパビリオン。1月1日、リンクは普段より遅く開きます。」
- 改文：「モスクワ、ボロトナヤ広場のスケートリンクのパビリオン。1月1日、スケートリンクは普段より遅く開くところが多いです。」
- 泛指说法与照片对象脱钩（对照核心 катки 泛指），未引入正文外具体事实；
  署名「写真：Retired electrician — CC0（Wikimedia Commons）」保留。

## 新四 SHA
- text 69,899 B 0337b5f5f0350ea56ab07137e571203d5c3f210d6fa92b87521db4c96d2ebeda
- print 764,231 B 749daa340cf55ba1d28db7e498c7481e58a80ebafe91f10ca34617842e091472
- web 1,015,675 B 391e8e46007d072f26ccf554f6dad16373d25b9026e491cd2b5ddfb2a0176a87
- ABSTRACT 734 B b8fb657002e798955b158d670d19e83aeeeaf2fe326cb128132a788ad5f1f6ca

## 自校各门
- run.py TOTAL 150 rc0，FLOW OVERFLOW/HEAD TOO WIDE/BOX TITLE TOO WIDE 0
- freeze diff rc0：added CJK 3,213（较修前 3,202 多 11：图注 +10、目的語 +1，
  均为讲解层）；added/removed 长西里尔串（≥20 西里尔字母）逐页 0，
  俄语正文冻结成立；removed 为俄语讲解/家具/重排碎片
- occlusion_audit：自检 OK，0 flags
- boxtitle：100 titles / 899 body lines，0 DEFECT / 0 OBSERVE / 0 marginal
- spill：37 boxes，0 SPILL，198 OBSERVE
- p8 compare：core 150 / edition 150，CLEAN 150/150，missing=[] extra=0
  uncertain=[] keydiff=[]
- check_core：golden 8×2、BAD 0、gloss fails 0（orphan 14 / collision 1
  与 round2 已裁定同）
- 接缝几何扫：负墨间隙 0、跨脚本空格接缝 495 flags 0、标点→CJK 0；
  kinsoku 视觉行 1,813 行行首违规 0
- pdfinfo 两 PDF 8 页 1462.5×2025pt；pdffonts 仅 JP 面
  （NotoSerifCJKjp / NotoSansCJKjp 及 Lucerna*JP），无 SC/TC/KR，emb/sub/uni 全 yes
- pdftotext print/web 逐字节一致（64,931 B）；TO-FILL text/print/web 各 10 不变
- .text.md 内部语义 grep（SOP/proofread/lint/scratch/occlusion/geometry/
  freeze/registry/build-log/色码/独立 serif/sans）：0
- 8 卡逐版看图无溢出/重叠/压页脚；P2 图注改后三行排布正常、署名齐，
  裁图 scratch qc/p2-caption-crop.png；P8 答案 46 目的語＋動詞＋時間 目视确认

修完待协调员派整轮重校（SOP §8），零问题方可 FINAL。
