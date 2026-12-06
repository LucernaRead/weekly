# WEEKLY-KIT — La Lucerna · VOL.7 · 西班牙语周报 × 日语读者版（W50）

刊期：2026-12-07（周一）至 2026-12-13（周日）。目标语：西班牙语（es）。
读者语：日语（ja）。本版由已定稿 es 核心（`production/2026-w50/core-es/`，
round2 零问题定稿）扩散：目标语正文一字不动，只把讲解层重写为日语。
构建者自查本（builder self-check），不是最终定稿——最终定稿由独立校对员复核。

## 1. 规格

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿 #37402f、
  橄榄 #46581f、Newsreader / Noto Serif 日文）。刊名 La Lucerna。VOL.7（台账
  `production/volumes.json`：2026-W50=7）。日语讲解层用 Noto Sans JP
  （SOP §1.1 字体表）。
- 构建：复制核心构建代码（`content12.py`、`content34.py`、`content56.py`、
  `content7.py`、`content8.py`、`bslib4.py`、`svglib.py`、`run.py`、`render.py`），
  用 `scratch-es-fanout-B/apply_fanout.py` ＋ `map_es.py`（讲解层映射表）逐条替换
  讲解层；页脚、页码行、词注前缀、P8 分隔线、P7 金句页码注按日语家具改写
  （`La Lucerna　スペイン語週刊 VOL.7　本文はスペイン語　解説は日本語`；
  `{n} ページ（全{total} ページ）`；`解説 — `；`— {pg} ページ —`）。
- 练习：实测 150 题（统一编号 1–150，注册表生成答案）。按级别：A2 47 / B1 75 / B2 28。
  按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。按题型（日语）：
  文の完成 47、選択 51、語と意味を結ぶ 12、正誤問題 9、文を作る 7、文型変換 6、
  空所補充 13、翻訳 4、作文 1。范文 99 词（实测 `len(MODELO.split()) == 99`，与核心一致）。
- P8 答案最小字号：10.125 pt（PyMuPDF 实测 print PDF P8 全部 span 最小值；
  SOP §1.1 下限 9.75 pt；低于 11.25 pt 目标，按 §1.1 步骤 4 放行并记录；与核心同值）。
- 输出：print PDF `La-Lucerna-VOL7-es-ja.pdf`（CairoSVG 全量渲染，8 页）；
  web PDF `La-Lucerna-VOL7-es-ja-web.pdf`（`tools/webpdf.py`，文字层 50,580 字节，
  与 print PDF 文字层字节一致）；文本导出 `2026-w50-es-ja.text.md`（SVG 导出，
  49,343 字节）；`ABSTRACT.txt`（日语读者版摘要，见 §9）。
  注：print PDF 7,267,446 字节，偏大源于 CJK 字体嵌入；web PDF 865,224 字节，
  远低于 7MB 上限。

## 2. 逐版内容（与核心一致，只列讲解层语言）

内容、标题、题面、事实、图片、TO-FILL 槽位全部与核心相同（见核心 KIT §2–§6）。
本版只改讲解层：各版栏目副标题、词注（`解説 — `）、练习题干说明、P7 语言专栏
讲解、易错诊所说明、本周金句译文、读者园地说明、下期预告、P8 答案简析与
答案栏全部为日语原生重写；西班牙语正文、标题、题干、选项、图表文字一字未动
（freeze 差分见 §7）。

## 3. 本周金句（P7，逐字摘自本期 P1–P6；日语译文见 P7 印版）

与核心 KIT §3 相同的 8 句（西班牙语原文逐字一致）；P7 每句附日语译文与
页码注（`{n} ページ`）。程序核查：每句正文 1 次＋P7 1 次（核心已核查 8/8；
本版 freeze 差分证明金句原文未动，见 §7）。

## 4. 趋势 / 事实来源

与核心 KIT §4 相同（目标语生态热度、趋势池、事实来源均属核心层，本版未改）。
讲解层翻译不引入核心报以外的事实。

## 5. 图片（只用明确 PD/CC0，逐张核许可）

