# FIX1-LOG — 2026-w50-es-en（B-1：P1 顶栏横幅西语口号与英语注释相撞）

- 版：`2026-w50-es-en`（es 核心 × 英语读者），VOL.7，刊期 2026-12-07–2026-12-13
- 修复员：es-en fix1，2026-12-01 UTC
- 依据：`proofread-round1.md` §1 B-1（校对第 1 轮唯一问题）；修后须整期重渲染并从头再做一轮全量校对（round2）
- 红线遵守：只改本版 `content12.py` 一行；核心与其它版未动；未跑 insert.py、未 commit、未 push、未发 Discord；未手改 index.json；`production/volumes.json` 未动；工作文件均在 `hidden_files/w50/scratch-es-en-fix1/`，未用 /tmp

## 1. 改了什么（仅一处）

文件 `content12.py:32`（P1 顶栏横幅英语注释，`band` 内第一行）：

```diff
-p.text(RIGHT - 30, 524, "COUNT WEEK　RESULT TO FOLLOW", 27, "sans", True, GOOSE, anchor="end")
+p.text(RIGHT - 30, 524, "COUNT WEEK　RESULT TO FOLLOW", 24, "sans", True, GOOSE, anchor="end")
```

- 修法：英语注释字号 27pt → 24pt（文案一字未动，位置/基线/右缘锚点一律未动）。
- 选择理由：右移不可行——注释已是 `anchor="end"` 锚在右缘 `RIGHT-30=1832`，再右移即出横幅；
  移至第二行不可行——第二行已有西语副标（y=568）与英语第二行 `Official result　See page 6`；
  缩短文案会丢信息（核心同位置为「正式计票周　结果待填」两半含义，删一半即丢一半）。
  缩小字号是唯一不丢信息、只动一处数字的修法：24pt 仍明显大于第二行 18pt，层级不变。
- 未动：口号本身（46pt/700，x=118）、第二行中英文、横幅矩形（y=470–588）、其它 7 页、
  其它任何源码行。改前备份：`scratch-es-en-fix1/content12.py.before-fix1`
  （SHA-256 `6897139521a8b329c0bda07736f026afca6baedd17b2a3482ca967538044084a`）；
  `diff` 仅此一行。

## 2. 改前改后对照（SVG 实测，`p1-portada.svg`）

| 项 | 改前（round1 实测） | 改后（fix1 实测） |
|---|---|---|
| 口号 `¡EL RESULTADO OFICIAL LLEGA ESTA SEMANA!` | x=118.0，46pt/700，宽 1175.4px，右缘 ≈1293.4 | 未动：x=118.0，46pt/700，宽 1175.4px，右缘 1293.4 |
| 英语注释 `COUNT WEEK　RESULT TO FOLLOW` | 27pt/700，左缘 x=1307.1，宽 524.9px，右缘 1832 | **24pt/700，左缘 x=1365.4，宽 466.6px，右缘 1832** |
| 口号右缘 → 注释左缘 间距 | **约 13.8px**（`!` 的点与 `C` 几乎相接） | **72.0px**（≥60px 要求，余量 12px；与 de 版 `ZÄHLWOCHE` 间距约 59px 相当） |
| 第二行 `Official result　See page 6` | 18pt，左缘 1615.2 | 未动 |
| 横幅内其它元素 | — | 无新碰撞：注释右缘仍为 1832（未动），左缘右移远离口号 |

目检：`scratch-es-en-fix1/p1-banner-fix1.png`（横幅全幅）+ `p1-junction-fix1.png`
（接缝处 3× 放大）：`SEMANA!` 与 `COUNT WEEK` 已明显分开，`!` 的点与 `C` 之间为空白；
两行中英文各自清晰，无新重叠。

## 3. 重渲染

- 锁：`hidden_files/w50/render.lock.d/owner.txt`，noclobber 原子取锁、读回验证 token，
  第 1 次即取到；渲染前可用内存 1079MB（≥500MB 门）；`run.py` rc=0、`render.py` rc=0；
  2026-12-01 02:44:17Z `RENDER OK`，验 owner 后释放。日志：
  `scratch-es-en-fix1/render-fix1.log`、`run-fix1.log`、`render-py-fix1.log`、
  锁脚本 `wait_and_render_fix1.sh`。
