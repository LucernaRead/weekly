# WEEKLY-KIT.md — W50 Japanese (ja) fan-out, English reader edition (ja-en)

## 1. 来源与定稿状态

- 目标语：日语（ja），VOL.7，2026年12月7日（月）〜12月13日（日）。
- 来源核心：`production/2026-w50/core-ja/`（ja-zh-cn，核心已定稿，round4 全量校对零问题，填数前）。
- 核心成品 SHA-256（动工前已验）：
  - print `Lucerna-VOL7.pdf`: `b14f191b813fcf86574525015ab4d1a66045f007175be72f909e11f81e4001bb`（19,560,702 字节）
  - web `Lucerna-VOL7-web.pdf`: `9dd572c7b9aa7e9503667d864c22c4890707442fc4ec06b182b023ec106ac60b`（2,548,666 字节）
  - text.md `2026-w50-ja-zh-cn.text.md`: `51e559ecbdc33e97f1984d90c02ecc17bed59a3e50b9dd5e7907044aeda0956f`（51,245 字节、4638 行）
- 本版：`production/2026-w50/2026-w50-ja-en/`。

## 2. 机制（学 W49 ja-en 先例）

- 整棵复制 core-ja（排除 svg/、cards/、__pycache__、WEEKLY-KIT.md、ABSTRACT.txt、PDF、text.md；SVG 由构建重跑生成）。
- 目标语日文正文、标题、题干、答案、答案键全部冻结；只换讲解层（简体中文 → 英语原生重写）。
- 替换工具：`scratch-ja-fanout-A/apply_fanout_ja.py`（AST 位置精确替换，非全局 str.replace；冻结角色 level/key/body/lefts/rights/keys/title/byline/caption/box-item 永不碰）。内容文件共 1089 个可译角色字面量、351 个冻结角色字面量；verify-only 复核（`verify_fanout_ja.py en`）0 问题：无残留 TR 源串、冻结角色逐字节一致、角色序列 1:1。
- 家具（以 W49 ja-en 出版版为准，VOL.6→VOL.7）：页脚 `Lucerna　JAPANESE WEEKLY VOL.7　Japanese text　English explanations`；页码行 `Page {n} of 8`；gloss 前缀 `Note — `；P8 分隔符 `— Page {N} —`；PDF 名 `Lucerna-VOL7-JA-EN.pdf` / `Lucerna-VOL7-JA-EN-web.pdf`。
- ABSTRACT.txt：英语原生一段，单行、无 ASCII 双引号。
- .text.md：`scratch-ja-fanout-A/export-textmd-fanout.py en`（与 core 同法：逐页 SVG `<text>` 逐行导出，P8 印刷 Answers 附录随 P8 SVG 自动带入）。

## 3. 门禁（全部重跑，全部达标）

**fill-sync（2026-12-06）core-ja 填数同步后全量重渲染 + 全部机械门禁重跑，ALL PASS（日志 `scratch-ja-sync-dec06/render-en.log`、`gates-en.log`）；下表产物 SHA 已更新为 fill-sync 新值，门禁指标更新见各行。**

**M1-fix（2026-12-06）12月1日発表/M-1準決勝の未来形→過去形（core-ja 修 + 全版同步，含 trend box :76 `31組が挑んだ`、P1 练习题干 Q1/Q3/Q7 及 P7 フレーズ #1 引句 + 各版母语 gloss/注记时制同步；答案键不变）后全量重渲染 + 全部机械门禁重跑，ALL PASS（日志 `scratch-ja-m1-fix-dec06/render-en.log`、`gates-en.log`）；下表产物 SHA 已更新为 M1-fix 新值。**

