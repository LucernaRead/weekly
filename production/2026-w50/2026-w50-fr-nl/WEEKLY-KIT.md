# WEEKLY-KIT — Le Lucerna · 法语周报 VOL.7 · 荷兰语（nl）讲解版

- 目标语：法语（fr）；读者母语：荷兰语（nl）；期号 VOL.7，总第 7 期。
- 刊期：2026 年 12 月 7 日（周一）至 12 月 13 日（周日）；slug 周 `2026-w50`；frontmatter 周 `2026-W50`；weekStart `2026-12-07`，weekEnd `2026-12-13`。冻稿：2026 年 11 月 30 日（周日）。
- 刊名：`Le Lucerna`。版式：8 版，1950×2700，4 栏。
- 练习：150 道（P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42），分级 A2 52 · B1 75 · B2 23。P8 答案全部由登记表生成；印出注记 121/150（`tools/p8.py extract` 实测，parse: joined）。P8 E 节为法语→法语改写（与核心版一致，`stem_e1`–`stem_e5` 冻结）。
- 词汇表：6 组 gloss + 词表（节日、足球、电视）；金句 8 句，全部逐字出自本期 P1–P6 正文（核心版校验 8/8）；范文《Mon samedi 12 décembre》96 词，在 80–100 词要求内。以上均与核心版相同；仅讲解层为荷兰语（nl）。
- 讲解层：`expl.py` 全部本期原生荷兰语写就（非经中文转译），其中 5 条 `stem_e1`–`stem_e5` 为冻结法语改写句原文照用。家具字符串取自 `tools/tables.py furniture nl --target fr --week 2026-W50`。
- 构建方：fr-fanout-B 接续（2026-12-01，前任 23:59 断线后接手；pt/nl/ru 的 SVG 已出、PDF 已渲，槽位修复后 SVG 过期，本轮重跑 SVG→重渲染→重跑全部门禁）。**已定稿（proofread-round5.md，2026-12-05，结论：定稿——fix5 同步后重做的一整轮全量校对，零问题）。**（原句：本 KIT 不宣布定稿；定稿须另派独立校对一整轮全量零问题。）

## 一、内容

各版内容与核心版相同（P1 橄榄球国家锦标赛决赛法国 40-34 胜南非首夺冠军 + 预算第二主题 + 法甲第 12 轮闪讯 + 法国小姐预告 + 议程表；P2 最低工资 + 圣诞火车 + 圣诞孤独研究 + Téléthon 预告 + 斯特拉斯堡圣诞市场 + 日期说法；P3 里昂灯光节 + 法国小姐 2027 预告 + 周三电影；P4 橄榄球决赛复述 + 法甲第 12 轮全结果 + 第 14 轮预告 + 女手欧锦赛；P5 星学院第 14 季 + 参议院 3% 税 + 法国小姐青年角度；P6 预算深读 + 民调 + 日程图；P7 精讲/金句/诊所/读者园地/VOL.8 预告；P8 综合评估）。事实来源与图片（6 张公共领域图排入版面：P1 1920 年法国队合影、P2 勃鲁盖尔《雪中猎人》、P3 梅里爱《月球旅行记》、P5 夏雷雅典娜喜剧院海报、P7 利特雷版画、P8 阿特热巴黎街景）见核心版 KIT §三、§四，本版不再重复。

## 二、兑现 W49 承诺

与核心版 KIT §二相同：混合委员会结果已兑现（11 月 26 日周四失败，文本 12 月 7 日周一起回国民议会新读）；法甲第 12 轮赛果已兑现（9 场 33 球，积分榜 PSG 29、Paris FC 23、Marseille 21、Brest 21）；法国小姐 2027 已兑现为预告（12 月 12 日周六 Futuroscope，结果属 VOL.8）；真实来信未收到，沿用 W47/W48/W49 做法（截至付印未收到 VOL.7 投稿，VOL.8 将点评真实投稿；投稿只认用户直接发来的，不查邮箱）；Téléthon 总额与第 13 轮赛果归属 VOL.8（见 §六）。

