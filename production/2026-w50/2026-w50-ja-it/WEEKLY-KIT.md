# WEEKLY-KIT.md — W50 Japanese (ja) fan-out, Italian reader edition (ja-it)

## 1. 来源与定稿状态

- 目标语：日语（ja），VOL.7，2026年12月7日（月）〜12月13日（日）。
- 来源核心：`production/2026-w50/core-ja/`（ja-zh-cn，核心已定稿，round4 全量校对零问题，填数前）。
- 核心成品 SHA-256（动工前已验）：
  - print `Lucerna-VOL7.pdf`: `b14f191b813fcf86574525015ab4d1a66045f007175be72f909e11f81e4001bb`（19,560,702 字节）
  - web `Lucerna-VOL7-web.pdf`: `9dd572c7b9aa7e9503667d864c22c4890707442fc4ec06b182b023ec106ac60b`（2,548,666 字节）
  - text.md `2026-w50-ja-zh-cn.text.md`: `51e559ecbdc33e97f1984d90c02ecc17bed59a3e50b9dd5e7907044aeda0956f`（51,245 字节、4638 行）
- 本版：`production/2026-w50/2026-w50-ja-it/`。

## 2. 机制（学 W49 ja-en 先例，B 组）

- 整棵复制 core-ja（排除 svg/、cards/、__pycache__、WEEKLY-KIT.md、ABSTRACT.txt、PDF、text.md；SVG 由构建重跑生成）。
- 目标语日文正文、标题、题干、答案、答案键全部冻结；只换讲解层（简体中文 → 意大利语原生重写）。
- 替换工具：`scratch-ja-fanout-B/apply_fanout_ja.py`（AST 位置精确替换，非全局 str.replace；冻结角色 level/key/body/lefts/rights/keys/title/byline/caption/box-item 永不碰）。apply：replaced=468，missing-role-literals=253（冻结日文正文/家具等不在译表内，预期），problems=0；verify-only 复核（`verify_fanout_ja.py it`）0 问题：无残留中文讲解串、冻结角色逐字节一致、角色序列 1:1。
- 家具（以 W49 ja-en 出版版为准，VOL.6→VOL.7）：页脚 `Lucerna　SETTIMANALE GIAPPONESE VOL.7　TESTI IN GIAPPONESE　SPIEGAZIONI IN ITALIANO`；页码行 `Pagina {n} di 8`；gloss 前缀 `Nota — `；P8 分隔符 `— Pagina {N} —`；PDF 名 `Lucerna-VOL7-JA-IT.pdf` / `Lucerna-VOL7-JA-IT-web.pdf`。
- ABSTRACT.txt：意大利语原生一段，单行、无 ASCII 双引号。
- .text.md：`scratch-ja-fanout-B/export-textmd-fanout.py it`（与 core 同法：逐页 SVG `<text>` 逐行导出，P8 印刷 Answers 附录随 P8 SVG 自动带入）。

## 3. 门禁（全部重跑，全部达标）

| 指标 | 结果 |
|---|---|
| run.py TOTAL 150（A2 48 / B1 75 / B2 27；页 10/18/18/18/18/18/12/38；范文 175 字） | TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE |
| freeze repro（clean dir 重跑 run.py，8 SVG sha256） | 8/8 |
| freeze diff vs core（CJK added / removed） | added CJK 13 字（U+3000 ×10、語 ×1、ま ×1、す ×1，皆可解释，见 §5）；CJK 总量 core 13073 → edition 10594（removed 全是中文讲解层）；Latin added 425（讲解层意大利文 + 家具） |
| p8.py extract 150/150 | 150/150（parse: lines） |
| p8.py compare vs core | CLEAN，keydiff [137, 138, 139, 140]（E 节翻译题，预期；与 W49 一致） |
| 单选键分布（51 三选 + 13 二选） | 64 个单字母键 A24/B23/C17 = 三选 A17/B17/C17 + 二选 A7/B6，未回退 |
| occlusion_audit.py（阳性对照先过；--core 比对） | 0 flags；core 0 flags；NEW vs core 0 |
| boxtitle_check.py | 0 DEFECT |
| spill_sweep.py | 0 SPILL，128 OBSERVE |
| web PDF 文字层（pdftotext 字节 print = web，> 0；web < 7MB） | print = web = 51,092 字节；web 2,319,891 字节 < 7MB（fix2 重渲后，见 §4） |
| print/web 文字逐位比对（PyMuPDF 位置排序） | 8/8 页，posdiff=0，msdiff=0 |
| P8 答案区最小字号 | 9.98 pt（≈ 核心实测 9.975 pt；≥ 9.75 pt 门） |
| P8 level-chip 计数 vs core | A2 9 / B1 24 / B2 2，两边一致 |
| §1.1 SVG 审计 | off-palette 0、无金色、无描边页框、VOL.7 10 处（= core）、纸色 #fbfaf6 在位、页脚无「·」 |
| print PDF SHA-256 / 字节 | `0dbb21833d43c8c1bee193c7fd64d867b91d144759fd97c33418c86c75ab1203` / 19,413,602（fix2 重渲后；fix1 `837e6a629cd3f48e6de865d6c00baa8212f0f761e46ccc4177f422ee65575f89` / 19,413,572） |
| web PDF SHA-256 / 字节 | `85f77cb70dd00ed376df9874ac56d71d7f95eea6ed09babfb066b724a0f86b90` / 2,319,891（fix2 重渲后；fix1 `467ba64dd56784270597da5662fef6edd87d59c50d60b2d8183e1bd617b5b2a3` / 2,319,859） |
| text.md | `2026-w50-ja-it.text.md`，53,368 字节、4002 行（exporter 计数；`wc -l` 4001，见 FIX2-LOG §4），SHA-256 `e978b0637c7b9c0b32759f5223c348d7bfa1ff0c2c38fb019e89e883a261fa40`（fix2 重渲后；fix1 53,311 字节、3997 行、`07f1240e0bcbba7517af60253becc4380452b75432d80cda0c0a177728eb3b00`），含 P8 Answers 附录（1–150 全） |
| ABSTRACT.txt | 403 字节，SHA-256 `260deef8c51e40552b32d71ff11f14ede524050d49e02080fc978c5a8ef48cac` |