| 指标 | 结果 |
|---|---|
| run.py TOTAL 150（A2 48 / B1 75 / B2 27；页 10/18/18/18/18/18/12/38；范文 175 字） | TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE |
| freeze repro（clean dir 重跑 run.py，8 SVG sha256） | 8/8 |
| freeze diff vs core（CJK added / removed） | added CJK 14 字（U+3000 ×11、語 ×1、ま ×1、す ×1，皆可解释，见 §5）；CJK 总量 core 13313 → edition 10844（removed 全是中文讲解层；填数后核心 CJK 13073→13313）；Latin added 414（讲解层英文 + 家具；填数删 P7 B1 桥接 gloss 行 + 提名解释句，417→414） |
| p8.py extract 150/150 | 150/150（parse: lines） |
| p8.py compare vs core | CLEAN，keydiff [137, 138, 139, 140]（E 节翻译题，预期；与 W49 一致） |
| 单选键分布（51 三选 + 13 二选） | 64 个单字母键 A24/B23/C17 = 三选 A17/B17/C17 + 二选 A7/B6，未回退 |
| occlusion_audit.py（阳性对照先过；--core 比对） | 0 flags；core 0 flags；NEW vs core 0 |
| boxtitle_check.py | 0 DEFECT |
| spill_sweep.py | 0 SPILL，123 OBSERVE（36 盒；fill-sync 重跑；修前 1 SPILL 见 §4） |
| web PDF 文字层（pdftotext 字节 print = web，> 0；web < 7MB） | print = web = 50827 字节；web 2,383,890 字节 < 7MB（fill-sync 重测；三模式 default/-layout/-raw 均逐字节一致：50827 / 101562 / 49836；Q51：50078 / 100529 / 49115；fix1：50073 / 100532 / 49103） |
| print/web 文字逐位比对（PyMuPDF 位置排序） | 8/8 页 multiset equal（每页字符数 print=web，总 27721） |
| P8 答案区最小字号 | 9.98 pt（≈ 核心实测 9.975 pt；≥ 9.75 pt 门） |
| P8 level-chip 计数 vs core | A2 9 / B1 24 / B2 2，两边一致 |
| §1.1 SVG 审计 | off-palette 0、无金色、无描边页框、VOL.7 10 处（= core）、纸色 #fbfaf6 在位、页脚无「·」 |
| print PDF SHA-256 / 字节 | `7a9055cccfa7b06d17463b10b448f5dab2eec0f7970e30c896e7e3935bd35086` / 19,426,976（M1-fix 重渲染，2026-12-06；旧 `7ec33e35…` / 19,813,836） |
| web PDF SHA-256 / 字节 | `102c3746d737c9f7f4b79ea6dea757038bfb214a8b2a5531d1b0865c00cd9968` / 2,360,445（M1-fix 重渲染；旧 `0e683156…` / 2,383,890） |
| text.md | `2026-w50-ja-en.text.md`，53,100 字节、3987 行，SHA-256 `8518f5eb99b2a32424e82cd34687146a11fab1404b64ef04a6fd4f4fd7aaad22`（M1-fix 重导出；旧 `bb388bec…` / 53,056），含 P8 Answers 附录（1–150 全） |

## 4. 修复记录

- P2 词汇盒溢出（门禁首轮 spill_sweep 发现，唯一 1 SPILL）：宝くじ gloss `A lottery where matching numbers wins money`（414.4px）在 19pt 下折成两行，第二行 `money` 基线 y=1776.8，超出盒底 1768（+8.76px），目视确认会跨出浅底盒。修法：缩短 gloss 为 `A lottery: match the numbers, win money`（363.4px，单行，`svglib.wrap` 实测 1 行；语义不变）。同条 de/fr 译文亦超长（de 415.5px、fr 452.0px），已同步改短写进 `translations.json` + `translations_ja.py`（de `Ein Los: passende Zahlen bringen Geld` 342.2px；fr `Un billet: les bons numéros font gagner` 344.1px；es `Un boleto que paga si aciertas los números` 371.4px 本就单行，不动），供 de/fr/es 各版 apply 时直接用。修后重跑 run.py + freeze diff + p8 compare + spill_sweep：spill 0，freeze diff 仅该一处 Latin 串变化（417 vs 修前 418），其余全同。

## 5. 校对记录

