# SYNC-LOG — W50 zh-cn-pt：核心 FIX4 人名同步（2026-12-05）

**任务**：把 core-zh-cn FIX4（FIX4-LOG.md，2026-12-05 10:13 UTC 落地）同步进本版。
执行：2026-12-05 10:15–10:31 UTC，同步员 zh-cn-sync-B-fix4。脚本：
`hidden_files/w50/scratch-zh-cn-sync-B/wait-and-render.sh`（四版同一锁内串行，
本版第四位）。锁 token `zh-cn-sync-B-fix4-20261205T1015Z-pid17888`，
10:21:05 取锁（前持有者正常释放后 noclobber 取到，未动 stale 锁），
10:30:52 四版全部完成后释放（只删 owner.txt，目录保留）。取锁时可用内存 909 MB。

## 1. 改法（`content34.py:26` 同一行两处译名；其他源码一字未动）

| # | 改前 | 改后 |
|---|---|---|
| 1 | 「菅井贤藏」（fix 前旧错译，本版残留） | 「硖合宪三」 |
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
- SVG 字节差分（旧快照 vs 新渲染）：p3 变化（`de7eda9f0b847754` → `0c718a979b717291`，16 位缩写），
  **另有 p4、p8 两处变化——与本次人名改动无关，见 §2a**；其余 5 张字节一致。

## 2a. 附带变化：Q54 键（既存源码修复，盘上渲染件过期所致，非本次改动）

- p4 +3/−3 串（'6'×3 → '4'×2 + '7'×1）；p8 +1/−1 串：
  Q54「54. 6 — A época regular termina a 6 jun. de 2027.」→
  「54. 7 — A época regular termina a 7 abr. de 2027.」。
- 根因：本版源码 `content34.py:222` 早已是新键（7 / 7 abr. de 2027），但盘上旧 SVG/PDF
  仍是 2026-12-01 渲染的旧键（6 / 6 jun. de 2027）——渲染件落后于源码。
  本次全量重渲染把既存源码状态落到了产物上。我的改动只替换了 :26 行的两处人名
  （该行不含 Q54 字符串，不可能产生此变化），Q54 行本身一字未碰。
- 佐证：p8 compare vs 核心 keydiff 仅 [112]——Q54 现与核心一致；
  it/nl 两版 Q54 仍与核心不同（keydiff 含 54），属同一核心 fix3 键改动未同步，
  不属本次 fix4 范围。

## 3. 三产物 SHA（同步后，2026-12-05 10:31 UTC 实测）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print PDF `Lucerna-VOL7-zh-cn-pt.pdf` | 20,463,390 B | `782f1152c10c2cb5e69c67c97c694eb392e880d124ceb652bcb9cd97ad7cf9f2` |
| web PDF `Lucerna-VOL7-zh-cn-pt-web.pdf` | 2,606,261 B | `17be475f67b738ba739705a6f8da33824dfae0a186e948fd0936059cb05736d9` |
| `.text.md` `2026-w50-zh-cn-pt.text.md` | 51,467 B，3,961 行 | `7e71fdc95e33a40ed03100f82c84718e6541f1f6dd734d770407a55978d54795` |

修前三产物（FIX1-LOG §5）：print `877d338a…f89`（20,464,002 B）/
web `d31a116f…e20`（2,607,755 B）/ text `f6285d89…95`（51,467 B）。

## 4. 门禁结果（日志在 `hidden_files/w50/scratch-zh-cn-sync-B/pt/`；`fail_ed=1` 仅因下述两项预期/既存 rc=1）

