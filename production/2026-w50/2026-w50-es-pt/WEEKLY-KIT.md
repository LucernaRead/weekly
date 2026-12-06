# WEEKLY-KIT — La Lucerna · VOL.7 · 西班牙语周报 × 葡萄牙语读者版（W50）

刊期：2026-12-07（周一）至 2026-12-13（周日）。目标语：西班牙语（es）。
读者语：葡萄牙语（pt）。本版由已定稿 es 核心（`production/2026-w50/core-es/`，
round2 零问题定稿）扩散：目标语正文一字不动，只把讲解层重写为葡萄牙语。
构建者自查本（builder self-check），不是最终定稿——最终定稿由独立校对员复核。

## 1. 规格

- 版式：8 版，4 栏，1950×2700 px/版；SOP §1.1（新闻纸 #fbfaf6、书绿 #37402f、
  橄榄 #46581f、Newsreader / Noto Serif）。刊名 La Lucerna。VOL.7（台账
  `production/volumes.json`：2026-W50=7）。
- 构建：复制核心构建代码（`content12.py`、`content34.py`、`content56.py`、
  `content7.py`、`content8.py`、`bslib4.py`、`svglib.py`、`run.py`、`render.py`），
  用 `scratch-es-fanout-B/apply_fanout.py` ＋ `map_es.py`（讲解层映射表）逐条替换
  讲解层；页脚、页码行、词注前缀、P8 分隔线、P7 金句页码注按葡萄牙语家具改写
  （`La Lucerna　SEMANÁRIO ESPANHOL VOL.7　TEXTOS EM ESPANHOL　EXPLICAÇÕES EM PORTUGUÊS`；
  `Página {n} de {total}`；`Nota — `；`— Página {pg} —`）。
- 练习：实测 150 题（统一编号 1–150，注册表生成答案）。按级别：A2 47 / B1 75 / B2 28。
  按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38。按题型（葡萄牙语）：
  Completar frases 47、Múltipla escolha 51、Emparelhamento 12、Verdadeiro ou falso 9、
  Construir frases 7、Transformar frases 6、Completar o texto 13、Traduzir 4、Redação 1。
  范文 99 词（实测 `len(MODELO.split()) == 99`，与核心一致）。
- P8 答案最小字号：10.125 pt（PyMuPDF 实测 print PDF P8 全部 span 最小值；
  SOP §1.1 下限 9.75 pt；低于 11.25 pt 目标，按 §1.1 步骤 4 放行并记录；与核心同值）。
- 输出：print PDF `La-Lucerna-VOL7-es-pt.pdf`（CairoSVG 全量渲染，8 页）；
  web PDF `La-Lucerna-VOL7-es-pt-web.pdf`（`tools/webpdf.py`，文字层 48,658 字节，
  与 print PDF 文字层字节一致）；文本导出 `2026-w50-es-pt.text.md`（SVG 导出，
  47,595 字节）；`ABSTRACT.txt`（葡萄牙语读者版摘要，见 §9）。

## 2. 逐版内容（与核心一致，只列讲解层语言）

内容、标题、题面、事实、图片、TO-FILL 槽位全部与核心相同（见核心 KIT §2–§6）。
本版只改讲解层：各版栏目副标题、词注（`Nota — `）、练习题干说明、P7 语言专栏
讲解、易错诊所说明、本周金句译文、读者园地说明、下期预告、P8 答案简析与
「Respostas e notas」栏全部为葡萄牙语原生重写；西班牙语正文、标题、题干、
选项、图表文字一字未动（freeze 差分见 §7）。

## 3. 本周金句（P7，逐字摘自本期 P1–P6；葡萄牙语译文见 P7 印版）