- 自校（2026-12-01）：8 页渲染图逐页目视（最终渲染），无溢出、重叠、压页脚；P2 四个词汇盒逐盒核对，宝くじ gloss 单行入盒；P8 答案 1–150 与题面逐页分组一致（p8 compare CLEAN）。
- freeze diff 裁定：新增 CJK 14 字皆可解释——U+3000 ×11 为页脚/刊头全角分隔符与日文栏目名残留；語 ×1（P1 `流行語`，英文注中引用的日文词）；ま/す ×1（P7 `Pattern: please post it by … .` 句式示例中的 `ます` 形引用）。无新增中文讲解残留（verify-only 0 问题）。
- 渲染锁：`render.lock.d` 协议取锁（noclobber，5 秒轮询），渲染 + webpdf 后释放；webpdf 的 TMPDIR 设在 workspace scratch，未用 /tmp。
- **fix1（2026-12-02，F1「6戦の合計点」→「2戦の合計点」，详见 FIX1-LOG.md）**：三处源码改动（`content56.py:155` P6 定义框、`content8.py:80` P8 F 组选项 a、`content8.py:85` 答案 143 注）由上一任 fix1 员 07:42 落地，本轮接续核验无缺失后取锁全量重渲染（取锁 10:13:04Z、释放 10:14:37Z）并重跑全部机械门禁，全绿：freeze baseline 8/8、freeze diff 对定稿后核心 Latin 417（F1 碎片消除）、p8 compare CLEAN（keydiff [137–140] 预期）、occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL、verify_fanout problems=0、pdftotext 三模式 print=web 逐字节一致、P8 最小字号 9.975 pt。三产物新 SHA 见 §3。修完 ≠ 定稿，须另起一整轮全量校对。
- **Q51 同步（2026-12-05，core-ja FIX4「千葉百音は何位ですか。」→「NHK杯で、千葉百音は何位ですか。」）**：仅 `content34.py:200` 一处源码改动，与 core-ja `:200` 逐字节一致，答案键仍为 A；取锁 21:16:02Z、释放 21:21:16Z（等锁约 3.5 分钟，1 秒轮询；内存取锁后 1752MB），全量重渲染（run.py TOTAL 150、render.py、webpdf.py、.text.md 重导）+ 全部机械门禁重跑，全绿：freeze baseline 8/8、freeze diff 对核心 CJK 14 / Latin 417（与 fix1 一致）、p8 extract 150/150、p8 compare CLEAN（keydiff [137–140] 预期；自比对 []）、occlusion 0 flags、boxtitle 0 DEFECT（44 titles / 520 body lines）、spill 0 SPILL（36 boxes / 128 OBSERVE）、sweep 0 flags、wrap-check 179 选项 + 48 match rights 全过、verify_fanout problems=0、pdftotext 三模式 print=web 逐字节一致（50078 / 100529 / 49115）、P8 最小字号 9.975 pt；Q51 新题干五层验证（源码/SVG/print PDF/web PDF/.text.md）各 ×1、旧题干 ×0，键 A；P4 卡面目检通过（新题干单行完整、选项齐整、无溢出）。三产物新 SHA 见 §3。本版此前无 svg/cards/PDF 在盘（fix1 产物已按本地清理规矩清掉），本次为重建后首次全量产物。修完 ≠ 定稿，须另起一整轮全量校对。详见 `scratch-ja-a-sync-q51/SYNC-LOG.md`。
- **fill-sync（2026-12-06，core-ja 填数同步：流行語大賞/三省堂新語/M-1 準決勝/J1 第18節/FNS 第1夜）**：仅 5 个 content 文件同步（`sync_ja.py` 分级 fan-out，`backups/en/` 留底，diff 见 `scratch-ja-sync-dec06/diffs/en.diff`）；同步覆写了 fix1 的 1 处（`the total points from 2 events a` → `the total points from 2 matches a`，content8.py:85），已重贴并 grep 核验（源码 + SVG + 渲染文字层各 ×1，旧串 `2 events` ×0；TR 的 en 值仍为 `2 events`，未写回——后人再 fan-out 会再覆写，见 `scratch-ja-sync-dec06/SYNC-LOG.md`）。全量重渲染（取锁 14:09:37Z、释放 14:12:26Z；等锁约 50 分钟——与 ko-fix6 agent 共用同一把锁 + 全系统 free 内存长期 <500MB；取锁时 free 631MB）+ 全部机械门禁重跑，全绿：freeze baseline 8/8、freeze diff 对填数后核心 CJK 14 / Latin 414（填数删 P7 B1 桥接 gloss 行 + 提名解释句，417→414）、p8 extract 150/150、p8 compare vs 核心 CLEAN（keydiff [137–140] 预期；自比对 []）、occlusion 0 flags、boxtitle 0 DEFECT（44 titles / 526 body lines）、spill 0 SPILL（36 boxes / 123 OBSERVE）、sweep 0 flags、wrap-check R4 0 remaining（28/28）、verify_fanout problems=0、pdftotext 三模式 print=web 逐字节一致（50827 / 101562 / 49836）、P8 最小字号 9.975 pt；fill 十串五层验证（源码/SVG/print PDF/-raw 文字层/.text.md）全在位，TO-FILL 仅剩 2 处（Slot 6 冬奖平均额、M-1 敗者復活）。三产物新 SHA 见 §3。注：中途一次运行环境重启（约 14:04Z）杀死了首任 en 渲染驱动（仅在等锁阶段，未取锁、未渲染、无残留影响），已重起驱动完成。修完 ≠ 定稿，须另起一整轮全量校对。详见 `scratch-ja-sync-dec06/SYNC-LOG.md`。

