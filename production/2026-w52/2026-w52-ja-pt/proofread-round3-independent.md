NOT FINAL — 2026-w52-ja-pt (VOL.9) 独立校对 round3

新派怀疑视角全量校对（非只看修复点）：SOP/AGENTS/brief/KIT/round2 已读；
8 卡逐张目检 + print/web PDF 文本 + 葡语层逐条对日语核心（范围/分母/
情态/总数/月份/期限锚点、金句/E tu?/盒标题/指令、tu 人称全版）；
150 题逐题对题面/文章/图表复核键与注。

## 问题 1 条

1. P8 注147 人称与全版欧葡 tu 不一致。
   原文："147. B — Se atrasar, não chega no dia de Ano Novo"
   应改："Se te atrasares, não chega no dia de Ano Novo"
   证据：atrasar 为 você/三单将来虚拟式；全版其余第二人称均为 tu
   （ABSTRACT aprende、Pratica já、Lê、Escreve/envia-as、E tu?/teu、
   Fala de ti、procura o teu número、faz、completa/constrói/traduz、
   注19 Envia o cartão、P3 Se escolhesses…para o teu ano）。
   核心注147「寄晚了元旦到不了」主语即读者本人，须 tu 形。

## 前轮 8 条修复复验：全部通过

優勝 título de campeão（P4 注盒）；風物詩 a cena típica da estação
（P3 注盒，与注45 一致）；来信披露五件齐（exemplo/não real/cartas
verdadeiras/melhor redação anterior/VOL.10 不断行/新主题，P7 卡目检）；
注96 "Até abril de 2027, inclusive, já se conhecem 4.144 artigos
com subida de preços"（品目+inclusive 齐）；冬至 solstício de inverno
全版无裸残留（P2 副题/P7 桥/注12,13,17,18,114,138 grep 全带 inverno）；
注58 campeões individuais masculinos e femininos；注50/53 58 escolas
em cada categoria, masculina e feminina；注100 postais de Ano Novo。

## 其余全量核查干净

- 四 SHA 复算与派单/KIT 一致：text 1474759e…edfb 38,769B、print
  c9137b54…ac3 709,865B、web q80 c76d7997…009 1,352,371B、
  ABSTRACT ac1b78b4…dff 344B。TO-FILL 5（M-1 冠军/红白曲目/花滑/
  駅伝/天皇杯），无编造填充；年度汉字「嵐」、红白 21+21+特别2、
  Q31 键 A=42 均在版面核实。
- 150 键逐题复核无误（编号连续；45,473/218,570=20,8%、
  45,473/17,076≈2,7 倍、1,328万=13,28 milhões、
  193.8亿=19,38 mil milhões）；p8 compare 自跑 CLEAN 150/150、
  keydiff=[137,138,139,140]（葡语翻译键，译文正确）。
- 机械门自跑：freeze diff --strict-cjk PASS（added CJK=0/页，
  added Latin 407）；occlusion 0 flags/0 new（selftest OK）；
  boxtitle 35 题/443 行 0 DEFECT/OBSERVE/marginal；spill 35 盒
  0 SPILL（115 OBSERVE）。
- pdftotext print=web 逐字节同（raw 53,537B、layout 110,426B）；
  两 PDF 8 页 1462.5x2025pt；pdffonts 仅 Noto Sans/Serif CJK JP 面
  + Newsreader + UnifrakturMaguntia，无 SC 面。
- text.md 首行刊名/VOL.9/主题齐，页眉页脚葡语（SEMANÁRIO JAPONÊS
  VOL.9、Página N de 8）；ABSTRACT 单行葡语、无 ASCII 双引号、
  tu 形 aprende、主题与核心口径一致。
- 8 卡目检：徽章/页脚对图、右缘无触边、交界无粘连、无孤标点、
  VOL.9/VOL.10 无断行、图注与图相符；日期星期 date -d
  （Asia/Tokyo）逐一吻合（12/20 日…12/31 木、1/2 土、1/3 日）。

## 结论

修注147 人称一处、重渲后须再一轮全量零问题才 FINAL。
未 insert/commit/push，未改任何源文件。
