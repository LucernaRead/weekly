# WEEKLY-KIT — Le Lucerna · 法语周报 VOL.7 · 意大利语（it）讲解版

- 目标语：法语（fr）；读者母语：意大利语（it）；期号 VOL.7，总第 7 期。
- 刊期：2026 年 12 月 7 日（周一）至 12 月 13 日（周日）；slug 周 `2026-w50`；frontmatter 周 `2026-W50`；weekStart `2026-12-07`，weekEnd `2026-12-13`。冻稿：2026 年 11 月 30 日（周日）。
- 刊名：`Le Lucerna`。版式：8 版，1950×2700，4 栏，页脚配对标识每版可见，P1 配对徽章可见。
- 练习：150 道（P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42），分级 A2 52 · B1 75 · B2 23。P8 答案全部由登记表生成；印出注记 121/150（`tools/p8.py extract` 实测，parse: joined）。P8 E 节为法语→法语改写（与核心版一致，`stem_e1`–`stem_e5` 冻结）。
- 词汇表：6 组 gloss + 词表（节日、足球、电视）；金句 8 句，全部逐字出自本期 P1–P6 正文（核心版校验 8/8）；范文《Mon samedi 12 décembre》97 词，在 80–100 词要求内。以上均与核心版相同；仅讲解层为意大利语（it）。
- 讲解层：`expl.py` 共 310 键，全部本期原生意大利语写就（非经中文转译），其中 5 条 `stem_e1`–`stem_e5` 为冻结法语改写句原文照用；`note_wrap` 为 `half`，译注前缀 `gloss_prefix` 为 `Nota — `。家具字符串取自 `tools/tables.py furniture it --target fr --week 2026-W50`；徽章 `TESTI IN FRANCESE　SPIEGAZIONI IN ITALIANO — L'EDIZIONE PER I LETTORI ITALIANI`。

## 一、内容

各版内容与核心版相同（P1 橄榄球国家锦标赛决赛法国 40-34 胜南非首夺冠军 + 预算第二主题 + 法甲第 12 轮闪讯 + 法国小姐预告 + 议程表；P2 最低工资 + 圣诞火车 + 圣诞孤独研究 + Téléthon 预告 + 斯特拉斯堡圣诞市场 + 日期说法；P3 里昂灯光节 + 法国小姐 2027 预告 + 周三电影；P4 橄榄球决赛复述 + 法甲第 12 轮全结果 + 第 14 轮预告 + 女手欧锦赛；P5 星学院第 14 季 + 参议院 3% 税 + 法国小姐青年角度；P6 预算深读 + 民调 + 日程图；P7 精讲/金句/诊所/读者园地/VOL.8 预告；P8 综合评估）。事实来源与图片（6 张公共领域图排入版面：P1 1920 年法国队合影、P2 勃鲁盖尔《雪中猎人》、P3 梅里爱《月球旅行记》、P5 夏雷雅典娜喜剧院海报、P7 利特雷版画、P8 阿特热巴黎街景）见核心版 KIT §三、§四，本版不再重复。

## 二、兑现 W49 承诺

与核心版 KIT §二相同：混合委员会结果已兑现（11 月 26 日周四失败，文本 12 月 7 日周一起回国民议会新读）；法甲第 12 轮赛果已兑现（9 场 33 球，积分榜 PSG 29、Paris FC 23、Marseille 21、Brest 21）；法国小姐 2027 已兑现为预告（12 月 12 日周六 Futuroscope，结果属 VOL.8）；真实来信未收到，沿用 W47/W48/W49 做法（截至付印未收到 VOL.7 投稿，VOL.8 将点评真实投稿；投稿只认用户直接发来的，不查邮箱）；Téléthon 总额与第 13 轮赛果归属 VOL.8（见 §六）。

## 三、构建与复现

