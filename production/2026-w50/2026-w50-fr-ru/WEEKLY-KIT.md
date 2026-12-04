# WEEKLY-KIT — Le Lucerna · 法语周报 VOL.7 · 俄语（ru）讲解版

- 目标语：法语（fr）；读者母语：俄语（ru）；期号 VOL.7，总第 7 期。
- 刊期：2026 年 12 月 7 日（周一）至 12 月 13 日（周日）；slug 周 `2026-w50`；frontmatter 周 `2026-W50`；weekStart `2026-12-07`，weekEnd `2026-12-13`。冻稿：2026 年 11 月 30 日（周日）。
- 刊名：`Le Lucerna`。版式：8 版，1950×2700，4 栏。
- 练习：150 道（P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42），分级 A2 52 · B1 75 · B2 23。P8 答案全部由登记表生成；印出注记 121/150（`tools/p8.py extract` 实测，parse: joined）。P8 E 节为法语→法语改写（与核心版一致，`stem_e1`–`stem_e5` 冻结）。
- 词汇表：6 组 gloss + 词表（节日、足球、电视）；金句 8 句，全部逐字出自本期 P1–P6 正文（核心版校验 8/8）；范文《Mon samedi 12 décembre》97 词，在 80–100 词要求内。以上均与核心版相同；仅讲解层为俄语（ru）。
- 讲解层：`expl.py` 全部本期原生俄语写就（非经中文转译），其中 5 条 `stem_e1`–`stem_e5` 为冻结法语改写句原文照用。家具字符串取自 `tools/tables.py furniture ru --target fr --week 2026-W50`。
- 构建方：fr-fanout-B 接续（2026-12-01，前任 23:59 断线后接手；pt/nl/ru 的 SVG 已出、PDF 已渲，槽位修复后 SVG 过期，本轮重跑 SVG→重渲染→重跑全部门禁；本版另修 2 处真溢出，见 §五）。**本 KIT 不宣布定稿；定稿须另派独立校对一整轮全量零问题。**

## 一、内容

各版内容与核心版相同（P1 橄榄球国家锦标赛决赛法国 40-34 胜南非首夺冠军 + 预算第二主题 + 法甲第 12 轮闪讯 + 法国小姐预告 + 议程表；P2 最低工资 + 圣诞火车 + 圣诞孤独研究 + Téléthon 预告 + 斯特拉斯堡圣诞市场 + 日期说法；P3 里昂灯光节 + 法国小姐 2027 预告 + 周三电影；P4 橄榄球决赛复述 + 法甲第 12 轮全结果 + 第 14 轮预告 + 女手欧锦赛；P5 星学院第 14 季 + 参议院 3% 税 + 法国小姐青年角度；P6 预算深读 + 民调 + 日程图；P7 精讲/金句/诊所/读者园地/VOL.8 预告；P8 综合评估）。事实来源与图片（6 张公共领域图排入版面：P1 1920 年法国队合影、P2 勃鲁盖尔《雪中猎人》、P3 梅里爱《月球旅行记》、P5 夏雷雅典娜喜剧院海报、P7 利特雷版画、P8 阿特热巴黎街景）见核心版 KIT §三、§四，本版不再重复。

## 二、兑现 W49 承诺

与核心版 KIT §二相同：混合委员会结果已兑现（11 月 26 日周四失败，文本 12 月 7 日周一起回国民议会新读）；法甲第 12 轮赛果已兑现（9 场 33 球，积分榜 PSG 29、Paris FC 23、Marseille 21、Brest 21）；法国小姐 2027 已兑现为预告（12 月 12 日周六 Futuroscope，结果属 VOL.8）；真实来信未收到，沿用 W47/W48/W49 做法（截至付印未收到 VOL.7 投稿，VOL.8 将点评真实投稿；投稿只认用户直接发来的，不查邮箱）；Téléthon 总额与第 13 轮赛果归属 VOL.8（见 §六）。

## 三、构建与复现

构建目录：`production/2026-w50/2026-w50-fr-ru/`（由核心版 `core-fr` 复制 `*.py` + `assets/`，仅替换 `expl.py`；`content*.py`、`bslib4.py`、`run.py` 与核心版相同，标题字号补丁除外，见 §五）。构建与门禁解释器均为 `~/workspace/weekly-git/tools/venv/bin/python`（Pillow 13.0.0）。与核心版的差异：`svglib.py` 的 `_D5_READER` 及俄语字体路由（Noto Serif/Sans 西里尔）；`render.py` 仅 BASE 路径与印刷 PDF 名两处不同。

