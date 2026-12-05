# W50 ja-it fix2 收尾日志（FIX2-LOG）

- 版：2026-w50-ja-it（日本語目標 × イタリア語母語，VOL.7，刊期 2026-12-07–2026-12-13）
- 对象：round2 未定稿 2 项（P-1 高、P-2 低），见 `proofread-round2.md`（2026-12-02）
- fix2 重渲染：2026-12-02 22:10–22:27 UTC（`render-fix2.sh`：取锁 → run.py → render.py → webpdf.py → textexport；产物文件 mtime 22:24–22:25 UTC）
- 收尾核验（本日志作者）：2026-12-04，三产物 SHA 复核 + 五层核验 + 门禁全量重跑 + 8 卡目检
- **状态：修完 ≠ 定稿。本版未定稿，待 round3 复核（协调员另派，本日志不派 round3）。**

## 1. P-1（高）：シン・ジア NHK杯合计分 —— 定夺 220.84，不改

- **定夺**：220.84 点正确，P4 两处不动；Q50 选项 B「219.02点」保留为合法干扰项，key C=305.31 不动。
- **定夺证据（任务书，2026-12-02 22:08 新鲜抓取）**：ISU 官网写 "totaled 220.84 points"。219.02 是自由滑现场播报后被 ISU 更正的旧数。
- **收尾员独立佐证（2026-12-04 新鲜搜索）**：
  - Wikipedia `Shin Ji-a` 个人最佳表：Total **220.84**，2026 NHK Trophy。
  - Rinkday（ISU 成绩转载）女子：1. Jia SHIN 220.84；2. Mone CHIBA 214.57。
  - 多家当日报道一致 220.84（andasian、sportalkorea、starnewskorea、ajupress、kwavewire、ontheice、medalistnews、gofigureskating）。
  - 更正机制可算：SP 75.31 + 自由滑更正后 145.53 = **220.84**；现场播报自由滑 143.71 时合计 75.31+143.71 = **219.02**。219.02 恰为更正前播报值，故作干扰项合理、且与真值接近。
- **未改动核验**：
  - `content34.py:125`（P4 正文「女子は、シン・ジアが合計 220.84 点で優勝しました」）与 `:142`（P4 总结栏「シン・ジア — 220.84 点で優勝」）均仍为 220.84。
  - `content34.py:197–198` Q50 key C，选项 A. 214.57点 / B. 219.02点 / C. 305.31点，一字未改。
  - 计数：`220.84` 在 print/web 两 PDF 文字层中各 2 处、`.text.md` 中 2 处（第 1515、1619 行）；`219.02` 在两 PDF 中各 1 处、`.text.md` 中 1 处（第 1778 行，Q50 选项 B）。P4 卡片目检亦见两处 220.84 与 Q50 三选项在位。

## 2. P-2（低）：Q32 紅白放送日无正文依据 —— 已修

- **问题**：Q32（B1）「紅白の放送はいつですか。A. 12月31日 B. 12月2日 C. 12月9日」key A，但 P3 紅白文章未写放送日，学习者无法从正文推出答案。
- **修复**：`content34.py:21` 紅白段末补「12月31日（木よう日）に放送されます。」。日期星期已核：`date -d 2026-12-31`（Asia/Tokyo）= 木曜日，与句中「木よう日」一致。
- **五层在位核验**：
  - 源码：`content34.py:21` 在位（段末，紧接「曲目と曲順は、まだ発表されていません。」之后）。
  - SVG：`svg/p3-bunka.svg` 文本节点 118「日（木よう日）に放送され」及后续「ます。」在位。
  - print PDF 文字层：去空白拼合后「12月31日（木よう日）に放送されます」完整在位；`12月31日` 计 6 处。
  - web PDF 文字层：与 print 逐项相同（`12月31日` 亦 6 处，见 §4 门禁）。
  - `.text.md`：第 1088–1092 行（「12」「月」「31」「日（木よう日）に放送され」「ます。」）。注：「12月31日」在 `.text.md` 中不连续出现，系导出按 SVG 文本节点逐行切分所致（数字分行），拼合后句子完整，非缺失；round2 报告的 F1 复核已说明同类切分现象。

## 3. 三产物 SHA 核验（收尾员实测，与任务书给定值一致）

| 产物 | 字节 | SHA-256（实测） | 与任务书给定值 |
|---|---|---|---|
| print `Lucerna-VOL7-JA-IT.pdf` | 19,413,602 | `0dbb21833d43c8c1bee193c7fd64d867b91d144759fd97c33418c86c75ab1203` | 一致 |
| web `Lucerna-VOL7-JA-IT-web.pdf` | 2,319,891 | `85f77cb70dd00ed376df9874ac56d71d7f95eea6ed09babfb066b724a0f86b90` | 一致 |
| `.text.md` `2026-w50-ja-it.text.md` | 53,368 | `e978b0637c7b9c0b32759f5223c348d7bfa1ff0c2c38fb019e89e883a261fa40` | 一致 |

## 4. `.text.md` 行数核查：3997 → 4002（+5 行），仅为新句