构建目录：`production/2026-w50/2026-w50-fr-it/`（由核心版 `core-fr` 复制 `*.py` + `assets/`，仅替换 `expl.py`；`content12.py`、`content34.py`、`content56.py`、`content7.py`、`content8.py`、`bslib4.py`、`run.py` 与核心版字节相同，标题字号补丁除外，见下）。构建与门禁解释器均为 `~/workspace/weekly-git/tools/venv/bin/python`（Pillow 13.0.0）。与核心版的差异：`svglib.py` 仅 `_D5_READER = "latin"`（核心为 `"cjk"`）一行不同；`render.py` 仅 BASE 路径与印刷 PDF 名两处不同。标题字号补丁（`HEAD TOO WIDE` 实测后按最大适配字号修）：
content12.py：sommaire 24→23pt、head_budget3 23→21pt；content34.py：mots_fetes 23→21pt、chiffres 23→20pt、mots_tennis 23→22pt。
构建器：`hidden_files/w50/scratch-fr-fanout-A/translate_expl.py`（en/de/es）/`translate_it.py`（it，原生意大利语写就，非经英文转译；`translate_expl.py` 的 `write_edition` 复用，310 键全覆盖断言 + 5 条冻结键逐字节核对）。

复现：

```bash
cd ~/workspace/weekly-git/production/2026-w50/2026-w50-fr-it
~/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/*.svg
~/workspace/weekly-git/tools/venv/bin/python render.py      # -> cards/*.png + La-Lucerna-VOL7-fr-it.pdf
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL7-fr-it-web.pdf
```

`.text.md` 由源稿导出器从 `content*.py` 源稿导出（非 PDF 反抽），见工作记录 `hidden_files/w50/scratch-fr/export_fr_w50.py`（复用 W49 核心版导出器 stub，含 P7 利特雷图注 stub-insert 修复）。

## 四、门禁输出（实测，全绿）