## 4. 修复记录

- P7 读者来信超长（首轮 P7 col3 末 1826.58，teaser 末 2586.58，仅超页脚线 9.4px）：`fix_it_p7.py`——来信 4 行→3 行（`Una lettera d’esempio. Non sono arrivate lettere né componimenti; entrambi nel VOL.8.` → `Una lettera d’esempio. Non sono arrivate lettere né temi; tutto nel VOL.8.`）。同改写进 `translations.json` + `translations_ja.py` + `it_values.json`（it 值）。
- P8 搭配题指令与「例：」重叠（occlusion 首轮 1 TEXTX：`Abbina le parole ai significati` 261.3px 自 x=1185 起越过 col 3，与 col 4 的 `例：` 墨迹重叠 6.8×13.5px）：`fix_it_p8.py` 缩短为 `Abbina parola e significato`（240px，末端 x=1425，空 14.5px）。复跑 occlusion 0 flags。
- P1 数字盒标题超框（boxtitle 首轮 1 DEFECT：`数字で見る今週　La settimana in cifre` 右超 +10.5px）：同 `fix_it_p8.py` 缩短为 `数字で見る今週　Settimana in cifre`。复跑 0 DEFECT。
- 本版 run.py 自首轮即 0 FLOW OVERFLOW；每次修复后均重跑 run.py + freeze diff + p8 compare + occlusion + boxtitle，全绿后重渲染。
- **fix1（2026-12-02，round1 F1 + M3；F2 未改，详见 `FIX1-LOG.md`）**：F1——`content56.py:155`、`content8.py:80` 的 `6戦の合計点` → `2戦の合計点`，`content8.py:85` 答案注释 `6 gare` → `2 gare`（Q143 key 不变）；M3——`content12.py:183` 日比谷句删 `（3面）`；F2 六处一字未改（ISU 官方时间表核实：现场展演确为 12月12日夜，13日仅场外会议与录播）。续作员 21:32–21:34 全量重渲染（run.py → render.py → webpdf.py → .text.md），门禁全量重跑 ALL PASS（freeze 8/8、p8 compare CLEAN、occlusion 0、boxtitle 0、spill 0、print/web 文字一致、P8 最小字号 9.98pt），8 卡逐页目检通过；三产物 SHA/大小见 §3（fix1 后值）。未定稿，待 round2 校对。
- **fix2（2026-12-02，round2 P-1 + P-2，详见 `FIX2-LOG.md`）**：P-1 定夺 220.84（ISU 官网 2026-12-02 22:08 新鲜抓取 "totaled 220.84 points"；219.02 系自由滑现场播报后被 ISU 更正的旧数，SP 75.31 + 更正后自由滑 145.53 = 220.84），P4 两处 220.84 不动，Q50 选项 B「219.02点」保留为合法干扰项、key C=305.31 不动；P-2 修 `content34.py:21` 紅白段末补「12月31日（木よう日）に放送されます。」（2026-12-31 确为木曜日）。22:10–22:27 全量重渲染，收尾员 2026-12-04 核验：三产物 SHA 与任务书给定值一致（§3 fix2 值）、P-2 新句源码/SVG/print/web/.text.md 五层在位、.text.md 3997→4002 行（+5 行，仅新句）、门禁全量重跑 13/13 ALL PASS、8 卡逐页目检通过。修完 ≠ 定稿，未定稿，待 round3 复核。

## 5. 校对记录

- 自校（2026-12-01）：8 页渲染图逐页目视（最终渲染），无溢出、重叠、压页脚；P8 答案 1–150 与题面逐页分组一致（p8 compare CLEAN）。
- freeze diff 裁定：新增 CJK 13 字皆可解释——U+3000 ×10 为页脚/刊头全角分隔符与日文栏目名残留；語 ×1（P1 `流行語`，意大利文注中引用的日文词）；ま/す ×1（P7 `Pattern: please post it by … .` 句式示例中的 `ます` 形引用）。无新增中文讲解残留（verify-only 0 问题）。
- 渲染锁：`render.lock.d` 协议取锁（noclobber，5 秒轮询），渲染 + webpdf 后释放；webpdf 的 TMPDIR 设在 workspace scratch，未用 /tmp。

## 6. 复现构建

```sh
cd production/2026-w50/2026-w50-ja-it
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/ (TOTAL 150)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # -> cards/*.png + Lucerna-VOL7-JA-IT.pdf（须取渲染锁）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL7-JA-IT-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-B/export-textmd-fanout.py it
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-B/gates_post_ja.py it
```
