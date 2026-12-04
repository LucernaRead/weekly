# WEEKLY-KIT.md — W50 Japanese (ja) fan-out, English reader edition (ja-en)

## 1. 来源与定稿状态

- 目标语：日语（ja），VOL.7，2026年12月7日（月）〜12月13日（日）。
- 来源核心：`production/2026-w50/core-ja/`（ja-zh-cn，核心已定稿，round4 全量校对零问题，填数前）。
- 核心成品 SHA-256（动工前已验）：
  - print `Lucerna-VOL7.pdf`: `b14f191b813fcf86574525015ab4d1a66045f007175be72f909e11f81e4001bb`（19,560,702 字节）
  - web `Lucerna-VOL7-web.pdf`: `9dd572c7b9aa7e9503667d864c22c4890707442fc4ec06b182b023ec106ac60b`（2,548,666 字节）
  - text.md `2026-w50-ja-zh-cn.text.md`: `51e559ecbdc33e97f1984d90c02ecc17bed59a3e50b9dd5e7907044aeda0956f`（51,245 字节、4638 行）
- 本版：`production/2026-w50/2026-w50-ja-en/`。

## 2. 机制（学 W49 ja-en 先例）

- 整棵复制 core-ja（排除 svg/、cards/、__pycache__、WEEKLY-KIT.md、ABSTRACT.txt、PDF、text.md；SVG 由构建重跑生成）。
- 目标语日文正文、标题、题干、答案、答案键全部冻结；只换讲解层（简体中文 → 英语原生重写）。
- 替换工具：`scratch-ja-fanout-A/apply_fanout_ja.py`（AST 位置精确替换，非全局 str.replace；冻结角色 level/key/body/lefts/rights/keys/title/byline/caption/box-item 永不碰）。内容文件共 1089 个可译角色字面量、351 个冻结角色字面量；verify-only 复核（`verify_fanout_ja.py en`）0 问题：无残留 TR 源串、冻结角色逐字节一致、角色序列 1:1。
- 家具（以 W49 ja-en 出版版为准，VOL.6→VOL.7）：页脚 `Lucerna　JAPANESE WEEKLY VOL.7　Japanese text　English explanations`；页码行 `Page {n} of 8`；gloss 前缀 `Note — `；P8 分隔符 `— Page {N} —`；PDF 名 `Lucerna-VOL7-JA-EN.pdf` / `Lucerna-VOL7-JA-EN-web.pdf`。
- ABSTRACT.txt：英语原生一段，单行、无 ASCII 双引号。
- .text.md：`scratch-ja-fanout-A/export-textmd-fanout.py en`（与 core 同法：逐页 SVG `<text>` 逐行导出，P8 印刷 Answers 附录随 P8 SVG 自动带入）。

## 3. 门禁（全部重跑，全部达标）

| 指标 | 结果 |
|---|---|
| run.py TOTAL 150（A2 48 / B1 75 / B2 27；页 10/18/18/18/18/18/12/38；范文 175 字） | TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE |
| freeze repro（clean dir 重跑 run.py，8 SVG sha256） | 8/8 |
| freeze diff vs core（CJK added / removed） | added CJK 14 字（U+3000 ×11、語 ×1、ま ×1、す ×1，皆可解释，见 §5）；CJK 总量 core 13073 → edition 10597（removed 全是中文讲解层）；Latin added 417（讲解层英文 + 家具；fix1 后重测：对定稿后核心 417，对定稿前核心快照 418——round1 对定稿核心测得 418，差的 1 串正是 F1 碎片，现已消除） |
| p8.py extract 150/150 | 150/150（parse: lines） |
| p8.py compare vs core | CLEAN，keydiff [137, 138, 139, 140]（E 节翻译题，预期；与 W49 一致） |
| 单选键分布（51 三选 + 13 二选） | 64 个单字母键 A24/B23/C17 = 三选 A17/B17/C17 + 二选 A7/B6，未回退 |
| occlusion_audit.py（阳性对照先过；--core 比对） | 0 flags；core 0 flags；NEW vs core 0 |
| boxtitle_check.py | 0 DEFECT |
| spill_sweep.py | 0 SPILL，128 OBSERVE（修后重跑；修前 1 SPILL，见 §4） |
| web PDF 文字层（pdftotext 字节 print = web，> 0；web < 7MB） | print = web = 50073 字节；web 2,317,581 字节 < 7MB（fix1 后重测；三模式 default/-layout/-raw 均逐字节一致：50073 / 100532 / 49103） |
| print/web 文字逐位比对（PyMuPDF 位置排序） | 8/8 页，posdiff=0，msdiff=0 |
| P8 答案区最小字号 | 9.98 pt（≈ 核心实测 9.975 pt；≥ 9.75 pt 门） |
| P8 level-chip 计数 vs core | A2 9 / B1 24 / B2 2，两边一致 |
| §1.1 SVG 审计 | off-palette 0、无金色、无描边页框、VOL.7 10 处（= core）、纸色 #fbfaf6 在位、页脚无「·」 |
| print PDF SHA-256 / 字节 | `5d37e41777d69e343eca530f14a0eed66430b3171e9a56e91e2f3b32c2a03fb9` / 19,410,701（fix1 后；旧版 `980b13e4…bbd270` / 19,410,704 已作废） |
| web PDF SHA-256 / 字节 | `b4cec728c299bf885195e4b2651713d7f2bd3678f5c4c88c75918d9ff8ecde5a` / 2,317,581（fix1 后；旧版 `40383bc7…c80cf8c11` / 2,317,589 已作废） |
| text.md | `2026-w50-ja-en.text.md`，52,341 字节、3990 行，SHA-256 `4d23a5b8c0553e1ab98144e9351401e4d81574446832caa86a9ee5fb54dd7c86`（fix1 后；旧版 `cc21f41d…e2175a5` 已作废），含 P8 Answers 附录（1–150 全） |

