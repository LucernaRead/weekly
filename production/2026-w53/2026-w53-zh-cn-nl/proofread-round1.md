# VOL.10 2026-w53-zh-cn-nl builder 自校 round1

日期：2026-12-21。范围：SOP 全文、fan-out brief、核心 KIT（含
round6 FINAL 与四 SHA 复算）、tables 家具串；.text.md 荷兰语讲解层
逐行精读 + 英文残留 grep；150 题键与简析对核心（p8 compare）；
日期星期 date -d（Asia/Shanghai）复核；机械门全跑；cards 8 张逐张
看图（含简体字形目检）。只自校，未自认证 FINAL，待独立校对。

## 发现与修复（4 项，均整期重渲复检）

1. HEAD TOO WIDE ×2：P7 B2 栏头「Momentopname」→「Jaarbeeld」；
   P8 D 栏头「Lees en antwoord」→「Lees & antw.」（量宽 382.9 <
   栏宽 422.5）。重跑 run.py 零警告。
2. boxtitle DEFECT ×1：P5 框题「这一周的高频词　Woorden van de
   week」右溢 +24.5px → 副题「Topwoorden」。复跑 0 DEFECT。
3. P1 badge 遮挡：tables badge 串长（14px 宽 959px，右端 x=1047）
   被报头蛾图（x 927–1023）压住中段。串逐字保留，字号 14→12px
   （右端 x=910，避开蛾图）；终渲 P1 卡目检 badge 全串可见。
4. P7 金句注措辞：「Heet aan beide uiteinden」不自然 →
   「Warm aan beide kanten, noord en zuid. (blz. 1)」。

## 已知缺陷修正（协调员裁定，非自校新发现）

P5 词注拼音 shàitu → shàitú（图第二声），map 内 in-map 修正；
全版旧串 0 处、新串恰 1 处（content56.py:23）；核心源与冻结
中文未动。

## 全量自校（无问题项）

- 150 题：编号连续，p8 compare CLEAN 150/150、keydiff=[]（无翻译
  题，键与核心全一致）；简析逐项保留平台/口径/限定词；算术复核
  430+487=917、337−325=12、337−316=21、Q91 界 100、2+4+3=9、
  贺岁档 35 天、春节假 9 天、范文 126 字。
- 荷兰语：de/het、动词位置、介词原生；日期 31 dec / 1-3 jan，
  时间 19.30 uur，千分位 43.000，小数逗号 1,25 miljoen；
  「er is geen eenduidig antwoord」桥句在 P8 F；英文残留 grep
  （Fill in/Match the/New Year/Dec /Jan /Photo:/Notes/English）
  text.md 零命中；gloss 词逐词计数均在正文。
- 冻结：freeze baseline 8/8；freeze diff 新增 CJK 仅 7 个 U+3000
  家具分隔符，无汉字新增；map 汉字变化仅 badge/footer/page 三条
  家具串（tables 逐字）；简体正文逐字未动（shàitú 调号除外）。
- 机械门：occlusion 0 flags；boxtitle 62/669 0 DEFECT；spill 39
  boxes 0 SPILL；style rc=0（P8 min 9.98pt）；edge 8 页 0 TOUCH /
  0 NEAR；pdftotext print=web 逐字节一致各 51,310 B；pdffonts
  SC 面仅核心层、无 TC/JP/KR；渲染差均值 0.000435。
- 8 卡目检：无溢出/重叠/压页脚；简体字形 SC 面（这/国/时/车/门）
  无错字形；图注与图面相符、CC0 署名齐；P4 赛程、P6 图表核对。
- TO-FILL-1 至 7 与核心等值同序（1 两处、其余各一处），未预写；
  红线：无中国国内政治/国际政治，简繁独立，读者面无内部标签。

结论：自校一轮完成，4 项修复成立、全门绿。未自认证 FINAL，
待独立校对从头整轮零问题。
