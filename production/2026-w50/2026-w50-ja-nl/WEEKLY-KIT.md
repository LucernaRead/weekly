# WEEKLY-KIT.md — W50 Japanese (ja) fan-out, Dutch reader edition (ja-nl)

## 1. 来源与定稿状态

- 目标语：日语（ja），VOL.7，2026年12月7日（月）〜12月13日（日）。
- 来源核心：`production/2026-w50/core-ja/`（ja-zh-cn，核心已定稿，round5 全量校对零问题，填数前）。
- 核心成品 SHA-256（动工当日实测，2026-12-05）：
  - print `Lucerna-VOL7.pdf`: `66e310110322918f50468e4100cb18fd717ce181b84d557f685a46cae1337beb`（19,560,692 字节）
  - web `Lucerna-VOL7-web.pdf`: `97263bd57550935c575681d138c83bba08a853cc60e8c35c4b90ea2db03f3517`（2,548,653 字节）
  - text.md `2026-w50-ja-zh-cn.text.md`: `a65a7cccc9bac935ef37066f9504b5f0eed43948d8032cdd912ea945f4caccd1`（51,256 字节、4638 行）
- **注意：核心 KIT 仍记 FIX1 值（print `ee3ac257…`），已过期。** 2026-12-05 10:17 核心 `content34.py:200` 改动一处：P4 练习题干「千葉百音は何位ですか。」→「NHK杯で、千葉百音は何位ですか。」（题干去歧义）；P4 SVG 随之重建（`b711677889ec…`，FIX1 为 `21ff15b496ccda42…`），其余 7 页 SVG 与 FIX1 逐字节一致，核心当日重渲染（10:51–10:55）。本版以当日核心树为准构建，题干含 `NHK杯で、`。核心 KIT 未同步此改动；A 组已建版（ja-en/es/fr/it，建于 12-01–02）题干仍为旧版，待协调员裁决是否同步。
- 本版：`production/2026-w50/2026-w50-ja-nl/`。

## 2. 机制（学 W49 ja-en 先例，B 组）

- 整棵复制 core-ja（排除 svg/、cards/、__pycache__、WEEKLY-KIT.md、ABSTRACT.txt、PDF、text.md；SVG 由构建重跑生成）。
- 目标语日文正文、标题、题干、答案、答案键全部冻结；只换讲解层（简体中文 → 荷兰语原生重写）。
- 替换工具：`scratch-ja-fanout-b/apply_fanout_ja.py`（AST 位置精确替换，非全局 str.replace；冻结角色 level/key/body/lefts/rights/keys/title/byline/caption/box-item 永不碰）。apply：replaced=468，missing-role-literals=253（冻结日文正文/家具等不在译表内，预期），problems=0；verify-only 复核（`verify_fanout_ja.py nl`）0 问题：无残留中文讲解串、冻结角色逐字节一致、角色序列 1:1。
- 翻译数据：`scratch-ja-fanout-b/translations.json`（224 条目，8 语家具）——W49 已出版 ja-nl 译串复用（AST 顺序对齐，`reuse_from_w49.py`）+ 107 条新译（`fresh_pt_nl_ru.py`），合并脚本 `merge_pt_nl_ru.py`；核心 FIX1 新键「シリーズポイント＝2场比赛的合计积分 a」已补 8 语。
- 家具（以 W49 ja-nl 出版版为准，VOL.6→VOL.7；`tables.py furniture` 确认 nl 为 provisional 列，W49 出版串为准）：页脚 `Lucerna　JAPANS WEEKBLAD VOL.7　Japanse tekst　Uitleg in het Nederlands`；页码行 `Pagina {n} van 8`；gloss 前缀 `Uitleg — `；PDF 名 `Lucerna-VOL7-JA-NL.pdf` / `Lucerna-VOL7-JA-NL-web.pdf`。
- ABSTRACT.txt：荷兰语原生一段，单行、无 ASCII 双引号。
- .text.md：`scratch-ja-fanout-b/export-textmd-fanout.py nl`（与 core 同法：逐页 SVG `<text>` 逐行导出，P8 印刷 Answers 附录随 P8 SVG 自动带入）。

## 3. 门禁（全部重跑，全部达标）

**fill-sync（2026-12-06）core-ja 填数同步后全量重渲染 + 全部机械门禁重跑，ALL PASS（日志 `scratch-ja-sync-dec06/render-nl.log`、`gates-nl.log`）；下表产物 SHA 已更新为 fill-sync 新值，门禁指标更新见各行。**

**M1-fix（2026-12-06）12月1日発表/M-1準決勝の未来形→過去形（core-ja 修 + 全版同步，含 trend box :76 `31組が挑んだ`、P1 练习题干 Q1/Q3/Q7 及 P7 フレーズ #1 引句 + 各版母语 gloss/注记时制同步；答案键不变）后全量重渲染 + 全部机械门禁重跑，ALL PASS（日志 `scratch-ja-m1-fix-dec06/render-nl.log`、`gates-nl.log`）；下表产物 SHA 已更新为 M1-fix 新值。**

