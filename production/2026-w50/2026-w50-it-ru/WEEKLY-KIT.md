# WEEKLY-KIT — La Lucerna VOL.7 · IT 扩散 B 组 · 读者俄语 · 2026-W50

Edition：`2026-w50-it-ru`（目标语 it，读者母语 ru）。
刊期：2026-12-07–2026-12-13。VOL.7。
核心：`production/2026-w50/core-it/`（build 16，round8 零问题定稿，
2026-12-05 10:09 UTC；fix9 + fix10 已落地，见下文“同步记录”）。
核心指纹（本轮核验时实测，未动）：
print `La-Lucerna-VOL7.pdf` 12,066,379 B，sha256
`0b566ad7d79ce468e81597f625bd155950bc10dddaafdf5cd9406666d8e4cfd1`；
web `La-Lucerna-VOL7-web.pdf` 1,067,157 B，sha256
`719354c1ad005ba953ad40637ebacd26b686498f67f8beb1fb918b44d547a41c`；
text `2026-w50-it.text.md` 44,032 B，1658 行，sha256
`90914e8432e379ddd32433da255cea74787aeeebf5c0c1f700464c9706f6b622`。
意大利语正文、数字、事实与答案键全部冻结自核心——只把讲解层按俄语原生重写
（简繁中文版各自原生，绝不互译；本版与 zh-cn/zh-tw 版无任何互译关系）。

制作：`hidden_files/w50/scratch-it-ru-fanout/`（map_it.py +
apply_fanout_it.py + export_it_B.py + adjudicate_it_B.py +
run_gates_it_B.py + render.py，W50 IT 扩散 B 组机具）。
上一任接续员于 2026-12-02 07:44 完成本版构建（content 07:38–44，
SVG 8 张、.text.md、registry.json 齐全；freeze-diff 与 occlusion 预检已做），
渲染 07:45 启动即被取消，无 PDF。本轮接续完成渲染核查、持锁渲染、
全部机械门禁独立重跑、逐张目检、KIT 与 ABSTRACT。
本版 render.py 为 es-pt 式 print + webpdf 双出（核心 render.py 只出
print，不可直接套用）；content*.py 的 OUT 已重定向到本版目录；
svglib `_D5_READER` 按俄语读者走 Noto Sans（Cyrillic）。

## 交付物

- Print PDF：`La-Lucerna-VOL7-it-ru.pdf`，10,548,422 B，8 页，sha256
  `ef2c1b6ea7bf4b87be956005e76033169c7ab0ad52e8a89bea3cb7cfbfbb3257`（it-ru-fix
  2026-12-05 第二轮渲染后；此前 12,240,254 B，`0d1b86d5…`）。
- Web PDF：`La-Lucerna-VOL7-it-ru-web.pdf`，1,152,204 B，8 页，sha256
  `06743853c60deb604d05d7b1fc38696e43364740c7bcf94f20f1c2d0259807fb`（it-ru-fix
  2026-12-05 第二轮渲染后；此前 1,216,870 B，`d9434525…`）。
- Text：`2026-w50-it-ru.text.md`，50,807 B，1323 行，sha256
  `30d01bf9c85b384c61aa5869436e09ed5d9ef7690c62dced49639ff9eb7748f6`
  （it-ru-fix 2026-12-05 渲染后；此前 50,450 B，`08eadf94…`）
  （含 RISPOSTE 附录 1–150；登记表页分布 {1:10, 2:18, 3:18, 4:18,
  5:18, 6:18, 7:12, 8:38}，与核心一致）。
- Cards：`cards/` P1–P8 PNG 1950×2700，共 7,365,106 B（fix9+fix10
  同步后；此前 7,313,362 B）。
