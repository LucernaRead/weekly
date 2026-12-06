# WEEKLY-KIT — La Lucerna VOL.7 · IT 扩散 B 组 · 读者荷兰语 · 2026-W50

Edition：`2026-w50-it-nl`（目标语 it，读者母语 nl）。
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
意大利语正文、数字、事实与答案键全部冻结自核心——只把讲解层按荷兰语原生重写
（简繁中文版各自原生，绝不互译；本版与 zh-cn/zh-tw 版无任何互译关系）。

制作：`hidden_files/w50/scratch-it-fanout-B/`（map_it.py +
apply_fanout_it.py + export_it_B.py + adjudicate_it_B.py +
run_gates_it_B.py + render_one.sh，W50 IT 扩散 B 组机具）。
上一任接续员于 2026-12-02 04:59 被取消时渲染已完成
（render-nl.log：render.py rc=0，8 页全出，web 文字层 45,426 B，
锁已释放）；本轮接续完成渲染核查、.text.md 导出、全部机械门禁
独立重跑、目检裁定与 KIT。
本版 render.py 为 es-pt 式 print + webpdf 双出（核心 render.py 只出
print，不可直接套用）；content*.py 的 OUT 已重定向到本版目录；
svglib `_D5_READER="latin"`。

## 交付物

- Print PDF：`La-Lucerna-VOL7-it-nl.pdf`，12,071,143 B，8 页，sha256
  `bf4349caf87eb198aa2c4b7300e53ad7833b49ae18efcd8489f39caab8feb986`（fix1b
  R2-1 修后；此前 12,071,124 B `5a44eb26…`）。
- Web PDF：`La-Lucerna-VOL7-it-nl-web.pdf`，1,071,768 B，8 页，sha256
  `1dc3a79e2b249ab430a39acd6be066f2faed09a786ae208ee2f6245bb496bd93`（fix1b
  修后；此前 1,071,758 B `bc023649…`）。
- Text：`2026-w50-it-nl.text.md`，44,979 B，1323 行，sha256
  `02bc55a92a26dcf20432bb93886f1d0d58059c23f2f091d91cfde0003360cbb6`
  （fix1b 修后；此前 44,971 B `f24a23eb…`；
  含 RISPOSTE 附录 1–150；登记表页分布 {1:10, 2:18, 3:18, 4:18,
  5:18, 6:18, 7:12, 8:38}，与核心一致）。
- Cards：`cards/` P1–P8 PNG 1950×2700，共 6,985,927 B（fix1b
  修后；此前 6,984,409 B）。
- ABSTRACT.txt：荷兰语单行，无 ASCII 双引号。
- 练习 150 题：A2 47 / B1 70 / B2 33；model words 91。
- TO-FILL 7 处原样保留（见下文“TO-FILL 7 处”一节）。
- SVG sha256（fix1b 修后门禁实测，见 gates-nl.json；仅 p5
  变了，其余 7 张与同步前逐字节相同）：p1
  `199aae3ab0a85ff6184b70eb26e02f235090d51fa863674f359b8a263ddfc13a`、
  p2 `9a73ef059475ccbca44989d8a97ca19acccd3d72664da1762def00f6de4ff0fb`、
  p3 `9239c2c42f267b1a694784b35e83a47ac91dace5514be8447c08941e503dda7f`、
  p4 `805e5c24f687478610cd01c9103da4421580ce2f5fba02e4f45cc69f391faeca`、
  p5 `e1523e8dbbd2851d673c017d1147b5eb647897d13af60471f51f9379645a45c6`、
  p6 `72b7fca7b9db9f7d0a1f1a68fc158d3dbb36069c76f44daed8d15ef60b4bc322`、
  p7 `d26e3a3e8d7198b4232cecad07adedcc76bfd22809565dba24859449ca2397c3`、
  p8 `47ea7a009f59c606685219da7b2f0c4e8cbe60404562dbe4f59394815fe51027`（fix9+fix10 后：仅 p2、p4、p6 变；fix1b 后：仅 p5 变）。

## 制作经过

