# WEEKLY-KIT — Le Lucerna · 法语周报 VOL.7 · 德语（de）讲解版

- 目标语：法语（fr）；读者母语：德语（de）；期号 VOL.7，总第 7 期。
- 刊期：2026 年 12 月 7 日（周一）至 12 月 13 日（周日）；slug 周 `2026-w50`；frontmatter 周 `2026-W50`；weekStart `2026-12-07`，weekEnd `2026-12-13`。冻稿：2026 年 11 月 30 日（周日）。
- 刊名：`Le Lucerna`。版式：8 版，1950×2700，4 栏，页脚配对标识每版可见，P1 配对徽章可见。
- 练习：150 道（P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42），分级 A2 52 · B1 75 · B2 23。P8 答案全部由登记表生成；印出注记 121/150（`tools/p8.py extract` 实测，parse: joined）。P8 E 节为法语→法语改写（与核心版一致，`stem_e1`–`stem_e5` 冻结）。
- 词汇表：6 组 gloss + 词表（节日、足球、电视）；金句 8 句，全部逐字出自本期 P1–P6 正文（核心版校验 8/8）；范文《Mon samedi 12 décembre》96 词，在 80–100 词要求内。以上均与核心版相同；仅讲解层为德语（de）。
- 讲解层：`expl.py` 共 310 键，全部本期原生德语写就（非经中文转译），其中 5 条 `stem_e1`–`stem_e5` 为冻结法语改写句原文照用；`note_wrap` 为 `half`，译注前缀 `gloss_prefix` 为 `HINWEIS　`。家具字符串取自 `tools/tables.py furniture de --target fr --week 2026-W50`；徽章 `FRANZÖSISCHER TEXT　DEUTSCHE ERKLÄRUNGEN — DIE AUSGABE FÜR DEUTSCHSPRACHIGE LESER`。

## 一、内容

各版内容与核心版相同（P1 橄榄球国家锦标赛决赛法国 40-34 胜南非首夺冠军 + 预算第二主题 + 法甲第 12 轮闪讯 + 法国小姐预告 + 议程表；P2 最低工资 + 圣诞火车 + 圣诞孤独研究 + Téléthon 预告 + 斯特拉斯堡圣诞市场 + 日期说法；P3 里昂灯光节 + 法国小姐 2027 预告 + 周三电影；P4 橄榄球决赛复述 + 法甲第 12 轮全结果 + 第 14 轮预告 + 女手欧锦赛；P5 星学院第 14 季 + 参议院 3% 税 + 法国小姐青年角度；P6 预算深读 + 民调 + 日程图；P7 精讲/金句/诊所/读者园地/VOL.8 预告；P8 综合评估）。事实来源与图片（6 张公共领域图排入版面：P1 1920 年法国队合影、P2 勃鲁盖尔《雪中猎人》、P3 梅里爱《月球旅行记》、P5 夏雷雅典娜喜剧院海报、P7 利特雷版画、P8 阿特热巴黎街景）见核心版 KIT §三、§四，本版不再重复。

## 二、兑现 W49 承诺

与核心版 KIT §二相同：混合委员会结果已兑现（11 月 26 日周四失败，文本 12 月 7 日周一起回国民议会新读）；法甲第 12 轮赛果已兑现（9 场 33 球，积分榜 PSG 29、Paris FC 23、Marseille 21、Brest 21）；法国小姐 2027 已兑现为预告（12 月 12 日周六 Futuroscope，结果属 VOL.8）；真实来信未收到，沿用 W47/W48/W49 做法（截至付印未收到 VOL.7 投稿，VOL.8 将点评真实投稿；投稿只认用户直接发来的，不查邮箱）；Téléthon 总额与第 13 轮赛果归属 VOL.8（见 §六）。

## 三、构建与复现

