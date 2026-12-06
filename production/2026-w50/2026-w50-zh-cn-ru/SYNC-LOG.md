# W50 2026-w50-zh-cn-ru SYNC-LOG — core fix4 同步（2026-12-05）

核心 fix4（core-zh-cn FIX4-LOG，2026-12-05 10:13 UTC）：`content34.py:26` 两处人名修正同步进本版。
改法：`相井健三` → `硖合宪三`，`亨利·卡甘` → `亨利·卡根`；其他内容一字未动。
改后 grep：旧名（相井健三/卡甘）0 命中，新名（硖合宪三/卡根）各 1 处（content34.py 全文）。

## 渲染

- 渲染锁：单 goals 侧锁 `hidden_files/w50/render.lock.d`，与 fr/ru/en 三版同一持有内串行；token `zh-cn-sync-A-20261205-1016-pid38871`，10:37:05Z 取到，10:46:54Z 验 token 后释放（仅删 owner.txt）。第一次等锁 20 分钟超时（10:36:26Z，当时锁主 fr-zh-tw-fix5-reland），重起后第二次等锁即取到。渲染前内存门 1,125–1,706 MB（≥500 MB）。
- 流程：`run.py`（rc=0，TOTAL 150，FLOW OVERFLOW / HEAD TOO WIDE 0 条）→ `render.py`（rc=0，8 张卡片 1950×2700）→ `build_print_pdf_ru.py`（rc=0）→ `webpdf.py`（rc=0）→ `export_textmd.py`（rc=0，SVG 格式 .text.md；与同步前文件差 1 行，仅 P3 修正句，旧文件备份于 `scratch-zh-cn-sync-A/ru.text.md.pre-sync`）。
- 日志：`hidden_files/w50/scratch-zh-cn-sync-A/ru/render-sync.log`、`gates-sync.log`、`spill-sweep-sync.log`。

## 三产物（同步后，2026-12-05 10:41–10:44 UTC 实测）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print PDF `Lucerna-VOL7-zh-cn-ru.pdf` | 20,588,388 B | `f1547400b2e61cb58c7f6efbae8b84402824741f35c045a8aa6a5e6132360516` |
| web PDF `Lucerna-VOL7-zh-cn-ru-web.pdf` | 2,731,805 B | `67fc78fd764b17a24836c9578ea1bfc7c7c14ae14e2da190a9f6308d3beb9209` |
| `.text.md` `2026-w50-zh-cn-ru.text.md` | 62,047 B / 6,932 行 | `4e33a76db168af6b5f7b426754cd81fe46389868d6927e7f8a5414d40bcceb43` |

同步前三产物（render6c6，2026-12-05 07:31）：print 20,588,444 B / `7d3510f9…85210d`；web 2,732,897 B / `d1fd06d1…fedbfe`；text 62,047 B / `40a678a3…433188`。

## 门禁

- freeze baseline：**通过，8/8** SVG 字节一致（core integrity 通过）。
- SVG 字节差分（相对同步前完整哈希）：**仅 p3 变化**（`e9b4ceee…c0eeb2c` → `bf77cd3a…ad3cf5db`），其余 7 张字节一致。
- freeze diff --strict-cjk：**通过，新增 CJK 0**（核心与本版同改新名，无新增）。
- p8 extract / compare：**通过**。extract 150/150；compare CLEAN（keydiff=[]）。
- occlusion：**通过，0 flags**（自检 6 类全触发）。
- boxtitle：**通过，0 DEFECT**（83 titles、852 body lines，0 DEFECT、0 OBSERVE、0 marginal）。
- spill sweep：**通过，0 SPILL**（33 boxes、156 candidates、156 OBSERVE）。
- print/web 文字层一致：**通过**。pdftotext 各 56,973 B，逐字节一致（`cmp` IDENTICAL）；8 页逐页 posdiff=0、msdiff=0。
- P8 答案区字号：**通过**。最小 9.98pt（≥9.75pt），中位 9.98pt，912 spans。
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

同步完 ≠ 定稿。本版须另派独立全量重校，零问题才算定稿。未 commit、未 push、未跑 lint --write、未发 Discord。

## FIX5 同步（2026-12-05，核心 FIX5 P5 匹配题同步）

核心 fix5（`hidden_files/w50/scratch-core-zh-cn-fix5/FIX5-LOG.md`，2026-12-05 15:32 UTC 定稿）：
`content56.py:106` 一处，`"最后两周，全力以赴",` → `"最后一周，全力以赴",`（P5 匹配题 Q81 选项 a）。
源码改动由前任 sync-C agent 2026-12-05 16:31 UTC 落地；本轮开工先 grep 核实：
旧串 `最后两周` 0 处、新串 `最后一周` 2 处（:22 正文「冲刺最后一周」+ :106 选项）；
键行 :110 `["b", "d", "a", "c"]` 未动；正文 :22 未动。本轮未改源码。