- freeze baseline：**通过，8/8** SVG 字节一致。
- freeze diff 旧版 vs 新版 `--strict-cjk`：**rc=1，逐字审计结论为 0 意外（与核心 FIX4-LOG §4 同款处理）**。
  p3 +1/−1 串（「卡根和硖合宪三：他们发现了不对称」换「卡甘和菅井贤藏：他们发现了不对称」），
  新增 CJK 5 字 {合、三、根、硖、宪}，全部对应两处有意替换；另 p4/p8 的串变化
  均为 §2a 的 Q54 键（'6'→'4'/'7'，Latin 串 1 条）；新增 Latin 串 1 条（Q54 键）；
  每页 CJK 总数不变；P1/P2/P5/P6/P7 零变化。
- freeze diff vs 已修核心 `--strict-cjk`：**rc=1，既存**。新增 CJK 8 字
  {江、浙、轮、次、京、预、报、据}（P1/P4/P8 读者层引用的中文名，与本次改动无关）；
  新增 Latin 562 条（读者层葡语，无变化）。
- p8 extract / compare：**通过**。extract 150/150；compare CLEAN
  （missing=[]、extra_count=0、uncertain=[]、keydiff=[112]）。
  keydiff [112] 为既存：本版 Q112 键与核心不同（核心 fix3 的键改动尚未同步进本版），
  不属本次 fix4 范围，留待相应同步处理，不得顺手改。
- occlusion：**通过，0 flags**（自检 6 类全触发）。
- boxtitle：**rc=1，既存**。1 DEFECT：P5 标题 'Um dia, três coisas' 右溢 +69.1 px。
  p5 SVG 新旧字节一致，本次改动未碰 P5。既存问题，留待重校裁定，不属 fix4。
- spill sweep：**通过，0 SPILL**（33 boxes、94 candidates、94 OBSERVE）。
- print/web 文字层一致：**通过**。pdftotext 各 104,467 字节，SHA-256 相同
  （`2bdc9ab164d09dbdea76405d20c62613389a2747c313c496f08b7cd3be29f5c7`），`cmp` IDENTICAL。
- P8 答案区字号：**通过**。316 个文字段，最小 9.98 pt，低于 9.75 pt 者 0 处。
- TO-FILL：PDF 文本 5 次，均为 2 项既存有意占位（12月4–6日 CBA 赛果、12月5日电影首周末反响），本次未动。
- 旧串核查：PDF 文本「相井健三/菅井贤藏/卡甘」0 次；「硖合宪三」1 次（P3 正文）。

## 5. 8 卡目检（逐版看过；图板 `hidden_files/w50/scratch-zh-cn-sync-B/qc/sheet-pt.png`，P3 裁图 `qc/p3-crop-pt.png`）

- P1 头版：干净。刊头、头条、数字框、日历、目录、快讯齐全，无溢出/遮挡。
- P2 生活：干净。图片与出处、词语卡、练习齐全。
- P3 文化：干净，无溢出/遮挡；**修正句在版面中段清晰可见：「化学奖给了亨利·卡根和硖合宪三：他们发现了不对称合成里的非线性效应和自催化。」**
- P4 体育：干净。赛程表 + TO-FILL 行齐全，图片与出处齐全（Q54 键变化不在 P4 版面显示，只在 P8 答案区）。
- P5 青年：干净；P5 标题右溢为 §4 既存 boxtitle 项，本次未变。
- P6 深读：干净。气温距平图三根柱子方向正确，图注完整。
- P7 词语：干净。三栏 + 诊所 + 句式 + 读者园地 + 金句 + 下期预告齐全；下期预告框底贴页脚线为 FIX1-LOG §7 既存观察项（P7 框底 2608.1，越线 12 px），本次未变，待重校裁定。
- P8 测验与答案：干净。A–F 六组 + 全部答案 1–150 齐全，字号虽小但清晰可读。

## 6. 状态

同步完 ≠ 定稿。本版须由独立校对从头再做一轮全量校对（SOP §8）零问题才算定稿；
§4 的既存项（boxtitle P5、keydiff [112]、freeze vs 核心 8 CJK、P7 预告框观察项）
请重校一并裁定；§2a 的 Q54 键已随本次渲染与核心一致，无需另派。
未 commit、未 push、未跑 lint --write、未发 Discord。

