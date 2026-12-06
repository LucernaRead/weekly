# FIX2-LOG — W50 it-fr fix2（proofread-round2 R2-1/R2-2/R2-3）

- 修复员：it-fr fix2
- 任务派单：2026-12-05 09:53 EST；开工 2026-12-05 ~15:13 UTC，渲染 15:17–15:20 UTC
- 工作范围：仅 `production/2026-w50/2026-w50-it-fr/` + 本轮 scratch
  `hidden_files/w50/scratch-it-fr-fix2/` + 映射表
  `hidden_files/w50/scratch-it-fanout-A/map_it_A.py`（一处值更新，见 §2）；
  不碰其他周/版、核心；不 git add/commit/push；不跑 `lint --write`。

## 0. 前置核对

- `proofread-round2.md` 全文已读（结论未定稿：R2-1、R2-2 两处真实重叠 +
  R2-3 KIT 文档滞后）；`proofread-round1.md` 已读（R1-1/R1-2/R1-3 背景）；
  `WEEKLY-KIT.md`、`SYNC-LOG.md` 已读；fix1 `WORK-LOG.md`
  （`scratch-it-fr-fix1/`）已读——fix1 已修 R1-1/R1-2/R1-3，但其新引导语
  引入了本次两处重叠，occlusion 2 flags 未清零。
- 开工前三产物 SHA 与 round2 给定逐字节一致：print 12,073,250 B
  `d1c56f0ad2187c71…`、web 1,073,882 B `6b501b3bc3b7d551…`、text.md 45,401 B
  `560f837f9935fd79…`（fix1 产物；KIT 当时仍记 fix1 前旧值，见 R2-3）。
- adjudicate 基线（修前实测）：FAIL `['content12.py', 'content34.py',
  'content8.py']`，与 round2 §5 一致；`bslib4.py` 当时通过。

## 1. 根因与方案定夺（实测，不凭经验）

- 缺陷机制（与 fix1 WORK-LOG §5 一致）：`bslib4.py match_set()` 把 instr
  单行画在 `x+196`、字号 19.5；P4/P8 两处右邻栏文字起于相对 x+450.5，
  故 instr 宽度上限 254.5px。新串 `Associe les mots à leur définition`
  在 19.5 下实测 294.7px → 重叠 40.2px；旧串 241.9px（round1 时 0 flags）。
- 候选措辞实测（同套 PIL 度量，`svglib.text_w`，sans 19.5）：
  `Associe les mots aux définitions` 286.0、`Associe les mots et définitions`
  270.9、`Associe mots à leur définition` 265.6、`Associe les mots :
  définitions` 259.0——**19.5 下没有任何带冠词的正确法语措辞能塞进
  254.5px 预算**。因此“保留措辞 + 不改字号”无解；能走的路只有两条：
  （a）改字号，或（b）改回旧串。
- 选（a）字号 19.5→16.5（brief 建议的首选；独行方案（brief 建议之二）
  改动大、有 P8 FLOW OVERFLOW 风险，不取；改回旧串见下段）：
  - 新串在 16.5 下实测 249.2px，余量 5.2px（fix1 已量过 249.3px，
    本轮重测一致）；`ex()` 的 instr（19.5，短串 `Complète` 等）不动。
  - 不改回旧串的理由：R1-3 措辞是 round1 校对员要求的润色、fix1 已
    落地且 round2 确认措辞本身无问题；改回等于无声撤销一次已定的
    校对修正。措辞保留，几何用字号解决。
- 代价（已核实、如实记录）：`bslib4.py` 改动使 adjudicate 新增
  `bslib4.py` 一项 FAIL（见 §2、§4）。其余 11 版 it-* 的 `bslib4.py`
  均与核心仅差家具串（it-ru 另有 CJK 变体），本版是首个因版式原因
  偏离核心布局代码的版；偏离仅一个数字（match_set instr 字号），
  有注释说明，内容文件 adjudicate 已全绿。

## 2. 源码改动（2 处）

| # | 文件 | 改动 |
|---|---|---|
| R2-1/R2-2 | 本版 `bslib4.py:239`（`match_set` 内 instr 行） | 字号 `19.5` → `16.5`，附注释（原因 + 实测宽度 + adjudicate 影响）。`ex()` 的 instr 行（:218）一字未动；其余行未动 |
| adjudicate | `hidden_files/w50/scratch-it-fanout-A/map_it_A.py:534` | `TR["fr"]` 中 `'instr="Abbina le parole"'` 的值由 `'instr="Associe mots et définitions"'` 改为 `'instr="Associe les mots à leur définition"'`，附注释。dict 一键只能一值，“补进映射表”即替换该值；旧串已不在本版任何产品文件里（fix1 后 ×0），不影响反向映射。仅 fr 区这一键受影响，其他语言/版无影响 |

