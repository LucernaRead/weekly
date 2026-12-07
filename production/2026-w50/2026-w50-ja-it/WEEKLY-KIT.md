# WEEKLY-KIT.md — W50 Japanese (ja) fan-out, Italian reader edition (ja-it)

## 1. 来源与定稿状态

- 目标语：日语（ja），VOL.7，2026年12月7日（月）〜12月13日（日）。
- 来源核心：`production/2026-w50/core-ja/`（ja-zh-cn，核心已定稿，round4 全量校对零问题，填数前）。
- 核心成品 SHA-256（动工前已验）：
  - print `Lucerna-VOL7.pdf`: `b14f191b813fcf86574525015ab4d1a66045f007175be72f909e11f81e4001bb`（19,560,702 字节）
  - web `Lucerna-VOL7-web.pdf`: `9dd572c7b9aa7e9503667d864c22c4890707442fc4ec06b182b023ec106ac60b`（2,548,666 字节）
  - text.md `2026-w50-ja-zh-cn.text.md`: `51e559ecbdc33e97f1984d90c02ecc17bed59a3e50b9dd5e7907044aeda0956f`（51,245 字节、4638 行）
- 本版：`production/2026-w50/2026-w50-ja-it/`。

## 2. 机制（学 W49 ja-en 先例，B 组）

- 整棵复制 core-ja（排除 svg/、cards/、__pycache__、WEEKLY-KIT.md、ABSTRACT.txt、PDF、text.md；SVG 由构建重跑生成）。
- 目标语日文正文、标题、题干、答案、答案键全部冻结；只换讲解层（简体中文 → 意大利语原生重写）。
- 替换工具：`scratch-ja-fanout-B/apply_fanout_ja.py`（AST 位置精确替换，非全局 str.replace；冻结角色 level/key/body/lefts/rights/keys/title/byline/caption/box-item 永不碰）。apply：replaced=468，missing-role-literals=253（冻结日文正文/家具等不在译表内，预期），problems=0；verify-only 复核（`verify_fanout_ja.py it`）0 问题：无残留中文讲解串、冻结角色逐字节一致、角色序列 1:1。
- 家具（以 W49 ja-en 出版版为准，VOL.6→VOL.7）：页脚 `Lucerna　SETTIMANALE GIAPPONESE VOL.7　TESTI IN GIAPPONESE　SPIEGAZIONI IN ITALIANO`；页码行 `Pagina {n} di 8`；gloss 前缀 `Nota — `；P8 分隔符 `— Pagina {N} —`；PDF 名 `Lucerna-VOL7-JA-IT.pdf` / `Lucerna-VOL7-JA-IT-web.pdf`。
- ABSTRACT.txt：意大利语原生一段，单行、无 ASCII 双引号。
- .text.md：`scratch-ja-fanout-B/export-textmd-fanout.py it`（与 core 同法：逐页 SVG `<text>` 逐行导出，P8 印刷 Answers 附录随 P8 SVG 自动带入）。

## 3. 门禁（全部重跑，全部达标）

**fill-sync（2026-12-06）core-ja 填数同步后全量重渲染 + 全部机械门禁重跑，ALL PASS（日志 `scratch-ja-sync-dec06/render-it.log`、`gates-it.log`）；下表产物 SHA 已更新为 fill-sync 新值，门禁指标更新见各行。**

**M1-fix（2026-12-06）12月1日発表/M-1準決勝の未来形→過去形（core-ja 修 + 全版同步，含 trend box :76 `31組が挑んだ`、P1 练习题干 Q1/Q3/Q7 及 P7 フレーズ #1 引句 + 各版母语 gloss/注记时制同步；答案键不变）后全量重渲染 + 全部机械门禁重跑，ALL PASS（日志 `scratch-ja-m1-fix-dec06/render-it.log`、`gates-it.log`）；下表产物 SHA 已更新为 M1-fix 新值。**