- `run.py`：0 条 FLOW OVERFLOW / HEAD TOO WIDE；TOTAL 150；级别 A2 47 / B1 75 / B2 28；
  按版 P1 10、P2–P6 各 18、P7 12、P8 38；范文 99 词——与 KIT 一致。
- 仅 p1 SVG 变化；p2–p8 SVG SHA 与 KIT §9 逐一一致（见 §4）。

## 4. 新旧产物 SHA（旧值 = KIT §9 / round1 实测；新值 = 本次重渲染后实测）

| 文件 | 旧值 | 新值 |
|---|---|---|
| print `La-Lucerna-VOL7-es-en.pdf` | 2094723 字节，`bacf2657f6aa1da449ceafc3cbb40f3f7275be788285383095a57f670ddba445` | **2094727 字节，`1ffcd881a6e4c2af5de4e459477746bfb6e554fbc94670d7a64bfdfd2b77ba87`** |
| web `La-Lucerna-VOL7-es-en-web.pdf` | 399860 字节，`d713ac79f638ed585dea06b13a97075849c43448d630ca653aeea3c0572eb74d` | **399860 字节，`b8d0cf9bb58400a6cb0d8b0ca5fe5ba7217bcbf2b10138d4be86b6683c13accb`** |
| `2026-w50-es-en.text.md` | 47049 字节，`6100b5405a85e3c4968ab6eda4a46bbbe19fe4bd6900a9987b56fbcf377f6023` | 未变（文案未动，仅字号变）：47049 字节，`6100b540…` |
| `svg/p1-portada.svg` | `f437fd04632f57e61134f3f9a3d03c3710e3bbcc55e6501cb1bf150b5c81304f` | **`7bcf82632ec14ff3a5acf88f8ef2d357a07bd2af5e158a49e9b2be8ef653ec95`** |
| `svg/p2–p8` | 与 KIT §9 一致 | 未变（SHA 逐一一致） |

## 5. 门禁结果（独立重跑，`scratch-es-en-fix1/run_gates_fix1.py`，日志 `gates-fix1.log` / `gates-en.json`）

| 门禁 | 结果 |
|---|---|
| `tools/freeze.py diff`（core-es SVG vs 本版 SVG） | rc=0；新增拉丁串 427 条（与 round1 同值，读者语讲解＋答案注释）；新增 CJK 8 个，全为 U+3000 表格分隔符；西班牙语正文冻结 ✓ |
| `tools/p8.py extract`（本版 P8，total 150） | 150/150 ✓ |
| `tools/p8.py compare`（fix3 核心 P8 vs 本版 P8，total 150） | **CLEAN**，missing=[]、extra=[]、keydiff=[137, 138]（翻译题注释按读者语重定向，预期差异，与 round1 同值）✓ |
| `tools/occlusion_audit.py`（本版 svg/） | 自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** ✓ |
| 栏头出框扫查（`sweep_text_overflow_fix1.py`，右缘 >1890 或 y>2690） | **0 flags** ✓ |
| print/web PDF 文字层（PyMuPDF 逐页比对） | 8/8 页逐字相同 ✓；`pdftotext` 各 47903 字节、逐字节相等（round1 为 47900 字节；+3 字节源于横幅字号变化后的 pdftotext 断词，双 PDF 一致，门禁以双 PDF 相等为准） |
| P8 答案最小字号（PyMuPDF，P8 y>900 区） | 10.125 pt ≥ SOP §1.1 下限 9.75 pt ✓ |
| TO-FILL 22 处 | SVG 22 处 = `.text.md` 22 处 = print 22 处 = web 22 处，四处一致 ✓ |
| Q75 抽查 | `jugar` SVG 4 处、`jugando` SVG/`.text.md`/双 PDF 文字层 0 命中 ✓ |

注：freeze baseline 未重跑——属核心重渲染，超出本轮收尾范围（round1 §7 同注、sync-A §10 同注）；
p8 compare 已对 fix3 实测核心 P8 做对照，extract 150/150。

## 6. 后续

按 SOP §8，修后须从头再做一轮全量校对（round2），一整轮零问题方可定稿。本日志与
KIT §11 记录本次 fix1；round2 校对员请以新 SHA（§4）为准核对产物。
