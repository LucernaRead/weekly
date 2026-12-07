# W50 ja-en proofread round5 报告

- **刊期**：2026-12-07–2026-12-13，**VOL.7**
- **校对员**：round5 独立校对（subagent，与 M1 fix+sync builder 独立）
- **日期**：2026-12-07
- **范围**：`production/2026-w50/2026-w50-ja-en/` 全量（源码 / SVG / print PDF / web PDF / .text.md）
- **前置**：round4 的 FINAL 结论因 M1 重渲染而作废；本轮是 M1 后的全新一轮全量确认，不沿用 round4 结论——150 题注册表全新重提、全部机械门禁独立重跑、改动页逐版目检（从当前 print PDF 新鲜渲染的 100 dpi 页面图）。
- **结论：定稿（零问题）**

## 1. 三产物 SHA 核实（实测为准，与 M1 baseline 逐字节一致）

| 产物 | 字节 | SHA-256 | 核对 |
|---|---|---|---|
| print PDF `Lucerna-VOL7-JA-EN.pdf` | 19,426,976 | `7a9055cccfa7b06d17463b10b448f5dab2eec0f7970e30c896e7e3935bd35086` | ✓ 与 M1-FIX-LOG 一致 |
| web PDF `Lucerna-VOL7-JA-EN-web.pdf` | 2,360,445（< 7 MB） | `102c3746d737c9f7f4b79ea6dea757038bfb214a8b2a5531d1b0865c00cd9968` | ✓ 与 M1-FIX-LOG 一致 |
| `.text.md` `2026-w50-ja-en.text.md` | 53,100（3987 行） | `8518f5eb99b2a32424e82cd34687146a11fab1404b64ef04a6fd4f4fd7aaad22` | ✓ 与 M1-FIX-LOG 一致 |

Core-ja 复核：print `c74bb15531f5ca1a873eb7e51dbb3a0966dfed22c5c1bc9226937a2b30064f6c`（19,578,412 B）、web `6f80eda619e216fc488d04bebbdb39d99a6fb447a4ca5aea1296885f349a878d`、text `a3bc85ac6f34b575eb734bf384cb61e3eef20feb9129e514ece82e6e70889e50`，与任务 baseline 一致。校对结束时再次复核三产物 SHA，未变。本轮只读核查（页面图由 `pdftoppm` 从 print PDF 直接转出），未取锁、未 commit、未 push、未跑 lint、未改任何源码/SVG/PDF。

## 2. M1 修正验证——13 处日文 + 英文 knock-on，全部五层在位

| 位置 | 改后形态 | 源码 | SVG | text.md | print/web PDF |
|---|---|---|---|---|---|
| content12.py:27 封面 banner | 発表されました | ✓ | ✓ | ✓ | ✓ |
| content12.py:40 P1 para 1 | 発表されました ×3 | ✓ | ✓ | ✓ | ✓ |
| content12.py:42 P1 para 3 | 発表されました | ✓ | ✓ | ✓ | ✓ |
| content12.py:54 ex 1 stem（键 1） | 発表されました | ✓ | ✓ | ✓ | ✓ |
| content12.py:58 ex 3 stem（键 7） | 発表されました | ✓ | ✓ | ✓ | ✓ |
| content12.py:76 trend box | 31組が挑んだ | ✓ | ✓ | ✓ | ✓ |
| content12.py:127 P1 mini-feature | 発表されました | ✓ | ✓ | ✓ | ✓ |
| content12.py:151 Q7（键 A） | 発表されました | ✓ | ✓ | ✓ | ✓ |
| content7.py:33 P7 B1 lead | 発表されました | ✓ | ✓ | ✓ | ✓ |
| content7.py:116 quote + gloss | 発表されました / was announced | ✓ | ✓ | ✓ | ✓ |
| content56.py:17 P5 lede | 開かれました / ありました | ✓ | ✓ | ✓ | ✓ |
| 英文 notes（Q1/Q3/Q7） | was / were announced | ✓ | ✓ | ✓ | ✓ |

计数（text.md / print / web 三层一致）：`発表されました` ×10、`挑んだ` ×1、`was announced` ×3、`were announced` ×2（Q3/Q9 notes，M1 knock-on，任务简报未单列——经归一化差分确认属 M1 改动）。`発表されます` 剩余 4 处（行数计；另 2 处因 SVG 节点切分未成串）全部是 keepers：Dec 10 ×2（slot-6 :173、P6 bonus content56.py:133）、Dec 14 ×4（kanji ex :64、content7.py:56、quote :123、content34.py:21）——日期均在刊期当日或之后，未来时正确。