## 7. FIX5 同步（2026-12-05，核心 FIX5 P5 匹配题同步）

**任务**：把 core-zh-cn FIX5（`hidden_files/w50/scratch-core-zh-cn-fix5/FIX5-LOG.md`，
2026-12-05 15:32 UTC 定稿）同步进本版：`content56.py:106` 一处，
`"最后两周，全力以赴",` → `"最后一周，全力以赴",`（P5 匹配题 Q81 选项 a）。
源码改动由前任 sync-C agent 2026-12-05 16:31 UTC 落地；本轮开工先 grep 核实：
旧串 `最后两周` 0 处、新串 `最后一周` 2 处（:22 正文「冲刺最后一周」+ :106 选项）；
键行 :110 `["b", "d", "a", "c"]` 未动；正文 :22 未动。本轮未改源码。

**经过**：前任 sync-C agent 首轮等锁 80 分钟（16:33–17:54Z）后 VM 重启被杀，
未取到锁、未渲染；本轮为重派续作（源码改动、快照与备份重启后完好，见
`hidden_files/w50/scratch-zh-cn-sync-c/WORK-LOG.md`）。本轮等锁 18:07:34–18:19:05Z
（约 11.5 分钟，140 轮 5 秒轮询；锁主 ko-ru-fix1 → ko-pt-render → nl-sync-b-ko），
token `zh-cn-sync-c-20261205-1635-pid12272`；取锁时可用内存 1361 MB。
两版同一持锁内串行，本版先行；18:31:11Z 两版全部完成后释放（只删 owner.txt，目录保留）。
脚本 `hidden_files/w50/scratch-zh-cn-sync-c/wait-and-render-sync-c.sh`。

**渲染**：`run.py` rc=0：TOTAL 150；FLOW OVERFLOW / HEAD TOO WIDE 0 条；
P8 keys flow ends col/y: 3 2550.5（= 核心 fix5 值；fix4 时 2535.1——P8 答案附录含 Q81 选项文，
随 fix5 一并变了）。`render.py` rc=0；`render_pdf.py` rc=0（本版 BASE）；
print PDF 校验 8 页、有 %EOF；`webpdf.py` rc=0；`.text.md` 用 fan-out 通行导出器重导，
与同步前文件差恰 1 行（:2192）。8 张卡片 1950×2700。

**三产物 SHA（同步后，2026-12-05 18:23 UTC 实测）**：

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print PDF `Lucerna-VOL7-zh-cn-pt.pdf` | 20,463,814 B | `4655a54c19d9a9c92c58c6505bd246a6ccab3f2031939d0eb54f558a1d62036a` |
| web PDF `Lucerna-VOL7-zh-cn-pt-web.pdf` | 2,607,359 B | `7e6822b75828d4e94388e69bac08a6c8e613b2693747e496b1f6321f17f168fd` |
| `.text.md` `2026-w50-zh-cn-pt.text.md` | 51,483 B，3,966 行（wc -l；fix4 日志记 3,961 行，实测同步前文件即 3,966 行，系计数口径差，本次 diff 仅 1 行） | `3d7453123457b34c8f394b163fc105415f8ab9d7bb7b3349c8428e113573ac93` |

同步前三产物（round3 定稿版，`proofread-round3.md` §1）：print `dc440f02…`（20,463,818 B）/
web `c26ab173…`（2,607,358 B）/ text `d0afd91e…`（51,483 B）。
注意：同步前产物已不是 fix4 同步后记录的 `782f1152…`——其间 round2 十项修复
（山东–广厦、北控–福建、第 12 轮、Notes「赛程」、P5 框题「Um dia」等）已由 round3
于 2026-12-05 10:48 重渲染落地（见 `proofread-round3.md` §2），不属本次 fix5。
相对同步前基线，本次变化只有 fix5 一处：SVG 字节差分仅 p5
（`49ec47fc6c977833` → `12f330970b629aba`），其余 7 张字节一致。

