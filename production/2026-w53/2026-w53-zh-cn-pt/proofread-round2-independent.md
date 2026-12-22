FINAL

# proofread-round2-independent — 2026-w53-zh-cn-pt 独立校对（整轮零问题）

对象：简体中文目标正文（core-zh-cn 冻结）+ 欧洲葡萄牙语讲解层。
方法：怀疑视角全量校对——8 卡逐版目检、讲解层逐项对核心英文、
150 条简析逐条对核心、机械门全部自跑（scratch：
hidden_files/w53/scratch-proof-zh-cn-pt/，QC 目录 qc/ 无抽帧残留）。
未改版文件、未发布。

## 四 SHA 复算（与 KIT 逐字一致）

- text 2026-w53-zh-cn-pt.text.md：53,263 B
  fb2c0071771b70455067c9df0a0ec1bdea4902425396ac4ca214d2bab86631e4
- print Lucerna-VOL10-zh-cn-pt.pdf：897,541 B
  ed1c914548d5bf5b63482364a4096c05801ba01bacda6e616277bd32f1625a9b
- web Lucerna-VOL10-zh-cn-pt-web.pdf：735,125 B
  4d2ec951f1acccd9d5af4d167a46d32f36eb12e0176207d64e1f5e854a4622f2
- ABSTRACT.txt：483 B
  5b080aa13379356883da0ba5b52b87662a916aa10c134e55873436197e28a582
  （葡语单行、无 ASCII 双引号；主题/分级/150 题齐全）

## 冻结零漂移（freeze 自跑）

- freeze baseline：核心 8/8 SVG 逐字节复现，核心 SVG 未被改动。
- freeze diff --strict-cjk：rc=1，新增 CJK excess 共 107 字
  （P1 16 + P2–P8 各 13），逐字分解全为家具配对串字符：
  每页页脚「　简体中文正文　葡萄牙语讲解」（13 字 excess，
  含文×2、U+3000×1），P1 另加徽章「简体中文正文　葡萄牙语讲解」
  的葡/萄/牙各 1（核心徽章「简体中文正文　英语讲解」相抵其余）。
- 含 CJK 的 added 串逐串裁定：家具串 9 条（8 页脚 + P1 徽章）；
  其余全为同文重分段——P1「拼假」（核心 拼+假）、
  P3「跨年夜看晚会，一起倒」+「数。」（= 核心整串）、
  P5「晒」+「图」（= 核心「晒图」）、P7 教学段 26 串重排。
  added 与 removed 含 CJK 串的字符多重集逐页相消，净差仅家具串
  与被葡语家具替换的「第/版／共/版」（Página N de 8）及 P1「英」、
  P7 讲解段一处「，」（爱你老己，→ 爱你老己 + 葡语注）。
  无新目标语正文，题面/选项/范文/图表标签/键未动。
- 本版 scratch 副本重跑构建，8/8 SVG 与交付版逐字节相同。
- assets 8 件与核心逐字节相同；svglib.py 与核心逐字节相同。

## 讲解层（全欧洲葡萄牙语，tu 人称一致）

- 逐页 added 拉丁串与核心 removed 英文串全量对照：讲解全葡语，
  无核心英文讲解残留（英文残留 grep：仅 dez./jan. 葡语缩写；
  拉丁词表全量扫描仅 Level/Photo: 署名行照 W52 zh-cn-pt 先例保留，
  其余为专名 Token/Genshin Impact/Chengdu 与拼音）。
- EP 形核对：comboio、portagens、espetáculos、caráter、secção、
  equipa 类无巴葡形（você/ônibus/trem/celular/equipe 等 grep 0）；
  tu 形全版一致（Experimenta/Lê/Completa/Liga/Diz/Escreve/
  Partilhas/Vais/o teu/ama-te 等）。
- 限定词逐项不丢，含来源行类限定半句：mais de 225%/70 filmes/
  mil milhões、cerca de 10%、até 17 de dezembro、a partir de
  24 de dezembro（328 yuans）、face ao mês/ano anterior、
  por volta de 17 de dezembro（P6 图注 Tongcheng 来源行全句）、
  calendário oficial da CBA（P4 赛程注全句：Jogos a confirmar
  pelo calendário oficial da CBA. Os resultados são preenchidos
  depois dos jogos, nunca adivinhados.）、31 edições já realizadas
  até 2026 / 2027 é a 32.ª、75 em 100 planeiam、平台名
  Tongcheng/Meituan/CCTV 逐处保留。
- 拼音 shàitú 晒图带调：讲解层 1 处（P5 Notas），核心缺调形
  shàitu 在本版 text.md/content56.py/SVG 中 0 处；其余拼音照核心。