- ABSTRACT.txt：俄语单行，无 ASCII 双引号。
- 练习 150 题：A2 47 / B1 70 / B2 33；model words 91。
- TO-FILL 7 处原样保留（见下文“TO-FILL 7 处”一节）。
- SVG sha256（it-ru-fix 2026-12-05 第二轮渲染后门禁实测，见 gates-ru.json；
  p2/p4/p5/p7/p8 变，其余 3 张与 fix9+fix10 件逐字节相同）：p1
  `b4b734b5c9e4c91e247846058f8c777cd5171e4e4a5c9527b20a5b01dd8b9bd1`、
  p2 `ff58adf549d87588e4e44df5979fbd08940f95bf0dbc8122667d29bb7e9a66c8`、
  p3 `687b8dc6fe6cd51f655eb6a9a04e3a8c152ccf73e1d8d578689b3e5068aff025`、
  p4 `411ac4de98a0d2c796b29db8b0f63264dc20a43229f538313780ef267fb1c3ee`、
  p5 `d738f9c20fd1afb5eca6edc0f187ba67c04718955e4cd31fe48f2fca6210591d`、
  p6 `0ac97ada78fc95db1b1d05e331a13c94a6071c31935422560f3eee95463798a4`、
  p7 `d7a88970ace0e669ea588a8f230edbcc9e265d8d24774651fafee5f4ba492c24`、
  p8 `274e8769a4c52f065a3935ddfa6ae36ad98415e2ab3a56cb3f0c422cd0f9ca7f`。

## fix 记录（it-ru-fix，2026-12-05 12:40–12:55 UTC）

- 改动：13 处措辞对齐 map_it.py TR[ru] + P5 E TU 跟进句 + apply_fanout_it.py
  patch_ru 锚点 typo 修（见 FIX-LOG.md §1–§3）；渲染后门禁发现 P8-keys
  溢出与 match_set 指示语溢出，遂在版内 bslib4.py 加两处纯版式修：
  Flow.para 对 P8-keys 行距钳到 1.08、Flow.match_set 指示语折行
  （content8.py 已还原，adjudicate PASS）。
- 第二轮渲染 12:40–12:41Z：run.py rc=0 TOTAL 150、FLOW OVERFLOW 0 条、
  P8-keys 止于 y=2497；VERIFY-FIX PASS。
- 门禁 12:46–12:55Z 全绿：freeze 8/8、p8 150/150 compare CLEAN
  （keydiff=[150]）、occlusion 0 flags、boxtitle 0 DEFECT、spill rc=0、
  sweep 0 flags、adjudicate PASS；PDF 门：print/web 文字层逐页相同、
  pdftotext 各 52,054 B 逐字节相等、P8 最小字号 9.75pt。
- P2 目检：25–28. 题指示语两行在位、无溢出、无重叠。

## 制作经过

- 渲染核查（本轮）：8 个 SVG 时间戳 07:41–07:44 均早于两 PDF
  （10:47）；registry.json 150 题（A2 47 / B1 70 / B2 33，页分布与核心一致）；
  .text.md 答案附录 1–150 齐全无缺重；SVG 与 .text.md 自洽（每页均有西里尔讲解层）。
- 渲染锁：队列极长，本轮 10:02 起三轮等待约 44 分钟
  （de-nl-fix1 → de-ja-fix1 → fr-de-sync-q117 → fr-es-sync →
  it-pt-fix1 → core-ko-fix4 → fr-nl-sync-q117 → de-pt-fix1 →
  fr-it-sync → ja-fr-fix1；两次在锁空档瞬间被他人抢先，第三轮改用
  noclobber 紧轮询取锁成功）。取锁 10:46:33Z，token
  `it-ru-render-2026-12-02T10:46:33Z-pid45447`；render.py rc=0，
  8 页全出，web 文字层 51,471 B；验 owner.txt 仍是本人 token 后释放
  10:47:34Z。渲染时可用内存 963MB，磁盘 105G/150G（45G 空闲）。
- 门禁全部独立重跑（本轮，gates-ru.log；gates-ru.json），结果见下节。
  上一任的 freeze-diff / occlusion / p8-compare / boxtitle / spill
  预检结果与本轮重跑逐项一致。
- **Adjudicate FAIL（见下文专节）**：唯一不通过项，原因是核心源码
  `content56.py:183` 在今日 10:38 被他人单改 7ª→6ª、未重渲染——
  核心源码现与其自身 build 11 成品（SVG、text.md、KIT 均为 7ª）不一致。
  本版如实复现核心成品，未擅自改动（详见“Adjudicate FAIL 说明”）。

## 门禁结果（本轮全部独立重跑，渲染后最终轮；gates-ru.log）

