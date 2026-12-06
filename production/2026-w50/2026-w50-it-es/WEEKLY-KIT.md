# WEEKLY-KIT — La Lucerna VOL.7 · IT 扩散 A 组 · 读者西班牙语 · 2026-W50

Edition：`2026-w50-it-es`（目标语 it，读者母语 es）。
刊期：2026-12-07–2026-12-13。VOL.7。
核心：`production/2026-w50/core-it/`（round6 零问题；build 14，fix8
2026-12-05 01:53–01:54 落地，round7 校对已派）。
核心指纹（本轮核验时实测，未动）：
print `La-Lucerna-VOL7.pdf` 12,066,158 B，sha256
`b9bfeab416e5bb2e6b0efef4dbbadda07249eb1143675ce7c52c9d72a27a0004`；
web `La-Lucerna-VOL7-web.pdf` 1,066,915 B，sha256
`ec381be1c72b654491afe3e117e87a9f382556683f3027c65acc545d4a906579`；
text `2026-w50-it.text.md`（核心目录内同名文件）43,671 B，sha256
`28116515eb36ac196ab388497e31cc9073b194d74ca595867d5ff367903062d9`。
意大利语正文、数字、事实与答案键全部冻结自核心——只把讲解层按西班牙语原生重写
（简繁中文版各自原生，绝不互译；本版与 zh-cn/zh-tw 版无任何互译关系）。

制作：`hidden_files/w50/scratch-it-fanout-A/`（map_it_A.py +
apply_fanout_it_A.py + adjudicate_it_A.py + export_it_A.py +
run_gates_it_A.py，W50 IT 扩散 A 组机具）。前序 attempt 完成 fan-out
与 SVG 构建（run.py rc=0，TOTAL 150）；本轮接续员取锁串行渲染、
独立重跑全部机械门禁、8 卡目检与 KIT。

## 交付物

- Print PDF：`La-Lucerna-VOL7-it-es.pdf`，12,073,285 B，8 页，sha256
  `93cfcb3b5e73b20d4553e033eced8740ceb13c2cdc95e50fce1a04dd67dd9983`。
- Web PDF：`La-Lucerna-VOL7-it-es-web.pdf`，1,073,907 B，8 页，sha256
  `10f4acb203461ca215be1a4ff4e9bd4fc39393a19f0866fbe6225d6a9b4b5770`（2026-12-05
  fix1 重渲染，见「同步记录」fix1 条）。
- Text：`2026-w50-it-es.text.md`，45,291 B，1323 行，sha256
  `792d59d689c9f40edb14debabc45d352e28d1ee4e39722bd0bae847eaef26876`
  （含 Answers 附录 1–150 与 7 幅图片说明 + 出处；登记表页分布
  {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}，与核心一致）。
- Cards：`cards/` P1–P8 PNG 1950×2700，合计 6,998,568 B。
- ABSTRACT.txt：西班牙语单行，无 ASCII 双引号。
- 练习 150 题：A2 47 / B1 70 / B2 33；model words 91。
- TO-FILL 7 处原样保留（见下文“TO-FILL 7 处”一节）。
- svglib 变体 latin（读者西班牙语，Newsreader 拉丁 + Noto Sans）；西班牙语讲解层
  用 Newsreader/Noto Sans。

## 制作经过（本轮唯一修复：两盒标题译文出框——前序轮次已修，本轮复核）

- 前序 gates 其余全绿，唯 `boxtitle_check.py` 报 **2 DEFECT**：
  P1 `LA SETTIMANA IN CIFRE　LA SEMANA EN CIFRAS` 出框、P2
  `LA FRASE PER RICORDARE　RECUERDA ESTO` 出框（核心同盒 −18.0px 余量）。
  根因：map 给两单栏奶油盒标题追加读者语译文，译文画成第二段 run、
  超出 422.5px 盒宽；P2 在 tsize 21.5 下仅余约 55px，任何有意义的
  译文都放不下；en/de/fr 同类。
- 修复（fix_boxtitles.py，2026-12-02）：四版 content12.py 两标题恢复
  核心原文（`LA SETTIMANA IN CIFRE` / `LA FRASE PER RICORDARE`），
  map_it_A.py 删除 8 条 TR（194→192 键）并补 docstring。先例：
  P5 `IL PIANO DELLA SETTIMANA`、P4 `LA CLASSIFICA DOPO 13 GIORNATE`、
  `IN QUESTO NUMERO` 同为 width-forced bare（不加译文）；盒内正文、
  桥接与注释的读者语译文全部保留。
- 复核：verify_map.py 四版 OK（TO-FILL 7）；adjudicate_it_A.py 四版
  PASS；.text.md 四版重导；es run.py rc=0（TOTAL 150，仅一条
  P8-keys FLOW OVERFLOW 警告，见下文裁定）。
