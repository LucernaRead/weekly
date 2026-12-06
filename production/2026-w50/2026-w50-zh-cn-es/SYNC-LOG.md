# W50 2026-w50-zh-cn-es SYNC-LOG — core fix5 同步（2026-12-05）

（本版此前无 SYNC-LOG；fix1 记录见版内 FIX1-LOG.md。）

核心 fix5（core-zh-cn FIX5-LOG，2026-12-05）：`content56.py:106` 一处修正同步进本版。
改法：`"最后两周，全力以赴",` → `"最后一周，全力以赴",`（P5 D 词语配对 81. 冲刺，选项 a）；
其他内容一字未动。改后 grep：旧串 0 命中，新串 2 处（line 22 正文 + line 106 选项）；
键仍为 a（line 110 `["b", "d", "a", "c"]` 未动）；line 111 讲解、line 23 注释栏未动。
事先 grep 全部 FIX*/proofread 日志：此前无任何 fix 动过该串。

## 渲染

- 渲染锁：单 goals 侧锁 `hidden_files/w50/render.lock.d`；token
  `zh-cn-sync-a-es-20261205T1709Z-pid14652`，17:09:44Z 立即取到，17:17:00Z 验 token
  后释放（仅删 owner.txt）。渲染前内存门 968–1,352 MB（≥500 MB）。
- 流程：`run.py`（rc=0，TOTAL 150，overflow 0）→ `render.py`（rc=0，print PDF 直接写出，
  未用 `render_pdf.py`，8 张卡片 1950×2700）→ `webpdf.py`（rc=0）→ `export_textmd.py`
  （rc=0，SVG 格式 .text.md；与同步前文件差 1 行，仅 2198 行修正句，旧文件备份于
  `scratch-zh-cn-sync-a/es.text.md.pre-sync`）。
- 日志：`hidden_files/w50/scratch-zh-cn-sync-a/`（`wait-and-render-sync-a.sh`、
  `wait-and-render.log`、`SYNC-LOG.md`、`es/render-sync.log`、`es/gates-sync.log`、
  `es/freeze-diff.json`）。

## 三产物（同步后，2026-12-05 17:14 UTC 实测）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print PDF `Lucerna-VOL7-zh-cn-es.pdf` | 20,464,383 B（前 20,464,386 B，−3 B） | `d2587ef2104fbe62975e2eec7536c0229b732adabe98b203d6242f8e632bf24f` |
| web PDF `Lucerna-VOL7-zh-cn-es-web.pdf` | 2,606,753 B（前 2,606,745 B，+8 B） | `2c463c5f7d65bf2dda7d6ba497b86eb14c649bb12b247b286fce4b4e50aefdc8` |
| `.text.md` `2026-w50-zh-cn-es.text.md` | 52,224 B / 3,972 行 | `4ffd16afacbe2ac7112c8835e3df1fd605d86ce0025890ed972ba941bd35ba7a` |

同步前三产物（fix1，2026-12-05）：print 20,464,386 B / `b298cab5…17d19`；
web 2,606,745 B / `d8907fa1…74be`；text 52,224 B / `b6f29135…6c09d`。

## 门禁

- freeze baseline：**通过，8/8** SVG 字节一致（core integrity 通过）。
- SVG 字节差分（相对同步前完整哈希）：**仅 p5 变化**（`639dce42…06bc27` →
  `cf775283…9ef188`），其余 7 张字节一致。
- freeze diff 旧版 vs 新版 `--strict-cjk`：**RC=1，逐字审计结论为 0 意外**（与核心
  fix5 同款处理）。仅 P5 +1/−1 串（`最后一周，全力以赴` 换 `最后两周，全力以赴`），
  新增 CJK 1 字 `{'一': 1}`，每页 CJK 总数不变（P5 1022→1022），新增 Latin 串 0；
  其余 7 页零变化（`freeze-diff.json` 已核）。
- p8 extract / compare：**通过**。extract 150/150；compare CLEAN（keydiff=[]）。
- occlusion：**通过，0 flags**（自检 6 类全触发）。
- spill sweep：**通过，0 SPILL**（33 boxes、91 candidates、91 OBSERVE；2 处 [observe]
  为既存 P7 `… — primero hacer X, / luego Y.` 句式框）。
- print/web 文字层一致：**通过**。pdftotext 各 106,656 B，逐字节一致（`cmp` IDENTICAL）；
  8 页逐页 IDENTICAL。
- P8 答案区字号：**通过**。最小 9.98pt（≥9.75pt），316 spans。
- gates.py **36 项通过 / 0 项失败**。旧串核查：PDF 文本「最后两周，全力以赴」0 次；
  新串 2 次；TO-FILL 5 处（既存有意占位）。

## 卡片目检（2026-12-05 17:17 UTC 之后，P5/P8 逐张看过同步后 `cards/*.png`）

- P5 青年：干净；**修正句在位清晰：D 词语配对 81. 冲刺，a.「最后一周，全力以赴」**；
  页顶正文「冲刺最后一周：准考证、考点、文具，三件事先准备好。」完好。
- P8 测验与答案：干净。A–F 六组 + 全部答案 1–150 齐全；答案
  `81. a — 冲刺 = un esprint final, a`（键未变）。
- 其余各页 SVG 与同步前逐字节一致 + 全部门禁绿，覆盖其余页面。

## 状态

同步完 ≠ 定稿。本版既往定稿已撤销，须另派独立全量重校（round4），零问题才算定稿。
未 commit、未 push、未跑 lint --write、未发 Discord。
