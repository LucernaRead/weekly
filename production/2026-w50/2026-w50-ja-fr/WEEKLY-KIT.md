# WEEKLY-KIT.md — W50 Japanese (ja) fan-out, French reader edition (ja-fr)

## 1. 来源与定稿状态

- 目标语：日语（ja），VOL.7，2026年12月7日（月）〜12月13日（日）。
- 来源核心：`production/2026-w50/core-ja/`（ja-zh-cn，核心已定稿，round4 全量校对零问题，填数前）。
- 核心成品 SHA-256（动工前已验）：
  - print `Lucerna-VOL7.pdf`: `b14f191b813fcf86574525015ab4d1a66045f007175be72f909e11f81e4001bb`（19,560,702 字节）
  - web `Lucerna-VOL7-web.pdf`: `9dd572c7b9aa7e9503667d864c22c4890707442fc4ec06b182b023ec106ac60b`（2,548,666 字节）
  - text.md `2026-w50-ja-zh-cn.text.md`: `51e559ecbdc33e97f1984d90c02ecc17bed59a3e50b9dd5e7907044aeda0956f`（51,245 字节、4638 行）
- 本版：`production/2026-w50/2026-w50-ja-fr/`。

## 2. 机制（学 W49 ja-en 先例，B 组）

- 整棵复制 core-ja（排除 svg/、cards/、__pycache__、WEEKLY-KIT.md、ABSTRACT.txt、PDF、text.md；SVG 由构建重跑生成）。
- 目标语日文正文、标题、题干、答案、答案键全部冻结；只换讲解层（简体中文 → 法语原生重写）。
- 替换工具：`scratch-ja-fanout-B/apply_fanout_ja.py`（AST 位置精确替换，非全局 str.replace；冻结角色 level/key/body/lefts/rights/keys/title/byline/caption/box-item 永不碰）。apply：replaced=468，missing-role-literals=253（冻结日文正文/家具等不在译表内，预期），problems=0；verify-only 复核（`verify_fanout_ja.py fr`）0 问题：无残留中文讲解串、冻结角色逐字节一致、角色序列 1:1。
- 家具（以 W49 ja-en 出版版为准，VOL.6→VOL.7）：页脚 `Lucerna　HEBDOMADAIRE JAPONAIS VOL.7　Texte en japonais　Explications en français`；页码行 `Page {n} sur 8`；gloss 前缀 `Note — `；P8 分隔符 `— Page {N} —`；PDF 名 `Lucerna-VOL7-JA-FR.pdf` / `Lucerna-VOL7-JA-FR-web.pdf`。
- ABSTRACT.txt：法语原生一段，单行、无 ASCII 双引号。
- .text.md：`scratch-ja-fanout-B/export-textmd-fanout.py fr`（与 core 同法：逐页 SVG `<text>` 逐行导出，P8 印刷 Answers 附录随 P8 SVG 自动带入）。

## 3. 门禁（全部重跑，全部达标）

**fill-sync（2026-12-06）core-ja 填数同步后全量重渲染 + 全部机械门禁重跑，ALL PASS（日志 `scratch-ja-sync-dec06/render-fr.log`、`gates-fr.log`）；下表产物 SHA 已更新为 fill-sync 新值，门禁指标更新见各行。**

**M1-fix（2026-12-06）12月1日発表/M-1準決勝の未来形→過去形（core-ja 修 + 全版同步，含 trend box :76 `31組が挑んだ`、P1 练习题干 Q1/Q3/Q7 及 P7 フレーズ #1 引句 + 各版母语 gloss/注记时制同步；答案键不变）后全量重渲染 + 全部机械门禁重跑，ALL PASS（日志 `scratch-ja-m1-fix-dec06/render-fr.log`、`gates-fr.log`）；下表产物 SHA 已更新为 M1-fix 新值。**

