# W50 ja-fr proofread round4 報告

- **刊期**：2026-12-07–2026-12-13，**VOL.7**
- **校对员**：round4 独立校对（subagent，第四轮；与 sync builder 独立）
- **日期**：2026-12-06（UTC 17:3x–17:4x）
- **范围**：`production/2026-w50/2026-w50-ja-fr/` 全量（源码 / SVG / print PDF / web PDF / .text.md），对照 `production/2026-w50/core-ja/`（已 fill 的 core）与 SYNC-LOG 的 ja-fr 节
- **结论：定稿（本轮全量校对零问题）**

## 0. 基线 SHA 复核（先决条件，通过）

SYNC-LOG ja-fr 节基线与实测逐字节一致，未漂移，继续校对：

| 产物 | 大小 | SHA-256（实测 = 基线） |
|---|---|---|
| print `Lucerna-VOL7-JA-FR.pdf` | 19,822,663 | `b89ea92485a0c658f8a178a313ae3970306f9f6f167e9b90a02f42e397fdc0bd` |
| web `Lucerna-VOL7-JA-FR-web.pdf` | 2,392,207 | `39ddf2aa6d8f324bbe97be58de996c6691d11dee08cc56e9068676ddf8a54bc7` |
| text `2026-w50-ja-fr.text.md` | 54,313 | `9983da22f4f7d1be3262f382059f40f514cdf4b3838a53b83f234ba1007a2a6a` |

附注：`wc -l` 读 text.md 为 3994 行，SYNC-LOG/KIT 记 3995 行——差 1 行系文件末尾无换行符所致（`wc -l` 只计换行符），SHA-256 一致为决定性证据，非漂移。KIT §3 三行 SHA/字节与实测一致。

## 1. Fill 验证：10 串全在、与 core-ja 逐字一致

`verify-fill.py fr` 本轮重跑：**problems=0**（`gates-fr.log` 末行）。另手工逐串核对源码 + SVG（joined-text）+ print/web PDF（-raw 去换行）+ .text.md（去空白拼接）：

| # | slot | 串 | 在位 |
|---|---|---|---|
| 1 | 流行語大賞 | `2026年のことば、大賞は『りくりゅう』` | 源码/SVG/双PDF/text.md ✓ |
| 2 | 流行語 top10 | `あかり、信じてるからな`（10 语全列见正文） | ✓ |
| 3 | 流行語 top10 | `ナフサ` | ✓ |
| 4 | 三省堂 | `ギュられる、ドパる、フレネミー` | ✓ |
| 5 | 三省堂 | `トクリュウ、お盆玉、宮都` | ✓ |
| 6 | FNS | `桑田佳祐さんの『神々の襷』と『人誑し』` | ✓ |
| 7 | FNS | `スピッツの『見知らぬ糸』` | ✓ |
| 8 | M-1 | `ジョックロック、ヤーレンズ、豪快キャプテン、空前メテオ、しんみ、ダンビラムーチョ、ミキ、真空ジェシカ、アインシュタイン` | ✓ |
| 9 | J1 brief | `FC東京が川崎Fに1-0で勝ち、首位を守りました` | ✓ |
| 10 | J1 strip | `FC東京1-0川崎F、千葉3-2鹿島、浦和0-0名古屋、東京V1-0京都、C大阪1-1水戸、長崎2-2清水、広島0-1神戸、G大阪0-0横浜FM、柏1-0福岡、町田1-1岡山` | ✓ |

旧 fill 空白全清：`大賞は、___ です` 等 5 串 + 旧 TO-FILL 桥（12月1日午後2時/夜7時、第1夜内容、12月3日以后结果）源码 ×0。`fr.diff`（backup-vs-synced，7 hunks）逐 hunk 裁定：恰为 8 处 fill 编辑（headline、P1 para 2、P1 mini-feature、P1 J1 brief、P3 FNS para、P4 J1 strip、P5 M-1 para + 收窄 bridge、P7 B1 para + bridge-gloss 删除），无其他改动。

