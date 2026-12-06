# FIX1-LOG — 2026-w50-it-es（Q45/Q134 答案键语言纠错）

- 日期：2026-12-05（UTC）；执行：it-es fix1b（重派续做）。
- 依据：任务 brief + `proofread-round2.md`（2026-12-05 10:44 UTC；其“定稿”结论已因本缺陷撤销）。
- 前提：两处源码修复由前任 fix1 员于 2026-12-05 10:51 UTC 落盘（`content34.py:105`、`content8.py:62`），其 WORK-LOG（`hidden_files/w50/scratch-it-es-fix1/WORK-LOG.md`）已记根因与全版键位扫查；该员因 cron 超时中断，未取到渲染锁、未渲染、未写任何产物。本轮核验源码逐字正确后**直接采用，未再改源码**；核心 `core-it` 一字未动。

## 一、缺陷与根因

- 缺陷：Q45 与 Q134 两道意大利语造句题（Forma frases）的答案键被印成西班牙语：
  - Q45：`Santa Lucía es el domingo 13 de diciembre.` → 应为 `Santa Lucia è domenica 13 dicembre.`
  - Q134：`El sorteo es en Belfast.` → 应为 `Il sorteggio è a Belfast.`
- 根因（前任员已定位）：源码笔误。fan-out 映射把 Q5/Q32 答案注释里的合法西班牙语复述句（`content12.py:59`、`content34.py:70`）经无差别子串替换带进了答案键位；`apply_fanout_it_A.py` 不区分注释参数与键参数。详见前任 WORK-LOG §Step 1（map_it_A.py es 区对应条目第 761、800 行）。
- 漏检原因：`p8.py compare` 只判键集合相等、判不了键的语言；round2 §10 把 keydiff=[45, 134, 150] 定性为“仅为说明性”是**误判**——Q45/Q134 是答案键语言错误，不是信息性差异。Q150（开放写作注）仍为正常信息性差异。本日志 + KIT 已更正该定性；round2 报告原文不动（历史记录），以此处更正为准。
- 不改动项（核实无误，保留）：Q32 选择题键 `B` + 西语说明句（讲解层合法）；Q5 键 `Belfast` + 西语说明 `El sorteo es en Belfast`（附录 `5. Belfast — El sorteo es en Belfast` 为键+说明的正常格式）；Q121 `121. B — El sorteo de la Euro 2028 es en Belfast`（键为字母 B）；Q45/Q134 题干本身（意大利语分词串）无误；`— Soggetto + verbo + data/luogo` 意大利语语法标签按 map 冻结，保留。

## 二、改动清单（源码层；两处均为 10:51 前任改动，本次核验采用）

| # | 位置 | 改前（10:34 渲染态） | 改后 |
|---|---|---|---|
| F1 | `content34.py:105` Q45 Forma frases 键 | `Santa Lucía es el domingo 13 de diciembre.` | `Santa Lucia è domenica 13 dicembre.` |
| F2 | `content8.py:62` Q134 Forma frases 键 | `El sorteo es en Belfast.` | `Il sorteggio è a Belfast.` |

- 核验（本次，改后源码 grep）：错键 `Santa Lucía es el domingo 13 de diciembre."` ×0、`El sorteo es en Belfast."` ×0；意键各 ×1，与 core-it P8 附录（`45. Santa Lucia è domenica 13 dicembre.` / `134. Il sorteggio è a Belfast.`）逐字一致。
- 全版键位扫查（前任员 `check_keys.py`，本轮复核结论）：TOTAL 150（A2 47 / B1 70 / B2 33；页分布 {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}，与核心一致）；与核心逐项比对仅 1 处差异：Q150（本版键 `(tema abierto, texto modelo abajo)`，核心该行键为空、核心以 `✓` 标记写作题）——自由写作项注文语言不同，属正常。

## 三、渲染

- 锁：token `it-es-fix1b 2026-12-05T11:14:52Z pid=69516`。双锁（`tools/render.lock.d` + `hidden_files/w50/render.lock.d`）；11:15:34 取 lock1，11:22:31 取 lock2（其间锁主轮转 zh-cn-sync-c-fix1 → zh-cn-fr-round2）；渲染前内存 available 1130MB（≥500MB 门）。释放前逐字复核 token 一致，双锁均已释放（见 `wait-and-render-fix1b.log` 尾）。
- `run.py` rc=0：TOTAL 150（A2 47 / B1 70 / B2 33；页分布同上；model words 91）；1 条 `!! FLOW OVERFLOW [P8-keys] col 3 y=2532 need 30 bottom 2552`（与 fix9+fix10 前同款警告，Q150 注记末行，见 §五裁定）。
- `render.py` rc=0（11:23–11:24）。`export_it_A.py es` rc=0，重导 `.text.md`（150 exercises）。
- SVG 变化（与渲染前 `svg-before.sha` 比对）：**仅 p8-valutazione.svg 变**（`f8eb6040…` → `852a6139…`），p1–p7 逐字节相同——键只印在 P8 答案区，符合预期。