构建目录：`production/2026-w50/2026-w50-fr-de/`（由核心版 `core-fr` 复制 `*.py` + `assets/`，仅替换 `expl.py`；`content12.py`、`content34.py`、`content56.py`、`content7.py`、`content8.py`、`bslib4.py`、`run.py` 与核心版字节相同，标题字号补丁除外，见下）。构建与门禁解释器均为 `~/workspace/weekly-git/tools/venv/bin/python`（Pillow 13.0.0）。与核心版的差异：`svglib.py` 仅 `_D5_READER = "latin"`（核心为 `"cjk"`）一行不同；`render.py` 仅 BASE 路径与印刷 PDF 名两处不同。标题字号补丁（`HEAD TOO WIDE` 实测后按最大适配字号修）：
content34.py：mots_fetes 23→19pt、chiffres 23→20pt；content56.py：head_asuivre 23→22pt、head_mots_photo 23→22pt。
构建器：`hidden_files/w50/scratch-fr-fanout-A/translate_expl.py`（en/de/es）/`translate_it.py`（it，原生意大利语写就，非经英文转译；`translate_expl.py` 的 `write_edition` 复用，310 键全覆盖断言 + 5 条冻结键逐字节核对）。

复现：

```bash
cd ~/workspace/weekly-git/production/2026-w50/2026-w50-fr-de
~/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/*.svg
~/workspace/weekly-git/tools/venv/bin/python render.py      # -> cards/*.png + La-Lucerna-VOL7-fr-de.pdf
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL7-fr-de-web.pdf
```

`.text.md` 由源稿导出器从 `content*.py` 源稿导出（非 PDF 反抽），见工作记录 `hidden_files/w50/scratch-fr/export_fr_w50.py`（复用 W49 核心版导出器 stub，含 P7 利特雷图注 stub-insert 修复）。

## 四、门禁输出（实测，全绿）