**P7 B1 删除已贯通**：bridge-gloss 行 `流行語 mot à la mode　新語 mot nouveau　ノミネート nommé` 已删（`content7.py` 该 bridge 调用 ×0；`content7.py:35` 的 `mot à la mode` 命中是 B1 练习题干 `Un mot à la mode = un mot nouveau…`，非残留 gloss，已区分）。提名句（`『ノミネート』は、候補に選ばれることです。30語がノミネートされました。`）随 fill 一并删除——见 §3，该删除不伤题：Q40/Q42 的依据在 P1 仍有三重备份（P1 para `ノミネート30語は、11月5日に発表されました`、P1 gloss `ノミネート 候補に選ばれること — être choisi comme candidat`、P1 mini-feature `今年は、30語がノミネートされました` + 答案条 `30 — ノミネートは30語です`），core-ja 亦同态，非 fr 独有问题。

## 2. Fixes-survived：SYNC-LOG 记为 none（fill-only），复核成立

ja-fr 的 SYNC-LOG 行即“none — diff is fill-only”。独立复核：`fr.diff` 无任何 fix 重贴 hunk；round3 的 fix 继承另行逐项复验（以下均为本轮 grep 实测，非沿用 sync 说法）：

- **fix1**：`2戦の合計点` 源码 2 处（`content56.py:155` 系列点条、`content8.py:80` 练习词条）、SVG joined-text ×2、`6戦` / `6 compétitions` 全版 ×0。注：源码 2 处非 round3 所记 3 处——round3 的“×3 处”含 `content34.py` 的 P4 正文句？实测 P4 正文（`content34.py:124`）写的是 `シリーズポイント` 数字句而非该词本身；以本轮实测为准，`2戦の合計点` 在应有位置全在位，无丢失。
- **fix2**：NHK杯 `220.84`（シン・ジア優勝分）P4 正文 + 结果框（`content34.py:124,141`）在位，SVG joined-text ×2；Q50/Q54 键 `305.31`（マリニン）、Q55 键 `214.57`（千葉百音 2 位）与正文一致；年賀状 20日/27日（P2 正文 `content12.py:177`、Q19 `受付`、Q23/Q104 键 `27`）在位；GP 12/13 无比赛见 fix3。
- **fix3**：P4 closing strip `12日（土よう日）の夜は、エキシビションです。13日（日よう日）は、競技もエキシビションもありません。`（`content34.py:178`）在位；Q118 键 B（12日=土）正确。

## 3. 练习全量重推：150/150，键全对

本轮重跑 `ex_audit.py`（`ex-audit-r4-fr.json/.txt`）：**TOTAL 150**，A2 48 / B1 75 / B2 27；页分布 10/18/18/18/18/18/12/38；类型 Compléter 50、Choix multiple 51、Associer 12、Former une phrase 8、Vrai ou faux ? 11、Texte à trous 13、Traduire 4、Rédaction 1——与 sync 一致。

- P8 抽取 150/150；`p8.py compare` vs core **CLEAN**，keydiff 恰为 **[137–140]**；self compare CLEAN，keydiff []。137–140 为 Traduire 法语译句（Q137 公務員ボーナス 12月10日、Q138 FNS 12月9日夜、Q139 ノミネート 11月5日、Q140 Jリーグ 2027年6月6日终），读者语言不同导致的预期差异，非缺陷。
- 抽查键与正文逐项对过：Q14/Q124 年賀状 85円、Q19 受付（20日）、Q23/Q104 27日、Q40 ノミネート=候補に選ばれること、Q42 30語、Q49–Q55 NHK杯（島田麻央女子 1 位、マリニン 305.31、千葉 214.57/2 位/系列点 28）、Q65 M-1 準決勝 12月3日、Q82 敗者復活戦 12月20日 15 時、Q118 GP 最终日 12日（土）——全部与正文一致。
- Q40/Q42 依据见 §1：P7 提名句删除后，P1 三重备份仍在，可推导，**不计问题**。

