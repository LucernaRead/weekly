# proofread-builder-selfcheck-fix-watermark.md — 2026-w51-ja-ru（Builder 自校，水印修复后）

**这不是独立校对，不是 FINAL。** 这是修复 agent 对自己修复的自校。
Round-2 独立校对的 FINAL（0 issues）未覆盖 Kiyomizu 水印缺陷；
本版在出版前仍须一次全新独立 round-3 校对。

- 时间：2026-12-08 05:28–05:35 UTC
- 修复范围（唯一改动）：`assets/kiyomizu-red-house.jpg` 960×720
  （SHA `651cb3de…`，带水印）→ 核心裁剪版 960×668
  （SHA `4c0b0ace…`）；仅重建 P3；其余 7 页 SVG 逐字节未变；
  正文零改动（`.text.md` 与修复前逐字节相同）。

## 1. 重建后 P3 全读（渲染卡片）

- 版头 `文化 ぶんか` / `Lucerna` / `レベル A2→B1 今年の漢字と紅白
  Иероглиф года и «Кохаку»` 在位；页脚
  `Lucerna ЯПОНСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.8 … Страница 3 из 8` 在位。
- 主文（今年の漢字 12月14日清水寺発表、応募締切 12月9日、紅葉見頃、
  紅白 12月31日 19:20–23:45、41組+特別企画1組、ちいかわ興収
  193.6億円、TO-FILL 2 处留空）与修复前逐字一致（SVG 文本差分 0 行）。
- 清水寺照片（右上，x=1439.5 y=200 w=422.5 h=290，与核心一致）：
  朱红山门构图完整；2× 全图 + 底边条 + 两底角 3× 均无
  `REDMI NOTE 13 PRO`、无 `2026.06.18 06:49`、无任何水印残留。
- 图注 `清水寺の朝の風景。今年の漢字の発表は、12月14日です。` +
  `写真：HAGAT hOMSZE – CC0 (Wikimedia Commons)` 在位；文化日历、
  练习 A/B/C/D（29–46 题）与修复前一致，无新增遮挡或溢出。

## 2. 机械门禁（修复后全重跑）

`gates_fix_ru.py`：**17/17 PASS**（日志见
`hidden_files/w51/scratch-fix-ja-ru-watermark/gates-fix.log`）。
run_log_clean（TOTAL 150，HEAD/FLOW/BOXTITLE 0）；p8_extract 150/150；
p8_compare CLEAN，keydiff=[137,138,139,140]（E 节翻译题，预期）；
keydist 64（A24/B23/C17）；freeze_repro 8/8；freeze diff added CJK 19
（与修复前裁定一致）；print/web 文字 posdiff=0 msdiff=0（2,644 字）；
pdftotext 三模式逐字节一致（plain 58,748 / layout 106,870 / raw
57,773 B）；P8 字号最小 9.98 pt；P8 真实最后基线 SVG `<text y>`
y=2516.55、PDF span-origin y=2516.53（< 2560）；chips 与核心一致；
§1.1 干净；spill 0；occlusion 0（NEW vs core 0）；boxtitle 0；
ja-core-checks / bandscan 通过。D2 接缝 105 个、0 零/负间隙、最小
2.80 px（与修复前相同）；D3 最紧两接缝（P8 keys 16/17）2× 目检间隙
清晰。

## 3. SHA 表（修复后终版）

| 文件 | SHA-256 | 大小 |
|---|---|---|
| Lucerna-VOL8-ja-ru.pdf（print，<1 MB） | `31346f07b749c6807c8f3ef6523a84b1d73575f17cb1c555a7eba6330ebc18d0` | 892,024 B |
| Lucerna-VOL8-ja-ru.web.pdf | `bcffbd316270a89b93239009d13a2d4e234a998a35e240f8321511da679909b9` | 2,454,743 B |
| 2026-w51-ja-ru.text.md（未变） | `eff3d40c3bd3bb3f2639afb454aa21138cfa070f22f576c82b98b0f59385a509` | 63,273 B |
| ABSTRACT.txt（未变） | `dae0e53d81eeaeb910fad393f0cb871439928d877a5b68bc84b96183894e3192` | 458 B |
| assets/kiyomizu-red-house.jpg（已换） | `4c0b0aced0fc008934e85a0247b26436d5964127341d8da27adcbc0d7266b7e6` | 189,926 B，960×668 |
| svg/p3-bunka.svg（仅改动页） | `29659f5a5d03194023d32881cc6b946c3aea0b4da2ecbea7594d64dea60c1308` | — |

修复前资产已逐字节备份：
`hidden_files/w51/scratch-fix-ja-ru-watermark/kiyomizu-red-house-PREFIX-960x720.jpg`
（SHA `651cb3de…`，cmp clean）。

## 4. 自校结论

- 修复范围内 0 issues：水印已除、构图完整、位置未变、正文未动、
  全部门禁全绿。
- **这不是出版放行。** 须等全新独立 round-3 校对（0 issues）后方可出版。
