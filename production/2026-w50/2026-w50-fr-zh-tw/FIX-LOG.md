# FIX-LOG — 2026-w50-fr-zh-tw Q63 登記注記錯位修復（法語 × 繁體中文）

- 修复员：Q63 fix 续作员，2026-12-02（UTC 18:37 取锁 → 18:44 渲染完成 → 18:47 门禁完成）
- 依据：本版 proofread-round4（2026-12-02 15:52）§一唯一问题：Q63 登記注記 `n_photo2` 錯位
- 工作日志：`hidden_files/w50/scratch-fr-zh-tw-q63-fix/`（take-lock-q63c.log、render-q63.log、run-Q63.log、render-py-Q63.log、webpdf-Q63.log、export-Q63.log、text-diff-Q63.txt、sha-after.txt、svg-sha-after.txt、verify_q63.py 输出、gates-Q63.log、gates-Q63.json、audit-freeze-diff-Q63.log）
- 红线遵守：未跑 insert.py、未 commit、未 push、未发 Discord、未跑 lint --write、未手改 index.json、未碰其他周/其他版；未直接 import 任何 `content*.py`（源码核验只用 `ast.parse`）；渲染锁按规取用并释放（见 §二）；临时目录只用工作目录下 scratch，未用 /tmp 放大文件。

## 一、源码核验结论：上一任已改对，本轮未重改源码

- `expl.py:261` 现为 `"n_photo2": "學員投票淘汰"`。与上一任留下的 `expl.py.before` 全文件 diff **仅此 1 行**（`是熱內的電影` → `學員投票淘汰`），与 round4 建议修法逐字一致。
- AST 核验（`ast.parse`，未 import）：
  - 核心版 `core-fr/expl.py:275`：`"n_photo2": "Les élèves ont voté"`（學員投票），语义一致。
  - 登记：`content56.py:27`，`f.ex("B1", "单选", "B", E["n_photo2"], "Ydriss a été éliminé... A. par le public　B. par les élèves　C. par les professeurs")`，答案键 B 正确。
  - 错注记 0 残留：`是熱內的電影` 在本版 `expl.py` 仅剩 **2 处**（`n_vf5:232`、 `n_mcq_b7:313`，皆为热内电影《Changer l'eau des fleurs》的合法注记）；`學員投票淘汰` 仅 1 处（`n_photo2`）。
  - `PRINT_NOTES` 共 121 项，63 不在其中（62、64 在列）——该注记不印出，与 round4 一致；`expl.py` 键集 307 与核心 307 完全相同。

## 二、上一任进度与本轮取锁

- 上一任（2026-12-02 16:05–16:29 UTC，被取消）：16:11:48 取锁成功，`run.py` rc=0、`render.py` rc=0，`webpdf.py` 途中被杀（`render-q63.log` 止于字体子集化输出，无 `webpdf.py rc=` 行、无 `sha-after.txt`、无 `.text.md` 导出）；当时磁盘上的 web PDF 与 `.text.md` 仍为 round4 旧件（mtime 13:28）。SVG 已是 8/8 与 round4 前相同（`svg-sha-now.txt` 与 `svg-sha-before.txt` 逐字节同），print PDF 已重建且 SHA 与 round4 相同。
- 本轮取锁：18:37:35Z 开始轮询（token `fr-zh-tw-fix-q63 2026-12-02T18:37:35Z pid-9447`）；当时锁由 core-fr fix4 渲染持有（18:36:10Z 取锁，18:36–18:42 在跑），另有 core-it fix8 在排队；18:42:03Z 取锁成功（attempt 54，耗时 268 秒，45 分钟 cap 内）。取锁前确认锁目录原持有者已不在、无他人渲染进程冲突；全程只用 noclobber 原子创建，未删他人锁。
- 渲染前内存：可用 790MB（≥500MB 门），磁盘 107G/150G，未触配额线。

## 三、重渲染（全量，run.py → render.py → webpdf.py → .text.md 重导出）

