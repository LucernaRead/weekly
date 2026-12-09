# FIX3-LOG — 2026-w51-pt-de (text.md Q150 导出缺陷修复)

- 日期：2026-12-08
- 依据：proofread-round3.md（round-3 唯一 issue），Coordinator 已核实缺陷属实
- SOP：SOP-2026-w51.md §8 校对闭环（发现问题 → 改源码 → 重校对至零问题）

## 缺陷

`2026-w51-pt-de.text.md:1333`（Answers 区 Q150）印的是：

> `150. [B1] Schreiben — Texto modelo abaixo (Modelltext unten (100 Wörter))`

raw 葡萄牙语 registry key `Texto modelo abaixo` 直接暴露给德语读者，且无 ✓。

应为：`150. ✓ Modelltext unten (100 Wörter)`。

## 根因

fan-out 的 export 脚本对全部 150 题一律印 `{n}. [{level}] {type} — {key}`，没有开放题分支；而核心的 text.md:1984 是 `150. ✓ Texto modelo abaixo (100 palavras)`，PDF 答案渲染器（content8.py:139-140）同样是 `{n}. ✓ {note}` 分支。PDF 层本版是对的（content8.py:139 已是 `== "Schreiben"`，Q150 ✓ 已在 P8 卡上核实）——只修 text.md 导出，不动 PDF、不重渲。

## 修复

- 位置：`hidden_files/w51/scratch-fanout-pt-de-dec08/export_text_fanout.py`（Answers 循环），只加开放题分支：
  - `type == "Schreiben"` 时该行印 `{n}. ✓ {note}`（与 content8.py:139-140 同一判定）；
  - 其余 149 题保持原格式不变。
- 本版 `Schreiben` 仅 Q150 一题（registry 核实：n=150，key=`Texto modelo abaixo`，note=`Modelltext unten (100 Wörter)`）。
- 用修改后的脚本重导出 text.md；重导出脚本的 registry 交叉核对仍通过（150 题，keydiff vs core = []）。
- 核心未动；其他版未动；PDF 未动、未重渲。

## 修复后核对

- 旧 text.md 与新 text.md 逐行 diff：仅第 1333 行一处变化（`diff` 输出仅 `1333c1333`），行数同为 1333 行。
- 新 Q150 行：`150. ✓ Modelltext unten (100 Wörter)`。
- `Texto modelo abaixo` 在新 text.md 中出现 0 次。
- 重导出未触及其他版文件（导出前后 10 分钟内版目录仅 text.md 被改写；SVG/PDF/ABSTRACT 均未动）。

## 新 text.md SHA（入仓时重 pin）

- SHA-256：`36e57fea81145fa473205c5fd14a53b4d85ff6b6c72c5572487d62bac2738881`
- 字节数：51,603 B（旧 51,640 B，−37 B，恰为一行改动之差）
- 旧 SHA-256：`fb7a3f3b27f9612d1204663a9fe247c539d666d3843aaa1f050056ec2f1f006c`

## 三件未变 SHA 复核（改后实测，与任务给定值逐项一致）

| 文件 | SHA-256 | 字节数 |
|---|---|---|
| Lucerna-VOL8.pdf（print） | `21ab40c913a28ffee95add0a45dc1aa924da389dcd1fc2374f099f9a574d3c42` | 9,430,376 |
| Lucerna-VOL8.web.pdf（web） | `9ca92e5f31d340069713cdd932b7e7f0b98e275bfb6095303d6a79159de2a8fc` | 937,923 |
| ABSTRACT.txt | `c5d626994fdf3840bf888bc6f3f2b2247fdfcdd14bd19ada7c939e73677ec87d` | 235 |

## 状态

- 未发布、未 commit、未碰 /home/hatch/workspace/weekly-direct。
- 本轮 round-3 唯一 issue 已修；待 coordinator 安排全新 round-4 全量校对（按 SOP §8，修复后须从头再做一轮全量校对至零问题才算定稿）。
- 工作记录：`hidden_files/w51/scratch-fix-pt-de-q150-export-dec08/`（修前 text.md、export 脚本修前/修后副本、重导出日志）。
