# WEEKLY-KIT — La Lucerna VOL.7 · IT 扩散 A 组 · 读者德语 · 2026-W50

Edition：`2026-w50-it-de`（目标语 it，读者母语 de）。
刊期：2026-12-07–2026-12-13。VOL.7。
核心：`production/2026-w50/core-it/`（已定稿，round8 零问题；build 16）。
核心指纹（2026-12-05 实测 build 16，未动）：
print `La-Lucerna-VOL7.pdf` 12,066,379 B，sha256
`0b566ad7d79ce468e81597f625bd155950bc10dddaafdf5cd9406666d8e4cfd1`；
web `La-Lucerna-VOL7-web.pdf` 1,067,157 B，sha256
`719354c1ad005ba953ad40637ebacd26b686498f67f8beb1fb918b44d547a41c`；
text `2026-w50-it.text.md`（核心目录内同名文件）44,032 B，sha256
`90914e8432e379ddd32433da255cea74787aeeebf5c0c1f700464c9706f6b622`。
意大利语正文、数字、事实与答案键全部冻结自核心——只把讲解层按德语原生重写
（简繁中文版各自原生，绝不互译；本版与 zh-cn/zh-tw 版无任何互译关系）。

制作：`hidden_files/w50/scratch-it-fanout-A/`（map_it_A.py +
apply_fanout_it_A.py + adjudicate_it_A.py + export_it_A.py +
run_gates_it_A.py，W50 IT 扩散 A 组机具）。前序 attempt 完成 fan-out、
SVG 构建与渲染（print/web 04:54–04:55）；本轮接续员独立重跑全部机械门禁、
8 卡目检与 KIT（前序接续员 04:59 被取消前已跑过一轮门禁，本轮重跑结果
与之逐字节一致，见 gates-de.json 与 gates-de.prev.json 的 diff）。
FIX1 又于 2026-12-05 07:00 UTC 重渲染（run.py + render.py + .text.md
重导，见 FIX1 一节）；FIX2 又于 2026-12-05 07:19 UTC 重渲染（只修 Q18，
见 FIX2 一节）；本节“门禁结果”已按 FIX2 后最终产物更新。

## 交付物

- Print PDF：`La-Lucerna-VOL7-it-de.pdf`，12,074,130 B，8 页，sha256
  `4f8c1d51cc6e88ef4919664e1149baa71f759e2d6738ac2e0abf65802076f004`。
- Web PDF：`La-Lucerna-VOL7-it-de-web.pdf`，1,074,762 B，8 页，sha256
  `5a8f9d7dd9f1dbef2f0527a38b54ad2a1434d904d11d73b8b65b3147c33956a0`。
- Text：`2026-w50-it-de.text.md`，45,351 B，1323 行，sha256
  `ce68c6a06c5cecdb28049cf39bbeb5060b05d1c4a0ea41cf590a120b2038b0b1`
  （含 Answers 附录 1–150 与 7 幅图片说明 + 出处；登记表页分布
  {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}，与核心一致）。
- Cards：`cards/` P1–P8 PNG 1950×2700，合计 7,105,633 B。
- （以上三产物为 fix9+fix10 同步重渲染 2026-12-05 10:32–10:33 UTC
  产物，见 FIX9+FIX10 一节；FIX2 指纹 print `08012f6f…` /
  web `e0334a4f…` / text `d2cc55cb…` 已作废。）
- ABSTRACT.txt：德语单行，无 ASCII 双引号。
- 练习 150 题：A2 47 / B1 70 / B2 33；model words 91。
- TO-FILL 7 处原样保留（见下文“TO-FILL 7 处”一节）。
- svglib 变体 latin（读者德语，Newsreader 拉丁 + Noto Sans）；德语讲解层
  用 Newsreader/Noto Sans。

## 制作经过（本轮唯一修复：两盒标题译文出框——前序轮次已修，本轮复核）