与核心 KIT §3 相同的 8 句（西班牙语原文逐字一致）；P7 每句附葡萄牙语译文与
页码注（`Página {n}`）。程序核查：每句正文 1 次＋P7 1 次（核心已核查 8/8；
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
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-es-pt
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # SVG 生成
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py      # 锁下串行渲染
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py diff --core-svg <scratch>/freeze-baseline-core/build-copy/svg --edition-svg production/2026-w50/2026-w50-es-pt/svg --json <scratch>/freeze4-pt.json
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-es/svg --edition-svg production/2026-w50/2026-w50-es-pt/svg --json <scratch>/freeze5-pt.json
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w50/2026-w50-es-pt/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 <scratch>/freeze-baseline-core/build-copy/svg/p8-ejercicios.svg --edition-p8 production/2026-w50/2026-w50-es-pt/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w50/2026-w50-es-pt/svg --json <scratch>/occlusion-pt.json
```

- `run.py`：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；MODELO 99 词；ALL DONE。
- `render.py`（合规 render_one.sh，noclobber 取锁，2026-11-30 15:56 UTC）：print PDF
  2,095,693 字节；web PDF 400,831 字节，文字层 47,457 字节。
- `freeze.py diff`（对照已发核心 SVG，freeze5）：exit 0；新增 CJK 字符 7，
  全部为全角空格 U+3000（家具分隔符）；新增 Latin 字符串 467（葡萄牙语讲解层，
  核心对照差分必然新增，`--strict-latin` 不适用）；删除字符串均为中文讲解层
  与版式重切分残片。长西班牙语删除串逐句核查：8 条 P8 答案切分残片对应的句子
  （如 `El lunes hacemos puente en Madrid`）均完整保留在本版 P8 文本中；
  P1–P7 无长西班牙语删除串。核心正文冻结。
- `freeze.py diff`（对照 freeze baseline 复现核心，freeze4）：exit 0；结论相同。
- `p8.py extract`：**150/150**，编号 1–150 连续无缺重。
- `p8.py compare`（对照 freeze baseline 复现核心 P8）：**CLEAN**
  （missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]）。
  keydiff 137/138 为翻译题：键本身即译文句子，葡语版写葡萄牙语句子，
  属工具说明中「key diffs are informational」情形，非失败。
- 注意：已发核心 `core-es/svg/p8-ejercicios.svg` 本身只含 38 条答案
  （13:56 被单文件重跑覆盖，见 §8 注），故 `p8.py compare` 对照已发核心
  P8 无法以 total=150 解析（PARSE_FAIL，lines-split-fail）。本版对照
  freeze baseline 复现核心（150 条）与核心 print PDF（P8 含全部 8 个
  PÁGINA 分隔与 150 条答案）均为 CLEAN；本版 P8 的 113–150 号键与已发核心
  P8 的 1–38 号键逐一比对，除 137/138 翻译题外全部一致。
- `occlusion_audit.py`：自检 OK（6 类 planted 全部触发，clean controls 静默）；
  **0 flags**。
- print/web PDF 文字层字节一致（47,457 字节）。
- P8 答案最小字号 10.125 pt（PyMuPDF 实测 print PDF P8 全部 span 最小值）。
- 文本导出：`extract_text2_fanout.py` 从当前 SVG 重导，与已交 `.text.md`
  逐字节一致（47,372 字节，1,920 行）；TO-FILL 印刷 22 处。
- 源码中文残留：pt 版 `content*.py`／`bslib4.py` 中汉字 0 个；
  `.text.md` 中 CJK 字符仅全角空格 U+3000 与全角括号（），无中文讲解残留。
- Q75 同步 B 组（2026-11-30 23:40–2026-12-01 00:00 UTC，`scratch-es-sync-B/render_syncB.log`；收尾核验 2026-12-01 02:13 UTC，`scratch-es-sync-B/gates.log`）：`content56.py` 第 89–90 行键 `jugando`→`jugar`、注改为 `deixar de + infinitivo`，桥接句补「Atenção: depois de deixar de usa-se o infinitivo.」；`run.py` rc=0、TOTAL 150、无 FLOW OVERFLOW / HEAD TOO WIDE；`render.py` rc=0（锁 token `[es-sync-B 2026-11-30T23:40Z pid 6372]`，已释放；渲染 2026-11-30 23:49 UTC）。
- Q75 同步后独立重跑门禁（对照已修复核心 `core-es/svg`，fix3 后重渲染，P8 已恢复 150 条——上文 38 条截断 SVG 问题已随核心重渲染消除）：`freeze.py diff` rc=0，新增 CJK 字符 7（全角空格 U+3000）、新增 Latin 字符串 446（葡萄牙语讲解层）；`p8.py extract` 150/150；`p8.py compare` **CLEAN**（missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]，翻译题，见上）；`occlusion_audit.py` 自检 OK、**0 flags**；`sweep_text_overflow.py` 0 flags；print/web 文字层 48,485 字节、逐字节一致；P8 最小字号 10.125 pt；registry TOTAL 150、编号 1–150 连续；`.text.md` 与重导逐字节一致（47,429 字节，1,924 行）、TO-FILL 22 处；五处 Q75 均印 `75. jugar — deixar de + infinitivo`，`jugando` 0 命中。
- freeze P8 串差分说明：与 fanout-B 的 freeze5 相比，P8 新增/删除串大面积变化，系核心 P8 SVG 在 fix3 后重渲染、答案串切分变化所致，非内容丢失——freeze 新增串中 P8 仅 Q75 一条，且 `p8.py compare` CLEAN 为权威结论。P1–P7 变化仅限 P5 桥接句。
- `.text.md` 标题行修正（收尾核验发现）：`extract_text2_w50.py` 第 174 行把标题硬编码为 `# 2026-w50-es-es`，四版已交 `.text.md` 标题全错；修正副本 `scratch-es-sync-B/extract_text2_syncB.py`（按版目录名取 slug，共享脚本未动）重导后与已交文件仅差标题行，已替换，SHA 见 §9（尺寸不变）。与 fanout-B 重导本（`reexport-pt.text.md`）逐字符比对：token 多重集相等（P5 词框与 66–69 题干顺序互换），内容无增删。
- C-1 同步 B 组（2026-12-01 08:18–08:34 UTC，`scratch-es-c1-sync-B/render_c1syncB.log`）：核心 fix1——国王杯 1/16 决赛漏 12 月 15 日（四源一致 15–17 日窗口）；`content12.py:145` P1 与 `content34.py:126` P4 两处 `el 16 y el 17`→`del 15 al 17`，其余一字不动；`run.py` rc=0、TOTAL 150、无 FLOW OVERFLOW / HEAD TOO WIDE；`render.py` rc=0 + `webpdf.py` rc=0（锁 token `[es-c1-sync-B 2026-12-01T08:25Z pid 13133]`，08:26:34Z 取锁，渲染 08:28:08Z，已释放）；`dump_reg.py` rc=0、SVG 稳定、registry SHA 不变；`extract_text2_syncB.py` 重导 `.text.md`，标题行 `# 2026-w50-es-pt` 已核对，diff 仅两处 C-1 行。
- C-1 同步后门禁（`scratch-es-c1-sync-B/gates-pt.log` + `gates-pt.json`，对照 fix1 后核心 `core-es/svg`）：`freeze.py diff` rc=0，新增 CJK 字符 7（全角空格 U+3000）、新增 Latin 字符串 446（葡萄牙语讲解层），freeze 无 C-1 相关串差分（与核心逐字一致）；`p8.py extract` 150/150；`p8.py compare` **CLEAN**（missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]，翻译题）；`occlusion_audit.py` 自检 OK、**0 flags**；`sweep_text_overflow.py` 0 flags；print/web 文字层 48,483 字节、逐字节一致；P8 最小字号 10.125 pt；registry TOTAL 150、编号 1–150 连续；`.text.md` 与重导逐字节一致（47,427 字节，1,924 行）、TO-FILL 22 处；Q75 jugar 4 处（SVG）、`jugando` 0 命中；旧短语 `el 16 y el 17` 四层 0 命中；新短语 `del 15 al 17`：P4 连续命中，P1 因换行拆为 `del 15 al` + `17.`（与核心 fix1 本身一致；print 文字层 `del 15 al` 2 命中）；仅 P1/P4 SVG 变化，其余 6 页逐字节一致。
- fix2（round3 三处框题译文出框，2026-12-01 11:02–11:06 UTC，`FIX2-LOG.md`；门禁日志 `scratch-es-pt-fix2/gates-fix2-pt.log` + `gates-fix2-pt.json`）：只动讲解层葡语译文，`content12.py:52` P1 `LA SEMANA EN CIFRAS　Números`→`LA SEMANA EN CIFRAS`（去 `Números`）、`content7.py:85` P7 `ERRORES TÍPICOS　Erros comuns`→`ERRORES TÍPICOS　Erros`（去 `comuns`）、`content7.py:96` P7 `LA PALABRA　A palavra da semana`→`LA PALABRA　A palavra`（去 `da semana`）；西班牙语正文一字不动，P5 `TIKTOK EN CIFRAS　Números`、P2 OBSERVE、C-1、Q75 均未动。`run.py` rc=0（TOTAL 150，无 FLOW OVERFLOW / HEAD TOO WIDE）；`render.py` rc=0 + `webpdf.py` 显式 rc=0（锁 token `[es-pt-fix2 2026-12-01T11:02Z pid 10633]`，11:02:10Z 取锁、11:06:22Z 已释放；渲染前内存 available 596MB）；`dump_reg.py` rc=0、registry TOTAL 150；`extract_text2_syncB.py` 重导 `.text.md`，diff 仅三处标题行。
- fix2 门禁（对照 fix1 后核心 `core-es/svg`）：`boxtitle_check.py` rc=0、**0 DEFECT**（30 titles，仅 1 OBSERVE：P2 +102.5px 核心同值继承）；`freeze.py diff` rc=0（新增 CJK 7 全角空格、新增 Latin 字符串 445）；`p8.py extract` 150/150；`p8.py compare` **CLEAN**（missing=[]、extra=[]、keydiff=[137, 138]，翻译题）；`occlusion_audit.py` 自检 OK、**0 flags**；`sweep_text_overflow.py` 0 flags；print/web 文字层 48,457 字节逐字节一致；P8 最小字号 10.125 pt；TO-FILL 22/22/22/22；Q75 `jugar` 4 处、`jugando` 0 命中；C-1 旧短语四层 0 命中、新短语各层 1 命中（与 C-1 基线一致）；三处旧题串 SVG/.text.md 均为 0 命中；SVG 变化仅 P1/P7，其余 6 页逐字节一致；三处框题裁图目检通过（框内留有余量）。修完不等于定稿，round4 由协调员另派。

