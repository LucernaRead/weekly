# SYNC-LOG — W50 zh-cn-it：核心 FIX4 人名同步（2026-12-05）

> 补记 2026-12-05：本日志原记 fix4 同步（§1–§6）；fix5 同步见新增 §7（2026-12-05 16:34–16:43 渲染，值已实测）。

**任务**：把 core-zh-cn FIX4（FIX4-LOG.md，2026-12-05 10:13 UTC 落地）同步进本版。
执行：2026-12-05 10:15–10:24 UTC，同步员 zh-cn-sync-B-fix4。脚本：
`hidden_files/w50/scratch-zh-cn-sync-B/wait-and-render.sh`（四版同一锁内串行，
本版第一位）。锁 token `zh-cn-sync-B-fix4-20261205T1015Z-pid17888`，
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
（历史校对记录 proofread-round1.md / FIX1-LOG.md 仍记旧名，那是修复记录本身，不改。）

## 2. 渲染

- `run.py` rc=0：TOTAL 150（A2 54 / B1 72 / B2 24）；FLOW OVERFLOW / HEAD TOO WIDE 0 条；
  P8 keys flow ends col/y: 3 2535.1（= 核心值）。
- `render.py` / `render_pdf.py` rc=0；8 张卡片 1950×2700。
- `webpdf.py` rc=0；`.text.md` 用 fan-out 通行导出器重导（SVG `<text>` 文档顺序）。
- SVG 字节差分（旧快照 vs 新渲染）：**仅 p3 变化**，
  p3 `01c46e77b25f23da` → `10398d849cb2f23`；其余 7 张字节一致。

## 3. 三产物 SHA（同步后，2026-12-05 10:24 UTC 实测）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print PDF `Lucerna-VOL7-zh-cn-it.pdf` | 20,457,467 B | `0dd0a39f0aeaf996c888f16bd25b8a02d568e731321ed269ac828016637475ef` |
| web PDF `Lucerna-VOL7-zh-cn-it-web.pdf` | 2,598,981 B | `0cc0d9673ffb7c492260fc1c870cbeb1edcd61565465d8041ace7c497da70257` |
| `.text.md` `2026-w50-zh-cn-it.text.md` | 51,565 B，3,955 行 | `f4cd743b2a4b3dc672d2557cdaff80d638adc9811c4b9c7f502a87206760a054` |

修前三产物（FIX1-LOG §5）：print `1c1df1ed…f98258`（20,458,085 B）/
web `38a62de2…e5280d3a`（2,600,500 B）/ text `2e79db9c…8d953`（51,565 B）。

## 4. 门禁结果（日志在 `hidden_files/w50/scratch-zh-cn-sync-B/it/`；`fail_ed=1` 仅因下述两项预期/既存 rc=1）

- freeze baseline：**通过，8/8** SVG 字节一致。
- freeze diff 旧版 vs 新版 `--strict-cjk`：**rc=1，逐字审计结论为 0 意外（与核心 FIX4-LOG §4 同款处理）**。
  仅 p3 +1/−1 串（「卡根和硖合宪三：他们发现了不对称」换「卡甘和菅井贤藏：他们发现了不对称」——旧 SVG 文本切分记为菅井贤藏），
  新增 CJK 5 字 {合、三、根、硖、宪}，全部对应两处有意替换；新增 Latin 串 0 条；
  每页 CJK 总数不变；P1/P2/P4/P5/P6/P7/P8 零变化。
- freeze diff vs 已修核心 `--strict-cjk`：**rc=1，既存（修前已是 rc=1）**。新增 CJK 8 字
  {江、浙、轮、次、京、预、报、据}（P1/P4/P8 读者层引用的中文名，与本次改动无关；
  旧版对核心同样 rc=1，新增 CJK 13 字——本次同步把 p3 的 5 个旧错名字符清掉，13→8）；
  新增 Latin 562 条（= FIX1-LOG 记载值，读者层意语，无变化）。