- 词注词逐页均真实出现在本版正文；P7 金句 8 条与本期文章逐字
  一致、页码标注（p.1/2/3/4/5/6/6/1）正确；诊所 4 条限定齐全
  （três dias de 1 a 3 / não é o fluxo / bases diferentes não se
  comparam diretamente / espera pelo anúncio oficial）。

## 答案三方 150/150

- p8 compare：CLEAN，noted 150/150，missing=[] extra_count=0
  uncertain=[] keydiff=[]（P8 note-set 与核心相等）。
- scratch 副本 dump REG：本版与核心 page/level/type/key 逐题
  150/150 相同（A2 59/B1 65/B2 26；P1 10、P2–P6 各 18、P7 12、
  P8 38；完成句子 69/单选 49/词汇配对 20/完形 11/写作 1，
  范文 126 字）；REG 键 vs P8 印刷键除 Q150 开放题印刷 ✓
  （核心同）外 149/149 逐字相同。
- 算术复核：430+487=917、2+4+3=9、337−325=12、337−316=21
  个百分点、325 对「超过225%」高不到 100 点、75/100 计划
  零点前到达，简析口径无误。

## 机械门自跑（全绿）

- occlusion_audit（selftest 通过）：0 flags，NEW vs core 0。
- boxtitle_check：62 titles、684 body lines，0 DEFECT / 0 OBSERVE /
  0 marginal。
- spill_sweep：39 boxes，0 SPILL（147 OBSERVE 为邻框文本）。
- pdf_edge_scan：8 页 0 TOUCH / 0 NEAR（四边最小距 ≥53.6pt）。
- style_check：8 页，纸色 #fbfaf6 在，VOL.4/VOL.5 计数 0，
  badges 135（A2 53/B1 59/B2 23）fill 全对、无非拉丁徽章字；
  palette 外色值 10 个与核心逐一相同（图表色继承，非新增）；
  P8 最小字号 9.98pt（≥9.75pt 下限）。
- pdfinfo：print/web 均 8 页 1462.5×2025pt；pdftotext print=web
  逐字节一致，各 52,594 B（文字层合格）。

## CJK 字体面

- pdffonts print：NotoSerifCJKsc / NotoSansCJKsc + Newsreader16pt +
  UnifrakturMaguntia；web：LucernaNotoSerifCJKSC /
  LucernaNotoSansCJKSC + LucernaNewsreader +
  LucernaUnifrakturMaguntia。无 TC/JP/KR 面。
- SVG 全量节点核：font-family 仅 Newsreader / Noto Serif CJK SC /
  Noto Sans CJK SC / UnifrakturMaguntia；含汉字节点 0 个落在
  非 SC 面，汉字不上拉丁面；CJK↔Latin 接缝目检无粘连/豆腐块。

## TO-FILL / .text.md / excerpt / 日期

- TO-FILL 7 项与核心等值同序（text.md 出现序 1,2,3,4,5,6,1,7，
  TO-FILL-1 两处、余各一处），中文上下文与到期日逐字同核心
  （diff 仅「To be filled→A completar」与 P7 编辑注葡译），
  未预写任何待填结果。
- .text.md 内部语义全类 grep 0：serif/sans 独立行、色值、字体名、
  saved,、exercises so far、TOTAL exercises、MODEL words、flow[、
  SOP/proofread/lint/scratch、wrap 字面、TODO/FIXME/placeholder
  全 0（仅 TO-FILL 字面标记本身）；连续重复行 0。
- excerpt 与已发布 donor zh-cn-de / zh-cn-it frontmatter 逐字一致
  （「12月31日星期四是跨年夜，……部分车次上午就售罄了。」），
  两 donor exercises 均为 150。
- 日期星期 date -d（Asia/Shanghai）复核 11 个：2026-12-17 周四、
  12-21 周一、12-26 周六、12-28 周一、12-31 周四、2027-01-01
  周五、01-02 周六、01-03 周日、01-04 周一、01-05 周二、
  02-06 周六，与版面一致。

## 8 卡目检

P1–P8 逐张看图：无溢出/重叠/压页脚，栏头葡语副题
（Primeira página/Vida/Cultura/Desporto/Jovens/Leitura
aprofundada/Palavras/Teste e respostas）与家具
（徽章、Página N de 8、Notas｜）照 W52 同版先例；7 图图注与
图面相符、Photo: CC0 署名齐全；P4 赛程含 1月2日 4 场，
P6 图表「全部出发」轮廓条 + 延伸段 + 超过225% 注明实际更高；
P8 答案栏完整、末行不侵页脚。

## 结论

整轮全量校对零问题，FINAL。保留项（非问题）：Level 徽章与
Photo: 署名行英文照 W52 pt 先例；Token/Chengdu/Genshin Impact
专名同形；P7「ipsis verbis」拉丁短语作金句副题。