## 8. 自校记录（构建者自查，SOP §8）

- 8 张 PNG 全部目检，无溢出、无重叠、无压页脚、无细线穿字（几何审计 0 flags 佐证）。
  P1：刊头、结果框 TO-FILL、葡语词注、页脚家具均正常；P2：桥日表、葡语练习说明正常；
  P3：Teatro Real 照片＋图说、葡语词注正常；P4：赛程表 TO-FILL 保留、葡语练习说明正常；
  P5：GTA VI 专栏、TikTok 数据框正常；P6：计票深读、图表、结果表 TO-FILL 保留正常；
  P7：三级语言专栏、易错诊所、金句葡译、读者园地说明正常；P8：A–H 练习、150 条葡语
  答案简析、8 个 PÁGINA 分隔正常。
- 接手核查（2026-11-30 16:00 UTC 起）：上一任已完成 4 版构建、SVG 生成（15:48–15:50）、
  .text.md 与 ABSTRACT（15:43–15:45）、freeze3／p8-extract（15:23–15:40）、pt 重渲染
  （15:56，合规脚本）。接手后复用：全部 4 版源码、SVG、.text.md、ABSTRACT、registry；
  重做／补做：freeze 差分对照当前 SVG 重跑（freeze4／freeze5）、p8 compare 改对照
  baseline 复现核心（原 p8-compare-*.json 均为 PARSE_FAIL，原因见 §7 注）、occlusion
  审计重跑、.text.md 重导核验、pt PDF 文字层与 P8 字号实测、8 版目检、4 份 KIT。
  另发现核心侧文件不一致（已发核心 P8 SVG 与其 KIT §9 哈希不符，见下注），
  属核心侧问题，本版未动核心。
