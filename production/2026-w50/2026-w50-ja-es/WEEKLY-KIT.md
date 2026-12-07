# WEEKLY-KIT.md — W50 Japanese (ja) fan-out, Spanish reader edition (ja-es)

## 1. 来源与定稿状态

- 目标语：日语（ja），VOL.7，2026年12月7日（月）〜12月13日（日）。
- 来源核心：`production/2026-w50/core-ja/`（ja-zh-cn，核心已定稿，round4 全量校对零问题，填数前）。
- 核心成品 SHA-256（动工前已验）：
  - print `Lucerna-VOL7.pdf`: `b14f191b813fcf86574525015ab4d1a66045f007175be72f909e11f81e4001bb`（19,560,702 字节）
  - web `Lucerna-VOL7-web.pdf`: `9dd572c7b9aa7e9503667d864c22c4890707442fc4ec06b182b023ec106ac60b`（2,548,666 字节）
  - text.md `2026-w50-ja-zh-cn.text.md`: `51e559ecbdc33e97f1984d90c02ecc17bed59a3e50b9dd5e7907044aeda0956f`（51,245 字节、4638 行）
- 本版：`production/2026-w50/2026-w50-ja-es/`。

## 2. 机制（学 W49 ja-en 先例，B 组）

- 整棵复制 core-ja（排除 svg/、cards/、__pycache__、WEEKLY-KIT.md、ABSTRACT.txt、PDF、text.md；SVG 由构建重跑生成）。
- 目标语日文正文、标题、题干、答案、答案键全部冻结；只换讲解层（简体中文 → 西班牙语原生重写）。
- 替换工具：`scratch-ja-fanout-B/apply_fanout_ja.py`（AST 位置精确替换，非全局 str.replace；冻结角色 level/key/body/lefts/rights/keys/title/byline/caption/box-item 永不碰）。apply：replaced=468，missing-role-literals=253（冻结日文正文/家具等不在译表内，预期），problems=0；verify-only 复核（`verify_fanout_ja.py es`）0 问题：无残留中文讲解串、冻结角色逐字节一致、角色序列 1:1。
- 家具（以 W49 ja-en 出版版为准，VOL.6→VOL.7）：页脚 `Lucerna　SEMANARIO JAPONÉS VOL.7　Texto en japonés　Explicaciones en español`；页码行 `Página {n} de 8`；gloss 前缀 `Nota — `；P8 分隔符 `— Página {N} —`；PDF 名 `Lucerna-VOL7-JA-ES.pdf` / `Lucerna-VOL7-JA-ES-web.pdf`。
- ABSTRACT.txt：西班牙语原生一段，单行、无 ASCII 双引号。
- .text.md：`scratch-ja-fanout-B/export-textmd-fanout.py es`（与 core 同法：逐页 SVG `<text>` 逐行导出，P8 印刷 Answers 附录随 P8 SVG 自动带入）。

## 3. 门禁（全部重跑，全部达标）

**fill-sync（2026-12-06）core-ja 填数同步后全量重渲染 + 全部机械门禁重跑，ALL PASS（日志 `scratch-ja-sync-dec06/render-es.log`、`gates-es.log`）；下表产物 SHA 已更新为 fill-sync 新值，门禁指标更新见各行。**

**M1-fix（2026-12-06）12月1日発表/M-1準決勝の未来形→過去形（core-ja 修 + 全版同步，含 trend box :76 `31組が挑んだ`、P1 练习题干 Q1/Q3/Q7 及 P7 フレーズ #1 引句 + 各版母语 gloss/注记时制同步；答案键不变）后全量重渲染 + 全部机械门禁重跑，ALL PASS（日志 `scratch-ja-m1-fix-dec06/render-es.log`、`gates-es.log`）；下表产物 SHA 已更新为 M1-fix 新值。**

