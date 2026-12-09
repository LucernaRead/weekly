# FIX-LOG — 2026-w51-pt-zh-cn

## Fix 1 — text.md Q150 导出缺陷（build 后发现）

- **发现**：2026-12-08，coordinator 在盘上核实；builder 自校 CLEAN 漏检此一处。
- **缺陷**：`2026-w51-pt-zh-cn.text.md:1333`（Answers 区 Q150）印的是
  `150. [B1] 写作 — Texto modelo abaixo (范文见下（100 词）)`——raw 葡萄牙语
  registry key "Texto modelo abaixo" 直接暴露给简体中文读者，且无 ✓。
  应为 `150. ✓ 范文见下（100 词）`。
- **根因**：fan-out 的 export 脚本（`export_text_fanout.py`）对全部 150 题一律印
  `{n}. [{level}] {type} — {key}`，没有开放题分支；而核心的 text.md:1984 是
  `150. ✓ Texto modelo abaixo (100 palavras)`，PDF 答案渲染器
  （content8.py:139-140）同样是 `{n}. ✓ {note}` 分支。
  PDF 层本版是对的（content8.py:139 已是 `== "写作"`，与 :111 的 type 一致）——
  只修 text.md 导出，未动 PDF、未重渲。
- **修复位置**：export 脚本的 Answers 循环加开放题分支——当 type 为开放题
  （本版 "写作"，注册表里仅 Q150 一题）时，该行印 `{n}. ✓ {note}`；其他 149 行
  逐字节不动。修复后脚本存于
  `hidden_files/w51/scratch-fix-pt-zh-cn-q150-export-dec08/export_text_fanout.py`
  （原版在 `scratch-fanout-pt-zh-cn-dec08/`，未改动）。
  用修改后的脚本重导出 text.md。
- **验证**：
  - 新旧 text.md 逐行 diff：仅第 1333 行一处变化
    （`150. [B1] 写作 — Texto modelo abaixo (范文见下（100 词）)` →
    `150. ✓ 范文见下（100 词）`），其余 149 题逐字节相同。
  - 重导出时注册表与核心 keydiff 为空（page/level/key 全等，150 题）。
  - print / web / ABSTRACT 三件 SHA 与修复前逐个复核，未变。
- **SHA（2026-12-08 修复后）**：
  - text.md：`5a7b0b2388f9db372388562199710c8ecdc1409f7c0b8c11c0ad70327cbd97c3`，50,651 B
    （旧：`b694c64603490bfe5c3c2293921dbadbdde9c132ea9d256fcef12527e5cdb257`，50,685 B）
  - print PDF：`f9c83297cadc381e99205abe94951afb12d013bca4517598ec9a5aa720d32ea0`，11,069,947 B（未变）
  - web PDF：`f95d841840837b3d920d9ad8beb9dfe79f6a3087cb649816b7d2befa67438c93`，1,318,896 B（未变）
  - ABSTRACT.txt：`cb9a6558ba278d1860eb6fc63b338b7678c18f6f6a8c95631bf870ea532c6d83`，224 B（未变）
- **未动**：核心 core-pt 未动；PDF 未动、未重渲；其他版未碰；无 git 操作；无发布。
