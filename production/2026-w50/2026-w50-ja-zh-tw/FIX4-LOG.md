# FIX4-LOG — 日语核心 Q51 题干加比赛限定（NHK杯で、）

- 刊期：2026-w50（2026-12-07–2026-12-13），VOL.7
- 修复：2026-12-05 10:17–10:55 UTC（源码改动 + 重渲染 + 全部门禁）；本 LOG 与 KIT 更新由接续核验员 2026-12-05 11:47–12:00 UTC 补写（源码与产物未再动）。
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-core-ja-fix2/`（沿用名；见编号说明）
- 核心目录：`/home/hatch/workspace/weekly-git/production/2026-w50/core-ja/`
- 问题来源：ja-de proofread-round3.md（2026-12-05，唯一问题 M1）。

## 0. 编号说明

本修复在生产序列中为 **FIX4**：FIX1（2026-12-02，GP 积分 6 战→2 战，`FIX1-LOG.md` 在本目录）、
FIX2（2026-11-30，见 `scratch-ja-fix2/FIX2-LOG.md`）、FIX3（2026-11-30，见
`scratch-ja-fix3/FIX3-LOG.md`）。2026-12-05 的修复员沿用了 `scratch-core-ja-fix2`
工作目录名（该目录内另有一份 2026-12-02 的 F2 核实 LOG，结论为不修），为避免与既有
FIX2/FIX3 记录重名，本生产 LOG 记为 FIX4。FIX4 之前无 FIX4 记录。

## 1. 问题（已核实）

P4 A 节理解题 Q51 题干无比赛限定：纸面「千葉百音は何位ですか。 A. 2位 B. 1位 C. 3位」，
答案键 A（2位）。但正文同页两处直接给出不同名次——P4 正文「日本の女子は、3人が出ます。
島田麻央は30点で1位、中井亜美は30点で2位、千葉百音は28点で3位です。」（系列赛积分榜，
千葉百音 3 位）与「NHK杯は……千葉百音は214.57点で2位です。」（NHK 杯，2 位）——
B 选项（1位）亦有正文依据（日本女子系列赛第 1 为岛田麻央，Q49 已问；此处指 Q51 的
B「1位」与 C「3位」各有正文原句支撑，见 round3 报告 §M1）。选项唯一性不成立。
唯一修复：题干加比赛限定。答案键 A 不变，其余 149 题不受影响。

## 2. 改动（最小改法，仅一处源码）

- `content34.py:200`（P4 A 节 Q51）：
  `千葉百音は何位ですか。 A. 2位　B. 1位　C. 3位`
  → `NHK杯で、千葉百音は何位ですか。 A. 2位　B. 1位　C. 3位`
- 答案键不变（仍为 A：`e.ex("B1", "单选", "A", "千叶百音第2名", …)`）。
- 改后全仓核查：旧题干（无「NHK杯で、」前缀）在核心源码中 0 处；新题干恰 1 处。

## 3. 重渲染（2026-12-05，单锁协议）

- 锁：只取 goals 侧 `hidden_files/w50/render.lock.d`（mkdir + owner.txt 验 token 后释放）；
  未查/未取 `weekly-git/tools/render.lock.d`。第一次等锁 10:18–10:38 超 1200 秒上限后
  干净退出（未碰他人锁），第二次 10:38:11Z 起等，10:51:04Z 取到
  （锁主 `core-ja-fix2-m1-2026-12-05T10:38:11Z pid=39831`；前一锁主
  `zh-cn-sync-A-20261205-1016-pid38871`）。渲染前内存 available 1176 MB、取锁后
  1130 MB（均高于 500 MB 门）；磁盘 99G 已用 / 51G 可用。
- `run.py` RC=0（10:51:04–10:51:19Z，TOTAL 150，A2 48 / B1 75 / B2 27；
  页 10/18/18/18/18/18/12/38；0 FLOW OVERFLOW / 0 HEAD TOO WIDE）→
  `render.py` RC=0（10:51:19–10:51:41Z）→ `tools/webpdf.py` RC=0
  （10:51:41–10:52:27Z，48,375 text bytes）→ `.text.md` 从终版 SVG 重导出
  （10:55:19Z，51,256 字节，4639 行）。锁 10:52:27Z 验 token 后释放。
- 日志：`scratch-core-ja-fix2/render-fix2.log`（+ `run-fix2.log` /
  `render-fix2-render.log` / `webpdf-fix2.log` / `gates-fix2.log`）。

## 4. 新产物（旧产物对照）

| 产物 | 旧 SHA-256 / 字节（FIX1 产物） | 新 SHA-256 / 字节 |
|---|---|---|
| print `Lucerna-VOL7.pdf` | `ee3ac2573ac9bec81bf61d59e9aebe217205dcdade66efc7be7f01128dc9ccc4` / 19,560,699 | `66e310110322918f50468e4100cb18fd717ce181b84d557f685a46cae1337beb` / 19,560,692 |
| web `Lucerna-VOL7-web.pdf` | `80b23fa8505dba8623d60eff61fee973e3a6edfce1699def694a0ef860dc9b11` / 2,548,655 | `97263bd57550935c575681d138c83bba08a853cc60e8c35c4b90ea2db03f3517` / 2,548,653 |
| text `2026-w50-ja-zh-cn.text.md` | `5327b6db5b58c9cc236a940af4623af2813aed39e1ade1180461481f9ad739f8` / 51,245 | `a65a7cccc9bac935ef37066f9504b5f0eed43948d8032cdd912ea945f4caccd1` / 51,256 |

- SVG 哈希（改后，`freeze.py baseline` 8/8 验证）：仅 P4 变化，
  `b711677889ecb5bc550659db1922cde2a38c9deb38a1e0d4b828d3de9838e3d6`
  （改前 FIX1 态 `21ff15b496ccda42…`，见 KIT §8）；P1–P3、P5–P8 与 FIX1 逐字节一致
  （P6 `51580b7c…`、P8 `c9fe15e2…` 与 FIX1 相同）。

## 5. 五层核实：Q51 新题干（接续核验员独立复核，2026-12-05 11:47 UTC）

新题干在 SVG 与 `.text.md` 中因折行被拆成两行/两个文本节点，核查时按空白归一化后
计数；PDF 文字层（pdftotext 默认模式）为连续整串。

| 层 | 新题干「NHK杯で、千葉百音は何位ですか。」 | 旧题干（无前缀） |
|---|---|---|
| 源码 `content34.py:200` | 1 处 | 0 处 |
| SVG `svg/p4-supotsu.svg` | 1 处（`NHK` 文本节点 + `杯で、千葉百音は何位ですか。` 节点；freeze diff 证实） | 0 处 |
| print PDF 文字层 | 1 处 | 0 处 |
| web PDF 文字层 | 1 处 | 0 处 |
| `.text.md`（空白归一化） | 1 处 | 0 处 |

- 答案键仍为 A：`p8-extract-fix2.json` 的 keys[51] = A；P8 印刷键与 registry 一致。
- 其余 149 题：p8 compare vs 改前 P8 **CLEAN，keydiff=[]**；无任何其他题受影响。

## 6. 门禁（`run-gates-fix2.sh`，日志 `scratch-core-ja-fix2/gates-fix2.log`，ALL PASS，exit 0，2026-12-05 10:53–10:55:29Z）

| 门禁 | 结果 |
|---|---|
| freeze baseline（clean dir 重跑 run.py，8 SVG sha256） | 8/8 byte-identical |
| freeze diff（改前快照 `svg-prefix-fix2/` → 新 SVG） | 变更页仅 P4；增 2 串 / 减 1 串，恰为新题干两半 vs 旧题干一行；其余 7 页 0 变化；新增 CJK 3（杯/、/で），新增 Latin 1（NHK，为本次修复本身，非 stray 串） |
| p8.py extract --total 150 | noted set **150/150** |
| p8.py compare（改前 P8 vs 新 P8） | **CLEAN**，missing=[] extra_count=0 uncertain=[] **keydiff=[]** |
| p8.py compare（新 P8 vs 自身） | **CLEAN**，keydiff=[] |
| occlusion_audit.py --selftest | 自检 6/6（六类 planted 标记全触发，clean 对照静默） |
| occlusion_audit.py（全 8 页） | **0 flags** |
| boxtitle_check.py | 35 titles、483 body lines、**0 DEFECT、0 OBSERVE、0 marginal** |
| spill_sweep.py | 36 boxes、126 candidates、**0 SPILL**、126 OBSERVE（均为 informational 邻位注记，0 溢出） |
| ja-core-checks.py | 8 golden phrases BARE 各恰 2×；kinsoku 行首命中 0；P6 chart rects 验证 30/30/28/28/24 |
| ja-core-bandscan.py | top strip collisions ok；chart labels 5 条全部 clear |
| sweep-fix2.py（溢出扫查） | **0 flags**（right>1890 或 y>2690） |
| lines-fix2.py | 1128 visual lines → `ja-core-lines-fix2.txt` |
| export-textmd-core.py（从终版 SVG 导出，永不从 PDF） | `2026-w50-ja-zh-cn.text.md`：51,256 字节，4639 行；新题干（归一化）×1，旧题干 ×0 |
| pdf-check-fix2.py + pdftotext 三模式 | 见 §7 |

## 7. PDF 文字层与 P8 字号（门禁 16）

- print 与 web 两版逐页字符数完全一致：[2144, 2326, 1936, 2215, 1932, 1986, 2462, 5893]，
  合计 20,894（FIX1 为 20,887；P4 +7 即新题干「NHK杯で、」6 字 + 折行空格 1）；
  8 页非空字符多重集全部相等。
- pdftotext 三模式 print vs web 逐字节一致（`cmp` RC=0）：default 48,375 字节，
  `-layout` 87,658 字节，`-raw` 47,354 字节。web PDF 文字层非空且与 print 一致。
- P8 最小字号 **9.975 pt**（1364 spans，0 个低于 9.75 pt 底线），与 FIX1 持平；
  版面 1462.5×2025 pt，8 页。

## 8. 说明

- **修完不等于定稿。**本 LOG 只记录修复与门禁结果，不作定稿结论；定稿须另走全量校对
  （round6 由协调员另派）。ja-de 版的同题修复另见 `2026-w50-ja-de/FIX3-LOG.md`。
- **其余 10 版 ja 扩散版注意**：ja-pt/nl/ru（fanout-B）与 ja-ko/zh-cn/zh-tw（fanout-C）
  正在从 core-ja 扩散；若某版从旧核心复制了 `content34.py`，其 Q51 仍带旧题干，
  由各版自己的 round1 校对核查 Q51 是否带「NHK杯で、」限定（ja-de round3 已证明
  该检查能抓到此问题）。自本修复落地后从 core-ja 新复制的版自带新题干。
- 本轮未 commit、未 push、未跑 `node lint.mjs --write`、未手改 index.json、未跑
  insert.py、未发 Discord。WEEKLY-KIT.md §8 已追加本 FIX4 小节，§10 追加第 11 项。
