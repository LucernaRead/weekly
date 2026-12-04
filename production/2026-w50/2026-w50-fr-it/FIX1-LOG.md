# 法语周报 VOL.7 意大利语版 fix1 修复日志 — 2026-w50

- 修复员：fr-it fix1（接续）。任务时间：2026-12-01 05:20–05:35 UTC。
- 依据：协调员 2026-12-01 02:47 UTC 裁决——核心 expl.py 三处注记本身错（D1/D2/L1），各版忠实转写继承；
  本版 round1 定稿因此撤销，交付 8/130 → 7/130。
- SOP：本地版 commit 1462daca，§8 校对闭环为准。
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-fr-it-fix1/`
  （`expl.py.before-fix1` 备份、`acquire_lock.sh`、`gates_frit_fix1.py`、全部工具日志）。

## 0. 接手时状态（实测）

- 前任 fix1 员（02:53–02:56）已被中断，只留了 `acquire_lock.sh`、`expl.py.before-fix1` 备份与
  `gates_frit_fix1.py`，无 FIX 日志；版 PDF 仍为 02:14 旧版（print SHA `ff6f0dbf…`、web SHA `af3e4cba…`）。
- `expl.py`（02:53，SHA `e0d46754afff315e415be2bcfec1a81b32b7bbac52a95a19a53c4f65fbd6fcb5`）：
  与 `expl.py.before-fix1` 的 diff 恰好 3 行——前任已改完三处，接续员未再改动源码。
- SVG（02:10）与 PDF（02:14）仍为 fix1 前旧版：SVG 含旧串 `torna all'Assemblea`（p2 议程 + p6 引用框）、
  `Andare al cinema`（p8）；`.text.md`（02:35，SHA `1ce73f14…`）含旧串两处（行 765、行 1081）。

## 1. 源码修改（三处，只改 `expl.py`）

改前已由前任备份（`expl.py.before-fix1`）。接续员逐项核对核心正文，确认改法正确：

| # | 键（位置） | 改前 | 改后 | 核对依据 |
|---|---|---|---|---|
| D1 | `box_senat`（`expl.py:134`，P6 引用框） | `Il testo torna all'Assemblea.` | `Il testo va alla commissione mista.` | P6 引用框原文 « Le texte part en commission mixte. »（`content56.py:165`）；注记须为“去混合委员会”之意 |
| D2 | `n_fill5f`（`expl.py:298`，第 72 题注记） | `Andare al cinema` | `Andare al Futuroscope` | 题干 `Pour voir la soirée, on peut ___ au Futuroscope.`；Miss France 在 Arena Futuroscope |
| L1 | `n_gp3`（`expl.py:317`，P7 精讲第 99 题 P8 答案注记） | `quattro tempi: choisir` | `quattro infiniti: choisir` | `gp3` 标题本身已写 `Punto di grammatica: quattro infiniti — gagner, voter, s'illuminer, choisir.`；四词皆不定式，非时态 |

- 未动：其余 307 键、`content*.py`、`bslib4.py`、`svglib.py`、`run.py`、`render.py`、`ABSTRACT.txt`。
- 法语题干 `Une semaine en quatre temps`（P1/P7 引用）是核心原文引用，不动。
- #99 不在 `PRINT_NOTES` 内，P8 只印 `99. choisir`，故 L1 只进源码登记表、不进印面。

## 2. 未动项（核实）

- **Q58 正确，绝不动**：`bridge_micro4`（`Completa con 29 / Lens / Le Mans / Paris FC / 14e / Katowice.`）
  与 `n_micro4c`（`Le Mans vince a Marsiglia`）均与 J11 赛果（Marseille 2–3 Le Mans）一致。
  新印版 P8 答案 `58. Le Mans (Le Mans vince a Marsiglia)` 在位（print PDF 文字层行 2378–2379）。
- **另两处 `torna all'Assemblea` 正确，不动**：P2 `date_7` 议程（`Lunedì 7 dicembre — la Sécu torna
  all'Assemblea`；混合委员会 11-26 失败后文本 12-07 回国民议会新读，见 KIT §二）与 P6 `g6` 词表
  （`une nouvelle lecture: il testo torna all'Assemblea`）。新印版文字层均在位（行 488、行 1517–1518）。
- **head_chiffres（fanout-B 修复）在位**：`expl.py:64` 为法语单语 `LES CHIFFRES DU SPORT`、
  `content34.py:170` 以 20pt 渲染；新 SVG p4 含该标题 1 处、`CIFRE` 0 处；新 PDF 文字层 `CIFRE` 2 处
  均为他处合法意语栏头（P3 `ZOOM LIONE IN CIFRE`、P6 `POLITIQUE & CHIFFRES　ATTUALITÀ & CIFRE`）。

## 3. 重渲染（渲染锁 token `fr-it-fix1-2424-20261201T052107Z`）

- 取锁经过：05:20 首次 `acquire_lock.sh` 被服务重启打断（未取到）；重跑后轮询等待 fr-en-fix1b
  （05:13 取锁）→ 其释放后 de-core-fix1 接手 → de-core 渲染结束释放后本任务于 05:25 取到锁；
  取锁时验过 owner.txt 回读 = 本 token、无其他 render.py/webpdf.py 进程；磁盘 53G 可用、可用内存 1313MB（>500MB）。