- 未动：三处 instr 文案（`content12.py:269`、`content34.py:211`、
  `content8.py:86`）、题干、答案键（Q45/Q134 意大利语原文保留）、
  Q5/Q32 合法法语注释、核心、其他版。

## 3. 渲染（2026-12-05 15:17–15:20 UTC；锁已释放）

- 锁况：开工时 goals 侧锁主为 `it-sync-C-fix9fix10 2026-12-05T14:51:11Z
  pid=40530`（该 pid 已死，但其 agent 仍在跑 gates，15:07–15:08 有新日志；
  未据死 pid 清锁）；等锁脚本 5 秒轮询，15:17:15Z 取到
  （`it-fr-fix2 2026-12-05T15:17:05Z pid=59799`，等约 2 分钟；其间
  tools 侧锁全程空闲）。渲染前可用内存 1525MB（≥500MB）。
- 渲染：`run.py` rc=0 TOTAL 150（A2 47 / B1 70 / B2 33，model words 91）；
  `render.py` rc=0（cards + print + web）；`export_it_A.py fr` rc=0；
  无 FLOW OVERFLOW / TOO WIDE 警告（P8-keys 的已知良性溢出亦未出现）。
- 渲染后 token 逐字复核一致，15:20:05Z 释放（只删 owner.txt）。
- 新产物 SHA（已落盘；text.md 与 fix1 逐字节相同，因文本层无字号信息）：

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print `La-Lucerna-VOL7-it-fr.pdf` | 12,073,260 B | `4e3c7db7f36ea700805706d422cc7f02b015ba95bd349664ad986d77ed7e3787` |
| web `La-Lucerna-VOL7-it-fr-web.pdf` | 1,073,888 B | `f9ccfc402977b22996ae1ccd254126f39941cfe7aac6d48ec3f46c8a84a6e436` |
| `2026-w50-it-fr.text.md` | 45,401 B，1323 行 | `560f837f9935fd79f3a365a1d75a8c33d57a85184d2deaba4e97b3da58e156da` |
| cards P1–P8 PNG | 合计 7,003,428 B | — |

- SVG 哈希（fix2 渲染后）：p1 `cbecfcb1…`、p2 `8df367fa…`、p3 `c5608147…`、
  p4 `ab5667b8…`、p5 `406fe974…`、p6 `c56266a5…`、p7 `a027f388…`、
  p8 `24fe716d…`（全量见 `postsync-fix2-svg-fr.txt`）。`font-size="16.5"`
  的 instr 行仅在 p2/p4/p8 各一处；P8 其余 16.5 字号行是既有模型文
  （#302c28 正文），与本次改动无关。
- 四层自验全过（源码/SVG/print/web/text.md）：新引导语 ×3、旧串 ×0；
  Q45/Q134 意大利语原文 ×1；法语错键（带句号）×0；Q5/Q32 合法法语注释
  保留；print/web 文字层 instr ×3、Q45/Q134 意大利语原文 ×1。

## 4. 门禁（全部独立重跑；日志 `hidden_files/w50/scratch-it-fr-fix2/`）

| 门禁 | 结果 |
|---|---|
| freeze baseline（核心 build dir 重跑） | **8/8 SVG byte-identical**（p1 `016f81b8…`、p2 `45f190bd…`、p3 `7ea74521…`、p4 `565470fd…`、p5 `1be4e8f6…`、p6 `68758d92…`、p7 `cbd003e1…`、p8 `71ddf923…`；与 round1 基线哈希一致；核心 SVG 完整性复核通过） |
| freeze diff（核心 SVG vs 本版 SVG） | rc=0；新增 CJK **44 字，全为 U+3000**；新增 Latin 串 365（round1 的 367 减 2：Q45/Q134 答案键已改回意大利语，不再计入新增法语串；其余为讲解层法语化，预期内） |
| p8 extract | **150/150** |
| p8 compare（对核心 P8） | **CLEAN**，missing=[]、extra=0、keydiff=**[150]**（Q150 开放写作题，仅信息性；45/134 已修出） |
| occlusion（几何遮挡） | 自检 OK（6 类 planted 缺陷全部触发，干净对照静默）；本版 **0 flags**，核心 0 flags，NEW vs core **0** —— **R2-1、R2-2 已清零** |
| boxtitle（栏头扫查） | **0 DEFECT**（24 titles，207 body lines） |
| spill | **0 SPILL**（29 boxes，62 candidates，62 OBSERVE，与 round1/round2 相同） |
| print/web 文字层 | `pdftotext` 各 **46,138 B，逐字节相同**；逐页字节数亦逐页相同（[4720, 4888, 4566, 4661, 3841, 4936, 4684, 12779]） |
| P8 最小字号 | print 与 web 均为 **9.75pt**（SOP §1.1 下限） |
| adjudicate（核心对照） | **FAIL `['bslib4.py']`** ——仅此一项，为 §1 所述有意的单数字版式偏离（match_set instr 16.5）；**内容文件已全绿**（映射表更新后，`content12/34/8.py` 反向还原与核心一致）。round2 的 FAIL 三文件已消除 |
| text.md 答案 | distinct 150，missing=[] |

