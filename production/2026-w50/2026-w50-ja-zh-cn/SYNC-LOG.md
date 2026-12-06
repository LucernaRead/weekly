# SYNC-LOG — W50 ja-zh-cn：新建（C 组 fan-out，2026-12-05）

**任务**：从 core-ja 新建 ja-zh-cn 版（目标语日语，读者母语简体中文；本版即核心本身）。执行：2026-12-05 06:42–13:25 UTC，执行员 ja-fanout-C。脚本：`hidden_files/w50/scratch-ja-fanout-C/`（`build_zh_cn.py` / `wait-and-render-c.sh` / `export-textmd-fanout.py` / `gates_post_ja.py`）。

## 1. 改法（核心直接复制；讲解层一字未动）

- 直接复制 core-ja 整棵（排除 svg/、cards/、__pycache__、WEEKLY-KIT.md、ABSTRACT.txt、PDF、text.md）。ABSTRACT.txt 直接复制核心版。
- 唯一改动（`build_zh_cn.py`）：各 content 文件的 `OUT` 行由核心 svg 路径改为本版相对路径；`render.py` 的 `BASE` 改为本版目录、print PDF 名改为 `Lucerna-VOL7-JA-ZH-CN.pdf`。bslib4.py、svglib.py（含 JP 变体路由）一字未动——W49 已验：zh-cn 网页 PDF 嵌 JP 变体 CJK 字体。
- diff 核实：bslib4.py、svglib.py、run.py 与核心全同；content*.py 仅 OUT 行不同；render.py 仅 BASE 与 PDF 名不同。
- 核心 FIX1（`6戦`→`2戦`）与 FIX4（Q51 题干加 `NHK杯で`）均已在复制的核心树里。

## 2. 渲染

- `run.py` rc=0：TOTAL 150（A2 48 / B1 75 / B2 27；页 10/18/18/18/18/18/12/38；范文 175 字）；FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE 0 条。
- 渲染锁：`render.lock.d` noclobber 取锁（5 秒轮询，等 2 分钟，第 22 次取到；取锁时可用内存 920 MB）；`render.py` rc=0（8 卡 + print PDF，2026-12-05 13:19 UTC）；`webpdf.py` rc=0；13:19:57 释放（只删 owner.txt，目录保留）。
- `.text.md` 用 fan-out 通行导出器重导（SVG `<text>` 文档顺序），与核心 .text.md 逐字节相同（`cmp` IDENTICAL）。

## 3. 三产物 SHA（2026-12-05 13:19–13:21 UTC 实测）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print PDF `Lucerna-VOL7-JA-ZH-CN.pdf` | 19,560,692 B | `66e310110322918f50468e4100cb18fd717ce181b84d557f685a46cae1337beb`（与核心 print PDF 逐字节相同） |
| web PDF `Lucerna-VOL7-JA-ZH-CN-web.pdf` | 2,548,662 B | `b3d87251d61ee910f092a8368ecf00a08e2c4fbbd5d780381f307c8afc931793`（与核心 web PDF 差 9 字节，见 §5） |
| `.text.md` `2026-w50-ja-zh-cn.text.md` | 51,256 B，4,638 行 | `a65a7cccc9bac935ef37066f9504b5f0eed43948d8032cdd912ea945f4caccd1`（与核心 .text.md 逐字节相同） |

## 4. 门禁结果（`gates_post_ja.py zh-cn`，`gates/gates-ja-zh-cn.json`，ALL PASS）

- run-log clean：HEAD/FLOW/BOXTITLE 0 条，TOTAL 150。
- freeze repro：8/8 SVG 字节一致。
- freeze diff vs core：added 0 / removed 0；CJK 总量 core 13076 = edition 13076；Latin added 0（8 张 SVG 与核心逐页一致）。
- p8 extract / compare：150/150；CLEAN，keydiff []（本版即核心）。
- 单选键分布：64 键 A24/B23/C17，未回退。
- occlusion：0 flags，NEW vs core 0。boxtitle：35 titles、483 body lines，0 DEFECT。spill：0 SPILL（36 盒、126 OBSERVE）。
- print/web 文字层一致：8/8 页 posdiff=0 msdiff=0；pdftotext 各 48,375 字节，SHA-256 相同。
- P8 答案区字号：最小 9.98 pt（中位数 9.98 pt，841 spans）。
- P8 level-chip：A2 9 / B1 24 / B2 2，与核心一致。
- §1.1 SVG 审计：off-palette 0、无金色、无描边页框、VOL.7 10 处（= core）、纸色 #fbfaf6 在位、页脚无「·」。

## 5. 8 卡目检（逐页看过；100 DPI 渲染图 `hidden_files/w50/scratch-ja-fanout-C/qc-zh-cn/p-1–p-8.png`）

- P1 头版：干净。刊头、头条、数字框、日历、目录、快讯、歌川广重图齐全，无溢出/遮挡；TO-FILL 为核心既存占位（填数前）。
- P2 生活：干净。词语卡、练习 11–28 齐全。
- P3 文化：干净。FNS 歌谣祭、东京塔夜景图、文化日历、练习 29–46 齐全。
- P4 体育：干净。GP 总决赛、NHK 杯结果框、练习 47–64 齐全；Q51 题干 `NHK杯で、千葉百音は何位ですか。` 目视确认。
- P5 青年：干净。M-1 半决赛、岚山红叶图、练习 65–82 齐全。
- P6 深读：干净。柱状图五根柱子方向正确，`シリーズポイント – 2戦の合計点` 目视确认；练习 83–100 齐全。
- P7 词语：干净。三栏 + 诊所 4 条 + 句式框 + 读者来信栏 + 金句 + 下期预告齐全，皆收进框内；练习 101–112 齐全。
- P8 测验与答案：干净。A–H 八组 + 全部答案 1–150 齐全，Q143 `2戦の合計点` 目视确认；范文 175 字 + 红叶图齐全。
- web PDF 与核心差 9 字节：差异位于字体子集压缩流内（object 10，/Length 2924→2925），属字体子集化非确定性；文字层逐字节相同（pdftotext print=web=48,375 B）。

## 6. 状态

新建完 ≠ 定稿。本版须由独立校对从头再做一轮全量校对（SOP §8）零问题才算定稿；TO-FILL 占位（P1 流行语大赏/P1 新语/P3 第 1 夜/P4 J1 第 18 节/P5 M-1 结果）为核心既存填数前占位，待填数。校对结论可继承核心 round4（全量零问题），但本版仍按渲染逐页目视一遍。
未 commit、未 push、未跑 lint --write、未发 Discord。