- es run.py 警告：`!! FLOW OVERFLOW [P8-keys] col 3 y=2561 need 30 bottom
  2552`——Q150 注记两行，末行基线 y=2579.8，页脚文字 y=2624，约 44px
  间隔；occlusion 0 flags（墨迹未入页脚带），内容完整无截断；本轮
  P8 卡片目检确认 Q150 注记完整、与页脚间隔清晰——裁定为良性。
- 渲染取锁串行（wait_render_es.sh：token
  `it-fanout-A-2026-12-02T07:11:07Z`，noclobber 取锁、141 次 5 秒轮询
  约 11.7 分钟取到；其间锁主依次为 en-it-fix1b、pt-ru-fix1、
  zh-cn-render-de；渲染前查内存，可用 1241MB；渲染 07:23–07:24
  rc=0；释放前验 owner 与 token 一致）。

## 门禁结果（2026-12-05 04:17–04:18 B 轮；it-sync-A 04:28–04:29 复核重跑，数值相同）

- `freeze.py baseline`（核心自复现）：**8/8 SVG byte-identical**
  （gates-6-es.json；仅 p6 SVG 变，其余 7 张与同步前逐字节相同）。
- `freeze.py diff` 核心 build-14 vs 本版（gates-6-es.json；
  freeze-diff-es.json）：核心修正串全 0（核心已是 6ª/18.20 态）；
  新增 CJK 44 字（全为 U+3000 全角空格）、新增 Latin 串 309（fix1 后；
  fix9+fix10 时为 312，Q45/Q134 两键改回意大利语后与核心一致，−3），
  全部为讲解层；删除串同为意大利语讲解层（核心讲解为意大利语）。
- 冻结裁决 `adjudicate_it_A.py`：**PASS**（反向还原与核心逐字节相同，
  content12/34/56/7/8 + bslib4 + svglib + run.py/dump_reg.py/render.py
  模板核查均过；本轮重跑亦 PASS）。
- `p8.py compare` vs 核心：**CLEAN**，150/150 noted，missing=[]，
  extra=0，keydiff=[150]（fix1 后：Q45/Q134 的 keydiff 已消失，键改回
  意大利语原文；Q150 键为写作题注，core `✓` → 本版
  `(tema abierto, texto modelo abajo)`，信息性。**更正**：此前本 KIT
  与 round2 报告把 keydiff=[45, 134, 150] 定性为“信息性”、称“Q45/Q134
  键本身即为讲解层译句”，是误判——Q45/Q134 是答案键语言错误（缺陷），
  见 `FIX1-LOG.md`；旧定性作废）。
- `occlusion_audit.py`：自检 OK（6 类 planted 全触发，干净对照静默）；
  **0 flags**，核心 0 flags，NEW vs core 0（occlusion-es.json）。
- `boxtitle_check.py`：**0 DEFECT**，24 titles，207 body lines
  （boxtitle-es/；修复前 2 DEFECT，修复后复核为 0）。
- `spill_sweep.py`：**0 SPILL**，29 boxes，62 candidates，62 OBSERVE
  （spill-es/）。
- Print/Web 文字层：各 8 页，各 **46,023 B，逐字节相同**（pdftotext；
  fix1 重渲染后实测）。
- P8 最小字号：print 与 web 均为 **9.75pt**（PyMuPDF 实测，恰为下限，
  与核心同）。
- `.text.md` 答案：distinct 150，missing=[]，extra=[]。
- P8 简析 8 处逐项核对（pt-zh 漏译教训）：核心 RISPOSTE 附录中带
  “— …”简析的长答案共 8 处（Q15、Q45、Q46、Q58、Q67、Q72、Q81、
  Q133），本版 8 处全部在位、简析已译成西班牙语，无漏译、无丢失。其中
  Q45/Q46 末尾的 `Soggetto + verbo + …` 句式标签按 map_it_A.py 明文
  冻结（意大利语语法元术语，W49/W50 it-ko/de-en/pt-en 先例；it-pt
  版同样保留意大利语原文），其余 6 处简析全文已译。
- 8 卡目检（前轮逐张看过）：P1–P8——masthead、西班牙语副标、栏头译文、
  练习区、图表、答案附录均无溢出/重叠/截断；两修复盒标题完整落在
  奶油盒内；P8 答案 113–150 与 RISPOSTE 附录完整，Q150 注记在页脚
  上方、间隔清晰；P1 `IL GIRONE (TO-FILL)`、P3 Torino Film Festival
  获奖者、P4 周一场比赛结果、P5 Sarà Sanremo 优胜者占位为核心原样
  携带，非本版缺陷。**本轮（6ª 同步）重检 P6/P8**：P6 UEFA 框印
  `è 6ª con 9,214` 框内干净；P8 答案区完整，Q150 注记右下角完整
  可见（`FLOW OVERFLOW [P8-keys]` 已知良性，版面实际无缺失）；
  其余 6 卡留待 round2 全量校对。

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
（注：P7 读者来信栏为编辑部示例，已按核心披露句译出西班牙语说明；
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