- `run.py`：exit 0，TOTAL 150（按版 10/15/18/18/17/18/12/42；按级 A2 52 · B1 75 · B2 23），
  零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`；P8 keys 止于 y=2096.5（与 fix1 前相同）。
- SVG 核查：仅 p6、p8 两张变化（p6 `11a19dc2aa50894aa0632abdb286cd5d737f5662d74b88b5dc1305a1dbf6f5f1`、
  p8 `c37ddbce0006cbaab1441d818056b61ca368e33585f18edf1f93fa28ea602222`），其余 6 张与 KIT §四旧哈希
  逐字节相同；新串 `va alla commissione mista`（p6 1 处）、`Andare al Futuroscope`（p8 1 处，
  `72. aller (Andare al Futuroscope)`）在位；旧串 `Andare al cinema` 0 处、`quattro tempi` 0 处；
  `torna all'Assemblea` 仅剩 p2 议程 1 处（正确项）。
- `render.py`：print PDF 8 页，11,026,430 B，
  SHA-256 `ab40628a754fd30e35c37e659c842f73bc4441daaca71b60cb1bb19cfa9208d0`。
- `tools/webpdf.py svg La-Lucerna-VOL7-fr-it-web.pdf`：web PDF 8 页，1,127,716 B（< 7 MB），
  SHA-256 `5f19249e899e47b379d3c0b4d1ab7c3504490cd8678641dab5d01683fc373895`。
- `.text.md` 重导：`scratch-fr/export_fr_w50.py`（stub 导出器，`stub_svg.save` 为 no-op；
  导出前后 p8 SVG SHA 不变 `c37ddbce…`）。先导到 scratch 再 diff：恰为 2 行变（行 765 box_senat、
  行 1081 Q72 注记），其余逐字节相同；覆盖后 50,129 B，
  SHA-256 `cfb780c261f5bb1f30748e74705c67980b9f57f4fb1853c70ee6d4880c5bf481`
  （547 条目、150 题；导出日志 `export.log`，547 entries / 150 exercises）。

## 4. 门禁（全部绿）

`scratch-fr-it-fix1/gates_frit_fix1.py`：10/10 PASS（`gates-frit-fix1.json`、`gates.log`）：

- occlusion：0 flags（自检 OK）。
- p8 extract：121/150（PRINT_NOTES 设计）。
- p8 compare（对核心版 P8）：CLEAN，keydiff=[150]，missing=[]，extra_count=0。
- freeze（sha256 复现）：8/8 SVG 字节一致。
- print/web 文字层：8/8 页，posdiff=0，msdiff=0（逐页 token 数 P1 848、P2 1131、P3 932、P4 1109、P5 939、P6 935、P7 1028、P8 1899，均一致）。
- pdftotext：print/web 各 50,413 B，逐字节一致。
- P8 字号：print/web 答案区最小均为 11.25pt（≥9.75pt 下限；中位数 11.25pt，290 spans）。
- P8 芯片：与核心一致（A2 16 / B1 15 / B2 7）。
- §1.1 SVG 审计：off-palette 空、无旧金色、无描边 rect、VOL.7 10 处（核心 10 处）、纸色 fills 8 处。
- 栏头出框扫查（`scratch-fr-it-kitfix/sweep_text_overflow_fr_it.py`）：0 flags（right>1890 或 y>2690）。

## 5. 补充核查（对照侧状态说明）

- `freeze.py diff` 对核心版：新增 CJK 28 个（全部 U+3000，分版 4/6/4/4/5/2/2/1；新增 Latin 485）。
  较 kitfix 时（27/483）的变化来自对照侧：核心 SVG 仍为 02:44 interim 渲染（Q58 错误 Lille 版，
  fix1b 待重渲染），其中 p4（Q58 题干 + 辩论框）与 p8（`n_micro4c`）两处与 kitfix 时不同；
  本版侧仅 p6/p8 两处改动，p8 的 U+3000 +1 为 Q72 注记变长引起的答案键区重排分隔符，非内容增减。
- `audit_freeze_diff.py`（v2）重跑：326 条冻结字面中 2 条计数变化——
  `Marseille a perdu contre ___ , le promu.` 与
  `Le Mans peut-il rester en Ligue 1 après sa victoire à Marseille ? …`，
  核心 SVG 0 次、本版 1 次；系核心 SVG 仍为 02:44 错误 Lille 版、核心源码已 revert 回马赛版所致，
  本版逐字正确、无缺失；新增数字 token 0 个。核心 fix1b 重渲染后此两项即恢复一致；非本版问题，不另修。

## 6. KIT 更新

- `WEEKLY-KIT.md` §四：print/web SHA 与尺寸、文字层字节（50,413）、`.text.md` SHA 与尺寸、
  冻结 p6/p8 哈希、freeze diff 数值（28/485）已同步为本次实测值；P8 字号、栏头扫查等其余门禁值
  重测一致，未变。
- `WEEKLY-KIT.md` §五：新增 fix1 记录（含三处改动、Q58/head_chiffres 核查、门禁与对照侧说明）。

## 7. 未做事项

- 未跑 `insert.py`、未 commit、未 push、未碰其他周、未发 Discord、未跑 `lint --write`、未手改 `index.json`。
- 渲染锁已于门禁全部通过、KIT 更新后释放（释放前验过 owner.txt 确为本 token）。