## 三、构建与复现

构建目录：`production/2026-w50/2026-w50-fr-nl/`（由核心版 `core-fr` 复制 `*.py` + `assets/`，仅替换 `expl.py`；`content*.py`、`bslib4.py`、`run.py` 与核心版相同，标题字号补丁除外，见 §五）。构建与门禁解释器均为 `~/workspace/weekly-git/tools/venv/bin/python`（Pillow 13.0.0）。与核心版的差异：`svglib.py` 仅 `_D5_READER = "latin"`（核心为 `"cjk"`）一行不同；`render.py` 仅 BASE 路径与印刷 PDF 名两处不同。

复现：

```bash
cd ~/workspace/weekly-git/production/2026-w50/2026-w50-fr-nl
~/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/*.svg
~/workspace/weekly-git/tools/venv/bin/python render.py      # -> cards/*.png + La-Lucerna-VOL7-fr-nl.pdf
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL7-fr-nl-web.pdf
```

`.text.md` 由源稿导出器从 `content*.py` 源稿导出（非 PDF 反抽），见 `hidden_files/w50/scratch-fr/export_fr_w50.py`（复用 W49 核心版导出器 stub，含 P7 利特雷图注 stub-insert 修复）。本轮因槽位标题改短，`.text.md` 已按当前源码重导（仅 9 处槽位标题行变化，其余逐字节相同）。

## 四、门禁输出（实测，全绿；本轮在当前成品上重跑）

