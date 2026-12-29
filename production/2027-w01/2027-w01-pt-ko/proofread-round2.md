# FINAL — 2027-w01-pt-ko 独立校对 round 2，整轮零问题

## 范围
读 brief-proofreader.md + SOP 全文 + WEEKLY-KIT + round1 自校 + trend-pt.md；
全文逐版精读 text.md（3,520 行）+ 8 张 cards 逐版看图；150 题逐题复核；
不改文件（本报告除外）、不 git、未在版目录跑 run.py。

## 文本与讲解层
- 葡语核心与 core-pt 一致（changed-line 集与 pt-en/pt-ja 逐行相同，277 行）；
  拼写/重音/配合/标点无误，无重复词、无截断句。
- 韩语讲解层全韩语（해요체），无他语讲解残留（pretérito perfeito/crase 为术语）；
  26 个 gloss 词头逐一在正文真实出现；家具/徽章（P1 可见）/页脚/页码行正确。
- ABSTRACT：韩语单行、无 ASCII 双引号，含 VOL.11/日期/主题/150 题/A2–B2/8 面答案。

## 答案与数字
- 编号 1–150 连续无缺重，答案逐题对题面/原文复核全对；范文实数 80 词。
- 验算：51,79−48,21=3,58、和=100；R$1.743−122=1.621、122/1.621≈7,5%；
  35,95→12,99≈−63%；192+63=255；Mega 概率 1/50.063.860；1 月 수업일 20 일。
- 日期星期 date -d（America/Sao_Paulo）全核：1/4 周一…1/10 周日、1/11、1/18、
  2/1 周一、3/19 周五、12/29 周二、12/31 周四、1/1 周五，与正文一致。
- 事实与 trend-pt 来源逐条对齐；承诺兑现：P7 读者园地披露 VOL.10 最佳作
  文未到、承诺顺延 VOL.12，下期预告（VOL.12/13 日期）无误。

## 机械门（自跑）
- occlusion_audit：0 flags（selftest 6/6），NEW vs core 0。
- boxtitle_check：20 titles，0 DEFECT。spill_sweep：31 boxes，0 SPILL。
- p8 compare：CLEAN，150/150 noted，missing=[] extra=0 keydiff=[]。
- freeze diff：added CJK 3,622 = 韩语讲解层；added Latin 281 = 韩字边界
  reflow 碎片（changed-line 集与 pt-en 相同，已裁定口径）。
- pdftotext print = web = 53,784 B，cmp 逐字节一致；两 PDF 均 8 页
  1462.5×2025 pt；pdffonts 仅 Newsreader/UnifrakturMaguntia/Noto Serif·Sans
  CJK KR，无 SC/TC/JP，emb/sub/uni 全 yes；无豆腐/溢出/重叠/压页脚。
- TO-FILL 14 处与 KIT 清单一致，text/print/web 均 14/14（设计内，不阻塞）。

## 四 SHA 复核（与派单/KIT 一致）
- text c1e9164d…217c63 / 53,326 B
- print f867ada1…a5c2b / 754,540 B
- web d3021565…6d61 / 700,367 B
- ABSTRACT 840a3234…e5c / 453 B
- 核心 text 4cbf72c8…f71d 复算一致。

结论：FINAL，零问题。
