# WEEKLY-KIT — Le Lucerna · 法语周报 VOL.7 · 西班牙语（es）讲解版

- 目标语：法语（fr）；读者母语：西班牙语（es）；期号 VOL.7，总第 7 期。
- 刊期：2026 年 12 月 7 日（周一）至 12 月 13 日（周日）；slug 周 `2026-w50`；frontmatter 周 `2026-W50`；weekStart `2026-12-07`，weekEnd `2026-12-13`。冻稿：2026 年 11 月 30 日（周日）。
- 刊名：`Le Lucerna`。版式：8 版，1950×2700，4 栏，页脚配对标识每版可见，P1 配对徽章可见。
- 练习：150 道（P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42），分级 A2 52 · B1 75 · B2 23。P8 答案全部由登记表生成；印出注记 121/150（`tools/p8.py extract` 实测，parse: joined）。P8 E 节为法语→法语改写（与核心版一致，`stem_e1`–`stem_e5` 冻结）。
- 词汇表：6 组 gloss + 词表（节日、足球、电视）；金句 8 句，全部逐字出自本期 P1–P6 正文（核心版校验 8/8）；范文《Mon samedi 12 décembre》97 词，在 80–100 词要求内。以上均与核心版相同；仅讲解层为西班牙语（es）。
- 讲解层：`expl.py` 共 310 键，全部本期原生西班牙语写就（非经中文转译），其中 5 条 `stem_e1`–`stem_e5` 为冻结法语改写句原文照用；`note_wrap` 为 `half`，译注前缀 `gloss_prefix` 为 `Nota — `。家具字符串取自 `tools/tables.py furniture es --target fr --week 2026-W50`；徽章 `TEXTOS EN FRANCÉS　EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA LOS LECTORES HISPANOHABLANTES`。

## 一、内容

各版内容与核心版相同（P1 橄榄球国家锦标赛决赛法国 40-34 胜南非首夺冠军 + 预算第二主题 + 法甲第 12 轮闪讯 + 法国小姐预告 + 议程表；P2 最低工资 + 圣诞火车 + 圣诞孤独研究 + Téléthon 预告 + 斯特拉斯堡圣诞市场 + 日期说法；P3 里昂灯光节 + 法国小姐 2027 预告 + 周三电影；P4 橄榄球决赛复述 + 法甲第 12 轮全结果 + 第 14 轮预告 + 女手欧锦赛；P5 星学院第 14 季 + 参议院 3% 税 + 法国小姐青年角度；P6 预算深读 + 民调 + 日程图；P7 精讲/金句/诊所/读者园地/VOL.8 预告；P8 综合评估）。事实来源与图片（6 张公共领域图排入版面：P1 1920 年法国队合影、P2 勃鲁盖尔《雪中猎人》、P3 梅里爱《月球旅行记》、P5 夏雷雅典娜喜剧院海报、P7 利特雷版画、P8 阿特热巴黎街景）见核心版 KIT §三、§四，本版不再重复。

## 二、兑现 W49 承诺

与核心版 KIT §二相同：混合委员会结果已兑现（11 月 26 日周四失败，文本 12 月 7 日周一起回国民议会新读）；法甲第 12 轮赛果已兑现（9 场 33 球，积分榜 PSG 29、Paris FC 23、Marseille 21、Brest 21）；法国小姐 2027 已兑现为预告（12 月 12 日周六 Futuroscope，结果属 VOL.8）；真实来信未收到，沿用 W47/W48/W49 做法（截至付印未收到 VOL.7 投稿，VOL.8 将点评真实投稿；投稿只认用户直接发来的，不查邮箱）；Téléthon 总额与第 13 轮赛果归属 VOL.8（见 §六）。

## 三、构建与复现

构建目录：`production/2026-w50/2026-w50-fr-es/`（由核心版 `core-fr` 复制 `*.py` + `assets/`，仅替换 `expl.py`；`content12.py`、`content34.py`、`content56.py`、`content7.py`、`content8.py`、`bslib4.py`、`run.py` 与核心版字节相同，标题字号补丁除外，见下）。构建与门禁解释器均为 `~/workspace/weekly-git/tools/venv/bin/python`（Pillow 13.0.0）。与核心版的差异：`svglib.py` 仅 `_D5_READER = "latin"`（核心为 `"cjk"`）一行不同；`render.py` 仅 BASE 路径与印刷 PDF 名两处不同。标题字号补丁（`HEAD TOO WIDE` 实测后按最大适配字号修）：
content12.py：head_budget3 23→22pt；content34.py：chiffres 23→21pt。
构建器：`hidden_files/w50/scratch-fr-fanout-A/translate_expl.py`（en/de/es）/`translate_it.py`（it，原生意大利语写就，非经英文转译；`translate_expl.py` 的 `write_edition` 复用，310 键全覆盖断言 + 5 条冻结键逐字节核对）。

