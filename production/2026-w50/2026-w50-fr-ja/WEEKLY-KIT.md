# WEEKLY-KIT — Le Lucerna · 法语周报 VOL.7 · 日语（ja）讲解版

- 目标语：法语（fr）；读者母语：日语（ja）；期号 VOL.7，总第 7 期。
- 刊期：2026 年 12 月 7 日（周一）至 12 月 13 日（周日）；slug 周 `2026-w50`；frontmatter 周 `2026-W50`；weekStart `2026-12-07`，weekEnd `2026-12-13`。冻稿：2026 年 11 月 30 日（周日）。
- 刊名：`Le Lucerna`。版式：8 版，1950×2700，4 栏，页脚配对标识每版可见，P1 配对徽章可见。
- 练习：150 道（P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42），分级 A2 52 · B1 75 · B2 23。P8 答案全部由登记表生成；印出注记 121/150（`tools/p8.py extract` 实测，parse: joined）。P8 E 节为法语→法语改写（与核心版一致，`stem_e1`–`stem_e5` 冻结）。
- 词汇表：6 组 gloss + 词表（节日、足球、电视）；金句 8 句，全部逐字出自本期 P1–P6 正文（核心版校验 8/8）；范文《Mon samedi 12 décembre》97 词，在 80–100 词要求内。以上均与核心版相同；仅讲解层为日语（ja）。
- 讲解层：`expl.py` 共 310 键，全部本期原生日语写就（非经中文转译），其中 5 条 `stem_e1`–`stem_e5` 为冻结法语改写句原文照用；`note_wrap` 为 `half`，译注前缀 `gloss_prefix` 为 `解説 — `。家具字符串取自 `tools/tables.py furniture ja --target fr --week 2026-W50`；徽章 `フランス語テキスト　日本語の解説 — 日本語読者のための版`。

## 一、内容

各版内容与核心版相同（P1 橄榄球国家锦标赛决赛法国 40-34 胜南非首夺冠军 + 预算第二主题 + 法甲第 12 轮闪讯 + 法国小姐预告 + 议程表；P2 最低工资 + 圣诞火车 + 圣诞孤独研究 + Téléthon 预告 + 斯特拉斯堡圣诞市场 + 日期说法；P3 里昂灯光节 + 法国小姐 2027 预告 + 周三电影；P4 橄榄球决赛复述 + 法甲第 12 轮全结果 + 第 14 轮预告 + 女手欧锦赛；P5 星学院第 14 季 + 参议院 3% 税 + 法国小姐青年角度；P6 预算深读 + 民调 + 日程图；P7 精讲/金句/诊所/读者园地/VOL.8 预告；P8 综合评估）。事实来源与图片（6 张公共领域图排入版面：P1 1920 年法国队合影、P2 勃鲁盖尔《雪中猎人》、P3 梅里爱《月球旅行记》、P5 夏雷雅典娜喜剧院海报、P7 利特雷版画、P8 阿特热巴黎街景）见核心版 KIT §三、§四，本版不再重复。

## 二、兑现 W49 承诺

与核心版 KIT §二相同：混合委员会结果已兑现（11 月 26 日周四失败，文本 12 月 7 日周一起回国民议会新读）；法甲第 12 轮赛果已兑现（9 场 33 球，积分榜 PSG 29、Paris FC 23、Marseille 21、Brest 21）；法国小姐 2027 已兑现为预告（12 月 12 日周六 Futuroscope，结果属 VOL.8）；真实来信未收到，沿用 W47/W48/W49 做法（截至付印未收到 VOL.7 投稿，VOL.8 将点评真实投稿；投稿只认用户直接发来的，不查邮箱）；Téléthon 总额与第 13 轮赛果归属 VOL.8（见 §七）。

## 三、构建与复现