复现：

```bash
cd ~/workspace/weekly-git/production/2026-w50/2026-w50-fr-ru
~/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/*.svg
~/workspace/weekly-git/tools/venv/bin/python render.py      # -> cards/*.png + La-Lucerna-VOL7-fr-ru.pdf
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL7-fr-ru-web.pdf
```

`.text.md` 由源稿导出器从 `content*.py` 源稿导出（非 PDF 反抽），见 `hidden_files/w50/scratch-fr/export_fr_w50.py`（复用 W49 核心版导出器 stub，含 P7 利特雷图注 stub-insert 修复）。本轮因槽位标题与 P1/P7 两处标题改短，`.text.md` 已按当前源码重导（仅 11 处标题行变化，其余逐字节相同）。Q117+F7/F8 sync（2026-12-02）重导：仅 3 行变化（:211 F8、:683 F7、:989 Q117），其余逐字节相同。

## 四、门禁输出（实测，全绿；本轮在当前成品上重跑）

- `run.py` exit 0，零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`；TOTAL 150（按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23）。P8 keys 流止于 col 3 y=2063.0（底边 2560），Atget 图已放。Q117+F7/F8 sync 重跑：TOTAL 150 不变，P8 keys 流仍止于 col 3 y=2063.0。另：前任记录的 ru P2-feature 末行压日期线（末行 y=1570 vs 日期线 1558）已随 `bridge_valise` 缩短（「деньги, отданные на помощь」→「деньги в помощь」，3 行→2 行）消除，本轮重跑 P2-feature 止于 1541/1540——仍贴边 1px，见 §六；fix1 重渲染后仍为 1541/1540，卡面目视无压日期线。
- `tools/occlusion_audit.py`：**0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）。注：修复前报 1 处 TEXTX（P7 `head_phrases` 俄语译注尾词「номера」与右锚副题「Одна…」重叠 29.9×18.8px），§五修复后复测归零；fix1 重渲染后复测仍为 0 flags。
- `tools/p8.py extract --total 150`：印出注记集 **121/150**（parse: joined）。`p8.py compare`（对核心版 P8）：**noted=121 status=CLEAN keydiff=[150] missing=[] extra_count=0**（fix1 重跑不变）。
- 冻结：`tools/freeze.py diff` 对核心版：新增 CJK 34 个，全为 U+3000（全角空格分隔符，fix1 前为 33 个，+1 来自五处俄语改文的分隔符重排）；移除 460 条 / 新增 1,361 条（西里尔文按 run 拆分计，条数口径与拉丁版不同）；19 条 >60 字符的移除串逐条核对，全为讲解层/家具法语串（家具标语、日程栏注记、P7 编者注、P8 写作说明），每条均有对应俄语新增串；无冻结法语正文被移除。P2 含数字的移除串 15 条全为日程栏/家具法语行，无数字 figure 串被移除（recap 数字框冻结，见 §五）。fix1 逐版：p1 +158/−25、p2 +315/−44、p3 +157/−39、p4 +201/−45、p5 +198/−38、p6 +173/−33、p7 +291/−36、p8 +899/−215。
- 印刷版 PDF：8 页，**11,197,627 字节**，SHA-256 `04ac515f20bc04f84cfe178c8ba8047aba69a1430bd782cbfc31f4b1f145a9c1`（Q117+F7/F8 sync 重渲染；Q58 指纹 11,197,557 字节 / `c562d1ab…` 作废）。
- 网页版 PDF（`tools/webpdf.py`）：8 页，**1,280,936 字节**（< 7 MB），SHA-256 `bfdab6ebdb417c89f237461dc0c6185778d71e992d052a2f73629f6e8252dae5`（Q117+F7/F8 sync 重渲染；Q58 指纹 1,280,883 字节 / `db96c8f8…` 作废）；`pdftotext` 印刷版/网页版文字层逐字节一致（不加 `-layout` 各 58,179 字节；`-layout` 各 115,046 字节）。
- 8 SVG SHA（Q117+F7/F8 sync 重渲染；仅 p2/p6/p8 三页变化，p1/p3/p4/p5/p7 与 Q58 版字节一致）：p1 `a9a72cbb9c03b6cb4c6a77c229a219af6e7527af1a2e1455e69b2981e23f5dfd`、p2 `4e0a2c63d0bfe8994c0c09be84563d3f98a78b60810c305d7aee94e89efaa3f4`、p3 `7bdeea01be1c4bab89beb750c5e04c743d527cbe46adac581a21f16ed9797dee`、p4 `718b28e1ef9c9e07b2dd84c66f18576f771ffce964dfc4ee14068cdef4764526`、p5 `aae18a7e868193917141a98feb293822ff20f99f1d2857c8e3efe0197c025e0e`、p6 `21e1dcdadd717311c32db70772b36fc5c42f0e37d99fd1a8aef0cf0daceef6f6`、p7 `a41f4bd0aa00d80fa13185663414edbd8b4138c9a6ae0073ae46b6c34faa02ab`、p8 `d9e2a41d8a6fc04a31effe3b95368f9ac71f767f1c41a32e24b7b11c927944b2`。
- `.text.md`：`2026-w50-fr-ru.text.md`，**57,261 字节**，SHA-256 `7a7d3bb70a8670097a45054dd9b87a9da4e0b6a1cfe8c252d3700dfe9b75cb50`（Q117+F7/F8 sync 重导；Q58 指纹 57,223 字节 / `1e1475d0…` 作废；547 条目、150 题、Answers 附录 150/150 逐号核对齐全；图片说明 48 行）。三处 Lille 已落到产物：:513 辩论框、:557 题干 58、:1077 P8 注记 58；旧 Q58 Marseille 写法 0 命中。新增三处已落到产物：:211 F8（340 euros…Cofidis / CSA）、:683 F7（annulée…défendue）、:989 Q117（C. jeudi 26）；旧串 `mercredi 26` / `471,60` / `rétablie par le Sénat` 0 命中。
- `ABSTRACT.txt`：一行俄语，无 ASCII 双引号：「Синие」— чемпионы 40:34, бюджет без соглашения, Праздник света в Лионе, «Мисс Франция» и 40-й Телетон: французский еженедельник для русскоязычных читателей, изучающих французский по чтению — 150 упражнений, A2–B2, 7–13 декабря 2026 года.
- P8 最小字号：**10.50pt**（PyMuPDF 实测，print PDF 第 8 页 872 spans；≥ 9.75pt 下限，未达 11.25pt 目标值，属 SOP §1.1 第 4 步让步：P8 keys 字号 15→14pt，仍放不下即不再扩版；fix1 重测不变；Q58 sync 重测仍为 10.50pt，答案区 669 spans 同值；Q117+F7/F8 sync 重测仍为 10.50pt，答案区 669 spans 同值）。
- 栏头出框扫查：**0 flags**（`sweep_text_overflow.py`：right>1890 或 y>2690；fix1 重跑，ru 0 flags）。注：修复前报 1 处（P1 目录标题「DANS CE NUMÉRO　СОДЕРЖАНИЕ」右缘 1897.6 > 1890），§五修复后复测归零。
- `tools/boxtitle_check.py`：**0 DEFECT**（47 titles、608 body lines、0 OBSERVE、0 marginal；fix1 重跑）。
- 8 卡目检（fix1，2026-12-01）：P1–P8 逐卡看过，无溢出、无重叠、无压页脚；四处印出修复在卡面上确认——D1 P6「LES PHRASES DES JOURNAUX」框「Текст направляется в смешанную комиссию。」、D2 P8 答案区 72. aller（Пойти в Футуроскоп）、M1 P8 写作题俄语说明「Расскажите об огнях, матче или передаче。」、M2 P2 日期表 samedi 12 décembre「ПСЖ — «Пари ФК»」；L1（Q99「четыре инфинитива: choisir」）不在 P8 印出注记内，但在 P7 语法问题栏印出（«Вопрос грамматики: четыре глагола в инфинитиве – gagner, voter, s'illuminer, choisir.»）；两处残留「возвращается в Национальное собрание」语境正确（P2 lundi 7 décembre 行、P6 词表 une nouvelle lecture 释义），未动。
- P8 简析逐条核对：与核心附录逐题比对，简析无漏译；与核心完全相同的注记仅 3 条，均为语言中立内容——#17 `(tu → vas)`、#104 `(mettre → met)`（法语动词变位，键本身留法语）、#146 `(21 h 10)`（时间值）。
- Q58 sync 卡面目检（2026-12-01，改动所在 P4/P8 两卡）：P4 辩论框「sa victoire contre Lille」与微练习 58.「Lille a perdu contre ___ , le promu.」均已印出、无溢出；P8 答案区 58. Le Mans（«Ле-Ман» выигрывает у «Лилля»）已印出、无溢出；D2（72. aller「Пойти в Футуроскоп」）仍在位。其余 6 卡与 fix1 版字节一致，未重看。
- Q117+F7/F8 sync 卡面目检（2026-12-02，改动所在 P2/P6/P8 三卡裁切目检）：P2 F8 句「Et le budget moyen des cadeaux, c'est 340 euros, selon le baromètre Cofidis / CSA de novembre 2026.」已印出、无溢出、无压框；P6 F7 句「…annulée par le Sénat, défendue par les députés.」已印出、无溢出，D1 框仍在位；P8 Q117 题干「117. La finale du rugby, c'était... A. dimanche 22　B. dimanche 29　C. jeudi 26」已印出、无溢出。其余 5 卡与 Q58 版字节一致，未重看。
- 门禁输出存档：`hidden_files/w50/scratch-fr-fanout-B/` 下 `freeze-ru2.{json,log}`、`p8-compare-ru2.json`、`p8-extract-ru.json`、`occlusion-ru2.{json,log}`、`sweep-fr2.log`、`ru-run4.log`、`ru-rerender.out`；fix1 重跑输出存档于 `hidden_files/w50/scratch-fr-ru-fix1/` 下 `fix1-build.log`、`fix1-export.log`、`fix1-gates.log`、`freeze-ru-fix1.{json,log}`、`p8-extract-ru-fix1.{json,log}`、`p8-compare-ru-fix1.{json,log}`、`occlusion-ru-fix1.{json,log}`、`boxtitle-ru-fix1.log`、`sweep-fr-fix1.log`、`print.txt`、`web.txt`、`print-layout.txt`、`web-layout.txt`；Q58 sync 输出存档于 `hidden_files/w50/scratch-fr-ru-sync/`（`SYNC-LOG.md`、`take-lock.sh`/`take-lock.log`、`build_sync.sh`、`build-run.log`、`build-render.log`、`build-webpdf.log`、`build-export.log`、`gates_sync.sh`、`sync-freeze.log`、`sync-freeze-diff.log`、`sync-freeze-diff-strict.log`、`sync-p8-extract.log`、`sync-p8-compare.log`、`sync-occlusion.log`、`sync-boxtitle.log`、`sync-sweep.log`、`sync-spill.log`、`sync-audit-freeze.log`、`sync-probe-cjk.log`、`sync-post-gates.log`、`freeze-out/`、`freeze-diff.json`、`freeze-diff-strict.json`、`p8-extract.json`、`p8-compare.json`、`occlusion.json`、`post-gates-ru.json`）；Q117+F7/F8 sync 输出存档于 `hidden_files/w50/scratch-fr-ru-sync-q117/`（`SYNC-LOG.md`、`verify_q117.py`、`run_gates_q117.py`、`gates-q117.{json,log}`、`freeze-diff-q117.json`、`freeze-diff-pre-post.json`、`freeze-baseline-q117.json`、`p8-extract-q117.json`、`p8-compare-q117.json`、`occlusion-q117.json`、`post-gates-ru.json`、`print-q117.txt`、`web-q117.txt`、`print-q117-layout.txt`、`web-q117-layout.txt`、`render-q117.log`、`run-q117.log`、`render-py-q117.log`、`webpdf-q117.log`、`export-q117.log`、`text-diff-q117.txt`、`sha-after.txt`、`svg-sha-after.txt`、`tmp-q117/crop-p2-f8.png`、`tmp-q117/crop-p6-f7.png`、`tmp-q117/crop-p8-q117.png`）。

## 五、修正记录（冻结裁决）

- 栏头字号补丁（前任，HEAD TOO WIDE 实测后修）：`micro` 23pt、`micro6` 23pt、`outils` 23pt、`clinic` 21pt、`lire` 22pt；短译注保留、长法语栏头留法语单语。P2 `bridge_valise` 缩短（见 §四）。
- 固定槽位栏头（`p.text` 画在固定框内，`run.py` 不报警，occlusion 只报出页边）：12 槽位中 9 处超框，按 W49 模式修（法语 + 单字译注 / 法语单语），以 unkerned 实测为准，全部 ≤400.5（`head_3dates` 框题限 404.5）：`mots_fetes` →「LES MOTS DE LA FÊTE」（法语单语；+ПРАЗДНИК 实测 434 > 400.5）、`zoom` →「ZOOM　LES CHIFFRES DE LYON」、 `dates3` →「DATES À RETENIR　ДАТЫ」、 `chiffres` →「LES CHIFFRES DU SPORT」（法语单语）、`mots_tennis` →「LES MOTS DU FOOT　ФУТБОЛ」、 `sortir` →「OÙ SORTIR CETTE SEMAINE」（法语单语）、`mots_photo` →「MOTS DE LA TÉLÉ　СЛОВА О ТВ」、 `cine` →「LE CINÉMA DU MERCREDI　КИНО」、 `3dates` →「TROIS DATES POUR COMPRENDRE」。
- 本轮另修 2 处真溢出（前任门禁旧 SVG 上未报，属新增核查发现）：(a) P1 目录标题 `sommaire_title`「DANS CE NUMÉRO　СОДЕРЖАНИЕ」右缘 1897.6，超内容右缘 1890 且压出目录框（框右缘 ~1862）——改为法语单语「DANS CE NUMÉRO」（实测止于 ~1703）；(b) P7 `head_phrases` 译注「Все — из статей этого номера」过长，尾词「номера」与右锚副题「Одна фраза…」重叠——译注缩短为「Фразы номера」（实测标题止于 ~764，副题起于 935.9）。两处修复后 SVG 重跑、PDF 重渲染（旧 SHA 作废）、门禁重跑全绿。
- P8 答案字号 15→14pt（keys 流需省 ~180px；终值 col 3 y=2063.0，Atget 图已放）。
- Recap 数字框冻结：P2 数字框三行一律留目标语原文，绝不翻译（freeze 差分核实：无数字 figure 串被移除）。
- **fix1（2026-12-01，round1 校对 5 项，`expl.py` 仅改 5 行，改后 SHA `0f1bb29c…bbc83`）**：D1 `box_senat` «Текст возвращается в Национальное собрание.» → «Текст направляется в смешанную комиссию.»（印在 P6）；D2 `n_fill5f` «Пойти в кино» → «Пойти в Футуроскоп»（印在 P8 答案 72.）；L1 `n_gp3` «четыре времени: choisir» → «четыре инфинитива: choisir»（Q99 不在 PRINT_NOTES 内，P8 答案区不印；印在 P7 语法问题栏）；M1 `writing_instr` «Расскажите о огнях» → «Расскажите об огнях»（印在 P8 写作题俄语说明）；M2 `date_12` «ПСЖ — «Париж»» → «ПСЖ — «Пари ФК»»（印在 P2 日期表）。未动：`g6` 与 `date_7` 的同句为正确语境；Q58 按裁决通过。接续员取锁 2.7 分钟即中（前任 20 分钟超时系锁流转繁忙），run.py / render.py / webpdf.py / `.text.md` 重导 / 全部门禁重跑全绿，8 卡目检通过（见 §四）。**修完不等于定稿，须另派 round2 全量校对。**
- **Q58 sync（2026-12-01，core-fr fix2 Lille 写法同步；改前备份见 `hidden_files/w50/scratch-fr-ru-sync/expl.py.before`、`content34.py.before`）**：`content34.py:161` 辩论框 `sa victoire à Marseille` → `sa victoire contre Lille`；`content34.py:193` 题干 `Marseille a perdu contre ___ , le promu.` → `Lille a perdu contre ___ , le promu.`；`expl.py:283`（`n_micro4c`，P8 答案 58 注记）«Ле-Ман» выигрывает в Марселе → «Ле-Ман» выигрывает у «Лилля»（`Le Mans gagne contre Lille` 的俄语译法）。答案键仍为 Le Mans，词库不变；D1/D2/L1（fix1 五处）均在位、未动。取锁约 13.8 分钟即中（前任 fr-ko-sync 持有至 22:38Z，锁流转正常、无 stale），run.py / render.py / webpdf.py / `.text.md` 重导 / 全部门禁重跑全绿（freeze 8/8、p8 CLEAN keydiff=[150]、occlusion 0、boxtitle 0、spill 0、print/web 文字层逐字节一致、P8 最小 10.50pt），P4/P8 卡面目检通过（见 §四）。仅 p4/p8 两页 SVG 变化，其余 6 页与 fix1 版字节一致。**修完不等于定稿，须另派 round3 全量校对；本版 round2 定稿报告（11:08）为 Lille 改动前结论，不得当作交付依据。**
- **Q117+F7/F8 sync（2026-12-02，core-fr fix3 Q117 + fix4 F7/F8 同步；改前备份见 `hidden_files/w50/scratch-fr-ru-sync-q117/content8.py.before`、`svg-before/`、`sha-before.txt`、`text-before.md`）**：`content8.py:101` Q117 题干 `C. mercredi 26` → `C. jeudi 26`（`content12.py:45/:89`、`content8.py:103`、`expl.py:336` 接手时已是 `jeudi 26`，未动）；`content56.py:103` F7 `rétablie par le Sénat, refusée par les députés` → `annulée par le Sénat, défendue par les députés`；`content12.py:171` F8 `environ 471,60 euros` → `340 euros, selon le baromètre Cofidis / CSA de novembre 2026`。答案键不变；D1/D2/L1 均在位、未动。取锁 13.2 分钟即中（期间 `core-fr-fix4-render2`、`fr-zh-tw-fix-q63` 依次持有并正常流转），run.py / render.py / webpdf.py / `.text.md` 重导 / 全部门禁重跑全绿（freeze 8/8、p8 CLEAN keydiff=[150]、occlusion 0、boxtitle 0、spill 0、print/web 文字层逐字节一致、P8 最小 10.50pt），P2/P6/P8 卡面目检通过（见 §四）。仅 p2/p6/p8 三页 SVG 变化，其余 5 页与 Q58 版字节一致。门禁中途撞磁盘配额一次（EDQUOT，18:53Z），未硬锤、未删他人文件，18:56Z 峰值回落后重跑全绿。**修完不等于定稿，须另派 round3 全量校对；本版 round2 定稿报告（11:08）为本次改动前结论，不得当作交付依据。**

## 六、沿用说明（非缺陷，记入此处）

- P8 答案注记为简写版（定长槽位所限；核心版法语注记原为短语，fan-out 注记取要点词/日期/数字，答案键本身与核心版逐字相同）。
- P8 印出注记 121/150：`PRINT_NOTES` 设计（29 题无括号注记但答案全部印出），与核心版一致，非缺陷。
- 冻结事实（核心版定稿，fan-out 不得改回去）：混合委员会 11 月 26 日失败、法甲第 12 轮赛果均按已兑现写；Téléthon 总额、第 13/14 轮赛果、法国小姐 2027 结果、参议院 12 月 9 日投票后续、灯光节总结、女手欧锦赛决赛、星学院 12 月 5/11 日黄金档均按 prévu/指向 VOL.8，未补填结果。
- TO-FILL：填数槽位体现为 16 处 VOL.8 指向（本版同样 16 处，`grep -c VOL.8` 核对），填数轮 12-04–07 统一更新，见核心版 KIT §九 10 项清单：1. Téléthon 筹款总额；2. 法甲第 13 轮赛果；3. 法甲第 14 轮赛果；4. 法国小姐 2027 结果；5. 参议院 12 月 9 日投票与预算后续；6. Fête des Lumières 总结；7. 女手欧锦赛决赛；8. 星学院 12 月 5 日 / 11 日黄金档结果；9. 读者来信（只认用户直接发来的投稿，本期 P7 为标注明确的编辑部示例）；10. 2027 总统大选新民调（只用 W49 已核实的 Ifop 11 月 18 日 / Elabe 11 月 14 日数据）。
- 遗留观察（不拦门禁，交独立校对裁定）：P2-feature 流终值 1541/1540，超底边 1px（前任修 `bridge_valise` 后仍贴边；run.py 未报 NOSPACE，occlusion/sweep 均 0 flags，卡面需校对目视确认无压日期线）。