与核心 KIT §5 相同（图片、图说、出处均属核心层，本版未改；图说文字为西班牙语原文）。

## 6. TO-FILL（待补填清单）与填数流程

与核心 KIT §6 相同：印刷版 TO-FILL 字样共 **22 处**（SVG 文本实测；
源码另有 3 处 `# TO-FILL:` 文件头注释，不印刷）：P1 结果框 7 处、P6 结果表 12 处、
P4 赛果 3 处。本版原样保留，未预写、未改动。填数轮由协调员统一更新核心＋
全部版本＋重校；填数时胜者须与 P6 正文一致（PP / Feijóo 为胜者，见核心 KIT §6）。

## 7. 构建命令与门禁输出（2026-11-30）

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-es-ja
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # SVG 生成
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py      # 锁下串行渲染
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py diff --core-svg <scratch>/freeze-baseline-core/build-copy/svg --edition-svg production/2026-w50/2026-w50-es-ja/svg --json <scratch>/freeze4-ja.json
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-es/svg --edition-svg production/2026-w50/2026-w50-es-ja/svg --json <scratch>/freeze5-ja.json
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w50/2026-w50-es-ja/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 <scratch>/freeze-baseline-core/build-copy/svg/p8-ejercicios.svg --edition-p8 production/2026-w50/2026-w50-es-ja/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w50/2026-w50-es-ja/svg --json <scratch>/occlusion-ja.json
```

- `run.py`：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；MODELO 99 词；ALL DONE。
- `render.py`（合规 render_one.sh，noclobber 取锁，2026-11-30 17:21–17:22 UTC）：
  print PDF 7,267,859 字节；web PDF 866,427 字节，文字层 49,264 字节。
  注：本版 15:21 的旧 PDF 由 15:48 前的 SVG 渲染，已过期；本次为取锁后从当前
  SVG 重渲染。第一次取锁尝试（16:47–17:07）20 分钟超时未取锁（exit 2，锁轮转
  pt-fanout-A-en → -de → -fr → -es，均未覆盖）；第二次尝试（17:11–17:22）等到
  ru-fix3 锁龄 1808 秒、经 `ps aux` 确认无渲染进程后按 stale 协议删锁、
  noclobber 重取成功。另：第一次尝试期间磁盘配额曾满（写盘报 Disk quota exceeded，
  17:07 前后另一方清理了 W49 旧 scratch 约 13G，磁盘 107G→94G，写盘恢复；
  本组未删任何文件，见 §8）。
- `freeze.py diff`（对照已发核心 SVG，freeze5）：exit 0；新增 CJK 字符 3460，
  全部为日语讲解层（逐页核查含大量平假名／片假名／汉字，确为日语）；
  新增 Latin 字符串 214（核心对照差分必然新增，`--strict-latin` 不适用）；
  删除字符串均为中文讲解层与版式重切分残片。长西班牙语删除串逐句核查：
  1 条 P8 答案切分残片对应的句子完整保留在本版 P8 文本中；P1–P7 无长西班牙语
  删除串。核心正文冻结。
- `freeze.py diff`（对照 freeze baseline 复现核心，freeze4）：exit 0；结论相同。
- `p8.py extract`：**150/150**，编号 1–150 连续无缺重。
- `p8.py compare`（对照 freeze baseline 复现核心 P8）：**CLEAN**
  （missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]）。
  keydiff 137/138 为翻译题：键本身即译文句子，日语版写日语句子，
  属工具说明中「key diffs are informational」情形，非失败。
- 注意：已发核心 `core-es/svg/p8-ejercicios.svg` 本身只含 38 条答案
  （13:56 被单文件重跑覆盖，见 §8 注），故 `p8.py compare` 对照已发核心
  P8 无法以 total=150 解析（PARSE_FAIL，lines-split-fail）。本版对照
  freeze baseline 复现核心（150 条）与核心 print PDF（P8 含全部 8 个
  PÁGINA 分隔与 150 条答案）均为 CLEAN；本版 P8 的 113–150 号键与已发核心
  P8 的 1–38 号键逐一比对，除 137/138 翻译题外全部一致。
- `occlusion_audit.py`：自检 OK（6 类 planted 全部触发，clean controls 静默）；
  **0 flags**。
- print/web PDF 文字层字节一致（49,264 字节）。
- P8 答案最小字号 10.125 pt（PyMuPDF 实测 print PDF P8 全部 span 最小值）。
- 文本导出：`extract_text2_fanout.py` 从当前 SVG 重导，与已交 `.text.md`
  逐字节一致（49,159 字节，1,922 行）；TO-FILL 印刷 22 处。
- 日语讲解层：`.text.md` 含 422 种 CJK 字符；源码中无中文讲解残留。
- Q75 同步 B 组（2026-11-30 23:40–2026-12-01 00:00 UTC，`scratch-es-sync-B/render_syncB.log`；收尾核验 2026-12-01 02:13 UTC，`scratch-es-sync-B/gates.log`）：`content56.py` 第 89–90 行键 `jugando`→`jugar`、注改为 `dejar de + 不定詞`，桥接句补「ただし dejar de の後は不定詞。」；`run.py` rc=0、TOTAL 150、无 FLOW OVERFLOW / HEAD TOO WIDE；`render.py` rc=0（锁 token `[es-sync-B 2026-11-30T23:40Z pid 6372]`，已释放；渲染 2026-12-01 00:00 UTC）。
- Q75 同步后独立重跑门禁（对照已修复核心 `core-es/svg`，fix3 后重渲染，P8 已恢复 150 条——上文 38 条截断 SVG 问题已随核心重渲染消除）：`freeze.py diff` rc=0，新增 CJK 字符 3,240（日语讲解层；目标语为 es，`--strict-cjk` 不适用）、新增 Latin 字符串 89；`p8.py extract` 150/150；`p8.py compare` **CLEAN**（missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]，翻译题，见上）；`occlusion_audit.py` 自检 OK、**0 flags**；`sweep_text_overflow.py` 0 flags；print/web 文字层 50,418 字节、逐字节一致；P8 最小字号 10.125 pt；registry TOTAL 150、编号 1–150 连续；`.text.md` 与重导逐字节一致（49,342 字节，2,200 行）、TO-FILL 22 处；五处 Q75 均印 `75. jugar — dejar de + 不定詞`，`jugando` 0 命中。
- freeze P8 串差分说明：与 fanout-B 的 freeze5 相比，P8 新增/删除串大面积变化，系核心 P8 SVG 在 fix3 后重渲染、答案串切分变化所致，非内容丢失——freeze 新增串中 P8 仅 Q75 一条（同一条的两个切分残片），且 `p8.py compare` CLEAN 为权威结论。P1–P7 变化仅限 P5 桥接句。
- `.text.md` 标题行修正（收尾核验发现）：`extract_text2_w50.py` 第 174 行把标题硬编码为 `# 2026-w50-es-es`，四版已交 `.text.md` 标题全错；修正副本 `scratch-es-sync-B/extract_text2_syncB.py`（按版目录名取 slug，共享脚本未动）重导后与已交文件仅差标题行，已替换，SHA 见 §9（尺寸不变）。与 fanout-B 重导本（`reexport-ja.text.md`）逐字符比对：字符多重集相等（换行切分点不同；新导出器行宽更窄，1,922→2,200 行），内容无增删。
- C-1 同步 B 组（2026-12-01 08:18–08:34 UTC，`scratch-es-c1-sync-B/render_c1syncB.log`）：核心 fix1——国王杯 1/16 决赛漏 12 月 15 日（四源一致 15–17 日窗口）；`content12.py:145` P1 与 `content34.py:126` P4 两处 `el 16 y el 17`→`del 15 al 17`，其余一字不动；`run.py` rc=0、TOTAL 150、无 FLOW OVERFLOW / HEAD TOO WIDE；`render.py` rc=0 + `webpdf.py` rc=0（锁 token `[es-c1-sync-B 2026-12-01T08:25Z pid 13133]`，08:26:34Z 取锁，渲染 08:34:31Z，已释放）；`dump_reg.py` rc=0、SVG 稳定、registry SHA 不变；`extract_text2_syncB.py` 重导 `.text.md`，标题行 `# 2026-w50-es-ja` 已核对，diff 仅两处 C-1 行。
- C-1 同步后门禁（`scratch-es-c1-sync-B/gates-ja.log` + `gates-ja.json`，对照 fix1 后核心 `core-es/svg`）：`freeze.py diff` rc=0，新增 CJK 字符 3,240（日语讲解层；目标语为 es，`--strict-cjk` 不适用）、新增 Latin 字符串 89，freeze 无 C-1 相关串差分（与核心逐字一致）；`p8.py extract` 150/150；`p8.py compare` **CLEAN**（missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]，翻译题）；`occlusion_audit.py` 自检 OK、**0 flags**；`sweep_text_overflow.py` 0 flags；print/web 文字层 50,416 字节、逐字节一致；P8 最小字号 10.125 pt；registry TOTAL 150、编号 1–150 连续；`.text.md` 与重导逐字节一致（49,340 字节，2,200 行）、TO-FILL 22 处；Q75 jugar 4 处（SVG）、`jugando` 0 命中；旧短语 `el 16 y el 17` 四层 0 命中；新短语 `del 15 al 17`：P4 连续命中，P1 因换行拆为 `del 15 al` + `17.`（与核心 fix1 本身一致；print 文字层 `del 15 al` 2 命中）；仅 P1/P4 SVG 变化，其余 6 页逐字节一致。