- 渲染核查（本轮）：上一任 render-nl.log / render-nl-driver.log
  显示 render.py rc=0（2026-12-02T04:57:03Z），8 页全出，
  web 文字层 45,426 B，锁已释放（token
  it-fanout-B-2026-12-02T04:55:04Z）。本轮核对：8 个 SVG 时间戳
  04:54:08–04:54:32 均早于 print PDF 04:56:40 与 web PDF 04:57:02；
  两 PDF 均为 8 页；SHA 与门禁实测一致。渲染完整，无需补渲染，
  未取渲染锁。
- .text.md 由 export_it_B.py 从本版 content 源码导出（stub
  bslib4 记录渲染串；未直接 import content*.py）：
  44,654 B，150 题，660 个记录串，model words 91。
- 门禁全部独立重跑（本轮，gates-rerun-20261202.log；
  gates-nl.json），结果见下节。
- **FIX1（2026-12-02，详见 FIX1-LOG.md）**：修 KIT「待修问题」两项——
  Q45/Q134 答案键恢复意大利语原键（content34.py:105、content8.py:62），
  配对题指引三处缩短为 `Koppel woorden`（content12.py:269、content34.py:211、
  content8.py:86；map_it.py:326 同步）。第二轮重派取锁渲染（token
  it-nl-fix1-render-2026-12-02T1038Z，10:47:35Z 取锁），run.py + render.py
  全量重渲染 print+web，门禁全部重跑（gates-nl-fix1.log、gates-nl.json）。
  38 条动词范式注解未动，留 round1 裁定。修完 ≠ 定稿。

## 门禁结果（fix1 后独立重跑，渲染后最终轮，gates-nl-fix1.log / gates-nl.json；it-sync-B 6ª 同步后再次全量重跑，gates-6-nl.json / pdf-gates-nl.json；it-sync-A 04:44 复核重跑，数值相同，全绿，见下方“同步记录（it-sync-A，复核）”）

- `freeze.py baseline`（本版自复现，`freeze-baseline-nl`）：
  **8/8 SVG byte-identical**，核心 SVG 未动。
- `freeze.py diff` 核心 vs 本版（gates-nl.json）：**rc=0**；
  新增 CJK 36 字，全为 U+3000（家具分隔符）；新增 Latin 串 372 条，
  均为荷兰语讲解层（工具按 CJK 版口径一律标 unexpected，属口径标注，
  本版读者语即拉丁语）；删除串同为意大利语讲解层。
- 冻结裁决 `adjudicate_it_B.py`：**PASS**（adjudicate-nl.log，
  反向应用 map 后 content12/34/56/7/8 + bslib4 与核心逐字节一致）。
  注意：该裁决反向应用的是同一张 flat map，因此**不能**发现
  map 本身的串位错误——下述 keydiff [45, 134] 即属此类，
  由 p8 compare 检出，fix1 已修（见 FIX1-LOG.md）。
- `p8.py compare` vs 核心：**CLEAN**，150/150 noted，missing=[]，
  extra=[]，keydiff=[150]（150 为 Scrittura 注解改向，
  与 it-ja 先例及 it-pt 相同，信息性；45、134 已由 fix1 消除）。
- `occlusion_audit.py`：自检 OK（6 类 planted 全触发，干净对照静默）；
  **0 flags**，核心 0 flags，NEW vs core 0——P4 TEXTX 已由 fix1 消除。
- `boxtitle_check.py`：**0 DEFECT**，24 titles，209 body lines
  （boxtitle-nl/）。
- `spill_sweep.py`：**0 SPILL**，29 boxes，62 candidates，62 OBSERVE
  （spill-nl/）。
- Print/Web 文字层：各 8 页，各 **45,382 B，逐字节相同**（pdftotext；
  PyMuPDF 逐页 sort 文本亦相同）。
- P8 最小字号：print 与 web 均为 **9.75pt**（PyMuPDF 实测，恰为下限，
  与核心同）。
- `.text.md` 答案：distinct 150，missing=[]，extra=[]；与新产物逐项核对一致（见 FIX1-LOG.md）。
- P8 简析逐项核对：150 条答案行逐条比对核心——键部仅 150 一处不同（见上）；
  注解部除 38 条动词范式/句型/算式
  注解（`essere: …`、`… al passato prossimo: …`、`Soggetto + verbo …`、
  `se + congiuntivo`、`35 − 33 = 2` 等）按 map 注释原样保留意大利语
  外，其余 112 条均已译为荷兰语，无漏译（与 it-ja 组处理同一批注解
  的方式不同：ja 组将其截短/置空，本组原样保留——属约定差异，
  请 round1 校对裁定）。

