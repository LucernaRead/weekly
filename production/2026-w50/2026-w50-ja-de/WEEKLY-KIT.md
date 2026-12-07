# WEEKLY-KIT.md — W50 Japanese (ja) fan-out, German reader edition (ja-de)

## 1. 来源与定稿状态

- 目标语：日语（ja），VOL.7，2026年12月7日（月）〜12月13日（日）。
- 来源核心：`production/2026-w50/core-ja/`（ja-zh-cn，核心已定稿，round4 全量校对零问题，填数前）。
- 核心成品 SHA-256（动工前已验，收尾复核一致）：
  - print `Lucerna-VOL7.pdf`: `b14f191b813fcf86574525015ab4d1a66045f007175be72f909e11f81e4001bb`（19,560,702 字节）
  - web `Lucerna-VOL7-web.pdf`: `9dd572c7b9aa7e9503667d864c22c4890707442fc4ec06b182b023ec106ac60b`（2,548,666 字节）
  - text.md `2026-w50-ja-zh-cn.text.md`: `51e559ecbdc33e97f1984d90c02ecc17bed59a3e50b9dd5e7907044aeda0956f`（51,245 字节、4638 行）
- 本版：`production/2026-w50/2026-w50-ja-de/`。

## 2. 机制（学 W49 ja-de 先例，与 ja-en 同批）

- 整棵复制 core-ja（排除 svg/、cards/、__pycache__、WEEKLY-KIT.md、ABSTRACT.txt、PDF、text.md；SVG 由构建重跑生成）。
- 目标语日文正文、标题、题干、答案、答案键全部冻结；只换讲解层（简体中文 → 德语原生重写）。
- 替换工具：`scratch-ja-fanout-A/apply_fanout_ja.py`（AST 位置精确替换，非全局 str.replace；冻结角色 level/key/body/lefts/rights/keys/title/byline/caption/box-item 永不碰）。de 替换结果：replaced=468、missing-role-literals=253（冻结日文原文，预期）、problems=0；verify-only 复核（`verify_fanout_ja.py de`，收尾重跑）0 问题：无残留 TR 源串、冻结角色逐字节一致、角色序列 1:1。
- 家具（以 W49 ja-de 出版版为准，VOL.6→VOL.7；以下为成品 SVG 实测值）：页脚 `Lucerna　JAPANISCHE WOCHENZEITUNG VOL.7　Japanischer Text　Deutsche Erklärungen`；页码行 `Seite {n} von 8`；gloss 前缀 `Anm. — `；P8 分隔符 `— Seite {n} —`；PDF 名 `Lucerna-VOL7-JA-DE.pdf` / `Lucerna-VOL7-JA-DE-web.pdf`。
- 注意：`tools/tables.py furniture de --target ja` 给出 gloss 前缀 `HINWEIS　`、P8 分隔符 `— SEITE {n} —`，与成品 SVG 实测（`Anm. — ` / `— Seite {n} —`）不符。成品沿用 W49 ja-de 已出版家具，未改 tables.py；差异记在此处，供后续核对 tables.py 时参考。
- ABSTRACT.txt：德语原生一段，单行、无 ASCII 双引号。
- .text.md：`scratch-ja-fanout-A/export-textmd-fanout.py de`（与 core 同法：逐页 SVG `<text>` 逐行导出，P8 印刷 Answers 附录随 P8 SVG 自动带入）。

## 3. 门禁（收尾独立重跑，全部达标）

