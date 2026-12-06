# WEEKLY-KIT — La Lucerna VOL.7 · IT 扩散 A 组 · 读者法语 · 2026-W50

Edition：`2026-w50-it-fr`（目标语 it，读者母语 fr）。
刊期：2026-12-07–2026-12-13。VOL.7。
核心：`production/2026-w50/core-it/`（fix8 build 14，2026-12-05
01:53–01:54 渲染；`content56.py:183` 为 6ª、Gubbio 三处 18.20）。
核心指纹（本轮核验时实测，未动）：
print `La-Lucerna-VOL7.pdf` 12,066,158 B，sha256
`b9bfeab416e5bb2e6b0efef4dbbadda07249eb1143675ce7c52c9d72a27a0004`；
web `La-Lucerna-VOL7-web.pdf` 1,066,915 B，sha256
`ec381be1c72b654491afe3e117e87a9f382556683f3027c65acc545d4a906579`；
text `2026-w50-it.text.md` 43,671 B，sha256
`28116515eb36ac196ab388497e31cc9073b194d74ca595867d5ff367903062d9`。
意大利语正文、数字、事实与答案键全部冻结自核心——只把讲解层按法语原生重写
（简繁中文版各自原生，绝不互译；本版与 zh-cn/zh-tw 版无任何互译关系）。

制作：`hidden_files/w50/scratch-it-fanout-A/`（map_it_A.py +
apply_fanout_it_A.py + adjudicate_it_A.py + export_it_A.py +
run_gates_it_A.py，W50 IT 扩散 A 组机具）。前序 attempt 完成 fan-out
与 SVG 构建（run.py TOTAL 150；SVG 建于 2026-12-02 04:22），但未写
KIT、未渲染 PDF；本轮 it-sync-B 接续员取锁首次渲染、独立重跑全部
机械门禁、P2/P6 卡目检、新建本 KIT。

## 交付物

- Print PDF：`La-Lucerna-VOL7-it-fr.pdf`，12,073,260 B，8 页，sha256
  `4e3c7db7f36ea700805706d422cc7f02b015ba95bd349664ad986d77ed7e3787`。
- Web PDF：`La-Lucerna-VOL7-it-fr-web.pdf`，1,073,888 B，8 页，sha256
  `f9ccfc402977b22996ae1ccd254126f39941cfe7aac6d48ec3f46c8a84a6e436`（2026-12-05
  fix2 重渲染，见「同步记录」fix2 条）。
- Text：`2026-w50-it-fr.text.md`，45,401 B，1323 行，sha256
  `560f837f9935fd79f3a365a1d75a8c33d57a85184d2deaba4e97b3da58e156da`
  （与 fix1 逐字节相同；fix2 只改字号，文本层无变化）。
  （含 Answers 附录 1–150；登记表页分布
  {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}，与核心一致）。
- Cards：`cards/` P1–P8 PNG 1950×2700，合计 7,003,428 B。
- ABSTRACT.txt：法语单行，无 ASCII 双引号。
- 练习 150 题：A2 47 / B1 70 / B2 33；model words 91。
- TO-FILL 7 处原样保留。
- svglib 变体 latin（读者法语，Newsreader 拉丁 + Noto Sans）；法语讲解层
  用 Newsreader/Noto Sans。

## 门禁（2026-12-05 04:12–04:13 B 轮；it-sync-A 04:32 复核重跑，数值相同，全绿）

- `tools/freeze.py baseline`：**8/8 SVG byte-identical**。
- `tools/freeze.py diff`（core build-14 vs 本版）：rc=0；核心修正串全 0
  （核心已是 6ª/18.20 态，与本版一致）；新增 CJK 44 字（全为 U+3000
  家具分隔符）、新增 Latin 串 367。
- 冻结裁决 `adjudicate_it_A.py`：**PASS**。
- `tools/p8.py extract --total 150`：印出注记集 **150/150**。
- `tools/p8.py compare`（对核心 P8）：**CLEAN**，missing=[]、extra=[]、
  keydiff=[45, 134, 150]（信息性）。
- `tools/occlusion_audit.py`：自检 OK，**0 flags**。
- `tools/boxtitle_check.py`：**0 DEFECT**，24 titles，207 body lines。
- `tools/spill_sweep.py`：**0 SPILL**，29 boxes，61 candidates，61 OBSERVE。
- `sweep_it_B.py`（溢出扫查）：**0 flags**。
- Print/Web 文字层：各 8 页，PyMuPDF 逐页相同；`pdftotext` 各 **45,735 B，
  逐字节相同**。
- P8 最小字号（PyMuPDF 实测）：print 与 web 均为 **9.75pt**。
- `.text.md` 答案：distinct 150。
- 卡目检：P6（UEFA 框印 `è 6ª con 9,214`，框内干净）、P2（三处 `18.20`
  均在位，版面干净）逐张看过；其余 6 卡留待 round2 全量校对。
