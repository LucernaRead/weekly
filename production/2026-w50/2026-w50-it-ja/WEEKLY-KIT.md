# WEEKLY-KIT — La Lucerna VOL.7 · IT 扩散 C 组 · 读者日语 · 2026-W50

Edition：`2026-w50-it-ja`（目标语 it，读者母语 ja）。
刊期：2026-12-07–2026-12-13。VOL.7。
核心：`production/2026-w50/core-it/`（round8 零问题定稿，2026-12-05
10:09 UTC；build 16，fix9 + fix10 已落地；本版已同步 fix9+fix10
源码，见下文“同步记录”）。
核心指纹（build 16，本轮同步前实测；核心 fix9/fix10 成品即 build 16）：
print `La-Lucerna-VOL7.pdf` 12,066,379 B，sha256
`0b566ad7d79ce468e81597f625bd155950bc10dddaafdf5cd9406666d8e4cfd1`；
web `La-Lucerna-VOL7-web.pdf` 1,067,157 B，sha256
`719354c1ad005ba953ad40637ebacd26b686498f67f8beb1fb918b44d547a41c`；
text `2026-w50-it.text.md`（核心目录内同名文件）44,032 B，1658 行，sha256
`90914e8432e379ddd32433da255cea74787aeeebf5c0c1f700464c9706f6b622`。
意大利语正文、数字、事实与答案键全部冻结自核心——只把讲解层按日语原生重写
（简繁中文版各自原生，绝不互译；本版与 zh-cn/zh-tw 版无任何互译关系）。

制作：`hidden_files/w50/scratch-it-fanout-C/`（transform_it_c.py +
tables_ja.py + furniture_it_c.py + export_it_c.py + adjudicate_it_c.py，
W50 IT 扩散机具）。上一任 attempt 在 2026-12-01 17:15/17:20 完成 transform
（ja1/ja2 两轮）与 run.py；本轮接续完成 freeze baseline、渲染、全部门禁、
目检与 KIT。ja2 为出厂态（SVG 时间戳 17:20；门禁在本轮渲染后独立重跑）。
注意：it-zh-cn / it-zh-tw 目录内的 render.py 是核心 render.py 的逐字节
副本（BASE 指向 core-it），绝不能运行；各版渲染前一律用
render_it_template.py 重新生成 print-only render.py（ja 版 render.py
已按此生成）。

## 交付物

- Print PDF：`La-Lucerna-VOL7-it-ja.pdf`，19,132,635 B，8 页，sha256
  `3c11d0e41aa4ec667a612d9964e38034c822358b3a1a2cba3b62a553d6c25efe`（ja-fix
  2026-12-05 渲染后；此前 19,132,946 B，`ab29167c…`）。
- Web PDF：`La-Lucerna-VOL7-it-ja-web.pdf`，1,484,503 B，8 页，sha256
  `e74f6a930a8ef1a13daf0be59d439a401d2719cd81ef89ed9ce558de77c76348`（ja-fix
  2026-12-05 渲染后；此前 1,485,059 B，`c3acd400…`）。
- Text：`2026-w50-it-ja.text.md`，47,054 B，1331 行，sha256
  `3c6f4bef524d2c93e46409c7c12b316426d1b5e0030a3e7a8ee3e1616ca52710`
  （ja-fix 2026-12-05 渲染后；此前 47,105 B，`4ff2fa39…`，1331 行）
  （含 Answers 附录 1–150 与 7 幅图片说明 + 出处；登记表页分布
  {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}，与核心一致）。
- Cards：`cards/` P1–P8 PNG 1950×2700，共 7,576,161 B（fix9+fix10
  同步后；此前 7,505,485 B）。
