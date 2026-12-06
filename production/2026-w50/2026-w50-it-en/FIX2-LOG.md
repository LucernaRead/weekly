# FIX2-LOG — 2026-w50-it-en（Q15 还原：13 → 14）

- 日期：2026-12-05（UTC）；执行：it-en fix2。
- 依据：任务 brief（协调员裁定）+ 本版 `FIX1-LOG.md`（F3 记录）。
- 裁定：**Q15 正确键是 14，不是 13。**F3（记在 FIX1-LOG 里）误把 13 当正确，是误读教育部汇总表所致；Molise 大区决议 DGR 124/2026 证明 Molise 12 月 7 日停课，所以 14 正确。
- 前提：核心 `core-it` 一字未动（核心本身就是正确的 14）；未动其他 it 版；未改源码以外的任何文件。

## 一、改动清单（源码层；`content12.py` 两处）

| # | 位置 | 改前（F3 态） | 改后（还原） |
|---|---|---|---|
| F1 | `content12.py:172` P2 段落 | `… le lezioni sono sospese in 13 tra regioni e province autonome; restano aperte Emilia-Romagna, Lazio, Lombardia, Marche, Molise, Sardegna, Toscana e Basilicata. …` | `… le lezioni sono sospese in 14 tra regioni e province autonome; restano aperte Emilia-Romagna, Lazio, Lombardia, Marche, Sardegna, Toscana e Basilicata. …`（开放名单 7 个，删 Molise） |
| F2 | `content12.py:233` Q15 键 + note | 键 `13`，note `… in 13 regions and autonomous provinces` | 键 `14`，note `… in 14 regions and autonomous provinces` |

- 核验（改后源码 grep）：`sospese in 14 tra regioni` ×1；`sospese in 13` ×0；`in 14 regions` ×1；`in 13 regions` ×0；全版 `.py` 中 `Molise` ×0；Q15 题干（`Lunedì 7 dicembre non si va a scuola in ___ tra regioni e province autonome.`）无 13 残留；与 core-it `content12.py:172` 逐字比对——除下文 §六 Sicily 附加句外，其余逐字节相同；与 core-it P8 附录 `15. 14 — Lunedì 7 dicembre non si va a scuola in 14 tra regioni e province autonome` 一致。
- 未动：F1/F2（Q45/Q134 意大利语键）一字未动；UEFA 6ª、Gubbio 18.20、TO-FILL 7 处、题量/分级/版式均未动；未运行 `dump_reg.py`。

## 二、渲染

- 锁：token `it-en-fix2 2026-12-05T13:27:36Z pid=2296`。双锁（`tools/render.lock.d` + `hidden_files/w50/render.lock.d`）；13:27:36 取 lock1，13:48:33 取 lock2；渲染前内存 available 1336MB（≥500MB 门）。释放前逐字复核 token 一致，双锁均已释放（见 `wait-and-render-fix2-en.log` 尾）。
- 等锁经过（本轮锁队列极挤，两次 40 分钟上限超时 + 一次取锁后内存门拦截，均按规矩释放重取，未删任何他人锁）：
  - 第 1 次（token `…11:30:31Z pid=83091`）：11:30 取 lock1，等 lock2 至 40 分钟上限超时（其间锁主 it-ru-fix → it-ja-fix 轮转；it-ru/it-ja 两任均出现渲染完/验完后久不释放的现象），12:22:58 超时退出、释放 lock1。
  - 第 2 次（token `…11:42:03Z pid=1950`）：11:42 重取 lock1；中途服务重启杀死等待脚本，trap 释放 lock1。
  - 第 3 次（token `…12:23:02Z pid=38446`）：12:23 双锁同取，但内存 available 仅 269MB（<500MB 门），按规矩拒绝渲染（MEM-BLOCK）、释放双锁。
  - 第 4 次（token `…12:31:37Z pid=45312`）：12:31 取 lock1，等 lock2 至 40 分钟上限超时（锁主轮转 ru-fanout-B → it-ru-fix → zh-cn-ko → zh-cn-es → es-sync-a → core-ko → ru-fanout-B → ja-fanout-b），13:12:40 超时退出、释放 lock1。
  - 第 5 次（token `…13:12:51Z pid=78538`）：13:16 取 lock1；中途服务重启杀死等待脚本，trap 释放 lock1。
  - 第 6 次（token `…13:27:36Z pid=2296`，本次）：13:27 取 lock1，13:48 取 lock2，内存 1336MB，渲染。
- `run.py` rc=0：TOTAL 150（A2 47 / B1 70 / B2 33；页分布 {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}；model words 91）；OVERFLOW / TOO WIDE 0 处。
- `render.py` rc=0（13:48–13:49）。`export_it_A.py en` rc=0，重导 `.text.md`（150 exercises）。
- SVG 变化（与渲染前 `svg-before-en.sha` 比对）：**仅 p2、p8 变**（p2 `7696d334…` → `4669a76f…`，p8 `34277c31…` → `007ed6da…`），p1/p3/p4/p5/p6/p7 逐字节相同——Q15 段落在 P2、键在 P8 附录，符合预期。

## 三、三产物（2026-12-05 13:49 渲染）

| 产物 | 大小 | SHA-256 | 页 |
|---|---|---|---|
| Print PDF `La-Lucerna-VOL7-it-en.pdf` | 12,072,460 B | `f1edbdd3228169d5ed96c0dfa0ee72d5b799072f4ecdd82a6e0ce30afc0fca9f` | 8 |
| Web PDF `La-Lucerna-VOL7-it-en-web.pdf` | 1,073,078 B | `412108eb692eb814b4215e9f099de6766883ddb091838c479195140a9ff9c1c9` | 8 |
| Text `2026-w50-it-en.text.md` | 44,508 B，1323 行 | `7187401ffbcee893b790b0fe2a84bcbc9710d2638cf7faca2ac9910c4f60a94d` | — |
| Cards `cards/` P1–P8 PNG | 合计 6,937,902 B | 13:49 新渲（仅 p2/p8 卡变） | — |