- 注（核心侧，报协调员）：已发核心 `core-es/svg/p8-ejercicios.svg`
  （SHA-256 e59ba7846277186…，mtime 2026-11-30 13:56:18）只含 38 条答案
  （编号 1–38，仅 PÁGINA 8 分隔），与核心 KIT §9 记录的 P8 哈希
  e8c7d98ffd46b208… 不符；核心校对 round2 日志（13:50）与核心 print PDF
  （13:23 渲染，P8 含 8 个 PÁGINA 分隔与 150 条答案）均为完整 150 条。
  故该 SVG 文件在校对与 KIT 定稿后被单文件重跑覆盖，print／web PDF 未受影响。
  freeze baseline 复现（重跑核心构建代码）P8 为 150 条，P1–P7 与已发核心
  SVG 逐字节一致（8/8 中仅 P8 不同）。本版 P8（150 条）与复现核心一致，
  不受该覆盖影响；修复该 SVG 属核心侧工作，未在本任务内处理。

## 9. 最终文件（2026-12-05 fix2+fix4 同步重渲染后实测值，见新 §10）

- `La-Lucerna-VOL7-es-pt.pdf`（print）：2,095,686 字节，
  SHA-256 4b7425e6ce79f4921cdb9882a2aebe1212667b98fa715ae6796a389b04870fb9
