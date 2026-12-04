# WEEKLY-KIT — Le Lucerna · 法语周报 VOL.7 · 繁體中文（zh-tw）讲解版

- 目标语：法语（fr）；读者母语：繁體中文（zh-tw）；期号 VOL.7，总第 7 期。
- 刊期：2026 年 12 月 7 日（周一）至 12 月 13 日（周日）；slug 周 `2026-w50`；frontmatter 周 `2026-W50`；weekStart `2026-12-07`，weekEnd `2026-12-13`。冻稿：2026 年 11 月 30 日（周日）。
- 刊名：`Le Lucerna`。版式：8 版，1950×2700，4 栏，页脚配对标识每版可见，P1 配对徽章可见。
- 练习：150 道（P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42），分级 A2 52 · B1 75 · B2 23。P8 答案全部由登记表生成；印出注记 121/150（`tools/p8.py extract` 实测，parse: joined）。P8 E 节为法语→法语改写（与核心版一致，`stem_e1`–`stem_e5` 冻结）。
- 词汇表：6 组 gloss + 词表（节日、足球、电视）；金句 8 句，全部逐字出自本期 P1–P6 正文（核心版校验 8/8）；范文《Mon samedi 12 décembre》97 词，在 80–100 词要求内。以上均与核心版相同；仅讲解层为繁體中文（zh-tw）。
- 讲解层：`expl.py` 共 310 键，全部本期原生繁體中文写就（非经中文转译），其中 5 条 `stem_e1`–`stem_e5` 为冻结法语改写句原文照用；`note_wrap` 为 `half`，译注前缀 `gloss_prefix` 为 `譯注｜`。家具字符串取自 `tools/tables.py furniture zh-tw --target fr --week 2026-W50`；徽章 `法語正文　繁體中文講解 — 給繁體中文讀者的版本`。

## 一、内容

各版内容与核心版相同（P1 橄榄球国家锦标赛决赛法国 40-34 胜南非首夺冠军 + 预算第二主题 + 法甲第 12 轮闪讯 + 法国小姐预告 + 议程表；P2 最低工资 + 圣诞火车 + 圣诞孤独研究 + Téléthon 预告 + 斯特拉斯堡圣诞市场 + 日期说法；P3 里昂灯光节 + 法国小姐 2027 预告 + 周三电影；P4 橄榄球决赛复述 + 法甲第 12 轮全结果 + 第 14 轮预告 + 女手欧锦赛；P5 星学院第 14 季 + 参议院 3% 税 + 法国小姐青年角度；P6 预算深读 + 民调 + 日程图；P7 精讲/金句/诊所/读者园地/VOL.8 预告；P8 综合评估）。事实来源与图片（6 张公共领域图排入版面：P1 1920 年法国队合影、P2 勃鲁盖尔《雪中猎人》、P3 梅里爱《月球旅行记》、P5 夏雷雅典娜喜剧院海报、P7 利特雷版画、P8 阿特热巴黎街景）见核心版 KIT §三、§四，本版不再重复。

## 二、兑现 W49 承诺

与核心版 KIT §二相同：混合委员会结果已兑现（11 月 26 日周四失败，文本 12 月 7 日周一起回国民议会新读）；法甲第 12 轮赛果已兑现（9 场 33 球，积分榜 PSG 29、Paris FC 23、Marseille 21、Brest 21）；法国小姐 2027 已兑现为预告（12 月 12 日周六 Futuroscope，结果属 VOL.8）；真实来信未收到，沿用 W47/W48/W49 做法（截至付印未收到 VOL.7 投稿，VOL.8 将点评真实投稿；投稿只认用户直接发来的，不查邮箱）；Téléthon 总额与第 13 轮赛果归属 VOL.8（见 §七）。

## 三、构建与复现

