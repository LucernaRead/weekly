FINAL — 2026-w52-ja-pt (VOL.9) 独立校对 round4

新派怀疑视角整轮全量校对（非只看修复点）：SOP/AGENTS/brief/KIT/round3
已读；8 卡逐张目检 + print/web PDF + 葡语层逐条对日语核心源码 diff
（范围/分母/情态/总数/月份/期限、優勝/風物詩/冬至/男女范围/品目/
までに、金句/E tu?/接续短串、添加核心外事实）；150 题逐题核键与注。

## 前轮 1 项修复复验：通过
P8 注147「Se te atrasares, não chega no dia de Ano Novo」tu 形，
卡面可见；全版 você/seu/sua、巴西词（celular/ônibus/tela/banheiro 等）、
estar+gerund 扫描 0，欧葡 tu 一致（aprende/Pratica já/Lê/Escreve/
envia-as/E tu?/teu/Fala de ti/procura/faz/completa/constrói/traduz）。

## 全量核查干净
- 四 SHA 复算与派单/KIT round3 节一致：text 1474759e…edfb 38,769B、
  print 9408c33e…f753 709,869B、web q80 34f33822…656c 1,352,383B、
  ABSTRACT ac1b78b4…dff 344B。TO-FILL 5（M-1 冠军/红白曲目/花滑/
  駅伝/天皇杯），无编造；年度汉字「嵐」、红白 21+21+特别2、
  Q31 键 A=42 版面核实；日期星期 date -d（Asia/Tokyo）逐一吻合。
- 150 键逐题复核：与冻结核心逐键相同，仅 137–140 葡语翻译键
  （译文正确）与 150 开放题注异；编号连续，算术核
  （45,473/218,570=20,8%、≈2,7 倍、1,328万=13,28 milhões、
  193.8亿=19,38 mil milhões）；p8 compare 自跑 CLEAN 150/150、
  note-set 相等、keydiff=[137,138,139,140]。
- 机械门自跑：freeze diff --strict-cjk PASS（added CJK=0/页，
  added Latin 407 对 KIT）；occlusion 0 flags/0 new（selftest OK）；
  boxtitle 35 题/443 行 0 DEFECT/OBSERVE/marginal；spill 35 盒
  0 SPILL（115 OBSERVE）。
- pdftotext print=web 逐字节同（53,542B）；两 PDF 8 页
  1462.5x2025pt；pdffonts 仅 Noto Sans/Serif CJK JP 面 +
  Newsreader + UnifrakturMaguntia，无 SC 面。
- text.md 首行刊名 Semanário Japonês/VOL.9/主题齐，页眉页脚葡语
  （SEMANÁRIO JAPONÊS VOL.9、Página N de 8），无英文 stub；
  ABSTRACT 单行葡语、无 ASCII 双引号、tu 形 aprende。
- 8 卡目检：徽章/页脚对图、右缘无触边、CJK↔Latin 交界无粘连、
  无孤标点、VOL.9/VOL.10 无断行、图注与图相符。

## 结论
整轮零问题，FINAL。未 insert/commit/push，未改任何源文件。