| 指标 | 结果 |
|---|---|
| run.py TOTAL 150（A2 48 / B1 75 / B2 27；页 10/18/18/18/18/18/12/38；范文 175 字） | TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE |
| freeze repro（clean dir 重跑 run.py，8 SVG sha256） | 8/8 |
| freeze diff vs core（CJK added / removed） | added CJK 14 字（U+3000 ×11、語 ×1、ま ×1、す ×1，皆可解释，见 §5 旧裁定 + fill-sync 补记）；CJK 总量 core 13313 → edition 10842（removed 全是中文讲解层；填数后核心 CJK 13073→13313）；Latin added 419（讲解层法文 + 家具；填数删 P7 B1 桥接 gloss 行 + 提名解释句，422→419） |
| p8.py extract 150/150 | 150/150（parse: lines） |
| p8.py compare vs core | CLEAN，keydiff [137, 138, 139, 140]（E 节翻译题，预期；与 W49 一致） |
| 单选键分布（51 三选 + 13 二选） | 64 个单字母键 A24/B23/C17 = 三选 A17/B17/C17 + 二选 A7/B6，未回退 |
| occlusion_audit.py（阳性对照先过；--core 比对） | 0 flags；core 0 flags；NEW vs core 0 |
| boxtitle_check.py | 0 DEFECT |
| spill_sweep.py | 0 SPILL，124 OBSERVE（36 盒；fill-sync 重跑） |
| web PDF 文字层（pdftotext 字节 print = web，> 0；web < 7MB） | print = web = 52061 字节；web 2,392,207 字节 < 7MB（fill-sync 重测；三模式 default/-layout/-raw 均逐字节一致：52061 / 104914 / 51084；Q51：51335 / 103912 / 50368；fix1：51330） |
| print/web 文字逐位比对（PyMuPDF 位置排序） | 8/8 页 multiset equal（每页字符数 print=web，总 28638） |
| P8 答案区最小字号 | 9.975 pt（785 个跨度，0 个低于 9.75 pt 下限） |
| P8 level-chip 计数 vs core | A2 9 / B1 24 / B2 2，两边一致 |
| §1.1 SVG 审计 | off-palette 0、无金色、无描边页框、VOL.7 10 处（= core）、纸色 #fbfaf6 在位、页脚无「·」 |
| print PDF SHA-256 / 字节 | `8fbfd0750915a812654767b2b85e0da11e81ba1e6285337144887ca47b43b82e` / 19,435,818（M1-fix 重渲染，2026-12-06；旧 `b89ea924…` / 19,822,663） |
| web PDF SHA-256 / 字节 | `fa2d7bcfa0ba353c5f0e92ac642264fdf4296900a47e2cdfc55257d402ff2fa8` / 2,368,840（M1-fix 重渲染；旧 `39ddf2aa…` / 2,392,207） |
| text.md | `2026-w50-ja-fr.text.md`，54,364 字节、3996 行，SHA-256 `1b6ce5f4d683fc16eacbcd07b9c0ad805295ace0c2a563bea24e7de752213da6`（M1-fix 重导出；旧 `9983da22…` / 54,313），含 P8 Answers 附录（1–150 全） |
| ABSTRACT.txt | 260 字节，SHA-256 `0c96bd41bcdc66f323c29969bcaabdb460b9a283df847d8f2cf71a217e2726ed` |

## 4. 修复记录

