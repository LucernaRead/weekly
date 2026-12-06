# WEEKLY-KIT — La Lucerna VOL.7 · IT 扩散 B 组 · 读者葡萄牙语 · 2026-W50

Edition：`2026-w50-it-pt`（目标语 it，读者母语 pt）。
刊期：2026-12-07–2026-12-13。VOL.7。
核心：`production/2026-w50/core-it/`（填数前 round8 零问题定稿，
2026-12-05 10:09 UTC；build 16，fix9 + fix10 已落地）。
核心指纹（本轮核验时实测，未动）：
print `La-Lucerna-VOL7.pdf` 12,066,379 B，sha256
`0b566ad7d79ce468e81597f625bd155950bc10dddaafdf5cd9406666d8e4cfd1`；
web `La-Lucerna-VOL7-web.pdf` 1,067,157 B，sha256
`719354c1ad005ba953ad40637ebacd26b686498f67f8beb1fb918b44d547a41c`；
text `2026-w50-it.text.md`（核心目录内同名文件）44,032 B，1658 行，sha256
`90914e8432e379ddd32433da255cea74787aeeebf5c0c1f700464c9706f6b622`。
意大利语正文、数字、事实与答案键全部冻结自核心——只把讲解层按葡萄牙语原生重写
（简繁中文版各自原生，绝不互译；本版与 zh-cn/zh-tw 版无任何互译关系）。

制作：`hidden_files/w50/scratch-it-fanout-B/`（map_it.py +
apply_fanout_it.py + export_it_B.py + adjudicate_it_B.py +
run_gates_it_B.py + render_one.sh，W50 IT 扩散 B 组机具）。
上一任接续员于 2026-12-02 04:59 被取消时已完成本版构建与渲染
（content 04:47，print PDF 04:52，web PDF 04:53，text.md 04:55）；
本轮接续完成渲染核查、全部机械门禁独立重跑、目检裁定与 KIT。
本版 render.py 为 es-pt 式 print + webpdf 双出（核心 render.py 只出
print，不可直接套用）；content*.py 的 OUT 已重定向到本版目录；
svglib `_D5_READER="latin"`。

## 交付物

- Print PDF：`La-Lucerna-VOL7-it-pt.pdf`，963,821 B，8 页，sha256
  `c588b0d976d4df653ef7933d0e37a15980584ba74feaf0f399c19ef213b5b97e`（瘦身后
  2026-12-05 17:18 UTC 重渲染；此前 12,076,084 B，`f50848ef…`）。
- Web PDF：`La-Lucerna-VOL7-it-pt-web.pdf`，925,685 B，8 页，sha256
  `40d60e65098af8053d19c9e7de77f5e551367cf74b69c24a50a74c38178c1135`（瘦身后
  2026-12-05 17:19 UTC 重渲染；此前 1,076,681 B，`b07703a1…`）。
- Text：`2026-w50-it-pt.text.md`，45,195 B，1323 行，sha256
  `951e1820fdedb16bf8542d655ce52cfea53cbbd88a70a3970141925286bfd375`
  （瘦身前后逐字节相同；此前 fix9+fix10 同步后 45,195 B，`951e1820…`）
  （含 RISPOSTE 附录 1–150；登记表页分布 {1:10, 2:18, 3:18, 4:18,
  5:18, 6:18, 7:12, 8:38}，与核心一致）。
- Cards：`cards/` P1–P8 PNG 1950×2700，共 6,755,996 B（瘦身后重渲染；
  此前 7,005,189 B）。