- SVG sha256（ja-fix 2026-12-05 渲染后实测；仅 p4 变，其余与 fix9+fix10 件逐字节相同）：p1
  `5d8b4c436eeba0ffb6b7101f4ffe9de9d6f8a4650e99e313072320b87a186a2a`、
  p2 `f5600751da31d9295668fdc3d74bc70ded9bb5a49ce6de630d80c27789fe97c0`、
  p3 `ae07cd886a33f052d4653674c696a8e0b368eae7e8a3c891a8e46ff505195cd6`、
  p4 `c2f7f42d092b17e301ce7948f61f0fefa25bc7690f6bc56b1537b873a4552c72`、
  p5 `37d340d28b954f7454a1705d70e4d61855fd3db99896c21bd665113867d0db76`、
  p6 `f2f860f4b21d1f8707ff8f0c3471ea2f0866c9d5c3e750c0ee9d0baddda0d452`、
  p7 `c71ecbba426fee1958ac69aff37cfa8561c1d8baa78b189f048e10e64974ab8d`、
  p8 `49c3987f2edd3c095f0cbfb23305d7306f46af86f7efff281b33ee2f81cdddfd`。
  （ja-fix 本轮仅 p4 变；p7/p8 与 12-02 所列不同是 ja-fix1 所致，
  fix1 自己的 `gates-ja.json` 已列这两个值，与本轮产物逐字节相同；
  p1/p3/p5 与 12-02 逐字节相同。fix9+fix10 同步轮仅 p2/p4/p6 变。）
- ABSTRACT.txt：日语单行，无 ASCII 双引号。
- 练习 150 题：A2 47 / B1 70 / B2 33；model words 91。
- TO-FILL 7 处原样保留（见下文“TO-FILL 7 处”一节）。
- svglib 变体 JP（含 W49 en-ja kinsoku 处理块）；日语讲解层用 Noto Sans/Serif CJK JP。

## 制作经过（沿用 ko 轮修复，ja 未出新缺陷）

- ko 轮发现并修复的两处问题已入共享机具，ja 自动受益：
  (1) transform 的 SEG 裸子串 fallback 会把 P1 栏头 `LA PAROLA DELLA
  SETTIMANA` 误改——已删除 fallback，SEG 只做引用字面替换；P1 栏头
  按 W49 it-ko 先例留意大利语（22pt 盒内加译文会溢出）；P7 栏头
  `LA PAROLA　今週のことば` 正常加注。
  (2) adjudicate_it_c.py 的 TYP/INSTR 共用意大利键值覆盖 bug——TR 池
  已改为各表并集。
- ja1 → ja2：P4 窄盒 `LA CLASSIFICA　DOPO 13 GIORNATE`（U+3000）去日语
  译注、只留意大利语（ko 轮同源修复：窄盒译文溢出页边）；P6 全宽 26pt
  标题 `LA CLASSIFICA DOPO 13 GIORNATE`（空格）保留译文
  `13節後の順位表`；P1 `IN QUESTO NUMERO　目次` 加注后盒内无溢出
  （boxtitle 0 DEFECT 复核）。
- 渲染取锁串行（render_ja.sh：noclobber 取锁、读回验 token、每 5 秒
  轮询、释放前验 owner；等 5 次约 25 秒取到；渲染前查内存 ≥500MB，
  实测可用 1499MB）。取锁前一次前台 wait_lock.sh 调用被服务重启打断
  （未取到锁、无残留），改由后台 render_ja.sh 全程驱动取锁→渲染→
  webpdf→释放，一次完成。

## 门禁结果（2026-12-02 轮，fix8 同步后；现产物门禁见下文新“同步记录”）

- `freeze.py baseline`（核心自复现）：**8/8 SVG byte-identical**
  （freeze-baseline-ja.log；核心 SVG 未动）。
- `freeze.py diff` 核心 vs 本版（gates-ja.json；freeze-diff-ja.json）：
  新增 CJK 3325 字（日语讲解层合法引用）、新增 Latin 串 249，
  全部为讲解层；删除串同为意大利语讲解层（核心讲解为意大利语）。
  （同步后重跑：Latin 249 = 同步前 245 + 4 条核心修正串——added
  `18.20` ×3 + `6ª` 排名句 ×1，removed `17.30` ×3 + `7ª` 排名句 ×1；
  核心 SVG 仍为 fix7 build 13，待 fix8 重渲染核心 build 14 后再对
  一次即回 245 口径。）
- 冻结裁决 `adjudicate_it_c.py`：**PASS**（adjudicate-ja2.log）。
  Layer A 源字面差分 0 未解释；Layer B 渲染串 0 未解释。
- `p8.py compare` vs 核心：**CLEAN**，150/150 noted，missing=[]，
  extra=0，keydiff=[150]（Q150 注解改向，信息性）。
- `occlusion_audit.py`：自检 OK（6 类 planted 全触发，干净对照静默）；
  **0 flags**，核心 0 flags，NEW vs core 0（occlusion-ja2.json）。
- `boxtitle_check.py`：**0 DEFECT**，24 titles，239 body lines
  （boxtitle-ja2/）。
