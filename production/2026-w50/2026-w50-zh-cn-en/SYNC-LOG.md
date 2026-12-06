# W50 2026-w50-zh-cn-en SYNC-LOG — core fix4 同步（2026-12-05）

核心 fix4（core-zh-cn FIX4-LOG，2026-12-05 10:13 UTC）：`content34.py:26` 两处人名修正同步进本版。
改法：`相井健三` → `硖合宪三`，`亨利·卡甘` → `亨利·卡根`；其他内容一字未动。
改后 grep：旧名（相井健三/卡甘）0 命中，新名（硖合宪三/卡根）各 1 处（content34.py 全文）。

## 渲染

- 渲染锁：单 goals 侧锁 `hidden_files/w50/render.lock.d`，与 fr/ru/en 三版同一持有内串行；token `zh-cn-sync-A-20261205-1016-pid38871`，10:37:05Z 取到，10:46:54Z 验 token 后释放（仅删 owner.txt）。第一次等锁 20 分钟超时（10:36:26Z，当时锁主 fr-zh-tw-fix5-reland），重起后第二次等锁即取到。渲染前内存门 1,082–1,408 MB（≥500 MB）。
- 流程：`run.py`（rc=0，TOTAL 150，FLOW OVERFLOW / HEAD TOO WIDE 0 条）→ `render.py`（rc=0，8 张卡片 1950×2700）→ `build_print_pdf.py`（rc=0）→ `webpdf.py`（rc=0）→ `export_textmd.py`（rc=0，SVG 格式 .text.md；与同步前文件差 1 行，仅 P3 修正句，旧文件备份于 `scratch-zh-cn-sync-A/en.text.md.pre-sync`）。
- 日志：`hidden_files/w50/scratch-zh-cn-sync-A/en/render-sync.log`、`gates-sync.log`、`spill-sweep-sync.log`。

## 三产物（同步后，2026-12-05 10:44–10:46 UTC 实测）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print PDF `Lucerna-VOL7-zh-cn-en.pdf` | 20,462,922 B | `b427e1fed2a51c114489a67ef918e2b3d3dd354261e6d431142482d250c3fbab` |
| web PDF `Lucerna-VOL7-zh-cn-en-web.pdf` | 2,605,455 B | `1da5f25791f203f84027984e00cf832c56b094a10d40eb58f17b0511d775a2c2` |
| `.text.md` `2026-w50-zh-cn-en.text.md` | 50,154 B / 3,969 行 | `4040789f71fb68bb34b1eee0c93ddff450f6bd76ea79ba7079d76a82f468abe4` |

同步前三产物（render6c6，2026-12-05 07:44）：print 20,462,968 B / `6fa24347…be130`；web 2,606,624 B / `7582b800…1ad`；text 50,154 B / `b3f476ff…d75`。

## 门禁

- freeze baseline：**通过，8/8** SVG 字节一致（core integrity 通过）。
- SVG 字节差分（相对同步前完整哈希）：**仅 p3 变化**（`4c41ecf4…43976df` → `9de059c1…ff75a`），其余 7 张字节一致。
- freeze diff --strict-cjk：**通过，新增 CJK 0**（核心与本版同改新名，无新增）。
- p8 extract / compare：**通过**。extract 150/150；compare CLEAN（keydiff=[]）。
- occlusion：**通过，0 flags**（自检 6 类全触发）。
- boxtitle：**通过，0 DEFECT**（53 titles、517 body lines，0 DEFECT、0 OBSERVE、0 marginal）。
- spill sweep：**通过，0 SPILL**（33 boxes、92 candidates、92 OBSERVE）。
- print/web 文字层一致：**通过**。pdftotext 各 48,044 B，逐字节一致（`cmp` IDENTICAL）；8 页逐页 posdiff=0、msdiff=0。
- P8 答案区字号：**通过**。最小 9.98pt（≥9.75pt），中位 9.98pt，320 spans。
- P8 级别徽章与核心一致：A2 13 / B1 23 / B2 2；§1.1 调色板/VOL 通过（VOL.7 ×11，VOL.5 ×0）。
- 残留英文 0；`.text.md` 逐页行数与核心一致（2,118 行）；registry 150 键与核心一致；附录 distinct-150（missing=[]、extra=[]）；核心 SVG 重导出逐字节一致（50,274 B）。
- gates.py **36 项通过 / 0 项失败**（首轮即全过）。旧串核查：PDF 文本「相井健三/卡甘」0 次；「硖合宪三」1 次（P3 正文）。

## 8 卡目检（2026-12-05 10:51–10:55 UTC，逐张看过同步后 `cards/*.png`）

- P1 头版：干净。刊头、头条、数字框、日历 7 条、目录、快讯、闪电问答齐全，无溢出/遮挡/压线。
- P2 生活：干净。图片与出处、词语卡、练习 A–D 齐全。
- P3 文化：干净，无溢出/遮挡；**修正句在版面中段清晰可见：「化学奖给了亨利·卡根和硖合宪三：他们发现了不对称合成里的非线性效应和自催化。」**其余 P3 内容无变化。
- P4 体育：干净。赛程表 6 行 + TO-FILL 行齐全，图片与出处齐全。
- P5 青年：干净。中栏三框齐全；留白属正常版式。
- P6 深读：干净。气温距平图三根柱子方向正确（偏高向右、偏低向左），图注完整。
- P7 词语：干净。三栏 + 诊所 + 句式 + 读者园地 + 金句 8 条 + 下期预告齐全；下期预告框不压页脚线。
- P8 测验与答案：干净。A–F 六组 + 全部答案 1–150 齐全，字号虽小但清晰可读。

