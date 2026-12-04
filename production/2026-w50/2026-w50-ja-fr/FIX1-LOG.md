# FIX1-LOG.md — W50 ja-fr（F1 三处修复 + 全量重渲染）

- **刊期**：2026-12-07–2026-12-13，**VOL.7**
- **执行**：fix1 接续员，2026-12-02 10:01–10:44 UTC
- **依据**：`proofread-round1.md`（2026-12-02，未定稿，唯一根因 F1：GP 系列积分应为 2 站合计，不是 6 站）
- **结论：修复完成，全部门禁通过；修完 ≠ 定稿**——按 SOP §8.4，须从头再做一轮全量校对（round2），本轮不做校对。

## 1. F1 三处落地情况

上一任 fix1 员已于 2026-12-02 07:47 改好源码；本轮接续员逐处核验，**三处均已为 2，无需再改**（本轮未改任何源码，只做核验 + 重渲染 + 门禁）：

| # | 位置 | 源码 | 修复前（round1） | 修复后（本轮核验） |
|---|---|---|---|---|
| 1 | P6 右栏「GPのポイント」框 | `content56.py:155` | `シリーズポイント — 6戦の合計点` | `シリーズポイント — 2戦の合計点` |
| 2 | P8 F 组（141–144 配对）右项 a | `content8.py:80` | `6戦の合計点` | `2戦の合計点` |
| 3 | P8 答案 143 法语简析 | `content8.py:85`（法语简析串，本版直接写在 content8.py 内，无独立 translations 文件） | `le total des points de 6 compétitions` | `le total des points de 2 compétitions` |

核验方法（源码层）：

- 全版 `*.py` 扫查 `6戦` / `6 compétitions` / `6场比赛`：**0 处残留**。
- 与当前 core-ja 逐行比对：`content56.py:155`、`content8.py:80` 与 core 逐字一致。
- `verify_fanout_ja.py fr`（对照当前 core）：**problems=0**（round1 时为 problems=1，`content8.py: frozen rights changed: '2戦の合計点' -> '6戦の合計点'`，现已消除）。

## 2. 三产物（重渲染后，SHA-256 全文）

| 产物 | 字节 | SHA-256 |
|---|---|---|
| print PDF `Lucerna-VOL7-JA-FR.pdf` | 19,419,719 | `ca32f79e33387d113aa7af89393fddf01fb57a606d727733d826ea88b79ff971` |
| web PDF `Lucerna-VOL7-JA-FR-web.pdf` | 2,326,058（<7 MB） | `cff8add5c2bef2d6580ed1ec448bd26e4517c25283821f0527cfbe460fa9e461` |
| `.text.md` `2026-w50-ja-fr.text.md` | 53,600（3995 行） | `0be9cf34dd2e487f3caf42faa96425c021fc61faa8f9e6e57dd045b1bd08f258` |

旧版（round1 核实，2026-12-01 20:26）对照：print `dead35ff…123c9` / 19,419,720 字节；web `a122ffda…ed2bd` / 2,326,073 字节；text.md `74eef024…427ee` / 53,600 字节。字节数只差 1 / 15 / 0——三处均为同宽数字替换（6→2），其余内容逐字节未动。

F1 在三产物中的落地核验：

- print PDF（`pdftotext`）：`2戦の合計点` ×2（P6 + P8 F-a），`6戦の合計点` / `6 compétitions` ×0。
- web PDF：与 print 逐字节一致（见 §3 文字层三模式）。
- `.text.md`：P6 行 2490 `戦の合計点`（前行 `— 2`）、P8 行 3561 `戦の合計点`（前行 `a. 2`）、行 3973 `= le total des points de 2 compétitions a`；`6戦` / `6 compétitions` ×0。（text.md 按 `<text>` 元素逐行导出，`2` 与 `戦の合計点` 分属两个元素，故分行；视觉行核验见 §3。）
- SVG 视觉行核验：P6 `シリーズポイント — 2戦の合計点` 整行在位 ×1；P8 `a. 2戦の合計点` 整行在位 ×1；答案 143 `143. a — シリーズポイント = le total des points de 2 compétitions a` 整行在位 ×1；全 8 页 SVG `6戦` / `6 compétitions` ×0。

