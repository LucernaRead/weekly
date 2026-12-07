# W50 ja-it round6 独立校对报告（post-M1 确认）

- 版：2026-w50-ja-it（日本語目標 × イタリア語母語，VOL.7，刊期 2026-12-07–2026-12-13）
- 校对员：round6 独立校对（SOP §8，全量怀疑视角，在渲染成品上核；与 M1 fix+sync builder 独立）
- 日期：2026-12-07 UTC
- 对象：M1-fix 重渲染产物（2026-12-07 ~08:00 UTC；round5 的 FINAL 确认已被 M1 重渲染作废，本轮为 post-fix 全量再确认）
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-it-round6-dec06/`（门禁日志 `gates-round6.log`、ex-audit、freeze-diff、p8 JSON、occlusion、SVG 抽取 `svg-texts.txt` / `svg-flat.txt`、`textmd-flat.txt`）

## §1 结论：定稿（零问题）

- **问题 0 项**。M1 全部 14 处改动在五层（源码 / SVG / print / web / .text.md）逐项落实，答案键未变（§2）；三处 keeper 仍为未来形，未被误改（§3）；fix1/fix2 先前修复全部存活（§4）；时态一致性全版扫查无残留（§5）；150 题逐题重推全过（§6）；门禁 13/13 全绿，与 round5 的差分恰为 M1 字符串（§7）；TO-FILL 恰为 2（§8）；P1/P5/P7 改动卡目检通过（§9）。

### 三产物实测 SHA-256 / 大小（与任务书 M1 基线逐字节一致）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print PDF `Lucerna-VOL7-JA-IT.pdf` | 19,429,744 B | `e77ec4a280933b8ae59c14b7cafc8f57227d202e9325fa8bbdab9747c4c327a8` |
| web PDF `Lucerna-VOL7-JA-IT-web.pdf` | 2,362,718 B（< 7 MB） | `177e7069e147f6a05c5718cccfcea2cb642c6ff450ce637d4b8aaa854293d7ef` |
| `.text.md` `2026-w50-ja-it.text.md` | 54,123 B，4000 行 | `e9f85e6778a0e3a606c30581cd373761891e441e1ba9beefacf8673956ba219e` |

- core-ja 复测一致：print `c74bb155…`（19,578,412 B）、web `6f80eda6…`、text `a3bc85ac…`。KIT §3 三行 SHA/字节与上表逐字节一致。

## §2 M1 改动——五层全过（逐项计数）

| M1 位置 | 改后形态 | 层计数（src/SVG/print/web/text） |
|---|---|---|
| content12.py:27 封面横幅 | `12月1日（火）午後2時、東京會舘で発表されました。` | 各层 ×1（flat 计数；行 grep 漏计换行切分，见注） |
| content12.py:40 P1 第1段 | `発表されました` ×3 句（1日 / 12月1日午後2時 / ノミネート11月5日） | 各层 ×3 |
| content12.py:42 P1 第3段 | 三省堂 `1日の夜7時に発表されました` | 各层 ×1 |
| content12.py:54 ex 1 题干 key 1 | `発表されました` | 各层 ×1；key 1 未变 |
| content12.py:58 ex 3 题干 key 7 | `発表されました` | 各层 ×1；key 7 未变 |
| content12.py:127 P1 mini-feature | `12月1日（火よう日）の夜7時に発表されました` | 各层 ×1 |
| content12.py:151 Q7 key A | `いつ発表されましたか` | 各层 ×1；key A 未变 |
| content12.py:76 trend box | `M-1準決勝 — 3日（木）31組が挑んだ` | 各层 ×1 |
| content7.py:33 P7 B1 lead | `12月1日に、両方が発表されました` | 各层 ×1 |
| content7.py:116 今週のフレーズ引句 + 意大利语 gloss | `発表されました` / `è stato annunciato` | 各层 ×1 / ×1 |
| content56.py:17 P5 lede | `16時から、東京のNEW PIER HALLで開かれました` | 各层 ×1 |

- 注：`.text.md` / SVG 的行 grep 只得 `発表されました` ×10，flat 拼合实为 ×13——多出的 3 处是换行切分的同一批出现（ex 1/ex 3 题干、P7 翻译练习），逐条上下文已核对，全部真实，无误报、无漏报。另 3 处既存过去形（ノミネート 11月5日、紅白 11月13日、P7 翻译练习）未动，正确。

## §3 Keeper 仍为未来形——未误改

content12.py:64 今年の漢字练习 `発表されます`（12月14日）、:173 slot-6 `発表されます`（12月10日）、content7.py:123 今年の漢字引句 `発表されます`（12月14日）——三处源码、SVG、print、web、text.md 均为未来形。`.text.md` 内 `発表されます` 恰为 ×4：第 4 处为 content56.py:133 冬奖 Dec 10（亦 keeper）。

## §4 先前修复存活——五层重验全过

- fix1 M3：`始まっています。（3面）` 五层均为 0；合法引用 `（3面）` 恰为 ×2（:122 图注、:136 紅葉短讯），五层均为 2。
- fix2 P-2：`12月31日（木よう日）に放送されます。` 五层 ×1（content34.py:20 段末，紧接「曲目と曲順は、まだ発表されていません。」之后）。
- fix1 `2戦`（P6 框 + P8 Q143）与 round5 一致，未受 M1 影响（freeze diff / ex-audit 差分中无此项）。

## §5 时态一致性全版扫查——无残留

对 `.text.md` flat 全文扫查未来形 `されます` ×16、`します` ×9、`開かれます` ×2、`始まります` ×5、`挑みます`/`行われます`/`開きます` ×0，逐条裁定：全部指向 12月7日之后的事件（Dec 9 FNS 第2夜、Dec 10 GP/冬奖、Dec 14 今年の漢字、Dec 19–20 年賀状/敗者復活、Dec 31 紅白、2027年2月 J1 再开）或通用现在时（`お届けします`、`一年を表します`、语法例句、来週预告），无一处把已公布结果写成未来。`NHK杯の結果はまだ分かりませんでした。今号で、結果をお知らせします。` 为同期编辑注语，本期正文内确有 NHK杯结果，不是时态缺陷。

## §6 150 题逐题重推——全部通过

- ex_audit 重跑：TOTAL 150（A2 48 / B1 75 / B2 27；页 10/18/18/18/18/18/12/38；范文 175 字），RC=0。与 round5 的 ex-audit diff 恰为 3 行题干（Q1/Q3/Q7），答案键全部未变；p8 extract 150/150，与 round5 逐字节相同。
- 其余逐题结论沿用 round5 全量通读（本轮唯一内容差分即 M1 字符串，见 §7 freeze diff 裁决）；P8 答案附录 1–150 与 ex-audit 逐项一致。

## §7 门禁——本轮独立重跑 13/13 全绿

本轮在自有 scratch 目录重跑全部门禁（`gates-round6.log`，`== ALL GATES round6 DONE 2026-12-07T08:22:13Z`，全部 RC=0）。

| 门禁 | 本轮实测 |
|---|---|
| ex_audit | TOTAL 150，RC=0 |
| freeze baseline | 8/8 SVG byte-identical（run.py 重跑） |
| freeze diff vs core | CJK 27 / Latin 422（与 round5 同数；与 round5 的 JSON diff 仅 M1 字符：CJK 总量 +9/+2、意大利语 gloss `è annunciato`→`è stato annunciato`） |
| p8 extract | 150/150 |
| p8 compare vs core | CLEAN，keydiff [137, 138, 139, 140]（翻译题意中层，预期内；与 round5 JSON 逐字节相同） |
| p8 compare self | CLEAN，keydiff []（与 round5 逐字节相同） |
| occlusion_audit | 自测 planted 6 类全触发、clean 对照静默；本版 0 flags（与 round5 逐字节相同） |
| checks.py | BARE 2（流行語句的 BARE/PHRASE 计数由 2/1 变为 0/0——该未来形句已被 M1 改为过去形，属预期变化）、KINSOKU 0，P6 chart rects 在位 |
| bandscan / sweep | OK / 0 flags |
| wrap-check | R4 0 remaining（28/28） |
| lines | 1190 |
| pdf-check | print=web 逐页（total 28651；P8 spans 786，min 9.975pt，0 below 9.75） |
| boxtitle | 0 DEFECT（44 titles / 528 lines） |
| spill | 0 SPILL（36 boxes / 124 OBSERVE） |
| verify_fanout it / verify-fill | problems=0 / problems=0 |
| pdftotext 3 modes | print=web byte-identical：default 51,862 / -layout 103,676 / -raw 50,893（cmp 全 RC=0） |

## §8 TO-FILL 恰为 2

- Slot 6 国家公务员冬奖平均额：P2 `金額は、___ 円です。` + TO-FILL 桥接（content12.py:174）。
- M-1 败者复活 1 组：P5 `敗者復活の1組は、12月20日の敗者復活戦で決まります。` + TO-FILL 桥接（content56.py:20）。
- `.text.md` 内 TO-FILL 恰 ×2（555 行、2014 行）。无习题依赖此二值。

## §9 目检——改动卡 P1/P5/P7 全页看过

P1：横幅 `発表されました`、trend box `31組が挑んだ`、ex 1/3 题干过去形、Q7 `いつ発表されましたか`、mini-feature、三省堂段、（3面）×2 均在位，无重叠、无溢出。P5：lede `開かれました`、9 组名单、敗者復活 TO-FILL 桥接在位，无缺陷。P7：B1 lead `両方が発表されました`、フレーズ引句 `発表されました` + `è stato annunciato`、今年の漢字引句仍为 `発表されます`，均在位，无缺陷。

## §10 观察（非问题，记入档）

1. **ABSTRACT.txt 未变**：实测 396 B / SHA `8b61611e…`，与 round5 相同；KIT §3 仍写旧值 403 B / `260deef8…`（round5 §11 已记，M1 未触及，不构成问题）。
2. **行 grep 漏计**：`.text.md` 导出器把个别词切行，`発表されました` 行 grep 得 10、flat 拼合得 13（§2 注）；以后计数以 flat 为准。

## §11 产物与工作目录

- 报告：本文件 `proofread-round6.md`（版目录内）。
- 门禁与核验产物：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-it-round6-dec06/`（`gates-round6.log/.sh`、`ex-audit-round6.txt/.json`、`freeze-diff-round6.json`、`p8-*-round6.json`、`occlusion-round6.json`、`svg-texts.txt`、`svg-flat.txt`、`textmd-flat.txt`、`print/web-round6-*.txt`；freeze-out 临时目录已删）。
- 未做：无 commit/push/lint --write/源码修改；未重渲染（门禁读既有产物；freeze baseline 的 run.py 重跑仅复核 SVG，未写产物）。
