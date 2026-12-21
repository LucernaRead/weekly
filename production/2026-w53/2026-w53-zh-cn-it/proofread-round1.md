# proofread-round1 — 2026-w53-zh-cn-it（builder 自校）

日期：2026-12-21。范围：SOP 全文、fan-out brief、核心 KIT（含 round6
FINAL 与 TO-FILL）、zh-cn-de 同家族版、tables.py furniture it/zh-cn；
.text.md 全文精读、150 题逐题对题面/原文/图表复算、8 张 cards 逐版
看图、机械门全跑。未自认证 FINAL，待独立校对。

## 发现与修复（2 项，均已整期重渲染复检）

1. HEAD TOO WIDE ×6：B 栏头「B　词语填空　Completa con la parola」
   447.3px > 栏宽 422.5（P2–P6 五处）改「Inserisci la parola」
   （384.1px）；P8「D　读一读，答一答　Leggi e rispondi」改
   「Leggi, rispondi」。修后 run.py 零警告。
2. occlusion LINEX ×1（P3）：意大利语词注 5 行（核心 4 行）把特稿
   末行「一起看。」推到练习分隔线（y1608）上。词注缩短
   （galà / prenotare la stanza / chiudere）回 4 行，复审 0 flags。

## 全量自校（无问题项）

- 冻结：freeze baseline 8/8；diff --strict-cjk 新增 CJK 107 字全为
  家具配对串 + 同文重分段（逐串裁定见 KIT），核心正文/题面/图表
  逐字未动；金句 8 条逐字、页码标注正确。
- 150 题：编号连续、key 与核心全一致（p8 compare CLEAN 150/150、
  keydiff=[]）；算术 430+487=917、337−325=12、337−316=21、
  Q91 界 100、2+4+3=9、35 天、9 天、范文 126 字均复核。
- TO-FILL-1..7 与核心逐条等值同序（text.md 计数 2/1/1/1/1/1/1），
  未预写任何结果；读者园地披露与顺延 VOL.11 保留。
- 日期星期 date -d（Asia/Shanghai）11 个日期全对（见 KIT）。
- 讲解层：全意大利语，残留英文扫（text.md）零命中（Photo/CC0 署名
  照核心惯例保留）；gloss 词均在正文出现；平台名/口径/限定词保留；
  汉字仅正文与冻结引用，讲解层无残留；CJK↔Latin 接缝目检无粘连。
- 几何：occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL、
  style_check rc=0、pdf_edge_scan 0 TOUCH/0 NEAR；8 卡无溢出/重叠/
  压页脚，图注出处与图相符，读者面无内部语义。
- PDF：print/web 8 页，pdftotext 逐字节一致（51,736 B）；pdffonts
  SC 面 + Newsreader + UnifrakturMaguntia，全部 embedded/subset；
  渲染差均值 0.000435 ≤0.0005；P8 答案 9.975pt、末行 baseline
  2475.7px 未侵页脚带。
- 红线：目标中国不碰国内政治，讲解层未引入政治内容；简繁独立。

## 保留项

- 家具保留中文配对串（徽章/页脚），照 zh-cn-de 家族与 W52 zh-cn-it
  先例，tables 意大利语串并列印出，KIT 已记录。
- Photo: 署名行保留英文格式（核心惯例，授权小字）。