构建目录：`production/2026-w50/2026-w50-fr-zh-tw/`（由核心版 `core-fr` 复制 `*.py` + `assets/`，仅替换 `expl.py`；`content12.py`、`content34.py`、`content56.py`、`content7.py`、`content8.py`、`bslib4.py`、`run.py` 与核心版字节相同）。构建与门禁解释器均为 `~/workspace/weekly-git/tools/venv/bin/python`（Pillow 13.0.0）。与核心版的差异：`svglib.py` 为繁體字形变体（Noto Serif/Sans CJK TC，`_tc_index`）；`render.py` 仅 BASE 路径与印刷 PDF 名两处不同。标题字号补丁（`HEAD TOO WIDE` 实测后按最大适配字号修）：
无字号补丁。`expl.py` 4 处栏头去 gloss（attempt-5，栏头出框实测后修）：head_zoom 去「里昂數字」、head_chiffres 去「體育數字」、head_sortir 去「本週去哪兒」、head_3dates 去「理解問題的三個日期」，法语标题原文一律不动；其余栏头 gloss 保留（实测不溢出）。
构建器：`hidden_files/w50/scratch-fr-fanout-C/make_expl.py`（从冻结核心 `core-fr/expl.py` 生成三版 `expl.py`，310 键全覆盖断言；简繁各自原生写就，绝不互译；`stem_e*` 等冻结键逐字节保留法语原文）。

复现：

```bash
cd ~/workspace/weekly-git/production/2026-w50/2026-w50-fr-zh-tw
~/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/*.svg
~/workspace/weekly-git/tools/venv/bin/python render.py      # -> cards/*.png + La-Lucerna-VOL7-fr-zh-tw.pdf
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL7-fr-zh-tw-web.pdf
```

`.text.md` 由源稿导出器从 `content*.py` 源稿导出（非 PDF 反抽），见工作记录 `hidden_files/w50/scratch-fr/export_fr_w50.py`（复用 W49 核心版导出器 stub，含 P7 利特雷图注 stub-insert 修复）。

## 四、门禁输出（实测，全绿）