- p8 extract / compare：**通过**。extract 150/150；compare CLEAN
  （missing=[]、extra_count=0、uncertain=[]、keydiff=[54, 112]）。
  keydiff [54, 112] 为既存：本版 Q54/Q112 键与核心不同（核心 FIX1 的键改动尚未同步进本版），
  不属本次 fix4 范围，留待相应同步处理，不得顺手改。
- occlusion：**通过，0 flags**（自检 6 类全触发）。
- boxtitle：**rc=1，既存**。1 DEFECT：P5 标题 'Un giorno, tre cose' 右溢 +72.1 px。
  该值与 FIX1-LOG §6 记载逐值相同（当时记为 OBSERVE）；p5 SVG 新旧字节一致，
  本次改动未碰 P5。工具现标 DEFECT 只因核心参照值变了（核心同题现为 −18.0 px，
  FIX1 时为 +99.1 px），本版绝对值未动。既存问题，留待重校裁定，不属 fix4。
- spill sweep：**通过，0 SPILL**（33 boxes、90 candidates、90 OBSERVE）。
- print/web 文字层一致：**通过**。pdftotext 各 106,244 字节，SHA-256 相同
  （`b967d99b9fbafeb29779dbc6662edd1985abfdf6461fc517c886a1d45ee92a4b`），`cmp` IDENTICAL。
- P8 答案区字号：**通过**。316 个文字段，最小 9.98 pt，低于 9.75 pt 者 0 处。
- TO-FILL：PDF 文本 5 次，均为 2 项既存有意占位（12月4–6日 CBA 赛果、12月5日电影首周末反响），本次未动。
- 旧串核查：PDF 文本「相井健三/菅井贤藏/卡甘」0 次；「硖合宪三」1 次（P3 正文）。

## 5. 8 卡目检（逐版看过；图板 `hidden_files/w50/scratch-zh-cn-sync-B/qc/sheet-it.png`，P3 裁图 `qc/p3-crop-it.png`）

- P1 头版：干净。刊头、头条、数字框、日历、目录、快讯齐全，无溢出/遮挡。
- P2 生活：干净。图片与出处、词语卡、练习齐全。
- P3 文化：干净，无溢出/遮挡；**修正句在版面中段清晰可见：「化学奖给了亨利·卡根和硖合宪三：他们发现了不对称合成里的非线性效应和自催化。」**
- P4 体育：干净。赛程表 + TO-FILL 行齐全，图片与出处齐全。
- P5 青年：干净；P5 标题右溢为 §4 既存 boxtitle 项（数值与 FIX1 相同），本次未变。
- P6 深读：干净。气温距平图三根柱子方向正确，图注完整。
- P7 词语：干净。三栏 + 诊所 + 句式 + 读者园地 + 金句 + 下期预告齐全，预告框不压页脚线。
- P8 测验与答案：干净。A–F 六组 + 全部答案 1–150 齐全，字号虽小但清晰可读。

## 6. 状态

同步完 ≠ 定稿。本版须由独立校对从头再做一轮全量校对（SOP §8）零问题才算定稿；
§4 的既存项（boxtitle P5、keydiff [54, 112]、freeze vs 核心 8 CJK）请重校一并裁定。
未 commit、未 push、未跑 lint --write、未发 Discord。

## 7. fix5 同步（2026-12-05，核心 fix5 一字替换同步）

**任务**：把 core-zh-cn fix5（`content56.py:106`「最后两周，全力以赴」→「最后一周，全力以赴」）同步进本版。
执行：2026-12-05 16:34–16:43 UTC，同步员 zh-cn-sync-B（fix5）。锁 token
`zh-cn-sync-b-fix5-it-20261205-pid15310`，16:34:48Z 取锁，16:43:03Z 完成
（`wait-and-render.log` 末行 `edition zh-cn-it done 2026-12-05T16:43:03Z fail_ed=1`，
见下文 `fail_ed=1` 解释）。

### 7.1 改法（源码仅第 106 行一处；其余源码一字未动）

| # | 改前 | 改后 |
|---|---|---|
| 1 | 「最后两周，全力以赴」 | 「最后一周，全力以赴」 |