- `spill_sweep.py`：**0 SPILL**，29 boxes，84 candidates，84 OBSERVE
  （spill-ja2/）。
- Print/Web 文字层：各 8 页，各 **47,518 B，逐字节相同**（pdftotext）。
- P8 最小字号：print 与 web 均为 **9.75pt**（PyMuPDF 实测，恰为下限，
  与核心同）。
- `.text.md` 答案：distinct 150，missing=[]，extra=[]。
- 8 卡目检：P1–P8 逐张看过——masthead、日语副标、栏头译文、练习区、
  图表、答案附录均无溢出/重叠/截断；P4 classifica 盒与 P6 全宽标题
  均在位；P8 答案 113–150 与 RISPOSTE 附录完整。P2 栏末
  “E a scuola? Lunedì 7 dicembre le”一行悬句与核心卡片逐字相同，
  属核心版式原样携带，非本版缺陷（已对核心 P2 卡片核对）。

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
（注：P7 读者来信栏为编辑部示例，已按核心披露句译出日语说明；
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

## 同步记录（it-sync-B，core-it fix8，2026-12-02 19:19–19:22 UTC）

- 改动仅一处：`content56.py:184`
  `Nel ranking stagionale l'Italia è 7ª con 9,214 punti.` →
  `… è 6ª con 9,214 punti.`；`content12.py` 的 `18.20` 三处一字未动。
  改后全版 `7ª` 零残留，`6ª` ×2（排名句 + 原有欧冠句）。
- 渲染：取锁 `it-sync-B-ja`（约 19:19:40Z 取到）、`run.py` rc=0 /
  TOTAL 150、`render.py` + `webpdf.py` rc=0、`.text.md` 重导；仅 p6
  SVG 变化（`a8568299…` → `64f41d81…`），其余 7 张逐字节相同。
- 门禁（同步后全部独立重跑）：freeze baseline 8/8；freeze diff
  rc=0（见上）；adjudicate **PASS**；p8 extract 150/150、p8 compare
  **CLEAN**（keydiff=[150]）；occlusion **0 flags**；boxtitle
  **0 DEFECT**（24 titles，239 body lines）；spill **0 SPILL**
  （29 boxes，84 candidates，84 OBSERVE）；溢出扫查 0 flags；print/web
  文字层各 47,518 B 逐字节相同；P8 最小字号 9.75pt；`.text.md` 答案
  distinct 150。P6 卡片已目检（UEFA 框 `6ª` 在位，无溢出）。
- 新产物 SHA/尺寸见上文“交付物”；详见本版 `SYNC-LOG.md`。

## 同步记录（it-sync-B，fix9+fix10，2026-12-05 10:12–10:21 UTC）

- 改动六处（意大利语冻结正文/题干照搬核心 build 16；讲解层未动）：
  `content12.py:170` P2 加 presepe 句、`content12.py:244` Q18 题干加
  `(andare)`（键 `andiamo` 不变）、`content34.py:124` P4 加 pareggi 句、
  `content34.py:126` P4 加 rimonta 句、`content34.py:127` P4 加 girone 句、
  `content56.py:126` P6 加 copertura 句。`6ª` 排名句未动。
- 取锁 `hidden_files/w50/render.lock.d`：`it-sync-B-fix9fix10
  2026-12-05T10:12:43Z pid=15243`，32 次轮询后 10:15:19 取到；四版
  同一持有内串行渲染，本版 10:19–10:21:00（run.py rc=0 TOTAL 150，
  render.py + webpdf + export rc=0）。锁 10:21 后验 token 释放。
- 门禁（全部独立重跑；核心快照为 build 16 态）：freeze baseline
  **8/8**；freeze diff rc=0（新增 CJK 3397、Latin 248，核心修正串全 0）；
  p8 extract **150/150**、p8 compare **CLEAN**（keydiff=[150]）；
  boxtitle **0 DEFECT**（24 titles，248 body lines）；spill **0 SPILL**
  （29 boxes，87 candidates）；sweep 0 flags；print/web 文字层各
  **48,002 B** 逐字节相同；P8 最小字号 **9.75pt**；`.text.md` 答案
  distinct 150。8 卡已逐张目检（P2 presepe + Q18 `(andare)`、P4
  三句、P6 copertura + `6ª` 均在位）。
