# SYNC-LOG — 2026-w50-fr-zh-tw F7/F8 同步 fix4（法語 × 繁體中文）

- 同步员：fix4 收尾员，2026-12-02（UTC 21:38 前完成复核与收尾；渲染由上一任 19:26–19:27 完成，本轮未重渲染）
- 依据：core-fr fix4（F7 养老金暂停主语写反、F8 礼物均价）——F7 `content56.py:103`「rétablie par le Sénat, refusée par les députés」→「annulée par le Sénat, défendue par les députés」；F8 `content12.py:171`「environ 471,60 euros」→「340 euros, selon le baromètre Cofidis / CSA de novembre 2026」
- 工作日志：`hidden_files/w50/scratch-fr-zh-tw-sync-fix4/`（`run_gates_fix4.py`、`gates-fix4.json` / `gates-fix4.log`、本轮重跑 `gates-fix4-rerun.log`、独立复核脚本 `verify_fix4_closeout.py` 及其输出 `verify-fix4-closeout.log`、旧 `verify-fix4.log`）
- 红线遵守：未跑 lint --write、未 git add、未 commit、未 push、未碰其他周/其他版、未发 Discord；未直接 import 任何 `content*.py`（源码核验只用文本读取与 `ast.parse`）；未取锁、未重渲染（协调员已按 stale 规则清除旧锁，本轮复核不需要锁）；临时目录只用工作目录下 scratch，未用 /tmp 放大文件。

## 一、源码核验：F7/F8 两行与 core-fr 逐字节一致

- `content56.py:103`（F7 CMP 段）与 `content12.py:171`（F8 圣诞段）：两边整行 `sort -u` 后各只剩 1 行，逐行比对 `core == edition: True`。
- 旧串在本版源码中 0 残留：`471,60`、`rétablie par le Sénat`、`refusée par les députés` 在本版 `*.py` 与核心 `*.py` 中 grep 均为 0 处。

## 二、门禁：全部独立重跑，全绿（本轮重跑 `run_gates_fix4.py`，EXIT=0）

旧 `gates-fix4.json` / `gates-fix4.log`（19:28）未直接采信——本轮用同一脚本重新执行全部 14 项工具，输出 `gates-fix4-rerun.log`，逐项 rc 与结果与旧日志一致，产物 SHA/尺寸逐字节相同。

| 门禁 | rc | 结果 |
|---|---|---|
| `freeze.py diff`（对 core-fr SVG） | 0 | 新增 CJK 2631、新增 Latin 字串 257（回落到 round4 水平；Q63 时 259 的 +2 系当时未同步的 F7/F8 新句） |
| `freeze.py diff` pre/post（svg-before 对现版） | 0 | 仅 p2 +3/−1、p6 +1/−1；CJK 0、Latin +3——恰为 F7/F8 两句改动，别无其他 |
| `freeze.py baseline`（--build 本版） | 0 | **8/8** SVG 字节一致 |
| `p8.py extract --total 150` | 0 | 印出注记 **121/150**（parse: joined） |
| `p8.py compare`（对核心版 P8） | 0 | **CLEAN**，missing=[]，extra_count=0，keydiff=[150] |
| `occlusion_audit.py` | 0 | 自检 OK（6 类阳性对照全触发、干净对照静默），**0 flags** |
| print/web 文字层 | — | 8/8 页逐字一致；pdftotext 各 **50015 B**、逐字节等；layout 各 **105269 B**、逐字节等 |
| P8 最小字号（PyMuPDF） | — | print **11.25pt**、web **11.25pt**（≥ 9.75pt 下限，达 SOP §1.1 目标值） |
| `boxtitle_check.py` | 0 | 40 titles、388 body lines、**0 DEFECT、0 OBSERVE、0 marginal** |
| `spill_sweep.py` | 0 | 33 boxes、128 candidates、**0 SPILL**（128 OBSERVE） |
| 栏头溢出扫查 `sweep_fr_zh_tw_fix4.py` | 0 | **0 flags**（right>1890 或 y>2690） |
| `audit_freeze_diff.py` v2（冻结字面 + 数字 token） | 0 | **PASS**——326 条冻结字面变化 0 条、新增数字 token 0 个。Q63 时此项对 fix4 核心为 FAIL（2 字面 + 数字 471），本次同步已将其闭合 |
| TO-FILL | — | SVG/.text.md/print/web 均为 **0**；VOL.8 指向 SVG **16 处** |

## 三、五层核验 F7/F8（本轮独立脚本 `verify_fix4_closeout.py`，不复用旧脚本）

方法说明（旧日志有两个计数假象，本轮已逐一查实，不沿用）：

1. `run_gates_fix4.py` 的 synccheck 用**字面**计数——SVG 里句子被 tspans 拆行、pdftotext 按栏交错抽取，新句字面计数在 SVG/print/web 层均为 0，**是计数口径假象，不是缺失**。本轮改用归一化计数（去标签、空白折叠）+ layout 栏序读法。
2. `verify-fix4.log` 的 Q63 行称 `學員投票淘汰` SVG 1 / .text.md 1——本轮用**同一归一化函数**重算：8 个 SVG 全为 0，`.text.md` 原文 grep 为 0；与 `gates-fix4.json` 及 `FIX-LOG.md` §四一致。**该行误报**，正确状态为源码独有（63 ∉ PRINT_NOTES，设计如此，不印出）。