- ABSTRACT.txt：葡萄牙语单行，无 ASCII 双引号。
- 练习 150 题：A2 47 / B1 70 / B2 33；model words 91。
- TO-FILL 7 处原样保留（见下文“TO-FILL 7 处”一节）。
- SVG sha256（瘦身后重渲染门禁实测，见
  `scratch-it-pt-ko-it-slim4/gates-pt.json`；仅 p6 与同步前逐字节相同，
  其余 7 张因内嵌图重压而变——p6 无图故未变）：p1
  `189afe9af1aa959494063670207a4dabd9c2951d76bc1d9d68b3f89e243c3e5f`、
  p2 `89c1166b4967dcf943dc952ebe77c068e5b354b86ba264b9b22f8b827afdc6fa`、
  p3 `729e4146f7116b2736e2a814a7a4a68d3096e4e68c665c3a3d15100b9c6af301`、
  p4 `04b671cbd2bb32948f324c2e9bf2ecbae4e146cb6586af5a583e73a7048070c3`、
  p5 `d4bea5ff707bfa154c1294cd78021d2a32ff593f018936e54325fb70fa1cbb2e`、
  p6 `4d79f6c8bc945ed11b1b8d9188a92d21dd4479d56e7d3e9d72dc9b295509a76e`、
  p7 `39f403bf39da10bb90ed77fcda94fb889267083963c5692487c2a6fed7f20f82`、
  p8 `ad79077a0b5a89f38ba738d266891fdf0c63f4b556c523acfed8eca9976f7421`。

## 制作经过

- 渲染核查（本轮）：上一任 render-pt.log 显示 render.py rc=0，
  8 页全出，web 文字层 45,610 B，锁已释放。本轮核对：8 个 SVG
  时间戳 04:48:01–04:48:25 均早于 print PDF 04:52:26 与 web PDF
  04:53:46；两 PDF 均为 8 页；SHA 与门禁实测一致；无需补渲染，
  未取渲染锁。
- .text.md 由 export_it_B.py 从本版 content 源码导出（stub
  bslib4 记录渲染串；未直接 import content*.py）：
  44,857 B，150 题，660 个记录串。
- 门禁全部独立重跑（本轮，gates-rerun-20261202.log；
  gates-pt.json），结果见下节。上一任的 gates-pt.json 与本轮重跑
  逐项一致（PDF SHA、门禁结论均相同）。
- **Fix1（2026-12-02，见下文“Fix1 已修”）**：只改两项——
  content34.py:105 与 content8.py:62 两处 Riordina 键恢复意大利语
  原文、content12/34/8 三处 match_set 指引缩短为 `Associa palavras`
  （另同步修正 map_it.py 里该指引的映射条目，使 adjudicate 仍能反向
  还原核心；注解译文未动）。改后重建 SVG（run.py rc=0，150 题分布
  不变）、重导 .text.md（44,811 B，150 题，660 串）、持锁重渲染
  （render-pt-fix1.log：token it-pt-nl-fix1-2026-12-02T07:20:20Z，
  render.py rc=0，8 页全出，web 文字层 45,567 B，锁已释放），
  全部机械门禁重跑（gates-pt-fix1.log，见“门禁结果”）。
- **Fix1b（2026-12-02，round1 后修复，见 FIX1-LOG.md “FIX1b”一节）**：
  只改 round1 的 3 项——P1 IN BREVE MANOVRA 条译葡语
  （content12.py:135）、P5 E TU? 征集句译葡语（content56.py:48）、
  P1 IN BREVE 盒内 `ore 18` → `às 18h` 与三处 `(Pagina)` → `(Página)`
  （content12.py:133–134）；map_it.py TR["pt"] 同步补 4 条整句映射。
  改后持锁重渲染（render-pt-fix1b.log：token
  it-pt-fix1-2026-12-02T10:15:14Z，run.py/render.py 均 rc=0，8 页全出，
  锁已释放）、重导 .text.md（44,824 B，150 题，660 串），
  全部机械门禁重跑（gates-pt-fix1b.log，见“门禁结果”）。

## 门禁结果（slim #5 + round4 实测，2026-12-05 17:28–17:51 UTC；瘦身门禁见
`scratch-it-pt-ko-it-slim4/run-gates-it-pt-slim4.py` /
`run-pdf-gates-it-pt-slim4.py`，round4 独立重跑见
`scratch-it-pt-ko-it-round3-1/run-gates-it-pt-r4.py` /
`run-pdf-gates-it-pt-r4.py`；旧 fix1b 数值见括号内；详见下方“瘦身记录”）

- `freeze.py baseline`（核心自复现，freeze-baseline-core-fix1b）：
  **8/8 SVG byte-identical**（核心 SVG 跑后复核未动；核心 print/web 指纹与上节一致）。