- P7 溢出（首轮 P7 col3 末 1911.1，teaser 末 2671.1 越页脚线）：`fix_fr_p7.py`——诊所讲解 2 行→1 行（`Mets le mot de temps en début de phrase — c’est plus naturel.` → `Mets le mot de temps en début de phrase.`）、读者来信 6 行→3 行、框架盒标题 `今週のフレーム　Structure de la semaine` → `今週のフレーム　Structure`。三处同改写进 `translations.json` + `translations_ja.py`（fr 值）。
- P8 答案简析溢出（首轮 run.py：[P8-keys] col 3 y=2585 vs bottom 2540，4 处 FLOW OVERFLOW）：`fix_fr_p8.py` 缩短 2 条高频简析（Sanseido 新词、27 日寄卡，各出现 3 次，省 5 行）；`fix_fr_p8b.py` 再缩短 7 条（6 日终盘、GP 决赛末日、J 联赛秋春制、天皇杯 16 强、Chiikawa 票房、公务员年奖等）。FLOW 4 → 4 → 1 → 0（run/run2/run3/run4），run5 与本次 fresh run 均为 0。
- 框题超框（boxtitle 首轮 2 DEFECT）：`fix_fr_boxtitle.py`——P1 数字盒 `数字で見る今週　La semaine en chiffres`（+28.5px）→ `数字で見る今週　Semaine en chiffres`；P7 诊所 `まちがい診療所　Clinique des erreurs`（+9.5px）→ `まちがい診療所　Clinique`。复跑 0 DEFECT。
- 每次修复后均重跑 run.py + freeze diff + p8 compare + occlusion + boxtitle，全绿后重渲染。
- **fix1（2026-12-02，round1 唯一根因 F1）**：上一任 fix1 员 07:47 改源码三处——`content56.py:155` P6 定义框、`content8.py:80` P8 F 组右项 a、`content8.py:85` 答案 143 法语简析，`6戦`/`6 compétitions` → `2戦`/`2 compétitions`；接续员核验源码零残留、与 core-ja 逐字一致、`verify_fanout_ja.py fr` problems=0 后，取渲染锁全量重渲染 print+web、重导 .text.md，全部门禁通过（详见 `FIX1-LOG.md`）。三产物新 SHA 见 §3。修完 ≠ 定稿，须 round2 从头全量校对。

## 5. 校对记录