- `run.py` exit 0，零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`；TOTAL 150（按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23）。
- `tools/occlusion_audit.py`：**0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）。
- `tools/p8.py extract --total 150`：印出注记集 **121/150**（parse: joined）。`p8.py compare`（对核心版 P8）：**noted=121 status=CLEAN keydiff=[150] missing=[] extra_count=0**。
- 冻结：`tools/freeze.py baseline`（`--build` 核心目录）：**8/8** SVG 字节一致（p1 `503b8f323bd3e2c7`、p2 `8d4e3c9004cd9e7c`、p3 `0f84d3122a0f1a5b`、p4 `065b9291b16bbb39`、p5 `2e5cee16c991099e`、p6 `eed7864d6c68a447`、p7 `b9cf4450dca3ec54`、p8 `50982db44dbe910f`；核心自 fix1 后经 fix1b/fix2 重渲染，哈希随之更新，本轮 8/8 自洽）；`freeze.py diff` 对核心版：新增 CJK 字符 {'\u3000': 32}（拉丁版仅 U+3000 分隔符，即讲解层分隔）；freeze-diff 与 fix1 对比：差异只限 P5 对话指示行（截断行→完整行）与 P8 Q58（Marseille→Lille）两处，数字 token 集合与 fix1 完全一致（v2 同口径复核：冻结字面变更仅上述两处、新增数字 token 0 个）；removed 清单人工逐条审过，全部为讲解层/家具（P4 « Allez ! » 等法语感叹句在版内 1:1 保留、P8 法语答案干在版内保留，仅括号内注记译成读者语，见工作记录 `progress-attempt4.md`）。fix1 与 proof1 的 freeze-diff 对比：差异只限四处修复及其换行重排，无其他内容改动。**同步（2026-12-01，核心 round4 fix2，见 §五）**：freeze-diff 与 fix1 同口径（新增 CJK 仍为 32 个 U+3000；新增拉丁字符串 487 条为德语讲解层）；p8 `compare` 仍为 **CLEAN**（noted=121，missing=[]、extra_count=0、keydiff=[150]，Q150 开放题预期内）。**同步（2026-12-02，核心 fix3 Q117，见 §五）**：freeze baseline（本版构建）8/8，p8 `a160b18e76bc6c7c`、p1–p7 与 fix1b 相同；freeze-diff 同步前/后仅 p8 +1/−1（`C. jeudi 26` / `C. mercredi 26`）；freeze-diff 对核心仍为新增 CJK 32 个 U+3000、新增拉丁 487 条；p8 `compare` 仍为 **CLEAN**。**同步（2026-12-02，核心 fix4 F7/F8，见 §五）**：freeze baseline（本版构建）8/8；仅 p2/p6 变哈希（p2 `2173d86a…` → `198e80e1…`、p6 `e0fda7b7…` → `cce62ce1…`），其余 6 页与 Q117 态逐字节相同；freeze-diff 对核心仍为新增 CJK 32 个 U+3000；p8 `compare` 仍为 **CLEAN**。**同步（2026-12-05，核心 fix5 T1/T2，见 §五）**：freeze baseline（本版构建）8/8；仅 p8 变哈希（`a160b18e…` → `7600839c…`），其余 7 页与 fix4 态逐字节相同；freeze-diff 对核心仍为新增 CJK 32 个 U+3000、新增拉丁 487 条；p8 `compare` 仍为 **CLEAN**。
- 印刷版 PDF：8 页，**11031731 字节**，SHA-256 `ae06ccac4f31b7a950cb4edd6fbcd49e9ae960357d56bb78bf19ac8ac6ae0faa`（fix5 重渲染；fix4 态为 11031780 字节 `cc8baee5…`）。
- 网页版 PDF（`tools/webpdf.py`）：8 页，**1132998 字节**（< 7 MB），SHA-256 `1d39d627c0c65b3dae74d0599b60bfec9f066463fd905a035f3ad62bb3ada283`；`pdftotext -layout` 印刷版/网页版文字层逐字节一致（各 104213 字节，文字层完整；默认提取各 50770 字节亦一致）。
- `.text.md`：`2026-w50-fr-de.text.md`，**50429 字节**，SHA-256 `8ce5e3f05a197e3644c94bee2c6c6224c58dfaec321b9da676b6627067272abd`（547 条目、150 题、Answers 附录 150/150 逐号核对齐全；fix5 重导 diff 恰为 T1/T2 两行 L1007/L1059）。
- `ABSTRACT.txt`：一行德语，无 ASCII 双引号：Frankreich gewinnt den ersten Rugby-WM-Titel 40–34 gegen Südafrika, Lyon leuchtet zur Fête des Lumières, der Haushalt geht zurück in die Nationalversammlung und Miss France 2027 wird vorgestellt: eine französische Wochenzeitung für Deutschsprachige, die Französisch durch Lesen lernen — 150 Übungen, A2–B2, 7.–13. Dezember 2026.
- P8 最小字号：**{'print': 11.25, 'web': 11.25}**（PyMuPDF 实测，≥ 9.75pt 下限；SOP §1.1 目标 11.25pt）。
- 栏头出框扫查：**0 flags**（`sweep_text_overflow.py`：right>1890 或 y>2690）。
- 奶油盒标题扫描：BOXTITLE 37 titles, 294 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal。
- 8 版卡面目视（印刷版 PDF 渲染卡）：**零问题**（2026-11-30 收尾员逐版看印刷卡面（cards/*.png 8 张拼板目视）：8/8 齐全，刊头/图片/答案区在位，无溢出、无空白页、无压页脚，零问题。fix1 后 2026-12-01 接续员重看 8 张新卡：P1「13. Spieltag」、P6 新 box、P7「vier Infinitive」、P8 答案 72「Zum Futuroscope gehen」均已印出，其余版面无变化，零问题。**同步后 2026-12-01 同步员重看 8 张新卡：P4 辩论框「sa victoire contre Lille」与 Q58 题干「Lille a perdu contre ___ , le promu.」均已印出、赛果表未动；P8 答案 58「58. Le Mans (Le Mans gewinnt gegen Lille)」、答案 72「Zum Futuroscope gehen」、答案 99 裸键「99. choisir」均完整；P7「vier Infinitive」仍在；其余版面无变化，零问题。**fix1b 重渲染后 2026-12-02 渲染员重看 8 张新卡：P5 指示行「Ergänze den Dialog (Star Academy).」已完整印出（旧截断行消失）；P1「13. Spieltag: Ergebnisse im VOL.8.」、P6「Der Text geht an den Vermittlungsausschuss.」、P7「vier Infinitive」、P8 答案 58「Le Mans gewinnt gegen Lille」与答案 72「Zum Futuroscope gehen」均在位；P2/P3/P4 无变化，零问题。**）。fix4 同步后 2026-12-02 接续员重看印刷版 PDF 渲染的 8 张整页卡（`hidden_files/w50/scratch-fr-sync-C/qc-pages/` 拼板，P1–P8）：P2 F8「340 euros, selon le baromètre Cofidis / CSA de novembre 2026」与 P6 F7「annulée par le Sénat, défendue par les députés」均已印出（另有改动区全分辨率裁图），8/8 齐全、无溢出、无空白页、无压页脚，零问题。fix5 同步后 2026-12-05 本轮逐版重看 cards/*.png 8 张：P8 C 节「achètent des lumignons au marché de Noël」与 H 节范文「on présentait les candidates de Miss France et les équipes du derby」均已印出，Q125–129 键与答案区 `117. B (Finale Sonntag, den 29.)` / `119. C (Der Ausschuss scheitert Donnerstag, den 26.)` 在位，8/8 齐全、无溢出、无空白页、无压页脚，零问题（见 SYNC-LOG.md §四）。
- 奶油盒溢出扫查：`tools/spill_sweep.py`：**0 SPILL**（33 boxes、113 candidates、113 OBSERVE，均为邻栏标题/图注/下一节标题等非溢出项；fix5 态 113 候选，fix4 态 112）。

## 五、修正记录

- **fix5 同步（2026-12-05，核心版 fix5 定稿 round6 零问题后）**：两项——T1（`content8.py:115` C 阅读短文下午句：`donnent au Téléthon` → `achètent des lumignons au marché de Noël`）、T2（`content8.py:193` H 写作范文晨句：`des bénévoles vendaient des gâteaux pour la recherche. J'ai donné au 36 37.` → `on présentait les candidates de Miss France et les équipes du derby`）；`content8.py` T1/T2 两句与核心版逐字相同。`expl.py` 未动。范文改后 96 词；Q125–129 键不变（125 A / 126 B / 127 A / 128 A / 129 A）。同步后核验：源码 + SVG（`<text>` 节点拼接）+ print/web PDF 文字层（`-raw` 去空白归一化）+ `.text.md` 五层——旧串三处五层全 0；T1/T2 新句五层各 1 处；`.text.md` 与 fix4 态 diff 恰为 2 行（L1007、L1059）；仅 P8 一张 SVG 变哈希，其余 7 页逐字节相同；门禁全绿（freeze 8/8、p8 compare CLEAN keydiff=[150]、occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL、print/web 文字层逐字节一致各 50770 字节、P8 最小字号 11.25pt、8 卡目检零问题）。详见 SYNC-LOG.md。修完不等于定稿，须另派 round4 全量校对。
- **fix4 同步（2026-12-02，核心版 fix4 定稿 round5 零问题后）**：三项——Q117（`content8.py:101` `C. mercredi 26` → `C. jeudi 26`，本轮前已同步在位，本次复核未动）、F7（`content56.py:103` P6 养老金暂停句主语写反：`rétablie par le Sénat, refusée par les députés` → `annulée par le Sénat, défendue par les députés`）、F8（`content12.py:171` P2 礼物均价：`environ 471,60 euros` → `340 euros, selon le baromètre Cofidis / CSA de novembre 2026`）；`content56.py` / `content12.py` 改后与核心版逐字节相同。`expl.py` 未动（无注记引用旧句）。同步后核验：源码 + SVG + print/web PDF 文字层 + `.text.md` 五层——旧写法四串五层全 0；`jeudi 26` 五层各 4 处；F7/F8 新句在源码/SVG/`.text.md` 各 1 处，print/web 文字层因多栏排版精确整句计数为 0 但词句均在层内（`pdftotext` 直验 + 改动区全分辨率裁图在位）；`.text.md` 与 Q117 同步版 diff 恰为 F7/F8 两行；仅 P2/P6 两张 SVG 变哈希，其余 6 页逐字节相同；门禁全绿（freeze 8/8、p8 compare CLEAN、occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL、print/web 文字层逐字节一致、P8 最小字号 11.25pt、8 卡目检零问题）。详见 SYNC-LOG.md。修完不等于定稿，须另派 round2/round3 全量校对。
- **同步（2026-12-02，核心 fix3 Q117，详见 `SYNC-LOG.md`）**：核心 fix3 的 Q117 干扰项 C 由 `mercredi 26` 改为 `jeudi 26`（11 月 26 日实为星期四）。本版同步改动恰好 1 行——`content8.py:101` Q117 C；答案键仍为 B。D1/D2/L1 与 m1=13 核验仍在位。重渲染后新 SHA 见 §四（print `7d56b3b9…`、web `15814afc…`、`.text.md` `89c6661b…`）；`.text.md` diff 恰好 1 行（L989）；`mercredi 26` 版内 0 处，`jeudi 26` 在源码/SVG/印/网 PDF 文字层/`.text.md` 各层在位；门禁全绿（freeze 8/8、p8 CLEAN 121/150、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL、文字层 103,670 B 一致、P8 11.25pt、P8 卡面 Q117 目检在位）。**未定稿**：同步完不等于定稿，round3 定稿结论针对旧产物，按 SOP §8.4 须另派独立校对从头全量重校，一整轮零问题方可定稿。
- **fix1b 重渲染（2026-12-02，round2 F1，详见 `FIX1-LOG.md` §八）**：round2 报告 F1——P5 对话练习指示行被截断（印刷版只印 `Ergänze den Dialog (wir schauen die Star`，结尾 `Academy).` 缺失）。源码 `expl.py:109` `bridge_dialogue5` 已缩短为 `Ergänze den Dialog (Star Academy).`（vs pre-fix1 恰 6 行改动：fix1 四项 + 本项 + Q58 同步）；Q58 canonical 为 Lille（14:22 裁决），本版已同步在位，不得重议。取锁三次才成（前两次各 20 分钟超时；本次 2026-12-02 01:07:36Z 取锁成功）。重渲染后新 SHA 见 §四（print `fddd3605…`、web `0b3b9521…`、`.text.md` `d709cc83…`）；`.text.md` diff 恰好 1 行（仅本指示行——其余五项早已在 round2 产物中）；门禁全绿（freeze 8/8、p8 CLEAN 121/150、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL、文字层 103,670 B 一致、P8 11.25pt、8 卡目检零问题）。**未定稿**：修完不等于定稿，按 SOP §8.4 须另派 round3 全量校对，一整轮零问题方可定稿。
- **同步（2026-12-01，核心 round4 fix2 Q58，详见 `hidden_files/w50/scratch-fr-de-sync/SYNC-LOG.md`）**：核心 fix2 的 Q58 三处（题干、辩论框、P8 注记）由 Marseille 改为 Lille（14:22 最终裁定，取代 02:47 旧裁定；答案键仍为 Le Mans）。本版同步改动恰好 3 行——`content34.py:161` 辩论框 `sa victoire à Marseille` → `sa victoire contre Lille`、`content34.py:193` Q58 题干 `Marseille a perdu contre ___ , le promu.` → `Lille a perdu contre ___ , le promu.`、`expl.py:284` `n_micro4c` `Le Mans gewinnt in Marseille` → `Le Mans gewinnt gegen Lille`。其余与核心的差异仍只有 §三的 4 处标题字号本地补丁（`svglib.py` `_D5_READER = "latin"` 与 `render.py` 路径/文件名亦未动）。fix1 四项（m1=13、D1/D2/L1）核验仍在位。重渲染后新 SHA 见 §四（print `5d9354d3…`、web `974591b6…`、`.text.md` `c00ae30e…`）；`.text.md` diff 恰好 3 行；Q58 三处在源码 + SVG + 印/网 PDF 文字层 + `.text.md` 四层各 1 处、旧措辞 0 处；门禁全绿（freeze 8/8、p8 CLEAN 121/150、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL、文字层 103,674 B 一致、P8 11.25pt、8 卡目检零问题）。**未定稿**：同步完不等于定稿，按 SOP §8.4 须另派 round2 全量校对，一整轮零问题方可定稿。
- **fix1（2026-12-01，proof1 m1 + D1/D2/L1，详见 `FIX1-LOG.md`）**：`expl.py` 四处——m1 `agenda_note` 14→**13**（核心 `13e journée`；fr-en/fr-es 均为 13；派单 brief 写反的“13→14”与 proof1 主结论相反，不采纳；无协调员认定核心 13 为错的记录）；D1 `box_senat` 改为 `Der Text geht an den Vermittlungsausschuss.`；D2 `n_fill5f` 改为 `Zum Futuroscope gehen`；L1 `n_gp3` 改为 `vier Infinitive: choisir`。Q58（Le Mans）与 `g6`/`date_7` 中的同句正确语境未动。重渲染后新 SHA 见 §四（print `4f605b29…`、web `197de559…`、`.text.md` `a0341a3a…`）；`.text.md` diff 恰好 3 行；门禁全绿（freeze 8/8、p8 CLEAN 121/150、occlusion 0、sweep 0、boxtitle 0 DEFECT、文字层 50,742 B 一致、P8 11.25pt、8 卡目检零问题）。**未定稿**：按 SOP §8.4 须另派 round2 全量校对，一整轮零问题方可定稿。
- fr-fr 误建同语配对目录已整目录删除（attempt 4 接手时仅构建代码 + 8 张 SVG，无 PDF/KIT/ABSTRACT/定稿产物）；fr-it 版由本轮新建。
- 标题字号补丁 4 处（HEAD TOO WIDE 实测后按最大适配字号修，见 §三）。
- P8 注记核查（check_p8notes.py）：Q17「tu → vas」、Q104「mettre → met」、Q138「Futur proche + préparer」三处注记与核心版逐字相同，裁定为法语动词形态/时态教学内容（注记本身即所教法语形式与时态名），保留法语，非漏译；pt 课程 8 键（20/36/40/41/43/74/76/95）注记均已译成德语（36/74/76 两版均无注记）。