构建目录：`production/2026-w50/2026-w50-fr-ja/`（由核心版 `core-fr` 复制 `*.py` + `assets/`，仅替换 `expl.py`；`content7.py`、`content8.py`、`bslib4.py`、`run.py` 与核心版字节相同；`content12.py`、`content34.py`、`content56.py` 仅标题字号补丁 4 处不同，见下）。构建与门禁解释器均为 `~/workspace/weekly-git/tools/venv/bin/python`（Pillow 13.0.0）。与核心版的差异：`svglib.py` 为日语字形变体（Noto Serif/Sans CJK JP，`_jp_index`；另含 kinsoku shori 行尾禁则处理：行首禁 closing punctuation，上一行末字下移，行数不变）；`render.py` 仅 BASE 路径与印刷 PDF 名两处不同。标题字号补丁（`HEAD TOO WIDE` 实测后按最大适配字号修）：
标题字号补丁（attempt-4，`HEAD TOO WIDE` 实测后按最大适配字号修）：`content12.py` head_budget3 23→20；`content34.py` head_foot 25→21；`content56.py` head_lire 25→22、head_opinion 25→20。另 `expl.py` 9 处栏头 gloss 缩短/去掉（head_mots_fetes「お祭りのことば」→「祭り」、head_zoom 去「リヨンの数字」、head_dates3→「日付」、head_chiffres 去「スポーツの数字」、head_mots_tennis→「サッカー」、head_sortir 去「今週のおでかけ」、head_mots_photo→「テレビの言葉」、head_cine→「映画」、head_3dates 去「理解のための3つの日付」），法语标题原文一律不动。
构建器：`hidden_files/w50/scratch-fr-fanout-C/make_expl.py`（从冻结核心 `core-fr/expl.py` 生成三版 `expl.py`，310 键全覆盖断言；简繁各自原生写就，绝不互译；`stem_e*` 等冻结键逐字节保留法语原文）。

复现：

```bash
cd ~/workspace/weekly-git/production/2026-w50/2026-w50-fr-ja
~/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/*.svg
~/workspace/weekly-git/tools/venv/bin/python render.py      # -> cards/*.png + La-Lucerna-VOL7-fr-ja.pdf
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL7-fr-ja-web.pdf
```

`.text.md` 由源稿导出器从 `content*.py` 源稿导出（非 PDF 反抽），见工作记录 `hidden_files/w50/scratch-fr/export_fr_w50.py`（复用 W49 核心版导出器 stub，含 P7 利特雷图注 stub-insert 修复）。

## 四、门禁输出（实测，全绿）