| 指标 | 结果 |
|---|---|
| run.py TOTAL 150（A2 48 / B1 75 / B2 27；页 10/18/18/18/18/18/12/38；范文 175 字） | TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE |
| freeze repro（clean dir 重跑 run.py，8 SVG sha256） | 8/8 |
| freeze diff vs core（CJK added / removed） | added CJK 27 字（fill-sync 后实测；P3 14 字含 fix2 紅白句 13 字 + U+3000 ×1，见 §5）；CJK 总量 core 13313 → edition 10855（removed 全是中文讲解层；填数后核心 CJK 13073→13313）；Latin added 422（讲解层意大利文 + 家具；填数删 P7 B1 桥接 gloss 行 + 提名解释句，425→422） |
| p8.py extract 150/150 | 150/150（parse: lines） |
| p8.py compare vs core | CLEAN，keydiff [137, 138, 139, 140]（E 节翻译题，预期；与 W49 一致） |
| 单选键分布（51 三选 + 13 二选） | 64 个单字母键 A24/B23/C17 = 三选 A17/B17/C17 + 二选 A7/B6，未回退 |
| occlusion_audit.py（阳性对照先过；--core 比对） | 0 flags；core 0 flags；NEW vs core 0 |
| boxtitle_check.py | 0 DEFECT |
| spill_sweep.py | 0 SPILL，123 OBSERVE（36 盒；fill-sync 重跑） |
| web PDF 文字层（pdftotext 字节 print = web，> 0；web < 7MB） | print = web = 51,818 字节（default）；-layout 103,647 字节；-raw 50,848 字节；web 2,386,095 字节 < 7MB（fill-sync 重渲后） |
| print/web 文字逐位比对（PyMuPDF 位置排序） | 8/8 页 multiset equal（每页字符数 print=web，总 28632） |
| P8 答案区最小字号 | 9.975 pt（786 spans，0 个低于 9.75 pt；fill-sync 重测） |
| P8 level-chip 计数 vs core | A2 9 / B1 24 / B2 2，两边一致 |
| §1.1 SVG 审计 | off-palette 0、无金色、无描边页框、VOL.7 10 处（= core）、纸色 #fbfaf6 在位、页脚无「·」 |
| print PDF SHA-256 / 字节 | `e77ec4a280933b8ae59c14b7cafc8f57227d202e9325fa8bbdab9747c4c327a8` / 19,429,744（M1-fix 重渲染，2026-12-06；旧 `9e9974dd…` / 19,816,613） |
| web PDF SHA-256 / 字节 | `177e7069e147f6a05c5718cccfcea2cb642c6ff450ce637d4b8aaa854293d7ef` / 2,362,718（M1-fix 重渲染；旧 `52c7ee92…` / 2,386,095） |
| text.md | `2026-w50-ja-it.text.md`，54,123 字节、4000 行，SHA-256 `e9f85e6778a0e3a606c30581cd373761891e441e1ba9beefacf8673956ba219e`（M1-fix 重导出；旧 `ddd5328f…` / 54,078），含 P8 Answers 附录（1–150 全） |
| ABSTRACT.txt | 403 字节，SHA-256 `260deef8c51e40552b32d71ff11f14ede524050d49e02080fc978c5a8ef48cac` |

## 4. 修复记录

- P7 读者来信超长（首轮 P7 col3 末 1826.58，teaser 末 2586.58，仅超页脚线 9.4px）：`fix_it_p7.py`——来信 4 行→3 行（`Una lettera d’esempio. Non sono arrivate lettere né componimenti; entrambi nel VOL.8.` → `Una lettera d’esempio. Non sono arrivate lettere né temi; tutto nel VOL.8.`）。同改写进 `translations.json` + `translations_ja.py` + `it_values.json`（it 值）。
- P8 搭配题指令与「例：」重叠（occlusion 首轮 1 TEXTX：`Abbina le parole ai significati` 261.3px 自 x=1185 起越过 col 3，与 col 4 的 `例：` 墨迹重叠 6.8×13.5px）：`fix_it_p8.py` 缩短为 `Abbina parola e significato`（240px，末端 x=1425，空 14.5px）。复跑 occlusion 0 flags。
- P1 数字盒标题超框（boxtitle 首轮 1 DEFECT：`数字で見る今週　La settimana in cifre` 右超 +10.5px）：同 `fix_it_p8.py` 缩短为 `数字で見る今週　Settimana in cifre`。复跑 0 DEFECT。
- 本版 run.py 自首轮即 0 FLOW OVERFLOW；每次修复后均重跑 run.py + freeze diff + p8 compare + occlusion + boxtitle，全绿后重渲染。
- **fix1（2026-12-02，round1 F1 + M3；F2 未改，详见 `FIX1-LOG.md`）**：F1——`content56.py:155`、`content8.py:80` 的 `6戦の合計点` → `2戦の合計点`，`content8.py:85` 答案注释 `6 gare` → `2 gare`（Q143 key 不变）；M3——`content12.py:183` 日比谷句删 `（3面）`；F2 六处一字未改（ISU 官方时间表核实：现场展演确为 12月12日夜，13日仅场外会议与录播）。续作员 21:32–21:34 全量重渲染（run.py → render.py → webpdf.py → .text.md），门禁全量重跑 ALL PASS（freeze 8/8、p8 compare CLEAN、occlusion 0、boxtitle 0、spill 0、print/web 文字一致、P8 最小字号 9.98pt），8 卡逐页目检通过；三产物 SHA/大小见 §3（fix1 后值）。未定稿，待 round2 校对。
- **fix2（2026-12-02，round2 P-1 + P-2，详见 `FIX2-LOG.md`）**：P-1 定夺 220.84（ISU 官网 2026-12-02 22:08 新鲜抓取 "totaled 220.84 points"；219.02 系自由滑现场播报后被 ISU 更正的旧数，SP 75.31 + 更正后自由滑 145.53 = 220.84），P4 两处 220.84 不动，Q50 选项 B「219.02点」保留为合法干扰项、key C=305.31 不动；P-2 修 `content34.py:21` 紅白段末补「12月31日（木よう日）に放送されます。」（2026-12-31 确为木曜日）。22:10–22:27 全量重渲染，收尾员 2026-12-04 核验：三产物 SHA 与任务书给定值一致（§3 fix2 值）、P-2 新句源码/SVG/print/web/.text.md 五层在位、.text.md 3997→4002 行（+5 行，仅新句）、门禁全量重跑 13/13 ALL PASS、8 卡逐页目检通过。修完 ≠ 定稿，未定稿，待 round3 复核。