最终渲染（17:24 print / 17:25 web）之后全部重跑，日志在 `scratch-ja-fanout-A/de-gates-final.log`、`de-freeze-final.log`、`de-verify-final.log`；门禁汇总 `gates/gates-ja-de.json`（ALL PASS）。17:12 的首轮门禁曾报 occlusion FAIL + boxtitle 2 DEFECT，见 §4。**fix1（2026-12-05）重渲染后全部门禁按 `scratch-ja-de-es-fix1/gates_fix1.py de` 重跑，ALL PASS（日志 `scratch-ja-de-es-fix1/gates-de/gates-fix1.log`）；下表产物 SHA 已更新为 fix1 新值，其余指标重跑后与原值一致。****fix2（2026-12-05）重渲染后全部门禁按 `scratch-ja-de-fix2/gates_fix2.py de` 重跑，ALL PASS（日志 `scratch-ja-de-fix2/gates-de/gates-fix2.log`）；下表产物 SHA 已更新为 fix2 新值，其余指标重跑后与原值一致（pdftotext 50,782→50,796，见 §4）。****fix3（2026-12-05）重渲染后全部门禁按 `scratch-ja-de-fix3/gates_fix3.py` 重跑，ALL PASS（日志 `scratch-ja-de-fix3/gates-de/gates-fix3.log`）；下表产物 SHA 已更新为 fix3 新值，其余指标重跑后与原值一致（pdftotext 50,796→50,801，见 §4）。****fill-sync（2026-12-06）core-ja 填数同步后全量重渲染 + 全部机械门禁重跑，ALL PASS（日志 `scratch-ja-sync-dec06/render-de.log`、`gates-de.log`）；下表产物 SHA 已更新为 fill-sync 新值，门禁指标更新见各行。**

**M1-fix（2026-12-06）12月1日発表/M-1準決勝の未来形→過去形（core-ja 修 + 全版同步，含 trend box :76 `31組が挑んだ`、P1 练习题干 Q1/Q3/Q7 及 P7 フレーズ #1 引句 + 各版母语 gloss/注记时制同步；答案键不变）后全量重渲染 + 全部机械门禁重跑，ALL PASS（日志 `scratch-ja-m1-fix-dec06/render-de.log`、`gates-de.log`）；下表产物 SHA 已更新为 M1-fix 新值。**

| 指标 | 结果 |
|---|---|
| run.py TOTAL 150（A2 48 / B1 75 / B2 27；页 10/18/18/18/18/18/12/38；范文 175 字） | TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE |
| 题型分布 | Ausfüllen 50、Auswahl 51、Zuordnen 12、Satz bilden 8、Richtig/Falsch 11、Lückentext 13、Übersetzen 4、Schreiben 1 |
| freeze repro（clean dir 重跑 run.py，8 SVG sha256） | 8/8 |
| freeze diff vs core（CJK added / removed） | added CJK 13 字（U+3000 ×10、語 ×1、ま ×1、す ×1，皆可解释，见 §5）；CJK 总量 core 13313 → edition 10841（removed 全是中文讲解层；填数后核心 CJK 13073→13313）；Latin added 408（讲解层德文 + 家具；填数删 P7 B1 桥接 gloss 行，少 2） |
| p8.py extract 150/150 | 150/150（parse: lines） |
| p8.py compare vs core | CLEAN，keydiff [137, 138, 139, 140]（E 节翻译题，预期；与 W49 一致） |
| 单选键分布（51 三选 + 13 二选） | 64 个单字母键 A24/B23/C17 = 三选 A17/B17/C17 + 二选 A7/B6，未回退 |
| occlusion_audit.py（阳性对照先过；--core 比对） | 0 flags；core 0 flags；NEW vs core 0 |
| boxtitle_check.py | 0 DEFECT |
| spill_sweep.py | 0 SPILL，124 OBSERVE（36 盒） |
| web PDF 文字层（pdftotext 字节 print = web，> 0；web < 7MB） | print = web = 51532 字节；web 2,394,658 字节 < 7MB |
| print/web 文字逐位比对（PyMuPDF 位置排序） | 8/8 页 multiset equal（每页字符数 print=web，总 28375） |
| P8 答案区最小字号 | 9.98 pt（≈ 核心实测 9.975 pt；≥ 9.75 pt 门） |
| P8 level-chip 计数 vs core | A2 9 / B1 24 / B2 2，两边一致 |
| §1.1 SVG 审计 | off-palette 0、无金色、无描边页框、VOL.7 10 处（= core）、纸色 #fbfaf6 在位、页脚无「·」 |
| print PDF SHA-256 / 字节 | `edc598e67e1330547cd973157365bc9f9a6de6d878fa59d6d7b3c4625e2fc36b` / 19,437,391（M1-fix 重渲染，2026-12-06；旧 `432dcb1b…` / 19,824,266） |
| web PDF SHA-256 / 字节 | `30481f4dba9c017a4cbbde87cf385fa2dd99b8f884746685339cfe5a6d5e966c` / 2,371,207（M1-fix 重渲染；旧 `bf4e9612…` / 2,394,658） |
| text.md | `2026-w50-ja-de.text.md`，53,784 字节、3974 行，SHA-256 `c2c6eedfc8bcac4b70e0cf4a57f777c7d486a926bfaf0835274eef7d22f64583`（M1-fix 重导出；旧 `7e49b44e…` / 53,742），含 P8 Answers 附录（1–150 全） |

