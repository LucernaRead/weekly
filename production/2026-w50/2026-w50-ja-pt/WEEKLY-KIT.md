# WEEKLY-KIT.md — W50 Japanese (ja) fan-out, Portuguese reader edition (ja-pt)

## 1. 来源与定稿状态

- 目标语：日语（ja），VOL.7，2026年12月7日（月）〜12月13日（日）。
- 来源核心：`production/2026-w50/core-ja/`（ja-zh-cn，核心已定稿，round5 全量校对零问题，填数前）。
- 核心成品 SHA-256（动工当日实测，2026-12-05）：
  - print `Lucerna-VOL7.pdf`: `66e310110322918f50468e4100cb18fd717ce181b84d557f685a46cae1337beb`（19,560,692 字节）
  - web `Lucerna-VOL7-web.pdf`: `97263bd57550935c575681d138c83bba08a853cc60e8c35c4b90ea2db03f3517`（2,548,653 字节）
  - text.md `2026-w50-ja-zh-cn.text.md`: `a65a7cccc9bac935ef37066f9504b5f0eed43948d8032cdd912ea945f4caccd1`（51,256 字节、4638 行）
- **注意：核心 KIT 仍记 FIX1 值（print `ee3ac257…`），已过期。** 2026-12-05 10:17 核心 `content34.py:200` 改动一处：P4 练习题干「千葉百音は何位ですか。」→「NHK杯で、千葉百音は何位ですか。」（题干去歧义）；P4 SVG 随之重建（`b711677889ec…`，FIX1 为 `21ff15b496ccda42…`），其余 7 页 SVG 与 FIX1 逐字节一致，核心当日重渲染（10:51–10:55）。本版以当日核心树为准构建，题干含 `NHK杯で、`。核心 KIT 未同步此改动；A 组已建版（ja-en/es/fr/it，建于 12-01–02）题干仍为旧版，待协调员裁决是否同步。
- 本版：`production/2026-w50/2026-w50-ja-pt/`。

## 2. 机制（学 W49 ja-en 先例，B 组）

- 整棵复制 core-ja（排除 svg/、cards/、__pycache__、WEEKLY-KIT.md、ABSTRACT.txt、PDF、text.md；SVG 由构建重跑生成）。
- 目标语日文正文、标题、题干、答案、答案键全部冻结；只换讲解层（简体中文 → 葡萄牙语原生重写，巴西拼写，见 §4）。
- 替换工具：`scratch-ja-fanout-b/apply_fanout_ja.py`（AST 位置精确替换，非全局 str.replace；冻结角色 level/key/body/lefts/rights/keys/title/byline/caption/box-item 永不碰）。apply：replaced=468，missing-role-literals=253（冻结日文正文/家具等不在译表内，预期），problems=0；verify-only 复核（`verify_fanout_ja.py pt`）0 问题：无残留中文讲解串、冻结角色逐字节一致、角色序列 1:1。
- 翻译数据：`scratch-ja-fanout-b/translations.json`（224 条目，8 语家具）——W49 已出版 ja-pt 译串复用（AST 顺序对齐，`reuse_from_w49.py`）+ 107 条新译（`fresh_pt_nl_ru.py`），合并脚本 `merge_pt_nl_ru.py`；核心 FIX1 新键「シリーズポイント＝2场比赛的合计积分 a」已补 8 语（pt 值与 W49 出版版一致）。
- 家具（以 W49 ja-pt 出版版为准，VOL.6→VOL.7）：页脚 `Lucerna　SEMANÁRIO JAPONÊS VOL.7　Texto em japonês　Explicações em português`；页码行 `Página {n} de 8`；gloss 前缀 `Nota — `；PDF 名 `Lucerna-VOL7-JA-PT.pdf` / `Lucerna-VOL7-JA-PT-web.pdf`。
- ABSTRACT.txt：葡萄牙语原生一段，单行、无 ASCII 双引号。
- .text.md：`scratch-ja-fanout-b/export-textmd-fanout.py pt`（与 core 同法：逐页 SVG `<text>` 逐行导出，P8 印刷 Answers 附录随 P8 SVG 自动带入）。

## 3. 门禁（全部重跑，全部达标）

**fill-sync（2026-12-06）core-ja 填数同步后全量重渲染 + 全部机械门禁重跑，ALL PASS（日志 `scratch-ja-sync-dec06/render-pt.log`、`gates-pt.log`）；下表产物 SHA 已更新为 fill-sync 新值，门禁指标更新见各行。**

**M1-fix（2026-12-06）12月1日発表/M-1準決勝の未来形→過去形（core-ja 修 + 全版同步，含 trend box :76 `31組が挑んだ`、P1 练习题干 Q1/Q3/Q7 及 P7 フレーズ #1 引句 + 各版母语 gloss/注记时制同步；答案键不变）后全量重渲染 + 全部机械门禁重跑，ALL PASS（日志 `scratch-ja-m1-fix-dec06/render-pt.log`、`gates-pt.log`）；下表产物 SHA 已更新为 M1-fix 新值。**