- `freeze.py diff` 核心 vs 本版（gates-pt-fix1b.json）：**rc=0**；
  新增 CJK 36 字，全为 U+3000（家具分隔符）；新增 Latin 串 **297 条**
  （fix1b 后 296 条，+1 条为 fix9/10 新增句所致；fix1 后 292 条），
  均为葡语讲解层（工具按 CJK 版口径一律标 unexpected，属口径标注，
  本版读者语即拉丁语）；删除串同为意大利语讲解层。
- 冻结裁决 `adjudicate_it_B.py`：**PASS**（adjudicate-pt-fix1b.log，
  map 同步补 4 条整句映射后重跑；初跑 FAIL 恰在 fix1b 3 项处）。
- `p8.py compare` vs 核心：**CLEAN**，150/150 noted，missing=[]，
  extra=[]，keydiff=[150]（150 为 Scrittura 注解改向，
  与 it-ja 先例相同，信息性；45、134 已修回，见“Fix1 已修”）。
- `occlusion_audit.py`：自检 OK（6 类 planted 全触发，干净对照静默）；
  **0 flags，核心 0 flags，NEW vs core 0**。
- `boxtitle_check.py`：**0 DEFECT**，24 titles，209 body lines
  （fix1b 后 208 body lines；boxtitle-pt-fix1b/）。
- `spill_sweep.py`：**0 SPILL**，29 boxes，63 candidates，63 OBSERVE
  （fix1b 后 62 candidates，62 OBSERVE；spill-pt-fix1b/）。
- Print/Web 文字层：各 8 页，各 **45,970 B，逐字节相同**（pdftotext；
  fix1b 后 45,580 B，fix1 后 45,567 B）。
- P8 最小字号：print 与 web 均为 **9.75pt**（PyMuPDF 实测，恰为下限，
  与核心同）。
- `.text.md` 答案：distinct 150，missing=[]，extra=[]。
- P8 简析逐项核对：150 条答案行逐条比对核心——键部仅 150 一处不同
  （Scrittura 注解改向，信息性）；注解部除 38 条动词范式/句型/算式
  注解（`essere: …`、`… al passato prossimo: …`、`Soggetto + verbo …`、
  `se + congiuntivo`、`35 − 33 = 2` 等）按 map 注释原样保留意大利语
  外，其余 111 条均已译为葡语，无漏译（另 1 条为 Q150 注解改向；
  38+111+1=150。此前 KIT 误写 112 条，现按 round1 §7 / FIX1-LOG 订正）。
  **38 条注解裁定（round1 §7，2026-12-02，备查）：不构成缺陷，原样保留。**
  理由：(1) 这些注解标注的是意大利语动词范式，不定式与时态名
  （`essere`、`passato prossimo`、`congiuntivo`、`Soggetto + verbo`）
  本身就是被学对象，译成葡语会失真；(2) 读者在 P7 刚学过这些意大利语术语，
  注解可读；(3) 150 条答案的键全部与核心一致（p8 compare CLEAN），
  其余 111 条注解已译葡语；(4) it-ja 的截断/清空做法会丢失教学信息，
  保留原样是更优的约定。（此前 KIT 写“请 round1 校对裁定”，现裁定已下，
  不再待定。）
- 目检（fix1b）：P1 IN BREVE 裁图（crop-pt-p1-inbreve-fix1b.png）三条全对、
  无溢出；P5 E TU? 裁图（crop-pt-p5-etvous-fix1b.png）新句两行、框内无溢出；
  fix1 的 P4/P8 裁图结论不变。
- 目检（slim #5 + round4）：瘦身后 8 卡逐张全尺寸目检通过（proofread-round4.md
  §7；P2 mercatino 水彩画无压块，7 张有图页在印刷尺寸下均清晰）；fix1b
  裁图结论不变。

## Fix1 已修（2026-12-02；原“待修问题”两项均已落地，门禁重跑见上节）