- `La-Lucerna-VOL7-es-pt-web.pdf`（web）：400,826 字节，
  SHA-256 9fd3e45705e312320a4839e9b7abaf6b796d8966295f26733d126b00a52c33b1
- `2026-w50-es-pt.text.md`：47,595 字节，
  SHA-256 fb19b328bff91b1688ca408feec19c7cfde52b94cf5fd091436cbd38a3edc5ad
- `ABSTRACT.txt`：一行，葡萄牙语读者版摘要，无 ASCII 双引号。
  SHA-256 b1f884d5c6e3e03f62fb992afd85bcdadae32b80adf6d9d5ae95dfd63e03f8f8
- 8 张 `cards/*.png`（1950×2700）与 8 张 `svg/*.svg`（渲染中间件，可由构建代码
  逐字节复现；SVG 哈希：P1 42092ee3c330fbf9、P2 e5a92e8c0179c820、
  P3 3fa049146f2966ad、P4 3d577a2b62078b69、P5 57d9bd4eeebabcdd、
  P6 f2ec04ffc7412adc、P7 2c1c24e88517c0bf、P8 4ab88af8e1686362）。
  （P5／P8 哈希为 Q75 同步后；同步前 P5 为 9882f139f96026dc、P8 为 f0e72c2a645aee54。
  P1／P4 哈希为 C-1 同步后；同步前 P1 为 d1a23ba517aa2d03、P4 为 2f3fff1c351e3d10。
  P1／P7 哈希为 fix2 后；fix2 前 P1 为 39d510237d81bc8c、P7 为 f530f3e9a43bde8d。）
- 本 KIT、`ABSTRACT.txt`、文本导出与构建源码均在
  `production/2026-w50/2026-w50-es-pt/`；门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-fanout-B/`
  （`freeze4-pt.json`、`freeze5-pt.json`、`p8-compare4-pt.json`、
  `p8-extract-pt.json`、`occlusion-pt.json`、`occlusion-pt.log`、`pt-render2.log`、
  `reexport-pt.text.md`）。同步门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-sync-B/gates/`
  （`freeze-sync-pt.json`、`p8-compare-sync-pt.json`、`occlusion-sync-pt.json`、`gates.log`）。
  C-1 同步门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-c1-sync-B/`
  （`render_c1syncB.log`、`gates-pt.log`、`gates-pt.json`、`freeze-diff-pt.json`、`sweep.log`）。
  fix2 门禁日志在
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-pt-fix2/`
  （`render-fix2.log`、`gates-fix2-pt.log`、`gates-fix2-pt.json`、`boxtitle-fix2/2026-w50-es-pt.json`、
  `boxtitle-baseline/2026-w50-es-pt.json`、`WORKLOG.md`）。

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
    `EL PUENTE`（fix2）。读者语 gloss `Quem folga onde` 原样保留（PIL 量算新框题 advance 353.2px，框内余 ~51.3px）。
  - D4-1（`content34.py:23`）：P3 RAE 段重写——12-01 撤选、12-03 首轮无人过半、
    12-10 两人第二轮（fix4；逐字照搬核心）。
  - D4-3 Q41（`content34.py:95–96`）：键 C→B；题干改为 12-10 两人对决
    `El jueves 10, la dirección se decide entre...`；注释按读者语译为
    「Em 10 de dezembro, a segunda volta decide o novo diretor entre Fernández-Ordóñez e Cebrián」（注的语言随讲解层语言，见 C 组 SYNC-LOG 规则）。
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
  `occlusion_audit.py` 自检 OK、**0 flags**；`boxtitle_check.py` **0 DEFECT**；
  `spill_sweep.py` **0 SPILL**；栏头出框扫查（`sweep_text_overflow_sync_b.py`）**0 flags**；
  print/web 文字层 48658/48658 字节、逐页文字相同；
  P8 答案最小字号 10.125 pt（≥ SOP §1.1 下限 9.75 pt）；
  `.text.md` 47595 字节、1947 行。
- 新产物 SHA/尺寸见 §9（print `4b7425e6…`、web `9fd3e457…`、
  text.md `fb19b328…`）。SVG 哈希变化仅 P1、P2、P3、P8（预期）。
- 未做：未跑 insert.py、未 commit、未 push、未发 Discord；未动核心与其它版；
  freeze baseline 未重跑（属核心重渲染，超出同步范围；p8 compare 已对 fix4
  实测核心 P8 做对照，extract 150/150）。
- 后续：修完不等于定稿——本版待重校（协调员另派），一整轮零问题方可定稿。
