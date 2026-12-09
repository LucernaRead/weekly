# FIX-LOG — 2026-w51-pt-zh-tw

## Fix 1 — text.md Q150 导出缺陷（build 后发现）

- **发现**：2026-12-08，coordinator 在盘上核实；builder 自校 CLEAN 漏检此一处。
- **缺陷**：`2026-w51-pt-zh-tw.text.md:1333`（Answers 区 Q150）印的是
  `150. [B1] 寫作 — Texto modelo abaixo (範文在下方（100 個單字）)`——raw 葡萄牙语
  registry key "Texto modelo abaixo" 直接暴露给繁體中文读者，且无 ✓。
  应为 `150. ✓ 範文在下方（100 個單字）`。
- **根因**：fan-out 的 export 脚本（`export_text_fanout.py`）对全部 150 题一律印
  `{n}. [{level}] {type} — {key}`，没有开放题分支；而核心的 text.md:1984 是
  `150. ✓ Texto modelo abaixo (100 palavras)`，PDF 答案渲染器
  （content8.py:139-140）同样是 `{n}. ✓ {note}` 分支。
  PDF 层本版是对的（content8.py:139 已是 `== "寫作"`，与 :111 的 type 一致）——
  只修 text.md 导出，未动 PDF、未重渲。
- **修复位置**：export 脚本的 Answers 循环加开放题分支——当 type 为开放题
  （本版 "寫作"，注册表里仅 Q150 一题）时，该行印 `{n}. ✓ {note}`；其他 149 行
  逐字节不动。修复后脚本存于
  `hidden_files/w51/scratch-fix-pt-zh-tw-q150-export-dec08/export_text_fanout.py`
  （原版在 `scratch-fanout-pt-zh-tw-dec08/`，未改动）。
  用修改后的脚本重导出 text.md。
- **验证**：
  - 新旧 text.md 逐行 diff：仅第 1333 行一处变化
    （`150. [B1] 寫作 — Texto modelo abaixo (範文在下方（100 個單字）)` →
    `150. ✓ 範文在下方（100 個單字）`），其余 149 题逐字节相同。
  - 重导出时注册表与核心 keydiff 为空（page/level/key 全等，150 题）。
  - print / web / ABSTRACT 三件 SHA 与修复前逐个复核，未变。
  - 修复后 text.md 全文不再含 "Texto modelo abaixo"（grep 0 处）。
- **SHA（2026-12-08 修复后）**：
  - text.md：`32d224e7ec5b0c4f96a9f14946344f96722f90cbf32be61f4573daadc219a395`，50,481 B
    （旧：`35d97524ff5711583982772bb01df12b4ea7da52ce9ddc6376210350857be5b9`，50,515 B）
  - print PDF：`4041a70fcdcc5b399a9ccfa0a2308c8953f2ab2a8956fb46211d291729aed94b`，11,122,557 B（未变）
  - web PDF：`d98c0a8e23af0371afc41672268ebfdf8296bd380917b3ab976d55859ee7a288`，1,427,487 B（未变）
  - ABSTRACT.txt：`df19859a1d7caa25c414105f986f26c567e2dab4b1ef6129e09426056cfac840`，490 B（未变）
- **未动**：核心 core-pt 未动；PDF 未动、未重渲；其他版未碰；无 git 操作；无发布。