## 待修问题（本轮发现，只记录、不改源码，报协调员另派 fix）——fix1 已修两项

1. **P8 答案键被译（keydiff 45、134）——冻结违规**。~~（fix1 已修：见 FIX1-LOG.md；
   新 p8 compare keydiff=[150]，45、134 已消除。）~~Riordina 题的
   答案句是冻结的意大利语正文，但 flat map 把注解释字符串逐字替换
   时连同键一起译了（同一字符串在核心里出现两次：一次是 Scegli/
   Completa 题的注解、一次是 Riordina 题的键；map 不分串位）：
   - Q45（P3 Riordina）：核心 `Santa Lucia è domenica 13 dicembre.` →
     本版 `Santa Lucia is op zondag 13 december.`（P8 印刷行与
     content34.py:105 键均已译；同句在 content34.py:70 Scegli 注解处
     译出是正确的）。
   - Q134（P8 Riordina）：核心 `Il sorteggio è a Belfast.` →
     本版 `De loting is in Belfast.`（content8.py:62 键已译；同句在
     content12.py:59 Completa 注解处译出是正确的）。
   7 道 Riordina 题中仅此 2 道的键与某注解字符串重合而被误译，
   其余 5 道键仍为意大利语。it-ja 组 keydiff 仅 [150]，
   其位置敏感的机具未犯此错。修复须只改这两处键回意大利语
   （及连带重渲染 + 门禁重跑），不得动 map 里的注解译文。
2. **P4 配对题指引溢出跨栏（occlusion 1 × TEXTX，目检确认为真缺陷）**。
   ~~（fix1 已修：三处指引缩短为 `Koppel woorden` 并重渲染；新 occlusion 0 flags。见 FIX1-LOG.md。）~~
   荷兰语 match_set 指引 `Koppel woorden aan definities` 过长，从本栏
   溢出，与右栏正文墨迹重叠 19.5×12.2px（与核心 build 4 已修的同类
   缺陷同源：核心曾把 `Abbina la parola alla spiegazione` 缩短为
   `Abbina le parole` 才过门；本版重叠比 pt 版的 4.2px 更宽）：
   P4 `Koppel woorden aan definities` 与 `della giornata. (bella)`
   互压（crop-nl-p4-textx.png 目检：`definities` 尾部压在
   `della giornata` 上）。修复须缩短该指引（如核心先例）并重渲染
   + 门禁重跑。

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
（注：P7 读者来信栏为编辑部示例，已按核心披露句译出荷兰语说明；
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

## 同步记录（it-sync-C7a，7ª 复核，2026-12-05 01:31–01:35 UTC）

- 协调员裁定（2026-12-05 01:30 UTC）：**7ª 正确，6ª 错误**，原 2026-12-02
  16:26「6ª 正确」裁定撤销。依据：赛季系数表（11 月 26 日赛后）意大利
  9,214 分第 7；「第 6」的表是五年系数欧冠附加名额表，另一张表。
- 本版源码曾于 2026-12-02 18:37 被改 7ª→6ª，未重渲染；本轮改回 7ª
  （`content56.py:183`），与产物（一直印 7ª）重新一致。`freeze baseline
  8/8` 证实源码重跑与现产物逐字节相同，**故未重渲染**；`18.20` 三处未动。
- 门禁（本轮全部独立重跑）：freeze baseline 8/8；freeze diff removed
  `17.30` ×3、added `18.20` ×3，added `6ª`/`7ª` 与 removed `7ª` 均为 0；
  adjudicate_it_B.py **PASS**（此前因 6ª 单改 FAIL，现恢复）；
  p8 extract 150/150，p8 compare **CLEAN**（keydiff=[150]，信息性）；
  occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL、sweep 0 flags；
  print/web 文字层逐页相同（pdftotext 各 45,382 B）；P8 最小字号 9.75pt。
  8 卡已逐张目检（P6 UEFA 框 `7ª` 在位，无溢出）。
- 产物 SHA/尺寸未变，见上文“交付物”；详见本版 `SYNC-LOG.md`。
- 同步完 ≠ 定稿：round1 全量校仍待协调员另派。