**归一化差分**（round4 print 文本 vs 本轮 print 文本，去空白后逐字比对）：长度 +18 字符，恰为 M1 每处 +1 字符（P1 +9、P5 +2、P7 +3、P8 +4）；全部非等价片段均为 M1 时态替换（されます→されました、挑む→挑んだ、開かれます→開かれました、あります→ありました、is→was、are→were）或 pdftotext 换行重排，别无任何内容变化。

## 3. 时态一致性全扫——无其他问题

- 其余未来时全部指向 12月9日及以后事件：FNS 第2夜（12/9）、GP（12/10）、bonus 支給（12/10）、敗者復活（12/20）、紅白（12/31）、J1 冬休み/再開（12/19、2027/2/13）、今年の漢字（12/14）。12月1–6日事件无一处仍用未来时。
- P8 A 节 cloze 键 `are announced 1 December`（Q113）等 8 条一律用 `is/are + 日期` 的日期陈述式，过去/未来事件同构（如 `The bonus is paid on 10 December`、`This year's kanji is announced 14 December`），是该组统一的简写体裁，非“描述为即将发生”，不构成问题。M1 同系版本（de/fr 等）亦未改此类键。
- `___` 总数与 core 一致；`___` 剩余均为练习空白。

## 4. fix1 存活验证——通过

`the total points from 2 matches a`：content8.py:85 ×1、text.md（答案 143）×1、p8-tesuto.svg ×1、print/web PDF ×1；旧串 `2 events` 在源码/text.md/全部 SVG ×0；P8 卡面答案 143 目检在位。

## 5. 150 题逐题核查——全部通过

- AST 提取（`ex_audit-en5.py`，新鲜注册表）：**TOTAL 150**；按页 10/18/18/18/18/18/12/38；级别 A2 48 / B1 75 / B2 27；题型与 round4 相同。
- 注册表答案键 vs P8 印出答案键：**149/149 一致**；唯一差异 Q150（注册表「（open task — model text below）」vs P8「✓」——开放写作题，预期差异，与 round4 相同）。
- M1 直接影响的题重推无误：Q1（键 1）、Q3（键 7）、Q7（键 A）、Q106–108；H 范文 175 字未变。算术与 round4 相同，未变。

## 6. 机械门禁——全部独立重跑，全部通过

脚本 `run-gates-en5.sh`（round4 脚本改名适配；`verify_fanout_ja.py` 路径已修正为现存的 `scratch-ja-fanout-b`；唯一瑕疵：脚本内完成横幅仍沿用旧字串 `EN4`，输出文件均为 en5），完整日志 `gates-en5.log`（DRIVER EXIT 0）。26 门 RC=0，无 FAIL。

| 门 | 结果 |
|---|---|
| `freeze.py baseline` | **8/8 SVG 字节一致** |
| `freeze.py diff`（核心 → 本版） | CJK **14**（U+3000 ×11、語 ×1、ま ×1、す ×1）、Latin **414**——与 round4 逐字相同（fill-sync 构成；M1 在核心与本版同步改动，差分不变） |
| `p8.py extract` | 标注集 **150/150** |
| `p8.py compare`（核心 P8 vs 本版 P8） | **CLEAN**，missing=[] extra_count=0，keydiff=[137, 138, 139, 140]（预期 E 节译文差，round4 §9 已裁定） |
| `p8.py compare`（自比对） | **CLEAN**，keydiff=[] |
| `occlusion_audit.py` | 全 8 页 **0 flags**；`--core` 比对：core 0 flags，NEW vs core 0 |
| `checks-en5.py` / `bandscan` | 8 金句各 ×1、BARE 各 ×2；禁则行首 0；顶条碰撞 ok；图表标签墨水末端 < 条形起点 |
| `sweep-en5.py` | **0 flags** |
| `wrap-check-en5.py` | 179 单选选项 + 48 配对右项，**0 失败**；28/28 权威列表整行 |
| `lines-en5.py` | **1189 视觉行**（与 round4 相同；M1 只换字不增行） |
| `pdf-check-en5.py` | 8 页；print/web 每页字符数一致 [2485, 2753, 2369, 2498, 2355, 2264, 3166, 9849]，总计 27,739（较 round4 +18，恰为 M1 增量）；**P8 最小字号 9.975 pt**（782 跨度，0 个低于 9.75 pt 下限） |
| `boxtitle_check.py` | 44 标题，526 行正文，**0 DEFECT，0 OBSERVE，0 临界** |
| `spill_sweep.py` | 36 框，124 候选，**0 SPILL** |
| `verify_fanout_ja.py en` | **problems=0** |
| `verify-fill.py en` | **problems=0** |
| `pdftotext` 三模式 print vs web | 默认 50,872 B / `-layout` 101,653 B / `-raw` 49,880 B，三模式均逐字节一致（`cmp` RC=0） |