**门禁结果**（日志在 `hidden_files/w50/scratch-zh-cn-sync-c/pt/`）：

- freeze baseline：**通过，8/8** SVG 字节一致（`freeze-baseline-pt.json` ok=8；core integrity 通过）。
- freeze diff 旧版 vs 新版 `--strict-cjk`：**rc=1，预期内**。仅 p5 +1/−1 串，
  新增 CJK 1 字 {一}，即 fix5 改动本身（「最后两周」→「最后一周」多一字「一」）；
  其余 7 页零变化；新增 Latin 串 0。
- freeze diff vs 已修核心 `--strict-cjk`：**rc=0**。新增 CJK 0；新增 Latin 565 条
  （读者层葡语，既存；fix4 时 562 条，差 3 条为 round2 修复的读者层文案所致，与 fix5 无关）。
- p8 extract / compare：**通过**。extract 150/150；compare CLEAN
  （missing=[]、extra_count=0、uncertain=[]、keydiff=[]——fix4 时 keydiff [112] 已由
  round2 修复关闭，见 `proofread-round3.md` §2）。
- occlusion：**通过，0 flags**（自检 6 类全触发）。
- boxtitle：**通过，0 DEFECT**（53 titles、521 body lines、0 DEFECT、0 OBSERVE、0 marginal——
  fix4 时 P5 标题右溢 +69.1 px 已由 round2 修复「Um dia, três coisas」→「Um dia」关闭）。
- spill sweep：**通过，0 SPILL**（33 boxes、94 candidates、94 OBSERVE）。
- print/web 文字层一致：**通过**。`pdftotext -layout` 各 104,862 字节，SHA-256 相同
  （`f60d35ddca43df5fd8c4cb31b058da8bfe46dcc2afd783691d1730751a65e234`），`cmp` IDENTICAL；
  逐页 8/8 IDENTICAL（P1 13189 / P2 10909 / P3 10293 / P4 9685 / P5 9337 / P6 10280 / P7 11980 / P8 29189 B）。
  （fix4 日志记 104,467 B：其间 round2 修复改了多处版面文字，字节数随之变了；本次同步前后
  print/web 各自逐字节一致才是门禁本身。）
- P8 答案区字号：**通过**。317 个文字段，最小 9.98 pt，低于 9.75 pt 者 0 处。
- head check：**通过**，0 defects。
- TO-FILL：PDF 文本 5 次，均为 2 项既存有意占位（12月4–6日 CBA 赛果、12月5日电影首周末反响），本次未动。
- 旧串核查：全活树（*.py / svg / cards / PDF 文本 / .text.md）「最后两周」0 命中；
  新串「最后一周」print/web 文本各 2 次、.text.md 2 次、svg p5 2 次。
  【补记 2026-12-05 19:13 UTC，KIT 扫第 2 轮核验：原记 svg p5 1 次漏计 :22 正文句
  「冲刺最后一周」；本次 grep 实测 svg p5 内「最后一周」2 处（:22 正文 + :106 选项 a），
  与 print/web 文本各 2 次、`.text.md` 2 次一致。】
  （历史校对记录 proofread-round1/2/3.md、FIX1-LOG.md 仍记旧串，那是修复记录本身，不改。）
- 核心 print PDF 未动：同步前后均为 `b6f42745…`。

**未做**：本次同步未做 8 卡目检（脚本门禁不含此项）；卡片目检留待全量重校时做。
同步完 ≠ 定稿：本版须另派一整轮全量校对零问题才算定稿。
【补记 2026-12-05 19:13 UTC，KIT 扫第 2 轮核验：round4 已于 2026-12-05 19:08 UTC
全量校对 0 问题定稿（`proofread-round4.md`）；本句为 FIX5 同步当时的状态记录。】
未 commit、未 push、未跑 lint --write、未发 Discord。