## 六、沿用说明（非缺陷，记入此处）

- P8 答案注记为简写版（定长槽位所限；核心版法语注记原为短语，fan-out 注记取要点词/日期/数字，答案键本身与核心版逐字相同）。
- P8 印出注记 121/150：`PRINT_NOTES` 设计（29 题无括号注记但答案全部印出），与核心版一致，非缺陷。
- 冻结事实（核心版定稿，fan-out 不得改回去）：混合委员会 11 月 26 日失败、法甲第 12 轮赛果均按已兑现写；Téléthon 总额、第 13/14 轮赛果、法国小姐 2027 结果、参议院 12 月 9 日投票后续、灯光节总结、女手欧锦赛决赛、星学院 12 月 5/11 日黄金档均按 prévu/指向 VOL.8，未补填结果。
- TO-FILL：法语核心版 SVG 内无字面 `TO-FILL` 字符串（grep 0 处；该数字为西班牙语核心版口径）；填数槽位体现为 16 处 VOL.8 指向（本版同样 16 处，`grep -c VOL.8` 核对），填数轮 12-04–07 统一更新，见核心版 KIT §九 10 项清单。
- 本版为恢复协调员 attempt 4（2026-11-30 23:00 UTC 接手）续做：fr-fr 误建同语配对目录已整目录删除（仅构建代码 + 8 张 SVG，无 PDF/KIT/ABSTRACT/定稿产物）；fr-it 版由本轮新建（`translate_it.py`）；en/de/es 复用 attempt 3 已渲染的 SVG（freeze baseline 8/8 复核通过），未盲目重做。
