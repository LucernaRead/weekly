# 校对报告 round2 — 2026-w50-ja-nl（日语→荷兰语，fill-sync 后重校）

- 校对员：W50 ja-nl round2（独立于 sync builder）
- 校对时间：2026-12-06 17:36–17:47 UTC
- 结论：**FINAL — 0 issues。定稿。**
- 校对范围：fill-sync 后三产物（print / web PDF / .text.md）+ 源码 5 文件 + 8 张 SVG，对照填数后核心 core-ja；全部机械门禁独立重跑；全部 150 题重推；5 个填数槽事实新鲜核验；5 张填数页目检。
- 未做：无 commit / push / lint --write / 源码修改；无重渲染（未取 render 锁）；未碰推循环 / stash / 核心 / 其他版。

## 0. 三产物 SHA 核对（与 SYNC-LOG 基线逐位一致）

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `Lucerna-VOL7-JA-NL.pdf` | `8147e919649317e34619ff6d9ea0cddad84fc487d7305b7f6351b3688a69ff6e` | 19,816,989 B |
| web `Lucerna-VOL7-JA-NL-web.pdf` | `1bf3530531f7f60cf4a2f4183b9b7caed5122bdfd5c746a8b920fddc379c8636` | 2,387,615 B（< 7MB ✓） |
| `2026-w50-ja-nl.text.md` | `35a7b8addfaa98f3a6b6e93a352e0df93776a58a481d4a359aeec05dcde49049` | 53,202 B |

注：`.text.md` 行数实测 3992（`wc -l` / `grep -c ''` / `readlines` 三法一致，文件以 `\n` 结尾），SYNC-LOG 与 KIT 所写 3993 为 `split('\n')` 式 +1 计数口径，非产品差异——SHA 逐位一致是 ground truth。

## 1. 填数核验（10 串 × 5 层，全在位）

`verify-fill.py nl` 独立重跑：**problems=0**（源码 / SVG / print PDF -raw 文字层 / web PDF / .text.md 五层；另在门禁重跑内又跑一次，同样 0）。

| 槽 | 填入内容 | 事实核验（新鲜来源，2026-12-06） |
|---|---|---|
| 1 流行語大賞 | 大賞『りくりゅう』；トップテン 9 语（あかり、信じてるからな／AI暴走／言語化／酷暑日／消費税1％／好きすぎて滅！／ちいかわ（現象）／ナフサ／ボンボンドロップシール（ボンドロ）） | ✓ Infoseek/NEWSjp/东スポ：大賞『りくりゅう』，12月1日（火）14:00 东京會舘发表，提名 30 语 11月5日发表；トップテン 10 语（含大赏）逐字吻合 |
| 2 三省堂新語 | ベスト10：ギュられる、ドパる、フレネミー、マイクロアグレッション、重だるい、フィジカルAI、予後、トクリュウ、お盆玉、宮都（P1 + P7 B1 两处） | ✓ Real Sound / 大分合同 / 共同 PR Wire：12月1日涩谷发表，10 语顺序与名次逐字吻合（大赏 ギュられる） |
| 3 FNS 第1夜 | 桑田佳祐『神々の襷』『人誑し』、スピッツ『見知らぬ糸』、Mrs. GREEN APPLE『GOOD DAY』『本と彗星』、M!LK『ザッツ！超常』、モナキ『ほんまやで☆なんでやねん☆しらんけど』；时态 放送されます→放送されました | ✓ natalie / ORICON / Wikipedia：12月2日（水）18:30–23:18，曲目逐一吻合；第2夜 12月9日 18:30–21:54（正文既有“21時54分”正确） |
| 4 J1 第18節 | 10 场比分全串（FC東京1-0川崎F、千葉3-2鹿島、浦和0-0名古屋、東京V1-0京都、C大阪1-1水戸、長崎2-2清水、広島0-1神戸、G大阪0-0横浜FM、柏1-0福岡、町田1-1岡山）；简讯“FC東京が川崎Fに1-0で勝ち、首位を守りました” | ✓ マイナビ / サッカーキング / 日刊：12月4–6日 10 场比分逐一吻合，FC東京首位 ✓ |
| 5 M-1 準決勝 | 決勝 9 組：ジョックロック、ヤーレンズ、豪快キャプテン、空前メテオ、しんみ、ダンビラムーチョ、ミキ、真空ジェシカ、アインシュタイン | ✓ 日刊スポーツ / ORICON：12月3日（木）NEW PIER HALL，12,663 组史上最多、31 组进准决赛、エバース外卡，9 组逐字吻合 |