## 状态

同步完 ≠ 定稿。本版既往定稿已撤销，须另派独立全量重校，零问题才算定稿。未 commit、未 push、未跑 lint --write、未发 Discord。


---

# W50 2026-w50-zh-cn-en SYNC-LOG — core fix5 同步（2026-12-05）

核心 fix5（core-zh-cn FIX5-LOG，2026-12-05）：`content56.py:106` 一处修正同步进本版。
改法：`"最后两周，全力以赴",` → `"最后一周，全力以赴",`（P5 D 词语配对 81. 冲刺，选项 a）；
其他内容一字未动。改后 grep：旧串 0 命中，新串 2 处（line 22 正文 + line 106 选项）；
键仍为 a（line 110 `["b", "d", "a", "c"]` 未动）；line 111 讲解、line 23 注释栏未动。
事先 grep 全部 FIX*/proofread 日志：此前无任何 fix 动过该串。

## 渲染

- 渲染锁：单 goals 侧锁 `hidden_files/w50/render.lock.d`；token
  `zh-cn-sync-a-en-20261205T1654Z-pid14652`，17:02:37Z 取到（等锁约 8 分钟），
  17:09:44Z 验 token 后释放（仅删 owner.txt）。渲染前内存门 1,585–2,387 MB（≥500 MB）。
- 流程：`run.py`（rc=0，TOTAL 150，overflow 0）→ `render.py`（rc=0，print PDF 直接写出，
  未用 `render_pdf.py`，8 张卡片 1950×2700）→ `webpdf.py`（rc=0）→ `export_textmd.py`
  （rc=0，SVG 格式 .text.md；与同步前文件差 1 行，仅 2191 行修正句，旧文件备份于
  `scratch-zh-cn-sync-a/en.text.md.pre-sync`）。
- 日志：`hidden_files/w50/scratch-zh-cn-sync-a/`（`wait-and-render-sync-a.sh`、
  `wait-and-render.log`、`SYNC-LOG.md`、`en/render-sync.log`、`en/gates-sync.log`、
  `en/freeze-diff.json`）。

## 三产物（同步后，2026-12-05 17:07 UTC 实测）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print PDF `Lucerna-VOL7-zh-cn-en.pdf` | 20,462,918 B（前 20,462,922 B，−4 B） | `737a7bb12cad32890bcce57c5ed79d5878ec608904cf5b95d97ef222f1c11154` |
| web PDF `Lucerna-VOL7-zh-cn-en-web.pdf` | 2,605,461 B（前 2,605,455 B，+6 B） | `662324102e8aa2341fd5d7c1b37576b186ef86e4c04a480c1561cb33ebd94c3b` |
| `.text.md` `2026-w50-zh-cn-en.text.md` | 50,154 B / 3,969 行 | `7743f5d715e22b51f3bd68a44f3c31bd1dabb491176e6b7304db499d7a7d6ebe` |

同步前三产物（fix4，2026-12-05 10:46）：print 20,462,922 B / `b427e1fe…3fbab`；
web 2,605,455 B / `1da5f257…2c2`；text 50,154 B / `4040789f…abe4`。

## 门禁

- freeze baseline：**通过，8/8** SVG 字节一致（core integrity 通过）。
- SVG 字节差分（相对同步前完整哈希）：**仅 p5 变化**（`951113a7…32f71d4` →
  `f2264019…6e8ac3`），其余 7 张字节一致。
- freeze diff 旧版 vs 新版 `--strict-cjk`：**RC=1，逐字审计结论为 0 意外**（与核心
  fix5 同款处理）。仅 P5 +1/−1 串（`最后一周，全力以赴` 换 `最后两周，全力以赴`），
  新增 CJK 1 字 `{'一': 1}`，每页 CJK 总数不变（P5 1022→1022），新增 Latin 串 0；
  其余 7 页零变化（`freeze-diff.json` 已核）。
- p8 extract / compare：**通过**。extract 150/150；compare CLEAN（keydiff=[]）。
- occlusion：**通过，0 flags**（自检 6 类全触发）。
- spill sweep：**通过，0 SPILL**（33 boxes、92 candidates、92 OBSERVE；2 处 [observe]
  为既存 P7 `再` / `… — first do X, then do Y.` 句式框）。
- print/web 文字层一致：**通过**。pdftotext 各 102,492 B，逐字节一致（`cmp` IDENTICAL）；
  8 页逐页 IDENTICAL。
- P8 答案区字号：**通过**。最小 9.98pt（≥9.75pt），320 spans。
- gates.py **36 项通过 / 0 项失败**。旧串核查：PDF 文本「最后两周，全力以赴」0 次；
  新串 2 次；TO-FILL 5 处（既存有意占位）。

## 卡片目检（2026-12-05 17:09 UTC 之后，P5/P8 逐张看过同步后 `cards/*.png`）

- P5 青年：干净；**修正句在位清晰：D 词语配对 81. 冲刺，a.「最后一周，全力以赴」**；
  页顶正文「冲刺最后一周：准考证、考点、文具，三件事先准备好。」完好。
- P8 测验与答案：干净。A–F 六组 + 全部答案 1–150 齐全；答案
  `81. a — 冲刺 = a final sprint, a`（键未变）。
- 其余各页 SVG 与同步前逐字节一致 + 全部门禁绿，覆盖其余页面。

## 状态

同步完 ≠ 定稿。本版既往定稿已撤销，须另派独立全量重校，零问题才算定稿。
未 commit、未 push、未跑 lint --write、未发 Discord。