## 渲染

- 渲染锁：单 goals 侧锁 `hidden_files/w50/render.lock.d`，与 pt 版同一持有内串行；
  token `zh-cn-sync-c-20261205-1635-pid12272`，18:19:05Z 取到（本轮等锁 18:07:34–18:19:05Z，
  约 11.5 分钟，140 轮；锁主 ko-ru-fix1 → ko-pt-render → nl-sync-b-ko），
  18:31:11Z 两版全部完成后验 token 释放（仅删 owner.txt）。
  前任 sync-C agent 首轮等锁 80 分钟后 17:54 VM 重启被杀，本轮为重派续作
  （源码改动、快照与备份重启后完好，见 `hidden_files/w50/scratch-zh-cn-sync-c/WORK-LOG.md`）。
  渲染前内存门 1,590–2,014 MB（≥500 MB）。
- 流程：`run.py`（rc=0，TOTAL 150，FLOW OVERFLOW / HEAD TOO WIDE 0 条；
  P8 keys flow ends col/y: 3 2550.5，= 核心 fix5 值；fix4 时 2535.1——P8 答案附录含 Q81 选项文，
  随 fix5 一并变了）→ `render.py`（rc=0，8 张卡片 1950×2700）→
  `build_print_pdf_ru.py`（rc=0；本版 `render_pdf.py` 的 BASE 硬编码 core-zh-cn，绝不用）→
  `webpdf.py`（rc=0）→ `export_textmd.py`（rc=0，SVG 格式 .text.md；
  与同步前文件差 1 行，仅 P5 修正句，旧文件备份于 `scratch-zh-cn-sync-c/ru.text.md.pre-sync`）。
- 日志：`hidden_files/w50/scratch-zh-cn-sync-c/ru/render-sync.log`、`gates-sync.log`、
  `spill-sweep-sync.log`、`gates-sync-rerun2.log`（gates.py 全量重跑，见门禁末段）。

## 三产物（同步后，2026-12-05 18:27–18:28 UTC 实测）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print PDF `Lucerna-VOL7-zh-cn-ru.pdf` | 20,588,384 B | `f05dbccebd70df38a150a21e175464230c6fbd79ea46a06e372e9656b551c2e4` |
| web PDF `Lucerna-VOL7-zh-cn-ru-web.pdf` | 2,731,795 B | `3a8e1dbbae11b70409c618337f34de30d344fda428dcba4f4cd03504ca4e742c` |
| `.text.md` `2026-w50-zh-cn-ru.text.md` | 62,047 B / 6,932 行 | `9e97945bf0f9844f76e4088da1f1a04080445a0325dc58ad22d3b670322791a6` |

同步前三产物（round2 定稿版）：print 20,588,388 B / `f1547400b2e61cb58c7f6efbae8b84402824741f35c045a8aa6a5e6132360516`；
web 2,731,805 B / `67fc78fd764b17a24836c9578ea1bfc7c7c14ae14e2da190a9f6308d3beb9209`；
text 62,047 B / `4e33a76db168af6b5f7b426754cd81fe46389868d6927e7f8a5414d40bcceb43`。
相对同步前基线，本次变化只有 fix5 一处：SVG 字节差分仅 p5
（`0064aeb04db90282` → `b5332e7be669788b`），其余 7 张字节一致；
`.text.md` diff 仅 1 行（:2988）。

## 门禁（fix5 同步后）

- freeze baseline：**通过，8/8** SVG 字节一致（`freeze-baseline-ru.json` ok=8；core integrity 通过）。
- freeze diff 旧版 vs 新版 `--strict-cjk`：**rc=1，预期内**。仅 p5 +1/−1 串，
  新增 CJK 1 字 {一}，即 fix5 改动本身；其余 7 页零变化；新增 Latin 串 0。
- freeze diff vs 已修核心 `--strict-cjk`：**rc=0**。新增 CJK 0；
  新增 Latin 180 条（读者层俄语，既存）。