| 指标 | 结果 |
|---|---|
| run.py TOTAL 150（A2 48 / B1 75 / B2 27；页 10/18/18/18/18/18/12/38；范文 175 字） | TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE |
| freeze repro（clean dir 重跑 run.py，8 SVG sha256） | 8/8 |
| freeze diff vs core（CJK added / removed） | added CJK 13 字（U+3000 ×10、語 ×1、ま ×1、す ×1，皆可解释，见 §5）；CJK 总量 core 13313 → edition 10841（removed 全是中文讲解层；填数后核心 CJK 13073→13313）；Latin added 426（讲解层西班牙文 + 家具；填数删 P7 B1 桥接 gloss 行 + 提名解释句，429→426） |
| p8.py extract 150/150 | 150/150（parse: lines） |
| p8.py compare vs core | CLEAN，keydiff [137, 138, 139, 140]（E 节翻译题，预期；与 W49 一致） |
| 单选键分布（51 三选 + 13 二选） | 64 个单字母键 A24/B23/C17 = 三选 A17/B17/C17 + 二选 A7/B6，未回退 |
| occlusion_audit.py（阳性对照先过；--core 比对） | 0 flags；core 0 flags；NEW vs core 0 |
| boxtitle_check.py | 0 DEFECT（44 titles，528 body lines） |
| spill_sweep.py | 0 SPILL，123 OBSERVE（36 盒；fill-sync 重跑） |
| web PDF 文字层（pdftotext 字节 print = web，> 0；web < 7MB） | print = web = 52090 字节；web 2,393,308 字节 < 7MB（fill-sync 重测；三模式 default/-layout/-raw 均逐字节一致：52090 / 107233 / 51110；Q51：51383 / 106568 / 50412；fix2：51378） |
| print/web 文字逐位比对（PyMuPDF 位置排序） | 8/8 页 multiset equal（每页字符数 print=web，总 28873） |
| P8 答案区最小字号 | 9.98 pt（≈ 核心实测 9.975 pt；≥ 9.75 pt 门） |
| P8 level-chip 计数 vs core | A2 9 / B1 24 / B2 2，两边一致 |
| §1.1 SVG 审计 | off-palette 0、无金色、无描边页框、VOL.7 10 处（= core）、纸色 #fbfaf6 在位、页脚无「·」 |
| print PDF SHA-256 / 字节 | `8bae0be8983df9520e49ae43075280b73c8bc676a4c1c3bbe2cbc9a44475e2b6` / 19,437,432（M1-fix 重渲染，2026-12-06；旧 `939003fe…` / 19,824,308） |
| web PDF SHA-256 / 字节 | `f648c82b0ed4bb3376635598d3da810dd245ce3675f20f76ff08dc4df860a2e8` / 2,369,941（M1-fix 重渲染；旧 `c2544a1a…` / 2,393,308） |
| text.md | `2026-w50-ja-es.text.md`，54,373 字节、3999 行，SHA-256 `b38e553f5f8dcabf0ea1b4db5ce5ddebff3dc5738c294897ecbd1c6353649c2b`（M1-fix 重导出；旧 `d154284c…` / 54,333），含 P8 Answers 附录（1–150 全） |
| ABSTRACT.txt | 254 字节，SHA-256 `b903892b1fc8ebd61318cfa6af89a6fb2a7d171275c99a38ed3dcc147a298c92` |

## 4. 修复记录