- `run.py` exit 0，零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`；TOTAL 150（按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23）。P8 keys 流止于 col 3 y=1994.6（底边 2560），Atget 图已放。
- `tools/occlusion_audit.py`：**0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）。
- `tools/p8.py extract --total 150`：印出注记集 **121/150**（parse: joined）。`p8.py compare`（对核心版 P8）：**noted=121 status=CLEAN keydiff=[150] missing=[] extra_count=0**。
- 冻结：`tools/freeze.py diff` 对核心版（fix5 后重跑复核）：新增 CJK 37 个，全为 U+3000（全角空格分隔符）；移除 464 条 / 新增 543 条（p1 +34/−25、p2 +53/−42、p3 +41/−37、p4 +59/−44、p5 +46/−35、p6 +38/−32、p7 +52/−36、p8 +220/−213；新增 Latin 串 497）；19 条 >60 字符的移除串逐条核对，全为讲解层/家具法语串（家具标语、日程栏注记、P7 编者注、P8 写作说明），每条均有对应荷兰语新增串；无冻结法语正文被移除。P2 含数字的移除串 14 条全为日程栏/家具法语行，无数字 figure 串被移除（recap 数字框冻结，见 §五）。
- 印刷版 PDF：8 页，**11,028,134 字节**，SHA-256 `4cff54e85db4366d1f55fa8aad8daf06e143c6c02c54f5c7922bcc1f1f56e421`。
- 网页版 PDF（`tools/webpdf.py`）：8 页，**1,129,428 字节**（< 7 MB），SHA-256 `c370e4c3e116f504c17ce58965fb1e6eb485763956277b82c2273a88fef21aa6`；`pdftotext` 印刷版/网页版文字层逐字节一致（不加 `-layout` 各 50,932 字节；`-layout` 各 105,346 字节）。
- 8 SVG SHA：p1 `b19b4222778ec2b0d39023da0bdef7bb97810b6ccdb9b5bb7a76b9577f4c350a`、p2 `1d2ab43a1528b26d2ecd65e0063ff09f62b21b4d98db4ee34a61844af85e16b3`、p3 `6f6e78fb4765f199f9ca780adfae9816b5772d96da733f11e147e3a7dec78eac`、p4 `79cb308f1be53e7058e2acc6487ba0da1820c66c4c32b8c3faba1ae266602689`、p5 `d49ce813bbb0e9490add0dba4439658887306c87ca04c654835c58e9778b587f`、p6 `c979a6427f86fce6ff503d8c6f4170b295848f2e349455d49878e0be93291432`、p7 `b4709cdb50c522aee22abd33b6db8328388b619c3ef61b5289ef0f374ddde0da`、p8 `132ef05835dabfdebbaec15941fe156ba90d8d71fbcedc790d86b0934e7097fc`。
- `.text.md`：`2026-w50-fr-nl.text.md`，**50,644 字节**，SHA-256 `165d5451e0c6fb2a5bc447166a99e0b0d3bbb510d86de022e048634931f8a382`（547 条目、150 题、Answers 附录 150/150 逐号核对齐全；图片说明 48 行）。
- `ABSTRACT.txt`：一行荷兰语，无 ASCII 双引号：Les Bleus kampioen 40-34, de begroting zonder akkoord, het Lichtfeest van Lyon, Miss France en de 40e Téléthon: een Frans weekblad voor Nederlandstalige lezers die Frans leren door te lezen — 150 oefeningen, A2–B2, 7–13 december 2026.
- P8 最小字号：**10.88pt**（PyMuPDF 实测，print/web P8 keys 区与整页最小值同为 10.88pt；≥ 9.75pt 下限，未达 11.25pt 目标值，属 SOP §1.1 第 4 步让步：P8 keys 字号 15→14.5pt，仍放不下即不再扩版）。
- 栏头出框扫查：**0 flags**（`sweep_text_overflow.py`：right>1890 或 y>2690）。
- P8 简析逐条核对：与核心附录逐题比对，简析无漏译；与核心完全相同的注记仅 3 条，均为语言中立内容——#17 `(tu → vas)`、#104 `(mettre → met)`（法语动词变位，键本身留法语）、#146 `(21 h 10)`（时间值）。
- 门禁输出存档：`hidden_files/w50/scratch-fr-fanout-B/` 下 `freeze-nl.{json,log}`、`p8-compare-nl.json`、`p8-extract-nl.json`、`occlusion-nl.{json,log}`、`sweep-fr.log`、`nl-run3.log`、`nl-render2.log`、`render_all2.out`；fix1 第 4 轮 `hidden_files/w50/scratch-fr-nl-fix1/` 下 `render-fix1-r4.log`、`gates-fix1-r4.log`、`freeze-diff-r4.json`、`p8-compare-r4.json`、`text-r4.md`，收尾独立核验同目录 `verify-r5/` 下 `gates-verify-r5.log`、`freeze-diff-r5.json`、`p8-extract-r5.json`、`p8-compare-r5.json`、`occlusion-r5.json`、`print-r5.txt`、`web-r5.txt`、`p8-fontsize-r5.txt`。

## 五、修正记录（冻结裁决）

- fix1（2026-12-01，第 4 轮重渲染 11:28 落地；收尾独立核验，详见 `FIX1-LOG.md`）：仅改 `expl.py` 六项——D1 `box_senat` :133「De tekst gaat naar de gemengde commissie.」；D2 `n_fill5f` :297「Naar het Futuroscope gaan」；`band_p8` :39「EXERCICES & RÉPONSES　OEFENINGEN & ANTWOORDEN」；`un point` :158 旧释「een eenheid in het klassement」（实测 409.3px 越框）→「een eenheid in de stand」（344.2px，框内）；`un prime` :165 旧释「de live-uitzending op zaterdag」（实测 415.3px 越框）→「de zaterdagavondshow」（342.3px，框内）；L1 `n_gp3` :316「vier infinitieven: choisir」（第 99 题键，注记按 `PRINT_NOTES` 未印入 P8，与核心版一致）。expl.py:47 `g6`「de tekst gaat terug naar de Kamer」为正确语境，未改动。Q58 正确，不列为问题。重渲染后门禁全绿（freeze 8/8、p8 CLEAN 121/121、occlusion 0、boxtitle 0 DEFECT、spill 0、文字层逐字节一致、P8 最小字号 10.88pt、TO-FILL 16 处）。
- sync-Q58（2026-12-01 22:34–22:38，第 2 次重派；详见 `SYNC-LOG.md`）：14:22 裁决为准，Q58 改回 Lille 三处（02:47 旧裁决已取代）——`content34.py`:161 辩论框「sa victoire contre Lille」、:193 题干「Lille a perdu contre ___ , le promu.」、`expl.py`:283 P8 注记「Le Mans wint van Lille」（P8 键内断行印为「58. Le Mans (Le Mans wint / van Lille)」）；旧 Marseille 三式 0 残留（源码/SVG/print/web/.text.md 五层）；D1/D2/L1 在位未动（expl.py:133/297/316；L1 注记按 PRINT_NOTES 未印入 P8，与核心版一致）。全量重渲染（run.py + render.py + webpdf.py），.text.md 重导（仅 L513/L557/L1077 三行变）。门禁全绿：freeze baseline 8/8 byte-identical、freeze diff 新增 CJK 37（全 U+3000）、p8 extract 121/150、p8 compare CLEAN keydiff=[150]、occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL、print/web 文字层逐字节一致（pdftotext 各 50,879 字节）、P8 最小字号 10.875pt（≥9.75pt 下限，未达 11.25pt 目标，SOP §1.1 第 4 步让步，同前轮）、TO-FILL 0、VOL.8 16 处。锁：22:34:09Z 取锁（等 101 秒），22:38:20Z 验 owner 后释放。**注：本次 Q58 同步后 KIT §四未及更新（仍为同步前旧值），已随 Q117 同步一并更正。**修完≠定稿，round3 由协调员另派。
- sync-Q117（2026-12-02 10:26–10:31 UTC；详见 `SYNC-LOG.md`）：按核心版 fix3（2026-12-02 07:51）同步 Q117 干扰项 C 星期修正——`content8.py`:101 仅一处 `mercredi 26` → `jeudi 26`（答案键 B 不动；Q119 未动）。全量重渲染（run.py + render.py + webpdf.py），.text.md 重导（仅 L989 一行变）。同步后产物：印刷 11,028,112 字节 `b9f56c82c2ccd1cf734e94a702d08722b5b4b16750fc098e5f526dfcd5ccb2cf`、网页 1,129,397 字节 `74d61c4b54a9949cf302e78f2abf2a2aeb4189a5f2b0d6dad787c33511c5bbe9`、`.text.md` 50,590 字节 `3bc1781ac6f50c052b4fe985fd3203f6d2ddebdb0d0b55c3e4e55aae032eab5e`、P8 SVG `473651b3787d141b86309a644ed0fe6805d26d5d6dbe3bc8f0293bb1d1ed9b26`（仅 p8 变化，p1–p7 逐字节未变）。五层核验：`mercredi 26` 各层 0、`jeudi 26` 各层 4 处（Q117 C + Q119 C + P1/P6 各一「jeudi 26 novembre」）、`C. jeudi 26` 各层 2 处；D1/D2/L1 在位未动。门禁全绿：freeze baseline 8/8、freeze diff 新增 CJK 37（全 U+3000）/新增 Latin 497、p8 extract 121/150、p8 compare CLEAN keydiff=[150]、occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL、print/web 文字层逐字节一致（pdftotext 各 50,876 字节，-layout 各 104,910 字节）、栏头出框扫查 0 flags、P8 最小字号 10.875pt、TO-FILL 0、VOL.8 16 处；P8 卡面目检 Q117/Q119 完整无溢出。锁：10:26:35Z 取锁（第 6 次尝试），门禁与 KIT 更新完成后验 owner 释放。修完≠定稿，round3 由协调员另派。
- sync-fix4（2026-12-05 04:07–04:13 UTC；详见 `SYNC-LOG.md` 前置 fix4 节）：按核心版 fix4 同步 F7（`content56.py:103`，养老金改革主语写反：`rétablie par le Sénat, refusée par les députés` → `annulée par le Sénat, défendue par les députés`）与 F8（`content12.py:171`，礼物均价 `471,60 €` → `340 euros, selon le baromètre Cofidis / CSA de novembre 2026`）。源码接手时已是 fix4 后状态（一批 11 版批量写入，`content12.py` 与 core 逐字节相同，`content56.py` 与 core 仅 1 行既有 fanout 字号补丁），源码一行未改，只做全量重渲染 + 全部门禁 + 五层核验。同步后产物：印刷 11,028,185 字节 `3824d3ca98addd00c9809876dfbeb7a41e6120fabec7c109a509c6610497e13b`、网页 1,129,476 字节 `ac10d74687c04b88ee0a49ed4c95d393c609435eed90e207025611dae6d4ad12`、`.text.md` 50,631 字节 `55e8aeea7f830d8e88f8ee899f09b9cafb3d3e0ce3abc781df6aaabe7ab1cac6`；SVG 仅 p2/p6 变化（p2 `1d2ab43a…`、p6 `c979a642…`）。五层核验：旧串 `mercredi 26` / `471,60` / `rétablie par le Sénat` / `refusée par les députés` 各层全 0，新串 F7/F8 在位（print/web 层拆行伪影见 SYNC-LOG §五注记）；Q117/Q119/Q58 未动。门禁全绿：freeze baseline 8/8、freeze audit v2 PASS、freeze diff pre→post 仅 p2/p6、p8 extract 121/150、p8 compare CLEAN keydiff=[150]、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL（118 OBSERVE）、sweep 0、print/web 文字层逐字节一致（pdftotext 各 50,917 字节，-layout 各 105,078 字节）、P8 最小字号 10.88pt（SOP §1.1 第 4 步让步，同前轮）、TO-FILL 0、8 卡目检零问题（P2 F8、P6 F7 新句完整无溢出）。另：KIT §四 p4 SVG SHA 旧值 `3fea5ffd…` 系 fanout-B 时期错记，已随本次更正为 `79cb308f…`（freeze baseline 与 Q117 同步前快照一致）。锁：04:10:32Z 取锁（attempt 41），门禁与 KIT 更新完成后验 owner 释放。修完≠定稿，round3 由协调员另派。
- sync-fix5（2026-12-05 14:04–14:15 UTC；详见 `SYNC-LOG.md` 前置 fix5 节）：按核心版 fix5（Téléthon 日期错位：12 月 12 日当天并不开通 36 37）同步 `content8.py` 恰 2 行——:115 阅读短文 `donnent au Téléthon` → `achètent des lumignons au marché de Noël`；:193 写作范文 `des bénévoles vendaient des gâteaux pour la recherche. J'ai donné au 36 37` → `on présentait les candidates de Miss France et les équipes du derby`（两行均自 core-fr 逐行原样复制）。全版核对：fix4 F7/F8、fix3 Q117 均已在位；与 core-fr 的 diff 仅剩 2 处既有版内补丁（`content8.py:210` P8 keys 字号 14.5pt vs 核心 15pt；`content56.py:137` head_lire 23 vs 核心 25），均未动；`content12.py` / `content34.py` 与 core 逐字节相同；Q125–129 键 A/B/A/A/A 未动。同步后产物：印刷 11,028,134 字节 `4cff54e85db4366d1f55fa8aad8daf06e143c6c02c54f5c7922bcc1f1f56e421`、网页 1,129,428 字节 `c370e4c3e116f504c17ce58965fb1e6eb485763956277b82c2273a88fef21aa6`、`.text.md` 50,644 字节 `165d5451e0c6fb2a5bc447166a99e0b0d3bbb510d86de022e048634931f8a382`（相对 fix4 态 +13 字节 = T1 +22 与 T2 −9 之净值，与核心 fix5 同款净值一致；diff 恰 2 行 L1007/L1059）；SVG 仅 p8 变化（`132ef058…`，p1–p7 逐字节未变）。五层核验：T1/T2 新串源码/SVG/`.text.md` 各 1，print/web `-raw` 归一化后 T2 为 1、T1 三片段顺序在位（`-raw` 栏间交错所致，见 SYNC-LOG）；旧串三处五层全 0；`36 37` 仅存于 `content12.py:173/:178` 正确日期句（12 月 4–5 日）。门禁全绿：freeze baseline 8/8、freeze audit v2 PASS（326 frozen literals，changed 0）、freeze diff pre→post 仅 p8（+12/−11 串，均为 T1/T2 重排片段）、p8 extract 121/150、p8 compare CLEAN keydiff=[150]、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL（118 OBSERVE）、sweep 0、print/web 文字层逐字节一致（pdftotext 各 50,932 字节，-layout 各 105,346 字节）、P8 最小字号 10.88pt（SOP §1.1 第 4 步让步，同前轮）、TO-FILL 0、VOL.8 16 处；p8 卡面目检：T1/T2 新句完整无溢出，Q125–129 键在位。锁：14:07:47Z 取锁（attempt 42），门禁与 KIT 更新完成后验 owner 释放。修完≠定稿，round5 由协调员另派。
- 栏头字号补丁（前任，HEAD TOO WIDE 实测后修）：`lire` 23pt、`outils` 22pt、`clinic` 21pt；短译注保留、长法语栏头留法语单语。
- 固定槽位栏头（`p.text` 画在固定框内，`run.py` 不报警，occlusion 只报出页边）：12 槽位中 9 处超框，按 W49 模式修（法语 + 单字译注 / 法语单语），以 unkerned 实测为准，全部 ≤400.5（`head_3dates` 框题限 404.5）：`mots_fetes` →「LES MOTS DE LA FÊTE　FEEST」、 `zoom` →「ZOOM　LES CHIFFRES DE LYON」、 `dates3` →「DATES À RETENIR　DATA」、 `chiffres` →「LES CHIFFRES DU SPORT」（法语单语）、`mots_tennis` →「LES MOTS DU FOOT　VOETBAL」、 `sortir` →「OÙ SORTIR CETTE SEMAINE」（法语单语）、`mots_photo` →「MOTS DE LA TÉLÉ　TV」、 `cine` →「LE CINÉMA DU MERCREDI　FILMS」、 `3dates` →「TROIS DATES POUR COMPRENDRE」。修复后 SVG 重跑、PDF 重渲染、门禁重跑（旧 PDF SHA 作废）。
- P8 答案字号 15→14.5pt（keys 流需省 4.5px；终值 col 3 y=2013.45，Atget 图已放）。
- Recap 数字框冻结：P2 数字框三行一律留目标语原文，绝不翻译（freeze 差分核实：无数字 figure 串被移除）。

