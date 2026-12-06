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

| 指标 | 结果 |
|---|---|
| run.py TOTAL 150（A2 48 / B1 75 / B2 27；页 10/18/18/18/18/18/12/38；范文 175 字） | TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE（重跑 nl-run2.log） |
| freeze repro（clean dir 重跑 run.py，8 SVG sha256） | 8/8 匹配 |
| freeze diff vs core（CJK added / removed） | added CJK 18 字（U+3000、語、ま/す、ノミネート headword，皆可解释，见 §5） |
| p8.py extract 150/150 | 150/150 |
| p8.py compare vs core | CLEAN，keydiff [137, 138, 139, 140]（E 节翻译题，预期；与 es 一致） |
| 单选键分布（51 三选 + 13 二选） | 单选 64：A 24 / B 23 / C 17 |
| occlusion_audit.py（阳性对照先过；--core 比对） | 0 flags；core 0 flags；NEW vs core 0 |
| boxtitle_check.py | 0 defects（44 titles，519 body lines，0 marginal） |
| spill_sweep.py | 0 spills（36 boxes，131 candidates） |
| web PDF 文字层（pdftotext 字节 print = web，> 0；web < 7MB） | pdftotext print = web = 50,226 B；web PDF 2,321,130 B < 7MB |
| print/web 文字逐位比对（PyMuPDF 位置排序） | 8/8 页，posdiff 0，msdiff 0（P1 268、P2 309、P3 271、P4 270、P5 273、P6 254、P7 351、P8 1788 spans） |
| P8 答案区最小字号 | 9.98pt（median 9.98，267 spans） |
| P8 level-chip 计数 vs core | A2 9 / B1 24 / B2 2，与 core 一致 |
| §1.1 SVG 审计 | off-palette 0，gold False，stroked_rects 0，VOL.7 ×10（core 10），paper 8，footer_dot 0 |
| print PDF SHA-256 / 字节 | `2c03045502f728c7e4483710985cdcab229f30e321b843ff58758b8fa4801507` / 19,413,811 B（渲染 2026-12-05 13:29 UTC） |
| web PDF SHA-256 / 字节 | `70aff5e34b9acde8de0c029554603171c84652e45ff3b083cee36372263fba74` / 2,321,130 B（13:30 UTC） |
| text.md | `3b68c36ccc2fc0c05e52787211aad657179a4a165da09ca9a40bf30429e198db` / 52,504 B、3994 行 |
| ABSTRACT.txt | 229 字节，SHA-256 `d22024f63871971efdce02f00a8b5f262332c61c2474ccc6ee84e8ca0514f657` |

## 4. 修复记录

- P8 答案简析溢出（首轮 run.py：[P8-keys] col 3 y=2569 vs bottom 2540，16 行折行，见 `p8_measure.py`）：`fix_nl_p8.py` 缩短 6 条超长简析（Q19、Q61、Q62、Q83、Q109、Q111，各压至单行宽）；三处同改写进 `translations.json` + `fresh_pt_nl_ru.py`（新译）/ `reuse-pt-nl-ru.json`（Q83，复用）。重跑 run.py（nl-run2.log）TOTAL 150 零溢出。先例：es 版同款 2569 溢出亦为两轮。
- 门禁后修复（首轮 `gates_post_ja.py` 10 PASS / 3 FAIL，渲染 2026-12-05 13:10–13:11 UTC）：(1) run_log_clean FLOW=2——假警报：gates 读的是首轮 `nl-run.log`（P8 溢出旧日志），当前构建为 `nl-run2.log`（0 FLOW）；重跑 run.py 存为 `nl-run.log` 即消；(2) boxtitle P7 `Structuur van de week` 右溢 +34.8px → `Structuur`（es 版先例）；(3) spill P2 宝くじ词条荷文释义折 2 行、`hebt` 跌出框底 +8.76px → `Lot dat uitbetaalt bij de juiste cijfers`（单行）。(2)(3) 在 content12.py / content7.py + `translations.json` + origin 文件（2 为 W49 复用串，3 为新译 `fresh_pt_nl_ru.py`）同改，见 `fix_pt_nl_ru_gates.py`；重跑 run.py + freeze diff（added CJK 仍 18）+ p8 CLEAN + occlusion 0 + spill 0 + boxtitle 0 后重渲染（13:29–13:30 UTC），`gates_post_ja.py` 13/13 ALL PASS。
- 每次修复后均重跑 run.py + freeze diff + p8 compare + occlusion，全绿后重渲染。

## 5. 校对记录

- 自校（2026-12-05）：构建期门禁见 §3；8 卡目检（P1–P8，渲染后卡片）全部通过——P2 宝くじ词条单行入框、P7 `Structuur` 标题入框、P8 答案 1–150 行距均匀无塌行（6 条缩短简析单行在位）；页脚 `Pagina n van 8` 各页在位；图片与图注对应（P1 歌川广重、P3 东京塔、P5 岚山、P8 红叶）。
- freeze diff 裁定：新增 CJK 18 字皆可解释——U+3000 为页脚/刊头全角分隔符与日文栏目名残留；語 ×1（P1 `流行語`，荷文注中引用的日文词）；ま/す ×1（P7 `ます` 形引用）；ノ/ミ/ネ/ー/ト ×1（P8 答案 104 注保留日文 headword `ノミネート =…`，与 W49 ja-pt/nl/ru 出版版做法一致）。无新增中文讲解残留（verify-only 0 问题）。
- 渲染锁：`render.lock.d` 协议取锁（noclobber，5 秒轮询，40 分钟上限；TMPDIR 设在 workspace scratch，未用 /tmp）。首轮渲染 13:10–13:11 UTC（取锁 13:08:47，内存 959MB）；修复后重渲染 13:29–13:30 UTC（同锁持有，内存 800MB），`gates_post_ja.py` 13/13 ALL PASS。锁 13:31:40 释放（owner 校验后）。
- 修完 ≠ 定稿，round1 另派。

## 6. 复现构建

```sh
cd production/2026-w50/2026-w50-ja-nl
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/ (TOTAL 150)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # -> cards/*.png + Lucerna-VOL7-JA-NL.pdf（须取渲染锁）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL7-JA-NL-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-b/export-textmd-fanout.py nl
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-b/gates_post_ja.py nl
```