## 5. 校对记录

- 自校（2026-12-01）：8 页渲染图逐页目视（最终渲染），无溢出、重叠、压页脚；P8 答案 1–150 与题面逐页分组一致（p8 compare CLEAN）。
- freeze diff 裁定：新增 CJK 13 字皆可解释——U+3000 ×10 为页脚/刊头全角分隔符与日文栏目名残留；語 ×1（P1 `流行語`，意大利文注中引用的日文词）；ま/す ×1（P7 `Pattern: please post it by … .` 句式示例中的 `ます` 形引用）。无新增中文讲解残留（verify-only 0 问题）。
- 渲染锁：`render.lock.d` 协议取锁（noclobber，5 秒轮询），渲染 + webpdf 后释放；webpdf 的 TMPDIR 设在 workspace scratch，未用 /tmp。
- **Q51 同步（2026-12-05，A-group 同步员）**：core-ja FIX4 题干 `NHK杯で、千葉百音は何位ですか。`（键 A）同步入本版——仅改 `content34.py:200` 一处，改后与 core-ja `:200` 逐字节一致，改前已备份。等锁约 1.5 分钟（锁主 `ru-fanout-A-fix2`），22:08:37Z 取锁，内存 1011MB，run.py TOTAL 150 → render.py → webpdf.py（2,319,883 字节）→ .text.md（53,379 字节、4002 行），22:16:20Z 释放锁。门禁全量重跑 ALL PASS（freeze 8/8；freeze diff vs core CJK 26 / Latin 425；freeze diff vs fix2 前快照仅 P4 变化（+2/−2，新增 CJK 杯/、/で、Latin NHK ×1）；p8 150/150，vs core CLEAN [137–140]，vs 前快照 CLEAN []，自比对 CLEAN []；occlusion 0；boxtitle 0 DEFECT；spill 0 SPILL；wrap-check 179+48 全过；pdftotext 三模式 print = web 逐字节一致；P8 最小字号 9.975 pt；Q51 五层验证 PASS；P4 卡面目检通过）。三产物 SHA/大小见 §3（Q51 后值）。
- freeze diff 数字订正：§3 原记 added CJK 13 字与实测不符——当前版与 fix2 前快照分别对 core 实测均为 26 字（Latin 425 不变）。多出的 13 字在 P3（`月`/`（`/`よ`/`う`/`）`/`す`/`ま`/`放`/`送` 等，为本版 P3 既有日文串，fix2 前快照中已有，非 Q51 引入）；§5 原“13 字皆可解释”的分解（U+3000 ×10、語 ×1、ま/す ×1）只覆盖了其中一部分，其余新增 CJK 亦为本版既有日文内容，无中文讲解残留（verify-only 0 问题）。
- **fill-sync（2026-12-06，core-ja 填数同步：流行語大賞/三省堂新語/M-1 準決勝/J1 第18節/FNS 第1夜）**：仅 5 个 content 文件同步（`sync_ja.py` 分级 fan-out，`backups/it/` 留底，diff 见 `scratch-ja-sync-dec06/diffs/it.diff`）；fan-out 覆写了两处版别修复，均已在同步内容上重贴并逐层核验：fix1 M3 日比谷句 `（3面）` 再删（content12.py:181；另两处 `（3面）`（:122 图注、:136 简讯）为合法引用，源码保留，P1 SVG 合并文本层 ×2 在位）；fix2 P-2 紅白段末句「12月31日（木よう日）に放送されます。」（content34.py:20）源码/SVG（p3 合并文本层 ×1）/print PDF（换行去重后 raw ×1）/web PDF（×1）/.text.md（折行片段 1074–1080 行）五层在位。P2 SVG 合并文本层 `（3面）` ×0，日比谷句尾「11月12日から始まっています。」在位。全量重渲染（取锁 14:27:29Z、释放 14:29:53Z；等锁 0 秒，取锁时 free 881MB）+ 全部机械门禁重跑，全绿：freeze baseline 8/8、freeze diff 对填数后核心 CJK 27 / Latin 422（26→27：填数内容多 1 个 U+3000；P3 14 字 = fix2 紅白句 13 字 + U+3000 ×1）、p8 extract 150/150、p8 compare vs 核心 CLEAN（keydiff [137–140] 预期；自比对 []）、occlusion 0 flags、boxtitle 0 DEFECT（44 titles / 528 body lines）、spill 0 SPILL（36 boxes / 123 OBSERVE）、sweep 0 flags、wrap-check R4 0 remaining（28/28）、verify_fanout problems=0、pdftotext 三模式 print=web 逐字节一致（51818 / 103647 / 50848）、P8 最小字号 9.975 pt（786 spans）；fill 十串五层验证全在位，TO-FILL 仅剩 2 处（Slot 6 冬奖平均额、M-1 敗者復活）。三产物新 SHA 见 §3。修完 ≠ 定稿，须另起一整轮全量校对。详见 `scratch-ja-sync-dec06/SYNC-LOG.md`。