## 7. 改动页逐版目检——全部通过

100 dpi 页面图（`pg5-1-1.png`、`pg5-5-5.png`、`pg5-7-7.png`、`pg5-7-8.png`，由本版 print PDF 新鲜转出）逐版目视：

| 页 | 目检结果 |
|---|---|
| P1 | 干净。Banner「12月1日（火）午後2時、東京會舘で発表されました。」；trend box「31組が挑んだ」；ex 1/3、Q7 均为過去时；ex 6 keeper「発表されます」仍为未来时；mini-feature「1日に発表されました」在位；无溢出/重叠。 |
| P5 | 干净。Lede「開かれました」「ありました」；「準決勝の結果は、3日の夜に決まりました」「敗者復活の1組は、12月20日の敗者復活戦で決まります。」（未来时正确）；TO-FILL 桥注可见；Q65–82 清晰；无溢出。 |
| P7 | 干净。B1 lead「12月1日に、両方が発表されました。」；金句「was announced on Tuesday, 1 December」；keeper 金句「is announced on 14 December」；Q111 keeper 未来时；无溢出。 |
| P8 | 干净。答案 1/3/7/9 均为 was/were announced；答案 143 fix1 在位；150 条答案齐全；H 范文 + 红叶图 + 图注 + 来源；无溢出。 |

## 8. TO-FILL 空位——恰好 2 处，全部按设计留空，非问题

| 槽位 | 位置 | 内容 | 状态 |
|---|---|---|---|
| 6 | P2（源码 `content12.py:174`，SVG `p2-kurashi.svg`，`.text.md` L555） | 国家公务员冬奖平均额（12/10 发表后填入） | 留空如设计 |
| M-1 敗者復活 | P5（源码 `content56.py:20`，SVG `p5-wakamono.svg`，`.text.md` L2009） | 敗者復活 1 组（12/20 败者复活战后填入） | 留空如设计 |

SVG 内 TO-FILL ×2；`.text.md` TO-FILL ×2；print/web PDF 文本 ×2 一致。

## 9. 沿用注记（非问题，承 round4 §11）

round4 §11 的 6 条注记（P2 702,200 円写法、中央值口径、P6 月数、P1 顶条 logo 色、P3 関東ローカル、M-1 句末成句）均未受 M1 影响；归一化差分已证除 M1 时态替换外别无改动，注记原样成立。

## 10. 工作目录与证据

- 本轮工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-en-round5-dec06/`——`gates-en5.log`、`gates-en5-driver.log`、`run-gates-en5.sh`、`ex_audit-en5.py/.json/.txt`、`freeze-diff-en5.json`、`p8-extract-en5.json`、`p8-compare-en5.json`、`p8-compare-self-en5.json`、`occlusion-en5.json`、`occlusion-en5-core.json`、`ja-en-lines-en5.txt`、`ja-en-text-en5.txt`、`print-en5-*.txt` / `web-en5-*.txt`（三模式）、`boxtitle-en5/`、`spill-en5/`、`verify-fill-en5.log`、`pg5-1-1.png`、`pg5-5-5.png`、`pg5-7-7.png`、`pg5-7-8.png`（100 dpi 目检图）。
- `freeze-out-en5/`（34 MB baseline 重建副本）已按 round2/3/4 先例清除——可由 `freeze.py baseline` 一键复现，8 个哈希已记入 `gates-en5.log`。
- 本轮未修改任何源码、SVG、PDF 或 ABSTRACT 文件；未 commit、未 push、未跑 lint、未跑 insert.py、未改 index.json、未发 Discord。唯一写入生产目录的文件是本报告。