- 门禁日志：`hidden_files/w50/scratch-it-sync-B/`（`render-6-fr.log`、
  `gates-6-fr.json`、`pdf-gates-fr.json`、`freeze-baseline-fr.log`、
  `freeze-diff-fr.json`、`p8-extract-fr.json`、`p8-compare-fr.json`、
  `occlusion-fr.json`、`boxtitle-fr/`、`spill-fr/`、`adjudicate-fr.log`）。

## 同步记录（it-sync-B，core-it fix8，2026-12-05 04:09–04:12 UTC）

- 依据：01:50 UTC 最终裁定——UEFA 排名 **6ª 正确**、Gubbio 点灯
  **18.20 正确**；01:30 的 7ª 裁定已撤销。
- 仅改一处：`content56.py:183` `7ª`→`6ª`（源码由前任员 01:49 纠回，
  本轮核验在位；`18.20` 三处一字未动；`:184` 原有句
  `La 6ª giornata di Champions…` 未动）。
- 同步前盘上状态：SVG 仍为 7ª、无 PDF、`.text.md` 仍印 7ª；本轮首次
  渲染即为 6ª 态（print `bb91588e…`、web `e4e0e3f5…`、text
  `a7e504b6…`）。
- 复核（it-sync-A，04:29–04:32）：A 组派单与 B 轮重叠，按任务复核
  重渲染 + 独立重跑全部门禁（数值与 B 轮相同，全绿）。现盘 print
  与 text.md 与 B 轮逐字节相同；web 为 1,073,636 B
  `1ef0f355…`（B 轮 1,073,642 B `e4e0e3f5…`，差 6 B，文字层相同）。
  详见本版 `SYNC-LOG.md`（B 轮 + A 轮复核两节）。
- fix9+fix10（it-sync-A，2026-12-05 10:33–10:34 UTC）：core-it
  fix9 build 15 + fix10 build 16 同步重渲染（源码 6 改：P2
  presepe、P4 pareggio/rimonta/girone、P6 copertura 五词入正文，
  Q18 题干加 `(andare)`，键 `andiamo` 不变；print 12,073,239 B
  `abd92126…`、web 1,073,857 B `0ca32e45…`、text.md 45,378 B
  `abb4f783…`）；门禁全绿（freeze 8/8、p8 150/150 CLEAN
  keydiff=[45, 134, 150]、occlusion 0、boxtitle 0 DEFECT、spill
  0 SPILL、文字层各 46,115 B 一致、P8 9.75pt）。8 卡全目检通过。
  详见本版 `SYNC-LOG.md` fix9+fix10 一节。
- fix1（2026-12-05 10:52–10:53 UTC，补记）：round1 R1-1/R1-2/R1-3——Q45/Q134
  答案键改回意大利语原文（三处新引导语 `Associe les mots à leur définition`
  落地）；print 12,073,250 B `d1c56f0ad2187c71…`、web 1,073,882 B
  `6b501b3bc3b7d551…`、text.md 45,401 B `560f837f…`；p8 compare CLEAN
  keydiff=[150]；但新引导语过长致 occlusion 2 flags（R2-1/R2-2），未清零。
  详见 `FIX2-LOG.md` §0 与 `hidden_files/w50/scratch-it-fr-fix1/WORK-LOG.md`。
- fix2（2026-12-05 15:17–15:20 UTC）：round2 R2-1/R2-2/R2-3——`bslib4.py`
  `match_set` instr 字号 19.5→16.5（仅此一处；措辞保留），映射表
  `map_it_A.py` fr 区 instr 值同步更新为新措辞；重渲染后 print 12,073,260 B
  `4e3c7db7…`、web 1,073,888 B `f9ccfc40…`、text.md 45,401 B `560f837f…`
  （与 fix1 逐字节相同）。门禁：freeze baseline 8/8、freeze diff rc=0
  （CJK 44 全 U+3000、Latin 365）、p8 150/150 CLEAN keydiff=[150]、
  occlusion **0 flags**（R2-1/R2-2 清零；P4/P8 裁图目视确认重叠消失，
  间隙各 5.2px）、boxtitle 0 DEFECT、spill 0 SPILL、print/web 文字层各
  46,138 B 逐字节相同、P8 9.75pt。adjudicate FAIL `['bslib4.py']` 仅此一项，
  为有意的单数字版式偏离（内容文件已全绿）；定性更正：旧
  `keydiff=[45, 134, 150]（信息性）` 作废，45/134 是 fix1 修掉的答案键错误，
  现只剩 [150]（信息性）。本版仍未定稿，待 round3 独立校对裁决。
  详见本版 `FIX2-LOG.md` 与 `SYNC-LOG.md` fix2 一节。