## 8. 自校记录（构建者自查，SOP §8）

- P1、P7、P8 逐页目检；其余各页由 SVG 文本扫查（`sweep_text_overflow.py`，
  全部 32 张卡逐行测算字宽）＋卡片墨迹扫查（x>1890 的墨点，0 处）＋ occlusion
  审计 0 flags 覆盖，无溢出、无重叠、无压页脚、无细线穿字。
  P1–P8 版面结构与 pt 版逐版对应（同一核心、同一版式），日语讲解层（栏目副标题、
  词注、练习说明、P7 专栏与金句译文、P8 答案简析）排版正常，页脚家具
  `スペイン語週刊 VOL.7` 与 `{n} ページ（全 8 ページ）` 正确。
- 接手核查（2026-11-30 16:00 UTC 起）：上一任已完成 4 版构建、SVG 生成（15:48–15:50）、
  .text.md 与 ABSTRACT（15:43–15:45）、freeze3／p8-extract（15:23–15:40）。接手后复用：
  全部 4 版源码、SVG、.text.md、ABSTRACT、registry；重做／补做：freeze 差分对照当前
  SVG 重跑（freeze4／freeze5）、p8 compare 改对照 baseline 复现核心（原 p8-compare-*.json
  均为 PARSE_FAIL，原因见 §7 注）、occlusion 审计重跑、.text.md 重导核验、nl／ru／ja
  三版 PDF 取锁重渲染（旧 PDF 由过期 SVG 渲染）、PDF 文字层与 P8 字号实测、8 版目检、
  4 份 KIT。另发现核心侧文件不一致（已发核心 P8 SVG 与其 KIT §9 哈希不符，见下注），
  属核心侧问题，本版未动核心。