## 四、三产物（2026-12-05 11:24 渲染）

| 产物 | 大小 | SHA-256 | 页 |
|---|---|---|---|
| Print PDF `La-Lucerna-VOL7-it-es.pdf` | 12,073,285 B | `93cfcb3b5e73b20d4553e033eced8740ceb13c2cdc95e50fce1a04dd67dd9983` | 8 |
| Web PDF `La-Lucerna-VOL7-it-es-web.pdf` | 1,073,907 B | `10f4acb203461ca215be1a4ff4e9bd4fc39393a19f0866fbe6225d6a9b4b5770` | 8 |
| Text `2026-w50-it-es.text.md` | 45,291 B，1323 行 | `792d59d689c9f40edb14debabc45d352e28d1ee4e39722bd0bae847eaef26876` | — |
| Cards `cards/` P1–P8 PNG | 合计 6,998,568 B | 11:24 新渲（仅 p8 卡变） | — |

- 四层核验（源码 + P8 SVG + print P8 + web P8 + `.text.md` 附录）：`45. Santa Lucia è domenica 13 dicembre. — Soggetto + verbo + data` 与 `134. Il sorteggio è a Belfast. — Soggetto + verbo + luogo` 五层全部在位；错键五层全部 ×0。
- 保留的合法西语说明（非缺陷）：附录 `5. Belfast — El sorteo es en Belfast`（行 1019）、`32. B — Santa Lucía es el domingo 13 de diciembre`（行 1077）——键分别为 `Belfast` / `B`，西语为说明。

## 五、门禁结果（渲染后独立重跑，全绿；日志在 `hidden_files/w50/scratch-it-fix1-q45/`）

解释器一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`；门禁脚本为 round2 `run_gates_round2.py` 的同款复用（`run_gates_fix1b_es.py`，仅改 scratch 路径 + 增 Q45/Q134 计数）。

| 门禁 | 结果 |
|---|---|
| 核心快照核对（live core SVG vs fix910 快照） | **一致** |
| `freeze.py baseline`（核心自复现） | **8/8 SVG byte-identical**，rc=0 |
| `freeze.py diff`（核心 build-16 vs 本版） | rc=0；新增 CJK 44 字（全 U+3000）；新增 Latin 串 **309**（round2 时 312：Q45/Q134 两键改回意大利语后与核心一致，−3；其余均为讲解层 fan-out 预期）；adjudicate 判定见下 |
| `p8.py extract --total 150` | 印出注记集 **150/150** |
| `p8.py compare`（对核心 P8） | **CLEAN**，missing=[]，extra=0，keydiff=**[150]**（Q45/Q134 的 keydiff 已消失，F1/F2 得证；Q150 为已知信息性 open-task keydiff） |
| `occlusion_audit.py` | 自检 OK（6 类 planted 全触发，干净对照静默）；**0 flags**，核心 0 flags，NEW vs core 0 |
| `boxtitle_check.py` | **0 DEFECT**，24 titles，207 body lines |
| `spill_sweep.py` | **0 SPILL**，29 boxes，64 candidates，64 OBSERVE |
| Print/Web 文字层 | 各 8 页；pdftotext 各 **46,023 B，逐字节相同**；PyMuPDF 逐页文本 identical |
| P8 最小字号（PyMuPDF 实测） | print 与 web 均为 **9.75pt**（P8 与整本最小值相同，恰为 SOP §1.1 下限，与核心同） |
| `.text.md` 答案 | distinct **150**，missing=[]；范文 91 词；CJK 86 字（全 U+3000）；红线词 Ucraina/Russia/Putin/guerra/SOP/KIT 全部 ×0；TO-FILL 7 处原样保留 |
| `adjudicate_it_A.py es` | **PASS** |

- P8-keys FLOW OVERFLOW 警告：与 fix9+fix10 前同款（Q150 注记末行；本次 y=2532 need 30 bottom 2552）。Q150 注记在 print/web 文字层与 `.text.md` 行 1323 均完整（`150. (tema abierto, texto modelo abajo) — Texto modelo en el recuadro H (91 palabras)`），occlusion 0 flags——裁定为良性（与 KIT 既有裁定一致）。

## 六、未做与收尾

- 未跑 `insert.py` / `node lint.mjs --write`，未 commit，未 push，未碰 rebase，未发 Discord，未动其他周、未动核心、未动 it-fr/it-en。
- **修完不等于定稿**：须另派 round3 独立全量校对一整轮零问题后才可定稿。WEEKLY-KIT.md 已同步更新交付物与门禁（含 keydiff 定性更正）；SYNC-LOG.md 已补 fix1 一节。
- 锁已释放：双锁 token 逐字复核一致后释放（见 `wait-and-render-fix1b.log` 尾）。
