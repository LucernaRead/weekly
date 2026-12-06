# WEEKLY-KIT — La Lucerna VOL.7 · IT 扩散 C 组 · 读者简体中文 · 2026-W50

Edition：`2026-w50-it-zh-cn`（目标语 it，读者母语 zh-cn）。
刊期：2026-12-07–2026-12-13。VOL.7。
核心：`production/2026-w50/core-it/`（已定稿，填数前 round6 零问题；build 16，fix9+fix10 已同步，见 SYNC-LOG.md）。
核心指纹（本轮核验时实测，未动）：
print `La-Lucerna-VOL7.pdf` 12,066,379 B，sha256
`0b566ad7d79ce468e81597f625bd155950bc10dddaafdf5cd9406666d8e4cfd1`；
web `La-Lucerna-VOL7-web.pdf` 1,067,157 B，sha256
`719354c1ad005ba953ad40637ebacd26b686498f67f8beb1fb918b44d547a41c`；
text `2026-w50-it.text.md`（核心目录内同名文件）44,032 B，sha256
`90914e8432e379ddd32433da255cea74787aeeebf5c0c1f700464c9706f6b622`。
（旧值 build 11：print 12,066,157 B `5b7787f4…`、web 1,066,914 B `bde9d824…`、text 43,671 B `199bf83e…`。）
意大利语正文、数字、事实与答案键全部冻结自核心——只把讲解层按简体中文
原生重写（繁體中文版各自原生，绝不互译；本版与 it-zh-tw 版无任何互译
关系；与 it-ja / it-ko 版亦无互译关系）。

制作：`hidden_files/w50/scratch-it-fanout-C/`（transform_it_c.py +
tables_zh_cn.py + furniture_it_c.py + export_it_c.py + adjudicate_it_c.py，
W50 IT 扩散机具）。首轮 transform / run / 渲染均完成，但门禁查出 P4
窄盒几何缺陷 1 处（见下文），按 ko 轮先例修表后重转换、重跑、重渲染、
重门禁；以下为修复后最终轮。
注意：it-zh-cn / it-zh-tw 目录内的 render.py 是核心 render.py 的逐字节
副本（BASE 指向 core-it），绝不能运行；各版渲染前一律用
render_it_template.py 重新生成 print-only render.py。

## 交付物

- Print PDF：`La-Lucerna-VOL7-it-zh-cn.pdf`，13,335,713 B，8 页，sha256
  `c12d751c3dc757c1a45075134ab5137be2c6a79b2b1cdd4b941d6674fd6c86ea`（同步 build 16 后重渲；旧值 FIX2：13,335,492 B `5727be9e…`）。
- Web PDF：`La-Lucerna-VOL7-it-zh-cn-web.pdf`，1,377,801 B，8 页，sha256
  `c3d989957106916d4cc4aef2871e75c865375db6cff44b4edd3e4671af80bed6`（同步 build 16 后重渲；旧值 FIX2：1,377,586 B `fab51e9e…`；注：webpdf 跨次运行不逐字节确定，10:56 值 1,377,804 B `da0719f2…`，以本轮为准，核对以文字层为准）。
- Text：`2026-w50-it-zh-cn.text.md`，44,434 B，1329 行，sha256
  `1e4df28a24f6936c945815ff4b68ee38feeb15d6d99acac4d50df497c15a7fb2`
  （同步 build 16 后重导；旧值 FIX2：44,073 B `2c29b6d7…`；含 Answers 附录 1–150 与 7 幅图片说明 + 出处；登记表页分布
  {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}，与核心一致）。
- Cards：`cards/` P1–P8 PNG 1950×2700，共 7,307,641 B（同步 build 16 后重渲，仅 P2/P4/P6 变；旧值 FIX2：7,254,759 B）。
- ABSTRACT.txt：简体中文单行，无 ASCII 双引号。
- 练习 150 题：A2 47 / B1 70 / B2 33；model words 91。
- TO-FILL 7 处原样保留（见下文“TO-FILL 7 处”一节）。

## 制作经过（P4 窄盒缺陷 → 修表 → 重做）

- 首轮门禁（gates-zh-cn.log，修复前）：occlusion 1 flag——P4
  `LA CLASSIFICA　DOPO 13 GIORNATE` 窄盒标题译注“轮后积分榜”墨迹
  x=1871.7–1964.2 越过页边 1950（EDGE）；boxtitle 1 DEFECT——同盒
  正文 '13' +9.8px（core −22.0px）。与 ko 轮首轮同源同症。