- 门禁日志：`gates-fix2.json/.log`、`freeze-baseline-fix2.json/.log`、
  `freeze-diff-fix2.json`、`p8-extract-fix2.json`、`p8-compare-fix2.json`、
  `occlusion-fix2.json/.log`、`boxtitle-fix2/`、`spill-fix2/`、
  `render-fix2-fr.log`、`wait-and-render-fix2.sh`、`gates_fix2.py`、
  `postsync-fix2-svg-fr.txt`。

## 5. 目视确认（裁图亲眼看过，非仅数字）

- P4 裁图 `crop-p4-fix2.png`（B 组引导语行）：`Associe les mots à leur
  définition` 完整可读，其后 `della giornata. (bella)` 完整可读，两处
  之间有清晰空隙。数值：instr 止于 x=983.8，右邻起于 x=989.0，
  **间隙 5.2px**（SVG 实测，同 `svglib.text_w` 度量）。
- P8 裁图 `crop-p8-fix2.png`（F 组引导语行 / H 组模型文首行）：
  `…définition` 尾部与 `Texte modèle: Venerdì 11 dicembre resto a casa
  e guardo` 均完整可读，无互压。数值：instr 止于 x=1434.2，右邻起于
  x=1439.5，**间隙 5.2px**。
- 注意：5.2px 余量偏薄（旧串余量 12.6px）。occlusion 0 flags + 两张
  裁图 + 数值三重确认均通过；后续若核心/讲解层再改此行措辞，须重测
  宽度（上限 254.5px @19.5，249.2px @16.5 现状）。

## 6. KIT / SYNC-LOG 更新（R2-3 已修）

- `WEEKLY-KIT.md`：交付物已更新至本轮实测值（print 12,073,260 B /
  `4e3c7db7…`、web 1,073,888 B / `f9ccfc40…`、text 45,401 B /
  `560f837f…`、cards 7,003,428 B）；同步记录新增 fix2 一节。
- `SYNC-LOG.md`：新增 fix1（补记，见 WORK-LOG）与 fix2 两节。
- 定性更正：`keydiff=[45, 134, 150]（信息性）` 的旧定性已作废——45/134
  是 fix1 修掉的答案键语言错误（非信息性差异），现 keydiff 只剩 [150]
  （Q150 开放写作题，信息性）。历史章节原文保留，定性以本节为准。

## 7. 状态与遗留

- 本版当前状态：**未定稿**（定稿与否由 round3 独立校对裁决，本轮不自评）。
- 本轮未跑 insert.py，未 commit，未 push，未发 Discord；未跑
  `node lint.mjs --write`，未手改 index.json。
- 遗留（请 round3 / 协调员留意）：
  1. adjudicate FAIL `['bslib4.py']`：有意的单数字偏离（见 §1、§4）。
     若协调员希望 adjudicate 全绿，唯一路径是把措辞改回已映射旧串
     （`Associe mots et définitions`，241.9px @19.5，round1 时 0 flags）
     并同步把 `bslib4.py` 改回 19.5、把映射表值改回——但那会撤销 R1-3
     润色，本轮未取该路。
  2. 两处间隙均 5.2px，偏薄（见 §5）。
  3. fix1 WORK-LOG §5 提到的 p3-Q45 检查位置写错问题：本轮验证脚本
     已修正（查 P8 SVG 的 `45. …`），全过。
  4. TO-FILL 7 处原样保留（round2 §9），未动。