- 旧填空残留：`大賞は、___ です` 等 10 个旧串 + 5 槽 TO-FILL 桥接在源码中 **0 命中**。
- TO-FILL 恰剩 2 处（源码 + .text.md 各 2 行：L553 / L2007）：Slot 6 冬奖平均额（`content12.py:174`）与 M-1 敗者復活（`content56.py:20`），均正确标注未填，**不填、不记缺陷**。`___` 在 .text.md 与源码中均为 76 处——全是练习填空，与源码逐数一致。
- **P7 B1 deletion carried through**：填数删去的 `b.bridge("流行語 modewoord　新語 nieuw woord　ノミネート genomineerd")` 在核心 `content7.py:34` 同样不存在——删除来自核心侧，同步正确带过；P7 目检确认 B1 栏由正文直接接 Q105，无残留行。另 `『ノミネート』は、候補に選ばれることです。30語がノミネートされました。` 两句亦随核心同步删去（Q107/Q108 仍以正文他处为据，键不受影响）。

## 2. 修复存活（从头 grep，不抄 SYNC-LOG 结论）

- 预同步备份 `backups/nl/` 与现源码 diff：仅 8 个 hunk，全为 5 槽填数；`content8.py` **0 行**差异；`content12.py` 10 行、`content34.py` 5 行、`content56.py` 4 行、`content7.py` 3 行。**无版别修复被覆写。**
- round1 修复在备份与现版中均在位，旧串全版 0 命中：
  - 宝くじ释义 `Lot dat uitbetaalt bij de juiste cijfers`（content12.py 1 处 + p2 SVG 1 处）；旧串 `Een lot dat uitbetaalt als je de cijfers goed hebt` 0 命中。
  - P7 标题 `今週のフレーム Structuur`（content7.py 1 处 + p7 SVG 1 处）；旧串 `Structuur van de week` 0 命中。
  - FIX1 `2戦`（content56.py + content8.py 各 1 处）；`6戦`/`6场` 0 命中。
  - Q51 限定语 `NHK杯で、千葉百音は何位ですか。`（content34.py:199），键 A（2位）与正文 214.57 点 2 位一致。
- `verify-fill.py` 的 FIXES 表无 nl 条目——与“本版无版别修复待重贴”一致。

## 3. 门禁（独立重跑，全绿；日志与产物存于 `scratch-ja-nl-round2/`）

`run-gates-r2.sh`（改编自 sync `run-gates.sh`，TAG `r2-nl`，输出写我方 scratch，不碰 sync 件），`rc=0`，`== ALL GATES r2-nl DONE 2026-12-06T17:40:49Z`：

| 门 | 本轮重测 | sync 值 | 比对 |
|---|---|---|---|
| ex_audit TOTAL | 150（A2 48 / B1 75 / B2 27） | 150 | ✓ |
| freeze diff vs core | CJK 18（U+3000 ×10、語 ×1、ま ×1、す ×1、ノ/ミ/ネ/ー/ト ×1）/ Latin 418 | 18 / 418 | ✓ 一致 |
| p8 extract | 150/150 | 150/150 | ✓ |
| p8 compare vs core | CLEAN，keydiff [137–140]（荷兰语译文，预期） | 同 | ✓ |
| p8 compare self | CLEAN，keydiff [] | 同 | ✓ |
| occlusion | 0 flags | 0 | ✓ |
| checks.py | BARE 2，KINSOKU 0 | 同 | ✓ |
| bandscan / sweep | 0 flags / 0 flags | 同 | ✓ |
| wrap-check R4 | 0 remaining（28/28；MCQ 注册表 0+0，荷兰文题型名未解析，沿用 ko 例） | 同 | ✓ |
| lines | 1213 | 1213 | ✓ |
| pdf-check print=web | 每页相等，total 27958；P8 spans 787，min 9.975pt，0 低于 9.75pt | 同 | ✓ |
| boxtitle | 0 DEFECT（44 titles / 525 lines） | 同 | ✓ |
| spill | 0 SPILL（36 boxes / 126 OBSERVE） | 同 | ✓ |
| verify_fanout_ja nl | problems=0 | 0 | ✓ |
| pdftotext 三模式 print=web | 50964 / 105660 / 49982 逐字节一致 | 同 | ✓ |
| verify-fill | problems=0 | 0 | ✓ |