## 同步记录（it-sync-B，6ª 同步，2026-12-05 04:35–04:37 UTC）

- 原因：core-it fix8 build 14 落地（最终裁定 01:50 UTC：UEFA 排名 **6ª**
  正确、Gubbio 点灯 18.20 正确；01:30 的 7ª 裁定已撤销）。本版源码
  `content56.py:183` 接续前已是 6ª（前任员 01:49 纠回），本轮只重渲染，
  未再改源码；仅 p6 SVG 变，其余 7 张 SVG 逐字节相同。
- 渲染：`render_one_6.sh nl` 04:35:54–04:37:05Z（run.py rc=0 TOTAL 150
  零 OVERFLOW；render.py rc=0；export rc=0），锁
  `tools/render.lock.d`（04:18:47Z 起轮询、04:35:48Z 取到，验 token
  后释放）。渲染前可用内存 882MB。
- 产物：print 12,070,898 B
  `22d03a7c8de8d60b12aa90b75582a76657abceec8bdcef51284ccb7edbf395b7`；
  web 1,071,513 B
  `7a3a004a552fe38c8a200e18483e5f4e554810712d36af3dd16b310925a512c3`；
  text 44,610 B
  `4edf057c8071c5c8c10930cf7deb38aa783021e6f50d7b5844c9d5648d6e541c`（1323 行）；
  cards 合计 6,933,744 B。print PDF 文字层含 `è 6ª con 9,214` ×1。
- 门禁（本轮全部独立重跑，全绿）：freeze baseline 8/8；freeze diff
  rc=0，核心修正串全 0（核心已是 build 14 的 6ª/18.20 态）；
  adjudicate_it_B.py **PASS**；p8 extract 150/150，p8 compare
  **CLEAN**（keydiff=[150]，信息性）；occlusion 0、boxtitle 0 DEFECT、
  spill 0 SPILL、sweep 0 flags；print/web 文字层逐页相同
  （pdftotext 各 45,382 B）；P8 最小字号 9.75pt。
  8 卡中 P6 已逐张目检（UEFA 框 `6ª` 在框内，无溢出）；其余 7 卡
  留待 round1。
- 本版上文 C7a 的 7ª 同步记录随 01:50 裁定作废；同步完 ≠ 定稿：
  round1 全量校仍待协调员另派。详见本版 `SYNC-LOG.md`。

## 同步记录（it-sync-A，复核重渲染，2026-12-05 04:33–04:44 UTC）

- 原因：A 组派单与 B 轮重叠，按任务复核重渲染 + 独立重跑全部
  门禁（数值与 B 轮相同，全绿）。本轮未改源码。
- 取锁 `hidden_files/w50/render.lock.d`：`it-sync-A-2026-12-05T04:33:08Z
  pid=44354`，107 次轮询后约 04:42:00 取到；渲染 04:42:09–04:43:59。
- 产物（现盘为准）：print 12,070,898 B `22d03a7c…`（与 B 轮逐字节
  相同）；web 1,071,525 B `c40480aa…`（B 轮 1,071,513 B
  `7a3a004a…`，差 12 B，文字层相同）；text 44,610 B
  `4edf057c…`（与 B 轮逐字节相同）；cards 合计 6,933,744 B。
  详见本版 `SYNC-LOG.md`（B 轮 + A 轮复核两节）。

## 同步记录（it-sync-B，fix9+fix10，2026-12-05 10:12–10:21 UTC）

- 改动六处（意大利语冻结正文/题干照搬核心 build 16；讲解层未动）：
  `content12.py:170` P2 加 presepe 句、`content12.py:243` Q18 题干加
  `(andare)`（键 `andiamo` 不变）、`content34.py:123` P4 加 pareggi 句、
  `content34.py:125` P4 加 rimonta 句、`content34.py:126` P4 加 girone 句、
  `content56.py:125` P6 加 copertura 句。`6ª` 排名句未动。
- 取锁 `hidden_files/w50/render.lock.d`：`it-sync-B-fix9fix10
  2026-12-05T10:12:43Z pid=15243`，32 次轮询后 10:15:19 取到；四版
  同一持有内串行渲染，本版 10:18–10:19:47（run.py rc=0 TOTAL 150，
  render.py + export rc=0）。锁 10:21 后验 token 释放。
