# WEEKLY-KIT.md — W50 Japanese (ja) fan-out, Simplified Chinese reader edition (ja-zh-cn)

## 1. 来源与定稿状态

- 目标语：日语（ja），VOL.7，2026年12月7日（月）〜12月13日（日）。
- 来源核心：`production/2026-w50/core-ja/`（ja-zh-cn，核心已定稿，round4 全量校对零问题，填数前；FIX1 + FIX4 已入核心树）。**本版即核心本身**：core-ja 的 KIT 已说明核心就是 zh-cn 版（与 W47/W48/W49 相同做法），本版为核心树的直接复制，未改一字讲解层。
- 核心成品 SHA-256（FIX4 后重渲染，2026-12-05 10:51–10:52 UTC 实测）：
  - print `Lucerna-VOL7.pdf`: `66e310110322918f50468e4100cb18fd717ce181b84d557f685a46cae1337beb`（19,560,692 字节）
  - web `Lucerna-VOL7-web.pdf`: `97263bd57550935c575681d138c83bba08a853cc60e8c35c4b90ea2db03f3517`（2,548,653 字节）
  - text.md `2026-w50-ja-zh-cn.text.md`: `a65a7cccc9bac935ef37066f9504b5f0eed43948d8032cdd912ea945f4caccd1`（51,256 字节、4638 行）
- 本版：`production/2026-w50/2026-w50-ja-zh-cn/`。简体中文为独立版本，绝不与繁体版互译、互转。

## 2. 机制（C 组，与 ja-ko / ja-zh-tw 同批）

- 直接复制 core-ja 整棵（排除 svg/、cards/、__pycache__、WEEKLY-KIT.md、ABSTRACT.txt、PDF、text.md；SVG 由构建重跑生成）。ABSTRACT.txt 直接复制核心版（核心即 zh-cn）。
- 唯一改动（`build_zh_cn.py`）：各 content 文件的 `OUT` 行由核心 svg 路径改为本版相对路径（`os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")`）；`render.py` 的 `BASE` 改为本版目录、print PDF 名改为 `Lucerna-VOL7-JA-ZH-CN.pdf`。bslib4.py、svglib.py（含 JP 变体路由）一字未动——W49 已验：zh-cn 网页 PDF 嵌 JP 变体 CJK 字体。
- 替换：无。本版内容与核心逐字节一致（除 OUT/BASE 行外），由 diff 核实：bslib4.py、svglib.py、run.py 全同；content*.py 仅 OUT 行不同；render.py 仅 BASE 与 PDF 名不同。
- 家具：与核心一致（页脚 `Lucerna　日语周报 VOL.7　正文日语　讲解简体中文`；页码行 `第 {n} 页 / 共 {total} 页`；gloss 前缀 `译注｜`；P8 分隔符 `— 第 {n} 页 —`；PDF 名 `Lucerna-VOL7-JA-ZH-CN.pdf` / `Lucerna-VOL7-JA-ZH-CN-web.pdf`）。
- ABSTRACT.txt：直接复制核心版（单行、无 ASCII 双引号）。
- .text.md：`scratch-ja-fanout-C/export-textmd-fanout.py zh-cn`（与 core 同法：逐页 SVG `<text>` 逐行导出，P8 印刷 Answers 附录随 P8 SVG 自动带入）。

## 3. 门禁（收尾独立重跑，全部达标）

**fill-sync（2026-12-06）core-ja 填数同步后全量重渲染 + 全部机械门禁重跑，ALL PASS（日志 `scratch-ja-sync-dec06/render-zh-cn.log`、`gates-zh-cn.log`）；下表产物 SHA 已更新为 fill-sync 新值，门禁指标更新见各行。本版即核心本身：print 与 .text.md 与填数后核心逐字节相同（SHA 见下）。**

**M1-fix（2026-12-06）12月1日発表/M-1準決勝の未来形→過去形（core-ja 修 + 全版同步，含 trend box :76 `31組が挑んだ`、P1 练习题干 Q1/Q3/Q7 及 P7 フレーズ #1 引句 + 各版母语 gloss/注记时制同步；答案键不变）后全量重渲染 + 全部机械门禁重跑，ALL PASS（日志 `scratch-ja-m1-fix-dec06/render-zh-cn.log`、`gates-zh-cn.log`）；下表产物 SHA 已更新为 M1-fix 新值。**