- **freeze diff 裁定**：CJK 18 全部是填数引入的日文标点/词尾（U+3000 ×10 为填入长串带来的空格，余为語/ま/す/ノ/ミ/ネ/ー/ト各 1），与填前分布一致（sync：填前不变）；Latin 418 全部是荷兰语层（版式、释义、P8 荷兰语答案、页脚等），无日文残留、无跨语串词。
- **freeze baseline 重建跳过（有据）**：`freeze.py baseline` 须重渲染（取 render 锁；当时锁空闲但内存仅 540MB，且 ja-zh-tw sync agent 在跑）。源码 mtime 2026-12-06 11:08 UTC < 渲染 14:53–14:55 UTC，三产物 SHA 与基线逐位一致——即 baseline 在 14:55 对**同一批源码与产物**已跑出 8/8，结论仍成立，不重跑。
- P7 页脚净空重测：预告框 rect y=2424.1 + h=160 → 底 2584.1，页脚 text y=2624.0，净空 **39.9px** ✓（与 round1 一致）。

## 4. 150 题重推（ex_audit 全量 + 填数相关题人工抽推）

ex_audit 全量 150 题通过（键与 P8 抽取键仅 Q150 开放题一处记法差异，与核心 P8 一致；round1 已述）。填数相关题人工逐题核对题干→正文→键，全部一致，示例：

- Q1 键 1（12月1日）、Q3 键 7（夜7時）、Q5 键 31、Q7 A（12月1日）、Q9 C（夜7時）、Q29 A（第2夜 12月9日）、Q34 键 55（第55回）、Q60 B（第19節 10 試合 = 3+7）、Q65 C（12月3日）、Q66 A（12,663組）、Q67 B（31組）、Q69 A（1000万円）、Q72 键 20、Q75 ○、Q76 ×、Q78 ×（30組→31組）、Q79 键 9、Q82 键 15（敗者復活 15時，ORICON 核实）、Q113 A（火）、Q114 B（水）、Q115 A（木）、Q116 B（水）、Q119 A（日）、Q121 A（30語）、Q122 B（夜7時）、Q126 C（31組）、Q137–140 荷兰语译文（见 round1 §4，事实正确）。
- 星期核对（`date -d`，Asia/Tokyo）：12月1日火曜、12月2日水曜、12月3日木曜、12月9日水曜、12月10日木曜、12月13日日曜、12月14日月曜、12月20日日曜——与刊期（12月7日周一）及全部题干一致。

## 5. 目检（print PDF 72dpi 逐页看过填数页）

P1 / P3 / P4 / P5 / P7 全部通过：无溢出、无遮挡、无错位、无乱码。

- P1：头条 `2026年のことば、大賞は『りくりゅう』` 单行完整；トップテン段与ベスト10 框（`ギュられる…宮都`）流畅无挤压；J1 简讯在位；Quiz Q7–Q10 完整。
- P3：第1夜段 6 组出演者/曲目完整，时态已为过去式；无溢出。
- P4：J1 第18節长串横贯全宽两行，无溢出、无截断；Q47–Q64 在位。
- P5：M-1 9 组段完整，TO-FILL 敗者復活桥接正确保留在位；Q65–Q82 在位。
- P7：B1 填数段完整，删除的 gloss 桥接无残留；`今週のフレーム Structuur` 标题完整；诊所注与框架注单行；预告框底 2584.1、页脚清晰。
- P2 / P6 / P8 未被填数改动（content8.py 0 行差），round1 已目检，门禁重跑全绿，不重复贴图。

## 6. 其他核对

- ABSTRACT 荷兰语，与本期一致（VOL.7、150 题、流行語/FNS/GP/M-1/紅葉/冬奖/年贺卡）。
- KIT §3 SHA 行与 §5 fill-sync 记录与本轮实测值一致。
- 无跨语串词、无 TODO/FIXME；红线遵守：未改源码、未渲染、未 commit/push、未跑 lint --write。

## 7. 观察（非 blocking，不构成问题，沿用 round1）

- Q139 模范译文为略写 `Nominaties: 5 november.`（事实 11月5日正确；同型略写见 ja-fr / ja-es 已过校对版；题注 `Vergelijk p. 1` 指向 P1 全文语境）。填数未动 content8.py，本轮不改判、不阻断。

## 结论

**ja-nl 定稿。** 阻塞问题 0 条；观察 1 条（§7，非 blocking，沿用 round1）。