- 磁盘配额说明：2026-11-30 17:07 前后 ja 渲染第一次超时期间，写盘报 Disk quota exceeded
  （df 107G）。本组当时正核查可清理对象：W47 动图源（11-29 仍有改动、疑似在用，
  未动）、W49 scratch-ko-proof／-r2 的 freeze 副本（已验 lsof 为空、W49 ko 版 63 个文件
  已入仓、REPORT.md 在根目录可保留，拟只删 freeze 子目录约 2.6G）——动手前发现
  两目录已被另一方整批删除，磁盘 107G→94G，写盘恢复。本组实际未删除任何文件。
- 注（核心侧，报协调员）：已发核心 `core-es/svg/p8-ejercicios.svg`
  （SHA-256 e59ba7846277186…，mtime 2026-11-30 13:56:18）只含 38 条答案
  （编号 1–38，仅 PÁGINA 8 分隔），与核心 KIT §9 记录的 P8 哈希
  e8c7d98ffd46b208… 不符；核心校对 round2 日志（13:50）与核心 print PDF
  （13:23 渲染，P8 含 8 个 PÁGINA 分隔与 150 条答案）均为完整 150 条。
  故该 SVG 文件在校对与 KIT 定稿后被单文件重跑覆盖，print／web PDF 未受影响。
  freeze baseline 复现（重跑核心构建代码）P8 为 150 条，P1–P7 与已发核心
  SVG 逐字节一致（8/8 中仅 P8 不同）。本版 P8（150 条）与复现核心一致，
  不受该覆盖影响；修复该 SVG 属核心侧工作，未在本任务内处理。