- P8 答案简析溢出（首轮 run.py：[P8-keys] col 3 y=2536–2585 vs bottom 2540，5 处 FLOW OVERFLOW）：`fix_es_p8.py` 缩短 4 条超长简析（6 日终盘、Sanseido 新词、高台寺灯会、京都红叶，各压至单行宽）；`fix_es_p8b.py` 再缩短 4 条（流行语大奖、27 日寄卡、公务员年奖、流行语公布，各出现 1–2 次，共省 5 行）。FLOW 5 → 3 → 0（run/run2/run3），run4 与本次 fresh run 均为 0。三处同改写进 `translations.json` + `translations_ja.py`（es 值）。
- P7 溢出（P7 col3 末 1882.1，teaser 末 2642.1 越页脚线；boxtitle 首轮 P7 `Estructura de la semana` 右超 +52.8px）：`fix_es_p7.py`——诊所讲解 2 行→1 行（`Pon la palabra de tiempo al principio — suena más natural.` → `Pon la palabra de tiempo al principio.`）、读者来信 5 行→3 行、框架盒标题 `今週のフレーム　Estructura de la semana` → `今週のフレーム　Estructura`。复跑 P7 col3 回落，boxtitle 0 DEFECT，occlusion 0 flags。
- 每次修复后均重跑 run.py + freeze diff + p8 compare + occlusion + boxtitle，全绿后重渲染；本次接续重跑 run.py（fresh，0 FLOW）+ 重渲染 + 全部门禁重跑，全绿。
- fix1（6戦 → 2戦，三处）：P6 定义框 `content56.py:155`「シリーズポイント — 2戦の合計点」、P8 F 组选项 a `content8.py:80`「2戦の合計点」、P8 答案 143 注 `content8.py:85`「el total de puntos de 2 competiciones」；答案键不变，全树 `6戦` 0 命中。第三轮渲染续做 2026-12-05 10:00–10:03Z：stale 锁清除后取锁（token `ja-es-fix1-r3-2026-12-05T10:02:00Z-pid6569`）、run.py TOTAL 150 零溢出、全量重渲 + webpdf + .text.md 重导、三产物新 SHA 见 §3（print 与 07:59 盘上版逐字节一致，系同源码确定性重渲；web/text 为本轮新值）。门禁 `gates_fix1.py` 实跑全绿，脚本 verdict 的 6 项 FAIL 均为检查过严伪报（「2戦の合計点」被折行拆成两 `<text>` 元素；ABSTRACT.txt 缺结尾换行，单行本身合规，文件既有未动），逐项人工核实见 FIX1-LOG.md。8 卡目检全过，fix1 三处落地点已目视确认。修完 ≠ 定稿，round2 另派。
- fix2（round2 三项轻微问题，2026-12-05 10:11–10:15Z）：R2-M1 `content7.py:81` 逗号前去空格；R2-M2 `content8.py:69` `El bonus …` → `La prima …`（答案键 A 不变）；R2-M3 `content7.py:35` 桥接行 + `content7.py:40` 练习 107 键统一为 `ser elegido candidato`（P1 为准；P7/P8-107 同源，均在 content7.py）。全量重渲 + webpdf + .text.md 重导，三产物新 SHA 见 §3；门禁 `gates_fix2.py` 全量重跑 ALL PASS，8 卡目检全过。详见 FIX2-LOG.md。修完 ≠ 定稿，round3 另派。

## 5. 校对记录