复现：

```bash
cd ~/workspace/weekly-git/production/2026-w50/2026-w50-fr-es
~/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/*.svg
~/workspace/weekly-git/tools/venv/bin/python render.py      # -> cards/*.png + La-Lucerna-VOL7-fr-es.pdf
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL7-fr-es-web.pdf
```

`.text.md` 由源稿导出器从 `content*.py` 源稿导出（非 PDF 反抽），见工作记录 `hidden_files/w50/scratch-fr/export_fr_w50.py`（复用 W49 核心版导出器 stub，含 P7 利特雷图注 stub-insert 修复）。

## 四、门禁输出（实测，全绿）

- `run.py` exit 0，零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`；TOTAL 150（按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23）。
- `tools/occlusion_audit.py`：**0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）。
- `tools/p8.py extract --total 150`：印出注记集 **121/150**（parse: joined）。`p8.py compare`（对核心版 P8）：**noted=121 status=CLEAN keydiff=[150] missing=[] extra_count=0**。
- 冻结：`tools/freeze.py baseline`（`--build` 本版目录）：**8/8** SVG 字节一致（p1 `cf376f060c81e9313c1bb1fd582779f355a815800e951d8f71344d9101e264fb`、p2 `b0948fa31a8f97b47687b248dcf6a5759a61ca0db766ccb70585404571f15f3d`、p3 `d88b04f215eaf62bb1d80fe736830160d2eb3a2e97d950376f1bcc4e395289e5`、p4 `5eae78a3af1c01a04a8a5ea2ba211d29d9d92f257065dd1f988aeb90c37b6262`、p5 `4b6131b048a19349b019a968b08bea7e773e73c1116e973e4240442010d54396`、p6 `dadee18bfa31281798dab6744b742d15f9c75a81a28c4387440d832172f8cf66`、p7 `c239107c0a8b1f7d36e5f910c54c4d3ad54ec7e8ce700081d03a70536ab38c59`、p8 `612cee1b768601bcc195a38b4a544f163595330bfee370d557eb9e9957989b9f`）；`freeze.py diff` 对核心版：新增 CJK 字符 {'\u3000': 26}（拉丁版仅 U+3000 分隔符，即讲解层分隔）；fix4 同步后仅 P2/P6 变哈希，其余 6 页与 Q117 态逐字节相同（见 SYNC-LOG.md）；`audit_freeze_diff.py`（v2，冻结字面逐条核对 + 数字 token 核对）：**PASS**（326 条冻结字面零缺失，新增数字 token 0 个）；removed 清单人工逐条审过，全部为讲解层/家具（P4 « Allez ! » 等法语感叹句在版内 1:1 保留、P8 法语答案干在版内保留，仅括号内注记译成读者语，见工作记录 `progress-attempt4.md`）。
- 印刷版 PDF：8 页，**11028168 字节**，SHA-256 `98dfda19d8c594169d497379b474167456af05c0805d17ba440085d35d3edfd8`。
- 网页版 PDF（`tools/webpdf.py`）：8 页，**1129462 字节**（< 7 MB），SHA-256 `ed542078aa082b89e53d72506fa0c06419b8fbe9759115d16064e7978c879db7`；`pdftotext` 印刷版/网页版文字层逐字节一致（各 50676 字节，文字层完整）。
- `.text.md`：`2026-w50-fr-es.text.md`，**50396 字节**，SHA-256 `ec6a1d3ec22be1d757457976f95e58b2d4b6cddc0463a14feaee88211a38b020`（547 条目、150 题、Answers 附录 150/150 逐号核对齐全）。
- `ABSTRACT.txt`：一行西班牙语，无 ASCII 双引号：Francia gana su primer título mundial de rugby 40–34 contra Sudáfrica, Lyon se ilumina para la Fête des Lumières, el presupuesto vuelve a la Asamblea y se presenta Miss Francia 2027: un semanario francés para hispanohablantes que aprenden francés leyendo — 150 ejercicios, A2–B2, 7–13 de diciembre de 2026.
- P8 最小字号：**{'print': 11.25, 'web': 11.25}**（PyMuPDF 实测，≥ 9.75pt 下限；SOP §1.1 目标 11.25pt）。
- 栏头出框扫查：**0 flags**（`sweep_text_overflow.py`：right>1890 或 y>2690）。
- 奶油盒标题扫描：BOXTITLE 39 titles, 282 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal。
- 奶油盒溢出扫查：`tools/spill_sweep.py`：33 boxes, 112 candidates, **0 SPILL**（112 OBSERVE）。
- 8 版卡面目视（印刷版 PDF 渲染卡）：**零问题**（2026-12-01 同步员逐版看 cards/*.png 8 张：8/8 齐全，刊头/图片/答案区在位，无溢出、无空白页、无压页脚；卡面已见 P4 辩论框「sa victoire contre Lille」+ Q58 题干「Lille a perdu contre ___ , le promu.」、P6「El texto va a la comisión mixta.」+ gloss「el texto vuelve a la Asamblea」、P7「cuatro infinitivos」、P8 答案 58「58. Le Mans (Le Mans gana contra Lille)」+ Q72「Ir al Futuroscope」，零问题。2026-12-02 Q117 同步后 P8 复检：Q117 题干「C. jeudi 26」完整、Q119「B. mercredi 18　C. jeudi 26」未动、答案区「117. B (Final domingo 29)」在位，零问题（见 SYNC-LOG.md §5）。）。fix4 同步后 2026-12-02 接续员重看印刷版 PDF 渲染的 8 张整页卡（`hidden_files/w50/scratch-fr-sync-C/qc-pages/` 拼板，P1–P8）：P2 F8「340 euros, selon le baromètre Cofidis / CSA de novembre 2026」与 P6 F7「annulée par le Sénat, défendue par les députés」均已印出（另有改动区全分辨率裁图），8/8 齐全、无溢出、无空白页、无压页脚，零问题。

## 五、修正记录

- **fix4 同步（2026-12-02，核心版 fix4 定稿 round5 零问题后）**：三项——Q117（`content8.py:101` `C. mercredi 26` → `C. jeudi 26`，本轮前已同步在位，本次复核未动）、F7（`content56.py:103` P6 养老金暂停句主语写反：`rétablie par le Sénat, refusée par les députés` → `annulée par le Sénat, défendue par les députés`）、F8（`content12.py:171` P2 礼物均价：`environ 471,60 euros` → `340 euros, selon le baromètre Cofidis / CSA de novembre 2026`）；`content56.py` / `content12.py` 改后与核心版逐字节相同。`expl.py` 未动（无注记引用旧句）。同步后核验：源码 + SVG + print/web PDF 文字层 + `.text.md` 五层——旧写法四串五层全 0；`jeudi 26` 五层各 4 处；F7/F8 新句在源码/SVG/`.text.md` 各 1 处，print/web 文字层因多栏排版精确整句计数为 0 但词句均在层内（`pdftotext` 直验 + 改动区全分辨率裁图在位）；`.text.md` 与 Q117 同步版 diff 恰为 F7/F8 两行；仅 P2/P6 两张 SVG 变哈希，其余 6 页逐字节相同；门禁全绿（freeze 8/8、p8 compare CLEAN、occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL、print/web 文字层逐字节一致、P8 最小字号 11.25pt、8 卡目检零问题）。详见 SYNC-LOG.md。修完不等于定稿，须另派 round2/round3 全量校对。
- FIX1（2026-12-01，见 `FIX1-LOG.md`）：`expl.py` 仅 3 行改动——`:134` box_senat「El texto va a la comisión mixta.」、`:298` n_fill5f「Ir al Futuroscope」、`:317` n_gp3「cuatro infinitivos: choisir」；Q58 三处 Marseille 原样、g6/date_7「vuelve a la Asamblea」正确语境均未动。全量重渲染 + 全部门禁复核全绿（freeze 8/8、p8 CLEAN、occlusion 0、print/web 文字层逐字节一致、P8 11.25pt、8 卡目检零问题）；印刷 PDF SHA-256 `4380af62…b76f`、网页 PDF `1dc2d0d0…c00b`、`.text.md` `137c0da8…5023a`。修完不等于定稿，须另派 round2 全量校对。
- SYNC（2026-12-01，见工作记录 `hidden_files/w50/scratch-fr-es-sync/SYNC-LOG.md`）：按核心版 round4（fix2，Q58 最终裁定 14:22）同步重建——源码仅 3 行改动（`content34.py:161` 辩论框 `sa victoire à Marseille` → `sa victoire contre Lille`、`content34.py:193` Q58 题干 `Marseille a perdu contre ___` → `Lille a perdu contre ___`、`expl.py:284` n_micro4c `Le Mans gana en Marsella` → `Le Mans gana contra Lille`）；答案键仍为 Le Mans；D1/D2/L1（`:134`/`:298`/`:317`）与 agenda_note「Jornada 13」均在位；字号补丁（head_budget3 22pt、head_chiffres 21pt）与 `_D5_READER = "latin"` 保留。全量重渲染 + 全部门禁复核全绿（freeze 8/8、freeze diff 新增 CJK 仅 U+3000 26 个、p8 CLEAN keydiff=[150]、occlusion 0、spill 0、print/web 文字层逐字节一致各 50636 字节、P8 11.25pt、8 卡目检零问题）；印刷 PDF SHA-256 `0f1202a8…81b8d`、网页 PDF `2bd1d96d…ceb0`、`.text.md` `9e1b445a…9361`（相对同步前 −3 字节，diff 恰为 3 行：L513/L557/L1077）。同步完不等于定稿，须另派重校。
- SYNC-Q117（2026-12-02，见 `SYNC-LOG.md`）：按核心版 fix3 同步——源码仅 1 行改动（`content8.py:101` Q117 C「mercredi 26」→「jeudi 26」）；答案键仍为 B；Q119「mercredi 18」未动；D1/D2/L1 与 agenda_note「Jornada 13」均在位；字号补丁与 `_D5_READER = "latin"` 保留。全量重渲染 + 全部门禁复核全绿（freeze 8/8、p8 CLEAN keydiff=[150]、occlusion 0、spill 0、栏头扫查 0、print/web 文字层逐字节一致各 50633 字节、P8 11.25pt、P8 卡面目检零问题）；印刷 PDF SHA-256 `700c9e80…3251`、网页 PDF `f0031897…3b0e`、`.text.md` `28899ccf…53ba`（相对同步前 −3 字节，diff 恰为 1 行 L989）。同步完不等于定稿，须另派 round2 全量校对。
- fr-fr 误建同语配对目录已整目录删除（attempt 4 接手时仅构建代码 + 8 张 SVG，无 PDF/KIT/ABSTRACT/定稿产物）；fr-it 版由本轮新建。
- 标题字号补丁 2 处（HEAD TOO WIDE 实测后按最大适配字号修，见 §三）。
- P8 注记核查（check_p8notes.py）：Q17「tu → vas」、Q104「mettre → met」两处注记与核心版逐字相同，裁定为法语动词形态教学内容（注记本身即所教法语形式），保留法语，非漏译；pt 课程 8 键（20/36/40/41/43/74/76/95）注记均已译成西班牙语（36/74/76 两版均无注记）。

## 六、沿用说明（非缺陷，记入此处）

- P8 答案注记为简写版（定长槽位所限；核心版法语注记原为短语，fan-out 注记取要点词/日期/数字，答案键本身与核心版逐字相同）。
- P8 印出注记 121/150：`PRINT_NOTES` 设计（29 题无括号注记但答案全部印出），与核心版一致，非缺陷。
- 冻结事实（核心版定稿，fan-out 不得改回去）：混合委员会 11 月 26 日失败、法甲第 12 轮赛果均按已兑现写；Téléthon 总额、第 13/14 轮赛果、法国小姐 2027 结果、参议院 12 月 9 日投票后续、灯光节总结、女手欧锦赛决赛、星学院 12 月 5/11 日黄金档均按 prévu/指向 VOL.8，未补填结果。
- TO-FILL：法语核心版 SVG 内无字面 `TO-FILL` 字符串（grep 0 处；该数字为西班牙语核心版口径）；填数槽位体现为 16 处 VOL.8 指向（本版同样 16 处，`grep -c VOL.8` 核对），填数轮 12-04–07 统一更新，见核心版 KIT §九 10 项清单。
- 本版为恢复协调员 attempt 4（2026-11-30 23:00 UTC 接手）续做：fr-fr 误建同语配对目录已整目录删除（仅构建代码 + 8 张 SVG，无 PDF/KIT/ABSTRACT/定稿产物）；fr-it 版由本轮新建（`translate_it.py`）；en/de/es 复用 attempt 3 已渲染的 SVG（freeze baseline 8/8 复核通过），未盲目重做。
