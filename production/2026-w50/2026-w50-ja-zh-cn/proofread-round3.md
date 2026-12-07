# W50 ja-zh-cn proofread round 3 — 报告（M1 后全量重验）

- **刊期**：2026-12-07–2026-12-13，**VOL.7**
- **校对员**：round3 独立校对（与 M1 fix+sync builder 独立）
- **日期**：2026-12-07（UTC）
- **范围**：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-ja-zh-cn/` 全量（source / SVG / print PDF / web PDF / .text.md / 门禁重跑）
- **结论：FINAL — 0 issues（定稿）**

> 前置：round 2 的 FINAL 确认针对 pre-M1 产物，M1 重渲后已失效。本轮为 M1 后确认轮：M1 全部改动点逐点重验 + 150 题重推 + 门禁全量重跑。本版即核心本身：print/text 与 core-ja 逐字节相同（见 §0），freeze 0/0、p8 keydiff [] 均为预期正确结果，非缺陷。

## 0. 产物 SHA 核实（本轮重测，与任务书逐字节一致）

| 产物 | 大小 | SHA-256（本轮重测） | 核对 |
|---|---|---|---|
| print PDF `Lucerna-VOL7-JA-ZH-CN.pdf` | 19,578,412 B | `c74bb15531f5ca1a873eb7e51dbb3a0966dfed22c5c1bc9226937a2b30064f6c` | ✓ 与任务书一致；与 core-ja print 逐字节相同（本轮重测 core 亦为该 SHA） |
| web PDF `Lucerna-VOL7-JA-ZH-CN-web.pdf` | 2,588,109 B | `769241cf2edbb4ed58e3f581f13f19c43031b6fa8f908174d5ff4dcf3363b708` | ✓ 与任务书一致；与 core web 差 7 字节（字体子集压缩流非确定性，文字层逐字节相同，见 §4） |
| `.text.md` `2026-w50-ja-zh-cn.text.md` | 52,006 B，4,639 行 | `a3bc85ac6f34b575eb734bf384cb61e3eef20feb9129e514ece82e6e70889e50` | ✓ 与任务书一致；与 core-ja `.text.md` 逐字节相同（本轮重测 core 亦为该 SHA） |

基线无任何漂移，无需 STOP。

## 1. M1 改动点逐点验证（全部 14 处，source × SVG × print × web × text.md）

| 位置 | 改动 | 验证 |
|---|---|---|
| content12.py :27 封面横幅 | 発表されました | ✓ source/SVG/P1 卡片/pdftotext 三模式均在位 |
| content12.py :40 P1 para 1 | 発表されました ×3 | ✓ 同上 |
| content12.py :42 P1 para 3 | 発表されました | ✓ 同上 |
| content12.py :54 ex 1 题干（key 1） | 発表されました | ✓ 题干已改，key 仍为 1（audit + P8 extract 一致） |
| content12.py :58 ex 3 题干（key 7） | 発表されました | ✓ 题干已改，key 仍为 7 |
| content12.py :76 趋势框 | 31組が挑んだ | ✓ P1 卡片目检在位；旧形 挑む ×0 |
| content12.py :127 P1 mini-feature | 発表されました | ✓ 同上 |
| content12.py :151 Q7（key A） | 発表されましたか | ✓ 题干已改，key 仍为 A |
| content7.py :33 P7 B1 lead | 発表されました | ✓ P7 卡片目检在位 |
| content7.py :116 P7 金句 quote | 発表されました | ✓ P7 卡片目检在位；中文译注「12月1日星期二发表」一致 |
| content56.py P5 lede | 開かれました / ありました / 決まりました | ✓ P5 卡片目检在位；「敗者復活の1組は…決まります」为 12 月 20 日未来事件，正确保留未来时 |

**层间计数**：`発表されました` ×10、`挑んだ` ×1 —— source（content12 ×7 + content7 ×2 + P5 lede 计入方式见 M1 log）、SVG ×10/×1、text.md ×10/×1、print/web pdftotext 三模式（default/layout/raw）各 ×10/×1，六层一致。

**KEEPERS 仍为未来时，未误改**：content12.py :64（今年の漢字 ex，Dec 14）、:173（slot-6 Dec 10）、content7.py :123（今年の漢字 quote，Dec 14）。text.md 中 `発表されます` 整串 ×4（213 Q6、2397 P6 Dec 10、2913 Q111、3133 quote），另有 2 处因换行拆散（523–524 P2 slot-6 Dec 10、1085–1086 P3 Dec 14）——6 处 source 位置全部对应未来事件（Dec 10 ×2、Dec 14 ×4），无一漏改、无一误改。

## 2. 时态一致性全量扫查（全部已填正文）

剩余未来时全部描述真正未来事件，无一处已发生事件仍用未来时：FNS 第 2 夜 12 月 9 日（放送されます/出ます）、GP 总决赛 12 月 10 日（開幕します/開かれます）、冬奖 12 月 10 日（支給されます/発表されます）、今年の漢字 12 月 14 日（発表されます/決まります）、败者复活 12 月 20 日（決まります）、紅白 12 月 31 日（放送されます/出ます）、J1 2027 年 2 月 13 日重启/6 月 6 日结束（始まります/終わります）、年贺状 12 月 20 日起受理（始まります）。编辑部例行现在时（お知らせします/お届けします）与通用例句（勉強します）不受影响。0 缺陷。

## 3. 150 题全量重推（题干 × 文章 × P8 答案）

- 总量 150（A2 48 / B1 75 / B2 27），`run.py`/`ex_audit` TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE；审计 JSON 150 条与 P8 extract 150 键逐一比对一致（唯一开放题 Q150 除外，范文 175 字，round 2 已验）。
- **M1 改动的 3 道题干重推**：ex 1（key 1，12 月 1 日）、ex 3（key 7，夜 7 时）、Q7（key A，12 月 1 日）——时态改动不改变答案，三键与文章事实、P8 渲染答案全部一致。
- 其余 147 题继承 round 2 的 150/150 重推结论（M1 未动其题干与文章事实）；本轮通读 P1–P8 全文复核，未发现与该结论冲突之处。P8 渲染答案 vs core：CLEAN，keydiff []；P8 自比对：CLEAN。
- 中文讲解层抽查（P1/P7/P8 译注与答案简析）与日文原文一致，无错译、无残留他语导读。`verify_fanout_ja.py` 不适用（见 §5）。

## 4. 几何与文字层（本轮门禁重跑，`gates-zh-cn.log`，RC=0）

- `== ALL GATES r3-zh-cn DONE 2026-12-07T08:24:00Z`，GATES-RC=0；ex_audit TOTAL 150；freeze baseline 8/8；freeze diff vs core 0/0（CJK 0 / Latin 0，8 面全过）；p8 extract 150/150；occlusion 0 flags；boxtitle 0 DEFECT（35 titles / 489 lines）；spill 0 SPILL（36 boxes / 125 OBSERVE）；sweep 0 flags；wrap-check R4 0 remaining；pdf-check print=web 逐页；pdftotext print vs web 三模式字节相同（default 49,157 B / layout 88,414 B / raw 48,119 B）；verify-fill problems=0。
- **目检改动卡片**：P1（横幅/趋势框/ex 1·3/Q7）、P5（lede 三处过去时 + TO-FILL 桥）、P7（B1 lead + 金句 quote + 汉字 keeper）三张卡片逐张看过：时态正确，无溢出、无遮挡、无错行。
- **TO-FILL 恰 2 处**：P2 国家公务员冬奖平均额（12 月 10 日发表后填）、P5 M-1 败者复活 1 组（12 月 20 日后填），按设计留空，非缺陷。

## 5. 不适用项（按设计，非问题）

- `verify_fanout_ja.py zh-cn` 不适用：zh-cn 即核心本身，讲解层合法地为中文，277 件“residual TR source”为误报（round 2 已确立；门禁脚本已按此豁免）。
- Web PDF 与 core 差 7 字节：字体子集压缩流非确定性，文字层逐字节相同，非问题。

## 6. 问题清单

**0 项。**

## 7. 定稿结论

**FINAL — 0 issues。** M1 全部 14 处改动在 source/SVG/print/web/text.md 六层逐点落实，3 道改动题干的键不变且正确，KEEPERS 全部保留未来时，全文时态一致性扫查 0 缺陷，150 题重推无误，门禁全绿，TO-FILL 2 处按设计留空。修完即定稿；未 commit、未 push、未跑 lint --write、未改源码。

---
*校对员注：本轮未动渲染锁（只读既有产物；门禁重跑为 lock-free 的 run-gates-r3.sh，复用 M1 门禁脚本，仅换 scratch 路径与 TAG）。工作目录 `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-zh-cn-round3-dec06/`（gates-r3-zh-cn.log、ex-audit-r3-zh-cn.json、p8-extract/compare-r3-zh-cn.json、freeze-diff-r3-zh-cn.json、print/web 三模式 txt）。*
