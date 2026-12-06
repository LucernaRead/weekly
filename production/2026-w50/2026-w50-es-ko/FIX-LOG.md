# FIX-LOG — 2026-w50-es-ko · round4 D-new `.text.md` P6 表头后半句并回

- **版**：`production/2026-w50/2026-w50-es-ko/`（西班牙语目标 × 韩语读者）
- **日期**：2026-12-05
- **依据**：`proofread-round4.md` §一 D-new；es-sync-C round2 重校 WORK-LOG 缺陷总表
- **修复员**：textmd fix（只改 `.text.md`，未重渲染、未取渲染锁、未动源码/SVG/双 PDF/卡片/其他版、未 commit、未 push）

## 问题

P6 图表标题后半句 `la mayoría absoluta es 176` 在 `.text.md` 中脱位，落在 TO-FILL
结果框之后（改前 L1516，改后并回前 L1516），图表标题 `EL CONGRESO` 之前。
SVG / print / web PDF / 渲染卡 P6 均正确：P6 SVG 同一视觉行有两个同 y 节点
（y=1576），print/web 文字层同行读出
`EL CONGRESO: 350 ESCAÑOS la mayoría absoluta es 176`。
改前即有（改前快照 L1507/L1513 同款脱位），round1–3 未发现，round4 新发现；
与 zh-tw round3 T2 逐字同构。姊妹版 zh-cn 同行在 `.text.md` L1134 为完整一行，
证明导出器本可输出正确顺序。

## 修法

手工并回表头行（与 zh-cn L1134、zh-tw 2026-12-01 复位行同款，分隔符为全角空格 U+3000）：

- 改前 L1510 `EL CONGRESO: 350 ESCAÑOS` → 新 L1510
  `EL CONGRESO: 350 ESCAÑOS　la mayoría absoluta es 176`；
- 删除改前 L1516 单独一行 `la mayoría absoluta es 176`；
- 其余内容逐字节不变（行多重集差仅上述两行删、一行增，`verify_fix.py` 已验）。

## 核验（`verify_fix.py`，ALL PASS，见 `verify_fix.log`）

- **并回行在位**：新 L1510 与 zh-cn L1134、zh-tw 2026-12-01 复位行逐字一致。
- **碎片单独行已消失**：`la mayoría absoluta es 176` 全文仅 1 处（并回行内）。
- **其余内容不变**：改前/改后行多重集差 = 删 2 行、增 1 行（即本次修复本身）。
- **TO-FILL 仍 22 处**（17 × `[TO-FILL]` + 5 × `[TO-FILL — …]`），改前改后一致。
- **PDF 文字层为准**：print/web 双 PDF P6 文字层均单行读出
  `EL CONGRESO: 350 ESCAÑOS la mayoría absoluta es 176`；`.text.md` 并回行
  与该行归一化（全角空格→半角）一致。
- **PDF/SVG 未动**：print `a702587b…`、web `26d187c4…`、P6 SVG `ce6222b6871a…`
  均与 KIT §9 / round4 实测值一致。

## 文件身份（修复后）

| 文件 | 实测 |
|---|---|
| `2026-w50-es-ko.text.md`（新） | SHA-256 `bdac141d26667bd046896ccd11a001c5c5e569419f23fb513ffcca026da545d0`，49,582 B，2,655 行，首行 `# 2026-w50-es-ko` |
| `2026-w50-es-ko.text.md`（旧，同步重渲染后） | SHA-256 `536847af8dcd0e8878abc0bb88881fa318f07ca58254252d02f86554c3afadd3`，49,580 B，2,656 行；备份存于 `scratch-es-ko-zh-tw-textmd-fix/2026-w50-es-ko.text.md.before` |
| print PDF `La-Lucerna-VOL7-es-ko.pdf` | 未动：SHA-256 `a702587b52314a29f59e551a0cd04ef37d797d6a8f49904ddae3dfefd3fbfd55`，3,937,074 B |
| web PDF `La-Lucerna-VOL7-es-ko-web.pdf` | 未动：SHA-256 `26d187c4ae0aba6127230e0ebd6cc24ee2228a5eca8c54ad67ed9c7c267711ba`，673,377 B |

## 其他

- WEEKLY-KIT.md §9 已更新为新 `.text.md` SHA/大小/行数；§14 记本次修复。
- **警告：本次修复只改 `.text.md`，未修导出器。下次任何重导出（同步重渲染、重导脚本）都会再次丢失本修复、缺陷原样复发——重导出前须先修导出器节点顺序（治本，另派任务；本轮不做）。**
- 修完不等于定稿：须另派第 5 轮全量校对，一整轮零问题方可定稿。
- 工作档案：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-ko-zh-tw-textmd-fix/`
  （`fix_textmd.py`、`verify_fix.py`、`verify_fix.log`、`2026-w50-es-ko.text.md.before`、
  `2026-w50-es-zh-tw.text.md.before`、本日志 `WORK-LOG.md`）。
