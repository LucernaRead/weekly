# WEEKLY-KIT — La Lucerna VOL.7 · IT 扩散 A 组 · 读者英语 · 2026-W50

Edition：`2026-w50-it-en`（目标语 it，读者母语 en）。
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
意大利语正文、数字、事实与答案键全部冻结自核心——只把讲解层按英语原生重写
（简繁中文版各自原生，绝不互译；本版与 zh-cn/zh-tw 版无任何互译关系）。

制作：`hidden_files/w50/scratch-it-fanout-A/`（map_it_A.py +
apply_fanout_it_A.py + adjudicate_it_A.py + export_it_A.py +
run_gates_it_A.py，W50 IT 扩散 A 组机具）。前序 attempt 完成 fan-out
与首次渲染（print 01:54、web 01:54）；本轮接续员修 boxtitle 缺陷后
重跑 run.py、重渲染、重跑全部门禁、目检与 KIT。

## 交付物

- Print PDF：`La-Lucerna-VOL7-it-en.pdf`，12,072,460 B，8 页，sha256
  `f1edbdd3228169d5ed96c0dfa0ee72d5b799072f4ecdd82a6e0ce30afc0fca9f`（2026-12-05 fix2 Q15 还原重渲染，见「同步记录」）。
- Web PDF：`La-Lucerna-VOL7-it-en-web.pdf`，1,073,078 B，8 页，sha256
  `412108eb692eb814b4215e9f099de6766883ddb091838c479195140a9ff9c1c9`（同上）。
- Text：`2026-w50-it-en.text.md`，44,508 B，1323 行，sha256
  `7187401ffbcee893b790b0fe2a84bcbc9710d2638cf7faca2ac9910c4f60a94d`（同上）
  （含 Answers 附录 1–150 与 7 幅图片说明 + 出处；登记表页分布
  {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}，与核心一致）。
- Cards：`cards/` P1–P8 PNG 1950×2700，合计 6,937,902 B。
- ABSTRACT.txt：英语单行，无 ASCII 双引号。
- 练习 150 题：A2 47 / B1 70 / B2 33；model words 91。
- TO-FILL 7 处原样保留（见下文“TO-FILL 7 处”一节）。
- svglib 变体 latin（读者英语，Newsreader 拉丁 + Noto Sans）；英语讲解层
  用 Newsreader/Noto Sans。

## 制作经过（本轮唯一修复：两盒标题译文出框）

- 前序 gates（01:55）其余全绿，唯 `boxtitle_check.py` 报 **2 DEFECT**：
  P1 `LA SETTIMANA IN CIFRE　THE WEEK IN FIGURES` 出框 +65.2px、
  P2 `LA FRASE PER RICORDARE　REMEMBER THIS` 出框 +130.2px（核心同盒
  −18.0px 余量）。根因：map 给两单栏奶油盒标题追加读者语译文，译文
  画成第二段 run、超出 422.5px 盒宽；P2 在 tsize 21.5 下仅余约 55px，
  任何有意义的译文都放不下；de/fr/es 同类（advance 实测全超）。
- 修复（fix_boxtitles.py，2026-12-02）：四版 content12.py 两标题恢复
  核心原文（`LA SETTIMANA IN CIFRE` / `LA FRASE PER RICORDARE`），
  map_it_A.py 删除 8 条 TR（194→192 键）并补 docstring。先例：
  P5 `IL PIANO DELLA SETTIMANA`、P4 `LA CLASSIFICA DOPO 13 GIORNATE`、
  `IN QUESTO NUMERO` 同为 width-forced bare（不加译文）；盒内正文、
  桥接与注释的读者语译文全部保留。
- 复核：verify_map.py 四版 OK（TO-FILL 7）；adjudicate_it_A.py 四版
  PASS；.text.md 四版重导；it-en 重跑 run.py rc=0（TOTAL 150，
  无 OVERFLOW/TOO WIDE；仅 p1/p2 SVG 变，其余 6 张逐字节同前）。
- 渲染取锁串行（take_lock_it_A.sh：token
  `it-fanout-A-2026-12-02T04:28:45Z`，noclobber 取锁、52 次 5 秒轮询
  约 4.3 分钟取到；前任锁主 core-nl-fix1；渲染前查内存，可用 1041MB；
  渲染 04:33–04:35 rc=0；释放前验 owner 与 token 一致）。

