# WEEKLY-KIT.md — W50 Japanese (ja) fan-out, Traditional Chinese reader edition (ja-zh-tw)

## 1. 来源与定稿状态

- 目标语：日语（ja），VOL.7，2026年12月7日（月）〜12月13日（日）。
- 来源核心：`production/2026-w50/core-ja/`（ja-zh-cn，核心已定稿，round4 全量校对零问题，填数前；FIX1 + FIX4 已入核心树）。
- 核心成品 SHA-256（FIX4 后重渲染，2026-12-05 10:51–10:52 UTC 实测）：
  - print `Lucerna-VOL7.pdf`: `66e310110322918f50468e4100cb18fd717ce181b84d557f685a46cae1337beb`（19,560,692 字节）
  - web `Lucerna-VOL7-web.pdf`: `97263bd57550935c575681d138c83bba08a853cc60e8c35c4b90ea2db03f3517`（2,548,653 字节）
  - text.md `2026-w50-ja-zh-cn.text.md`: `a65a7cccc9bac935ef37066f9504b5f0eed43948d8032cdd912ea945f4caccd1`（51,256 字节、4638 行）
- 本版：`production/2026-w50/2026-w50-ja-zh-tw/`。繁体中文为独立版本，绝不由简体转换；全部讲解层均为繁体原生书写。

## 2. 机制（C 组，学 W49 ja-zh-tw 先例，与 ja-ko 同批）

- 整棵复制 core-ja（排除 svg/、cards/、__pycache__、WEEKLY-KIT.md、ABSTRACT.txt、PDF、text.md；SVG 由构建重跑生成）。
- 目标语日文正文、标题、题干、答案、答案键全部冻结；只换讲解层（简体中文 → 繁体中文原生重写，绝不简繁转换）。
- 翻译来源：`scratch-ja-fanout-C/translations.json`（222 cat-source）。W49 ja-zh-tw 复用 112/219（位置对齐 `reuse_from_w49.py`，777 对、0 冲突）；107 缺口原生新写（`fresh.json`，繁体母语写法，日文词头在 notes/gloss 中原样保留，W49 先例，如 `FNS歌謡祭＝12月9日的歌唱慶典 b`、`宝くじ＝年末巨獎彩票 a`）。陈旧 notes 键 `シリーズポイント＝6场比赛的合计积分 a` 已按核心 FIX1 换成 `シリーズポイント＝2场比赛的合计积分 a`。
- 替换工具：`scratch-ja-fanout-C/apply_fanout_ja.py`（AST 位置精确替换，非全局 str.replace；冻结角色 level/key/body/lefts/rights/keys/title/byline/caption/box-item 永不碰）。zh-tw 替换结果：replaced=467、missing-role-literals=254（冻结日文原文，预期）、problems=0；位置感知复核（`scratch-ja-fanout-C/verify_c.py`）0 问题：无残留 TR 源串、冻结角色逐字节一致、角色序列 1:1（apply 自带的子串残留检查对恒等翻译会误报，verify_c.py 按位置逐字核对为准）。replaced 467（非 A 组 468）是因为核心 FIX1 后源串少 1 条，正确。
- svglib 变体：`variant_fix.py zh-tw`（5 行：`_jp_index`→`_tc_index`、`endswith("JP")`→`"TC"`、`_IDX` 调用、serif/sans `CJK JP`→`CJK TC`；`$NOTO` 字体名不变）。
- 家具（以 W49 ja-zh-tw 出版版为准，VOL.6→VOL.7；以下为成品 SVG 实测值）：页脚 `Lucerna　日語週報 VOL.7　正文日語　講解繁體中文`；页码行 `第 {n} 版 / 共 {total} 版`；gloss 前缀 `譯註｜`；P8 分隔符 `— 第 {n} 版 —`；PDF 名 `Lucerna-VOL7-JA-ZH-TW.pdf` / `Lucerna-VOL7-JA-ZH-TW-web.pdf`。
- ABSTRACT.txt：繁体中文原生一段，单行、无 ASCII 双引号。
- .text.md：`scratch-ja-fanout-C/export-textmd-fanout.py zh-tw`（与 core 同法：逐页 SVG `<text>` 逐行导出，P8 印刷 Answers 附录随 P8 SVG 自动带入）。

## 3. 门禁（收尾独立重跑，全部达标）

