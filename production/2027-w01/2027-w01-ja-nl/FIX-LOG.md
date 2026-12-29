# FIX-LOG — 2027-w01 ja-nl（VOL.11）

依据 proofread-round2-independent.md（NOT FINAL 2 处），2026-12-28 fixer 修净重渲。
核心层逐字节不动：core-ja text `1848326c40886be3561bbbfce7aaac926a919a437b09ba22e19cbae69d8cc804` 复算一致；freeze diff `--strict-cjk` added CJK 0。

## 修复（仅荷兰讲解层 2 处）

1. P2 讲解框（content12.py:176）：`松の内 Matsu no uchi —` → `松の内 periode van de nieuwjaarsversiering　`（补荷兰释义，与 ja-de/es/fr 同式去罗马字）。
2. P8 答案 #48 简析（content34.py:216）：`in de Tokyo Gymnasium` → `in het Tokyo Gymnasium`。

旧 text SHA `26d26f05603a2f384e16da40655cbabbbeb629cd8f792f3eb246082c21ec5bd3`。

## 重渲

run.py TOTAL 150（A2 48 / B1 75 / B2 27；P1 10、P2–P6 各 18、P7 12、P8 38），零 FLOW OVERFLOW/HEAD TOO WIDE 等警告。
渲染锁 `tools/render.lock.d` 原子 mkdir + owner.txt 回读验明、只释自有锁；可用内存 claim 时 1,231 MB、webpdf 前 1,606 MB（≥500 MB 门）。
render.py → cards 1950×2700 + print raw；webpdf.py → web raw；print 经 jpeg_passthrough + font_dedup，web 经 flate_to_jpeg q80；textmd.py 重出 text.md。
日志：`hidden_files/w01/scratch-fix-ja-nl/`（run/render/webpdf/jpeg/fontdedup/flate/textmd + 各门 log）。

## 全门自查

- freeze diff vs core `--strict-cjk`：added CJK 0，added Latin 399（荷兰讲解层，+1 为新释义串）。
- p8.py compare：CLEAN，150/150 noted 两侧，keydiff [137,138,139,140] 为荷兰翻译键，预期内。
- occlusion_audit：selftest OK，0 flags，NEW vs core 0。
- boxtitle_check：35 titles、480 body lines、0 DEFECT、0 OBSERVE。
- spill_sweep：35 boxes、122 candidates、0 SPILL。
- ja-core-checks：8 条金句 PHRASE=1 各一、kinsoku []、TO-FILL=7、VOL.11=10 / VOL.10=0。
- pdftotext print = web 逐字节一致，各 52,661 B（>0）；两 PDF 均 8 页、1462.5×2025 pt。
- pdffonts：print/web 均为 Noto Serif/Sans CJK JP + Newsreader（web 为 Lucerna 改名版），无 SC 面。
- 旧误串 `in de Tokyo Gymnasium` / `Matsu no uchi` 在 print 文本与 text.md 中 0 处；新串各 1 处。
- P2/P8 卡面目检：P2 释义折行在框内、无溢出；P8 #48 `in het Tokyo Gymnasium` 可见、无压页脚。

## 新四 SHA-256

- text `2027-w01-ja-nl.text.md` 39,247 B `8b7f608302486b6637d33a3b812314a16df809a378a47571808b20e1dc30503b`
- print `Lucerna-VOL11-JA-NL.pdf` 741,822 B `5982ea601593563601ef60a9638e834aa5c55e6c8b04693d39cde4a06f0fdae4`
- web `Lucerna-VOL11-JA-NL-web.pdf` 1,370,679 B `b8e6cf96173b642b81170011c9d3c52950aad77885fa89c4d1f556b30a7dcf9b`
- ABSTRACT `ABSTRACT.txt` 460 B `61df9e8ee867a2fb787e2fe75f85f04d31408c27f17d095596bbdea10d8444ed`（未改）

待独立校对整轮重校（SOP §8）；TO-FILL 7 处不变，按裁定不阻 FINAL。