- fix1 `.text.md`：53,311 B、exporter 计 3997 行、SHA `07f1240e0bcbba7517af60253becc4380452b75432d80cda0c0a177728eb3b00`（见 KIT §3 与 `scratch-ja-it-fix1/textexport-fix1.log`）。
- fix2 `.text.md`：53,368 B、exporter 计 4002 行、SHA `e978b063…`（`scratch-ja-it-fix2/textexport-fix1.log`）。
- 计数口径说明：exporter（`export-textmd-fanout.py`）打印的是 `len(out)`，`out` 末尾含一个空串元素，`"\n".join(out)` 写盘后物理行数恒比打印数少 1。实测 fix2 文件：`wc -l` = 4001 行，`splitlines` = 4001 行，以 `\n` 结尾。按同一口径，fix1 物理行数为 3996。两种口径下增量均为 **+5 行**。
- 仅为新句的证明（SVG 层，exporter 的唯一输入）：
  - fix1 终态 SVG 哈希（`scratch-ja-it-fix2/prefix-svg-hashes-fix2.txt`）与 fix2 现行 SVG 逐页比对：p1/p2/p4/p5/p6/p7/p8 sha256 完全相同，**仅 p3 不同**。
  - p3 `<text>` 节点逐行 diff：仅新增 5 行——「12」「月」「31」「日（木よう日）に放送され」「ます。」（即 P-2 新句按 SVG 文本节点切分的 5 行），其余 0 改动。
  - p2/p6/p8 与 fix1 前 SVG 的差异是 fix1 自身的改动（M3 删 `（3面）`、F1 `6戦`→`2戦`），fix2 未碰（前缀哈希与现行哈希相同）。
- 附记：print/web 文字 token 数 P3 为 268（round2 的 fix1 值为 269），净 −1 token。系 PDF 文字提取在重排后的切分差异（新句与邻句拼合），print 与 web 两边一致（posdiff=0，见 §5），非内容缺失；句子本身在两 PDF 文字层中完整在位（§2）。

## 5. 门禁全量重跑（收尾员，2026-12-04）—— 13/13 ALL PASS

- 方法：`scratch-ja-it-fix2/gates_fix2.py it`（venv python，TMPDIR 设于 workspace 下 scratch），exit 0，日志 `gates-fix2.log`，JSON `gates/gates-ja-it.json`。复用 fix2 渲染的 `it-run.log`（TOTAL 150）。
- 结果：
  - run_log_clean：HEAD=0 FLOW=0 BOXTITLE=0，TOTAL 150
  - p8_extract：150/150
  - p8_compare：CLEAN，keydiff [137, 138, 139, 140]（E 节翻译题，预期，与 fix1/round2 一致）
  - p8_keydist：64 单字母键 A24/B23/C17
  - freeze_repro：8/8 SVG 一致
  - print_web_text：8/8 页，posdiff=0 msdiff=0（token 数 P1 264、P2 322、P3 268、P4 272、P5 278、P6 267、P7 366、P8 1913）
  - pdftotext_identical：print=web=51,092 B，完全一致（fix1 为 51,039 B，+53 B 系新句）
  - p8_fontsize：答案区最小 9.98pt，中位 9.98pt，265 spans（≥9.75pt 门）
  - p8_chips：core=本版 A2 9 / B1 24 / B2 2
  - s11_svg：off-palette 0、无金色、无描边页框、VOL.7 10 处（=core）、纸色 #fbfaf6 在位、页脚无「·」
  - spill_sweep：0 SPILL
  - occlusion：0 flags，core 0 flags，NEW vs core 0
  - boxtitle：0 DEFECT

## 6. 8 卡目检（收尾员，2026-12-04，`cards/` 8 张整版 PNG）—— 全部通过

- P1：无溢出、无重叠、无压页脚；广重红叶图与出处在位。
- P2：无溢出；日比谷句以句号结尾、无 `（3面）`（fix1 M3 保持）。
- P3（重点）：紅白段末新句「12月31日（木よう日）に放送されます。」在位，段落自然收尾，无溢出、无重叠、无压页脚；Q32（A. 12月31日 / B. 12月2日 / C. 12月9日）在位；东京塔图与出处在位。
- P4：两处 220.84（正文、总结栏）与 Q50 三选项在位；「2戦の合計点」框在位；无溢出。
- P5：无溢出；渡月桥图与出处在位。
- P6：图表与「2戦の合計点」在位；无溢出。
- P7：诊所、框架、读者来信、金句 8 条均在位；无溢出。
- P8：答案 1–150 与 Q50 key C（305.31）、Q32 key A（12月31日）在位；红枫图与出处在位；无压页脚。
- 版式观察（非缺陷，round2 已记）：P3/P4 中部、P7 底部留白较大，属松散版式。

## 7. 未动项

- O-1（round2 观察，非阻断）：P6 冬歇起始日「12月19日から」严格说应为 12月20日。fix2 范围外，未改，留待协调员/round3 裁定。
- F2（展演日期）六处一字未改（round1 定夺维持，round2 复核通过）。
- 源码与产物：核验无不符，故未重渲染，未改任何源码。

## 8. 纪律记录

- 未做任何 git 操作（add/commit/push/reset/stash/rebase 均无）；未跑 `lint --write`；未改 `index.json`。工作区 rebase 进行中，本任务只改本版日志与 KIT。
- 未取渲染锁（无需重渲染）。核验时渲染锁由他人持有（`render.lock.d/owner.txt`：`en-sync-B-nl-2026-12-02T22:30:00Z-pid6127`），未碰。
- Python 一律 `tools/venv/bin/python`；TMPDIR 用 workspace 下 scratch（`scratch-ja-it-fix2/tmp`），未用 /tmp。
- 磁盘：收尾时 `df` 显示 /home/hatch 可用 59G，未触发 EDQUOT，未删任何他人文件。
- 工作日志：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-it-fix2/`（复用，旧文件未删；本次新增 `gates-fix2.log` 覆盖重跑结果、`gates/gates-ja-it.json`）。