1. **P8 答案键被译（keydiff 45、134）——已修回**。只改两处键的
   源码行，不动 map 里的注解译文、不回译：
   - content34.py:105：`Santa Luzia é domingo, 13 de dezembro.` →
     `Santa Lucia è domenica 13 dicembre.`（与核心逐字节一致）；
     同句在 content34.py:70 的 Scegli 注解仍为葡语译文，未动。
   - content8.py:62：`O sorteio é em Belfast.` →
     `Il sorteggio è a Belfast.`（与核心逐字节一致）；
     同句在 content12.py:59 的 Completa 注解仍为葡语译文，未动。
   P8 印刷行实测已为意大利语原文（crop-pt-p8-q45/q134-fix1.png）；
   p8 compare keydiff 现只剩 [150]。
2. **P4/P8 配对题指引溢出跨栏（occlusion 2 × TEXTX）——已修回**。
   三处 match_set 指引（content12.py:269、content34.py:211、
   content8.py:86）由 `Associa palavras e definições` 缩短为
   `Associa palavras`（核心先例 `Abbina le parole` 的对译）；
   map_it.py 里该指引的映射条目同步改短，使 adjudicate 仍能反向
   还原核心。occlusion 重跑 0 flags；P4/P8 裁图目检无互压。
   Q150 的 keydiff 与 it-ja 先例相同，属 Scrittura 注解改向，
   信息性，未动。

3. **P1 IN BREVE MANOVRA 条目漏译（round1 R1-1）——已修回（fix1b）**。
   content12.py:135：`Dal 9 dicembre i lavori riprendono in commissione. (Pagina 6)` →
   `A partir de 9 de dezembro, os trabalhos recomeçam na comissão. (Página 6)`。
4. **P5 E TU? 征集句漏译（round1 R1-2）——已修回（fix1b）**。
   content56.py:48：`E tu? Quale giovane cantante ti piace di più? Scrivi due frasi in italiano.` →
   `E tu? De que jovem cantor gostas mais? Escreve duas frases em italiano.`。
5. **P1 IN BREVE 盒内意大利语残留（round1 R1-3）——已修回（fix1b）**。
   content12.py:133–134：SCALA 条 `ore 18` → `às 18h`，三处
   `(Pagina 3/5/6)` → `(Página 3/5/6)`。map_it.py TR["pt"] 同步补
   4 条整句映射（3–5 项），裁决重跑 PASS。P1/P5 裁图目检无溢出。

## TO-FILL 7 处（核心 KIT §7，填数前原样保留）

源码级计数与核心完全相同（披露句为冻结意大利语正文，一字未动），
共 5 项、7 处印刷标记：

1. Euro 2028 抽签分组（P1 `IL GIRONE (TO-FILL)` 栏头 + 段落）——
   抽签 12 月 6 日周日 18:00，贝尔法斯特。
2. Serie A 第 13 轮周一 30 日场次（P4 段落 + classifica 盒注）——
   Lecce–Atalanta 18:30、Cagliari–Milan 20:45。
3. Coppa Italia 16 强结果（P4 段落）——Inter–Genoa（12 月 1 日）、
   Como–Cremonese（12 月 2 日）、Juventus–Sassuolo（12 月 3 日）。
4. Torino Film Festival 获奖者（P3 段落）——闭幕 12 月 2 日，三项竞赛。
5. Sarà Sanremo 优胜者 + 23 Big（P5 段落）——12 月 11 日周五晚 Rai 1。
（注：P7 读者来信栏为编辑部示例，已按核心披露句译出葡语说明；
核心 KIT §5 第 5 项：无真实来信到达，绝不虚构。）

## 图片授权（assets/CREDITS.md，与核心逐字节相同）

7 幅入版图片全部明确公版，图说出处印在图下：

- stadio.jpg（P1）：罗马 Stadio Rondinella 老球场，PUBLIC DOMAIN。
- mercatino.jpg（P2）：Carl Wenzel Zajicek《Am Hof 圣诞市场》1908，
  PUBLIC DOMAIN。
- verdi.jpg（P3，VOL.7 新图）：Ferdinand Mulnier 绘 Giuseppe Verdi，
  约 1870，PUBLIC DOMAIN。
- nazionale1938.jpg（P4）：1938 年世界杯意大利国家队老照片，
  PUBLIC DOMAIN。
- mina1960.jpg（P5）：Mina 在 1960 年 Sanremo 音乐节，PUBLIC DOMAIN。
- manzoni.jpg（P7）：Francesco Hayez 绘 Alessandro Manzoni 肖像，
  PUBLIC DOMAIN。
