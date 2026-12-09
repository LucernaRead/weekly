# FIX2-LOG — 2026-w51-ko-en (round-2 fix, 2026-12-08)

## 缺陷 D1（round-2 NOT FINAL，唯一 1 个）

`2026-w51-ko-en.text.md:919` 是旧版：

- 旧：`Leave a space after 「中」.`
- 应为：`Leave a space before 「中」.`

## 根因

- text.md 于 19:37 导出；F5 修复（FIX-LOG.md §F5：`after` → `before`）19:38
  才进 `content7.py:65`，之后 text.md 从未重导出。
- 源、P7 SVG（`svg/p7-mal.svg`）、两份 PDF 在 F5 修复 + F6 重渲后已全部
  正确（pdftotext 均提 `Leave a space before 「中」.`），只有 text.md 滞后。

## 修复（只重导出 text.md）

- 命令（本科自己的 textmd.py，不动任何 .py 源、不重渲 PDF）：
  `python3 textmd.py . 2026-w51-ko-en <new> "Lucerna Korean Weekly VOL.8 — LG cyberattack · flu · The Second Signal"`
- 导出到 scratch 后先 diff，确认后再覆盖正式 text.md。
- content*.py 的 mtime 未变（content7.py 仍为 19:38:44），未动任何源。

## diff 结果

- 新旧 text.md 各 1129 行，diff 恰好只有 1 行：
  ```
  919c919
  < Leave a space after 「中」.
  ---
  > Leave a space before 「中」.
  ```
- 无其他差异。text.md 现与源 content7.py:65、P7 SVG、两份 PDF 一致。

## SHA（修复后）

| 文件 | SHA-256 |
|---|---|
| `2026-w51-ko-en.text.md`（新） | `9e5f09b5fcec2204185bbd657d5f41331a7f927db650804b8c51e06298ea4592` |
| `Lucerna-VOL8.pdf`（print，未变） | `6cd75ac02e7ef80e0694c4027e836bec429221f2a3189652d4da78db99fb0190` |
| `Lucerna-VOL8-web.pdf`（web，未变） | `686d5e190b0032c58ca4cf9c759a0c1722d67bde86b465e1c38122e97e1f7837` |
| `WEEKLY-KIT.md`（未变） | `19834ed2c7e5a90e493eaf1fd0ed5a4ea94075ffbfa4f5d864bc1176d016cf83` |

其余 3 个 SHA 与任务给出的值逐字节一致，未变。

## 未做项

- 二校观察项：edition 的 check_core.py 仍指向 core-ko——本次不改（非缺陷）。
- Q39/Q111/Q112 不适用本科。
- 未发布、未 commit、未碰共享 worktree `/home/hatch/workspace/weekly-direct`。

## 待后续

- 协调员另派全新 round-3 二校。