## 4. 修复记录

- P7 首轮门禁失败（17:12 门禁汇总，`gates/gates-ja-de-1712-prefixed.json` 存档）：occlusion 15 NEW 旗标（TEXTX：P7 诊所 `'20'` 与 `Japanischer Text` 重叠 25.2×10.6px）+ boxtitle 2 DEFECT。修法（`scratch-ja-fanout-A/fix_de_p7.py`）：诊所德文释义 2 行→1 行（×2 处）、读者来信栏 6 行→3 行、两个框题缩短（`今週のフレーム　Satzmuster der Woche`→`Satzmuster`、`数字で見る今週　Die Woche in Zahlen`→`Woche in Zahlen`）。同串同步写进 `translations.json` + `translations_ja.py`（de 值）。修后重跑 run.py（`de-run3.log`）+ 全量重渲染（17:24/17:25）+ 全部门禁重跑：occlusion 0、boxtitle 0 DEFECT，其余门禁全绿。
- P2 词汇盒溢出修法沿用 en 轮：宝くじ gloss 缩短为 `Ein Los: passende Zahlen bringen Geld`（单行入盒），已在 apply 前写进 `translations.json` + `translations_ja.py`。
- **fix1（2026-12-05，见 `FIX1-LOG.md`）**：F1 三处 `6戦`→`2戦`（P6 框、P8 F-143 选项 a、P8 答案 143 德语简析）+ P7 德语三处（`Die Zeitangabe…` / `einwerfen` / `Monakis erster`）。全量重渲染（run.py TOTAL 150 零警告 → render.py → webpdf → 重导 .text.md，单锁等 1106 秒，内存 1425 MB）；新产物 print `d4a8f0e8…` / 19,421,062、web `f63d03f8…` / 2,328,278、text `66fbe47a…` / 53,007；门禁 `gates_fix1.py de` ALL PASS（freeze 8/8、p8 CLEAN keydiff [137–140]、occlusion/boxtitle/spill/sweep 0、print/web 文字 posdiff=0、P8 9.98pt、pdftotext print=web=50,782 且 `6戦`=0/`2戦`=2）；8 卡目检全过（P6 框、P8 143a、答案 143 均已目视确认 2戦）。修完未定稿，须重校。
- **fix2（2026-12-05，见 `FIX2-LOG.md`）**：proofread-round2 唯一问题 M1——P8 答案 139 片段句
  `Schlagwort-Nominierungen: 5. November.` → 完整句
  `Die Schlagwort-Nominierungen wurden am 5. November verkündet.`（仅 `content8.py:73` 一处，
  答案键不变）。全量重渲染（run.py TOTAL 150 零警告 → render.py → webpdf → 重导 .text.md，
  单锁等 137 秒，内存 1184 MB）；新产物 print `745fa797…` / 19,421,083、web `fd98825e…` /
  2,328,291、text `84f900c1…` / 53,031；门禁 `gates_fix2.py de` ALL PASS（freeze 8/8、仅 P8
  变更、p8 vs 核心 CLEAN keydiff [137–140]、vs fix1 前 CLEAN keydiff [139]、occlusion/boxtitle/
  spill/sweep 0、print/web 文字 posdiff=0、P8 9.98pt、pdftotext print=web=50,796）；8 卡目检全过
  （P8 答案 139 卡面已目视确认完整句；fix1 五处全部仍在位）。修完未定稿，须重校。