- `freeze.py diff` 核心 vs 本版（gates-ru.json）：**rc=0**；
  新增 CJK 36 字，全为 U+3000（家具分隔符）；新增 Latin 串 199 条
  （工具按 CJK 版口径一律标 unexpected，属口径标注——本版读者语为
  俄语，新增主体为西里尔讲解层；Latin 串多为 P8 答案行中意大利语键
  与俄语注解的混合行，见下条）；删除串同为意大利语讲解层。
  各页（出现次数口径）：p1 +142/−17、p2 +156/−27、p3 +134/−27、
  p4 +122/−23、p5 +118/−26、p6 +136/−22、p7 +304/−38、p8 +1134/−153。
- 冻结裁决 `adjudicate_it_B.py`：**FAIL**（仅 `content56.py` 一行，
  见下节专述；其余 content12/34/56/7/8 + bslib4 均与核心一致）。
- `p8.py compare` vs 核心：**CLEAN**，150/150 noted，missing=[]，
  extra=[]，keydiff=[150]（150 为 Scrittura 注解改向，
  与 it-ja / it-pt 先例相同，信息性）。
- `occlusion_audit.py`：自检 OK（6 类 planted 全触发，干净对照静默）；
  **0 flags，核心 0 flags，NEW vs core 0**。
- `boxtitle_check.py`：**0 DEFECT**，32 titles，302 body lines
  （boxtitle-ru/）。
- `spill_sweep.py`：**0 SPILL**，29 boxes，117 candidates，117 OBSERVE
  （spill-ru/）。
- Print/Web 文字层：各 8 页，逐页字符数完全相同，各 **51,471 B，
  pdftotext 逐字节相同**。
- P8 最小字号：print 与 web 均为 **9.75pt**（PyMuPDF 实测，恰为下限，
  与核心同）。
- `.text.md` 答案：distinct 150，missing=[]，extra=[]。
- P8 简析逐项核对：150 条答案（提取 175 行，含换行续行）中 130 行
  带西里尔注解；其余 45 行无西里尔，均为意大利语动词范式/句型/
  算式注解（`essere: …`、`… al passato prossimo: …`、
  `Soggetto + verbo …`、`se + congiuntivo`、`35 − 33 = 2` 等），
  按 it-B 组约定原样保留意大利语（与 it-pt 组 38 条同一做法）。
- 目检（本轮，cards/ P1–P8 逐张）：**8/8 通过**，无溢出、重叠、
  压页脚、图片缺失。P1 头版 + 体育场图 + TO-FILL 栏；P2 桥日 +
  圣诞市场图；P3 斯卡拉 + Verdi 肖像 + Torino Film Festival TO-FILL；
  P4 赛程表 + 积分榜 + 1938 国家队图 + 两处 TO-FILL；P5 Mina 图 +
  Sanremo TO-FILL；P6 积分条形图 + UEFA 排名框；P7 三级语法栏 +
  Manzoni 肖像 + 读者来信（编辑部示例）；P8 综合评估 113–150 +
  RISPOSTE 1–150 四栏 + Vermeer 图 + 91 词范文。页脚均为
  `La Lucerna　ИТАЛЬЯНСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.7　ТЕКСТЫ НА ИТАЛЬЯНСКОМ
  ОБЪЯСНЕНИЯ НА РУССКОМ`，页码 `Страница N из 8`。

## Adjudicate FAIL 说明（核心源码单改，未重渲染；本版未擅改）

- 唯一差异行：`content56.py:183`，本版（反向还原后）为
  `Nel ranking stagionale l'Italia è 7ª con 9,214 punti.`，
  核心源码现为 `… è 6ª con 9,214 punti.`。
- 时间线（实测）：核心 SVG（build 11）2026-11-30 21:13 印 7ª；
  核心 text.md 与核心 KIT（“UEFA ranking (Italy 7th, 9,214 pts)”）
  均为 7ª；6 个已出 sibling（it-pt/nl/ja/es/fr/de）源码与 SVG
  均为 7ª；it-pt/it-nl 的 adjudicate 于今日 07:10 均为 PASS——
  当时核心源码仍为 7ª。核心源码 `content56.py` 仅此一文件在
  2026-12-02 10:38:12 被改 7ª→6ª，SVG/text.md/PDF 未动。