- 前序 gates 其余全绿，唯 `boxtitle_check.py` 报 **2 DEFECT**：
  P1 `LA SETTIMANA IN CIFRE　DIE WOCHE IN ZAHLEN` 出框、P2
  `LA FRASE PER RICORDARE　MERKE DIR` 出框（核心同盒 −18.0px 余量）。
  根因：map 给两单栏奶油盒标题追加读者语译文，译文画成第二段 run、
  超出 422.5px 盒宽；P2 在 tsize 21.5 下仅余约 55px，任何有意义的
  译文都放不下；en/fr/es 同类。
- 修复（fix_boxtitles.py，2026-12-02）：四版 content12.py 两标题恢复
  核心原文（`LA SETTIMANA IN CIFRE` / `LA FRASE PER RICORDARE`），
  map_it_A.py 删除 8 条 TR（194→192 键）并补 docstring。先例：
  P5 `IL PIANO DELLA SETTIMANA`、P4 `LA CLASSIFICA DOPO 13 GIORNATE`、
  `IN QUESTO NUMERO` 同为 width-forced bare（不加译文）；盒内正文、
  桥接与注释的读者语译文全部保留。
- 复核：verify_map.py 四版 OK（TO-FILL 7）；adjudicate_it_A.py 四版
  PASS；.text.md 四版重导；de 重跑 run.py rc=0（TOTAL 150，
  仅一条 P8-keys FLOW OVERFLOW 警告，见下文裁定）。
- de run.py 警告：`!! FLOW OVERFLOW [P8-keys] col 3 y=2546 need 30 bottom
  2552`——Q150 注记两行，末行基线 y=2579.8，页脚文字 y=2624，约 44px
  间隔；occlusion 0 flags（墨迹未入页脚带），内容完整无截断；本轮
  P8 卡片目检确认 Q150 注记完整、与页脚间隔清晰——裁定为良性。

## 门禁结果（FIX2 后最终轮，2026-12-05 07:19 UTC 渲染产物，gates-fix2.json）

- `freeze.py baseline`（核心自复现）：**8/8 SVG byte-identical**
  （freeze-baseline-en.json；核心 SVG 未动，核心指纹与 KIT-en 所载一致）。
- `freeze.py diff` 核心 vs 本版（gates-fix2.json；freeze-diff-de.json）：
  新增 CJK 44 字（全为 U+3000 全角空格）、新增 Latin 串 381，
  全部为讲解层；删除串同为意大利语讲解层（核心讲解为意大利语）。
  较 fix1 轮 380 多 1：Q18 题干串旧串去、新串加（"(andare)"），净 +1；
  旧 PAGINA 分隔符与核心相同，本就不计入新增。
- 冻结裁决 `adjudicate_it_A.py`：fan-out 轮 **PASS**；FIX1 后重跑为
  **FAIL ['content8.py']，唯一差异 content8.py:131**——反向还原得
  `— SEITE {pg} —`，核心为 `— PAGINA {pg} —`。此为 fix1 ⑤ 的有意
  改动（P8 分隔符改德语，`tools/tables.json` 德语模板同为 SEITE）；
  该行是源码家具格式串、不在 map 翻译键内，故反向还原无法恢复
  PAGINA；其余文件全部通过。此 FAIL 是修复的预期后果，不是回归。
- `p8.py compare` vs 核心：**CLEAN**，150/150 noted，missing=[]，
  extra=0，keydiff=[150]（信息性：Q45/Q134 键已与核心一致，不再列入；
  仅余 Q150 键为写作题注，core `✓` →
  本版 `(offene Aufgabe, Mustertext unten)`；答案键未变。同 it-ja KIT
  keydiff=[150] 的裁定口径）。
- `occlusion_audit.py`：自检 OK（6 类 planted 全触发，干净对照静默）；
  **0 flags**，核心 0 flags，NEW vs core 0（occlusion-de.json）。
- `boxtitle_check.py`：**0 DEFECT**，24 titles，207 body lines
  （boxtitle-de/；修复前 2 DEFECT，修复后复核为 0）。