- **M1-fix（2026-12-06，见 `scratch-ja-m1-fix-dec06/M1-FIX-LOG.md`）**：core-ja 修 12 处 + trend box :76（`31組が挑む`→`31組が挑んだ`）后同步本版：日文 13 处逐字同步 + 母语层时制同步（P7 フレーズ #1 gloss、P1 练习 Q1/Q3/Q7 注记，仅时制动词有变化者改；无时制片段/中文层不动）；答案键不变；12月10日/12月14日未来形、content56.py:96（98 馆）等均不动。全量重渲染（取锁 00:19:14Z、释放 00:20:06Z）+ 全部机械门禁重跑，全绿：freeze 8/8, freeze diff CJK 14/Latin 414, p8 150/150 CLEAN keydiff [137-140], occlusion 0, boxtitle 0 DEFECT, spill 0 SPILL, sweep 0, verify-only 0, verify-fill 0, pdftotext 3-mode print=web；三产物新 SHA 见 §3。修完 ≠ 定稿，须另起一整轮全量校对。

## 6. 复现构建

```sh
cd production/2026-w50/2026-w50-ja-en
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/ (TOTAL 150)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # -> cards/*.png + Lucerna-VOL7-JA-EN.pdf（须取渲染锁）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL7-JA-EN-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-A/export-textmd-fanout.py en
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-A/gates_post_ja.py en
```

## 7. 校对记录（round3，2026-12-05）

- **结论：定稿（零问题）**。Q51 同步后独立全量校对（round3），详见 `proofread-round3.md`。
- Q51 五层验证：源码 / SVG / print PDF / web PDF / `.text.md` 新题干「NHK杯で、千葉百音は何位ですか。」各 ×1、旧题干（无前缀）各 ×0，键 A；P4 卡面目检通过（题干单行完整、选项齐整、无溢出）。
- 150 题逐题重推全过（TOTAL 150；单选键 A24/B23/C17；注册表 vs P8 印出键 149/149 一致，Q150 为预期开放题差异；H 范文重数 175 字）；21 个日期 `date -d` 全符；事实逐项联网新鲜复核全符。
- 机械门禁全部重跑全绿：freeze baseline 8/8、freeze diff CJK 14 / Latin 417、p8 extract 150/150、p8 compare CLEAN（keydiff [137–140] 为 E 节翻译题预期英译差，已裁定正确；自比对 []）、occlusion 0 flags（core 0，NEW vs core 0）、boxtitle 0 DEFECT（44 titles / 520 body lines）、spill 0 SPILL（36 boxes / 128 OBSERVE）、sweep 0 flags、wrap-check 179 选项 + 48 match rights 全过、verify_fanout problems=0、pdftotext 三模式 print=web 逐字节一致（50078 / 100529 / 49115）、P8 最小字号 9.975 pt；8 版卡面逐版目检全过。
- TO-FILL 6 处按设计留空（P1 流行語大賞/P1 三省堂/P5 M-1 结果/P4 J1 第18節/P3 FNS 第1夜/P2 ボーナス平均額），非问题。
- 三产物（Q51 同步后，实测）：
  - print `Lucerna-VOL7-JA-EN.pdf`：19,410,693 字节，SHA-256 `d71522776e69cf17934818dc5200fbdc2f6e5a76076c88745b447a89bb12f033`
  - web `Lucerna-VOL7-JA-EN-web.pdf`：2,317,570 字节，SHA-256 `4723157759f2c1d661aa413180713ed120516bf60f293b2c838dfb42ce0f7836`
  - text `2026-w50-ja-en.text.md`：52,352 字节、3990 行，SHA-256 `ed88d4a9969c7a46eebd641341d383c8a7de63acac9be917c02029ac6b01a54c`
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-en-round3-q51/`（`gates-en3.log` 等全部证据）。本轮未 commit、未 push、未跑 `node lint.mjs --write`、未手改 index.json、未跑 insert.py、未发 Discord。