- 事实核查（本轮现查）：2026–27 赛季系数表（截至 11 月 26–27 日赛果）
  为 England 10.500、Portugal 9.900、Belgium 9.600、Germany 9.571、
  Türkiye 9.500、**Italy 9.214（第 6）**、Spain 9.125——
  Football Italia / Livescore / Yardbarker 均报 “Italy remain sixth”，
  BapLab 系数表同数。9,214 分对应第 6 名，不是第 7 名；
  P6 同框标题 “L'Italia insegue il quinto posto”（追第 5 名）也只与
  第 6 名自洽。**10:38 的源码改动在事实上是对的，但只改了源码，
  核心成品仍印 7ª。**
- 处理：本版**未**擅自改成 6ª。理由：(1) 本版任务是如实复现已定稿
  核心 build 11 的成品，核心成品、KIT 与全部 sibling 均为 7ª；
  (2) 单改本版会使本版与核心印张及全部 sibling 脱节，且未经
  SOP §8 循环（改源码 → 整期重渲染 → 从头全量校对）；
  (3) 正确归属是核心层：核心重渲染 + 新一轮独立全量校对，
  再视定稿结论决定 it 全家是否重 fan-out。**请协调员定夺**：
  若确认 6ª，则核心须重印、重校，it 家 12 版随之重做；
  若 7ª 另有依据，则把核心源码改回 7ª，恢复源码与成品一致。
  在协调员定夺前，本版按 7ª 交付（与核心成品一致）。

- **后续裁定（2026-12-05 01:30 UTC，见下文“同步记录”）**：协调员裁定
  **7ª 正确，6ª 错误**，原 2026-12-02 16:26「6ª 正确」裁定撤销——上文
  “事实核查”所引的第 6 名表是**五年系数欧冠附加名额表**（意大利
  9,214、西班牙 9,125），不是「ranking stagionale」赛季系数表；赛季表
  （11 月 26 日赛后）意大利 9,214 分列第 7。核心源码与本版源码均已改回
  7ª，`content56.py:183` 这一项 adjudicate 差异已消除；本轮重跑的其余
  adjudicate 差异见“同步记录”（均为与排名句无关的既有项）。

## 同步记录（it-sync-C7a，7ª 复核，2026-12-05 01:36–01:41 UTC）

- 协调员裁定（2026-12-05 01:30 UTC）：**7ª 正确，6ª 错误**，原 2026-12-02
  16:26「6ª 正确」裁定撤销。依据：赛季系数表（11 月 26 日赛后）意大利
  9,214 分第 7；「第 6」的表是五年系数欧冠附加名额表，另一张表。
- 本版源码曾于 2026-12-02 18:37 被改 7ª→6ª，未重渲染；本轮改回 7ª
  （`content56.py:183`），与产物（一直印 7ª）重新一致。`freeze baseline
  8/8` 证实源码重跑与现产物逐字节相同，**故未重渲染**；`18.20` 三处未动。
- 门禁（本轮全部独立重跑）：freeze baseline 8/8；freeze diff removed
  `17.30` ×3、added `18.20` ×3，added `6ª`/`7ª` 与 removed `7ª` 均为 0；
  p8 extract 150/150，p8 compare **CLEAN**（keydiff=[150]，信息性）；
  occlusion 0、boxtitle 0 DEFECT（32 titles，302 body lines）、spill
  0 SPILL（29 boxes，117 candidates）、sweep 0 flags；print/web 文字层逐页
  相同（pdftotext 各 51,471 B）；P8 最小字号 9.75pt。8 卡已逐张目检
  （P6 UEFA 框 `7ª` 在位，无溢出）。
- **Adjudicate 仍 FAIL（非本轮引入）**：`content56.py:183` 已消除（本版
  与核心源码现均为 7ª，逐行比对一致）；剩余差异均为 fan-out 既有项，与
  排名句无关，本轮未动（改动读者语注解/指令超出本次同步范围）：
  `content12.py:269` 与 `content34.py:211`（`instr="Abbina"` vs 核心
  `instr="Abbina le parole"`）、`content56.py:69`（注解混俄语
  `без телеголосования`）、`content7.py:35` 与 `content8.py:53`（俄语注解
  行）；另 `patch_ru` 在核心 `svglib.py` 正向校验处断言失败（工具与核心
  svglib 现状漂移），请协调员/工具维护方另查。本轮任务门禁（freeze /
  p8 / occlusion / boxtitle / print-web / P8 字号 / spill / sweep）全部为绿。