| 检查 | 源码 | SVG | print | web | .text.md |
|---|---|---|---|---|---|
| F7 新句 `annulée par le Sénat, défendue par les députés` | 1（content56.py:103） | 1（p6，归一化） | 1（layout 栏序，见下） | 1（同 print） | 1 |
| F7 旧串 `rétablie par le Sénat` | 0 | 0 | 0 | 0 | 0 |
| F7 旧串 `refusée par les députés` | 0 | 0 | 0 | 0 | 0 |
| F8 新句 `340 euros, selon le baromètre Cofidis / CSA de novembre 2026` | 1（content12.py:171） | 1（p2，归一化） | 1（layout 栏序，见下） | 1（同 print） | 1 |
| F8 旧串 `471,60`（含 `environ 471,60 euros`） | 0 | 0 | 0 | 0 | 0 |
| Q63 `學員投票淘汰`（不动） | 1（expl.py:261） | 0 | 0 | 0 | 0 |
| Q63 旧串 `是熱內的電影`（Q30/Q123 合法） | 2 | 2（p8） | 2 | 2 | 2 |
| Q63 裸答案 `63. B` | 0 | 1 | 1 | 1 | 1 |
| Q58 `sa victoire contre Lille` / `Lille a perdu contre`（不动） | 各 1 | 各 1 | 各 1 | 各 1 | 各 1 |
| Q58 `勒芒主場 2-1 擊敗里爾`（不动） | 1（expl.py:256 `n_micro4c`） | 见注 | 见注 | 见注 | 1（.text.md:1077） |
| Q58 旧串 `sa victoire à Marseille` | 0 | 0 | 0 | 0 | 0 |
| Q117 `jeudi 26`（不动） | 4 | 4 | 4 | 4 | 4 |
| Q117 旧串 `mercredi 26` | 0 | 0 | 0 | 0 | 0 |

- print/web 栏序实证（`print-fix4-layout.txt`，print 与 web 行号逐行相同）：F7 在 P6 左栏连续三行——「suspension de la réforme des retraites / de 2023, annulée par le Sénat, défendue / par les députés.」；F8 在 P2 中栏连续四行——「décembre. Et le budget moyen des / cadeaux, c'est 340 euros, selon le / baromètre Cofidis / CSA de novembre / 2026.」。plain 模式下两句被栏间交错拆开（F7 碎片在 1494/1498 行、F8 碎片在 386/401 行），故整文档字面搜索为 0；按栏读即完整。
- Q58 注记：P8 SVG 中为「58. Le Mans ( 勒芒主 場 2-1 擊敗里爾 )」——「主/場」之间被断行拆开，归一化整串计数为 0 属实，但内容在位，无缺失。
- Q117 核心多 1 处说明：核心 `expl.py:323` 有法语注记 `"n_mcq_b3": "La CMP échoue jeudi 26"`，本版对应键为繁體中文，故本版 4 处、核心 5 处，属 fan-out 正常差异，非不同步。

## 四、产物（磁盘实测，三处独立测得一致：旧 gates 日志、本轮重跑、本轮独立脚本）

- 印刷版 `La-Lucerna-VOL7-fr-zh-tw.pdf`：8 页，**12,563,277 字节**，SHA-256 `f91bb85b818190086b8f8b6bdc66075272fc9c8c2f71b9dc08d097518ba70542`（2026-12-02 19:26:49 UTC；较 Q63 版 +70 字节）
- 网页版 `La-Lucerna-VOL7-fr-zh-tw-web.pdf`：8 页，**1,623,374 字节**，SHA-256 `a67d57cd15342ca1adc8922c8c4cfb6082b27cc13fce129b85868b6e96a78146`（19:27:28 UTC；较 Q63 版 +68 字节，< 7 MB）
- `.text.md` `2026-w50-fr-zh-tw.text.md`：**49,775 字节**，SHA-256 `83f759fb01dbfb58a1ec85846f9e74a7967a1ccb852fde150e0a992ac3c93a3c`（19:27:29 UTC；较 Q63 版 +41 字节）
- SVG 8/8 SHA-256：p1 `f9673fbadd9ac0cec40c97982f505445dfd6bdc1336abee6c1e645e9483a0f39`、p2 `aea781e8b8ff4d49e170314e635b8dbb334db601947fb0466c2c0927bd0fedb8`、p3 `0cdd13279ac76df043c1181656855bd028760e5fe151f39ecacf39e7b961e2f0`、p4 `6f85ee6f02751b7f02123dcca13ec5c313fca1b53ffb84b727e378bc766b11f0`、p5 `ceb563ebfc65d102053d4c8356a8cfd4577df37772b94073b5307e2f552fae6d`、p6 `f7e64e8e6933420a5ba7b379392ef0014bf50d5e955cb2365e539555e7d61199`、p7 `b8d779c73996e4ac9e96efcf061e7f4e181a83ad5030c19fb26799b9640ede5f`、p8 `a419e5e0e2aa7f5c1793dd5c237ea5ec3136c6e94259875e6f0285763e51972c`（仅 p2/p6 较 Q63 版变化，其余 6 页字节相同）

## 五、结论

- F7/F8 同步完成：源码与 core-fr 逐字节一致，五层核验新句在位、旧串 0 残留；Q63、Q58、Q117 均未动。
- 全部机械门禁独立重跑全绿；`audit_freeze_diff` v2 由 Q63 时的 FAIL 转为 PASS，F7/F8 同步缺口已闭合。
- 同步完 ≠ 定稿，round5 另派一整轮全量重校（SOP §8.4）。
