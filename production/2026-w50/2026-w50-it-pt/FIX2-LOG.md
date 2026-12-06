# FIX2-LOG — 2026-w50-it-pt（round2 修复，第 2 轮）

- 版：意大利语目标 × 葡萄牙语读者（it-pt），刊期 2026-12-07–2026-12-13，VOL.7
- 依据：版目录内 `proofread-round2.md`（2026-12-02，结论未定稿，3 项）
- 本轮只改 R2-1、R2-2；R2-3 不动（核心层错误，core-it fix6 的活，见下）
- 只改源码，不渲染、不重导 `.text.md`、不跑渲染门禁、不取渲染锁、不 commit、不 push、不跑 `lint --write`。渲染待 core-it fix6 完成后的同步一次做。
- Python 一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`；未直接 import `content*.py`。

## R2-1 — P5 E TU? 问句恢复意大利语（已改）

- 位置：`content56.py:48`（P5 右栏 E TU? 框，`etvous`）
- 改前：`E tu? De que jovem cantor gostas mais? Escreve duas frases em italiano.`
- 改后：`E tu? Quale giovane cantante ti piace di più? Escreve duas frases em italiano.`
- 说明：问句本身是学习对象，恢复意大利语；指示句 `Escreve duas frases em italiano.` 保持葡语（与 P2/P3/P4 的 E TU? 框模式一致：意大利语问句 + 葡语指令）。
- 答案键、题干、意大利语正文均未动。

### map 同步调整

- 文件：`hidden_files/w50/scratch-it-fanout-B/map_it.py`，TR["pt"]，第 263 行
- 改前值：`"E tu? Quale giovane cantante ti piace di più? Scrivi due frasi in italiano.": "E tu? De que jovem cantor gostas mais? Escreve duas frases em italiano."`
- 改后值：`"E tu? Quale giovane cantante ti piace di più? Scrivi due frasi in italiano.": "E tu? Quale giovane cantante ti piace di più? Escreve duas frases em italiano."`
- 说明：fix1 时该条目为整句补过葡语映射；现把值改回“意大利语问句 + 葡语指令”，与版源码改后文字逐字一致。键（意大利语核心原文）未动。只改 TR["pt"]，不碰 nl/ru 兄弟版映射。
- 目的：使 `adjudicate_it_B.py pt` 的反向映射（值 → 键）仍能把版源码还原为 core，冻结裁决仍能通过。

## R2-2 — P1 IN BREVE SANREMO 条译出意大利语残片（已改）

- 位置：`content12.py:134`（P1 右栏 IN BREVE / EM RESUMO 框，`brefs` 的 SANREMO 条）
- 改前：`«Sarà Sanremo» é na sexta-feira, 11 de dezembro: sei finalisti, un posto. (Página 5)`
- 改后：`«Sarà Sanremo» é na sexta-feira, 11 de dezembro: seis finalistas, um lugar. (Página 5)`
- 说明：只改 `sei finalisti, un posto` → `seis finalistas, um lugar`；其余意大利语核心正文不动。`content12.py:95` 的 `i sei finalisti` 是意大利语核心层标题（P5 目录行 `("Pag. 5", "Sarà Sanremo: i sei finalisti", "B1")`），未动。`content56.py:36` 的 facts 行 `Sanremo Giovani: sei finalisti, un posto tra i Big di Sanremo 2027.` 是意大利语核心正文，未动。
- 答案键、题干均未动。

### map 同步调整

- 文件：`hidden_files/w50/scratch-it-fanout-B/map_it.py`，TR["pt"]，第 214 行
- 改前值：`"«Sarà Sanremo» è venerdì 11 dicembre: sei finalisti, un posto. (Pagina 5)": "«Sarà Sanremo» é na sexta-feira, 11 de dezembro: sei finalisti, un posto. (Página 5)"`
- 改后值：`"«Sarà Sanremo» è venerdì 11 dicembre: sei finalisti, un posto. (Pagina 5)": "«Sarà Sanremo» é na sexta-feira, 11 de dezembro: seis finalistas, um lugar. (Página 5)"`
- 说明：键（意大利语核心原文）未动，只改值；只改 TR["pt"]，不碰兄弟版。目的同 R2-1：反向映射仍能还原为 core。

## R2-3 — P6 IL RANKING UEFA：7ª 应为 6ª（未动，待 core-it fix6 同步）

- 位置：`content56.py:183`（P6 框 IL RANKING UEFA）：`Nel ranking stagionale l'Italia è 7ª con 9,214 punti.`
- 本轮未改：该句是意大利语核心层原文，11 个 it-* 版全家一致，修复须改 core-it（影响全部 11 版）并重渲染，属 core-it fix6 的活。
- 现状核实（2026-12-02）：core-it 的 `content56.py:183` 已改为 `6ª`（fix6 在途），本版仍为 `7ª`；fix6 完成后的同步须把本版该行同步为 `6ª`（9,214 分不动），并随同步重渲染、重导 `.text.md`、重走全量校对。

## 校验

- `py_compile`：`content56.py`、`content12.py`、`map_it.py` 均通过（未 import `content*.py`）。
- 源码旧串核查：版源码内 `De que jovem cantor`、`sei finalisti, un posto`（葡语层）已清零；残留的 `sei finalisti, un posto` 仅见于 `content56.py:36` 意大利语核心 facts 行，属核心正文，正确保留。
- 冻结裁决核查（`adjudicate_it_B.py pt`，只读核对，未改版文件）：`content12.py` / `content34.py` / `content7.py` / `content8.py` 反向还原后与 core 零差异；`content56.py` 仅剩 1 处差异，即 R2-3 的 `7ª`（本版）vs `6ª`（core，已由 fix6 改动）——R2-1、R2-2 两处均已干净还原，map 同步调整有效。待 fix6 同步把本版 `7ª` → `6ª` 后，裁决应恢复 PASS。
- 未渲染：print/web PDF、SVG、`.text.md` 仍为 fix1 状态（含 R2-1/R2-2 旧文与 R2-3 的 `7ª`），以 fix6 同步渲染为准；本轮不取渲染锁、不渲染、不重导 `.text.md`、不跑渲染门禁。

## 工作日志

- `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-it-pt-fix2/`