- 自校（2026-12-01）：8 页渲染图逐页目视（最终渲染），无溢出、重叠、压页脚；P8 答案 1–150 与题面逐页分组一致（p8 compare CLEAN）。
- freeze diff 裁定：新增 CJK 13 字皆可解释——U+3000 ×10 为页脚/刊头全角分隔符与日文栏目名残留；語 ×1（P1 `流行語`，法文注中引用的日文词）；ま/す ×1（P7 `Pattern: please post it by … .` 句式示例中的 `ます` 形引用）。无新增中文讲解残留（verify-only 0 问题）。
- 渲染锁：`render.lock.d` 协议取锁（noclobber，5 秒轮询），渲染 + webpdf 后释放；webpdf 的 TMPDIR 设在 workspace scratch，未用 /tmp。
- **校对 round1（2026-12-02，独立校对）**：未定稿，唯一问题为 F1 三处（见 §4 fix1 记录与 `proofread-round1.md`）；除 F1 外 150 题逐题重推、20 个日期、事实新鲜核查、8 版目检、法语讲解层审计全部通过。**fix1（同日）**：三处已改 + 全量重渲染 + 全部门禁通过（见 `FIX1-LOG.md`），待 round2 从头全量校对。
- **Q51 同步（2026-12-05，core-ja FIX4「千葉百音は何位ですか。」→「NHK杯で、千葉百音は何位ですか。」）**：仅 `content34.py:200` 一处源码改动，与 core-ja `:200` 逐字节一致，答案键仍为 A；首轮取锁 21:51:52Z、渲染中 21:55:36Z 进程被运行时 SIGTERM 杀掉（webpdf 步中段，print PDF 与 SVG/cards 已落盘、web PDF 未生成、.text.md 未重导；锁由 trap 验 token 后释放，无残留），重跑 21:56:31Z、等锁仅 17 秒、取锁 21:56:48Z、内存取锁后 1177MB，释放 22:05:43Z；重跑全量渲染（run.py TOTAL 150、render.py、webpdf.py、.text.md 重导，print PDF SHA 与被杀那轮逐字节一致，确定性重渲无差）+ 全部机械门禁重跑，全绿：freeze baseline 8/8、freeze diff 对核心 CJK 13 / Latin 422（与 fix1 一致）、p8 extract 150/150、p8 compare CLEAN（keydiff [137–140] 预期；自比对 []）、occlusion 0 flags、boxtitle 0 DEFECT（44 titles / 520 body lines）、spill 0 SPILL（36 boxes / 129 OBSERVE）、sweep 0 flags、wrap-check 179 选项 + 48 match rights 全过、verify_fanout problems=0、pdftotext 三模式 print=web 逐字节一致（51335 / 103912 / 50368）、P8 最小字号 9.975 pt（785 spans，0 个低于 9.75 pt）；Q51 新题干五层验证（源码/SVG/print PDF/web PDF/.text.md）各 ×1、旧题干 ×0，键 A；P4 卡面目检通过（`qc-q51-ja-fr.png`：新题干单行完整、选项齐整、无溢出）。三产物新 SHA 见 §3。本版此前无 svg/cards/PDF 在盘（fix1 产物已按本地清理规矩清掉），本次为重建后首次全量产物。修完 ≠ 定稿，须另起一整轮全量校对。详见 `scratch-ja-a-sync-q51/SYNC-LOG.md`。
- **fill-sync（2026-12-06，core-ja 填数同步：流行語大賞/三省堂新語/M-1 準決勝/J1 第18節/FNS 第1夜）**：仅 5 个 content 文件同步（`sync_ja.py` 分级 fan-out，`backups/fr/` 留底，diff 见 `scratch-ja-sync-dec06/diffs/fr.diff`）；本版无版别修复被覆写（diff 为纯填数 8 处）。全量重渲染（取锁 14:22:14Z、释放 14:25:16Z；等锁约 2.5 分钟，取锁时 free 653MB）+ 全部机械门禁重跑，全绿：freeze baseline 8/8、freeze diff 对填数后核心 CJK 14 / Latin 419（填数删 P7 B1 桥接 gloss 行 + 提名解释句，422→419；新增 CJK 由 13 变 14——填数内容多 1 个 U+3000 全角分隔符，其余构成与 §5 旧裁定一致）、p8 extract 150/150、p8 compare vs 核心 CLEAN（keydiff [137–140] 预期；自比对 []）、occlusion 0 flags、boxtitle 0 DEFECT（44 titles / 526 body lines）、spill 0 SPILL（36 boxes / 124 OBSERVE）、sweep 0 flags、wrap-check R4 0 remaining（28/28）、verify_fanout problems=0、pdftotext 三模式 print=web 逐字节一致（52061 / 104914 / 51084）、P8 最小字号 9.975 pt（785 spans）；fill 十串五层验证（源码/SVG/print PDF/-raw 文字层/.text.md）全在位，TO-FILL 仅剩 2 处（Slot 6 冬奖平均额、M-1 敗者復活）。三产物新 SHA 见 §3。修完 ≠ 定稿，须另起一整轮全量校对。详见 `scratch-ja-sync-dec06/SYNC-LOG.md`。

- **M1-fix（2026-12-06，见 `scratch-ja-m1-fix-dec06/M1-FIX-LOG.md`）**：core-ja 修 12 处 + trend box :76（`31組が挑む`→`31組が挑んだ`）后同步本版：日文 13 处逐字同步 + 母语层时制同步（P7 フレーズ #1 gloss、P1 练习 Q1/Q3/Q7 注记，仅时制动词有变化者改；无时制片段/中文层不动）；答案键不变；12月10日/12月14日未来形、content56.py:96（98 馆）等均不动。全量重渲染（取锁 19:14:29Z、释放 19:15:58Z）+ 全部机械门禁重跑，全绿：freeze 8/8、freeze diff vs core CJK U+3000×11/語×1/ま×1/す×1、Latin 421、p8 extract 150/150、p8 compare vs core CLEAN keydiff [137–140]（E 节预期）、自比对 []、occlusion 0 flags、boxtitle 0 DEFECT（44 titles/526 body lines）、spill 0 SPILL（36 boxes/125 OBSERVE）、sweep 0 flags、verify_fanout problems=0、verify-fill problems=0、pdftotext 三模式 print=web（52110/105101/51135）；三产物新 SHA 见 §3。修完 ≠ 定稿，须另起一整轮全量校对。