- 自校（2026-12-01）：8 页渲染图逐页目视（最终渲染），无溢出、重叠、压页脚；P8 答案 1–150 与题面逐页分组一致（p8 compare CLEAN）。
- freeze diff 裁定：新增 CJK 13 字皆可解释——U+3000 ×10 为页脚/刊头全角分隔符与日文栏目名残留；語 ×1（P1 `流行語`，西班牙文注中引用的日文词）；ま/す ×1（P7 `Pattern: please post it by … .` 句式示例中的 `ます` 形引用）。无新增中文讲解残留（verify-only 0 问题）。
- 渲染锁：`render.lock.d` 协议取锁（noclobber，5 秒轮询）。首次排队 20 分钟超时（锁先后被 fr-ko-sync、fr-nl-sync 持有，他人锁未动）；第二次排队拿到锁，渲染 + webpdf 完成 2026-12-01T22:51:08Z 后释放并验 owner。重渲染后 print PDF 与 20:26 版逐字节一致（SHA 不变），web PDF 因内嵌时间戳差 8 字节（SHA 见 §3，以本次为准）。webpdf 的 TMPDIR 设在 workspace scratch，未用 /tmp。
- fix1 渲染目检（2026-12-05，第三轮续做）：8 张 cards 逐页看图，P1–P8 全部通过，无溢出、无重叠、无压页脚；P6 定义框与 P8 F 组选项 a、答案 143 三处 fix1 落地点已目视确认。门禁重跑全绿（freeze repro 8/8、freeze diff 仅 P6/P8 三处既定改动、p8 CLEAN、occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL、print/web 文字逐位一致、P8 字号 9.98pt、pdftotext print = web = 51367 字节）。详见 FIX1-LOG.md。
- fix2（round2 三项轻微问题，2026-12-05 10:11–10:15Z）：R2-M1 `content7.py:81` 去逗号前空格（`… antes de …, por favor.`）；R2-M2 `content8.py:69` `El bonus …` → `La prima …`（答案键 A 不变）；R2-M3 `content7.py:35` 桥接行 + `content7.py:40` 练习 107 键统一为 `ser elegido candidato`（P1 content12.py:46 为准；P7/P8-107 同源，均在 content7.py）。全量重渲 + webpdf + .text.md 重导，三产物新 SHA 见 §3（print 19,421,380 字节，比 fix1 版大 3 字节，仅换字所致）。门禁 `gates_fix2.py` 全量重跑 ALL PASS（freeze repro 8/8、freeze diff 变页仅 {7, 8} 且增删全集恰为四处既定改动、p8 vs core CLEAN keydiff [137, 138, 139, 140] 与 round1/round2 相同、vs pre-fix2 CLEAN keydiff [137] 即 R2-M2 本身、occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL、print/web 文字逐位一致、P8 字号 9.98pt、pdftotext print = web = 51378 字节）。8 卡目检全过，fix2 四处落地点 + fix1 三处落地点均已目视确认。详见 FIX2-LOG.md。修完 ≠ 定稿，round3 另派。
- **Q51 同步（2026-12-05，core-ja FIX4「千葉百音は何位ですか。」→「NHK杯で、千葉百音は何位ですか。」）**：仅 `content34.py:200` 一处源码改动，与 core-ja `:200` 逐字节一致，答案键仍为 A；等锁 21:24:54–21:42:15Z（约 17 分钟，1 秒轮询；锁主依次 `ru-de-fix1-99268` → `zh-tw-fanout-e-zh-cn-20261205T211704Z-pid-93455` → `zh-tw-fanout-d-ko-20261205T212634Z-pid-104485` → `ru-fanout-A-fix2 2026-12-05T21:27:48Z pid-106061`），取锁 21:42:15Z、内存取锁后 1141MB，释放 21:47:26Z；全量重渲染（run.py TOTAL 150、render.py、webpdf.py、.text.md 重导）+ 全部机械门禁重跑，全绿：freeze baseline 8/8、freeze diff 对核心 CJK 13 / Latin 429（与 fix2 一致）、freeze diff vs 改前 SVG 仅 P4 变化（+2/−2 串，新增 CJK 杯/、/で 3 字、新增 Latin NHK 1 串，即本次修复本身）、p8 extract 150/150、p8 compare vs core CLEAN（keydiff [137–140] 预期）、vs 改前 CLEAN（keydiff []）、自比对 CLEAN、occlusion 0 flags、boxtitle 0 DEFECT（44 titles / 522 body lines）、spill 0 SPILL（36 boxes / 128 OBSERVE）、sweep 0 flags、wrap-check 179 选项 + 48 match rights 全过、verify_fanout problems=0、pdftotext 三模式 print=web 逐字节一致（51383 / 106568 / 50412）、P8 最小字号 9.975 pt；Q51 新题干五层验证（源码/SVG/print PDF/web PDF/.text.md）各 ×1、旧题干 ×0，键 A；P4 卡面目检通过（`qc-q51-ja-es.png`：新题干单行完整、选项齐整、无溢出）。三产物新 SHA 见 §3。修完 ≠ 定稿，须另起一整轮全量校对。详见 `scratch-ja-a-sync-q51/SYNC-LOG.md`。
- **fill-sync（2026-12-06，core-ja 填数同步：流行語大賞/三省堂新語/M-1 準決勝/J1 第18節/FNS 第1夜）**：仅 5 个 content 文件同步（`sync_ja.py` 分级 fan-out，`backups/es/` 留底，diff 见 `scratch-ja-sync-dec06/diffs/es.diff`）；同步覆写了 fix2 的 3 处，均已重贴并 grep 核验（源码 + SVG + 渲染文字层；旧串 ×0）：R2-M1 `Estructura: … antes de … , por favor.` → `Estructura: … antes de …, por favor.`（content7.py:80，仅去逗号前空格；前缀保留——SYNC-LOG 旧记「去前缀」为简写误记，以 FIX2-LOG.md 为准）；R2-M2 `El bonus de los funcionarios…` → `La prima de los funcionarios…`（content8.py:69，P8 答案 137 在位）；R2-M3 练习 107 键 `Nominado = elegido como candidato` → `Nominado = ser elegido candidato`（content7.py:40，P8 答案 107 在位）；R2-M3 的 P7 B1 桥接行一半随填数删除的 P7 B1 桥接 gloss 行一并消失（填数既定改动，非丢失）。全量重渲染（取锁 14:14:30Z、释放 14:17:24Z；等锁 <1 分钟，取锁时 free 729MB）+ 全部机械门禁重跑，全绿：freeze baseline 8/8、freeze diff 对填数后核心 CJK 13 / Latin 426（429→426：填数删 P7 B1 桥接 gloss 行 + 提名解释句）、p8 extract 150/150、p8 compare vs 核心 CLEAN（keydiff [137–140] 预期；自比对 []）、occlusion 0 flags、boxtitle 0 DEFECT（44 titles / 528 body lines）、spill 0 SPILL（36 boxes / 123 OBSERVE）、sweep 0 flags、wrap-check R4 0 remaining（28/28）、verify_fanout problems=0、pdftotext 三模式 print=web 逐字节一致（52090 / 107233 / 51110）、P8 最小字号 9.975 pt；fill 十串五层验证（源码/SVG/print PDF/-raw 文字层/.text.md）全在位，TO-FILL 仅剩 2 处（Slot 6 冬奖平均额、M-1 敗者復活）。三产物新 SHA 见 §3。修完 ≠ 定稿，须另起一整轮全量校对。详见 `scratch-ja-sync-dec06/SYNC-LOG.md`。