- lettera.jpg（P8）：Johannes Vermeer《写信的女人与女仆》，
  PUBLIC DOMAIN。
- P6 图表为程序绘制（第 13 轮后官方积分，10 场已赛 8 场；数据来源
  印在页上）。未入版：ariosto/bruegel/castagne/chaplin/dante/
  lettrice/salute/tartufo/tennis/torrazzo.jpg 仅存于 `assets/`。

## 同步记录（it-sync-B，core-it fix8，2026-12-05 01:15–01:16 UTC）

- 改动仅一处：`content56.py:183`
  `Nel ranking stagionale l'Italia è 7ª con 9,214 punti.` →
  `… è 6ª con 9,214 punti.`；`content12.py` 的 `18.20` 三处一字未动。
  改后全版 `7ª` 零残留，`6ª` ×2（排名句 + 原有欧冠句）。源码改动
  由上一任员 2026-12-02 18:37 UTC 落地，本轮接续前独立重核无误。
- 渲染：取锁 `it-sync-B-pt`（约 01:14:56Z 取到）、`run.py` rc=0 /
  TOTAL 150、`render.py` + `export_it_B.py` rc=0；p1/p5/p6 三张 SVG
  变化（p1/p5 为 fix2 遗留改动首次渲染，p6 为本次同步），其余 5 张
  逐字节相同。
- 门禁（同步后全部独立重跑）：freeze baseline 8/8；freeze diff
  rc=0（见上）；adjudicate **PASS**；p8 extract 150/150、p8 compare
  **CLEAN**（keydiff=[150]）；occlusion **0 flags**；boxtitle
  **0 DEFECT**（24 titles，209 body lines）；spill **0 SPILL**
  （29 boxes，62 candidates，62 OBSERVE）；溢出扫查 0 flags；print/web
  文字层各 45,590 B 逐字节相同；P8 最小字号 9.75pt；`.text.md` 答案
  150 题。8 卡已逐张目检（P6 UEFA 框 `6ª` 在位，无溢出）。
- 新产物 SHA/尺寸见上文“交付物”；详见本版 `SYNC-LOG.md`。

## 同步记录（it-sync-C7a，6ª 复核，2026-12-05 01:49–01:51 UTC）

- 两次裁定经过：2026-12-02 16:26 裁定 6ª → 2026-12-05 01:30 一度误裁
  7ª → **2026-12-05 01:50 最终裁定 6ª 正确**（UEFA 官网 2026/27 赛季
  EPS 表：意大利 9,214 分第 6；「第 7」表是预先计入未授予奖励分的实时
  追踪器口径；框标题「追赶第 5」只与第 6 名自洽）。源码于 01:48:35
  （核心）/ 01:49:19（本版）被改回 6ª（mtime 实测）；本轮我未改源码。
- 现产物核验：print/web P6 均印 `6ª con 9,214`、`7ª` 0 命中；
  `freeze baseline 8/8`（6ª 源码重跑与 01:16 产物逐字节相同），**故未
  重渲染**；`18.20` 三处未动。01:30 改向期间排队的 7ª 渲染等待进程已在
  取锁前叫停，未动产物。
- 门禁（本轮全部独立重跑）：freeze baseline 8/8；freeze diff added
  `18.20` ×3 + `6ª` ×1、removed `17.30` ×3 + `7ª` ×1；adjudicate
  **PASS**；p8 extract 150/150、p8 compare **CLEAN**（keydiff=[150]）；
  occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL、sweep 0 flags；
  print/web 文字层各 45,590 B 逐字节相同；P8 最小字号 9.75pt。8 卡已逐张
  目检（P6 UEFA 框 `6ª` 在位，无溢出）。
- 产物 SHA/尺寸未变，见上文“交付物”；详见本版 `SYNC-LOG.md`（新附
  “6ª 复核同步”一节）。
- 已定稿：round3（2026-12-05 10:40，`proofread-round3.md`，零问题）与 round4（2026-12-05 17:51，`proofread-round4.md`，0 缺陷）两轮独立全量校对均定稿。（旧句“同步完 ≠ 定稿：round2 全量校仍待协调员另派”已过期，2026-12-05 订正。）