| 指标 | 结果 |
|---|---|
| run.py TOTAL 150（A2 48 / B1 75 / B2 27；页 10/18/18/18/18/18/12/38；范文 175 字） | TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE |
| 题型分布 | 完成句子 50、單選 51、詞彙配對 12、造句 8、判斷對錯 11、完形單選 13、翻譯 4、寫作 1 |
| freeze repro（clean dir 重跑 run.py，8 SVG sha256） | 8/8（`gates_post_ja.py zh-tw`，日志 `gates/gates-ja-zh-tw.json`） |
| freeze diff vs core（CJK added / removed） | added CJK 868（繁体字形 + 引用的日文词，皆可解释，见 §5）；CJK 总量 core 13076 → edition 13145（removed 799，全是简体中文讲解层）；Latin added 0 |
| p8.py extract 150/150 | 150/150（parse: lines） |
| p8.py compare vs core | CLEAN，keydiff [137, 138, 139, 140]（E 节翻译题，预期；与 W49 一致） |
| 单选键分布（51 三选 + 13 二选） | 64 个单字母键 A24/B23/C17 = 三选 A17/B17/C17 + 二选 A7/B6，未回退 |
| occlusion_audit.py（阳性对照先过；--core 比对） | 0 flags；core 0 flags；NEW vs core 0 |
| boxtitle_check.py | 35 titles、483 body lines，0 DEFECT、0 OBSERVE、0 marginal |
| spill_sweep.py | 0 SPILL，126 OBSERVE（36 盒） |
| web PDF 文字层（pdftotext 字节 print = web，> 0；web < 7MB） | print = web = 48,414 字节；web 2,642,461 字节 < 7MB（旧值 2,644,042 字节） |
| print/web 文字逐位比对（PyMuPDF 位置排序） | 8/8 页，posdiff=0，msdiff=0 |
| P8 答案区最小字号 | 9.98 pt（中位数 9.98 pt，844 spans；≥ 9.75 pt 门） |
| P8 level-chip 计数 vs core | A2 9 / B1 24 / B2 2，两边一致 |
| §1.1 SVG 审计 | off-palette 0、无金色、无描边页框、VOL.7 10 处（= core）、纸色 #fbfaf6 在位、页脚无「·」 |
| print PDF SHA-256 / 字节 | `96e7ad4fb328ca17b86a81d17f273f2df8f551479094296471738140cf2cb684` / 19,590,083（2026-12-05 20:15 UTC 渲染；旧值 `273138ed65cdb1a6cfa9b75e85cd47ef3743c65dd96daff9ed0b2beef8a8c531` / 19,591,122） |
| web PDF SHA-256 / 字节 | `d7127d9083a2d0015176e8fc3ffd128dbb952feacb91f94f2de5090cc9665072` / 2,642,461（2026-12-05 20:15 UTC；嵌 Noto Serif/Sans CJK TC；旧值 `1d7312b2ae72b1bacc1081a59eb8f87172c3a7e586456d4cdbc2248bc6c9fb9a` / 2,644,042） |
| text.md | `2026-w50-ja-zh-tw.text.md`，51,402 字节、4675 行，SHA-256 `fcaae2e299b0ead913d2623f34c3d14d520900c17aaf57b51f64685228f82d9a`，含 P8 Answers 附录（1–150 全；旧值 SHA-256 `ef7756483c38a8134d88b24153209b5e9032f98a2d9e1431041a8fcb69cf7c18`；字节/行数不变，D1 替换等长） |

## 4. 修复记录

- 首轮新建时无修复，首轮门禁即全绿（SVG 门禁在渲染前已跑：freeze diff / p8 / occlusion / boxtitle / spill 全过，见 §3；PDF 门禁在渲染后补）；后有 FIX1 修复一次（见下）。
- FIX1（2026-12-05，详见 FIX1-LOG.md）：round1 D1（`content8.py:85` 简体残留 → `シリーズポイント＝2場比賽的合計積分 a`）；重渲染后三产物 SHA 见 §3（2026-12-05 20:15 UTC 实测），门禁 `gates_post_ja.py zh-tw` 13/13 全绿（日志 `gates/gates-ja-zh-tw.json`），p8 卡面目检通过。**已定稿**（round2 全量校对，2026-12-05 20:31 UTC，结论「定稿，0 问题」，依据 `proofread-round2.md`；p8 keydiff=[137,138,139,140] 按 nl-de/nl-pt 先例裁决 CLEAN；Q51 新题干 `NHK杯で、`在位已记录、不阻塞；旧句「定稿须 round2 全量校对」已过期，留此作历史）。
- 核心 FIX1（`6戦`→`2戦`，见核心 FIX1-LOG.md）与 FIX4（Q51 题干加 `NHK杯で` 比赛限定，见核心 FIX4-LOG.md）均已在复制的核心树里，本版 `content56.py:155`、`content8.py:80` 为 `2戦の合計点`，`content8.py:85` 为 `シリーズポイント＝2場比賽的合計積分 a`（FIX1 已修；旧值 `シリーズポイント＝2场比赛的合计积分 a`），`content34.py:200` 为 `NHK杯で、千葉百音は何位ですか。`。