## 4. 事实新鲜核实（本轮现查，非沿用 core fill 说法）

- **slot 1 流行語大賞**：2026 年大賞「りくりゅう」、top10 另 9 语（あかり、信じてるからな／AI暴走／言語化／酷暑日／消費税1％／好きすぎて滅！／ちいかわ（現象）／ナフサ／ボンボンドロップシール（ボンドロ））、ノミネート 30 語、12月1日（火）14 时东京会馆发表——与正文逐字相符。来源：https://bestcalendar.jp/topics/ryukogo-taisho
- **slot 2 三省堂新語**：官方页ベスト10 顺序与正文完全一致——大賞 ギュられる、2 ドパる、3 フレネミー、4 マイクロアグレッション、5 重だるい、6 フィジカルAI、7 予後、8 トクリュウ、9 お盆玉、10 宮都；12月1日发表。来源：https://dictionary.sanseido-publ.co.jp/shingo/2026/best10/
- **slot 3 FNS 第1夜**：12月2日（水）18:30–23:18；桑田佳祐『神々の襷』『人誑し』、スピッツ『見知らぬ糸』、M!LK『ザッツ！超常』、Mrs. GREEN APPLE『GOOD DAY』均在官方 timetable；モナキ亦在出演表。正文“などでした”兜底成立。来源：https://natalie.mu/music/news/700655 、https://www.oricon.co.jp/news/2496865/full/
- **slot 4 M-1 準決勝**：12月3日準決勝，決勝進出 9 組集合与正文完全一致（顺序不同而已）；敗者復活戦 12月20日 15:00–18:30、決勝同日 18:30–。来源：https://www.topics.or.jp/articles/-/1536026 、https://qjweb.jp/column/169421/
- **slot 5 J1 第18節**：10 场比分与 12月4–6 日官方结果逐场一致（FC東京 1-0 川崎F、千葉 3-2 鹿島、浦和 0-0 名古屋、東京V 1-0 京都、C大阪 1-1 水戸、長崎 2-2 清水、広島 0-1 神戸、G大阪 0-0 横浜FM、柏 1-0 福岡、町田 1-1 岡山）；FC東京首位（41 分）亦符。来源：https://news.mynavi.jp/article/20261206-5497195/ 、https://www.jleague.jp/news/article/35540/

## 5. 几何门禁（本轮重跑 `gates-fr.log`，`== ALL GATES r4-fr DONE 2026-12-06T17:41:01Z`）

| 门 | 本轮结果 | 与 sync 比 |
|---|---|---|
| ex_audit | TOTAL 150，RC=0 | 一致 |
| freeze baseline | 8/8 SVG 逐字节一致 | 一致 |
| freeze diff vs core | CJK 14（U+3000 ×11、語 ×1、ま ×1、す ×1）、Latin 419 | 一致（fill 较 pre-fill +1 U+3000） |
| p8 extract/compare | 150/150；vs core CLEAN keydiff [137–140]；self CLEAN | 一致 |
| occlusion | selftest 6 类全触发，audit **0 flags** | 一致 |
| checks.py | BARE 2（golden 短语）、KINSOKU 0、P6 chart rects 在位 | 一致 |
| bandscan | **OK**（collisions: ok） | 一致 |
| sweep | **0 flags** | 一致 |
| wrap-check R4 | **0 remaining**（28/28） | 一致 |
| lines | 1184 | 一致 |
| pdf-check | print=web 逐页（total 28638），P8 spans 785，min 9.975pt，0 below 9.75 | 一致 |
| boxtitle | 44 titles / 526 lines，**0 DEFECT** | 一致 |
| spill | 36 boxes / 124 OBSERVE，**0 SPILL** | 一致 |
| verify_fanout fr | problems=0 | 一致 |
| pdftotext 3 模式 | default 52061 / layout 104914 / raw 51084，print=web 逐字节一致 | 一致 |
| verify-fill | problems=0 | 一致 |