- `render-q63.sh`：`DRIVER_DONE run=0 render=0 web=0 export=0 at 2026-12-02T18:44:10Z`。`run.py` TOTAL 150（按版 10/15/18/18/17/18/12/42，按级 A2 52 · B1 75 · B2 23），零 FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE。
- 产物（实测）：
  - 印刷版 `La-Lucerna-VOL7-fr-zh-tw.pdf`：8 页，**12,563,207 字节**，SHA-256 `958c64e1eac0103fc8c94f29ad8b172135fc2f2a5be53905de4879766f8474a4`——**与 round4 对象逐字节相同**。
  - 网页版 `La-Lucerna-VOL7-fr-zh-tw-web.pdf`：8 页，**1,623,306 字节**（round4 为 1,623,310 字节），SHA-256 `108d1ccfa24d7b1d766660d03f1a11d7eeefa019f0c207f6ec3313154f70dbdb`——与 round4 差 **4 字节**。原因：`webpdf.py` 字体子集化时 fontTools 每次随机生成 6 位子集前缀标签（如 `HBNWEA+LucernaNewsreader…`），两次构建的标签不同，改动数个字节；两版 PDF 的 `pdftotext` 文字层逐字节相同（各 49,970 字节，见 §四），内容无差异。两版 PDF 均无时间戳元数据（`creationDate`/`modDate` 均为空）。
  - `.text.md`：**49,734 字节**，SHA-256 `f05e63ef253d26f06574c57d9437736805cfbbfa90520bdb94933972d227d35d`——**与 round4 对象逐字节相同**；重导 diff 为空（0 行，`text-diff-Q63.txt`）。
  - SVG 8/8 与 round4 前逐字节相同（`svg-sha-after.txt` 与 `svg-sha-before.txt` diff 为空；p8 仍为 `a419e5e0…`）。

## 四、五层核验（`verify_q63.py`，源码 / SVG / print / web / .text.md）

| 检查 | source | SVG | print | web | .text.md |
|---|---|---|---|---|---|
| 新注記 `學員投票淘汰` | 1 | 0 | 0 | 0 | 0 |
| 旧串 `是熱內的電影`（仅 Q30/Q123） | 2 | 2 | 2 | 2 | 2 |
| Q63 裸答案 `63. B` | 0 | 1 | 1 | 1 | 1 |
| `63. B（`（带注记，必须 0） | 0 | 0 | 0 | 0 | 0 |
| Q63 题干 `Ydriss a été éliminé` | 1 | 1 | 1 | 1 | 1 |
| Q117 `jeudi 26`（未动） | 4 | 4 | 4 | 4 | 4 |
| Q117 旧串 `mercredi 26`（必须 0） | 0 | 0 | 0 | 0 | 0 |
| Q119 `mercredi 18`（未动） | 1 | 1 | 1 | 1 | 1 |

- fix1 四处仍在位：D1 `法案送交混合委員會` 各层 1、D2 `去 Futuroscope 看晚會` 各层 1、L1 `四個不定式：choisir` 源码 1（渲染层 0，设计如此）、Q126 相关 `下午出門去看燈光` 各层 1；旧串 `去電影院看場電影`、`四個時態：choisir` 各层 0。注：`法案回國民議會` 各层仍为 1，系 P2 議程表另一事实（社保法案 12 月 7 日回國民議會），非 D1 残留。
- print/web 文字层逐字节一致：plain 各 49,970 B、layout 各 105,309 B，均 equal。

## 五、机械门禁（`run_gates_q63.py`，输出 `gates-Q63.log` / `gates-Q63.json`）

