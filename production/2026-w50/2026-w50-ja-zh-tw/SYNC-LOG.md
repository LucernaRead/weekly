# SYNC-LOG — W50 ja-zh-tw：新建（C 组 fan-out，2026-12-05）

**任务**：从 core-ja 新建 ja-zh-tw 版（目标语日语，读者母语繁体中文；独立版本，绝不由简体转换）。执行：2026-12-05 06:42–13:20 UTC，执行员 ja-fanout-C。脚本：`hidden_files/w50/scratch-ja-fanout-C/`（`reuse_from_w49.py` / `build_translations.py` / `apply_fanout_ja.py` / `verify_c.py` / `variant_fix.py` / `wait-and-render-c.sh` / `export-textmd-fanout.py` / `gates_post_ja.py`）。

## 1. 改法（讲解层简体中文 → 繁体中文原生重写；日文正文冻结）

- 整棵复制 core-ja（排除 svg/、cards/、__pycache__、WEEKLY-KIT.md、ABSTRACT.txt、PDF、text.md）。
- 翻译：`translations.json`（222 cat-source）。W49 ja-zh-tw 复用 112/219（位置对齐，777 对、0 冲突）；107 缺口繁体原生新写（日文词头在 notes/gloss 中原样保留，W49 先例）。陈旧 notes 键 `シリーズポイント＝6场比赛的合计积分 a` 按核心 FIX1 换成 live 键 `シリーズポイント＝2场比赛的合计积分 a`。
- 替换：`apply_fanout_ja.py zh-tw`（AST 位置精确替换）replaced=467、missing-role-literals=254（冻结日文原文，预期）、problems=0；`verify_c.py`（位置感知复核，apply 自带的子串检查对恒等翻译会误报）0 问题。
- svglib 变体：`variant_fix.py zh-tw`（5 行，`CJK JP`→`CJK TC`）。
- 家具（W49 ja-zh-tw 出版版，VOL.6→VOL.7）：页脚 `Lucerna　日語週報 VOL.7　正文日語　講解繁體中文`；页码 `第 {n} 版 / 共 {total} 版`；gloss 前缀 `譯註｜`。
- 核心 FIX1（`6戦`→`2戦`）与 FIX4（Q51 题干加 `NHK杯で`）均已在复制的核心树里。

## 2. 渲染

- `run.py` rc=0：TOTAL 150（A2 48 / B1 75 / B2 27；页 10/18/18/18/18/18/12/38；范文 175 字）；FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE 0 条。
- 渲染锁：`render.lock.d` noclobber 取锁（5 秒轮询，等 42 分钟，第 504 次取到；取锁时可用内存 957 MB）；`render.py` rc=0（8 卡 + print PDF，2026-12-05 13:15 UTC）；`webpdf.py` rc=0；13:16:22 释放（只删 owner.txt，目录保留）。
- `.text.md` 用 fan-out 通行导出器重导（SVG `<text>` 文档顺序）。

## 3. 三产物 SHA（2026-12-05 13:15–13:20 UTC 实测）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print PDF `Lucerna-VOL7-JA-ZH-TW.pdf` | 19,591,122 B | `273138ed65cdb1a6cfa9b75e85cd47ef3743c65dd96daff9ed0b2beef8a8c531` |
| web PDF `Lucerna-VOL7-JA-ZH-TW-web.pdf` | 2,644,042 B | `1d7312b2ae72b1bacc1081a59eb8f87172c3a7e586456d4cdbc2248bc6c9fb9a` |
| `.text.md` `2026-w50-ja-zh-tw.text.md` | 51,402 B，4,675 行 | `ef7756483c38a8134d88b24153209b5e9032f98a2d9e1431041a8fcb69cf7c18` |

## 4. 门禁结果（`gates_post_ja.py zh-tw`，`gates/gates-ja-zh-tw.json`，ALL PASS）

- run-log clean：HEAD/FLOW/BOXTITLE 0 条，TOTAL 150。
- freeze repro：8/8 SVG 字节一致。
- freeze diff vs core：added CJK 868（繁体字形 + 引用的日文词）；removed 799（全是简体中文讲解层）；Latin added 0；新增 CJK 156 个 distinct 字中简体-only 字为 0（一/中/文/正为简繁同形）。
- p8 extract / compare：150/150；CLEAN，keydiff [137, 138, 139, 140]（E 节翻译题，预期）。
- 单选键分布：64 键 A24/B23/C17，未回退。
- occlusion：0 flags，NEW vs core 0。boxtitle：35 titles、483 body lines，0 DEFECT。spill：0 SPILL（36 盒、126 OBSERVE）。
- print/web 文字层一致：8/8 页 posdiff=0 msdiff=0；pdftotext 各 48,414 字节，SHA-256 相同。
- P8 答案区字号：最小 9.98 pt（中位数 9.98 pt，844 spans）。
- P8 level-chip：A2 9 / B1 24 / B2 2，与核心一致。
- §1.1 SVG 审计：off-palette 0、无金色、无描边页框、VOL.7 10 处（= core）、纸色 #fbfaf6 在位、页脚无「·」。

## 5. 8 卡目检（逐页看过；100 DPI 渲染图 `hidden_files/w50/scratch-ja-fanout-C/qc-zh-tw/p-1–p-8.png`）

- P1 头版：干净。刊头、头条、数字框、日历、目录、快讯、歌川广重图齐全，无溢出/遮挡；全版繁体（頭條/詳見第 7 版/譯註/數字看本週/即學即練/閃電問答/本期目錄/本週單詞/快訊）；TO-FILL 为核心既存占位（填数前）。
- P2 生活：干净。词语卡、练习 11–28 齐全。
- P3 文化：干净。FNS 歌谣祭、东京塔夜景图、文化日历、练习 29–46 齐全。
- P4 体育：干净。GP 总决赛、NHK 杯结果框、练习 47–64 齐全；Q51 题干 `NHK杯で、千葉百音は何位ですか。` 目视确认。
- P5 青年：干净。M-1 半决赛、岚山红叶图、练习 65–82 齐全。
- P6 深读：干净。柱状图五根柱子方向正确，`シリーズポイント – 2戦の合計点` 目视确认；练习 83–100 齐全。
- P7 词语：干净。三栏 + 诊所 4 条 + 句式框 + 读者园地 + 金句 + 下期预告齐全，皆收进框内；练习 101–112 齐全。
- P8 测验与答案：干净。A–H 八组 + 全部答案 1–150 齐全，Q143 `2戦の合計点` 目视确认；范文 175 字 + 红叶图齐全。

## 6. 状态

新建完 ≠ 定稿。本版须由独立校对从头再做一轮全量校对（SOP §8）零问题才算定稿；TO-FILL 占位（P1 流行语大赏/P1 新语/P3 第 1 夜/P4 J1 第 18 节/P5 M-1 结果）为核心既存填数前占位，待填数。
未 commit、未 push、未跑 lint --write、未发 Discord。