- `run.py` exit 0，零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`；TOTAL 150（按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23）。
- `tools/occlusion_audit.py`：**0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）。
- `tools/p8.py extract --total 150`：印出注记集 **121/150**（parse: joined）。`p8.py compare`（对核心版 P8）：**noted=121 status=CLEAN keydiff=[150] missing=[] extra_count=0**。
- 冻结：`tools/freeze.py baseline`（`--build` 本版目录）：**8/8** SVG 字节一致（p1 `f9673fbadd9ac0cec40c97982f505445dfd6bdc1336abee6c1e645e9483a0f39`、p2 `aea781e8b8ff4d49e170314e635b8dbb334db601947fb0466c2c0927bd0fedb8`（fix4 F8 改动，见 §五）、p3 `0cdd13279ac76df043c1181656855bd028760e5fe151f39ecacf39e7b961e2f0`、p4 `6f85ee6f02751b7f02123dcca13ec5c313fca1b53ffb84b727e378bc766b11f0`（Q58 同步改动，见 §五）、p5 `ceb563ebfc65d102053d4c8356a8cfd4577df37772b94073b5307e2f552fae6d`、p6 `f7e64e8e6933420a5ba7b379392ef0014bf50d5e955cb2365e539555e7d61199`（fix4 F7 改动，见 §五）、p7 `b8d779c73996e4ac9e96efcf061e7f4e181a83ad5030c19fb26799b9640ede5f`、p8 `a419e5e0e2aa7f5c1793dd5c237ea5ec3136c6e94259875e6f0285763e51972c`（Q117 同步改动，见 §五））；仅 p2/p6 两页较 Q63 版变化，其余 6 页字节相同。`freeze.py diff` 对核心版：新增 CJK 字符 2631（讲解层）；新增 Latin 字串 **257**（回落到 round4 水平；Q63 时 259 的 +2 系当时未同步的 F7/F8 新句，现已同步）；pre/post diff（svg-before 对现版）仅 p2 +3/−1、p6 +1/−1，CJK 0、Latin +3，恰为 F7/F8 两句。`audit_freeze_diff.py`（v2，冻结字面逐条核对 + 数字 token 核对）：**PASS**（326 条冻结字面变化 0 条，新增数字 token 0 个）——Q63 时对 fix4 核心为 FAIL（2 字面 + 数字 471），本次同步已闭合。Q58 两句已与核心版一致（见 §五同步条目；fix1 时此项 FAIL 的旧裁定已被 14:22 裁决取代，不得沿用）。
- 印刷版 PDF：8 页，**12563277 字节**，SHA-256 `f91bb85b818190086b8f8b6bdc66075272fc9c8c2f71b9dc08d097518ba70542`（fix4 同步重渲染实测，2026-12-02 19:26:49 UTC；较 Q63 版 +70 字节）。
- 网页版 PDF（`tools/webpdf.py`）：8 页，**1623374 字节**（< 7 MB），SHA-256 `a67d57cd15342ca1adc8922c8c4cfb6082b27cc13fce129b85868b6e96a78146`（fix4 同步重渲染实测，19:27:28 UTC；较 Q63 版 +68 字节）；`pdftotext` 印刷版/网页版文字层逐字节一致（plain 各 50015 字节、layout 各 105269 字节，8/8 页逐字同，文字层完整）。
- `.text.md`：`2026-w50-fr-zh-tw.text.md`，**49775 字节**，SHA-256 `83f759fb01dbfb58a1ec85846f9e74a7967a1ccb852fde150e0a992ac3c93a3c`（1097 行、547 条目、150 题、Answers 附录 150/150 逐号核对齐全；由 `export_fr_w50.py` 从源稿重导，19:27:29 UTC；较 Q63 版 +41 字节）。
- `ABSTRACT.txt`：一行繁體中文，无 ASCII 双引号：Le Lucerna 法語週報：法國隊40-34首奪橄欖球冠軍、預算未達成協議、里昂燈光節、法國小姐與第40屆Téléthon慈善募捐——給中文讀者以閱讀學法語的150道練習題，A2–B2，2026年12月7日至12月13日。
- P8 最小字号：**{'print': 11.25, 'web': 11.25}**（PyMuPDF 实测，≥ 9.75pt 下限；SOP §1.1 目标 11.25pt）。
- 栏头出框扫查：**0 flags**（`sweep_text_overflow.py`：right>1890 或 y>2690）。
- 奶油盒标题扫描：BOXTITLE 40 titles, 388 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal。
- 8 版卡面目视（印刷版 PDF 渲染卡）：**零问题（8 版联版目视 + P5 栏头全幅裁图复核）**。

## 五、修正记录

- sync fix4（F7/F8 同步，收尾员，2026-12-02；渲染由上一任 19:26–19:27 完成，本轮只做独立复核与收尾，未重渲染）：依 core-fr fix4，F7 `content56.py:103`「rétablie par le Sénat, refusée par les députés」→「annulée par le Sénat, défendue par les députés」；F8 `content12.py:171`「environ 471,60 euros」→「340 euros, selon le baromètre Cofidis / CSA de novembre 2026」。源码两行与 core-fr 逐字节一致（整行比对 True），旧串源码 0 残留。产物（磁盘实测）：print 12,563,277 B / SHA `f91bb85b…`、web 1,623,374 B / SHA `a67d57cd…`、`.text.md` 49,775 B / SHA `83f759fb…`；SVG 仅 p2/p6 变化（p2 `aea781e8…`、p6 `f7e64e8e…`），其余 6 页字节同。门禁**全部独立重跑**（`run_gates_fix4.py` 本轮重跑 EXIT=0，`gates-fix4-rerun.log`）：freeze 8/8、freeze-diff CJK 2631 / Latin 257（回落到 round4 水平）、pre/post 仅 p2 +3/−1、p6 +1/−1、p8 compare CLEAN（keydiff=[150]）、occlusion 0、print/web 文字层 8/8 一致（plain 各 50015 B、layout 各 105269 B）、P8 最小字号 11.25pt、boxtitle 0/0/0、spill 0 SPILL（128 OBSERVE）、sweep 0 flags、TO-FILL 0、VOL.8 16 处；`audit_freeze_diff` v2 **PASS**（Q63 时对 fix4 核心 FAIL 的 2 字面 + 数字 471 已闭合）。五层核验（本轮独立脚本 `verify_fix4_closeout.py`）：F7/F8 新句源码/SVG/print/web/.text.md 各 1，旧串各层 0；Q63（`學員投票淘汰` 源码独有、63 ∉ PRINT_NOTES）、Q58（Lille 两句各层 1，注记在 P8 SVG 中为断行「勒芒主 場 2-1 擊敗里爾」）、Q117（`jeudi 26` 各层 4）均未动。查实的旧日志问题：`verify-fix4.log` 的 Q63 行称 SVG 1 / .text.md 1 为误报（本轮同一归一化函数重算为 0，与 gates json 及 FIX-LOG 一致）；gates 脚本字面计数在 SVG/print/web 层报 0 系 tspans 断行与 pdftotext 栏间交错所致，layout 栏序读法已证实两句完整在位（F7 P6 左栏、F8 P2 中栏连续行）。工作日志 `hidden_files/w50/scratch-fr-zh-tw-sync-fix4/`、本版 `SYNC-LOG.md`。同步完 ≠ 定稿，round5 另派全量重校。
- fix-Q63（修复员，2026-12-02 18:37–18:47 UTC；续作）：依 proofread-round4 §一唯一问题，Q63 登記注記 `n_photo2` 錯位。源码核验：`expl.py:261` 已是「學員投票淘汰」（上一任 16:00 前已改，diff vs `expl.py.before` 仅此 1 行；本轮 AST 核验核心 `"Les élèves ont voté"`、登记 `content56.py:27`、63 不在 `PRINT_NOTES`、旧串全版仅剩 Q30/Q123 两处，未重改源码）。上一任只完成 run/render 即被取消（webpdf 中断、无 export）；本轮 18:42:03Z 取锁成功（等 core-fr fix4 渲染，attempt 54、268 秒），全量重渲染 run/render/webpdf/export 均 rc=0（18:44:10Z），`.text.md` 重导 diff 0 行。产物：print SHA `958c64e1…` 12,563,207 B（与 round4 逐字节同）、web SHA `108d1ccf…` 1,623,306 B（差 4 字节系子集化随机标签，文字层逐字节同）、`.text.md` SHA `f05e63ef…` 49,734 B（逐字节同）、SVG 8/8 与 round4 前相同。门禁：freeze 8/8、p8 extract 121/150、p8 compare CLEAN（keydiff=[150]）、occlusion 0、print/web 文字层 8/8 一致（各 49,970 B）、P8 最小字号 11.25pt、boxtitle 0/0/0、spill 0 SPILL、sweep 0 flags、TO-FILL 0、VOL.8 16 处；五层核验新注記源码 1 其余 0、旧串各层 2、Q117/Q119/D1/D2/L1 在位。**注意**：`audit_freeze_diff` v2 对当前核心 FAIL（2 字面 + 数字 471），全部归因 core-fr fix4 F7（CMP 段 `annulée par le Sénat`）/F8（圣诞段 `340 euros`），本版仍印旧句，须协调员另派 F7/F8 同步（`core-fr/FIX4-LOG.md` §4.3 已预告 11 个扩散版同步）；本轮未扩范围。工作日志 `hidden_files/w50/scratch-fr-zh-tw-q63-fix/`、本版 `FIX-LOG.md`。修完 ≠ 定稿，round5 另派全量重校。
- sync（Q117 同步 jeudi 26，同步员，2026-12-02；第 2 任同步员渲染成功）：依 core-fr fix3（Q117 干涉项 C `mercredi 26` → `jeudi 26`，11 月 26 日确为周四）。源码改动 `content8.py:101` 由上一任已落盘，本轮核验与 core-fr 逐字节一致（全文件 SHA-256 `9c32961cfd77370888b6ec17244b4a372b50eadcd7d3ace3c9a5770c714086c4`，两边相同），未重复改源码；`content8.py.before` 与现版 diff 仅 :101 一行。上一任只改源码 1 行即取锁超时中断（take-lock.log 止于 attempt=180、902s），其“同步完成 10:41”为假完成，13:13 已由 round3 核查员查实；本轮为补 Batch 1 空出的槽位重派。取锁：13:25:28Z 成功（token `fr-zh-tw-sync-q117-r2 2026-12-02T13:17:49Z pid-22049`，attempt 92、耗时 459s，45 分钟 cap；此前 fr-ja-sync-q117、ko-fr-sync-fix4 依次持锁）。run.py exit 0（TOTAL 150，按版 10/15/18/18/17/18/12/42，按级 A2 52 · B1 75 · B2 23，零 FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE）、render.py exit 0、webpdf exit 0、`.text.md` 重导 diff 仅 Q117 1 行（989 行）。重渲染后门禁：freeze 8/8（仅 p8 一页 SVG 变化 `37ab102f…` → `a419e5e0…`，其余 7 页字节相同；freeze-diff pre/post 仅 p8 +1/−1 拉丁字串、CJK 0）、p8 extract 121/150（parse: joined）、p8 compare CLEAN（keydiff=[150]）、occlusion 0（自检 6 类全触发）、boxtitle 0 DEFECT / 0 OBSERVE / 0 marginal、spill 0 SPILL（127 OBSERVE）、sweep 0 flags、print/web 文字层 8/8 一致（pdftotext 各 49970 B，layout 各 105309 B）、P8 最小字号 11.25pt、TO-FILL 0、VOL.8 16 处。五层验证（`verify_q117.py`）：`mercredi 26` 源码/SVG/print/web/.text.md 各层 0、`C. mercredi 26` 各层 0；`jeudi 26` 各层 4、`C. jeudi 26` 各层 2、Q117 全题干各层 1；答案键 B 未变（`117. B (決賽在 29 日星期日)` 各层 1）、Q119 未动（`mercredi 18` 各层 1、`119. C (混合委員會在 26 日星期四失敗)` 各层 1）。fix1 四处在位：D1 `法案送交混合委員會` 各层 1、D2 `去 Futuroscope 看晚會` 各层 1、L1 `四個不定式：choisir` 源码 1（渲染层为既有破折号写法「四個不定式 — gagner, voter, s'illuminer, choisir」，同步前即如此）、Q126 `下午出門去看燈光` 各层 1；旧字串 `去電影院看場電影`、`四個時態：choisir` 各层 0。注：`法案回國民議會` 各层仍为 1，系 P6 日程行「12月7日星期一 — 社保法案回國民議會」（冻结正文 `Le texte va revenir à l'Assemblée lundi`），与 D1 框无关，非残留。Q58 正确，不列为问题。工作日志 `hidden_files/w50/scratch-fr-zh-tw-sync-q117/SYNC-LOG.md`。同步完 ≠ 定稿，round4 另派全量重校（round3 报告已写“未定稿”，未覆盖）。
- sync（Q58 同步 Lille，同步员，2026-12-01–02；第 5 轮渲染成功）：依 core-fr fix2（round4 定稿）+ 14:22 裁决（Q58 canonical 为 Lille；02:47 旧裁决已被取代），本版源码三处与核心同步：`content34.py:161` 辩论框 `sa victoire à Marseille` → `sa victoire contre Lille`；`content34.py:193` Q58 题干 `Marseille a perdu contre ___ , le promu.` → `Lille a perdu contre ___ , le promu.`；`expl.py:256` P8 答案 58 注记 `勒芒在客場擊敗了馬賽` → `勒芒主場 2-1 擊敗里爾`（第 12 轮为勒芒主场 2-1 胜里爾，见 `content34.py:120` 赛果表；直译「客場擊敗里爾」会是事实错误）。答案键仍 `Le Mans`（`content34.py:192` 未动），词库不变；D1/D2/L1 在位；旧字串 0 残留。改后 SHA：content34.py `b1a661fd0579005dde1037bc83f9143123b2c9634f06607936c7793fbd424a4b`、expl.py `bd2225306fcc896d9daabe164b70b62b32e7013ec19d0a4aa21519a29b187c43`。前 4 轮渲染员均取锁 20 分钟超时未渲染；第 5 轮 04:35:23Z 取锁成功（token `fr-zh-tw-sync-2026-12-02T04:33:19Z`，04:42:23Z 验 owner 后释放），run.py exit 0 TOTAL 150、render.py、webpdf 全量重建，`.text.md` 重导 diff 仅 Q58 3 行。重渲染后门禁：freeze 8/8（p4/p8 两页 SVG 变化，其余 6 页字节相同）、p8 compare CLEAN（keydiff=[150]）、occlusion 0、boxtitle 0/0/0、sweep 0、print/web 文字层 8/8 一致（各 49973 B）、P8 最小字号 11.25pt；`audit_freeze_diff.py` v2 **PASS**（Q58 两句已与核心一致；fix1 时此项 FAIL 所依的旧裁定已被 14:22 裁决取代，不得沿用）。工作日志 `hidden_files/w50/scratch-fr-zh-tw-sync/SYNC-LOG.md`。同步完 ≠ 定稿，round2 另派。
- fix1（修复员，2026-12-01）：依 proofread-round1 + 三处核心级错误核查，改 `expl.py` 4 处（详见本版 `FIX1-LOG.md`）：(1) Q126 `n_read2`「晚上出門去看燈光」→「下午出門去看燈光」（P8 答案注記，原文 `L'après-midi, ils vont voir les lumières de Lyon`）；(2) D1 `box_senat`「法案回國民議會。」→「法案送交混合委員會。」（P6 報刊短語框，法語原文 `« Le texte part en commission mixte. »` 方向為送交混合委員會，核心釋義 `Le texte repart à l'Assemblée.` 本身方向錯）；(3) D2 `n_fill5f`「去電影院看場電影」→「去 Futuroscope 看晚會」（Q72 `Pour voir la soirée, on peut ___ au Futuroscope.`，答案 `aller`）；(4) L1 `n_gp3`「四個時態：choisir」→「四個不定式：choisir」（`gagner, voter, s'illuminer, choisir` 為四個不定式，非時態；本版 `gp3` 栏已寫「四個不定式」）。Q58 **当时未动**：fix1 时按 proofread-round1「問題 1 為假問題」结论保留 Marseille 写法（`content34.py:161/193`、P8 答案注記原样保留）；后 14:22 裁决以 core-fr fix2 的 Lille 为 canonical，fix1 当时所依的旧裁定已被取代——本轮同步已按 14:22 裁决改為 Lille（见本节同步条目），该旧裁定不得再沿用。重渲染后门禁：freeze 8/8、p8 compare CLEAN（keydiff=[150]）、occlusion 0、boxtitle 0/0/0、sweep 0、print/web 文字层 8/8 一致（各 49978 B）、P8 最小字号 11.25pt；`audit_freeze_diff.py` v2 当时 FAIL 仅 Q58 两句（同步后已转 PASS，见 §四）。改动仅 p6/p8 两页 SVG 变化，其余 6 页字节相同；工作日志 `hidden_files/w50/scratch-fr-zh-tw-fix1/`。
- attempt-5（接续员，2026-12-01）：接手核查发现 4 处栏头出框（与 zh-cn 同源：P3/P4/P5/P6 法语标题 + 繁體 gloss 超宽）。按 ja 版已落实做法去 4 处中文 gloss（法语标题原文不动，`make_expl.py` 生成器同步改动），重跑后 boxtitle 0 DEFECT、occlusion 0、sweep 0。
- attempt-4 首轮 P8 `ATGET NOSPACE`：keys 流止于 col 2 y=2530.76，Atget 图无位；`expl.py` 重生成（补 `n_gp8` 等 310 键）后重跑，keys 流止于 col 3 y=2057.5，Atget 图落位于 y=2067.5。
- 本版 `.text.md`、`ABSTRACT.txt`、PDF 均为本轮新建；`expl.py` 310 键由 `make_expl.py` 从冻结核心生成（简繁各自原生写就，绝不互译），`n_gp8` 简析已补入。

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
- 机械门禁全部独立重跑（`tools/freeze.py`、`tools/p8.py`、`tools/occlusion_audit.py`、`boxtitle_check.py`、sweep、`audit_freeze_diff.py`、print/web 文字层、P8 字号），输出存档于 `hidden_files/w50/scratch-fr-fanout-C/`（`zh-tw-*.log`、`post-gates-zh-tw.json`）。
- 定稿须另派独立校对一整轮全量校对零问题；本 KIT 只交付可校对的成品，不宣布定稿。