| 指标 | 结果 |
|---|---|
| run.py TOTAL 150（A2 48 / B1 75 / B2 27；页 10/18/18/18/18/18/12/38；范文 175 字） | TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE |
| freeze repro（clean dir 重跑 run.py，8 SVG sha256） | 8/8 匹配 |
| freeze diff vs core（CJK added / removed） | added CJK 17 字（U+3000 ×9、語 ×1、ま ×1、す ×1、ノ/ミ/ネ/ー/ト ×1，皆可解释，见 §5；填数后仍为 17）；CJK 总量 core 13313 → edition 10845（removed 全是中文讲解层）；Latin added 417（讲解层葡文 + 家具） |
| p8.py extract 150/150 | 150/150 |
| p8.py compare vs core | CLEAN，keydiff [137, 138, 139, 140]（E 节翻译题，预期；与 es 一致） |
| 单选键分布（51 三选 + 13 二选） | 单选 64：A 24 / B 23 / C 17 |
| occlusion_audit.py（阳性对照先过；--core 比对） | 0 flags；core 0 flags；NEW vs core 0 |
| boxtitle_check.py | 0 defects（44 titles，527 body lines，0 marginal；fill-sync 重跑） |
| spill_sweep.py | 0 spills（36 boxes，125 candidates；fill-sync 重跑） |
| web PDF 文字层（pdftotext 字节 print = web，> 0；web < 7MB） | pdftotext print = web = 51,567 B；web PDF 2,395,773 B < 7MB（fill-sync 重测；三模式 default/-layout/-raw：51567 / 104352 / 50586；旧值 50,844 B / 2,329,598 B） |
| print/web 文字逐位比对（PyMuPDF 位置排序） | 8/8 页 multiset equal（每页字符数 print=web，总 28197） |
| P8 答案区最小字号 | 9.975 pt（785 spans，0 个低于 9.75 pt；fill-sync 重测。旧 9.98 pt / 265 spans 为答案区口径） |
| P8 level-chip 计数 vs core | A2 9 / B1 24 / B2 2，与 core 一致 |
| §1.1 SVG 审计 | off-palette 0，gold False，stroked_rects 0，VOL.7 ×10（core 10），paper 8，footer_dot 0 |
| print PDF SHA-256 / 字节 | `2d0b2993e17f431f89056f13abf595eb5319dd9794b6706516d3e1104d209a51` / 19,438,315 B（M1-fix 重渲染，2026-12-06；旧 `6d2b1d06…` / 19,825,190 B） |
| web PDF SHA-256 / 字节 | `19085b2ea965c56750d0f22aac07c1264779daf72927f6d0f45d6a91e7219b7a` / 2,372,326 B（M1-fix 重渲染；旧 `63b7121c…` / 2,395,773 B） |
| text.md | `1368483bbf437cc9154cb917d956d042f96c3e3de71d64c4cce70372a06c17e7` / 53,853 B、3996 行（M1-fix 重导出；旧 `203974d4…` / 53,813 B、3997 行） |
| ABSTRACT.txt | 246 字节，SHA-256 `8fd9b6a97740f8e4f933c2e499c977c39116f4cbe89b0069a8be79ff0f9e1489` |

## 4. 修复记录

- 拼写统一（W49 巴西拼写先例）：初版新译用欧葡 `prémio`（3 串）；按 W49 ja-pt 出版版（`Bônus dos funcionários…` 巴西拼写）统一为 `prêmio`，改 `translations.json` + `fresh_pt_nl_ru.py` + pt 内容文件 4 处（content12.py ×2、content56.py ×1、content7.py ×1）；`verify_fanout_ja.py pt` 0 问题；pt 重跑 run.py（pt-run2.log）TOTAL 150 零溢出。**注意：pt 的 freeze diff / p8 / occlusion 在拼写修复前跑的；修复仅 1 字符同宽替换，渲染后 `gates_post_ja.py` 全量重跑为准。**
- 门禁后修复（首轮 `gates_post_ja.py` 11 PASS / 2 FAIL，渲染 2026-12-05 13:09–13:10 UTC）：(1) boxtitle P1 `A semana em números` 右溢 +30.5px → `Em números`；(2) boxtitle P7 `Estrutura da semana` 右溢 +15.8px → `Estrutura`（es 版先例：`Estructura de la semana` → `Estructura`）；(3) spill P2 宝くじ词条葡文释义折 2 行、`números` 跌出框底 +8.76px → `Paga se acertares os números`（单行）。三处均在 content12.py / content7.py + `translations.json` + origin 文件（1、3 为 W49 复用串，见 `fix_pt_nl_ru_gates.py`；2 为新译，`fresh_pt_nl_ru.py`）同改；重跑 run.py + freeze diff（added CJK 仍 17）+ p8 CLEAN + occlusion 0 + spill 0 + boxtitle 0 后重渲染（13:28–13:29 UTC），`gates_post_ja.py` 13/13 ALL PASS。
- 无 P8 溢出（首轮 run.py 即 0 FLOW，与 es/nl 的两轮不同）。

## 5. 校对记录