- p8 extract / compare：**通过**。extract 150/150；compare CLEAN（keydiff=[]）。
- occlusion：**通过，0 flags**（自检 6 类全触发）。
- boxtitle：**通过，0 DEFECT**（83 titles、852 body lines，0 DEFECT、0 OBSERVE、0 marginal）。
- spill sweep：**通过，0 SPILL**（33 boxes、156 candidates、156 OBSERVE）。
- print/web 文字层一致：**通过**。`pdftotext -layout` 各 107,027 字节，逐字节一致
  （SHA-256 `bc95e407a83270e0b5e4c0b91f37a822100cf362f8fb726713559566c9c05e22`），`cmp` IDENTICAL；
  逐页 8/8 IDENTICAL（P1 13415 / P2 11226 / P3 10627 / P4 9864 / P5 9312 / P6 10024 / P7 12162 / P8 30397 B）。
  gates.py 内 plain `pdftotext` 亦一致，各 56,973 B（与 fix4 相同）。
- P8 答案区字号：**通过**。最小 9.98pt（≥9.75pt），中位 9.98pt，912 spans。
- P8 级别徽章与核心一致：A2 13 / B1 23 / B2 2；§1.1 调色板/VOL 通过（VOL.7 ×11，VOL.5 ×0）。
- head check：**通过**，0 defects。
- 残留英文 0；`.text.md` 逐页行数与核心一致（2,118 行）；registry 150 键与核心一致；
  附录 distinct-150（missing=[]、extra=[]）；核心 SVG 重导出逐字节一致（50,274 B）。
- gates.py **36 项通过 / 0 项失败**（见下段说明）。旧串核查：PDF 文本「最后两周」0 次；
  新串「最后一周」print/web 文本各 2 次、`.text.md` 2 次、svg p5 2 次。
  【补记 2026-12-05 19:13 UTC，KIT 扫第 2 轮核验：原记 svg p5 1 次漏计 :22 正文句
  「冲刺最后一周」；本次 grep 实测 svg p5 内「最后一周」2 处（:22 正文 + :106 选项 a），
  与 print/web 文本各 2 次、`.text.md` 2 次一致。】
  （历史校对记录 proofread-round1/round2.md 仍记旧串，那是修复记录本身，不改。）
- 核心 print PDF 未动：同步前后均为 `b6f42745…`。

### gates.py 首轮中断与重跑（工具问题，非版面缺陷）

- 首轮 gates.py（18:29–18:31Z，随渲染脚本跑）在 boxtitle 后崩溃：
  `FileNotFoundError: .../scratch-zh-cn-sync-c/ru/text-stub-ru.md`——gates.py 的 stub 导出步
  跑的是 `$GATES_SCR/export_ed.py`，而脚本把 `GATES_SCR` 指到了本同步的 ru scratch 目录，
  该目录没有 `export_ed.py`（文件在 `scratch-zh-cn-render-6c/`），故两项 stub 导出 rc=2、
  stub 文件未生成，后续门禁（残留扫描、stub 计数、CJK 多重集、registry、重导出）未跑。
  首轮结果：20 PASS / 2 FAIL（仅此工具路径问题），脚本因此记本版 fail=1。
- 修复：把 `export_ed.py` 从 `scratch-zh-cn-render-6c/` 拷进 `scratch-zh-cn-sync-c/ru/`（只拷文件，
  不动原目录）；为干净重跑等锁 15 分钟未果（18:32–18:47Z，锁主连换六任，无空闲窗口）。
- 重跑：18:49Z 不持锁重跑完整 gates.py（重跑前查可用内存 1,732 MB；gates.py 最重一步只是
  gate-4 的 `run.py` 重放，约 500 MB，不跑 render.py；不写版目录与核心目录，全部写本同步
  scratch；当时锁主 ko-nl-fix1 的 render.py 正在跑，但两进程内存合计仍在 8 GB 内，全程无 OOM）。
  结果 **RC=0，36 项通过 / 0 项失败**（`gates-sync-rerun2.log`、`gates-ru.json`）。
  全部 36 项（含 stub 导出、残留扫描、stub 计数、CJK 多重集、registry、核心重导出）均过；
  首轮已过的 20 项在重跑中再次通过，结论一致。

## 8 卡目检（本次未做）

本次同步未做 8 卡目检（脚本门禁不含此项）；卡片目检留待全量重校时做。
fix4 同步后的 8 卡目检见上文（2026-12-05 10:51–10:55 UTC，P1–P8 全部干净）。

## 状态（fix5 同步后）

同步完 ≠ 定稿。本版须另派独立全量重校，零问题才算定稿。未 commit、未 push、未跑 lint --write、未发 Discord。
【补记 2026-12-05 19:13 UTC，KIT 扫第 2 轮核验：版专属 round3 已于 2026-12-05 19:09 UTC
全量重校 0 问题定稿（`proofread-round3.md`）；本句为 fix5 同步当时的状态记录。】