## 同步记录（it-sync-A，复核重渲染，2026-12-05 04:44–04:49 UTC）

- 原因：A 组派单与 B 轮重叠，按任务复核重渲染 + 独立重跑全部
  门禁（全绿）。本轮未改源码（`content56.py:183` 仍为 6ª，
  `content12.py` 18.20×3）。
- 取锁 `hidden_files/w50/render.lock.d`：`it-sync-A-2026-12-05T04:44:47Z
  pid=63064`，25 次轮询后约 04:46:45 取到；渲染 04:46:50–04:48:49
  （run.py rc=0 TOTAL 150，零 OVERFLOW；render.py rc=0；export rc=0）。
  渲染前内存 1025MB 可用；释放前验 owner 一致，04:49:27 释放。
- 门禁（全部独立重跑，全绿；核心快照为 fix8 build 14 态）：freeze
  baseline **8/8**；freeze diff rc=0（新增 CJK 36、Latin 297）；
  p8 extract **150/150**、p8 compare **CLEAN**（keydiff=[150]）；
  occlusion **0 flags**；boxtitle **0 DEFECT**（24 titles，209 body
  lines）；spill **0 SPILL**（29 boxes，62 candidates，62 OBSERVE）；
  print/web 文字层各 **45,590 B** 逐字节相同；P8 最小字号 **9.75pt**；
  `.text.md` 答案 distinct 150。
- 产物（现盘为准）：print 12,075,859 B `26065574…`（与 B 轮 01:16
  逐字节相同）；web 1,076,457 B `49daba9c…`（B 轮 1,076,455 B
  `bb0545f6…`，差 2 B，文字层相同）；text 44,834 B
  `5de5dff4…`（与 B 轮逐字节相同）；cards 合计 6,951,848 B。
  SVG 8 张与 B 轮 01:16 postsync 逐字节相同。
  详见本版 `SYNC-LOG.md`（新附“A 轮复核”一节）。
## 同步记录（it-sync-B，fix9+fix10，2026-12-05 10:12–10:21 UTC）

- 改动六处（意大利语冻结正文/题干照搬核心 build 16；讲解层未动）：
  `content12.py:170` P2 加 presepe 句、`content12.py:243` Q18 题干加
  `(andare)`（键 `andiamo` 不变）、`content34.py:123` P4 加 pareggi 句、
  `content34.py:125` P4 加 rimonta 句、`content34.py:126` P4 加 girone 句、
  `content56.py:125` P6 加 copertura 句。`6ª` 排名句未动。
- 取锁 `hidden_files/w50/render.lock.d`：`it-sync-B-fix9fix10
  2026-12-05T10:12:43Z pid=15243`，32 次轮询后 10:15:19 取到；四版
  同一持有内串行渲染，本版 10:15:25–10:16（run.py rc=0 TOTAL 150，
  render.py + export rc=0）。渲染前内存 1009MB 可用；锁 10:21 后
  验 token 释放。
- 门禁（全部独立重跑，全绿；核心快照为 build 16 态）：freeze
  baseline **8/8**；freeze diff rc=0（新增 CJK 36、Latin 297，核心
  修正串全 0）；adjudicate **PASS**；p8 extract **150/150**、p8
  compare **CLEAN**（keydiff=[150]）；occlusion **0 flags**；
  boxtitle **0 DEFECT**（24 titles，209 body lines）；spill **0 SPILL**
  （29 boxes，63 candidates，63 OBSERVE）；sweep 0 flags；print/web
  文字层各 **45,970 B** 逐字节相同；P8 最小字号 **9.75pt**；
  `.text.md` 答案 distinct 150。8 卡已逐张目检（P2 presepe + Q18
  `(andare)`、P4 三句、P6 copertura + `6ª` 均在位，无溢出）。
- 产物（现盘为准）：print 12,076,084 B `f50848ef…`；web 1,076,681 B
  `b07703a1…`；text 45,195 B `951e1820…`（1323 行）；cards 合计
  7,005,189 B。SVG 8 张仅 p2/p4/p6 变，其余 5 张逐字节相同。
  详见本版 `SYNC-LOG.md`（新附“同步 fix9+fix10”一节）。