证据：`content56.py.before-fix5` vs 现盘 `content56.py` 单行 diff 仅第 106 行一处不同
（`diff rc=1`，唯一差异即该行）。Q81 键未变：键行仍为 `["b", "d", "a", "c"]`
（冲刺 → a），P8 答案 81. a 不受影响。fix4 人名仍在位：`content34.py` / p3 SVG /
`.text.md` 中「硖合宪三」各 1 次、「卡根」1 次；旧名「相井健三 / 菅井贤藏 / 卡甘」
在源码、SVG、`.text.md` 中均为 0 次。

### 7.2 渲染（`run.py` / `render.py` / `render_pdf.py` / `webpdf.py` / `.text.md` 导出全部 rc=0）

- `run.py` rc=0：TOTAL 150（A2 54 / B1 72 / B2 24）；FLOW OVERFLOW / HEAD TOO WIDE 0 条。
- `render.py` / `render_pdf.py` rc=0；8 张卡片 1950×2700。
- `webpdf.py` rc=0；`.text.md` 用 fan-out 通行导出器重导（SVG `<text>` 文档顺序）。
- 渲染序列：SVG 16:34:59–16:35:59 → cards 16:36:05–16:36:43 → print PDF 16:38:46 →
  web PDF 16:41:23 → `.text.md` 16:41:25（UTC）。
- SVG 字节差分（vs KIT §3 所载 sync-C fix1 哈希）：**仅 p5 变化**，
  p5 `afc7b267fbe0…` → `4516e10b24c8…`；其余 7 张字节一致
  （p1 `0a616c7d6df4`、p2 `bba7757a1f2a`、p3 `10398d849cb2`、p4 `283a98599e19`、
  p6 `83a5e7b4e443`、p7 `f106fee85249`、p8 `90de9fa741b9`，与 KIT 逐值相同）。

### 7.3 三产物 SHA（同步后，2026-12-05 16:38–16:41 UTC 实测；现盘复测一致）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print PDF `Lucerna-VOL7-zh-cn-it.pdf` | 20,457,865 B | `24a1568ac4f637af6b25f9891b8e18509a1ddc79a2f68d858f8d56fa6eed3a1b` |
| web PDF `Lucerna-VOL7-zh-cn-it-web.pdf` | 2,600,080 B | `6f3dacfb69fb0f56bd4e3d7bd541d6fa758305a1b61e3806987c009dc92b5b72` |
| `.text.md` `2026-w50-zh-cn-it.text.md` | 51,619 B，3,957 行（`wc -l`；导出器口径 3,958 行） | `b47245ea62c3cb965432d6098efb03b18f05c2f130fc321e5c0002d4f7ddba18` |

改前三产物（sync-C fix1，KIT §3 / §12）：print `77318b0b…3256c`（20,457,869 B）/
web `9cddb0b2…4f017`（2,600,086 B）/ text `4ca9a2d7…3a9d`（51,619 B）。
差异量级正是一字替换的预期量级（print −4 B、web −6 B、text 同字节数不同 SHA）。

### 7.4 五层核实（新串「最后一周」/ 旧串「最后两周」）

| 层 | 新串 | 旧串 | 说明 |
|---|---|---|---|
| 源码 `content56.py` | 2（第 22 行正文 + 第 106 行选项） | 0 | ✓ |
| SVG（8 张合计） | 1（仅 p5 选项串；正文句在 p5 SVG 内按行切分，非连续串） | 0 | ✓ |
| print PDF 文字层 | 2（正文 + 选项 a） | 0 | ✓ |
| web PDF 文字层 | 2（正文 + 选项 a） | 0 | ✓ |
| `.text.md` | 2（第 1894 行正文 + 第 2190 行选项） | 0 | ✓ |

旧串残留说明：全版目录 grep「最后两周」仅命中历史校对记录
（`proofread-round3.md` 观察项，记录的是 fix5 前的旧措辞），属修复记录本身，
不在版面产物链上；活树（*.py / svg / cards 文字 / PDF 文字层 / .text.md）0 命中。

