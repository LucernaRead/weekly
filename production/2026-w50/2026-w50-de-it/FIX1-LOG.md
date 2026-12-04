# FIX1-LOG — de-it: core-de FIX1 同步收尾（Donnerstag, dem 10. Dezember）

- Woche: 2026-w50（刊期 2026-12-07–2026-12-13，VOL.7）
- Edition: `production/2026-w50/2026-w50-de-it/`（目标语德语，读者语意大利语）
- Datum: 2026-12-02（UTC）
- Bearbeiter: de-it fix1 closeout
- Scratch（本次收尾）: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-de-it-fix1-closeout/`
- 旧 scratch（fix1 渲染 + 首轮门禁）: `…/hidden_files/w50/scratch-de-it-fix1/`

## 1. Fix 内容（core-de FIX1 同步）

核心事实错误（见 `core-de/FIX1-LOG.md`）：Deutschlandticket 退订截止日
2026-12-10 是**周四**，但 P2 三处写成「Mittwoch, dem 10. Dezember」。
同步到本版 `content12.py` 三处：

| 处 | 位置 | 旧 | 新 |
|---|---|---|---|
| 1 | :169 正文 | …muss bis **Mittwoch, dem 10. Dezember**, kündigen. | …muss bis **Donnerstag, dem 10. Dezember**, kündigen. |
| 2 | :181 P2 框 | Kündigen bis **Mittwoch, 10. Dezember**! | Kündigen bis **Donnerstag, 10. Dezember**! |
| 3 | :241 Achtung 段 | …muss bis **Mittwoch, dem 10. Dezember**, bei der Bahn sein. | …muss bis **Donnerstag, dem 10. Dezember**, bei der Bahn sein. |

另有一处同句本就正确、未动：P3 电影句 `content34.py:22`
「Am Donnerstag, dem 10. Dezember, startet „Der Kater mit Hut"」。
日期 10. Dezember 本身正确未变（bahn.de：每月 10 日前可退订当月）。

**时间线核实**：`content12.py` 最后写入为 2026-12-01 16:47 UTC，
23:00 同步重渲（sync-A）已含 fix1——实测：23:00 版 `p2-leben.svg`
（`scratch-de-sync-A/freeze-baseline-A-it/build-copy/svg/`）与当前版
逐文本元素 diff 为 0 处，`Donnerstag, dem 10. Dezember`（归一化后）2 处、
框句 1 处、旧串 0 处，与当前一致。13:54 重渲是对同一内容的重新渲染，
非 fix1 首次落盘。

## 2. 重渲染（13:52–13:56 UTC，`scratch-de-it-fix1/it-render.log`）

- 锁：共享渲染锁 noclobber 取锁，5 秒前台轮询，13:52:35 取到
  （前有 `de-ja-fix2-render` 占用至 13:52:30 左右），13:56:18 验 token 后释放。
- `render.py` rc=0：print PDF `Die-Lucerna-VOL7-de-it.pdf` 14,188,966 字节，
  13:54:42；8 张 cards 重渲（13:52–13:53）。
- `webpdf.py` rc=0：web PDF `Die-Lucerna-VOL7-de-it-web.pdf` 1,674,813 字节，
  文字层 46,657 字节，13:56:15。
- `run.py` 未重跑（源码自 04:11 `run.py` 后未动；`it-run-fix1.log` 04:11，
  TOTAL 150，0 FLOW OVERFLOW）。

## 3. 门禁（首轮 13:59 未跑完，本次收尾全量重跑，全绿）

首轮（`scratch-de-it-fix1/gates-fix1-run.log`，13:59）只跑了 4/10 门：
freeze baseline、freeze diff、p8 extract、p8 compare（均为 rc=0），
`occlusion-fix1-it.log` 为 0 字节空文件，boxtitle / spill / textmd /
`run_gates_de.py`（`gates-fix1.log`）均无输出。本次收尾在新 scratch
完整重跑 `run_gates_fix1.py`（`gates-fix1-closeout-run.log`），
8 条命令全部 rc=0，`FIX1 GATES DONE`：

| 门禁 | 结果 |
|---|---|
| freeze baseline `--build` | **8/8 SVGs byte-identical**（副本重建与出品逐字节一致；核心 SVG 未被改动） |
| freeze diff core-svg vs edition-svg | rc=0；新增拉丁 334（意语讲解层，预期内）；CJK +6（全角空格 U+3000） |
| p8 extract `--total 150` | **150 of 150 noted** |
| p8 compare core vs edition | **CLEAN**（missing=[]、extra=[]、keydiff=[]） |
| occlusion_audit | 自检 OK（6 类 planted 全触发，干净对照静默）；**0 flags** |
| boxtitle_check | 28 框题 / 230 正文；**0 DEFECT，0 OBSERVE，0 marginal** |
| spill_sweep | 32 框，73 候选；**0 SPILL**（73 OBSERVE 为提示性记录，非缺陷） |
| sweep_text_overflow | **0 flags** |
| print/web 文字层比较（PyMuPDF 位置排序 + pdftotext） | 8 页逐页 identical=True；pdftotext 各 46,657 字节，byte-equal=True |
| P8 答案区最小字号 | **9.75 pt**（keys-zone 与整页最小值均为 9.75 pt，恰在 SOP §1.1 下限上，通过） |
| .text.md 核查 | Q91 键 A 在答案行（`91. A (la data è fissata)`）；`die Kerze = la candela` 在位；`luce di cera` 0 处；编号行 1–150 见注 * |

\* **注——编号行启发式假阳性**：`textmd_check` 的 `^(\d+)\.\s` 正则
在 `.text.md` 中捞到 150 个不同数字，但集合为 1–149 + **2027**
（「1. Januar 2027」换行后 `2027.` 落在行首），故报 `missing=[150]`。
第 150 题真实存在：答案行 `150. offene Aufgabe (da valutare liberamente)`；
权威门禁 p8 extract 150/150、p8 compare CLEAN 已证编号完整。
此为提取启发式缺陷，与 fix1 无关（fix1 未动任何练习编号），不触发重渲染。

## 4. 五层核查（fix1 三处在位、旧串 0 残留）

核查脚本：`scratch-de-it-fix1-closeout/five_layer_check.py`
（空白归一化后计数；SVG/PDF 文字天然按渲染行断开，须归一化后比对）。

| 层 | 「Donnerstag, dem 10. Dezember」 | 框句「Kündigen bis Donnerstag, 10. Dezember!」 | 「Mittwoch, dem 10. Dezember」 |
|---|---|---|---|
| 源码 `content*.py` | **3**（:169、:241、P3 :22） | **1**（:181） | **0** |
| SVG（8 张，标签剥离后归一化） | **3**（P2 ×2、P3 ×1） | **1**（P2） | **0** |
| print PDF（分栏 span 重建，见下） | **3**（P2 文章、P2 Achtung、P3 电影）+ 框句 | **1** | **0** |
| web PDF（同上，与 print 逐句一致） | **3** + 框句 | **1** | **0** |
| `.text.md` | 1 处直接拼接（P2 文章句）；其余 2 处词全在位、被分栏交错隔开（见注） | 词在位（L232），被交错隔开 | **0** |

- **PDF 层方法**：`pdftotext` 默认输出与 PyMuPDF `sort=True` 都会把
  德语正文与同 y 带的意大利语讲解栏交错（如 `Am Donnerstag, der man die
  anderen anzündet. dem 10. Dezember,`），故改用按栏 span 重建
  （`debug_join.py` 思路：取同栏 x 带内 span，按 y、x 排序拼接）：
  P2 文章句「kündigen will, muss bis Donnerstag, dem 10. Dezember,
  kündigen.」、框句、Achtung 句、P3 电影句四句在 print 与 web 中
  **逐字一致、在位**。交错是三栏并行版式的提取伪影，非内容缺陷。
- **其余 Mittwoch 均为合法他日**：SVG/PDF/`.text.md` 中的 `Mittwoch`
  均为 12-02（周三，预测/练习句）、12-08/09（周二/周三欧冠句）
  或泛指（「erschienen an einem Mittwoch」），与 12-10 无关；
  源码层旧串 0 处（`proofread-round*.md` 与 KIT 历史节引用旧串为例证，
  非生产层，不计）。
- `.text.md` 注：该文件为分栏交错式导出，P2 Achtung 句与 P3 电影句
  在其中被意语栏文字隔开，但全部词在位、无旧串；权威层（源码/SVG/PDF）
  已证四句完整。

## 5. 与 KIT §9 的 SHA 对照（刷新前 → 刷新后）

自 23:00 同步重渲以来，**唯一内容变化**是 P7 一行（round2 校对，
`content7.py` 01:45）：`die Kerze = una luce di cera` →
`die Kerze = la candela`（-6 字节，正好解释文字层 46,663 → 46,657；
其余 7 张 SVG 文本元素 0 变化）。其余 PDF/SVG 哈希变化均为重渲产物
（时间戳/压缩），内容与 23:00 版一致。

| 文件 | §9 旧值（23:00） | 当前实测（13:56 重渲） |
|---|---|---|
| print PDF | 14,188,975 B，`03d127a0…` | **14,188,966 B，`b577dfaa59a2a67d802020823f400d8fb53e9a2ccf75b951116e7fe0ebc4d226`** |
| web PDF | 1,674,815 B，`7ae15141…` | **1,674,813 B，`b7d3bfe42153f4898aef0a8e84fe0860703986cb1d3f852ebe015191d7869c59`** |
| `.text.md` | 45,442 B，`6c110896…` | 未变（13:25 KIT 刷新已更新） |
| `ABSTRACT.txt` | `a940d3ea…` | 未变 |
| `cards/p7-sprache.png` | 822,067 B | **821,884 B**（其余 7 张未变） |
| `svg/p7-sprache.svg` | `96c3b214…` | **`5889d69f7222626dcb528b21958a4bdeb7833362d9ef48a2b67fcbb7b062634d`**（其余 7 张未变） |

KIT §9 已按上表刷新（标题改为 2026-12-02 13:56 fix1 重渲后实测值，
门禁日志指向本次收尾 scratch）；§1 文字层字节数同步改为 46,657。
「同步刷新」「§7」等带时间戳的历史节未动（23:00 快照）。

## 6. 未做

- 未重渲染以外的任何产物改动；未跑 `insert.py`；未 `commit`/`push`；
  未跑 `lint --write`；未手改 `index.json`；未动核心文件与他版。
- de-it round4（独立校对轮）由协调员另派，本收尾不等同定稿。