| 指标 | 结果 |
|---|---|
| run.py TOTAL 150（A2 48 / B1 75 / B2 27；页 10/18/18/18/18/18/12/38；范文 175 字） | TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE（重跑 nl-run2.log） |
| freeze repro（clean dir 重跑 run.py，8 SVG sha256） | 8/8 匹配 |
| freeze diff vs core（CJK added / removed） | added CJK 18 字（U+3000 ×10、語 ×1、ま/す ×1、ノ/ミ/ネ/ー/ト ×1，皆可解释，见 §5；填数后仍为 18）；CJK 总量 core 13313 → edition 10846；Latin added 418（讲解层荷兰文 + 家具） |
| p8.py extract 150/150 | 150/150 |
| p8.py compare vs core | CLEAN，keydiff [137, 138, 139, 140]（E 节翻译题，预期；与 es 一致） |
| 单选键分布（51 三选 + 13 二选） | 单选 64：A 24 / B 23 / C 17 |
| occlusion_audit.py（阳性对照先过；--core 比对） | 0 flags；core 0 flags；NEW vs core 0 |
| boxtitle_check.py | 0 defects（44 titles，525 body lines，0 marginal；fill-sync 重跑） |
| spill_sweep.py | 0 spills（36 boxes，126 candidates；fill-sync 重跑） |
| web PDF 文字层（pdftotext 字节 print = web，> 0；web < 7MB） | pdftotext print = web = 50,964 B；web PDF 2,387,615 B < 7MB（fill-sync 重测；三模式 default/-layout/-raw：50964 / 105660 / 49982；旧值 50,226 B / 2,321,130 B） |
| print/web 文字逐位比对（PyMuPDF 位置排序） | 8/8 页 multiset equal（每页字符数 print=web，总 27958） |
| P8 答案区最小字号 | 9.975 pt（787 spans，0 个低于 9.75 pt；fill-sync 重测。旧 9.98 pt / 267 spans 为答案区口径） |
| P8 level-chip 计数 vs core | A2 9 / B1 24 / B2 2，与 core 一致 |
| §1.1 SVG 审计 | off-palette 0，gold False，stroked_rects 0，VOL.7 ×10（core 10），paper 8，footer_dot 0 |
| print PDF SHA-256 / 字节 | `e887243c23ca5df66102ee14526c795d00246034412a09d5ad4242d8c4ebf65d` / 19,430,122 B（M1-fix 重渲染，2026-12-06；旧 `8147e919…` / 19,816,989 B） |
| web PDF SHA-256 / 字节 | `edcd687ed43f5b9a01852b2a1d647f3d6e5e4b047cf8cc92c3aee6f75a576769` / 2,364,135 B（M1-fix 重渲染；旧 `1bf35305…` / 2,387,615 B） |
| text.md | `261b42d211409626d1d421444b4bc38f459ffb68831754f591fcdfe49347bc06` / 53,240 B、3992 行（M1-fix 重导出；旧 `35a7b8ad…` / 53,202 B、3993 行） |
| ABSTRACT.txt | 229 字节，SHA-256 `d22024f63871971efdce02f00a8b5f262332c61c2474ccc6ee84e8ca0514f657` |

## 4. 修复记录

- P8 答案简析溢出（首轮 run.py：[P8-keys] col 3 y=2569 vs bottom 2540，16 行折行，见 `p8_measure.py`）：`fix_nl_p8.py` 缩短 6 条超长简析（Q19、Q61、Q62、Q83、Q109、Q111，各压至单行宽）；三处同改写进 `translations.json` + `fresh_pt_nl_ru.py`（新译）/ `reuse-pt-nl-ru.json`（Q83，复用）。重跑 run.py（nl-run2.log）TOTAL 150 零溢出。先例：es 版同款 2569 溢出亦为两轮。
- 门禁后修复（首轮 `gates_post_ja.py` 10 PASS / 3 FAIL，渲染 2026-12-05 13:10–13:11 UTC）：(1) run_log_clean FLOW=2——假警报：gates 读的是首轮 `nl-run.log`（P8 溢出旧日志），当前构建为 `nl-run2.log`（0 FLOW）；重跑 run.py 存为 `nl-run.log` 即消；(2) boxtitle P7 `Structuur van de week` 右溢 +34.8px → `Structuur`（es 版先例）；(3) spill P2 宝くじ词条荷文释义折 2 行、`hebt` 跌出框底 +8.76px → `Lot dat uitbetaalt bij de juiste cijfers`（单行）。(2)(3) 在 content12.py / content7.py + `translations.json` + origin 文件（2 为 W49 复用串，3 为新译 `fresh_pt_nl_ru.py`）同改，见 `fix_pt_nl_ru_gates.py`；重跑 run.py + freeze diff（added CJK 仍 18）+ p8 CLEAN + occlusion 0 + spill 0 + boxtitle 0 后重渲染（13:29–13:30 UTC），`gates_post_ja.py` 13/13 ALL PASS。
- 每次修复后均重跑 run.py + freeze diff + p8 compare + occlusion，全绿后重渲染。