- 修复在 `tables_zh_cn.py` SEG（源码层，与 ko/ja 已定稿态对齐）：
  U+3000 版 `LA CLASSIFICA　DOPO 13 GIORNATE`（P4 窄盒）去译注、
  只留意大利语；空格版 `LA CLASSIFICA DOPO 13 GIORNATE`（P6 通栏
  26pt）保留译注“13轮后积分榜”。同修一并入 `tables_zh_tw.py`
  （zh-tw 首轮尚未渲染，避免重蹈）。
- 修复后重转换（SEG 59/59、NOTES 128/128、TYP 7/7、INSTR 6/6、
  positional 357、TO-FILL 7）、重跑 run.py（150 题）、重裁决 PASS、
  重渲染。首轮作废产物：print 13,335,042 B sha `9554327f…`、
  web 1,377,610 B sha `26394c95…`、text.md 44,007 B sha `a0705906…`。
- 渲染取锁串行（render_zh-cn.sh：noclobber 取锁、读回验 token、每 5 秒
  轮询、释放前验 owner；首轮等 84 次约 7 分钟，重渲染等 182 次约
  15 分钟；渲染前查内存 ≥500MB，首轮 1390MB、重渲染 681MB）。

## 门禁结果（全部独立重跑，修复后最终轮）

- `freeze.py baseline`（核心自复现）：**8/8 SVG byte-identical**
  （freeze-baseline-zh-cn.log；核心 SVG 未动）。
- `freeze.py diff` 核心 vs 本版（gates-zh-cn.json；freeze-c-zh-cn-2.json）：
  新增 CJK 2411 字（简体中文讲解层合法引用）、新增 Latin 串 243，
  全部为讲解层；删除串同为意大利语讲解层（核心讲解为意大利语）。
- 冻结裁决 `adjudicate_it_c.py`：**PASS**（adjudicate-zh-cn-2.log）。
  Layer A 源字面差分 0 未解释；Layer B 渲染串 0 未解释。
- `p8.py compare` vs 核心：**CLEAN**，150/150 noted，missing=[]，
  extra=0，keydiff=[150]（Q150 注解改向，信息性）。
- `occlusion_audit.py`：自检 OK（6 类 planted 全触发，干净对照静默）；
  **0 flags**，核心 0 flags，NEW vs core 0（occlusion-zh-cn.json
  为修复后重跑结果）。
- `boxtitle_check.py`：**0 DEFECT**，24 titles，229 body lines
  （boxtitle-zh-cn/，修复后重跑）。
- `spill_sweep.py`：**0 SPILL**，29 boxes，86 candidates，86 OBSERVE
  （spill-zh-cn/）。
- Print/Web 文字层：各 8 页，各 **44,665 B，逐字节相同**（pdftotext）。
- P8 最小字号：print 与 web 均为 **9.75pt**（PyMuPDF 实测，恰为下限，
  与核心同）。
- `.text.md` 答案：distinct 150，missing=[]，extra=[]。
- 8 卡目检：P1–P8 逐张看过——masthead、中文副标、栏头译文、练习区、
  图表、答案附录均无溢出/重叠/截断；P4 classifica 窄盒标题已去译注、
  盒内无溢出，P6 全宽标题保留译注；P8 答案 113–150 与 RISPOSTE
  附录完整。P2 栏末 “E a scuola? Lunedì 7 dicembre le”一行悬句与
  核心卡片逐字相同，属核心版式原样携带，非本版缺陷（已对核心 P2
  卡片核对）。

## FIX1（round1 三项修复，2026-12-05；详见 `FIX1-LOG.md`）

- 修 P-03：答案 100 `所得税流水階段扩大（第9条）。` →
  `所得税第二档级距扩大至55,000欧元（第9条）。`（`content56.py:234`）。
- 修 P-04：答案 117/118/119 各补一句中文简析（`content8.py:25/27/29`）。
- 修 P-06：P2 E TU? 中文句末改为 `……第8期第7版读者来信栏。`（3 行，句号有所依附）；
  P5 E TU? 中文句改为 `最喜欢哪位年轻歌手？写两句意大利语。`（单行）；
  同类：P5 练习桥接句去冒号改为 `用正文中的单词填空。注意有些词要用复数。`（单行）。