- 产物 SHA/尺寸未变，见上文“交付物”；详见本版 `SYNC-LOG.md`。
- 同步完 ≠ 定稿：round1 全量校仍待协调员另派。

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
（注：P7 读者来信栏为编辑部示例，已按核心披露句译出俄语说明；
核心 KIT §5 第 5 项：无真实来信到达，绝不虚构。另：P1/P7 的
“il girone”俄语词注写“группа определилась в воскресенье 6 декабря”，
是按刊期（12 月 7–13 日，抽签已过）写的，与 TO-FILL 待填一致，
非矛盾。）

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

## 同步记录（it-sync-B，fix9+fix10，2026-12-05 10:12–10:21 UTC）

- 改动六处（意大利语冻结正文/题干照搬核心 build 16；讲解层未动）：
  `content12.py:170` P2 加 presepe 句、`content12.py:243` Q18 题干加
  `(andare)`（键 `andiamo` 不变）、`content34.py:123` P4 加 pareggi 句、
  `content34.py:125` P4 加 rimonta 句、`content34.py:126` P4 加 girone 句、
  `content56.py:125` P6 加 copertura 句。
- **6ª 随核心改动落地**：本版源码此前为 6ª（01:49 纠回），但产物
  （2026-12-02 10:47 渲染）仍印 build 11 的 7ª；本轮重渲染后产物
  现印 `è 6ª con 9,214 punti`，与核心 build 16 一致；`7ª` 零残留。
  此前 C7a 项 `content56.py:183` 的 adjudicate 差异已消除。
- 取锁 `hidden_files/w50/render.lock.d`：`it-sync-B-fix9fix10
  2026-12-05T10:12:43Z pid=15243`，32 次轮询后 10:15:19 取到；四版
  同一持有内串行渲染，本版 10:17–10:18:40（run.py rc=0 TOTAL 150，
  render.py + export rc=0）。锁 10:21 后验 token 释放。
- 门禁（全部独立重跑；核心快照为 build 16 态）：freeze baseline
  **8/8**；freeze diff rc=0（新增 CJK 36、Latin 199，核心修正串全 0）；
  p8 extract **150/150**、p8 compare **CLEAN**（keydiff=[150]）；
  occlusion **0 flags**；boxtitle **0 DEFECT**（32 titles，302 body
  lines）；spill **0 SPILL**（29 boxes，118 candidates）；sweep 0
  flags；print/web 文字层各 **51,850 B** 逐字节相同；P8 最小字号
  **9.75pt**；`.text.md` 答案 distinct 150。8 卡已逐张目检（P2
  presepe + Q18 `(andare)`、P4 三句、P6 copertura + `6ª` 均在位，
  无溢出）。
- **Adjudicate 仍 FAIL（既有项，非本轮引入）**：`content12.py:269`
  与 `content34.py:211`（`instr="Abbina"` vs 核心
  `instr="Abbina le parole"`）、`content56.py:69`（注解混俄语
  `без телеголосования`）、`content7.py:35` 与 `content8.py:53`
  （俄语注解行）；另 `patch_ru` 在核心 `svglib.py` 正向校验处断言
  失败（工具与核心 svglib 现状漂移），请协调员/工具维护方另查。
- 产物（现盘为准）：print 12,240,254 B `0d1b86d5…`；web 1,216,870 B
  `d9434525…`；text 50,450 B `08eadf94…`（1323 行）；cards 合计
  7,365,106 B。SVG 8 张仅 p2/p4/p6 变，其余 5 张逐字节相同。
  详见本版 `SYNC-LOG.md`（新附“同步 fix9+fix10”一节）。
- 同步完 ≠ 定稿：round1 全量校仍待协调员另派。

## 附注

- 本版**未定稿**：门禁除 adjudicate 一项（既有项，见专节与“同步记录”）
  外全绿，目检 8/8 通过，但定稿须另派独立全量校对一整轮零问题
  （本轮未跑 insert.py，未 commit，未 push，未发 Discord；
  未跑 node lint.mjs --write，未手改 index.json）。
- 本版 it-ru 在 it-pt KIT 撰写时尚不存在（该 KIT 末尾曾记“全仓无该版”）；
  本版即其后新建的 it 家族最后一版。