| 指标 | 结果 |
|---|---|
| run.py TOTAL 150（A2 48 / B1 75 / B2 27；页 10/18/18/18/18/18/12/38；范文 175 字） | TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE |
| 题型分布 | 完成句子 50、单选 51、词汇配对 12、造句 8、判断对错 11、完形单选 13、翻译 4、写作 1 |
| freeze repro（clean dir 重跑 run.py，8 SVG sha256） | 8/8（`gates_post_ja.py zh-cn`，日志 `gates/gates-ja-zh-cn.json`） |
| freeze diff vs core（CJK added / removed） | added 0 / removed 0；CJK 总量 core 13313 = edition 13313；Latin added 0（8 张 SVG 与核心逐页一致；填数后核心 CJK 13076→13313） |
| p8.py extract 150/150 | 150/150（parse: lines） |
| p8.py compare vs core | CLEAN，keydiff []（本版即核心） |
| 单选键分布（51 三选 + 13 二选） | 64 个单字母键 A24/B23/C17 = 三选 A17/B17/C17 + 二选 A7/B6，未回退 |
| occlusion_audit.py（阳性对照先过；--core 比对） | 0 flags；core 0 flags；NEW vs core 0 |
| boxtitle_check.py | 35 titles、489 body lines，0 DEFECT、0 OBSERVE、0 marginal（fill-sync 重跑） |
| spill_sweep.py | 0 SPILL，124 OBSERVE（36 盒；fill-sync 重跑） |
| web PDF 文字层（pdftotext 字节 print = web，> 0；web < 7MB） | print = web = 49,117 字节；web 2,618,171 字节 < 7MB（fill-sync 重测；三模式 default/-layout/-raw：49117 / 88386 / 48080；旧值 48,375 字节 / 2,548,662 字节） |
| print/web 文字逐位比对（PyMuPDF 位置排序） | 8/8 页 multiset equal（每页字符数 print=web，总 21141） |
| P8 答案区最小字号 | 9.975 pt（1364 spans，0 个低于 9.75 pt；fill-sync 重测。旧 9.98 pt / 841 spans 为答案区口径） |
| P8 level-chip 计数 vs core | A2 9 / B1 24 / B2 2，两边一致 |
| §1.1 SVG 审计 | off-palette 0、无金色、无描边页框、VOL.7 10 处（= core）、纸色 #fbfaf6 在位、页脚无「·」 |
| print PDF SHA-256 / 字节 | `c74bb15531f5ca1a873eb7e51dbb3a0966dfed22c5c1bc9226937a2b30064f6c` / 19,578,412（M1-fix 重渲染，2026-12-06；旧 `5a9283c4…` / 19,965,280） |
| web PDF SHA-256 / 字节 | `769241cf2edbb4ed58e3f581f13f19c43031b6fa8f908174d5ff4dcf3363b708` / 2,588,109（M1-fix 重渲染；旧 `ba8e5898…` / 2,618,171） |
| text.md | `2026-w50-ja-zh-cn.text.md`，52,006 字节、4639 行，SHA-256 `a3bc85ac6f34b575eb734bf384cb61e3eef20feb9129e514ece82e6e70889e50`（M1-fix 重导出；旧 `d84253a0…` / 51,967），含 P8 Answers 附录（1–150 全） |

## 4. 修复记录

- 无修复。新建版（核心复制），首轮门禁即全绿（SVG 门禁在渲染前已跑：freeze diff 0/0、p8 CLEAN keydiff []、occlusion / boxtitle / spill 全过，见 §3；PDF 门禁在渲染后补）。
- 核心 FIX1（`6戦`→`2戦`，见核心 FIX1-LOG.md）与 FIX4（Q51 题干加 `NHK杯で` 比赛限定，见核心 FIX4-LOG.md）均已在复制的核心树里，本版 `content56.py:155`、`content8.py:80` 为 `2戦の合計点`，`content8.py:85` 为 `シリーズポイント＝2场比赛的合计积分 a`，`content34.py:200` 为 `NHK杯で、千葉百音は何位ですか。`。

## 5. 校对记录