- **两项既有缺陷未过（均来自 ja-fix1，2026-12-05 01:52；本轮未引入、
  未修）**：(1) occlusion **3 COVER flags**（P4：E TU? 日语第 2 行被
  赛程表行带横切，`'リア語で'` 69%、`'2'` 77%、`'文書いてください。'`
  65%）；(2) adjudicate **FAIL**（Layer A 仅：未解释 REMOVED 3 条
  核心 P8 意大利语题干、ADDED 4 条日语译文；Layer B 0/0）。证据：
  fix1 自己的 `occlusion-ja.log` / `adjudicate-ja.log` 已有完全相同
  的 3 flags 与 3 removed + 4 added；12-02 同步时两项均为 PASS/0。
  两项的修法（P4 版式调整 / P8 题干翻译的 freeze 政策裁定）须协调员
  另派 fix，不属本次同步范围。
- 产物（现盘为准）：print 19,132,946 B `ab29167c…`；web 1,485,059 B
  `c3acd400…`；text 47,105 B `4ff2fa39…`（1331 行）；cards 合计
  7,576,161 B。SVG 8 张本轮仅 p2/p4/p6 变（p7/p8 为 ja-fix1 所致，
  见上文“交付物”注）。
  详见本版 `SYNC-LOG.md`（新附“同步 fix9+fix10”一节）。
- **本版现未达到入仓定稿条件**（occlusion 3 COVER + adjudicate
  FAIL 均未过）；同步完 ≠ 定稿：round1 全量校与两项既有缺陷的 fix
  均待协调员另派。

## fix 记录（it-ja-fix，2026-12-05 12:05–12:22 UTC；修 ja-fix1 两项既有缺陷）

- 改动（详见本版 `FIX-LOG.md`）：(1) P4 E TU? 日语读者行缩为一行
  `12月13日の試合を2文で書こう。` + 行距收紧（盒高 263.5→222.5，
  盒底 1190.95→~1149.95）；(2) freeze 裁定记录补登记（NOTES 补 3 条
  P8 注、SEG girone 两条值「決まる」→「決まった」、EVOUS_EXTRA
  `content34.py#2` 改为新的一行读者行），不把 P8 题干译回意大利语。
- 取锁 `hidden_files/w50/render.lock.d`：等锁员 11:10Z 起跑（40 分钟
  上限），经 zh-cn-sync-c-fix1、it-es-fix1b、it-ru-fix 三任持有后
  12:02:54Z 取到（`it-ja-fix 2026-12-05T11:42:19Z pid=2452`，后刷新
  为活 keeper pid=24260）；渲染 12:05:32–12:06:04Z（run.py rc=0
  TOTAL 150，FLOW OVERFLOW 0 条，render.py + webpdf + export rc=0，
  verify_jafix.py PASS）。门禁后验 token 释放。
- 门禁（全部独立重跑）：freeze baseline **8/8**；freeze diff rc=0
  （新增 CJK 3380、Latin 248，核心修正串全 0）；p8 extract **150/150**、
  p8 compare **CLEAN**（keydiff=[150]）；**occlusion 0 flags**（3 COVER
  已清）；boxtitle **0 DEFECT**（24 titles，244 body lines）；spill
  rc=0（仅 observe）；sweep 0 flags；**adjudicate PASS**（Layer A
  未解释 REMOVED 0 / ADDED 0；Layer B 0/0）；print/web 文字层各
  **47,949 B** 逐字节相同；P8 最小字号 **9.75pt**。
- P4 目检：E TU? 盒日语行一行在位、无横切；实测日语基线 y=1132.04，
  墨迹底 ~1139，赛程表首行带顶 y=1156，净空 ~17px。
- 产物（现盘为准）：print 19,132,635 B `3c11d0e4…`；web 1,484,503 B
  `e74f6a93…`；text 47,054 B `3c6f4bef…`（1331 行）；SVG 仅 p4 变
  （`c2f7f42d…`）。本轮 ≠ 定稿：round2 全量校对另派。

## 附注

- 本版**未定稿**：交付的是可校对的成品，定稿须另派独立全量校对
  一整轮零问题。**现另有两项既有缺陷未过**（P4 occlusion 3 COVER +
  adjudicate FAIL，均为 ja-fix1 所致，见上文新“同步记录”），
  本版现未达到入仓定稿条件。本轮未跑 insert.py，未 commit，未 push，
  未发 Discord。
