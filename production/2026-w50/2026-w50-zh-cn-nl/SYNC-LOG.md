# SYNC-LOG — W50 zh-cn-nl：核心 FIX4 人名同步（2026-12-05）

**任务**：把 core-zh-cn FIX4（FIX4-LOG.md，2026-12-05 10:13 UTC 落地）同步进本版。
执行：2026-12-05 10:15–10:26 UTC，同步员 zh-cn-sync-B-fix4。脚本：
`hidden_files/w50/scratch-zh-cn-sync-B/wait-and-render.sh`（四版同一锁内串行，
本版第二位）。锁 token `zh-cn-sync-B-fix4-20261205T1015Z-pid17888`，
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
  p3 `87f4678d7ef645af26` → `a703d6d3f14572a1`（16 位缩写）；其余 7 张字节一致。

## 3. 三产物 SHA（同步后，2026-12-05 10:26 UTC 实测）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print PDF `Lucerna-VOL7-zh-cn-nl.pdf` | 20,459,331 B | `ade883f6bab51f3663ff30b704e73dc5b6e6ef349aa136c17232c81f6d507b63` |
| web PDF `Lucerna-VOL7-zh-cn-nl-web.pdf` | 2,601,212 B | `39a6e07b4316a0ea4c321aab370b25f9fb005b10ba99c6a67d0151b0f991483d` |
| `.text.md` `2026-w50-zh-cn-nl.text.md` | 50,997 B，3,965 行 | `1c146a2c9fab791e72c18f3f2a5715377ce556ebeddaf43ae0df642406afe6ca` |

修前三产物（FIX1-LOG §5）：print `d11e2499…becf7`（20,459,948 B）/
web `2d6e6a48…f3d`（2,602,735 B）/ text `8de7b535…3e`（50,997 B）。

## 4. 门禁结果（日志在 `hidden_files/w50/scratch-zh-cn-sync-B/nl/`；`fail_ed=1` 仅因下述两项预期/既存 rc=1）

- freeze baseline：**通过，8/8** SVG 字节一致。
- freeze diff 旧版 vs 新版 `--strict-cjk`：**rc=1，逐字审计结论为 0 意外（与核心 FIX4-LOG §4 同款处理）**。
  仅 p3 +1/−1 串（「卡根和硖合宪三：他们发现了不对称」换「卡甘和菅井贤藏：他们发现了不对称」——旧 SVG 文本切分记为菅井贤藏），
  新增 CJK 5 字 {合、三、根、硖、宪}，全部对应两处有意替换；新增 Latin 串 0 条；
  每页 CJK 总数不变；P1/P2/P4/P5/P6/P7/P8 零变化。
- freeze diff vs 已修核心 `--strict-cjk`：**rc=1，既存**。新增 CJK 8 字
  {江、浙、轮、次、京、预、报、据}（P1/P4/P8 读者层引用的中文名，与本次改动无关）；
  新增 Latin 571 条（读者层荷兰语，无变化）。
- p8 extract / compare：**通过**。extract 150/150；compare CLEAN
  （missing=[]、extra_count=0、uncertain=[]、keydiff=[54, 112]）。
  keydiff [54, 112] 为既存：本版 Q54/Q112 键与核心不同（核心 fix3 的键改动尚未同步进本版），
  不属本次 fix4 范围，留待相应同步处理，不得顺手改。
- occlusion：**通过，0 flags**（自检 6 类全触发）。
- boxtitle：**rc=1，既存**。1 DEFECT：P5 标题 'Eén dag, drie dingen' 右溢 +90.1 px。
  p5 SVG 新旧字节一致，本次改动未碰 P5；为 FIX1 时已存在的同类标题溢出。
  既存问题，留待重校裁定，不属 fix4。
- spill sweep：**通过，0 SPILL**（33 boxes、90 candidates、90 OBSERVE）。
- print/web 文字层一致：**通过**。pdftotext 各 103,724 字节，SHA-256 相同
  （`509ef26afe99b7819a09aba7836d544204036029578762f1c5dbff9d24f2ac21`），`cmp` IDENTICAL。
- P8 答案区字号：**通过**。317 个文字段，最小 9.98 pt，低于 9.75 pt 者 0 处。
- TO-FILL：PDF 文本 5 次，均为 2 项既存有意占位（12月4–6日 CBA 赛果、12月5日电影首周末反响），本次未动。
- 旧串核查：PDF 文本「相井健三/菅井贤藏/卡甘」0 次；「硖合宪三」1 次（P3 正文）。

## 5. 8 卡目检（逐版看过；图板 `hidden_files/w50/scratch-zh-cn-sync-B/qc/sheet-nl.png`，P3 裁图 `qc/p3-crop-nl.png`）

- P1 头版：干净。刊头、头条、数字框、日历、目录、快讯齐全，无溢出/遮挡。
- P2 生活：干净。图片与出处、词语卡、练习齐全。
- P3 文化：干净，无溢出/遮挡；**修正句在版面中段清晰可见：「化学奖给了亨利·卡根和硖合宪三：他们发现了不对称合成里的非线性效应和自催化。」**
- P4 体育：干净。赛程表 + TO-FILL 行齐全，图片与出处齐全。
- P5 青年：干净；P5 标题右溢为 §4 既存 boxtitle 项，本次未变。
- P6 深读：干净。气温距平图三根柱子方向正确，图注完整。
- P7 词语：干净。三栏 + 诊所 + 句式 + 读者园地 + 金句 + 下期预告齐全，预告框不压页脚线。
- P8 测验与答案：干净。A–F 六组 + 全部答案 1–150 齐全，字号虽小但清晰可读。

## 6. 状态

同步完 ≠ 定稿。本版须由独立校对从头再做一轮全量校对（SOP §8）零问题才算定稿；
§4 的既存项（boxtitle P5、keydiff [54, 112]、freeze vs 核心 8 CJK）请重校一并裁定。
未 commit、未 push、未跑 lint --write、未发 Discord。