## 同步记录（it-sync-B，core-it fix8，2026-12-05 04:15–04:17 UTC）

- 依据：01:50 UTC 最终裁定——UEFA 排名 **6ª 正确**、Gubbio 点灯
  **18.20 正确**；01:30 的 7ª 裁定已撤销。
- 仅改一处：`content56.py:183` `7ª`→`6ª`（源码由前任员 01:49 纠回，
  本轮核验在位；`18.20` 三处一字未动；`:184` 原有句
  `La 6ª giornata di Champions…` 未动）。
- 同步前盘上状态：源码 6ª、SVG 仍为 7ª、print/web PDF 仍印 7ª、
  `.text.md` 仍印 7ª；本轮重渲染后三产物均为 6ª 态（print
  `90edf6fa…` 12,073,089 B、web `1d6218e4…` 1,073,705 B、text
  `7e41d241…` 44,935 B；仅 p6 SVG 变）。
- 门禁（本轮渲染后全部独立重跑，全绿）：freeze baseline 8/8；
  freeze diff vs core build-14 核心修正串全 0；adjudicate PASS；
  p8 150/150 CLEAN keydiff=[45, 134, 150]；occlusion 0；
  boxtitle 0 DEFECT；spill 0 SPILL；sweep 0 flags；print/web 文字层
  各 45,651 B 逐字节相同；P8 最小字号 9.75pt。
- 注：本版 round1 曾称“定稿”，01:50 终裁后该结论作废（成品印 7ª
  为错），待本次 6ª 同步 + round2 重校后重新确认。
- 复核（it-sync-A，04:22–04:29）：A 组派单与 B 轮重叠，按任务复核
  重渲染 + 独立重跑全部门禁（数值与 B 轮相同，全绿）。现盘 print
  与 text.md 与 B 轮逐字节相同；web 为 1,073,721 B
  `28f80cb4…`（B 轮 1,073,705 B `1d6218e4…`，差 16 B，文字层相同）。
  详见本版 `SYNC-LOG.md`（B 轮 + A 轮复核两节）。
- fix9+fix10（it-sync-A，2026-12-05 10:34–10:35 UTC）：core-it
  fix9 build 15 + fix10 build 16 同步重渲染（源码 6 改：P2
  presepe、P4 pareggio/rimonta/girone、P6 copertura 五词入正文，
  Q18 题干加 `(andare)`，键 `andiamo` 不变；print 12,073,307 B
  `8aaec26d…`、web 1,073,923 B `3501cac3…`、text.md 45,296 B
  `7b71f9b2…`）；门禁全绿（freeze 8/8、p8 150/150 CLEAN
  keydiff=[45, 134, 150]、occlusion 0、boxtitle 0 DEFECT、spill
  0 SPILL、文字层各 46,031 B 一致、P8 9.75pt）。8 卡全目检通过。
  详见本版 `SYNC-LOG.md` fix9+fix10 一节。**注意**：该轮 keydiff
  [45, 134] 的“信息性”定性是误判（见 fix1 条），Q45/Q134 当时仍为
  西班牙语错键。
- fix1（Q45/Q134 答案键语言纠错，2026-12-05 11:24 UTC 重渲染）：
  前任员 10:51 改源码两处（`content34.py:105` Q45 键 →
  `Santa Lucia è domenica 13 dicembre.`；`content8.py:62` Q134 键 →
  `Il sorteggio è a Belfast.`），因 cron 超时中断未渲染；本轮
  fix1b 核验源码后取双锁重渲染（仅 p8 SVG 变；print 12,073,285 B
  `93cfcb3b…`、web 1,073,907 B `10f4acb2…`、text.md 45,291 B
  `792d59d6…`）；门禁全绿（freeze 8/8、p8 150/150 CLEAN
  keydiff=[150]、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL、
  文字层各 46,023 B 一致、P8 9.75pt、adjudicate PASS）。详见本版
  `FIX1-LOG.md`；门禁日志在
  `hidden_files/w50/scratch-it-fix1-q45/`（`gates-fix1b-es.json`）。

## 附注

- 本版**未定稿**：交付的是可校对的成品，定稿须另派独立全量校对
  一整轮零问题。本轮未跑 insert.py，未 commit，未 push，未发 Discord。