## 4. 修复记录

- P2 词汇盒溢出（门禁首轮 spill_sweep 发现，唯一 1 SPILL）：宝くじ gloss `A lottery where matching numbers wins money`（414.4px）在 19pt 下折成两行，第二行 `money` 基线 y=1776.8，超出盒底 1768（+8.76px），目视确认会跨出浅底盒。修法：缩短 gloss 为 `A lottery: match the numbers, win money`（363.4px，单行，`svglib.wrap` 实测 1 行；语义不变）。同条 de/fr 译文亦超长（de 415.5px、fr 452.0px），已同步改短写进 `translations.json` + `translations_ja.py`（de `Ein Los: passende Zahlen bringen Geld` 342.2px；fr `Un billet: les bons numéros font gagner` 344.1px；es `Un boleto que paga si aciertas los números` 371.4px 本就单行，不动），供 de/fr/es 各版 apply 时直接用。修后重跑 run.py + freeze diff + p8 compare + spill_sweep：spill 0，freeze diff 仅该一处 Latin 串变化（417 vs 修前 418），其余全同。

## 5. 校对记录

- 自校（2026-12-01）：8 页渲染图逐页目视（最终渲染），无溢出、重叠、压页脚；P2 四个词汇盒逐盒核对，宝くじ gloss 单行入盒；P8 答案 1–150 与题面逐页分组一致（p8 compare CLEAN）。
- freeze diff 裁定：新增 CJK 14 字皆可解释——U+3000 ×11 为页脚/刊头全角分隔符与日文栏目名残留；語 ×1（P1 `流行語`，英文注中引用的日文词）；ま/す ×1（P7 `Pattern: please post it by … .` 句式示例中的 `ます` 形引用）。无新增中文讲解残留（verify-only 0 问题）。
- 渲染锁：`render.lock.d` 协议取锁（noclobber，5 秒轮询），渲染 + webpdf 后释放；webpdf 的 TMPDIR 设在 workspace scratch，未用 /tmp。
- **fix1（2026-12-02，F1「6戦の合計点」→「2戦の合計点」，详见 FIX1-LOG.md）**：三处源码改动（`content56.py:155` P6 定义框、`content8.py:80` P8 F 组选项 a、`content8.py:85` 答案 143 注）由上一任 fix1 员 07:42 落地，本轮接续核验无缺失后取锁全量重渲染（取锁 10:13:04Z、释放 10:14:37Z）并重跑全部机械门禁，全绿：freeze baseline 8/8、freeze diff 对定稿后核心 Latin 417（F1 碎片消除）、p8 compare CLEAN（keydiff [137–140] 预期）、occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL、verify_fanout problems=0、pdftotext 三模式 print=web 逐字节一致、P8 最小字号 9.975 pt。三产物新 SHA 见 §3。修完 ≠ 定稿，须另起一整轮全量校对。

## 6. 复现构建

```sh
cd production/2026-w50/2026-w50-ja-en
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/ (TOTAL 150)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # -> cards/*.png + Lucerna-VOL7-JA-EN.pdf（须取渲染锁）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL7-JA-EN-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-A/export-textmd-fanout.py en
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-A/gates_post_ja.py en
```