## 9. 最终文件（2026-12-05 FIX1 重渲染后实测值，见新 §11）

- `La-Lucerna-VOL7-es-ja.pdf`（print）：7,267,446 字节，
  SHA-256 12f39326b52373bafd90f9645761f1441c63d2028527cdf4b52f6d196363e0a1
- `La-Lucerna-VOL7-es-ja-web.pdf`（web）：865,224 字节，
  SHA-256 3e49fd25b72f9beb9773ff042ab3961ea4d16fff95da422467ba7d3d40a14aa6
- `2026-w50-es-ja.text.md`：49,343 字节，
  SHA-256 5789f56b7ed313af8b9ef3758cd96dca48d0d9d1ac778ea144daae3e89d28531
- `ABSTRACT.txt`：一行，日语读者版摘要，无 ASCII 双引号。
  SHA-256 b90956640241cefc916a65b2d7624da8d6dab5e563f42b31aaee0e1a6f7ede24
- 8 张 `cards/*.png`（1950×2700）与 8 张 `svg/*.svg`（渲染中间件，可由构建代码
  逐字节复现；SVG 哈希：P1 e2d68f5a9219a372、P2 254919d1c29805fb、
  P3 b4b416d12efd74c8、P4 599eaa9cb924fa63、P5 cd4bffa6e1ec3925、
  P6 d8097c0a2340c5a8、P7 a247199571cb0e38、P8 5ae8a5b2c6bafdf3）。
  （P5／P7 哈希为 FIX1 后；FIX1 前 P5 为 34b46b7d73c3da21、P7 为 0cfb2e2b2193dbb0。
  P8 哈希为 Q75 同步后；同步前 P5 为 bd1b10c4e28251fd、P8 为 880ceacd07dab407。
  P1／P4 哈希为 C-1 同步后；同步前 P1 为 87037672bbda1893、P4 为 4e3e0c5518983d79。）