- **M1-fix（2026-12-06，见 `scratch-ja-m1-fix-dec06/M1-FIX-LOG.md`）**：core-ja 修 12 处 + trend box :76（`31組が挑む`→`31組が挑んだ`）后同步本版：日文 13 处逐字同步 + 母语层时制同步（P7 フレーズ #1 gloss、P1 练习 Q1/Q3/Q7 注记，仅时制动词有变化者改；无时制片段/中文层不动）；答案键不变；12月10日/12月14日未来形、content56.py:96（98 馆）等均不动。全量重渲染（取锁 07:25:29Z、释放 07:26:19Z）+ 全部机械门禁重跑，全绿：freeze 8/8, freeze diff CJK 13/Latin 426, p8 150/150 CLEAN keydiff [137-140], occlusion 0, boxtitle 0 DEFECT, spill 0 SPILL, sweep 0, verify-only 0, verify-fill 0, pdftotext 3-mode print=web；三产物新 SHA 见 §3。修完 ≠ 定稿，须另起一整轮全量校对。

## 6. 复现构建

```sh
cd production/2026-w50/2026-w50-ja-es
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/ (TOTAL 150)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # -> cards/*.png + Lucerna-VOL7-JA-ES.pdf（须取渲染锁）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL7-JA-ES-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-B/export-textmd-fanout.py es
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-B/gates_post_ja.py es
```

## 7. 校对 round4（Q51 同步后全量重校，2026-12-05）

- **结论：定稿（零问题）**。Q51 同步五层验证全过（新题干源码/SVG/print PDF/web PDF/.text.md 各 ×1、旧题干独立出现各 ×0，键 A 四重确认）；fix1 三处、fix2 三项仍在位；150 题逐题重推、日期星期全核、事实新鲜核实、8 卡目检、共享门禁全部独立重跑——无新问题。详见 `proofread-round4.md`。
- 三产物 SHA-256（与 §3 一致，Q51 同步后）：
  - print `Lucerna-VOL7-JA-ES.pdf`: `ba9867fb8b18e1bffb4faf638343f9da80ad94ed8b70bb462a60eb1c19c52fed`（19,421,372 字节）
  - web `Lucerna-VOL7-JA-ES-web.pdf`: `f0a1bc0dbfd470ae0aa3463d1dd4e70d21145b1ac93c7555573b971fd30708d5`（2,327,217 字节）
  - text `2026-w50-ja-es.text.md`: `db54a1e731da824180e8de454a64b11b20124518b1f668142b71bc442aede6e8`（53,652 字节、4000 行）
- 观察项：O1 ABSTRACT.txt 开头英文片段（既有裁定，不阻塞）；O2 Q51 旧题干歧义已由本次同步关闭；O3 P6 大企业/全产业奖金月数未溯源（无题依赖）；O4 keydiff [137–140] 为 E 节翻译题预期差（逐条裁定，139 为电报式但事实正确）；O5 FNS 关东ローカル句；O6 J1 冬歇措辞宽松但答案无歧义。TO-FILL 6 处按设计留空（P1 大賞/Top 10 与三省堂ベスト10 现可用实测值填；P2 平均支給額待 12/10 公告）。