- 自校（2026-12-05）：构建期门禁见 §3；8 卡目检（P1–P8，渲染后卡片）全部通过——P1 `Em números` 标题入框、P2 宝くじ词条单行入框、P7 `Estrutura` 标题入框、P8 答案 1–150 行距均匀无塌行；页脚 `Página n de 8` 各页在位；图片与图注对应（P1 歌川广重、P3 东京塔、P5 岚山、P8 红叶）。
- freeze diff 裁定：新增 CJK 17 字皆可解释——U+3000 ×9 为页脚/刊头全角分隔符与日文栏目名残留；語 ×1（P1 `流行語`，葡文注中引用的日文词）；ま/す ×1（P7 `Pattern: please post it by … .` 句式示例中的 `ます` 形引用）；ノ/ミ/ネ/ー/ト ×1（P8 答案 104 注保留日文 headword `ノミネート =…`，与 W49 ja-pt/nl/ru 出版版做法一致，es 版译 headword 而本版不译）。无新增中文讲解残留（verify-only 0 问题）。
- 渲染锁：`render.lock.d` 协议取锁（noclobber，5 秒轮询，40 分钟上限；TMPDIR 设在 workspace scratch，未用 /tmp）。首轮渲染 13:09–13:10 UTC（取锁 13:08:47，内存 959MB）；修复后重渲染 13:28–13:29 UTC（取锁 try=1，内存 1293MB），`gates_post_ja.py` 13/13 ALL PASS。锁 13:31:40 释放（owner 校验后）。
- **fill-sync（2026-12-06，core-ja 填数同步：流行語大賞/三省堂新語/M-1 準決勝/J1 第18節/FNS 第1夜）**：仅 5 个 content 文件同步（`sync_ja.py` 分级 fan-out，`backups/pt/` 留底，diff 见 `scratch-ja-sync-dec06/diffs/pt.diff`）；本版无版别修复被覆写（diff 为纯填数 8 处；§4 门禁修复已写回 translations.json，fan-out 直接复现）。全量重渲染（等锁约 12.5 分钟，皆为内存 <500MB 未取锁，未遇他人锁主；取锁 15:09:04Z、释放 15:09:59Z，取锁时 free 508MB）+ 全部机械门禁重跑，全绿：freeze baseline 8/8、freeze diff 对填数后核心 CJK 17（不变）/ Latin 417、p8 extract 150/150、p8 compare vs 核心 CLEAN（keydiff [137–140] 预期；自比对 []）、occlusion 0 flags、boxtitle 0 DEFECT（44 titles / 527 body lines）、spill 0 SPILL（36 boxes / 125 OBSERVE）、sweep 0 flags、wrap-check R4 0 remaining（28/28；MCQ 注册表 26+48）、verify_fanout problems=0、pdftotext 三模式 print=web 逐字节一致（51567 / 104352 / 50586）、P8 最小字号 9.975 pt（785 spans）；fill 十串五层验证全在位，TO-FILL 仅剩 2 处（Slot 6 冬奖平均额、M-1 敗者復活）。三产物新 SHA 见 §3。修完 ≠ 定稿，须另起一整轮全量校对。详见 `scratch-ja-sync-dec06/SYNC-LOG.md`。
- 修完 ≠ 定稿，round1 另派。

- **M1-fix（2026-12-06，见 `scratch-ja-m1-fix-dec06/M1-FIX-LOG.md`）**：core-ja 修 12 处 + trend box :76（`31組が挑む`→`31組が挑んだ`）后同步本版：日文 13 处逐字同步 + 母语层时制同步（P7 フレーズ #1 gloss、P1 练习 Q1/Q3/Q7 注记，仅时制动词有变化者改；无时制片段/中文层不动）；答案键不变；12月10日/12月14日未来形、content56.py:96（98 馆）等均不动。全量重渲染（取锁 20:30:44Z、释放 20:31:36Z（首任 waiter 11585 于 20:1x UTC 运行时重启中被杀，死前未取锁、产物未动，核验 SHA=fill-sync 基线后重起本任））+ 全部机械门禁重跑，全绿：freeze 8/8、freeze diff vs core CJK U+3000×10/語×1/ま×1/す×1/P8 カタカナ断片（ト/ー/ノ/ミ/ネ×1）、Latin 417、p8 extract 150/150、p8 compare vs core CLEAN keydiff [137–140]（E 节预期）、自比对 []、occlusion 0 flags、boxtitle 0 DEFECT（44 titles/527 body lines）、spill 0 SPILL（36 boxes/126 OBSERVE）、sweep 0 flags、verify_fanout problems=0、verify-fill problems=0、pdftotext 三模式 print=web（51608/104508/50626）；三产物新 SHA 见 §3。修完 ≠ 定稿，须另起一整轮全量校对。

## 6. 复现构建

```sh
cd production/2026-w50/2026-w50-ja-pt
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/ (TOTAL 150)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # -> cards/*.png + Lucerna-VOL7-JA-PT.pdf（须取渲染锁）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL7-JA-PT-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-b/export-textmd-fanout.py pt
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-b/gates_post_ja.py pt
```