Freeze diff 裁定：新增 CJK 14 字皆为空白/单字类（U+3000 ×11 为法语版式空格，語/ま/す各 1 为 gloss/动词残字），无新增实义日文句；Latin 419 为法语 UI/gloss/练习译文，属读者语言层预期差异。P7 −137 strings 系 B1 桥 gloss 行删除 + 法语练习行重排，非内容丢失。

**目检**：P1（`p1-r4.png`）与 P7（`p7-r4.png`）由 SVG 重渲染后逐页看过——headline、top-10 长串、三省堂ベスト10、J1 brief、P7 B1 段 + Q105–Q108 均无溢出/遮挡/错行；P1 top-10 末尾「ボンドロ）」跨行断词属正常和文换行。

## 6. 未填项（按任务要求：仅核对仍正确标记为未填，不填、不计缺陷）

- **slot 6 国家公务员冬奖**：`content12.py:174` TO-FILL 桥（12月10日（木）发表后填平均支给额）×1 仍在；正文只写“12月10日に支給されます”，未编造金额。✓
- **M-1 敗者復活**：`content56.py:20` TO-FILL 桥（12月20日（日）敗者復活戦后填 1 组）×1 仍在；P5 正文“敗者復活の1組は、12月20日の敗者復活戦で決まります”未编造组名。✓
- 内容文件 TO-FILL 总计恰为 2；text.md 内 TO-FILL 亦为 2。`___` 在 text.md 出现 76 次，皆为练习留空（ex_audit 150 题结构正常），非 fill 残留。

## 7. 沿用注记（round3 非问题，本轮仍成立，未变）

1. P2「中央値は、30万円台です。」——正文未注明统计总体/来源；教学点成立，无题目考查。**不计问题**。
2. P6「大企業は年間5.2か月から5.4か月、全産業は年間4.5か月から4.7か月です。」——未逐字核实；人事院 2026 年调查民间 4.72 个月量级佐证，无题目考查。**不计问题**。
3. P7 框架盒法语 gloss「Structure : merci de … avant … .」——`merci de` 字面欠准，仅小字提示，无题目考查。**不计问题**。
4. P3「あなたは？」栏「書いて送ってください」（无顿号）vs P2/P5「書いて、送ってください」——皆合语法，无题目考查。**不计问题**。

## 8. 工作目录与证据 / 本轮未改动

- 本轮工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fr-round4/`——`gates-fr.log`、`run-gates-r4.sh`、`verify-fill.py`、`ex-audit-r4-fr.json/.txt`、`freeze-diff-r4-fr.json`、`p8-extract-r4-fr.json`、`p8-compare-r4-fr.json`、`p8-compare-self-r4-fr.json`、`occlusion-r4-fr.json`、`ja-fr-lines-r4-fr.txt`、`print/web-r4-fr-*.txt`（三模式）、`boxtitle-r4-fr/`、`spill-r4-fr/`、`p1-r4.png` / `p7-r4.png`（目检渲染）。`freeze-out-r4-fr/`（freeze baseline 重建副本）已清理。
- 本轮未修改任何源码、SVG、PDF、KIT 或 text.md（本报告除外）；未 commit、未 push、未跑 lint、未碰 render 锁。另记：
  - 门禁首跑误用 `sh` 起 `run-gates-r4.sh`，死于 `${PIPESTATUS[0]}`（bash-only 语法）——仅 ex_audit 一步跑完即停；改 `bash` 重起后全程 RC=0。
  - 门禁重跑期间 pt-round2 / es-round5 / en-round4 等他轮门禁亦在并发跑；本轮未抢锁、未杀任何进程。