- **fix3（2026-12-05，见 `FIX3-LOG.md`）**：proofread-round3 唯一问题——P4 Q51 题干缺限定语
  `千葉百音は何位ですか。` → `NHK杯で、千葉百音は何位ですか。`（仅 `content34.py:200` 一处，
  答案键 A 不变；同页另有 GPファイナル成绩，易混）。全量重渲染（run.py TOTAL 150 零警告 →
  render.py → webpdf → 重导 .text.md，单锁等 2469 秒，取锁时 free 内存 527MB）；新产物 print
  `99731bd8…` / 19,421,074、web `27dbc8c4…` / 2,328,290、text `8af38838…` / 53,042；门禁
  `gates_fix3.py` ALL PASS（freeze 8/8、仅 P4 变更、p8 vs 核心 CLEAN keydiff [137–140]、vs fix2
  前 CLEAN keydiff []、occlusion/boxtitle/spill/sweep 0、print/web 文字 posdiff=0、P8 9.98pt、
  pdftotext print=web=50,801）；Q51 新题干五层（源码/SVG/print/web/.text.md）新 1 处、旧 0 处。
  修完未定稿，须重校。

## 5. 校对记录

- 自校（2026-12-01，收尾）：最终渲染的 8 页逐页目视（print PDF 100 DPI 渲染图，`scratch-ja-fanout-A/qc-de-png/p1–p8.png`），无溢出、重叠、压页脚；P7 修后重点复看：诊所 4 条德文释义皆单行、Satzmuster 例句单行、读者来信栏收进框内；P8 答案 1–150 与题面逐页分组一致（p8 compare CLEAN）。
- freeze diff 裁定：新增 CJK 13 字皆可解释——U+3000 ×10 为页脚/刊头全角分隔符与日文栏目名残留；語 ×1（P1 `流行語`，德文注中引用的日文词）；ま/す ×1（P7 `Pattern: please post it by … .` 句式示例中的 `ます` 形引用）。无新增中文讲解残留（verify-only 0 问题）。
- 渲染锁：`render.lock.d` 协议取锁（noclobber，5 秒轮询，50 次尝试后取到），渲染 + webpdf 后释放；webpdf 的 TMPDIR 设在 workspace scratch，未用 /tmp。
- fix3（2026-12-05）：P4 Q51 题干补 `NHK杯で、` 限定语后重渲染，门禁 `gates_fix3.py` ALL PASS（freeze 8/8、仅 P4 变更、p8 CLEAN、occlusion/boxtitle/spill 0、print/web 文字 posdiff=0、pdftotext print=web=50,801）；新题干五层核验新 1 处、旧 0 处。修完未定稿，须 round4 全量重校。
- round4（2026-12-05 23:22 UTC）：**定稿**，零 blocker。独立全量重校：门禁独立重跑全绿（freeze repro 8/8、TOTAL 150、0 警告；freeze diff vs fix2 快照仅 P4 变更；p8 extract 150/150，compare vs 核心 CLEAN keydiff [137–140] E 节预期；occlusion 0、boxtitle 0 DEFECT、spill 0；print/web 文字 8/8 posdiff=0 msdiff=0，pdftotext 均为 50,801 字节；P8 最小字号 9.98pt；单选键 A24/B23/C17）；150 题逐题重推全对；34 个日期 `date -d`（Asia/Tokyo）全对；范文实测 175 字；Q51 新题干五层核验新 1 处、旧 0 处，答案键 A 未变（round3 唯一问题 M1 已修复，选项唯一性成立）；8 版逐张目检干净；全部事实 2026-12-05 当日来源逐项复核一致；TO-FILL 6 处与核心一一对应；红线扫描 0 命中；德语层无中文残留；fix1/fix2 字符串全部回归在位。三产物 SHA（校对首末两次实测一致）：print `99731bd8…` / 19,421,074、web `27dbc8c4…` / 2,328,290、text `8af38838…` / 53,042。观察项 O1–O5 均为非阻挡（见 proofread-round4.md §三）。O1 协调员裁决（2026-12-05 23:2x UTC）：家具与 tables.py 不符（gloss 前缀 `Anm. — ` vs `HINWEIS　`、P8 分隔符 `— Seite {n} —` vs `— SEITE {n} —`）接受现状——成品沿用 W49 ja-de 已出版家具（KIT §2 已载明），家族内一致，改家具将与已出版 W49 版断裂；tables.py 侧留待后续核对时处理，不动产品、不重渲染、不重校，round4 定稿成立。
- **fill-sync（2026-12-06，core-ja 填数同步：流行語大賞/三省堂新語/M-1 準決勝/J1 第18節/FNS 第1夜）**：仅 5 个 content 文件同步（`sync_ja.py` 分级 fan-out，`backups/de/` 留底，diff 见 `scratch-ja-sync-dec06/diffs/de.diff`）；同步覆写了 fix1/fix2 的 4 处（`Monakis erster`、`Die Zeitangabe steht am Satzanfang.`、`einwerfen`、`Die Schlagwort-Nominierungen wurden am 5. November verkündet.`），已逐处重贴并 grep 核验（源码 + SVG + 渲染文字层各 ×1，旧串 ×0）。全量重渲染（取锁 13:14:21Z、释放 13:16:57Z，等锁约 2 小时 3 分——与 zh-tw/ko/nl/pt/ru 各家族同步 agent 共用同一把锁 + 全系统 free 内存长期 <500MB；取锁时 free 640MB）+ 全部机械门禁重跑，全绿：freeze baseline 8/8、freeze diff 对填数后核心 CJK 13 / Latin 408（填数删 P7 B1 桥接 gloss 行，Latin 410→408）、p8 extract 150/150、p8 compare vs 核心 CLEAN（keydiff [137–140] 预期；自比对 []）、occlusion 0 flags、boxtitle 0 DEFECT（44 titles / 522 body lines）、spill 0 SPILL（36 boxes / 124 OBSERVE）、sweep 0 flags、wrap-check R4 0 remaining、verify_fanout problems=0、pdftotext 三模式 print=web 逐字节一致（51532 / 100808 / 50531）、P8 最小字号 9.975 pt；fill 十串五层验证（源码/SVG/print PDF/-raw 文字层/.text.md）全在位，TO-FILL 仅剩 2 处（Slot 6 冬奖平均额、M-1 敗者復活）。三产物新 SHA 见 §3。注：首轮门禁 verify-fill 曾报 2 项（`あかり、信じてるからな`、`桑田佳祐さんの『神々の襷』と『人誑し』` 在默认模式 pdftotext 中被跨栏交错拆散）——内容本身无误（源码/SVG/.text.md 均在位，-raw 模式亦在位），系核查脚本取文本方式问题，已改 verify-fill.py 用 `-raw` 提取后全量门禁重跑，全绿。修完 ≠ 定稿，须另起一整轮全量校对。详见 `scratch-ja-sync-dec06/SYNC-LOG.md`。

