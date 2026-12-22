# proofread-round1 — 2026-w53-zh-cn-fr（builder 自校）

范围：.text.md 全文精读（法语行逐行）、150 题逐题对题面/原文/图表
复算、8 张 cards 逐版看图、机械门全跑。未自认证 FINAL，待独立校对。

## 发现与修复（3 类，均已整期重渲染复检）

1. HEAD TOO WIDE ×12：A 栏头「Lisez et choisissez」→「Lire,
   choisir」（P2–P6 五处）；B「Complétez avec le mot」→「Insérez
   le mot」（五处）；P5 C「Horaires et chiffres」→「Heures,
   chiffres」；P8 D「Lisez et répondez」→「Lire, répondre」。
   修后 run.py 零警告，TOTAL 150。
2. occlusion LINEX ×1（P3）：法语词注 5 行把特稿末行「一起看。」
   推到练习分隔线（y1608）上。词注缩短（gala / bloquer la
   chambre / clore）回 4 行，复审 0 flags。
3. 栏头法语：文化/体育/青年小日历副题「Dates culture/sport/
   jeunesse」→「Agenda culture/sport/jeunesse」。

## 全量自校（无问题项）

- 冻结：freeze baseline 8/8；diff --strict-cjk 新增 CJK 89 字全为
  家具配对串 + 同文重分段（逐串裁定见 KIT），核心正文/题面/图表
  逐字未动；金句 8 条逐字、来源页码 (p. 1–6) 正确；TOC 页码 2–8 齐。
- 150 题：编号连续、key 与核心全一致（p8 compare CLEAN 150/150、
  keydiff=[]，note-set 150/150）；matching/cloze 题干中文冻结；
  算术 430+487=917、337−325=12、337−316=21、Q91 界 100、
  2+4+3=9、35 天、9 天、范文 126 字均复核。
- TO-FILL-1..7 与核心逐条等值同序（text.md 计数 2/1/1/1/1/1/1），
  未预写任何结果；读者园地披露与顺延 VOL.11 保留。
- 日期星期 date -d（Asia/Shanghai）11 个日期全对（见 KIT）。
- 讲解层：全法语原生撰写，残留英文家具扫（text.md）零命中
  （Photo/CC0 署名照核心惯例保留）；gloss 词均在正文出现；
  平台名/口径/限定半句保留（Tongcheng sur un mois、Meituan sur
  un an、plus de +225 %、environ +10 %、vers le 17 déc.）；
  拼音 shàitú 晒图声调全，旧串 shàitu 源/text/PDF 三处零残留。
- .text.md 内部语义 grep：standalone serif/sans 行、色值、字体名、
  构建日志碎片均为 0（句中法语介词 sans 3 处非字体 token）。
- 几何/样式：occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL、
  style_check rc=0（P8 min 9.98pt）、pdf_edge_scan 0 TOUCH/0 NEAR；
  8 卡目检无溢出/重叠/压页脚，CJK↔Latin 接缝无粘连，SC 面字体
  pdffonts 核验无 TC/JP/KR 面。
- PDF：print/web pdftotext 逐字节一致（各 52,428 B）；渲染差均值
  0.000406 ≤0.0005；P8 末行 baseline 2539.1px（1904.3pt）未侵页脚。

## 保留项

- freeze diff rc=1（strict-cjk 新增 89）为家具配对串裁定接受，
  同 zh-cn 家族先例，非新目标语正文。
- P1 渲染差 0.001609 为大图降尺寸效应（核心同类），均值达标，
  q80 保留。