- 本 KIT、`ABSTRACT.txt`、文本导出与构建源码均在
  `production/2026-w50/2026-w50-es-ja/`；门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-fanout-B/`
  （`freeze4-ja.json`、`freeze5-ja.json`、`p8-compare4-ja.json`、
  `p8-extract-ja.json`、`occlusion-ja.json`、`occlusion-ja.log`、`ja-render2.log`、
  `reexport-ja.text.md`）。同步门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-sync-B/gates/`
  （`freeze-sync-ja.json`、`p8-compare-sync-ja.json`、`occlusion-sync-ja.json`、`gates.log`）。
  C-1 同步门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-c1-sync-B/`
  （`render_c1syncB.log`、`gates-ja.log`、`gates-ja.json`、`freeze-diff-ja.json`、`sweep.log`）。

## 10. fix2+fix4 同步（2026-12-05，核心 fix2/fix4 对齐，B 组）

- 同步源：核心 fix2（2026-12-05 04:18 UTC，FIX2-LOG.md）+ fix4（2026-12-05 11:25 UTC，
  FIX4-LOG.md）；核心 round6 定稿（print `f6e4bc8f…`、web `7701bdc6…`、text `5a24d699…`）。
  本版此前未同步 fix2/fix4（改前源码 7 处旧串全在位；es-pt 本版 FIX2-LOG 是本版自己的
  fix2——三处框题葡语译文出框修复，不是核心同步；es-nl 本版 FIX1-LOG 同理是本版自己的 fix1）。
- 改动（只改核心层 6 行，其余内容与 22 处 TO-FILL 不动；核心文件未动）：
  - D3（`content34.py:25`）：《Trinidad》导演归属错——`de Paz Vega` →
    `de Laura Alvea y José F. Ortuño`（fix2）。
  - BREVES（`content12.py:148`）：LA RAE 简讯——旧行
    `El jueves 3 vota a su director: ¿renueva Muñoz Machado? (Página 3)` →
    `El jueves 10, nuevo director. (Página 3)`（fix4 改写，fix2 缩短版已并入）。
  - N1（`content12.py:186`）：P2 框题——`EL PUENTE, COMUNIDAD A COMUNIDAD` →
    `EL PUENTE`（fix2）。读者语 gloss `地域ごとの休み一覧` 原样保留（PIL 量算新框题 advance 371.1px，框内余 ~33.4px；核心同框 gloss `各地放假一览` 实收余量 18.0px，本版余量更大）。
  - D4-1（`content34.py:23`）：P3 RAE 段重写——12-01 撤选、12-03 首轮无人过半、
    12-10 两人第二轮（fix4；逐字照搬核心）。
  - D4-3 Q41（`content34.py:95–96`）：键 C→B；题干改为 12-10 两人对决
    `El jueves 10, la dirección se decide entre...`；注释按读者语译为
    「12月10日の決選投票で新院長が決まる」（注的语言随讲解层语言，见 C 组 SYNC-LOG 规则）。
  - Q41 日文注二次缩短（ja 专有，见 SYNC-LOG §3）：直译注全串 683.8px、P8 答案栏占 2 行，而改前 ja P8-keys 仅余 2.4px（末行 span 下缘 1918.2pt，底限 1920pt），+1 行即溢出（首轮 `FLOW OVERFLOW [P8-keys] y=2564 need 16 bottom 2560`）；注缩短为「12月10日の決選投票で新院長が決まる」（全串 282.5px，1 行，与改前同行数），人名在题干西语选项与 P3 段中均在位；人名全保留的候选实测均为 454.5px、仍占 2 行，已弃用。仅改 `content34.py:95` 注释一处，ja 单版重渲染后 0 溢出。
  - P3 图注（`content34.py:34`）：`caption(..., CW, ...)` → `caption(..., CW - 8, ...)`
    （fix2 第四项；任务书未单列、按核心现行源码照搬）。
- 改后核验（源码 + SVG + `.text.md` + print/web 文字层）：7 处旧串 0 命中
  （`de Paz Vega`、`¿renueva Muñoz Machado? (Página 3)`、`COMUNIDAD A COMUNIDAD`、
  `renueva como director por un tercer mandato`、`Muñoz Machado necesita`、
  `dos tercios`、`El jueves 3 vota a su director`）；6 处新串各 1 处
  （`de Laura Alvea y`、`José F. Ortuño` 两半各 1 处——人名跨栏断开，两半顺序在位；
  `El jueves 10, nuevo director. (Página 3)`、`no se presenta a la reelección`、
  `segunda votación entre Inés`、`la dirección se decide entre`）；Q41 印 `41. B`；
  Q75 仍印 `75. jugar`，`jugando` 0 命中；TO-FILL 22 处四处一致。
  P3 图注首行右缘 1346.4pt（≤ 栏右缘 1396.5pt）；BREVES LA RAE 行
  下缘 1708.9pt（＜ 框底 1717.5pt）。
- 重渲染：2026-12-05（合规锁，见 `render-all-sync-b.log`；ja 另有单版次轮
  `render-all-sync-b-ja.log`），`run.py` / `render.py` 均 rc=0，
  0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150。
- 门禁（`run_gates_sync_b.py`，日志 `hidden_files/w50/scratch-es-sync-b/`）：
  `freeze.py diff` rc=0（对照 fix4 核心 SVG）；
  `p8.py extract` 150/150；`p8.py compare` **CLEAN**（missing=[]、
  keydiff=[137, 138]，翻译题注释按读者语重定向，预期差异）；
  `occlusion_audit.py` 自检 OK、**0 flags**；`boxtitle_check.py` **2 DEFECT**（均为改前即有的 round3 D1/D2：P5 BODY `日）` +12.4px、P7 TITLE `よくある間違い` +8.7px，与本次同步无关、本轮未动；N1 框题缺陷已清零，改前 +102.5px → 本轮 0 DEFECT 中不再出现）；
  `spill_sweep.py` **0 SPILL**；栏头出框扫查（`sweep_text_overflow_sync_b.py`）**0 flags**；
  print/web 文字层 50589/50589 字节、逐页文字相同；
  P8 答案最小字号 10.125 pt（≥ SOP §1.1 下限 9.75 pt）；
  `.text.md` 49352 字节、1929 行。
- 新产物 SHA/尺寸见 §9（print `292dff02…`、web `15cd6cd6…`、
  text.md `b3e1c964…`）。SVG 哈希变化仅 P1、P2、P3、P8（预期）。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；未动核心与其它版；
  freeze baseline 未重跑（属核心重渲染，超出同步范围；p8 compare 已对 fix4
  实测核心 P8 做对照，extract 150/150）。
- 后续：修完不等于定稿——本版待重校（协调员另派），一整轮零问题方可定稿。

## 11. FIX1（2026-12-05，修同步前既有 boxtitle 溢出 D1/D2）

- 缺陷（proofread-round2.md §二，均为同步前既有、round3 逐值相同）：
  D1——P5「TIKTOK EN CIFRAS」框末条日语注末行 `日）` 出框 +12.4px；
  D2——P7「ERRORES TÍPICOS」标题末字 `い` 出框 +8.7px。
- 修法（只改 2 行源码，见 `FIX1-LOG.md`）：
  D1 `content56.py:28`：`「GTA 6 Car Wash」の最初のテンプレートは11月14日` →
  `「GTA 6 Car Wash」の初テンプレートは11月14日`（省 2 字，义不变）；
  D2 `content7.py:85`：`ERRORES TÍPICOS　よくある間違い` →
  `ERRORES TÍPICOS　よくある誤り`（省 1 字，义不变）。
- 重渲染：2026-12-05 15:45–15:50 UTC（合规锁，tools 锁 token
  `es-ja-fix1-87976-20261205T154538Z`，等锁 1 轮；取锁时内存可用 1027MB），
  `run.py` / `render.py` 均 rc=0，0 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150。
  SVG 变化仅 P5、P7；`.text.md` diff 仅 2 行（905、1322 行）。
- 门禁（`run_gates_fix1.py`，日志 `hidden_files/w50/scratch-es-ja-fix1/`）：
  `freeze.py diff` rc=0（CJK +3,238，−3 与两处省字吻合；Latin +90）；
  `p8.py extract` 150/150；`p8.py compare` **CLEAN**（keydiff=[137, 138]，翻译题）；
  `occlusion_audit.py` 自检 OK、**0 flags**；`boxtitle_check.py` **rc=0、
  0 DEFECT、0 OBSERVE、0 marginal**（D1/D2 均清零，无新项）；
  `spill_sweep.py` **0 SPILL**；栏头出框扫查 **0 flags**；
  print/web 文字层 50580/50580 字节、逐页文字相同；
  P8 答案最小字号 10.125 pt（≥ SOP §1.1 下限 9.75 pt）；
  TO-FILL 22 处四处一致。
- 目视：P5/P7 裁图（`scratch-es-ja-fix1/qc/`）确认两处溢出消失、末字收进框内；
  P5/P7 整版目检无新溢出/重叠。
- 新产物 SHA/尺寸见 §9（print `12f39326…`、web `3e49fd25…`、
  text.md `5789f56b…`）。同步-era 旧值（print `292dff02…`、web `15cd6cd6…`、
  text.md `b3e1c964…`）已由 FIX1 取代，见 `FIX1-LOG.md` §3。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；未动核心与其它版；
  未跑 `lint --write`。定稿与否由另派的 round3 独立校对裁决。