## 门禁结果（全部独立重跑，渲染后最终轮）

- `freeze.py baseline`（核心自复现）：**8/8 SVG byte-identical**
  （freeze-baseline-en.json；核心 SVG 未动）。
- `freeze.py diff` 核心 vs 本版（gates-en.json；freeze-diff-en.json）：
  新增 CJK 44 字（全为 U+3000 全角空格）、新增 Latin 串 370（fix2 后；
  fix1b 时 372，Q15 键与段落改回 14 后与核心一致，−2），
  全部为讲解层；删除串同为意大利语讲解层（核心讲解为意大利语）。
  （2026-12-05 再同步后：核心已为 fix8 build 14 的 6ª + 18.20，
  与本版一致，修正串消失；12-02 为 Latin 374。）
- 冻结裁决 `adjudicate_it_A.py`：**FAIL `['content12.py']`**（fix2 后；
  此前为 PASS）。唯一差异点 `content12.py:172`：F3a 改写时另加的复课
  附加句 `, tranne in Sicilia dove si rientra venerdì 8 gennaio`
  （核心无此句）。本次 fix2 按协调员裁定只还原了 13→14 相关三处，
  未动该句（不含 13，不属裁定范围；删留待协调员定夺）。详见
  `FIX2-LOG.md` §六。
- `p8.py compare` vs 核心：**CLEAN**，150/150 noted，missing=[]，
  extra=0，keydiff=[150]（fix2 后：Q15 的 keydiff 已消失，键改回 14
  与核心一致；Q150 键为写作题注，信息性。12-02 为 keydiff=[45, 134,
  150]，核心 P8 键随 fix8 变化。同 it-ja KIT keydiff=[150] 的裁定口径）。
- `occlusion_audit.py`：自检 OK（6 类 planted 全触发，干净对照静默）；
  **0 flags**，核心 0 flags，NEW vs core 0（occlusion-en.json）。
- `boxtitle_check.py`：**0 DEFECT**，24 titles，208 body lines
  （boxtitle-en/；修复前 2 DEFECT，修复后复核为 0）。
- `spill_sweep.py`：**0 SPILL**，29 boxes，64 candidates，64 OBSERVE
  （spill-en/；fix1b 时 62 candidates，Q15 改动致 P2/P8 重排 +2）。
- Print/Web 文字层：各 8 页，各 **45,154 B，逐字节相同**（pdftotext；
  fix2 重渲染后实测）。
  （12-02 为 44,719 B；+65 B 为 01:58:55 源码重写 + fix8 核心
  同步所致，见「同步记录」。）
- P8 最小字号：print 与 web 均为 **9.75pt**（PyMuPDF 实测，恰为下限，
  与核心同）。
- `.text.md` 答案：distinct 150，missing=[]，extra=[]。
- 8 卡目检：P1–P8 逐张看过——masthead、英语副标、栏头译文、练习区、
  图表、答案附录均无溢出/重叠/截断；两修复盒经全分辨率裁剪复核，
  标题完整落在奶油盒内；P8 答案 113–150 与 RISPOSTE 附录完整，
  Q150 注记在页脚上方、间隔清晰；P1 `IL GIRONE (TO-FILL)` 与 P4
  比赛结果占位为核心原样携带，非本版缺陷。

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
（注：P7 读者来信栏为编辑部示例，已按核心披露句译出英语说明；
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

## 同步记录

- 2026-12-02 19:23（it-sync-A）：源码 `content56.py:183` 7ª→6ª
  单改 + 全量重渲染（print 12,072,229 B `60001704…`、web
  1,072,841 B `fc97c6d7…`、text.md 44,091 B `51a34e94…`）；门禁
  全绿（freeze 8/8、p8 150/150 CLEAN keydiff=[45, 134, 150]、
  occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL、文字层各
  44,719 B 一致、P8 9.75pt）。详见 `SYNC-LOG.md` §一–§五。
