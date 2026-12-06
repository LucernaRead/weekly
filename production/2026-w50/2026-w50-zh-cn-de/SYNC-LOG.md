# SYNC-LOG — W50 zh-cn-de：核心 FIX4 人名同步（2026-12-05）

**任务**：把 core-zh-cn FIX4（FIX4-LOG.md，2026-12-05 10:13 UTC 落地）同步进本版。
执行：2026-12-05 10:15–10:29 UTC，同步员 zh-cn-sync-B-fix4。脚本：
`hidden_files/w50/scratch-zh-cn-sync-B/wait-and-render.sh`（四版同一锁内串行，
本版第三位）。锁 token `zh-cn-sync-B-fix4-20261205T1015Z-pid17888`，
10:21:05 取锁（前持有者正常释放后 noclobber 取到，未动 stale 锁），
10:30:52 四版全部完成后释放（只删 owner.txt，目录保留）。取锁时可用内存 909 MB。

## 1. 改法（`content34.py:26` 同一行两处译名；其他源码一字未动）

| # | 改前 | 改后 |
|---|---|---|
| 1 | 「相井健三」 | 「硖合宪三」 |
| 2 | 「亨利·卡甘」 | 「亨利·卡根」 |

改后句：「化学奖给了亨利·卡根和硖合宪三：他们发现了不对称合成里的非线性效应和自催化。」
改后 grep 核实：`content34.py`「相井健三/菅井贤藏/卡甘」0 次，「硖合宪三/卡根」1 次；
渲染后全活树（*.py / svg / cards / PDF 文本 / .text.md）旧名 0 命中。
（历史校对记录 proofread-round1/round2.md、FIX1-LOG.md、RENDER-LOG.md 仍记旧名，
那是修复记录本身，不改。）

## 2. 渲染

- `run.py` rc=0：TOTAL 150（A2 54 / B1 72 / B2 24）；FLOW OVERFLOW / HEAD TOO WIDE 0 条；
  P8 keys flow ends col/y: 3 2550.5。
- `render.py` / `render_pdf.py` rc=0；8 张卡片 1950×2700。
- `webpdf.py` rc=0；`.text.md` 用 fan-out 通行导出器重导（SVG `<text>` 文档顺序）。
- SVG 字节差分（旧快照 vs 新渲染）：**仅 p3 变化**，
  p3 `869fd94b3abe5d18` → `27deb9f0cff2f8c4`（16 位缩写）；其余 7 张字节一致。

## 3. 三产物 SHA（同步后，2026-12-05 10:29 UTC 实测）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print PDF `Lucerna-VOL7-zh-cn-de.pdf` | 20,467,452 B | `5d501d6effc33c44345d04463549e99507e9dc4b9d07a65a2c74d078de8cac04` |
| web PDF `Lucerna-VOL7-zh-cn-de-web.pdf` | 2,611,257 B | `dd3affeeabd344e02b9a48e230fa72db2b8a1aca2ddb79745d7720b453761e32` |
| `.text.md` `2026-w50-zh-cn-de.text.md` | 51,737 B，3,969 行 | `b55d97678bd332dbb333137adeeb097bcd15e5ea50cbbc81b81844dc94181b54` |

修前三产物（2026-12-05 04:23 fix1b 渲染）：print `a8929e99…287`（20,467,499 B）/
web `33341a2b…5079`（2,612,374 B）/ text `cf7d2703…3d`（51,737 B）。

## 4. 门禁结果（日志在 `hidden_files/w50/scratch-zh-cn-sync-B/de/`；`fail_ed=1` 仅因 freeze diff 旧版 vs 新版的预期 rc=1，其余全绿）

- freeze baseline：**通过，8/8** SVG 字节一致。
- freeze diff 旧版 vs 新版 `--strict-cjk`：**rc=1，逐字审计结论为 0 意外（与核心 FIX4-LOG §4 同款处理）**。
  仅 p3 +1/−1 串（「卡根和硖合宪三：他们发现了不对称」换「卡甘和相井健三：他们发现了不对称」），
  新增 CJK 4 字 {合、根、硖、宪}，全部对应两处有意替换；新增 Latin 串 0 条；
  每页 CJK 总数不变；P1/P2/P4/P5/P6/P7/P8 零变化。
