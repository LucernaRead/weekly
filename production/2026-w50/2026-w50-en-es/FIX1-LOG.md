# en-es fix1 log — round1 唯一问题修复

- Edition: `2026-w50-en-es` (VOL.7), target en / native es
- Date: 2026-12-02, fix1 driver 04:10–04:22 UTC
- Round1 finding: `proofread-round1.md` 问题 1（唯一）— P1 SEARCHES 框脚注西语行溢出框右缘 +5.5px（boxtitle DEFECT，相对核心的回归）
- **修完 ≠ 定稿：round2 全量校对另派，本 log 只记 fix1 修复 + 重渲染 + 机械门禁。**

## 1. 源码修改

`content12.py:85`（P1 右栏 SEARCHES 框，奶油框 `x=1439.5, y=588, w=422.5, h=668`，右缘 x=1862.0；文字基线 y=1244，19pt，`sans`）：

- 旧：`Interés relativo, no cifras exactas de búsqueda.`
- 新：`Interés relativo, no cifras exactas.`

只改该行；冻结英文正文未动。注：该行缩短编辑由前任在 2026-12-02 01:56:59Z 已落盘（`content12.py` mtime），本轮接续时核验在位、与既定修法逐字一致，故未重复改写；旧串仍见于 round1 旧 SVG/`.text.md`（重渲染前）与 `proofread-round1.md`（历史记录）。

预验证（`svglib.text_w`，PIL + 构建同款字体，x=1461.5）：

| 串 | advance 右缘 | 框右缘 1862.0 | 余量 |
|---|---|---|---|
| 旧 | 1867.11（实测墨迹 1867.5） | — | −5.5px |
| 新 | 1752.53 | — | **+109.47px** |

新串墨迹右缘 ≈1752.9px，远在框内。

## 2. 构建

- 渲染锁：token `en-es-fix1-2026-12-02T04:10:13Z`；04:10:13 起 5 秒轮询等锁（持有者 `ko-fanout-A-en-2026-12-02T04:09:13Z`），04:16:04Z 拿到锁；锁后内存 ≥500MB 通过；04:20:11Z 校验 owner 后释放。未删他人锁。
- `run.py` rc=0，`TOTAL exercises: 150`，无 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE。
- `render.py` rc=0；`webpdf.py` rc=0；`.text.md` 重导 rc=0。
- 驱动脚本与全部日志：`hidden_files/w50/scratch-en-es-fix1/`（`fix1.sh`、`fix1.log`、`build-es-fix1.log`、`render-es-fix1.log`、`webpdf-es-fix1.log`、`export-es-fix1.log`、`gates/`）。前任 01:59 轮锁日志另存 `fix1-predecessor-0159.log`。

## 3. 三产物（重渲染后）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| `The-Lucerna-VOL7-en-es.pdf`（print） | 16,980,151 B | `0ca59dc76825897f72d7392eb94e5360d7595e2360f441ccf66abe2068a60196` |
| `The-Lucerna-VOL7-en-es.web.pdf`（web） | 1,749,261 B | `f79f91a628e9028f9d54c3d1145dfbb7c18d774d3f913c9e8c458e0d457e1302` |
| `2026-w50-en-es.text.md` | 54,443 B | `f02a6dd6c0f128b94f2678867937d3528ba07b08296812892ef5991da2a2d1b8` |

核验：新 SVG 中 `Interés relativo, no cifras exactas.` 出现 1 次，旧串 0 次；`.text.md:91` 为新串。

## 4. 门禁（全部重跑，锁释放后跑门禁）

| 门禁 | 结果 |
|---|---|
| freeze baseline | rc=0，**8/8 SVG byte-identical** |
| freeze diff（core-en vs 本版） | rc=0；added Latin 272（讲解层，西语填文所致，rc=0 通过）；added CJK 9（全为 `\u3000` 全角空格） |
| p8 extract | rc=0，noted set 75/150 |
| p8 compare | rc=0，**EXTRA_ONLY**，missing=[] extra=[95]（已裁定接受），keydiff=[150] |
| occlusion_audit | rc=0，自检 6 类阳性全触发、干净对照静默；**0 flags** |
| boxtitle_check | rc=0，20 titles、191 body lines，**0 DEFECT、0 OBSERVE、0 marginal** — round1 唯一 DEFECT 已消除 |
| spill_sweep | rc=1（预期）；34 boxes、152 candidates，**唯一 1 SPILL = 已知 core-en 继承 P1「Palace. (p. 5)」+10.40px**（P1 box bottom y=2290，行 y=2300.4），151 OBSERVE |
| print/web 文字层 + P8 字号 | rc=0，**TEXTDIFF-OK**：8/8 页，posdiff=0，msdiff=0，各页 token 886/959/1068/894/984/1115/982/1893；pdftotext print = web = 48,651 B，逐字节一致；P8 答案区最小字号 **11.25pt**（median 11.25pt，135 spans） |

## 5. 未做

不 commit、不 push、不跑 `lint --write`、不跑 `insert.py`、不发 Discord；未碰其他周；未直接 import 本版 `content*.py`。

## 6. 待 round2

- Round1 唯一问题已修、门禁全绿；仍需一轮独立全量校对（零问题）才算定稿。
- 已知遗留（不在 fix1 范围，属核心）：P1「Palace. (p. 5)」spill +10.40px，须在 core-en 修（`core-en/content12.py:131`，框高 416 → ~444）+ 重渲染，见 KIT Gates 节。