- 四层核验（源码 + P2/P8 SVG + print + web + `.text.md`）：P2 段落 `sospese in 14 tra regioni e province autonome; restano aperte Emilia-Romagna, Lazio, Lombardia, Marche, Sardegna, Toscana e Basilicata` 五层全部在位；P8 附录行 1041 `15. 14 — On Monday 7 December there is no school in 14 regions and autonomous provinces`；Q15 题干行 251 无 13；`Molise` 全版 ×0；`15. 13` / `sospese in 13` / `in 13 regions` 全部 ×0。
- F1/F2 回归：Q45 `Santa Lucia è domenica 13 dicembre.`、Q134 `Il sorteggio è a Belfast.` 四层仍为意大利语原文（`.text.md` 行 1103/1291）。

## 四、门禁结果（渲染后独立重跑；日志在 `hidden_files/w50/scratch-it-fix1-q45/`）

解释器一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`；门禁脚本为 it-es round2 `run_gates_round2.py` 的 en 版复用（`run_gates_fix2_en.py`；初版 adjudicate 参数误写 es，已修正为 en 并全量重跑，`gates-fix2-en.json` 为重跑结果）。

| 门禁 | 结果 |
|---|---|
| 核心快照核对（live core SVG vs fix910 快照） | **一致** |
| `freeze.py baseline`（核心自复现） | **8/8 SVG byte-identical**，rc=0 |
| `freeze.py diff`（核心 build-16 vs 本版） | rc=0；新增 CJK 44 字（全 U+3000）；新增 Latin 串 **370**（fix1b 时 372：p2 −1，F3 段落与核心分叉缩小；p8 −1，Q15 键改回 14 后与核心一致） |
| `p8.py extract --total 150` | 印出注记集 **150/150** |
| `p8.py compare`（对核心 P8） | **CLEAN**，missing=[]，extra=0，keydiff=**[150]**（Q15 的 keydiff 已消失，F2 得证；Q150 为已知信息性 open-task keydiff） |
| `occlusion_audit.py` | 自检 OK（6 类 planted 全触发，干净对照静默）；**0 flags**，核心 0 flags，NEW vs core 0 |
| `boxtitle_check.py` | **0 DEFECT**，24 titles，208 body lines |
| `spill_sweep.py` | **0 SPILL**，29 boxes，64 candidates，64 OBSERVE |
| Print/Web 文字层 | 各 8 页；pdftotext 各 **45,154 B，逐字节相同**；PyMuPDF 逐页文本 identical |
| P8 最小字号（PyMuPDF 实测） | print 与 web 均为 **9.75pt**（P8 与整本最小值相同，恰为 SOP §1.1 下限，与核心同） |
| `.text.md` 答案 | distinct **150**，missing=[]；范文 91 词；CJK 86 字（全 U+3000）；红线词 Ucraina/Russia/Putin/guerra/SOP/KIT 全部 ×0；TO-FILL 7 处原样保留 |
| `adjudicate_it_A.py en` | **FAIL `['content12.py']`**，见 §六（唯一未绿门禁） |

## 五、未做与收尾

- 未跑 `insert.py` / `node lint.mjs --write`，未 commit，未 push，未碰 rebase，未发 Discord，未动其他周、未动核心、未动 it-es/it-fr。
- **修完不等于定稿**：须另派 round2 独立全量校对一整轮零问题后才可定稿。WEEKLY-KIT.md 已同步更新交付物与门禁。
- 锁已释放：双锁 token 逐字复核一致后释放（见 `wait-and-render-fix2-en.log` 尾）。

## 六、遗留：adjudicate FAIL（唯一未绿门禁；如实记录，供协调员定夺）

- 现象：`adjudicate_it_A.py en` rc=1，`FAIL ['content12.py']`，唯一差异点 `content12.py:172`。
- 原因（已逐字节定位）：F3a 改写时除 13/Molise 外另加了一句复课附加句——本版段落比核心多 `, tranne in Sicilia dove si rientra venerdì 8 gennaio`（53 字）；除此句外，本版该行与核心逐字节相同。adjudicate 做 fan-out 反向还原、要求意大利语核心层与核心逐字节一致，故判 FAIL。
- 处理：**本次未动该句。**协调员裁定（任务 brief）的还原方法只列了 13→14、删 Molise、键 13→14 及 Q15 语境 13 残留核查，未含该句；该句不含 13，不属裁定范围。删或留是内容裁定（该句所称“Sicilia 1 月 8 日复课”本身未核实：2027-01-08 确为星期五，与“venerdì 8 gennaio”一致，但西西里是否确为 8 日复课未查），不应由本次 builder 自行决定。
- 注意：该 FAIL 在 F3a 落地时即已存在（当时段落与核心有 13、Molise、Sicily 句三处分叉）；本次 fix2 已将其从三处减为一处。fix1b 的门禁表未列 adjudicate（其 scratch 内无 adjudicate 运行记录），故无“此前曾绿”的基线。
- 候选后续（均未实施，待协调员定）：(a) 删该句、恢复核心原文 → adjudicate 应绿；(b) 认为该句为真、经核心 fix 同步进 core-it → 各版同步。无论哪种，都须重渲染 + 重跑门禁。