- freeze diff vs 已修核心 `--strict-cjk`：**通过，rc=0**。新增 CJK 0 字；
  新增 Latin 576 条（读者层德语，预期）。
- p8 extract / compare：**通过**。extract 150/150；compare CLEAN
  （missing=[]、extra_count=0、uncertain=[]、keydiff=[]）。
- occlusion：**通过，0 flags**（自检 6 类全触发）。
- boxtitle：**通过，0 DEFECT**（53 titles、526 body lines，0 DEFECT、0 OBSERVE、0 marginal）。
- spill sweep：**通过，0 SPILL**（33 boxes、96 candidates、96 OBSERVE）。
- print/web 文字层一致：**通过**。pdftotext 各 104,997 字节，SHA-256 相同
  （`e1288041a5496d6cd012eca4fafbcd18569ab44b09e83bb7b4e6394059fc9617`），`cmp` IDENTICAL。
- P8 答案区字号：**通过**。319 个文字段，最小 9.98 pt，低于 9.75 pt 者 0 处。
- TO-FILL：PDF 文本 5 次，均为 2 项既存有意占位（12月4–6日 CBA 赛果、12月5日电影首周末反响），本次未动。
- 旧串核查：PDF 文本「相井健三/菅井贤藏/卡甘」0 次；「硖合宪三」1 次（P3 正文）。

## 5. 8 卡目检（逐版看过；图板 `hidden_files/w50/scratch-zh-cn-sync-B/qc/sheet-de.png`，P3 裁图 `qc/p3-crop-de.png`）

- P1 头版：干净。刊头、头条、数字框、日历、目录、快讯齐全，无溢出/遮挡。
- P2 生活：干净。图片与出处、词语卡、练习齐全。
- P3 文化：干净，无溢出/遮挡；**修正句在版面中段清晰可见：「化学奖给了亨利·卡根和硖合宪三：他们发现了不对称合成里的非线性效应和自催化。」**
- P4 体育：干净。赛程表 + TO-FILL 行齐全，图片与出处齐全。
- P5 青年：干净。
- P6 深读：干净。气温距平图三根柱子方向正确，图注完整。
- P7 词语：干净。三栏 + 诊所 + 句式 + 读者园地 + 金句 + 下期预告齐全，预告框不压页脚线。
- P8 测验与答案：干净。A–F 六组 + 全部答案 1–150 齐全，字号虽小但清晰可读。

## 6. 状态

同步完 ≠ 定稿。本版须由独立校对从头再做一轮全量校对（SOP §8）零问题才算定稿。
本版门禁除 freeze 旧版 vs 新版的预期 strict-cjk FAIL 外全绿，是四版中最干净的一版。
未 commit、未 push、未跑 lint --write、未发 Discord。


---

# SYNC-LOG — W50 zh-cn-de：核心 FIX5 同步（2026-12-05）

**任务**：把 core-zh-cn build 5（fix5，FIX5-LOG.md）同步进本版。执行：2026-12-05
16:46:57–16:54:11 UTC，同步员 zh-cn-sync-a。脚本与全量日志：
`hidden_files/w50/scratch-zh-cn-sync-a/`（`wait-and-render-sync-a.sh`、
`wait-and-render.log`、`SYNC-LOG.md`、`de/render-sync.log`、`de/gates-sync.log`、
`de/freeze-diff.json`、`de.text.md.pre-sync`）。锁 token
`zh-cn-sync-a-de-20261205T1615Z-pid14652`，等锁约 31.5 分钟后取到，验 token 后释放。
取锁时可用内存 858 MB（渲染各步前 858–1,412 MB，≥500 MB 门）。

## 1. 改法（`content56.py:106` 一处；其他源码一字未动）

| 改前 | 改后 |
|---|---|
| `"最后两周，全力以赴",` | `"最后一周，全力以赴",` |

P5 D 词语配对 81. 冲刺，选项 a。改后 grep 核实：旧串 0 次，新串 2 处（line 22 正文
`冲刺最后一周` + line 106 选项）；键仍为 a（line 110 `["b", "d", "a", "c"]` 未动）；
line 111 讲解、line 23 注释栏未动。事先 grep 全部 FIX*/proofread 日志：此前无任何
fix 动过该串，无重复修风险。