- `spill_sweep.py`：**0 SPILL**，29 boxes，61 candidates，61 OBSERVE
  （spill-de/）。
- Print/Web 文字层：各 8 页，逐页一致（`pdftotext -layout` 各 **100,673 B**
  逐字节相同；plain pdftotext 各 **45,796 B** 逐字节同，fix1 为 45,787 B，
  +9 B 恰为 "(andare)"；PyMuPDF 各 93,984 B 逐页相等）。
- P8 最小字号：print 与 web 均为 **9.75pt**（PyMuPDF 实测，恰为下限，
  与核心同）。
- `.text.md` 答案：distinct 150，missing=[]，extra=[]；19 项修复字符串
  核查全 true（fix1 的 14 项仍全 true；新增 Q18 三项——新题干
  `"18. Noi ___ (andare) al mercatino di Bolzano."` 在 text.md 与两份 PDF
  均在，旧题干 text.md 0 命中，键 `"18. andiamo — andare: noi andiamo al
  mercatino"` 在位）。
- P8 简析 8 处逐项核对（pt-zh 漏译教训）：核心 RISPOSTE 附录中带
  “— …”简析的长答案共 8 处（Q15、Q45、Q46、Q58、Q67、Q72、Q81、
  Q133），本版 8 处全部在位、简析已译成德语，无漏译、无丢失。其中
  Q45/Q46 末尾的 `Soggetto + verbo + …` 句式标签按 map_it_A.py 明文
  冻结（意大利语语法元术语，W49/W50 it-ko/de-en/pt-en 先例；it-pt
  版同样保留意大利语原文），其余 6 处简析全文已译。
- 8 卡目检（FIX2 后重检，2026-12-05 07:20 UTC 逐张看过）：P1–P8——
  masthead、德语副标、栏头译文、练习区、图表、答案附录均无溢出/重叠/
  截断；两修复盒标题完整落在奶油盒内；P8 答案 113–150 与 RISPOSTE
  附录完整，Q150 注记在页脚上方、间隔清晰；修复均在卡片上可见——
  P1 IN BREVE 三条意大利语、P5 Q80 意大利语题干、P6 “6ª con 9,214
  punti”、P8 SEITE 分隔符 ×8 与 Q45/Q134 意大利语键、**P2 Q18 新题干
  “Noi ___ (andare) al mercatino di Bolzano.”（一行排满、无折行）**、
  P8 答案 18 “andiamo” 键未变；P1 `IL GIRONE
  (TO-FILL)`、P3 Torino Film Festival 获奖者、P4 周一场比赛结果、
  P5 Sarà Sanremo 优胜者占位为核心原样携带，非本版缺陷。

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
（注：P7 读者来信栏为编辑部示例，已按核心披露句译出德语说明；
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

## FIX1 — 2026-12-05（已渲染，门禁全绿；修完≠定稿，仍须 round2）

- 源码核验（04:08 UTC）：round1 问题 ①–⑤在源码里**已全部是修复态、零改动**
  （四份 content 文件 01:55:23 UTC 已改过）：`:183` 为 6ª 且源码无 7ª；
  Q45 键 “Santa Lucia è domenica 13 dicembre.”、Q134 键 “Il sorteggio è a Belfast.”；
  Q80 题干 “I finalisti di Sanremo Giovani sono sei. Vero o falso?”；
  P1 IN BREVE 三条全意大利语；P8 分隔符 “— SEITE {pg} —”。⑥⑦⑧未动。
  详见 `hidden_files/w50/scratch-it-de-fix1/FIX1-LOG.md`。
- 前两轮锁超时未渲染：04:08:37–04:28:48 UTC（5 秒轮询 240 次）与
  04:32:19–04:53:17 UTC（1 秒轮询 1200 次，双锁条件）均超时停手；
  第三轮 04:56:14 取到锁、run.py 完成（TOTAL 150）后被 cron 超时中断
  在 render.py 启动前，锁已干净释放，SVG 已是新态、三产物仍为旧版。