- `run.py` exit 0，零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`；TOTAL 150（按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23）。
- `tools/occlusion_audit.py`：**0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）。
- `tools/p8.py extract --total 150`：印出注记集 **121/150**（parse: joined）。`p8.py compare`（对核心版 P8）：**noted=121 status=CLEAN keydiff=[150] missing=[] extra_count=0**。
- 冻结：`tools/freeze.py baseline`（`--build` 本版目录）：**8/8** SVG 字节一致（p1 `75661edc165c6174`、p2 `d3048aed069756d5`、p3 `df3913e940fcd77e`、p4 `db72ed89c1aa799b`、p5 `c628fb2d3a17c2d8`、p6 `e168f6cc5b98a92e`、p7 `29f18a0fafe5da5c`、p8 `7c41864770972ad9`）；`freeze.py diff` 对核心版：新增 CJK 字符 3577（讲解层；较 fix1 的 3579 少 2 字，恰为 Q58 注记「ル・マンがマルセイユで勝つ」13 字 → 「ル・マンがリールに勝つ」11 字；本次 fix4 同步为纯拉丁词改动，CJK 数不变）；新增拉丁串 294（讲解层；Q63 轮的 305 是核心已 fix5、本版未同步时的差值，本轮 fix5 同步后回到 fix4 值 294）；`audit_freeze_diff.py`（v2，冻结字面逐条核对 + 数字 token 核对）：**PASS**（冻结字面变更 0、新增数字 token 0 个）。
- 印刷版 PDF：8 页，**16653047 字节**，SHA-256 `c07ee357c7a963937b0a72d485ccf035e083b07314198eedc562a471659bbac0`。
- 网页版 PDF（`tools/webpdf.py`）：8 页，**1581965 字节**（< 7 MB），SHA-256 `e50564fc37eb498dd362e248d00a15c71068bf5fbca759eb43e62bae64fbab4d`；`pdftotext` 印刷版/网页版文字层逐字节一致（`-layout` 各 106945 字节、无 layout 各 52400 字节，文字层完整；逐页 8/8 一致）。网页版较 Q63 值 −75 B 系 fontTools 每次生成随机 6 字符子集前缀所致，文字层逐字节一致，非内容变化。
- `.text.md`：`2026-w50-fr-ja.text.md`，**51910 字节**，SHA-256 `cd66e0896f66e9df368eb368ad8fa9a1910979c1f33b1b9f2d706f6ddf02a40b`（547 条目、150 题、Answers 附录 150/150 逐号核对齐全）。
- `ABSTRACT.txt`：一行日语，无 ASCII 双引号：レ・ブルー優勝40-34、合意なき予算、リヨン光の祭典、ミス・フランスと第40回テレトン：読んでフランス語を学ぶ日本語読者のためのフランス語週刊——150問、A2–B2、2026年12月7日–13日。
- P8 最小字号：**{'print': 11.25, 'web': 11.25}**（PyMuPDF 实测，≥ 9.75pt 下限；SOP §1.1 目标 11.25pt）。
- 栏头出框扫查：**0 flags**（`sweep_text_overflow.py`：right>1890 或 y>2690）。
- 奶油盒标题扫描：BOXTITLE 41 titles, 403 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal。
- 奶油盒溢出扫查：**0 SPILL**（`tools/spill_sweep.py`：33 奶油盒、129 候选、129 OBSERVE 均为邻栏标题/说明行等同流测试未通过项，非溢出；候选数 127→129 系 F8 句变长新增 2 条）。
- 8 版卡面目视（印刷版 PDF 渲染卡）：**零问题（8 版联版目视；P3/P5/P6 栏头已去 gloss，版面无溢出/重叠）**。本次 fix4 同步另加 8 卡全目视：P2 F8 新句（340 euros，Cofidis / CSA）与 P6 F7 新句（annulée par le Sénat, défendue par les députés）完整无溢出，P8 Q117「C. jeudi 26」在位；其余各版干净。本次 fix5 同步另加 8 卡全目视（2026-12-05 07:06 新卡）：P8 C 阅读短文 T1 新句与 H 范文 T2 新句完整无溢出，Q125–129 键 A/B/A/A/A 在位；其余各版干净。

## 五、修正记录

- sync-fix5（2026-12-05，fr-sync-E2 续做员）：随 core-fr fix5 同步 T1 + T2（Téléthon 日期错位修正）。源码接手时已是同步后状态（`content8.py:115` T1「achètent des lumignons au marché de Noël」、`:193` T2「on présentait les candidates de Miss France et les équipes du derby」，前任 Sync-C 04:53 改完；本轮一行未改，只核验 + 从 `run.py` 重跑完整渲染——前任 04:56 渲染刚启动即中断，`build-ja.log` 止于 run.py 启动后）。构建：`run.py` rc=0（TOTAL 150）；`render.py` rc=0；`webpdf.py` rc=0；`.text.md` diff 恰 2 行（L1007 T1、L1059 T2）。三产物：print 16,653,047 B（`c07ee357…9bbac0`）、web 1,581,965 B（`e50564fc…fbab4d`）、`.text.md` 51,910 B（`cd66e089…02a40b`）；仅 p8 SVG 变化（`b0419801…` → `7c418647…`），其余 7 页逐字节一致。全部门禁全绿：freeze baseline 8/8、p8 compare CLEAN（keydiff=[150]）、occlusion 0、boxtitle 0 DEFECT、spill 0（129 候选）、sweep 0、probe_cjk CLEAN、print/web 文字层逐页 8/8 一致（layout 各 106,945 B、无 layout 各 52,400 B）、P8 最小字号 11.25pt、TO-FILL 0；freeze diff 对核心版 CJK 3,577 不变、拉丁串 294（Q63 轮的 305 系核心已 fix5、本版未同步时的差值，本轮同步后回落）；Q125–129 键 A/B/A/A/A 不变；五层核验旧串全 0、新串在位（`verify_fix5.py` 原始整串计数的 8 项 FAIL 均为行末断行/节点拼接伪影，空白归一化后全过，见 SYNC-LOG §九/五）；8 卡全目视零问题。详见 `SYNC-LOG.md` §九；门禁输出存档于 `hidden_files/w50/scratch-fr-sync-E-C/`。同步 ≠ 定稿：定稿须另派 round5 全量重校。
- fix-q63-rerender（2026-12-05，fr-ja Q63 fix 员）：Q63 源码已由前任修复员改对（`expl.py:288` `n_photo2`「生徒たちが投票した」，2026-12-02；见 fix-nphoto2 条），本轮进场核实已是改后状态，**本轮源码 0 行改动**（旧值「ジュネです」只剩 :259 n_vf5 与 :340 n_mcq_b7，两处正确 Jeunet 注记未动；核心 `core-fr/expl.py:275`「Les élèves ont voté」正确，未动）。接前任未重渲染之缺，全量重渲染 + 全部门禁重跑：`run.py` rc=0（TOTAL 150）、`render.py` rc=0、`webpdf.py` rc=0、`.text.md` diff 0 行；SVG 8/8 渲染前后逐字节一致。三产物：print 16,653,112 B（`ef0087a1…21cff9`，不变）、web 1,582,040 B（`aa6cb6d5…bfa1c`，+3 B 为 fontTools 随机子集前缀，文字层一致）、`.text.md` 51,897 B（`bc1146fc…93d8c`，不变）。全部门禁全绿：freeze baseline 8/8、freeze pre→post 0 变化、p8 compare CLEAN（keydiff=[150]）、occlusion 0、boxtitle 0 DEFECT、spill 0（129 候选）、sweep 0、probe_cjk CLEAN、print/web 文字层逐页 8/8 一致（layout 各 106,856 B、无 layout 各 52,383 B）、P8 最小字号 11.25pt、TO-FILL 0；freeze diff 对核心版 CJK 3,577 不变、拉丁串 305（较 fix4 的 294 +11，全在 P8，系核心 fix5 改写核心 P8 短文所致，本版 P8 未变，fix5 fanout 同步由协调员另派）。8 卡全目视零问题（P5 Q63 题干完整、P8 `63. B` 裸键在位）。详见 `FIX-LOG.md`；门禁输出存档于 `hidden_files/w50/scratch-fr-q63-fix/`。修复 ≠ 定稿：定稿须另派 round 全量重校。
- sync-fix4（2026-12-02，fr-sync-D）：随 core-fr fix4 同步 F7 + F8，并复核 Q117。源码接手时已是同步后状态（`content12.py` / `content56.py` mtime 2026-12-02 18:50:24 UTC，为覆盖 11 个 fr 版的批量操作所写；本轮一行未改，只核验 + 重渲染）：F7 `content56.py:103`「annulée par le Sénat, défendue par les députés」与核心逐字相同（diff 仅既有字号补丁），F8 `content12.py:171`「340 euros, selon le baromètre Cofidis / CSA de novembre 2026」与核心逐字相同（diff 仅既有字号补丁），Q117 `content8.py:101`「C. jeudi 26」与 core-fr 逐字节相同（SHA `9c32961c…086c4`）；`expl.py` 无 F7/F8 对应译文，未动。构建：`run.py` rc=0（TOTAL 150）；`render.py` 首次 rc=1（EDQUOT，写 p6 卡失败），等 3 分钟后重跑 rc=0；`webpdf.py` rc=0；`.text.md` diff 恰 2 行（L211 F8、L683 F7）。三产物：print 16,653,112 B（`ef0087a1…21cff9`）、web 1,582,037 B（`052c9ebf…9da32`）、`.text.md` 51,897 B（`bc1146fc…93d8c`）。全部门禁全绿：freeze baseline 8/8、p8 compare CLEAN（keydiff=[150]）、occlusion 0、boxtitle 0 DEFECT、spill 0（129 候选）、sweep 0、print/web 文字层逐字节一致（layout 各 106,856 B、无 layout 各 52,383 B）、P8 最小字号 11.25pt、TO-FILL 0；freeze pre→post 仅 p2/p6 变化（恰为 F7/F8）；五层核验旧串全 0、新串在位（源码层 F7 计 0 与 print/web 整串计 0 均为换行/脚本伪影，片段已逐项核对，见 SYNC-LOG §五）；8 卡全目视零问题。详见 `SYNC-LOG.md`；门禁输出存档于 `hidden_files/w50/scratch-fr-sync-D/`。同步 ≠ 定稿：定稿须另派 round5 全量重校。
- fix-nphoto2（2026-12-02，注记修复员，第十五任恢复协调员派出）：round4 已证实、协调员复核在位——`expl.py:288` `n_photo2` 错置为「ジュネです」（= "C'est Jeunet"，属 Q123 n_vf5 / Q30 n_mcq_b7 的注记，正确，绝不动），Q63（Ydriss 如何被淘汰，键 B「par les élèves」；正文「les élèves ont voté, quatre voix contre deux, en faveur de Brieuc」；核心版 `core-fr expl.py:275`「Les élèves ont voté」）正确注记为「生徒たちが投票した」。只改 :288 一处；Q63 不在 P8 印刷注记集内（121/150），读者面零影响。**未重渲染**：三产物 SHA 与 round4 核实值逐字节一致——print `8ed757b0…58802`（16,653,037 B）、web `843d39d9…ab4f2`（1,581,973 B）、.text.md `5043fbd8…68123`（51,856 B）；改后 grep「ジュネです」只剩 :259 n_vf5 与 :340 n_mcq_b7 两处。详见 `hidden_files/w50/scratch-fr-ja-fix-nphoto2/FIX-LOG.md`。修复 ≠ 定稿：定稿由协调员复核后裁定（产物未变，round4 产品核验仍然有效）。
- sync-Q117（2026-12-02，接续员）：随 core-fr fix3 同步 Q117 干涉项 C `mercredi 26` → `jeudi 26`（11 月 26 日确为周四；上一任 10:43 仅取锁超时未构建，所谓“同步完成”为假完成，本轮为真重渲染）。源码 `content8.py:101` 与 core-fr 逐字节相同（diff 0 行；全版 `mercredi 26` 0 残留）；答案键 B 未变；Q119（:103，`C. jeudi 26`）未动；fix1 D1/D2/L1（box_senat、n_fill5f、n_gp3）仍在位；Q58 三处 Lille 写法未动。仅 P8 一页 SVG 变化（`36688f74…` → `b0419801…`），其余 7 页逐字节一致；全量重渲染 + 全部门禁重跑全绿（详见 `hidden_files/w50/scratch-fr-ja-sync-q117/SYNC-LOG.md`；门禁输出存档于同目录）。同步 ≠ 定稿：定稿须另派 round4 全量重校（round3 定稿结论只覆盖重渲染前产物）。
- sync（2026-12-01，接续员）：随 core-fr fix2（round4，print `7cee2fef…`）同步 Q58 改 Lille 写法——`content34.py:161` 辩论框「sa victoire contre Lille」、`:193` 题干「Lille a perdu contre ___ , le promu」、expl.py `n_micro4c` P8 注记「ル・マンがリールに勝つ」（三处核验通过；`*.py` 内旧 Q58 写法「victoire à Marseille / Marseille a perdu / gagne à Marseille」0 残留；其余 Marseille 出现均为积分榜/赛程等合法引用，非 Q58 旧写法）。D1/D2/L1（fix1 三处：box_senat、n_fill5f、n_gp3）仍在位，源码 SHA 与改后记录一致（content34.py `1bf99a66…`、expl.py `50c65966…`）。仅 P4、P8 两页 SVG 变化，其余 6 页字节一致；全量重渲染 + 全部门禁重跑全绿（详见 `hidden_files/w50/scratch-fr-ja-sync/SYNC-LOG.md`；门禁输出存档于 `hidden_files/w50/scratch-fr-ja-sync/`）。定稿须另派独立校对一整轮全量校对零问题。
- fix1（2026-12-01，接续员）：round1 三处讲解层修正——`expl.py` box_senat「法案は混合委員会に送られます。」、n_fill5f「フュチュロスコープに行く」（P8 Q72 注记）、n_gp3「四つの不定形：choisir」（P7 练习 99 注记，PRINT_NOTES 121 题之外、任何一页不印出，源码已改对、无可见版面变化）。仅 P6、P8 两页 SVG 变化，其余 6 页字节一致；全部门禁重跑全绿（详见 `FIX1-LOG.md`；门禁输出存档于 `hidden_files/w50/scratch-fr-ja-fix1/`）。P2 底部孤立 `D LES MOTS` 栏头为既有版式（P2 与旧版逐字节一致），留待 round2 裁定。
- attempt-5（接续员，2026-12-01）：接手核查发现上一任留下的 PDF（23:46/47）与 `.text.md`（23:41）均早于 `expl.py` 栏头改动（23:54）与 SVG 重生成（23:58–59），已过期。已重导 `.text.md`（与旧版仅 9 处栏头 gloss 差异，其余逐行一致）并重渲染；`run.py` 重跑 SVG 与旧版字节一致（复现性验证，8/8）。
- attempt-4（上一任）：9 处栏头 gloss 缩短/去掉（见 §三补丁），修栏头出框；`n_gp8` 简析补入（W49 前例：ko glossed mettre→met，本版 `104. met（mettre → met）`）。

## 六、沿用说明（非缺陷，记入此处）

- P8 答案注记为简写版（定长槽位所限；核心版法语注记原为短语，fan-out 注记取要点词/日期/数字，答案键本身与核心版逐字相同）。
- P8 印出注记 121/150：`PRINT_NOTES` 设计（29 题无括号注记但答案全部印出），与核心版一致，非缺陷。
- P8 简析逐条核对无漏译（pt-zh 教训对照）：`n_` 键 128/128 与核心版 1:1 齐全，`writing_note` 已写；P8 E 节 `stem_e1`–`stem_e5` 为冻结法语原文。
- recap 数字框冻结裁定：P6 日程 recap 三行数字框是冻结正文，一律留法语原文，绝不翻译（`audit_freeze_diff.py` v2：新增数字 token 0 个）。
- 冻结事实（核心版定稿，fan-out 不得改回去）：混合委员会 11 月 26 日失败、法甲第 12 轮赛果均按已兑现写；Téléthon 总额、第 13/14 轮赛果、法国小姐 2027 结果、参议院 12 月 9 日投票后续、灯光节总结、女手欧锦赛决赛、星学院 12 月 5/11 日黄金档均按 prévu/指向 VOL.8，未补填结果。
- TO-FILL：法语核心版 SVG 内无字面 `TO-FILL` 字符串（grep 0 处；该数字为西班牙语核心版口径）；填数槽位体现为 16 处 VOL.8 指向（本版同样 16 处，`grep -c VOL.8` 核对），填数轮 12-04–07 统一更新，见 §七 10 项清单。
- probe-cjk「冠」假报：zh 版探针把「冠军」的「冠」误报为单字形独有字（zh-cn 报 traditional-only、zh-tw 报 simplified-only，同一字反向误报，证实为探针字表错误；「冠」简繁同形）。ja 版探针 CLEAN。
- 栏头出框扫查口径：C 组 sweep（`gates_svg.sh` 内本组版）0 flags；`scratch-es-fanout-B/sweep_text_overflow.py` 内写 es 版清单，不覆盖 fr 版，故以 C 组 sweep 为准。

## 七、待填清单（TO-FILL，建版时尚不存在，绝不编造）

**VOL.7 已填（W49 承诺兑现，见 §二）：**混合委员会结果（11 月 26 日失败）、法甲第 12 轮赛果（11 月 27–29 日）。法国小姐 2027 已兑现为预告（结果属 VOL.8）。

**VOL.8 待填：**

1. **Téléthon 筹款总额**：12 月 4–5 日募捐，周日（12 月 6 日）晚上公布总额。P1、P2、P4、P6、P7 均写作 « Le total sera dans le VOL.8. »；VOL.8 填数。
2. **法甲第 13 轮赛果**：12 月 4–6 日（Toulouse–PSG；Lille–Auxerre、Lens–Le Havre、Monaco–Angers、Paris FC–Le Mans、Strasbourg–Lorient；Troyes–Lyon、Rennes–Brest、Marseille–Nice 20 h 45）。P4 正文写作赛程预告；VOL.8 填数。
3. **法甲第 14 轮赛果**：12 月 11–13 日（Auxerre–Toulouse；PSG–Paris FC 德比、Nice–Lens；Lyon–Marseille Olympico）。P4 正文写作赛程预告；VOL.8 填数。
4. **法国小姐 2027 结果**：12 月 12 日周六晚 Futuroscope 揭晓。P1、P3、P5 均写作预告；VOL.8 填数。
5. **参议院 12 月 9 日投票与预算后续**：12 月 9 日周三国家预算整体庄严投票；混合委员会 12 月中旬；12 月 17 日周四午夜总期限（宪法第 47 条）。P6 全文写作日程/前瞻；VOL.8 填数。
6. **Fête des Lumières 总结**：12 月 5–8 日举办，8 日烛光上山；部分作品延至 2027 年 1 月 3 日。P3 写作预告；VOL.8 写总结。
7. **女手欧锦赛决赛**：12 月 20 日周日卡托维兹。P4 写作赛程预告；VOL.8 填数（决赛在 VOL.8 刊期内）。
8. **星学院 12 月 5 日黄金档结果与 12 月 11 日周五黄金档**：12 月 5 日周六音乐剧主题黄金档（嘉宾 Soprano、Angèle）与 12 月 11 日周五破例黄金档均在冻稿后。P5 写作预告；VOL.8 填数。
9. **读者来信（F-MAIL 规则）**：投稿只认用户直接发来的；用户未直接发来投稿即无来信，**不查邮箱、不核实邮箱状态**。本期 P7 读者园地为标注明确的编辑部示例（见 §二.4）；入仓前不核查邮箱。
10. **2027 总统大选新民调**：如 VOL.8 冻稿前出新民调，须以确切来源更新，不得编造新数；本期只用 W49 已核实的 Ifop 11 月 18 日 / Elabe 11 月 14 日数据（见 §三）。

## 八、图片授权

- P1 `rugby-xv-1920.jpg`：1920 年法国橄榄球队合影，公共领域。
- P2 `bruegel-hiver.jpg`：勃鲁盖尔《雪中猎人》（1565），公共领域。
- P3 `melies-lune.jpg`：梅里爱《月球旅行记》（1902），公共领域。
- P5 `cheret-athenee.jpg`：夏雷雅典娜喜剧院海报，公共领域。
- P7 `littre-gravure.jpg`：利特雷版画肖像（Duvivier & Trichon），公共领域。
- P8 `atget-paris.jpg`：阿特热巴黎街景，公共领域。
- 规则：实际排入版面的 6 图为 P1/P2/P3/P5/P7/P8 各一图，P4/P6 无图；6 图 credits 详见 `assets/CREDITS.md`（含作者、来源、验证日期 2026-11-30）。被拒：利特雷 1863 年词典第 941 页扫描件——CC BY-SA 4.0，非公版，未用。`assets/lucerna-moth.svg` 为刊头飞蛾矢量源，构建代码未直接引用（飞蛾由 `svglib.py` 内联绘制）。以上与核心版 KIT §四相同，本版图片与核心版同一批，未更换。

## 九、核验补记（2026-12-01，法语 C 组接续员；本 KIT 不宣布定稿，定稿待独立校对）

- 本版由 fr-fanout-C attempt-5 接续完成（上一任 2026-11-30 23:59 后失联，无回告；磁盘实测为准，能复用的复用）。
- 机械门禁全部独立重跑（`tools/freeze.py`、`tools/p8.py`、`tools/occlusion_audit.py`、`boxtitle_check.py`、sweep、`audit_freeze_diff.py`、print/web 文字层、P8 字号），输出存档于 `hidden_files/w50/scratch-fr-fanout-C/`（`ja-*.log`、`post-gates-ja.json`）。
- 定稿须另派独立校对一整轮全量校对零问题；本 KIT 只交付可校对的成品，不宣布定稿。