### 7.5 门禁结果（日志在 `hidden_files/w50/scratch-zh-cn-sync-b/it/gates/`；产品 SHA 在同目录 `products-sha.txt`）

- freeze baseline：**通过，8/8** SVG 字节一致，rc=0。
- freeze diff vs 已修核心 `--strict-cjk`：**通过，rc=0**；新增 CJK 0，新增 Latin 562
  （读者层意语，预期内）。
- freeze diff 旧版 vs 新版 `--strict-cjk`：**rc=1，逐字审计通过**。仅 p5 +1/−1 串
  （「最后一周，全力以赴」换「最后两周，全力以赴」），新增 CJK 1 字 {一：1}，
  新增 Latin 串 0 条，各页 CJK 总数不变；「一」字在旧版 P1 SVG 已有 23 处，
  全书层面无新增 CJK 字。工具按页口径报 FAIL，属预期内，与核心 FIX5-LOG §6.4 /
  round6 §4 的审计结论逐字相同，按 fix / fix3 / fix4 先例处理，**不阻断**。
  此即 `fail_ed=1` 的唯一来源（见 §7.6）。
- p8 extract / compare：**通过**。extract 150/150；compare CLEAN
  （missing=[]、extra_count=0、uncertain=[]、keydiff=[]）。
- occlusion：**通过，0 flags**（自检 6 类全触发）。
- boxtitle：**通过，0 DEFECT、0 OBSERVE**，rc=0（53 titles、518 body lines）。
- spill sweep：**通过，0 SPILL**，rc=0（33 boxes、90 candidates、90 OBSERVE；
  3 条 [observe] 均为 P7 既有 `… — prima X, poi Y.` 句式框，与本次改动无关）。
- head_check：**通过，0 defects**，rc=0。
- print/web 文字层一致：**通过**。`pdftotext -layout` 各 106,651 字节，SHA-256 相同
  （`e7aecee60ced5257760b447df8fc66c915b776993d038cd75714cb0c75ce2197`），`cmp` IDENTICAL；
  逐页亦全部一致。
- P8 答案区字号：**通过**。答案区 317 个文字段，最小 9.98 pt，低于 9.75 pt 者 0 处
  （整页探针 791 段，最小值相同）。
- TO-FILL：PDF 文字层 5 次、`.text.md` 5 处，均为 2 项既存有意占位，本次未动。

### 7.6 `fail_ed=1` 解释（渲染成功，不是渲染失败）

`STATUS.txt`（`scratch-zh-cn-sync-b/STATUS.txt`）`EDITION it fail_ed=1` 的唯一失败项
是 §7.5 的 freeze diff 旧版 vs 新版 `--strict-cjk` rc=1（预期内一字替换，逐字审计 0 意外）；
渲染五步（`run.py` / `render.py` / `render_pdf.py` / `webpdf.py` / `.text.md` 导出）
在 `wait-and-render.log` 里均为 rc=0，其余全部 gate 均为 rc=0。同一 STATUS.txt 里的
`EDITION ja STATUS=TIMEOUT` 指 zh-cn-ja 版（等锁超时），与本版无关。

### 7.7 既存遗留清零注记

fix4 轮的三项既存遗留（§4：boxtitle P5 +72.1 px、keydiff [54, 112]、freeze vs 核心
新增 CJK 8 字）已由 sync-C fix1 清掉；fix5 轮复测仍为清零状态
（boxtitle 0 DEFECT、keydiff []、freeze vs 核心新增 CJK 0）。
独立核验（`SYNC-VERIFY-2026-12-05.md` §5）与 round4 校对（`proofread-round4.md` §5、§7）
均逐值复核确认。

### 7.8 状态

同步完 ≠ 定稿——但本版随后已由 round4 全量校对定稿：2026-12-05 19:27 UTC，
round4 一整轮全量校对零问题（SOP §8），结论定稿（见 `proofread-round4.md`）。
未 commit、未 push、未跑 lint --write、未发 Discord。