- `run.py` exit 0，零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`；TOTAL 150（按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23）。
- `tools/occlusion_audit.py`：**0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）。
- `tools/p8.py extract --total 150`：印出注记集 **121/150**（parse: joined）。`p8.py compare`（对核心版 P8）：**noted=121 status=CLEAN keydiff=[150] missing=[] extra_count=0**。
- 冻结：`tools/freeze.py baseline`（`--build` 本版目录）：**8/8** SVG 字节一致（p1 `e7f5df056638865670c70f17b6856ca140c54c6620c72b5cf54f44eb642baa8e`、p2 `e51281211ab95b1927ffd67e73298a1a7e9c3a2238c18adf52005ce81baa1ed3`、p3 `bf8c86d1c388498743bb72589f336093cffad2b0e100b57577d707729efed36b`、p4 `dd54c00cc31948894186e696d2067186921ece7744f2a9e869623bedcc97c0f5`、p5 `6bbf1450dbb6ff9c0f41f83d3413c8f06736d22ea03ab241a57fe97708b6a682`、p6 `74d1c63661ff064763231d41f19180f421e3c66be001ee8f3e98fcf3014d8d63`、p7 `813ed0edf4b16e9bb83e785a1a95b4ed72e22d00134b6e2bf98d7ece357d59d2`、p8 `fc581f5d8c19de3986cb8b9ffef37234f9f0b3e4afae6a5a3b96ac48a6122bb1`；Q58 sync 后仅 p4/p8 变，Q117 同步后仅 p8 再变，其余 7 张与 Q58 态逐字节相同；fix4 同步后仅 P2/P6 再变，其余 6 张与 Q117 态逐字节相同（见 SYNC-LOG.md））；`freeze.py diff` 对核心版：新增 CJK 字符 28 个（全部 U+3000，分版 4/6/4/4/5/2/2/1；新增 Latin 483，对 core fix2（Lille 版）实测；p4 +53/−45、p6 −36，其余与 fix1 同；Q117 同步重跑同值 28/483）；`audit_freeze_diff.py`（v2，冻结字面逐条核对 + 数字 token 核对）：326 条冻结字面 **0 条计数变化**；新增数字 token 0 个（fix1 时 2 条 Q58 变化系对照核心 SVG 仍为 02:44 interim 渲染，已随核心 fix2 解决，见 §五 sync 记录）。
- 印刷版 PDF：8 页，**11026490 字节**，SHA-256 `ca64890e2ddb9dca5841564ca9e7479eed05b462996e83c45eb4f7e4f0c2134a`（fix4 同步后重渲染，见 SYNC-LOG.md）。
- 网页版 PDF（`tools/webpdf.py`）：8 页，**1127783 字节**（< 7 MB），SHA-256 `152e6a9e4d3940d1f81ae4bbf50975a10e625deb6b45d2d765991dbfd9c48d26`；`pdftotext` 印刷版/网页版文字层逐字节一致（各 50454 字节，文字层完整；`-layout` 各 106132 字节亦一致）。
- `.text.md`：`2026-w50-fr-it.text.md`，**50167 字节**，SHA-256 `a1a2ce20e6122c2918ab6eb3fa1aa8e1eaa2a41bbeff81c1fe11e88c19d274c5`（547 条目、150 题、Answers 附录 150/150 逐号核对齐全；fix4 同步重导 diff 恰为 F7/F8 两行（Q117 同步重导 diff 恰为 1 行 L989））。
- `ABSTRACT.txt`：一行意大利语，无 ASCII 双引号：La Francia vince il primo titolo mondiale di rugby 40–34 contro il Sudafrica, Lione si illumina per la Fête des Lumières, il bilancio torna all'Assemblea e Miss Francia 2027 è presentata: un settimanale francese per lettori italiani che imparano il francese leggendo — 150 esercizi, A2–B2, 7–13 dicembre 2026.
- P8 最小字号：**{'print': 11.25, 'web': 11.25}**（PyMuPDF 实测，≥ 9.75pt 下限；SOP §1.1 目标 11.25pt）。
- 栏头出框扫查：**0 flags**（`sweep_text_overflow.py`：right>1890 或 y>2690）。
- 奶油盒标题扫描：BOXTITLE 37 titles, 282 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal（sync 重跑，相同）。
- 奶油盒整行溢出扫查：`tools/spill_sweep.py` 33 boxes, 112 candidates, 0 SPILL, 112 OBSERVE。
- 8 版卡面目视（印刷版 PDF 渲染卡）：**零问题**（2026-11-30 收尾员逐版看印刷卡面（cards/*.png 8 张拼板目视）：8/8 齐全，刊头/图片/答案区在位，无溢出、无空白页、无压页脚，零问题。）。fix4 同步后 2026-12-02 接续员重看印刷版 PDF 渲染的 8 张整页卡（`hidden_files/w50/scratch-fr-sync-C/qc-pages/` 拼板，P1–P8）：P2 F8「340 euros, selon le baromètre Cofidis / CSA de novembre 2026」与 P6 F7「annulée par le Sénat, défendue par les députés」均已印出（另有改动区全分辨率裁图），8/8 齐全、无溢出、无空白页、无压页脚，零问题。

## 五、修正记录

- **fix4 同步（2026-12-02，核心版 fix4 定稿 round5 零问题后）**：三项——Q117（`content8.py:101` `C. mercredi 26` → `C. jeudi 26`，本轮前已同步在位，本次复核未动）、F7（`content56.py:103` P6 养老金暂停句主语写反：`rétablie par le Sénat, refusée par les députés` → `annulée par le Sénat, défendue par les députés`）、F8（`content12.py:171` P2 礼物均价：`environ 471,60 euros` → `340 euros, selon le baromètre Cofidis / CSA de novembre 2026`）；`content56.py` / `content12.py` 改后与核心版逐字节相同。`expl.py` 未动（无注记引用旧句）。同步后核验：源码 + SVG + print/web PDF 文字层 + `.text.md` 五层——旧写法四串五层全 0；`jeudi 26` 五层各 4 处；F7/F8 新句在源码/SVG/`.text.md` 各 1 处，print/web 文字层因多栏排版精确整句计数为 0 但词句均在层内（`pdftotext` 直验 + 改动区全分辨率裁图在位）；`.text.md` 与 Q117 同步版 diff 恰为 F7/F8 两行；仅 P2/P6 两张 SVG 变哈希，其余 6 页逐字节相同；门禁全绿（freeze 8/8、p8 compare CLEAN、occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL、print/web 文字层逐字节一致、P8 最小字号 11.25pt、8 卡目检零问题）。详见 SYNC-LOG.md。修完不等于定稿，须另派 round2/round3 全量校对。
- fr-fr 误建同语配对目录已整目录删除（attempt 4 接手时仅构建代码 + 8 张 SVG，无 PDF/KIT/ABSTRACT/定稿产物）；本版 fr-it 由本轮新建（translate_it.py，原生意大利语写就）。
- 标题字号补丁 5 处（HEAD TOO WIDE 实测后按最大适配字号修，见 §三）。
- P7 工具箱标题原「BOÎTE À OUTILS　CASSETTA DEGLI ATTREZZI」报 HEAD TOO WIDE，改短为「BOÎTE À OUTILS　UTENSILI」，重跑 run.py 零警告。
- **KIT 纠正（2026-12-01）：本 KIT 初版写于 P7 标题改短重渲染之前，§四所记 print/web PDF 的 SHA 与尺寸已过期。重渲染后实测（2026-12-01 02:14 产物）：print 11,026,399 B、SHA `ff6f0dbf68a9e88838a959220c3c7e819a605db01b5d2eeb656ee3f13bc9115b`；web 1,127,694 B、SHA `af3e4cbadca7b7a0134fff3a7cefaa0e09b62a71031cdf68e71ddd440d364a34`；文字层各 50,402 字节（原记 50,408）。纠正员在当前成品上重跑全部关键门禁（freeze baseline 8/8、run.py 零警告 TOTAL 150、p8 extract 121/150、compare CLEAN、occlusion 0 flags、freeze diff 新增 CJK 27 个 U+3000、栏头出框扫查 0 flags、P8 最小字号 11.25pt），结果与初版一致、无回归；8 张 SVG 哈希与初版所记逐一相同、未变；`.text.md` SHA 与尺寸亦未变。仅修正本 KIT 数字，未动任何 PDF/SVG/源码。工作日志见 `hidden_files/w50/scratch-fr-it-kitfix/`。**
- **接续纠正（2026-12-01，fr-fanout-B 接续员）：固定槽位栏头核查发现 `head_chiffres`「LES CHIFFRES DU SPORT　CIFRE」unkerned 410 > 框限 400.5（12 槽位中唯一超框），按 W49 模式改为法语单语「LES CHIFFRES DU SPORT」（实测 311 ≤ 400.5）；其余 11 槽位实测均合框（最贴边 `head_mots_fetes` 384/400.5）。修复后 SVG 重跑（`it-run.log`，零警告，TOTAL 150，P8 keys 止于 2096.5）、PDF 重渲染（SHA 与上条所记逐字节相同，未变）、门禁重跑全绿（freeze diff 新增 CJK 27 个 U+3000、occlusion 0、sweep 0、P8 最小字号 11.25pt、印/网文字层逐字节一致）。`.text.md` 按当前源码重导：仅第 521 行标题变化（「LES CHIFFRES DU SPORT　CIFRE」→「LES CHIFFRES DU SPORT」），其余逐字节相同；新尺寸 50,118 字节、SHA `1ce73f149ed445a441eb52cd49df473ef312d98bb7b4fc8f88ca46fb61d8cc9d`（§四已同步更新）。P8 简析逐条核对：与核心完全相同的注记 3 条——#17 `(tu → vas)`、#104 `(mettre → met)`（法语动词变位）、#146 `(21 h 10)`（时间值），均非漏译。**
- P8 注记核查（check_p8notes.py）：Q17「tu → vas」、Q104「mettre → met」两处注记与核心版逐字相同，裁定为法语动词形态教学内容（注记本身即所教法语形式），保留法语，非漏译；pt 课程 8 键（20/36/40/41/43/74/76/95）注记均已译成意大利语（36/74/76 两版均无注记）。
- **fix1（2026-12-01，D1/D2/L1 三处核心级注记错误；定稿撤销后修复）**：依据为协调员 02:47 裁决（核心 expl.py 三处注记本身错，各版忠实转写继承）。前任 fix1 员已于 02:53 改完本版 `expl.py` 三处（备份 `expl.py.before-fix1` 存于 `hidden_files/w50/scratch-fr-it-fix1/`），接续员逐项核对核心正文后确认改法正确、未再改动源码；仅重渲染 + 重导 `.text.md` + 全部门禁 + 更新本 KIT。改动（只改 `expl.py`，其余源码未动）：
  - D1 `box_senat`（P6 引用框 « Le texte part en commission mixte. » 的意语释义）：`Il testo torna all'Assemblea.` → `Il testo va alla commissione mista.`。另两处 `torna all'Assemblea` 不动：P2 `date_7` 议程（混合委员会 11-26 失败后文本 12-07 回国民议会新读，见 §二）与 P6 `g6` 词表 `une nouvelle lecture` 释义，均为真。
  - D2 `n_fill5f`（第 72 题注记，题干 `Pour voir la soirée, on peut ___ au Futuroscope.`，Miss France 在 Arena Futuroscope）：`Andare al cinema` → `Andare al Futuroscope`。
  - L1 `n_gp3`（P7 精讲第 99 题 P8 答案注记；`gp3` 标题本身已写 `quattro infiniti`，四词皆不定式）：`quattro tempi: choisir` → `quattro infiniti: choisir`。注：#99 不在 `PRINT_NOTES` 内，P8 只印 `99. choisir`，故此改只进源码登记表、不进印面；法语题干 `Une semaine en quatre temps` 是核心原文引用，不动。
  - Q58 未动：`bridge_micro4`（`Completa con 29 / Lens / Le Mans / Paris FC / 14e / Katowice.`）与 `n_micro4c`（`Le Mans vince a Marsiglia`）均正确（J11 Marseille 2–3 Le Mans）；新印版 P8 答案 `58. Le Mans (Le Mans vince a Marsiglia)` 在位。
  - head_chiffres（fanout-B 修复）重渲染后复核仍在位：`expl.py:64` 为法语单语 `LES CHIFFRES DU SPORT`、`content34.py:170` 以 20pt 渲染；新 SVG p4 含该标题 1 处、`CIFRE` 0 处；新 PDF 文字层 `CIFRE` 2 处均为他处合法意语栏头（P3 `ZOOM LIONE IN CIFRE`、P6 `POLITIQUE & CHIFFRES　ATTUALITÀ & CIFRE`）。
  - 重渲染（渲染锁 token `fr-it-fix1-2424-20261201T052107Z`，05:26–05:30 UTC 取锁渲染）：`run.py` exit 0，TOTAL 150，零警告；仅 p6/p8 两张 SVG 变化（p6 `11a19dc2…`、p8 `c37ddbce…`），其余 6 张与 §四旧哈希逐字节相同；`render.py` → print 11,026,430 B、SHA `ab40628a…`；`tools/webpdf.py` → web 1,127,716 B、SHA `5f19249e…`；`.text.md` 由 `scratch-fr/export_fr_w50.py`（stub 导出器，`save` 为 no-op，导出前后 p8 SVG SHA 不变）重导，diff 恰为 2 行（行 765 box_senat、行 1081 Q72 注记），新尺寸 50,129 B、SHA `cfb780c2…`。
  - 门禁（`scratch-fr-it-fix1/gates_frit_fix1.py`，10/10 PASS，见 `gates-frit-fix1.json`/`gates.log`）：occlusion 0 flags；p8 extract 121/150；compare CLEAN keydiff=[150]；freeze 8/8；print/web 文字层 8/8 页 posdiff=0 msdiff=0；pdftotext 各 50,413 B 逐字节一致；P8 字号 print/web 最小 11.25pt（≥9.75pt）；P8 芯片与核心一致（A2 16/B1 15/B2 7）；§1.1 SVG 审计 clean（VOL.7 10 处与核心等数）。栏头出框扫查（`scratch-fr-it-kitfix/sweep_text_overflow_fr_it.py`）0 flags。
  - `freeze.py diff` 对核心版：新增 CJK 28 个（分版 4/6/4/4/5/2/2/1，全部 U+3000；新增 Latin 483，对 fix1b 新版核心实测；原记 485 系对照 02:44 interim 核心）。较 kitfix 时（27/483）的变化来自对照侧：核心 SVG 仍为 02:44 interim 渲染（Q58 错误 Lille 版，fix1b 待重渲染），其中 p4（Q58 题干 + 辩论框）与 p8（`n_micro4c`）两处与 kitfix 时不同；本版侧仅 p6/p8 两处改动（见上），p8 的 U+3000 +1 为 Q72 注记变长引起的答案键区重排分隔符，非内容增减。
  - `audit_freeze_diff.py`（v2）重跑：326 条冻结字面中 2 条计数变化——`Marseille a perdu contre ___ , le promu.` 与 `Le Mans peut-il rester en Ligue 1 après sa victoire à Marseille ? …`，核心 SVG 0 次、本版 1 次；系核心 SVG 仍为 02:44 错误 Lille 版、核心源码已 revert 回马赛版所致，本版逐字正确、无缺失；新增数字 token 0 个。核心 fix1b 重渲染后此两项即恢复一致；非本版问题，不另修。
  - 工作日志与门禁证据：`hidden_files/w50/scratch-fr-it-fix1/`（`WORK-LOG.md`、`run.log`、`render.log`、`webpdf.log`、`export.log`、`gates.log`、`gates-frit-fix1.json`、`sweep.log`、`freeze-diff.log`、`freeze-diff.json`、`audit-freeze-diff.log`、`acquire-lock.log`）；修复日志 `FIX1-LOG.md` 在本版目录。
- **Q58 同步（2026-12-02，第 5 轮渲染，sync）**：依据协调员 14:22 裁决（核心 fix2 Q58 canonical 为 Lille；§五 fix1 记录中「Q58 未动」为旧裁决下写法，已被本次裁决取代）。本版源码三处改动（协调员复核在位，本轮渲染前复核仍在位）：`content34.py:161` 辩论框 `sa victoire contre Lille`；`:193` 题干 `Lille a perdu contre ___ , le promu.`；`expl.py:284` `n_micro4c: 'Le Mans vince contro il Lille'`。旧 Marseille 写法构建源码 0 残留；D1/D2/L1 在位。
  - 渲染（锁 token `fr-it-sync-2026-12-02T04:11:02Z`，取锁 04:11:02–04:29:53 UTC，第 5 轮；前 4 轮均 20 分钟超时未取到锁）：`run.py` exit 0，TOTAL 150，零警告；仅 p4/p8 两张 SVG 变化（p4 `dd54c00c…`、p8 `2b8b5eba…`），其余 6 张与 §四旧哈希逐字节相同；`render.py` → print 11,026,424 B、SHA `385a4edd…`；`tools/webpdf.py` → web 1,127,718 B、SHA `15a95843…`；`.text.md` 由 `scratch-fr/export_fr_w50.py` 重导，diff 恰为 3 行（Q58 三处），新尺寸 50,129 B、SHA `6e1a284d…`。
  - 门禁（`scratch-fr-it-sync/gates_frit_sync.py`，10/10 PASS，见 `gates-frit-sync.json`/`gates-sync.log`）：occlusion 0 flags；p8 extract 121/150；compare CLEAN keydiff=[150]；freeze 8/8；print/web 文字层 8/8 页 posdiff=0 msdiff=0；pdftotext 各 50,413 B 逐字节一致；P8 字号 print/web 最小 11.25pt（≥9.75pt）；P8 芯片与核心一致（A2 16/B1 15/B2 7）；§1.1 SVG 审计 clean（VOL.7 10 处与核心等数）。`boxtitle_check.py` 37 titles / 282 body lines / 0 DEFECT；`spill_sweep.py` 33 boxes / 111 candidates / 0 SPILL；栏头出框扫查（`scratch-fr-it-kitfix/sweep_text_overflow_fr_it.py`）0 flags。
  - `freeze.py diff` 对核心 fix2：新增 CJK 28 个（分版 4/6/4/4/5/2/2/1，全部 U+3000；新增 Latin 483）；`audit_freeze_diff.py`（v2）重跑：326 条冻结字面 0 条计数变化，新增数字 token 0 个——fix1 时 2 条 Q58 变化系对照核心仍为 02:44 interim 渲染，已随核心 fix2 解决。
  - 锁协议修正：`take-lock.sh` 原 mkdir 抢锁法对常驻 `render.lock.d` 目录永不能取到锁（前 4 轮 20 分钟超时根因：该目录自 2026-11-30 常驻，mkdir 恒失败，而各家持锁实为直接写 owner.txt）。本轮改为派单协议的 noclobber 原子建 owner.txt（token `fr-it-sync-YYYY-MM-DDTHH:MM:SSZ`），stale 检查改 stat owner.txt、只删 owner.txt、永不 rmdir 共享目录；mtime 不可解析时 fail-closed。本轮取锁 1131 秒（第 224 次尝试）成功；锁 04:33:03 UTC 释放（验 owner 为己方 token 后删）。
  - 同步完 ≠ 定稿（round3 另派）。工作日志与门禁证据：`hidden_files/w50/scratch-fr-it-sync/`（`SYNC-LOG.md`、`build-sync.log`、`gates-sync.log`、`gates-frit-sync.json`、`boxtitle-sync.log`、`spill-sync.log`、`sweep-sync.log`、`freeze-diff-sync.log`、`freeze-diff-sync.json`、`audit-freeze-diff-sync.log`、`take-lock.log`、`lock-token.txt`）。
- **Q117 同步（2026-12-02，核心 fix3 星期修正）**：依据核心 `core-fr` fix3（`FIX3-LOG.md`；11-26 实为星期四）。本版源码仅 1 行改动：`content8.py:101` Q117 干扰项 C `mercredi 26` → `jeudi 26`（答案键仍为 B；Q119 A「mercredi 18」与 C「jeudi 26」均已正确，未动；改后 `content8.py` 与核心版逐字节相同；源码及全版目录内 "mercredi 26" 残留 0 处）。
  - 渲染（锁 token `fr-it-sync-2026-12-02T10:22:55Z`，第 106 次尝试取到，5 秒轮询约 8.8 分钟；取锁 10:22:55–10:31:43 UTC）：`run.py` exit 0，TOTAL 150，零 `FLOW OVERFLOW` / `HEAD TOO WIDE`（唯一警告 `P7 LITTRE NOSPACE` 为 Q58 态旧有）；仅 p8 一张 SVG 变化（p8 `fc581f5d…`），其余 7 张逐字节未变；`render.py` → print 11,026,424 B、SHA `ee6bfc90…`；`tools/webpdf.py` → web 1,127,715 B、SHA `237d26b6…`；`.text.md` 重导 diff 恰为 1 行（L989 Q117），新尺寸 50,126 B、SHA `09856c40…`。
  - 门禁（`scratch-fr-it-sync-q117/gates_frit_q117.py`，10/10 PASS，见 `gates-frit-q117.json`/`gates-q117.log`）：occlusion 0 flags；p8 extract 121/150；compare CLEAN keydiff=[150]；freeze 8/8；print/web 文字层 8/8 页 posdiff=0 msdiff=0；pdftotext 各 50,410 B 逐字节一致；P8 字号 print/web 最小 11.25pt（≥9.75pt）；P8 芯片与核心一致（A2 16/B1 15/B2 7）；§1.1 SVG 审计 clean（VOL.7 10 处与核心等数）。`boxtitle_check.py` 37 titles / 282 body lines / 0 DEFECT；`spill_sweep.py` 33 boxes / 111 candidates / 0 SPILL；栏头出框扫查（`scratch-fr-it-kitfix/sweep_text_overflow_fr_it.py`）0 flags。`freeze.py diff` 对核心版新增 CJK 28 个（全部 U+3000）、新增 Latin 483，与 Q58 态同值；对同步前快照 diff：p1–p7 +0/−0，p8 仅 +1/−1（恰为一处换词）。
  - 五层核验（`verify_q117.py`，ALL PASS）：`jeudi 26` 各层 4 处，`mercredi 26` 各层 0 处，`mercredi 18` 各层 1 处，答案 `117. B (Finale domenica 29)` / `119. C (La CMP fallisce giovedì 26)` 在位；P8 卡面目检 Q117 整题完整、无溢出（裁图见工作目录）。
  - 同步完 ≠ 定稿（round3 另派）。工作日志与门禁证据：`hidden_files/w50/scratch-fr-it-sync-q117/`；同步日志 `SYNC-LOG.md` 在本版目录。

## 六、沿用说明（非缺陷，记入此处）

- P8 答案注记为简写版（定长槽位所限；核心版法语注记原为短语，fan-out 注记取要点词/日期/数字，答案键本身与核心版逐字相同）。
- P8 印出注记 121/150：`PRINT_NOTES` 设计（29 题无括号注记但答案全部印出），与核心版一致，非缺陷。
- 冻结事实（核心版定稿，fan-out 不得改回去）：混合委员会 11 月 26 日失败、法甲第 12 轮赛果均按已兑现写；Téléthon 总额、第 13/14 轮赛果、法国小姐 2027 结果、参议院 12 月 9 日投票后续、灯光节总结、女手欧锦赛决赛、星学院 12 月 5/11 日黄金档均按 prévu/指向 VOL.8，未补填结果。
- TO-FILL：法语核心版 SVG 内无字面 `TO-FILL` 字符串（grep 0 处；该数字为西班牙语核心版口径）；填数槽位体现为 16 处 VOL.8 指向（本版同样 16 处，`grep -c VOL.8` 核对），填数轮 12-04–07 统一更新，见核心版 KIT §九 10 项清单。
- 本版为恢复协调员 attempt 4（2026-11-30 23:00 UTC 接手）续做：fr-fr 误建同语配对目录已整目录删除（仅构建代码 + 8 张 SVG，无 PDF/KIT/ABSTRACT/定稿产物）；fr-it 版由本轮新建（`translate_it.py`）；en/de/es 复用 attempt 3 已渲染的 SVG（freeze baseline 8/8 复核通过），未盲目重做。