## 6. 复现构建

```sh
cd production/2026-w50/2026-w50-ja-fr
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/ (TOTAL 150)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # -> cards/*.png + Lucerna-VOL7-JA-FR.pdf（须取渲染锁）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL7-JA-FR-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-B/export-textmd-fanout.py fr
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-B/gates_post_ja.py fr
```

## 7. 校对 round3（2026-12-05，Q51 同步后全量重校）

- **结论：定稿（本轮全量校对零问题）**。详见 `proofread-round3.md`；工作目录 `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fr-round3-q51/`。
- **三产物（本轮实测，与任务给定一致）**：print `Lucerna-VOL7-JA-FR.pdf` SHA `07dd80e7c20b22e8af8eec0330c9c3007f485b431af3039ca28408e909b0c391` / 19,419,711 B；web `Lucerna-VOL7-JA-FR-web.pdf` SHA `9961e35def3189b4d040620b28c31e4e25b107525a13adeecf523aeaf07da145` / 2,326,053 B；`.text.md` SHA `349eb84dc1d1326a3a630cc376750b59cfde502594a09cc703ca59b36d91da2e` / 53,611 B、3996 行。
- **Q51 五层验证**：新题干「NHK杯で、千葉百音は何位ですか。」源码/SVG/print PDF/web PDF/.text.md 各 ×1、旧题干各 ×0，键 A；`content34.py:200` 与 core-ja `:200` 逐字节一致；NHK 杯女单最终成绩本轮联网再验（シン・ジア 220.84 優勝、千葉百音 214.57 第 2），键 A 正确；P4 卡面目检新题干单行完整。
- **全量**：150 题逐题重推（注册表 vs P8 仅 Q150 开放题预期差异；单选键 A24/B23/C17；范文 175 字独立重数一致）、20 个日期全对、事实新鲜核查全过（M-1 準決勝 12/3 结果、FNS 第 1 夜时间表本轮再验；TO-FILL 6 处按设计留空）、法语讲解层零残留（verify_fanout problems=0）。
- **门禁（本轮独立重跑，全绿）**：freeze baseline 8/8、freeze diff CJK 13 / Latin 422、p8 extract 150/150、p8 compare CLEAN（keydiff [137–140] 已裁定为 E 节翻译题预期差：core 中文键 vs 本版法语键语义一一对应，非问题）、occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL、wrap-check 179 选项 + 48 配对右项 0 失败、pdftotext 三模式 print=web 逐字节一致（51335 / 103912 / 50368）、P8 最小字号 9.975 pt。
- **8 版目检**：逐版干净，F1 修复（P6/P8「2戦の合計点」）与 Q51 新题干均在卡面上确认；无溢出/重叠/压页脚。
- **沿用注记（非问题）**：P2 中央值未注总体、P6 大企业月数未逐字核实、P7 框架盒 `merci de` 措辞略欠准、P3「書いて送ってください」与 P2/P5「書いて、送ってください」顿号不统一——均与 round2 状态相同，不阻塞定稿。
- **填数参考（非本轮发现）**：槽位 3 決勝 9 組已定（真空ジェシカ、ヤーレンズ、豪快キャプテン、しんみ、ダンビラムーチョ、ミキ、ジョックロック、空前メテオ、アインシュタイン；敗者復活 1 組须等 12/20）；槽位 5 第 1 夜时间表已公开；槽位 1–2 结果已公开；槽位 4 进行中、槽位 6 待 12/10。填数须另起一轮并重新全量校对。