- 2026-12-05 01:30–01:44（it-sync-B-en）：协调员 01:30 裁定
  「7ª 正确」后源码 6ª→7ª 复原 + 重渲染（print 12,072,230 B
  `e170f593…`、web 1,072,846 B `c55fe52a…`、text.md 44,091 B
  `f8092306…`）；门禁全绿。01:50 该裁定撤销、6ª 恢复为正确。
  详见 `SYNC-LOG.md` §六。
- 2026-12-05 04:19（it-sync-A，本轮）：core-it fix8 build 14
  落地后源码未改、只重渲染（print 12,072,251 B
  `8787a623…`、web 1,072,860 B `f1e55750…`、text.md 44,155 B
  `15aeb365…`）；门禁全绿（freeze 8/8、p8 150/150 CLEAN
  keydiff=[15, 150]、occlusion 0、boxtitle 0 DEFECT、spill
  0 SPILL、文字层各 44,784 B 一致、P8 9.75pt）。p2/p8 SVG 字节
  与 12-02 态不同，系 01:58:55 源码重写所致，内容已验无误。
  详见 `SYNC-LOG.md` §七。
- 2026-12-05 04:33（it-en fix1b，FIX1 本轮）：round1 F1/F2/F3
  修复重渲染（print 12,072,251 B `8787a623…`、web 1,072,866 B
  `3e26d624…`、text.md 44,155 B `15aeb365…`）；门禁全绿
  （freeze 8/8、p8 150/150 CLEAN keydiff=[15, 150]、occlusion 0、
  boxtitle 0 DEFECT、spill 0 SPILL、文字层各 44,784 B 一致、
  P8 9.75pt）。源码改动系前任 fix 员 01:58:55 落地（F1
  content34.py:105、F2 content8.py:62、F3 content12.py:172/:233），
  本轮核验后采用，未再改源码。print/text 与 04:19 渲染逐字节
  相同；web 两次运行差 6 B（webpdf 非字节稳定），以盘上现值
  （`3e26d624…`）为准。详见 `FIX1-LOG.md`。
- 2026-12-05 10:31（it-sync-A，本轮）：core-it fix9 build 15 +
  fix10 build 16 同步重渲染（源码 6 改：P2 presepe、P4 pareggio/
  rimonta/girone、P6 copertura 五词入正文，Q18 题干加 `(andare)`，
  键 `andiamo` 不变；print 12,072,464 B `86336798…`、web
  1,073,077 B `4b0344bb…`、text.md 44,516 B `0e017bb4…`）；门禁
  全绿（freeze 8/8、p8 150/150 CLEAN keydiff=[15, 150]、occlusion 0、
  boxtitle 0 DEFECT、spill 0 SPILL、文字层各 45,162 B 一致、P8
  9.75pt）。8 卡全目检通过。详见 `SYNC-LOG.md` §八。
- 2026-12-05 13:49（it-en fix2，FIX2 本轮）：Q15 还原 13→14
  重渲染。协调员裁定：Q15 正确键是 14（F3 误读教育部汇总表；
  Molise DGR 124/2026 证明 Molise 12 月 7 日停课）。源码两改
  （`content12.py:172` 段落 `sospese in 13`→`sospese in 14 tra
  regioni e province autonome`、开放名单删 Molise 剩 7 个；
  `content12.py:233` Q15 键 13→14 + note 13→14；Q15 语境 13
  零残留）；print 12,072,460 B `f1edbdd3…`、web 1,073,078 B
  `412108eb…`、text.md 44,508 B `7187401f…`。门禁除 adjudicate
  外全绿（freeze 8/8、p8 150/150 CLEAN keydiff=[150]、occlusion 0、
  boxtitle 0 DEFECT、spill 0 SPILL、文字层各 45,154 B 一致、P8
  9.75pt）；adjudicate FAIL `['content12.py']`——唯一差异为 F3a
  另加的 Sicily 复课附加句（核心无此句），本次按裁定范围未动，
  删留待协调员定夺。详见 `FIX2-LOG.md`；门禁日志在
  `hidden_files/w50/scratch-it-fix1-q45/`（`gates-fix2-en.json`）。

## 附注

- 本版**未定稿**：交付的是可校对的成品，定稿须另派独立全量校对
  一整轮零问题。本轮未跑 insert.py，未 commit，未 push，未发 Discord。
