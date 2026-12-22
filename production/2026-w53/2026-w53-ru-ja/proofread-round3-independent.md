FINAL — 独立校对 round3 整轮重校（2026-w53-ru-ja，VOL.10，俄语目标 × 日语讲解）

整轮全量重校（非只看 round2 的 3 项），在渲染成品（8 卡 + print/web PDF
+ .text.md）上核，零问题。问题清单：无。

## round2 的 3 项逐项验证关闭
1. P8 答案 46 note：印刷面与 .text.md 练习 key note、答案区三处均为
   「46. «Песню года» покажут 1 января. — 目的語＋動詞＋時間」
   （pdftotext print 第 2567 行、.text.md 第 299/806 行、P8 卡目视），
   主語误标已除；其余 主語＋動詞＋時間（44/45/82）主语属实，未误改。
2. ABSTRACT：「…今週の話題を素材にした150問の練習問題（答えは8ページ）。」
   无「8 页的答案」歧义；单行、日语原生、真实话题、A2–B2、
   搜索短语（ロシア語を学ぶ日本語読者）、无 ASCII 双引号。
3. P2 图注：「モスクワ、ボロトナヤ広場のスケートリンクのパビリオン。
   1月1日、スケートリンクは普段より遅く開くところが多いです。」
   泛指说法与照片对象脱钩，不再引入该冰场晚开的无据事实；
   署名「写真：Retired electrician — CC0（Wikimedia Commons）」保留，
   裁图 qc/p2-caption.png 目视三行排布正常。

## 四 SHA 复算（与派单/KIT 一致）
- text 69,899 B 0337b5f5f0350ea56ab07137e571203d5c3f210d6fa92b87521db4c96d2ebeda
- print 764,231 B 749daa340cf55ba1d28db7e498c7481e58a80ebafe91f10ca34617842e091472
- web 1,015,675 B 391e8e46007d072f26ccf554f6dad16373d25b9026e491cd2b5ddfb2a0176a87
- ABSTRACT 734 B b8fb657002e798955b158d670d19e83aeeeaf2fe326cb128132a788ad5f1f6ca

## 机械门（自跑）
- occlusion_audit svg：自检 OK，0 flags。
- boxtitle_check：100 titles / 899 body lines，0 DEFECT / 0 OBSERVE / 0 marginal。
- spill_sweep：37 boxes，0 SPILL（198 OBSERVE）。
- p8 compare（core vs edition，total 150）：CLEAN，150/150 noted，
  missing=[] extra=0 uncertain=[] keydiff=[]。
- freeze diff rc0：added CJK 3,213（日语讲解层，预期）；逐页
  added/removed 长西里尔串（≥20 西里尔字母）均为 0，俄语正文冻结成立，
  removed 为俄语讲解/家具/重排碎片。
- registry（scratch 副本 dump_reg，双方）：150/150，页/级别/key 全同
  （仅 #150 label 译出）；与 .text.md 答案区、印刷 P8 三方一致 150/150，
  答案键 1–149 与核心逐字同。
- check_core：golden 8 句 ×2（第 8 句 P7 内）、golden BAD 0、
  gloss fails 0；orphan line-starts 14 处与 round2 已裁定同（文本节点
  拆分假报，视觉行行首无 。、）」），同基线碰撞 1 处为核心已裁定项。
- pdfinfo 两 PDF 均 8 页 1462.5×2025pt；pdftotext print/web
  逐字节一致（64,931 B）；TO-FILL 两边各 10。
- pdffonts print/web：CJK 仅 JP 面（NotoSerifCJKjp / NotoSansCJKjp
  及 Lucerna*JP），无 SC/TC/KR；全部 emb/sub/uni = yes。
- 接缝几何扫（PDF 字符级，同基线西里尔↔CJK 双向相邻）：负间隙 0；
  宽间隙均为盒题 U+3000 全角空格设计。kinsoku 视觉行 1,813 行
  行首违规 0。P8 最小字号 9.75pt。
- .text.md 内部语义 grep（SOP/proofread/occlusion/geometry/freeze/
  scratch/cover/excerpt/lint/serif/sans/registry/build-log/色码）：0。
- 日期星期 date -d（Europe/Moscow）全核：12-28 Mon、12-30 Wed、
  12-31 Thu、01-01 Fri、01-02 Sat、01-03 Sun、01-04 Mon、
  01-07 Thu、01-09 Sat、01-10 Sun、01-11 Mon、01-14 Thu、
  06-27 Sun，与正文/注/日历条一致。数字复算：28,935−27,093=
  1,842（+6.8%）、图表四值、11 时区/10 小时、假期 11 天均对。

## 日语讲解层精读（P1–P8 全量）
家具照 W52 ru-ja 同槽（ロシア語週刊 VOL.9→10、footer、页码、
解説 — 前缀、盒题俄+日 U+3000、题型/指示日语、答案头），badge/footer
配对可见；excerpt 与核心头条前三句逐字同，exercises=150。
gloss 见出し語均在正文（check_core gloss fails 0 + 逐项读）；
无俄语/中文讲解残留（俄语仅正文、引用、TO-FILL 原文标记）；
术语一致（真夜中/休日/祝日/約束/開く時刻の一覧等），限定词无丢失。
金句 8 句逐字摘自本期文章、来信为标注的编辑部例 + 未收到真信披露、
模範文实测 89 词，与印刷面一致。
TO-FILL 10 处与核心等值同序、未预写、无答案依赖（逐条比对同文）。
8 卡逐版看图：无溢出/重叠/压页脚；三图与图注署名相符
（Red Square CC0、Bolotnaya rink CC0、Morozko Bilibin 1932 公版）；
P8 答案区 note 全覆盖裁图目视（qc/p8-answers-left.png、
qc/p8-answers-right.png），接缝无塌陷/重叠。

本报告只校对，未改版文件、未发布。QC 裁图在
hidden_files/w53/scratch-reproof-ru-ja/qc/（无 f 前缀名）。