- `freeze.py baseline`（--build 本版）：**8/8** SVG 字节一致。
- `freeze.py diff` 对核心版：新增 CJK 字符 **2631**（与 round4 同）；新增 Latin 字串 **259**（round4 为 257，+2 系核心 fix4 的 F7/F8 新句，见 §六，非本版变化）。`freeze.py diff` pre/post（svg-before 对现版）：CJK 0、Latin 0。
- `p8.py extract --total 150`：印出注记 **121/150**（parse: joined）。`p8.py compare`（对核心版 P8）：**CLEAN**，missing=[]，extra_count=0，keydiff=[150]。
- `occlusion_audit.py`：**0 flags**（自检 6 类阳性对照全部触发、干净对照静默）。
- print/web 文字层：**8/8 页一致**（pdftotext 各 49,970 B、layout 各 105,309 B，逐字节等）。
- P8 最小字号：print **11.25pt**、web **11.25pt**（≥ 9.75pt 下限，达 §1.1 目标值）。
- `boxtitle_check.py`：40 titles、388 body lines、**0 DEFECT、0 OBSERVE、0 marginal**。
- `spill_sweep.py`：33 boxes、127 candidates、**0 SPILL**（127 OBSERVE）。
- 栏头溢出扫查：**0 flags**。注：`run_gates_q63.py` 内第 13 步曾报 rc=2，系该脚本调用文件名大小写笔误（`sweep_fr_zh_tw_Q63.py`，实际文件为小写 `q63`，Python 打不开文件报 rc=2）；从仓根直接重跑正确文件名：`== 2026-w50-fr-zh-tw: 0 flags`，rc=0。内容 0 flags 已确认。
- TO-FILL：SVG/.text.md/print/web 均为 0；VOL.8 指向 SVG 16 处。

## 六、重要：`audit_freeze_diff.py` v2 对当前核心 FAIL——系 core-fr fix4 同步缺口，非本修复造成

- 本轮补跑 `audit_freeze_diff.py` v2（`scratch-fr-zh-tw-sync` 同款，`zh-tw`）：**FAIL**——326 条冻结字面中 2 条计数变化 + 新增数字 token `471`。
  - DROP 1：`content12.py` 圣诞段（F8 句所在段落）。
  - DROP 2：`content56.py` CMP 段落（F7 句所在段落）。
  - 新增数字 `471`：本版 P2 仍印 `environ 471,60 euros`。
- 归因（已逐项实测，非推测）：core-fr fix4（2026-12-02 16:10–16:35 UTC，round4 15:52 之后）改了核心源码 2 行——F7 `content56.py:103`「rétablie par le Sénat, refusée par les députés」→「annulée par le Sénat, défendue par les députés」；F8 `content12.py:171`「environ 471,60 euros」→「340 euros, selon le baromètre Cofidis / CSA de novembre 2026」；随后 core-fr fix4 渲染（18:36）把新句写进核心 SVG。实测：当前核心 P2 有 `340 euros` 无 `471,60`、P6 有 `annulée par le Sénat` 无 `rétablie par le Sénat`；本版恰好反过来（P2 有 `471,60`、P6 有 `rétablie par le Sénat`），源码 grep 亦然（本版 `content12.py` 含 `471,60` 1 处、`content56.py` 含 `rétablie par le Sénat` 1 处；核心均为 0 处）。
- 本版 SVG 与 round4 对象逐字节相同，而 round4 当时对 fix3 核心跑同一审计为 **PASS**（326 条 0 变化、新增数字 0）。FAIL 的全部三项恰好就是 fix4 的两处改动，别无其他。
- 处理：**本轮未扩范围**。F7/F8 同步属另派任务——`core-fr/FIX4-LOG.md` §4.3 已写明「定稿后 fanout 全部 fr-* 版（11 个扩散版）+ 重渲染 + 重校 P2/P6」由协调员另派；改动冻结法语正文两段、涉及 P2/P6 版面重排，超出本次 Q63 派单。提请协调员注意：round5 全量重校时同一审计仍会 FAIL，直到 F7/F8 同步落地；Q63 本身已修净（§四），不与此混淆。
- WEEKLY-KIT §四已按本次实测更新（web SHA/尺寸、Latin 259、审计 FAIL 及归因）。

## 七、结论

- Q63 修复完成：源码 1 行已改对（上一任改的，本轮核验未重改），全量重渲染完成，五层核验与全部机械门禁（除 §六所述核心侧同步缺口外）全绿。
- 本版仍未定稿：须协调员另派 round5 一整轮全量重校（SOP §8.4）；且 round5 之前（或并行）须另派 F7/F8 同步，否则 `audit_freeze_diff` 仍 FAIL。