- **M1-fix（2026-12-06，见 `scratch-ja-m1-fix-dec06/M1-FIX-LOG.md`）**：core-ja 修 12 处 + trend box :76（`31組が挑む`→`31組が挑んだ`）后同步本版：日文 13 处逐字同步 + 母语层时制同步（P7 フレーズ #1 gloss、P1 练习 Q1/Q3/Q7 注记，仅时制动词有变化者改；无时制片段/中文层不动）；答案键不变；12月10日/12月14日未来形、content56.py:96（98 馆）等均不动。全量重渲染（取锁 07:58:52Z、释放 08:00:13Z）+ 全部机械门禁重跑，全绿：freeze 8/8, freeze diff CJK 27/Latin 422, p8 150/150 CLEAN keydiff [137-140], occlusion 0, boxtitle 0 DEFECT, spill 0 SPILL, sweep 0, verify-only 0, verify-fill 0, pdftotext 3-mode print=web；三产物新 SHA 见 §3。修完 ≠ 定稿，须另起一整轮全量校对。

## 6. 复现构建

```sh
cd production/2026-w50/2026-w50-ja-it
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/ (TOTAL 150)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # -> cards/*.png + Lucerna-VOL7-JA-IT.pdf（须取渲染锁）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL7-JA-IT-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-B/export-textmd-fanout.py it
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-B/gates_post_ja.py it
```

## 7. 校对 round4（2026-12-05，Q51 同步后全量重校）

- **结论：定稿（零问题）**（报告 `proofread-round4.md`）。Q51 同步五层验证全过：源码/SVG/print PDF/web PDF/`.text.md` 新题干「NHK杯で、千葉百音は何位ですか。」各 ×1、旧题干「千葉百音は何位ですか。」各 ×0，键 A；150 题逐题重推全过；外部事实本轮新鲜核实无反证；门禁 13/13 全绿（freeze_repro 8/8、p8 150/150、CLEAN keydiff [137–140] 预期、occlusion 0、boxtitle 0、spill 0、print/web 文字逐位 8/8 一致、P8 最小字号 9.98pt）；`verify_fanout_ja.py it` problems=0；P4 卡面目检通过；TO-FILL 6 处占位完好。
- 三产物（Q51 同步重渲后，2026-12-05 22:11–22:14 UTC；本轮首尾两次实测一致）：
  - print `Lucerna-VOL7-JA-IT.pdf`：19,413,594 B，SHA-256 `9c4333aba1ebd5f839209b7a7bd2cc6a202e61a796118b652ab8e05610dae0df`
  - web `Lucerna-VOL7-JA-IT-web.pdf`：2,319,883 B，SHA-256 `b109f77fcf4cc3b8ee18441c244cc14857067c7ac07188ecb00c9b47b184b8eb`
  - `.text.md` `2026-w50-ja-it.text.md`：53,379 B、4002 行，SHA-256 `8174aa4de60223ee3d4dc84bd4e0a7a768c11b3fa5e3adac863cc5e5b068362c`
- 观察（非问题）：O-2 FNS 18:30–19:00「関東ローカル」与 Wikipedia 脚注冲突，无题目考查，不触发修版；O-1 冬歇 12月19日与 P6 数字句沿用先前裁定，非缺陷。