## 六、沿用说明（非缺陷，记入此处）

- P8 答案注记为简写版（定长槽位所限；核心版法语注记原为短语，fan-out 注记取要点词/日期/数字，答案键本身与核心版逐字相同）。
- P8 印出注记 121/150：`PRINT_NOTES` 设计（29 题无括号注记但答案全部印出），与核心版一致，非缺陷。
- 冻结事实（核心版定稿，fan-out 不得改回去）：混合委员会 11 月 26 日失败、法甲第 12 轮赛果均按已兑现写；Téléthon 总额、第 13/14 轮赛果、法国小姐 2027 结果、参议院 12 月 9 日投票后续、灯光节总结、女手欧锦赛决赛、星学院 12 月 5/11 日黄金档均按 prévu/指向 VOL.8，未补填结果。
- TO-FILL：填数槽位体现为 16 处 VOL.8 指向（本版同样 16 处，`grep -c VOL.8` 核对），填数轮 12-04–07 统一更新，见核心版 KIT §九 10 项清单：1. Téléthon 筹款总额；2. 法甲第 13 轮赛果；3. 法甲第 14 轮赛果；4. 法国小姐 2027 结果；5. 参议院 12 月 9 日投票与预算后续；6. Fête des Lumières 总结；7. 女手欧锦赛决赛；8. 星学院 12 月 5 日 / 11 日黄金档结果；9. 读者来信（只认用户直接发来的投稿，本期 P7 为标注明确的编辑部示例）；10. 2027 总统大选新民调（只用 W49 已核实的 Ifop 11 月 18 日 / Elabe 11 月 14 日数据）。