- **M1-fix（2026-12-06，见 `scratch-ja-m1-fix-dec06/M1-FIX-LOG.md`）**：core-ja 修 12 处 + trend box :76（`31組が挑む`→`31組が挑んだ`）后同步本版：日文 13 处逐字同步 + 母语层时制同步（P7 フレーズ #1 gloss、P1 练习 Q1/Q3/Q7 注记，仅时制动词有变化者改；无时制片段/中文层不动）；答案键不变；12月10日/12月14日未来形、content56.py:96（98 馆）等均不动。全量重渲染（取锁 18:49:34Z、释放 18:51:03Z（等锁约 35 分钟，free 内存长期 <500MB；18:51:49Z 门禁初跑因 verify-fill.py 未拷入本 scratch 而 RC=2，补拷后单跑门禁全绿，无需重渲染））+ 全部机械门禁重跑，全绿：freeze 8/8、freeze diff vs core CJK U+3000×10/語×1/ま×1/す×1（= fill-sync 组成）/Latin 408、p8 extract 150/150、p8 compare vs core CLEAN keydiff [137–140]（E 节预期）、自比对 []、occlusion 0 flags、boxtitle 0 DEFECT（44 titles/522 body lines）、spill 0 SPILL（36 boxes/125 OBSERVE）、sweep 0 flags、wrap-check R4 0 remaining、verify_fanout problems=0、verify-fill problems=0、pdftotext 三模式 print=web（51575/100773/50573）、P8 最小字号 9.975 pt；三产物新 SHA 见 §3。修完 ≠ 定稿，须另起一整轮全量校对。

## 6. 复现构建

```sh
cd production/2026-w50/2026-w50-ja-de
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/ (TOTAL 150)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # -> cards/*.png + Lucerna-VOL7-JA-DE.pdf（须取渲染锁）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL7-JA-DE-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-A/export-textmd-fanout.py de
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-A/gates_post_ja.py de
```