## 5. 校对记录

- 自校（2026-12-05）：构建期门禁见 §3；8 卡目检（P1–P8，渲染后卡片）全部通过——P2 宝くじ词条单行入框、P7 `Structuur` 标题入框、P8 答案 1–150 行距均匀无塌行（6 条缩短简析单行在位）；页脚 `Pagina n van 8` 各页在位；图片与图注对应（P1 歌川广重、P3 东京塔、P5 岚山、P8 红叶）。
- freeze diff 裁定：新增 CJK 18 字皆可解释——U+3000 为页脚/刊头全角分隔符与日文栏目名残留；語 ×1（P1 `流行語`，荷文注中引用的日文词）；ま/す ×1（P7 `ます` 形引用）；ノ/ミ/ネ/ー/ト ×1（P8 答案 104 注保留日文 headword `ノミネート =…`，与 W49 ja-pt/nl/ru 出版版做法一致）。无新增中文讲解残留（verify-only 0 问题）。
- 渲染锁：`render.lock.d` 协议取锁（noclobber，5 秒轮询，40 分钟上限；TMPDIR 设在 workspace scratch，未用 /tmp）。首轮渲染 13:10–13:11 UTC（取锁 13:08:47，内存 959MB）；修复后重渲染 13:29–13:30 UTC（同锁持有，内存 800MB），`gates_post_ja.py` 13/13 ALL PASS。锁 13:31:40 释放（owner 校验后）。
- **fill-sync（2026-12-06，core-ja 填数同步：流行語大賞/三省堂新語/M-1 準決勝/J1 第18節/FNS 第1夜）**：仅 5 个 content 文件同步（`sync_ja.py` 分级 fan-out，`backups/nl/` 留底，diff 见 `scratch-ja-sync-dec06/diffs/nl.diff`）；本版无版别修复被覆写（diff 为纯填数 8 处）。全量重渲染（等锁约 9.5 分钟，锁主 ko-fix6 ko-ru/ko-zh-cn，中间一次内存 176MB 未取锁；取锁 14:53:45Z、释放 14:55:08Z，取锁时 free 524MB）+ 全部机械门禁重跑，全绿：freeze baseline 8/8、freeze diff 对填数后核心 CJK 18（不变）/ Latin 418、p8 extract 150/150、p8 compare vs 核心 CLEAN（keydiff [137–140] 预期；自比对 []）、occlusion 0 flags、boxtitle 0 DEFECT（44 titles / 525 body lines）、spill 0 SPILL（36 boxes / 126 OBSERVE）、sweep 0 flags、wrap-check R4 0 remaining（28/28；MCQ 注册表 0+0 为荷兰文题型名未入注册表解析，沿用 ko 例）、verify_fanout problems=0、pdftotext 三模式 print=web 逐字节一致（50964 / 105660 / 49982）、P8 最小字号 9.975 pt（787 spans）；fill 十串五层验证全在位，TO-FILL 仅剩 2 处（Slot 6 冬奖平均额、M-1 敗者復活）。三产物新 SHA 见 §3。修完 ≠ 定稿，须另起一整轮全量校对。详见 `scratch-ja-sync-dec06/SYNC-LOG.md`。
- 修完 ≠ 定稿，round1 另派。

- **M1-fix（2026-12-06，见 `scratch-ja-m1-fix-dec06/M1-FIX-LOG.md`）**：core-ja 修 12 处 + trend box :76（`31組が挑む`→`31組が挑んだ`）后同步本版：日文 13 处逐字同步 + 母语层时制同步（P7 フレーズ #1 gloss、P1 练习 Q1/Q3/Q7 注记，仅时制动词有变化者改；无时制片段/中文层不动）；答案键不变；12月10日/12月14日未来形、content56.py:96（98 馆）等均不动。全量重渲染（取锁 23:45:20Z、释放 23:46:14Z）+ 全部机械门禁重跑，全绿：freeze 8/8, freeze diff CJK 18/Latin 418, p8 150/150 CLEAN keydiff [137-140], occlusion 0, boxtitle 0 DEFECT, spill 0 SPILL, sweep 0, verify-only 0, verify-fill 0, pdftotext 3-mode print=web；三产物新 SHA 见 §3。修完 ≠ 定稿，须另起一整轮全量校对。

## 6. 复现构建

```sh
cd production/2026-w50/2026-w50-ja-nl
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/ (TOTAL 150)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # -> cards/*.png + Lucerna-VOL7-JA-NL.pdf（须取渲染锁）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL7-JA-NL-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-b/export-textmd-fanout.py nl
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-b/gates_post_ja.py nl
```