## 2. 渲染

- `run.py` rc=0：TOTAL 150（A2 54 / B1 72 / B2 24）；overflow 0。
- `render.py` rc=0；print PDF 直接由 render.py 写出（未用 `render_pdf.py`）；
  8 张卡片 1950×2700。`webpdf.py` rc=0；`.text.md` 用 SVG 格式导出器重导，
  与同步前文件差 1 行（2191 行，仅修正句），旧文件备份于
  `scratch-zh-cn-sync-a/de.text.md.pre-sync`。
- SVG 字节差分（旧快照 vs 新渲染）：**仅 p5 变化**，
  p5 `ec162b57b63de60a126fff8a87300fdc1ff2e2407d86c81652ce8282ad1ae9a5` →
  `0231f95feab8f44e30cb535c2a2d48b9d6027b039eb7d4d3985039dccd21b3a0`；
  其余 7 张字节一致。

## 3. 三产物 SHA（同步后，2026-12-05 16:51 UTC 实测）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print PDF `Lucerna-VOL7-zh-cn-de.pdf` | 20,467,448 B（前 20,467,452 B，−4 B） | `b36084284696bc2f7272ecef94388f800adf38930c9c3289c9d0eeb108437f6f` |
| web PDF `Lucerna-VOL7-zh-cn-de-web.pdf` | 2,611,258 B（前 2,611,257 B，+1 B） | `137c0968df7bf50c9b4759ca7852bb62b7b79e024b03e6cb06c48f362737cca0` |
| `.text.md` `2026-w50-zh-cn-de.text.md` | 51,737 B，3,969 行 | `f104732e6feb9b037be62a6b6f2853ed584711a0db6f2724013305450212d394` |

## 4. 门禁结果（fail=0；freeze diff RC=1 为预期，见下）

- freeze baseline：**通过，8/8** SVG 字节一致，core integrity OK。
- freeze diff 旧版 vs 新版 `--strict-cjk`：**RC=1，逐字审计结论为 0 意外**。
  仅 P5 +1/−1 串（`最后一周，全力以赴` 换 `最后两周，全力以赴`），新增 CJK 1 字
  `{'一': 1}`，每页 CJK 总数不变（P5 1022→1022），新增 Latin 串 0；其余 7 页零变化。
- p8 extract / compare：**通过**。extract 150/150；compare CLEAN
  （missing=[]、extra_count=0、uncertain=[]、keydiff=[]）。
- occlusion：**通过，0 flags**（自检 6 类全触发）。
- gates.py：**通过，36 PASS，FAILURES: none，RC=0**。
- spill sweep：**通过，0 SPILL**（33 boxes、96 candidates、96 OBSERVE；
  2 处 [observe] 为既存 P7 `… — erst X machen, / dann Y.` 句式框）。
- print/web 文字层一致：**通过**。pdftotext 各 104,997 字节，SHA-256 相同
  （`bd54372eb3a77a9544f63eb0ef4ad95f560530c97b2f79139c206221932da8f1`），`cmp` IDENTICAL；
  8 页逐页 IDENTICAL。
- P8 答案区字号：**通过**。319 个文字段，最小 9.98 pt，低于 9.75 pt 者 0 处。
- TO-FILL：PDF 文本 5 次，均为既存有意占位，本次未动。
- 旧串核查：PDF 文本「最后两周，全力以赴」0 次；「最后一周，全力以赴」2 次
  （P5 正文 + P5 选项 a）；`.text.md` 新串 2 次、旧串 0 次。

## 5. 卡片目检（P1/P5/P8 逐张看过同步后 `cards/*.png`）

- P1 头版：干净。刊头、头条、数字框、日历、目录、快讯齐全，无溢出/遮挡。
- P5 青年：干净；**修正句在位清晰：D 词语配对 81. 冲刺，a.「最后一周，全力以赴」**；
  页顶正文「冲刺最后一周：准考证、考点、文具，三件事先准备好。」完好。
- P8 测验与答案：干净。A–F 六组 + 全部答案 1–150 齐全；答案 81 仍为 a 键。

## 6. 状态

同步完 ≠ 定稿。本版仍须另派 round2 版专属全量重校（SOP §8），零问题才算定稿。
未 commit、未 push、未跑 lint --write、未发 Discord。