- 复核 P-01：freeze baseline 回 8/8（核心 fix8 build 14 已落地）；复核 P-02：
  源码 `:184` 为 6ª（按 01:50 最终裁定正确，未改），重渲成品印 6ª。
  P-05（P4 Nota `il girone`）未动，核心层待 fix9。
- FIX1 后门禁全绿：freeze baseline 8/8、freeze diff rc=0（新增 CJK 2450 字）、
  p8 150/150 CLEAN（keydiff=[150]）、occlusion 0 flags、boxtitle 0 DEFECT、
  spill 0 SPILL、print/web 文字层逐字节相同（raw 44,665 B、layout 100,415 B）、
  P8 最小字号 9.75pt、text.md 答案 150 distinct；E TU? 与答案 100/117–119
  均经新卡片目检。

## FIX2（round2 唯一问题 P-07，2026-12-05；详见 `FIX2-LOG.md`）

- 修 P-07：P8 答案附录 E 组 137/138/140 各补一句中文简析，措辞取 P7 ERRORI
  TIPICI（`content8.py:69/71/75`）：137「阳性，不是阴性。」、138「阴性复数。」、
  140「«se»后面用未完成虚拟式。」；139 未动（已有中文）。核心意大利语一字未动。
- FIX2 后门禁全绿：freeze baseline 8/8、freeze diff rc=0（新增 CJK 2476 字，+26
  恰为三句中文）、p8 150/150 CLEAN（keydiff=[150]）、occlusion 0 flags、boxtitle
  0 DEFECT、spill 0 SPILL、print/web 文字层逐字节相同（raw 44,759 B、layout
  99,790 B，逐页 8/8 相同）、P8 最小字号 9.75pt、text.md 答案 150 distinct。
- 8 卡目检全过：P1–P7 与 round2 逐字节相同，仅 P8 变；P8 附录 137 折两行、
  138 单行、140 折两行，三处中文清晰可读，折行处无溢出、无压字、无压框线。
  P-05（P4 Nota `il girone`）未动，核心层待 fix9。

## SYNC（同步 core-it build 16：fix9 + fix10，2026-12-05；详见 `SYNC-LOG.md`）

- 同步 R3-1（round3 唯一未决项）：核心 fix9 的 5 句正文插入 + fix10 的 Q18 题干 `(andare)`，共 6 处源码改动逐项核实已在位（旧锚 ×0、键 `andiamo` 未动）；讲解层一字未改。
- R3-1 已解决：round3 的 `nota_check3.py` 同口径重跑，5 词全部在课文正文（`pareggio` 以复数 `pareggi` 在位；脚本 `-ggio` 变体生成局限已手工核实，非缺失）。
- 同步后门禁全绿：freeze baseline 8/8、freeze diff rc=0（新增 CJK 2476 字，与 FIX2 相同；新增拉丁串 247，P2/P4/P6 reflow 回声消失）、p8 150/150 CLEAN（keydiff=[150]）、occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL、sweep 0 flags、print/web 文字层逐页相同（各 45,144 B）、P8 最小字号 9.75pt、text.md 答案 150 distinct；P2/P4/P6 三卡面复核通过（仅此 3 页 SVG 变）。
- 三产物新值见上文“交付物”（print 与 text.md 与前员 10:56 渲染逐字节相同；网页 PDF 跨次运行不逐字节确定，以本轮 `c3d98995…` 为准）。
- adjudicate rc=1 为该工具的手工复核出口码：渲染层 0/0 干净，13 条未解释字面全部是 FIX1/FIX2 已有讲解层改动，见 SYNC-LOG.md §6 裁决。
- 同步完成 ≠ 定稿：待独立第 4 轮全量校对。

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
（注：P7 读者来信栏为编辑部示例，已按核心披露句译出中文说明；
核心 KIT §5 第 5 项：无真实来信到达，绝不虚构。）

## 图片授权（assets/CREDITS.md，核心同文件）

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

## 附注

- 本版**未定稿**：交付的是可校对的成品，定稿须另派独立全量校对
  一整轮零问题。SYNC（2026-12-05）已同步核心 build 16、解决 round3
  唯一未决项 R3-1，门禁全绿，待第 4 轮校对；TO-FILL 7 处仍待填数。本轮未跑 insert.py，未 commit，未 push，未发 Discord。