- 已定稿：round3（2026-12-05 10:40，`proofread-round3.md`，零问题）与 round4（2026-12-05 17:51，`proofread-round4.md`，0 缺陷）两轮独立全量校对均定稿。（旧句“同步完 ≠ 定稿：round2 全量校仍待协调员另派”已过期，2026-12-05 订正。）

## 瘦身记录（it-pt slim，2026-12-05 17:17–17:20 UTC，第 5 次尝试）

- 原因：插仓 commit 约 7.00MB（assets 5,663,554 B 全分辨率原图 + web PDF
  1,076,681 B），超约 5MB 门。路线（任务指定）：JPEG 重压，不改字。
  7 张入版图按现版印刷 PDF 嵌入 PPI → A4×150 PPI q80 重编码；10 张未入版图
  原尺寸 q80 重编码。全分辨率母带已备份至
  `scratch-it-pt-slim/assets-before/`（17/17 sha256 与 live 核对一致），不删、不进仓。
- 取锁 `hidden_files/w50/render.lock.d`：`it-pt-slim5-2026-12-05T1716Z-pid64757`，
  前任 zh-cn-sync-a-es 释放后约 15 秒即取到（第 4 次尝试曾等锁 90 分钟未取到）。
  渲染 17:17:20–17:19:29（slim.py → run.py rc=0 TOTAL 150 → render.py rc=0 →
  export rc=0）。渲染前内存 931MB 可用。
- 瘦身实测：assets jpg 5,659,668 B → 2,790,110 B（省 50.7%）；assets 目录
  合计 2,793,996 B。插仓 commit 按 10:26 既定口径 = 3,982,925 B，≤5,000,000 B，
  过门。print PDF 12,076,084 B → 963,821 B（CairoSVG 像素膨胀已随重压消除）。
- 门禁（全部独立重跑，全绿；机具见
  `scratch-it-pt-ko-it-slim4/run-gates-it-pt-slim4.py` /
  `run-pdf-gates-it-pt-slim4.py`，sweep/adjudicate 由 scratch-it-pt-round3 复用）：
  freeze baseline **8/8**；freeze diff rc=0（新增 CJK 36、Latin 297，核心修正串
  全 0）；adjudicate **PASS**；p8 extract **150/150**、p8 compare **CLEAN**
  （keydiff=[150]）；occlusion **0 flags**；boxtitle **0 DEFECT**（24 titles，
  209 body lines）；spill **0 SPILL**（29 boxes，63 candidates，63 OBSERVE）；
  sweep 0 flags；print/web 文字层各 **45,970 B** 逐字节相同（pdftotext -layout
  全文 md5 `845660686df0…`，逐页 8/8 相同，与瘦身前一致）；P8 最小字号
  **9.75pt**；`.text.md` 逐字节未变（`951e1820…`，1323 行）。渲染差
  （150dpi，见 `scratch-it-pt-slim/verify-slim.json`）：图外均差 0.000000
  （文字/矢量零变），差异全在图框内（纯降尺寸柔化，p2 内均 0.0448 最高）。
- 产物（现盘为准）：print 963,821 B `c588b0d9…`；web 925,685 B `40d60e65…`；
  text 45,195 B `951e1820…`（未变）；cards 合计 6,755,996 B。SVG 8 张仅 p6
  与瘦身前逐字节相同（p6 无图），其余 7 张因内嵌图重压而变。
  详见 `scratch-it-pt-slim/render-slim.log` 与 `verify-slim.json`。

## 附注

- 本版**已定稿**：round3（2026-12-05 10:40，胖产物，零问题）与 round4
  （2026-12-05 17:51，slim #5 瘦身后新产物，0 缺陷）两轮独立全量校对均
  定稿；fix1 两项与 fix1b 三项均已修、门禁全绿（旧注“未定稿，round2
  待派”已过期）。本轮未跑 insert.py，未 commit，未 push，
  未发 Discord；未跑 node lint.mjs --write，未手改 index.json。
- （已过期，2026-12-05 订正）旧注“it-ru 版不存在”不实：
  `production/2026-w50/2026-w50-it-ru/` 存在，B 组同步正在做 ru 版。