- 本轮（第四派单）渲染完成：单锁协议（只认
  `hidden_files/w50/render.lock.d`），06:59:48 UTC attempt 1 取到锁
  （token `it-de-fix1-2026-12-05T06:59:48Z`，锁当时空闲；渲染前内存
  available 557 MB ≥ 500 MB 门）；06:59:52–07:00:48 UTC
  `render-fix1.sh`：run.py rc=0（TOTAL 150，ALL DONE；仍有一条
  P8-keys FLOW OVERFLOW 警告，见“制作经过”裁定，良性）、render.py
  rc=0、export_it_A.py rc=0（text.md 44,990 B，150 题）；SVG 指纹与
  FIX1-LOG §6 一致（p1 `2929688f…`、p5 `c4053ae4…`、p8
  `277b2617…`，p2/p3/p4/p6/p7 未变）；锁 07:00:53 UTC 验 token 后释放，
  无残留、无存活渲染进程。
- 三产物新指纹（见“交付物”）：print `d0fc012c…`（12,073,914 B）、
  web `0ac19154…`（1,074,523 B）、text `9102fec2…`（44,990 B）。
- 门禁（`scratch-it-de-fix1/gates-fix1.json`，07:01 UTC）：freeze
  baseline 8/8；freeze diff 新增 Latin 380（CJK 44 全 U+3000）；
  p8 extract 150/150；p8 compare CLEAN，keydiff=[150]；occlusion 0；
  boxtitle 0 DEFECT；spill 0 SPILL / 61 OBSERVE；print/web 文字层逐页
  一致（pdftotext 45,787 B 逐字节同）；P8 最小字号 9.75pt；text.md
  答案 150 distinct；14 项修复字符串核查全 true。8 卡目检 07:03 UTC
  逐张通过，五处修复均在卡片上可见。唯一非绿项：adjudicate 重跑
  FAIL ['content8.py']，仅 content8.py:131 一行，系 fix1 ⑤ 有意改动
  的预期后果（见“门禁结果”冻结裁决条）。
- 修完不等于定稿：仍须 round2 独立全量校对一整轮零问题。

## FIX2 — 2026-12-05（已渲染，门禁全绿；只修 R2-2；修完≠定稿，仍须 round3）

- 唯一改动（content12.py:243）：Q18 题干 `"Noi ___ al mercatino di
  Bolzano."` → `"Noi ___ (andare) al mercatino di Bolzano."`。体例与 P3
  练习 C 一致（`"La Scala ___ (aprire)…"`、`"La Prima ___ (andare)…"` 等，
  括号不定式紧跟填空线后）。答案键不动：content12.py:242 仍为
  `"andiamo"`，P8 答案 18 仍为 `18. andiamo — andare: noi andiamo al
  mercatino`。R2-1（Nota 5 词）未动，由 core-it fix9 另修。
  详见版内 `FIX2-LOG.md`。
- 渲染：单锁协议（只认 `hidden_files/w50/render.lock.d`），07:10:51–
  07:18:33 UTC 1 秒紧轮询 attempt 455 取到锁（token
  `it-de-fix2-2026-12-05T07:10:51Z`；其间持锁 de-pt-fix2 →
  en-sync-B-ja → sync-E-B2-fr-zh-cn）；渲染前内存 available 1239 MB
  ≥ 500 MB 门；07:18:35–07:19:24 UTC `render-fix2.sh`：run.py rc=0
  （TOTAL 150，ALL DONE；仍有一条 P8-keys FLOW OVERFLOW 警告，见“制作
  经过”裁定，良性）、render.py rc=0、export_it_A.py rc=0（text.md
  44,999 B，1323 行，150 题）；仅 p2 SVG 变化（`f2ca56a4…`），其余 7 张
  逐字节不变；锁 07:19:27 UTC 验 token 后释放，无残留、无存活渲染进程。
- 三产物新指纹（见“交付物”）：print `08012f6f…`（12,073,925 B）、
  web `e0334a4f…`（1,074,546 B）、text `d2cc55cb…`（44,999 B）。
