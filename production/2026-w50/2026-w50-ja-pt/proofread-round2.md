# 校对报告 round2 — 2026-w50-ja-pt（日语→葡萄牙语，fill-sync 后重校）

- 校对员：W50 ja-pt round2（独立于 sync builder）
- 校对时间：2026-12-06（UTC 约 12:36–13:30）
- 结论：**FINAL — 0 issues。定稿。**
- 校对范围：fill-sync 后三产物（print PDF / web PDF / .text.md）+ 8 张 SVG + 8 张卡面全量独立复核，对照已填数核心 core-ja；5 个填数槽事实用新鲜来源重验；150 题全部重推。
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-pt-round2/`（门禁日志 `gates-pt.log`、freeze diff `freeze-diff-round2-pt.json`、题核 `ex-audit-round2-pt.json` 均存于此）

## 0. 基线 SHA（与 SYNC-LOG 的 ja-pt 节逐位一致，未变）

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `Lucerna-VOL7-JA-PT.pdf` | `6d2b1d06b4563ac2d47b790b4a1c58acafbc2d85a73615d123cb9af96a4ae9b0` | 19,825,190 B |
| web `Lucerna-VOL7-JA-PT-web.pdf` | `63b7121c118e66b84777d7361f2150a75849479c2a2bacd00a54cfa1091f6ac9` | 2,395,773 B |
| `2026-w50-ja-pt.text.md` | `203974d44e8d9d7c4a0d73deec3b0d9eb2222237ed4ac78eeac21179087b97c4` | 53,813 B，3997 行 |

（`wc -l` 读 3996 系末行无换行符所致；字节数与 SHA 与 SYNC-LOG 一致。）

## 1. 填数验证（5 槽，10 串，5 层全在位）

`verify-fill.py pt` 独立重跑：**problems=0**。10 串在源码 / SVG / print PDF 原始文本 / web PDF / .text.md 五层全在位；旧填空（`大賞は、___ です` 等 5 串 + 4 条旧 TO-FILL 桥）源码 0 命中；与 core-ja 逐串比对，文件分布完全一致（P1 大赏 1 处、三省堂 2 处、FNS 1 处、M-1 1 处、J1 brief 1 处、J1 strip 1 处）。

新鲜来源逐槽核实（2026-12-06 检索）：

- **Slot 1 流行語大賞**：大賞『りくりゅう』、トップテン 9 语（あかり、信じてるからな／AI暴走／言語化／酷暑日／消費税1％／好きすぎて滅！／ちいかわ（現象）／ナフサ／ボンボンドロップシール（ボンドロ））与自由国民社第 43 回官方发布逐字一致；12月1日（火）午後2時、東京會舘、ノミネート30語・11月5日发表均一致。（来源：Infoseek/日テレ、note R編集部、kyodonewsprwire 汐塾）
- **Slot 2 三省堂新語2026**：ベスト10（ギュられる、ドパる、フレネミー、マイクロアグレッション、重だるい、フィジカルAI、予後、トクリュウ、お盆玉、宮都）顺序与三省堂官方发布逐字一致；12月1日（火）夜7時、渋谷一致。（来源：kyodonewsprwire 汐塾、Real Sound、NEWSjp）
- **Slot 3 M-1準決勝**：決勝 9 組（ジョックロック、ヤーレンズ、豪快キャプテン、空前メテオ、しんみ、ダンビラムーチョ、ミキ、真空ジェシカ、アインシュタイン）集合与日刊スポーツ／ORICON／サンスポ一致；12,663組、準決勝31組、NEW PIER HALL、決勝12月20日18時30分、敗者復活戦15時均一致。
- **Slot 4 J1第18節**：10 场比分（FC東京1-0川崎F、千葉3-2鹿島、浦和0-0名古屋、東京V1-0京都、C大阪1-1水戸、長崎2-2清水、広島0-1神戸、G大阪0-0横浜FM、柏1-0福岡、町田1-1岡山）与 J 联赛官方 + マイナビ逐场一致；FC東京首位一致。
- **Slot 5 FNS歌謡祭第1夜**：桑田佳祐『神々の襷』『人誑し』、スピッツ『見知らぬ糸』、Mrs. GREEN APPLE『GOOD DAY』『本と彗星』、M!LK『ザッツ！超常』、モナキ『ほんまやで☆なんでやねん☆しらんけど』与 12月2日官方 timetable（natalie／ORICON／モデルプレス）逐项一致；第1夜 12月2日（水）18:30～、第2夜 12月9日一致。
- 星期核验（`date -d`，Asia/Tokyo）：12月1日火、12月2日水、12月3日木、12月4日金、12月9日水、12月10日木、12月14日月、12月20日日——与正文全部一致。

## 2. 未填槽（预期存在，非缺陷）

TO-FILL 恰好 2 处，源码 / SVG / print PDF 文本 / .text.md 计数一致：

1. Slot 6 国家公务员冬奖平均额（`content12.py:174`，P2 正文 `金額は、___ 円です` + 桥）；无任何练习依赖该未填数值。
2. M-1 敗者復活 1 組（`content56.py:20`，P5 桥，12月20日败者复活战后填）。

## 3. 修复存活（从头 grep 复核，非抄 SYNC-LOG）

- 填前备份 `backups/pt/` 与现源码逐文件 diff：content12 10 行、content34 5 行、content56 4 行、content7 3 行、content8 0 行——**全部是 5 槽填数 + P7 B1 删除**，无版别修复丢失，pre-sync diff 确为 fill-only。
- §4 门禁修复三处在源码 / SVG / print PDF 原始文本 / .text.md 四层全在位，旧串 0 命中：`Em números`（非 `A semana em números`）、P7 框题 `Estrutura`（非 `Estrutura da semana`）、P2 宝くじ释义 `Paga se acertares os números`（单行，非旧长串）；巴西拼写 `prêmio` 4 处、`prémio` 0 处。
- **P7 B1 删除已贯通**：`content7.py:34` 与 core-ja:34 逐字一致（ベスト10 列表）；旧句「『ノミネート』は、候補に選ばれることです。30語がノミネートされました。」与 gloss 桥「流行語 palavra da moda　新語 palavra nova　ノミネート nomeado」源码 0 命中。Q107（『ノミネート』とは？键 A）未 orphan——定义仍在 P1 Nota（`ノミネート 候補に選ばれること — ser escolhido como candidato`）。
- FIX1（GP 2 战合计）存活：源码 `2戦の合計点` 2 处（content56:155、content8:80）、`6戦`/`6场` 0 处；渲染层中该串被字体分段拆成 `— 2` + `戦の合計点` 两个相邻 `<text>` 元素（P6 卡面与 P8 答案 143 肉眼确认在位），故纯字符串 grep 读不到——属渲染分段，非缺失。

## 4. 150 题全部重推（独立于门禁）

`ex_audit.py` 对 pt 与 core 各跑一次并逐题比对：

- 总数 150（A2 48 / B1 75 / B2 27；页分布 10/18/18/18/18/18/12/38），题号 1–150 连续无缺重，与核心一致。
- 题干（body）150/150 与核心逐字一致；键仅 5 处不同，全部预期：137–140 为母语翻译题答案（葡语句 vs 中文句，事实相同）、150 为开放题标记语言（`(tarefa aberta — texto modelo abaixo)` vs （开放题，范文如下））。题型标签差异仅为语言名（completar/escolha múltipla 等 vs 中文名）。
- 填数相关题键逐题对正文重验：Q1–10（P1）、Q29–46（P3）、Q47–64（P4，含 Q51 `NHK杯で、`限定语在位、键 A；Q60 J1第19節 3+7=10 键 B）、Q65–82（P5，含 Q79 决赛 9 组、Q82 败者复活 15 时）、Q105–108（P7 B1）、Q137–140——全部一致。
- P8 印刷答案与源码键比对：`p8.py compare` vs 核心 CLEAN（keydiff [137–140] 预期）、自比对 CLEAN；P8 抽取 150/150；P8 卡面 150 条答案逐区在位，Q150 范文 175 字与 run.py 计数一致。

## 5. 机械门禁（独立重跑，全绿）

`run-gates.sh` 改写输出目录后独立重跑（`gates-pt.log`）：除最后一项因脚本路径 sed  slip 报 RC=2 外其余全部 RC=0；随后补跑 `verify-fill.py pt`（problems=0）。**重跑日志与 sync agent 的 `gates-pt.log` 除时间戳与该项外逐行一致**（diff 验证）。

- ex_audit TOTAL 150；freeze baseline 8/8 SVG 逐字节一致；freeze diff vs 填数后核心 CJK 17 / Latin 417（见 §6）；p8 extract 150/150，compare vs 核心 CLEAN keydiff [137–140]，self CLEAN；occlusion 0 flags（阳性对照自检通过）；checks.py BARE 2（8 条家具句，KINSOKU 0）；bandscan OK；sweep 0 flags；wrap-check R4 0 remaining（28/28；MCQ 注册表 26+48）；lines 1207；pdf-check print=web 逐页（total 28197），P8 spans 785，min 9.975pt，0 below 9.75；boxtitle 0 DEFECT（44 titles / 527 lines）；spill 0 SPILL（36 boxes / 125 OBSERVE）；verify_fanout pt problems=0；pdftotext 三模式 print=web 逐字节一致（51567 / 104352 / 50586）；verify-fill problems=0。
- run.py：TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE（sync 渲染记录；本轮未重渲染，只读门禁）。

## 6. Freeze diff 裁定

独立重算与 sync 的 `freeze-diff-sync-pt.json` 逐项一致：核心 CJK 总量 13313 → 本版 10845（减少部分全为中文讲解层）；新增 CJK 17 字 = U+3000 ×9（页脚/刊头全角分隔符与日文栏目名残留）+ 語 ×1（P1 `流行語`，葡文注引用的日文词）+ ま/す ×1（P7 `ます` 形引用）+ ノ/ミ/ネ/ー/ト ×1（P8 答案 143/104 保留日文 headword `ノミネート`，与 W49 出版版做法一致）。Latin 新增 417 = 葡文讲解层 + 家具。**无新增中文讲解残留，无不可解释项。**

## 7. 目检（8 张卡面逐张看过）

p1-hyoushi / p2-kurashi / p3-bunka / p4-supotsu / p5-wakamono / p6-fukayomi / p7-kotoba / p8-tesuto 全部通过：无溢出、无遮挡、无错位、页脚清晰可读。重点：

- P1 大赏标题『りくりゅう』、トップテン 10 语、三省堂ベスト10、J1 简讯、`Em números` 框题全部入框；P1 练习 Q7–10 在位。
- P2 slot-6 空白与 TO-FILL 桥在位（预期）；宝くじ词条 `Paga se acertares os números` 单行在框内。
- P3 FNS 第1夜填数段落无溢出；Q29–46 在位。
- P4 J1 第18節 10 场结果两行收纳无溢出；GP 图表与 NHK杯结果框在位；Q60（10 試合）与正文一致。
- P5 M-1 9 组填数段落无溢出；TO-FILL 败者复活桥在位（预期）；Q79/Q82 在位。
- P6 图表矩形在位；`シリーズポイント — 2戦の合計点` 在位；Q84/Q93/Q98–100 与正文一致。
- P7 B1 栏为ベスト10 列表（删除已贯通）；`今週のフレーム Estrutura` 框题入框；来週预告框底与页脚净空如 round1（39.9px）；页脚 `Texto em japonês　Explicações em português` 清晰。
- P8 答案 1–150 全部在位，行距均匀，字号无过小；页脚 `Página 8 de 8` 在位。

## 8. 其他核对

- ABSTRACT.txt：葡萄牙语单行，246 字节，无 ASCII 双引号，内容与本期一致（流行語大賞、FNS、GP 决赛、M-1 準決勝、紅葉、冬奖、年賀状、150 题、A2–B2）。
- 无跨语种串词（`Zie pagina` / `См. стр` / TODO / FIXME / 旧修复串在源码与 .text.md 均为 0 命中）；web PDF 2,395,773 B（< 7 MB），带文字层。
- 红线遵守：未改源码、未重渲染、未 commit/push、未跑 lint --write、未碰推循环/stash/核心/其他版；渲染锁未取用（本轮无渲染需求）。ja-zh-tw sync agent 未受干扰。

## 9. 观察（非 blocking，沿用 round1 §6）

- Q139 模范译文为略写 `Nomeações: 5 de novembro.`，未展开「流行語」限定与「发表されました」被动。事实（11月5日）正确，同型略写亦见于已过校对的 ja-fr / ja-es 版；题注 `Compare com a pág. 1` 指向 P1 全文语境。留待协调员决定是否在后续轮次统一改写为完整句，本轮不构成定稿阻断。

## 结论

**ja-pt FINAL。阻塞问题 0 条；观察 1 条（§9，非 blocking）。** 填数 5 槽事实新鲜核实全对、10 串五层全在位；修复无一丢失；150 题重推与核心仅预期 4+1 处不同；全部机械门禁独立重跑全绿；freeze diff 17 字全部可解释；8 页卡面目检通过。