## 3. 门禁结果（全部通过）

驱动：`scratch-ja-fr-fix1/fix1-build-and-gates.sh`（日志 `build-fix1.log`），门禁脚本 `run-gates-fix1.sh`（日志 `gates-fix1.log`）；工作目录 `hidden_files/w50/scratch-ja-fr-fix1/`。渲染锁：token `ja-fr-fix1 2026-12-02T10:22:31Z pid-24245`，10:22 取锁（此前两轮 20 分钟 cap 各超时一次，锁在 de-nl / de-ja / fr-de / ja-en / fr-es / it-pt / fr-nl / de-pt / fr-it 间高速轮转；10:22 抢到），10:43 验 token 后释锁。渲染前磁盘 105G/150G、可用内存 972MB（≥500MB 门）。`run.py`：TOTAL 150（A2 48 / B1 75 / B2 27；页 10/18/18/18/18/18/12/38；范文 175 字），零 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE（仅 `fitz` FutureWarning，无关）。

| 门 | 结果 |
|---|---|
| `run.py` TOTAL / 分布 | 150，与 round1 一致 |
| `freeze.py baseline` | **8/8 SVG 字节一致**；shipped SVG 未被本次运行改动 |
| `freeze.py diff`（当前 core → 本版） | 新增 CJK 13 字（与 KIT §5 裁定一致）；Latin added **422**（round1 的 423 已回落——多出的 1 个正是 F1 的 `6` 数字串，现已消除）；CJK 总量 core 13073 → edition 10594 |
| `verify_fanout_ja.py fr` | **problems=0**（见 §1） |
| `p8.py extract` | 标注集 **150/150** |
| `p8.py compare`（当前 core P8 vs 本版 P8） | **CLEAN**，missing=[] extra=0，keydiff=[137, 138, 139, 140]（E 节翻译题，法语键 vs 中文键，预期；与 KIT 一致）；自比对亦 CLEAN |
| `occlusion_audit.py` | 自测 6/6 类触发，干净对照静默；全 8 页 **0 flags** |
| `checks-fix1.py` | 8 个金句 BARE 各 ×2；P6 图表矩形 30/30/28/28/24 |
| `bandscan-fix1.py` | 顶条碰撞 ok/ok；图表标签墨水末端 < 条形起点 |
| `sweep-fix1.py` | **0 flags**（right>1890 或 y>2690） |
| `wrap-check-fix1.py` | 28/28 权威列表整行在同一行，**0 失败**；注：其 MCQ 扫查按中文题型名匹配，在法语注册表上只检到 0+0（与 round1 原脚本同一已知局限）——已另用法语适配口径补验：**179 个单选选项（51 三选 + 13 二选填空）+ 48 个配对右项，0 失败**（`wrap-check-fr-adapted-fix1.txt`）；三处改动串的视觉行核验见 §2 |
| `lines-fix1.py` | 1161 视觉行 → `ja-fr-lines-fix1.txt` |
| `pdf-check-fix1.py` | 8 页；print/web 每页字符数一致 [2418, 2784, 2304, 2470, 2319, 2330, 3279, 10502]，总计 28,406；**P8 最小字号 9.975 pt**（785 个跨度，0 个低于 9.75 pt 下限）；页尺寸 1462.5×2025 pt |
| `boxtitle_check.py` | 44 个标题，520 行正文，**0 DEFECT，0 OBSERVE，0 临界** |
| `spill_sweep.py` | 36 个框，129 个候选，**0 SPILL**，129 OBSERVE（仅信息性） |
| `pdftotext` 三模式 print vs web | 默认 51,330 B / `-layout` 103,915 B / `-raw` 50,356 B，三模式均字节一致（`cmp` RC=0） |
| web PDF 文字层 | 51,330 字节 > 0，与 print 一致；web 2,326,058 字节 < 7MB |

清理：`freeze-out-fix1/`（34MB 可复现 baseline 重建副本）已删；`tmp/`（webpdf TMPDIR）已删。未 commit、未 push、未跑 lint --write，未碰其他周。

## 4. 待办（不属本轮）

- 按 SOP §8.4：从头再做一轮全量校对（round2），一整轮零问题才算定稿。