- 门禁（`scratch-it-de-fix2/gates-fix2.json`，07:19–07:20 UTC）：freeze
  baseline 8/8；freeze diff 新增 Latin 381（CJK 44 全 U+3000；较 fix1
  多 1：Q18 题干串新旧替换净 +1）；p8 extract 150/150；p8 compare
  CLEAN，keydiff=[150]；occlusion 0；boxtitle 0 DEFECT；spill 0 SPILL /
  61 OBSERVE；print/web 文字层逐页一致（`pdftotext -layout` 各 100,673 B
  逐字节同；plain pdftotext 各 45,796 B，+9 B 恰为 "(andare)"；PyMuPDF
  各 93,984 B）；P8 最小字号 9.75pt；text.md 答案 150 distinct；19 项
  修复字符串核查全 true（含 Q18 新题干三处在位、旧题干 0 命中、键未变）。
  8 卡目检 07:20 UTC 逐张通过，Q18 新题干在 P2 卡片上可见（一行排满、
  无折行），P8 答案 18 键未变。
- 修完不等于定稿：R2-1 仍待 core-it fix9；全部修完后须 round3 独立全量
  校对一整轮零问题。

## FIX9+FIX10 — 2026-12-05（core-it build 15/16 同步重渲染；门禁全绿；修完≠定稿，仍须重校）

- core-it fix9（build 15：P2 `il presepe`、P4 `il pareggio`/`la rimonta`/
  `il girone`、P6 `la copertura` 五词补入正文）+ fix10（build 16：
  Q18 题干加 `(andare)`，键 `andiamo` 不变），核心 2026-12-05 10:09
  UTC round8 零问题定稿。本版源码 5 改（Q18 题干 round2 已有），
  讲解层未动；10:32–10:33 UTC 全量重渲染（run.py TOTAL 150、
  render.py rc=0）。门禁全绿：freeze 8/8、p8 150/150 CLEAN
  keydiff=[150]、occlusion 0、boxtitle 0 DEFECT（24 titles，207 body
  lines）、spill 0 SPILL（29 boxes，63 candidates）、print/web 文字层
  各 46,167 B 一致、P8 9.75pt、text.md 答案 distinct 150；头条溢出
  扫查 0 flags；8 卡全目检通过。产物：print 12,074,130 B
  `4f8c1d51…`、web 1,074,762 B `5a8f9d7d…`、text.md 45,351 B
  `ce68c6a0…`。详见 `SYNC-LOG.md`。

## FIX-R4-1 — 2026-12-05（仅改 KIT 文本；修完≠定稿，仍须 round5）

- 唯一问题 R4-1（proofread-round4.md）：KIT 顶部核心指纹仍为 fan-out 轮
  build 11 旧值（round6；print 12,066,157 B `5b7787f4…`、web 1,066,914 B
  `bde9d824…`、text 43,671 B `199bf83e…`），与已发货 build 16 核心不符。
- 修复：仅改 WEEKLY-KIT.md 文本——第 5–12 行更新为 build 16 磁盘实测值
  （round8 零问题定稿；print 12,066,379 B `0b566ad7…`、web 1,067,157 B
  `719354c1…`、text 44,032 B `90914e84…`，与 core-it KIT §3、FIX10-LOG、
  proofread-round8 逐字节一致）；全 KIT 通扫 build 11 / round6 旧指纹，
  其余各处均为正确历史记录（FIX1/FIX2 轮次、FIX9+FIX10 的 build 15/16），
  无残留。未改任何源码、未改任何产物文件（print/web/text.md、SVG 均未动）；
  修后三产物 SHA 与 round4 任务书一致、未变。详见
  `hidden_files/w50/scratch-it-de-fix1/WORK-LOG.md`。
- 修完不等于定稿：须 round5 独立全量校对一整轮零问题。

## 附注

- 本版**未定稿**：交付的是可校对的成品，定稿须另派独立全量校对
  一整轮零问题。本轮未跑 insert.py，未 commit，未 push，未发 Discord。