- 自校（2026-12-05，收尾）：最终渲染的 8 页逐页目视（print PDF 100 DPI 渲染图，`scratch-ja-fanout-C/qc-zh-cn/p-1–p-8.png`），无溢出、重叠、压页脚；P7 诊所 4 条、句式框、读者来信栏皆收进框内；P8 答案 1–150 与题面逐页分组一致（p8 compare CLEAN）；P6 柱状图五根柱子方向正确；P4 Q51 题干 `NHK杯で、千葉百音は何位ですか。`、P6 `シリーズポイント – 2戦の合計点`、P8 Q143 `2戦の合計点` 均已目视确认。本版 print PDF 与核心逐字节相同，校对结论继承核心 round4，但仍按本版渲染逐页目视一遍。
- web PDF 与核心差 9 字节：差异位于字体子集压缩流内（object 10，/Length 2924→2925），属字体子集化非确定性；文字层逐字节相同（pdftotext print=web=48,375 B，posdiff=0）。
- 渲染锁：`render.lock.d` 协议取锁（noclobber，5 秒轮询；本版等锁 2 分钟，第 22 次尝试取到，取锁时可用内存 920 MB，渲染 + webpdf 后释放；webpdf 的 TMPDIR 设在 workspace scratch，未用 /tmp。
- **fill-sync（2026-12-06，core-ja 填数同步：流行語大賞/三省堂新語/M-1 準決勝/J1 第18節/FNS 第1夜）**：本版即核心复制，同步 = 直接取填数后核心 5 文件（`backups/zh-cn/` 留底，diff 见 `scratch-ja-sync-dec06/diffs/zh-cn.diff`，仅 8 处填数）。全量重渲染（等锁约 50 分钟，皆为内存 <500MB 未取锁，未遇他人锁主；取锁 17:07:19Z、释放 17:08:16Z，取锁时 free 624MB）+ 全部机械门禁重跑，全绿：freeze baseline 8/8、freeze diff 对填数后核心 0/0（8 页逐页 +0/−0）、p8 extract 150/150、p8 compare vs 核心 CLEAN（keydiff []，与核心逐字节一致）、occlusion 0 flags、boxtitle 0 DEFECT（35 titles / 489 body lines）、spill 0 SPILL（36 boxes / 124 OBSERVE）、sweep 0 flags、wrap-check R4 0 remaining（28/28；MCQ 注册表 179+48）、pdftotext 三模式 print=web 逐字节一致（49117 / 88386 / 48080）、P8 最小字号 9.975 pt（1364 spans）；fill 十串五层验证全在位，TO-FILL 仅剩 2 处（Slot 6 冬奖平均额、M-1 敗者復活）。print PDF 与 .text.md 与填数后核心逐字节相同（SHA 见 §3）；web PDF 与填数后核心差 7 字节（同类字体子集压缩流差异，文字层逐字节相同；填数前为 9 字节，见上）。门禁注记：`run-gates.sh` 的 fan-out 一致性门（`verify_fanout_ja.py zh-cn`）对本版不适用——本版讲解层本就是中文，277 条“残留 TR 源串”皆为合法核心内容；`verify_c.py zh-cn` 亦不可用（C 组 TR 无 zh-cn 条目，KeyError）。一致性证据即 freeze 0/0 + p8 keydiff [] + print/.text.md SHA 与核心逐字节相同（强于 fan-out 检查）。`run-gates.sh` 已 patch：zh-cn 跳过该门（见 SYNC-LOG）。三产物新 SHA 见 §3。修完 ≠ 定稿，须另起一整轮全量校对（本版校对结论继承核心 round4，填数后须重校）。详见 `scratch-ja-sync-dec06/SYNC-LOG.md`。

- **M1-fix（2026-12-06，见 `scratch-ja-m1-fix-dec06/M1-FIX-LOG.md`）**：core-ja 修 12 处 + trend box :76（`31組が挑む`→`31組が挑んだ`）后同步本版：日文 13 处逐字同步 + 母语层时制同步（P7 フレーズ #1 gloss、P1 练习 Q1/Q3/Q7 注记，仅时制动词有变化者改；无时制片段/中文层不动）；答案键不变；12月10日/12月14日未来形、content56.py:96（98 馆）等均不动。全量重渲染（取锁 21:27:41Z、释放 21:28:35Z）+ 全部机械门禁重跑，全绿：freeze 8/8、freeze diff vs core 0/0（CJK 0、Latin 0）、p8 extract 150/150、p8 compare vs core CLEAN keydiff []、自比对 []、occlusion 0 flags、boxtitle 0 DEFECT（35 titles/489 body lines）、spill 0 SPILL（36 boxes/125 OBSERVE）、sweep 0 flags、verify-fill problems=0、pdftotext 三模式 print=web（49157/88414/48119）；print PDF 与 text.md 与新 core-ja 逐字节相同，web PDF 文字层逐字节相同（7 字节差在嵌入字体子集压缩流，非内容差）；三产物新 SHA 见 §3。修完 ≠ 定稿，须另起一整轮全量校对。

## 6. 复现构建

```sh
cd production/2026-w50/2026-w50-ja-zh-cn
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/ (TOTAL 150)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # -> cards/*.png + Lucerna-VOL7-JA-ZH-CN.pdf（须取渲染锁）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL7-JA-ZH-CN-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-C/export-textmd-fanout.py zh-cn
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-C/gates_post_ja.py zh-cn
```