- 门禁（全部独立重跑，全绿；核心快照为 build 16 态）：freeze
  baseline **8/8**；freeze diff rc=0（新增 CJK 36、Latin 372，核心
  修正串全 0）；adjudicate **PASS**；p8 extract **150/150**、p8
  compare **CLEAN**（keydiff=[150]）；occlusion **0 flags**；
  boxtitle **0 DEFECT**（24 titles，209 body lines）；spill **0 SPILL**
  （29 boxes，64 candidates）；sweep 0 flags；print/web 文字层各
  **45,762 B** 逐字节相同；P8 最小字号 **9.75pt**；`.text.md` 答案
  distinct 150。8 卡已逐张目检（P2 presepe + Q18 `(andare)`、P4
  三句、P6 copertura + `6ª` 均在位，无溢出）。
- 产物（现盘为准）：print 12,071,124 B `5a44eb26…`；web 1,071,758 B
  `bc023649…`；text 44,971 B `f24a23eb…`（1323 行）；cards 合计
  6,984,409 B。SVG 8 张仅 p2/p4/p6 变，其余 5 张逐字节相同。
  详见本版 `SYNC-LOG.md`（新附“同步 fix9+fix10”一节）。
- 同步完 ≠ 定稿：round1 全量校仍待协调员另派。

## 修复记录（it-nl fix1b，R2-1，2026-12-05 10:41–10:52 UTC）

- 原因：round2 全量校唯一问题 R2-1——P5 E TU 框指令句未译成荷兰语
  （`Scrivi due frasi in italiano.`）。根因：共享 `map_it.py` nl 段缺 P5
  这一条 etvous 译文，`content56.py:48` 仍留意大利原文。
- 改动（仅一处内容改动；答案键不动）：`content56.py:48` 改为
  `E tu? Quale giovane cantante ti piace di più? Schrijf twee zinnen in het Italiaans.`；
  共享 map `hidden_files/w50/scratch-it-fanout-B/map_it.py:472` 补 nl 条目
  （仅此一条；pt/ru 及其他语言段未动）。adjudicate 渲染前后均 **PASS**。
- 取锁 goals 侧 `hidden_files/w50/render.lock.d`：token
  `it-nl-fix1 2026-12-05T10:42:39Z pid=44115`，10:49:08Z 取到；渲染
  10:49:14–10:50:01Z（run.py rc=0 TOTAL 150，render.py + export rc=0），
  渲染前可用内存 1003MB；锁于门禁后验 token 释放，锁目录留空。
- 门禁（全部独立重跑，全绿）：freeze baseline **8/8**；freeze diff rc=0
  （新增 CJK 36、Latin 374，核心修正串全 0；P5 一处 etvous 换串已逐项核对）；
  adjudicate **PASS**；p8 extract **150/150**、p8 compare **CLEAN**
  （keydiff=[150]，信息性）；occlusion **0 flags**；boxtitle **0 DEFECT**
  （24 titles，210 body lines）；spill **0 SPILL**（29 boxes，64 candidates）；
  sweep 0 flags；print/web 文字层各 **45,770 B** 逐字节相同；P8 最小字号
  **9.75pt**；`.text.md` 答案 distinct 150。8 卡已逐张目检（P5 E TU 荷兰语句
  在框内，无溢出；其余 7 卡干净）。
- 产物（现盘为准）：print 12,071,143 B `bf4349ca…`；web 1,071,768 B
  `1dc3a79e…`；text 44,979 B `02bc55a9…`（1323 行）；cards 合计 6,985,927 B。
  SVG 8 张仅 p5 变，其余 7 张逐字节相同。详见本版 `FIX1-LOG.md`（FIX1b 一节）。
- 修完 ≠ 定稿：round3 全量校由协调员另派。

## 附注

- 本版**未定稿**：fix1b 已修 R2-1、门禁全绿，但修完 ≠ 定稿，定稿须另派
  独立全量校对一整轮零问题（round3 待派；38 条动词范式注解留 round3 裁定）。
  本轮未跑 insert.py，未 commit，未 push，未发 Discord。
- it-ru 版不存在：`production/2026-w50/` 下无 `2026-w50-it-ru/`
  目录，全仓亦无该版源码/渲染件（见接续员回告）；本 KIT 不含 ru。