## 5. 校对记录

- 自校（2026-12-05，收尾）：最终渲染的 8 页逐页目视（print PDF 100 DPI 渲染图，`scratch-ja-fanout-C/qc-zh-tw/p-1–p-8.png`），无溢出、重叠、压页脚；P7 诊所 4 条、句式框、读者园地皆收进框内；P8 答案 1–150 与题面逐页分组一致（p8 compare CLEAN）；P6 柱状图五根柱子方向正确；P4 Q51 题干 `NHK杯で、千葉百音は何位ですか。`、P6 `シリーズポイント – 2戦の合計点`、P8 Q143 `2戦の合計点` 均已目视确认；全版无简体-only 字（freeze diff 新增 CJK 156 distinct 字核查，简体-only 为 0）。
- freeze diff 裁定：新增 CJK 868 字皆可解释——繁体字形（亞/來/個/傳/價/兩/別/動/務/區/參/員/問/單/國/園/圓/圖/報/場/壓/奪/學/實/寧/寫/將/對/屆/岡/島/帶/張/強/後/從/復/敗/題/個/級/別/練/習/終/節/紅/葉/賀/賞/詳/見/頭/條/選/給/正/中/文/開/連/後）+ 引用的日文词；新增 CJK 156 个 distinct 字中简体-only 字为 0（一/中/文/正为简繁同形）。
- 渲染锁：`render.lock.d` 协议取锁（noclobber，5 秒轮询；本版等锁 42 分钟，第 504 次尝试取到，取锁时可用内存 957 MB，渲染 + webpdf 后释放；webpdf 的 TMPDIR 设在 workspace scratch，未用 /tmp。取锁前锁主轮换频繁（it-ru-fix / es-sync-a-fix24 / core-ko-fix5 / ja-fanout-b / zh-cn-es-fix1），本版未动任何他人锁，只等其正常释放后取到。

## 6. 复现构建

```sh
cd production/2026-w50/2026-w50-ja-zh-tw
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/ (TOTAL 150)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # -> cards/*.png + Lucerna-VOL7-JA-ZH-TW.pdf（须取渲染锁）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL7-JA-ZH-TW-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-C/export-textmd-fanout.py zh-tw
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-C/gates_post_ja.py zh-tw
```

## 7. round2 校对小结（2026-12-05，定稿）

- 结论：**定稿，0 问题**（`proofread-round2.md`，2026-12-05 20:31 UTC；独立第 2 轮全量重做，未采信 fix1 日志结论，只用其作核对清单）。
- round1 D1 修复落地：`content8.py:85` `シリーズポイント＝2場比賽的合計積分 a`，源码 + SVG + print PDF + text.md 四层核实通过；ko 版两处改动（D2 Q139 完整句）确认未漏入本版（本版 Q139 原已是完整繁体句 `流行語提名在11月5日發表。`）；继承的核心 FIX1（`2戦の合計点`）在位，`6戦`/`6场` 全版 0 处。`scan_svg.py` 的 fixed-string NO 均为假阴性（词级拆分所致），不采信。
- 门禁 13/13 全绿（本轮独立重跑，日志 `scratch-ja-zh-tw-round2/gates-r2.log`）：run_log_clean（TOTAL 150）/ p8_extract 150/150 / p8_compare CLEAN / p8_keydist A24/B23/C17 / freeze_repro 8/8 / print_web_text 8/8 / pdftotext_identical 48,414 B / p8_fontsize 9.98 pt / p8_chips A2 9/B1 24/B2 2 / s11_svg / spill 0 / occlusion 0 / boxtitle 0 DEFECT；另 `.text.md` 自终版 SVG 重导出与已发文件逐字节相同。
- p8 keydiff=[137,138,139,140]（E 节翻译题模范译文）逐项裁决：仅简→繁字形转换，句意/日期与日文原句一致，裁决 CLEAN，签字通过；其余 146 键逐字一致。
- Q51 新题干 `NHK杯で、千葉百音は何位ですか。`四层在位（源码 `content34.py:200` / SVG / PDF / text.md），答案键仍为 A（2 位）；已记录，不阻塞定稿。
- TO-FILL 6 处（P1×2、P2×1、P3×1、P4×1、P5×1）只记录、不阻塞；填数后须再走一轮全量校对，方为最终定稿。
