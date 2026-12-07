# 校对报告 round2 — 2026-w50-ja-ru（日语→俄语，fill-sync 后复核）

- 校对员：W50 ja-ru round2（独立于 sync builder）
- 校对时间：2026-12-06 UTC 约 17:15–18:00
- 结论：**定稿。零 blocking 问题。**
- 校对范围：fill-sync 后三产物 + 源码 + 8 张 SVG + 8 张卡面（重点复看 fill 改动的 P1/P3/P4/P5/P7），对照 core-ja 与 SYNC-LOG 的 ja-ru 节；门禁独立重跑；150 题全量重推；5 个 fill 槽事实逐一对外源 fresh 核验。

## 1. 基线 SHA 核对（与 SYNC-LOG ja-ru 节逐位一致）

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `Lucerna-VOL7-JA-RU.pdf` | `57014af40ecaa9da3a33bfa9a0c2d9c30fdeca5bcb8b793c94491a44d879f44b` | 19,910,256 B |
| web `Lucerna-VOL7-JA-RU-web.pdf` | `778f9b5e13640c81ca2fb0d1121f7b7b12693a25d1c8cb6b542b076a3495309d` | 2,478,964 B |
| `2026-w50-ja-ru.text.md` | `55908895a22ff32fea69a67e025fdbfc72f7730e20dc46dab862cd4ae582ae65` | 62,258 B，6242 行 |

门禁重跑（freeze baseline 内含 run.py）后三产物 SHA 逐位不变，渲染确定性成立。KIT §3 已更新为新 SHA（§5 有 9 处 fill-sync 记录）。

## 2. Fill 核验（10 串，slots 1–5）

`verify-fill.py ru` 独立重跑：problems=0。10 串在源码 / SVG / print PDF raw / .text.md 四处全在；旧 fill 空白（`大賞は、___ です` 等 5 串 + 4 条旧 TO-FILL 桥）全无残留。

| 槽 | 内容 | 核验 |
|---|---|---|
| 1 流行語大賞 | 大賞『りくりゅう』；トップテン 9 语 | 对外源核验：Infoseek/NEWSjp/东スポ/bestcalendar 均报大賞『りくりゅう』、12月1日（火）14时东京會舘、top10 逐字一致（あかり、信じてるからな / AI暴走 / 言語化 / 酷暑日 / 消費税1％ / 好きすぎて滅！ / ちいかわ（現象） / ナフサ / ボンボンドロップシール（ボンドロ）） |
| 2 三省堂新語 | ベスト10：ギュられる、ドパる、フレネミー、マイクロアグレッション、重だるい、フィジカルAI、予後、トクリュウ、お盆玉、宮都 | 对外源核验：Real Sound / ORICON / マピオン确认 1–10 位顺序逐字一致（7位 予後、8位 トクリュウ亦确认）；12月1日夜7时、涩谷东京カルチャーカルチャー |
| 3 M-1準決勝 | 決勝 9組：ジョックロック、ヤーレンズ、豪快キャプテン、空前メテオ、しんみ、ダンビラムーチョ、ミキ、真空ジェシカ、アインシュタイン | 对外源核验：日刊スポーツ/ORICON/スポーツ報知逐字一致（含发表顺序）；12,663组史上最多、31组準決勝、NEW PIER HALL、決勝 12月20日 18:30、敗者復活 15:00、賞金1000万円 |
| 4 J1第18節 | 10 场比分全串；FC東京 1-0 川崎F 首位 | 对外源核验：マイナビ/footballchannel/footlivescores 10 场比分逐字一致；12月4–6日 |
| 5 FNS歌謡祭第1夜 | 桑田佳祐『神々の襷』『人誑し』、スピッツ『見知らぬ糸』、Mrs. GREEN APPLE『GOOD DAY』『本と彗星』、M!LK『ザッツ！超常』、モナキ『ほんまやで☆なんでやねん☆しらんけど』 | 对外源核验：natalie/モデルプレス/THE FIRST TIMES 确认前 5 组曲目逐字一致；第1夜 12月2日（水）18:30–23:18、第2夜 12月9日 18:30–21:54、18:30–19:00 关东ローカル。モナキ曲名未在检索片段中出现、亦无反证（见 §8 观察） |

星期核对（`date -d`，Asia/Tokyo）：12月1日火曜、12月3日木曜、12月9日水曜、12月10日木曜、12月14日月曜、12月20日日曜、12月31日木曜——与版面一致。

## 3. 未填项（预期存在，非缺陷）

- TO-FILL 恰好 2 处（源码 grep）：content12.py:1（slot 6 国家公务员冬奖平均支给额，`.text.md:650`）、content56.py:1（M-1 敗者復活，`.text.md:2392`）。两处桥句措辞与 core 一致。
- 源码其余 `___` 76 处均为练习填空；唯一正文 `___` 是 content12.py:173 slot 6 句「金額は、___ 円です」，预期未填。

## 4. Fixes-survived（SYNC-LOG：ru pre-sync diff 为 fill-only，无 edition fix 需保留）

- grep 从头复核：P7 B1 bridge gloss（`流行語 … 新語 … ノミネート` / 俄译桥）在 content7.py 与 p7 SVG 中均为 0 命中——fill 删除已贯彻，非丢失 fix。
- 旧 round1 修法残留：`Билет, который выигрывает при угаданных числах`、`Со словом «明日» используют будущее время.`、`Структура: … до того как … , пожалуйста.` 三版源码均为 0 命中。
- P7 footer 间隙从头实测：预告框 rect y=2424.1 h=160 → 框底 2584.1；页脚 y=2624；净空 **39.9px**，与修法声称一致。卡面目检：框与页脚间空白清晰，页脚全行可读。
- P3 `あなたは？` 框：框底 1566.45，分隔线 1568，净空 1.55px（与 round1 一致，无重叠）；卡面目检框与线分离。

## 5. 门禁（独立重跑，`scratch-ja-ru-round2/run-gates-round2.sh`，全绿）

`== ALL GATES round2-ru DONE 2026-12-06T17:38:19Z`，无 GATE FAILED：

- ex_audit TOTAL 150（A2 48 / B1 75 / B2 27；题型 填空 50 / 单选 51 / 配对 12 / 造句 8 / 正误 11 / 完形 13 / 翻译 4 / 写作 1）
- freeze baseline 8/8 SVG 逐字节一致；freeze diff vs core CJK 18（U+3000 ×10、語 ×1、ま ×1、す ×1、ノ/ミ/ネ/ー/ト ×1）/ Latin 47——与 SYNC-LOG 逐字一致，全部由 fill 解释（P8 Latin 41 为俄语答案层对新 fill 内容的译文）
- p8 extract 150/150；compare vs core CLEAN，keydiff [137–140]（与 round1 相同，母语翻译题俄语句答案）；self CLEAN
- occlusion 0 flags；checks.py BARE 2（与 sync 一致）、KINSOKU 0、P6 chart rects 在位；bandscan OK；sweep 0 flags；wrap-check R4 0 remaining；lines 1206
- pdf-check print=web 逐页（total 27279）；P8 spans 1434，min 9.975pt，0 below 9.75；boxtitle 0 DEFECT（55 titles / 674 lines）；spill 0 SPILL（36 boxes / 190 OBSERVE）
- verify_fanout ru problems=0
- pdftotext 3 modes print=web 逐字节一致（57785 / 107929 / 56770，与 SYNC-LOG 一致）
- run.py：TOTAL 150，zero FLOW OVERFLOW / HEAD TOO WIDE（freeze baseline 内含）

## 6. 练习重推（150 题全量）

- 注册表 150 条逐条读过；33 条 fill-adjacent 题逐条对正文 + 对外源重推，全部一致：Q3（7时）、Q5（31组）、Q9（C 夜7时）、Q29（第2夜 12月9日）、Q30（司会 相葉雅紀/井上清華）、Q34（第55回）、Q38/Q39、Q60（J1第19節 10场 = 3+7）、Q64（×，赛季 2027-06-06 终了）、Q65/Q66/Q69/Q70/Q72/Q75/Q76（M-1 日期/组数/奖金）、Q94/Q96、Q106（辞書）、Q114/Q115/Q116/Q119（星期：12月2日水、12月3日木、12月9日水、12月13日日）、Q122、Q126（31组 vs 9组干扰项）、Q130/Q134/Q135、Q138（FNS 12月9日晚）、Q140（J1 赛季 2027年6月6日终了）。
- Q137–140 与 P8 答案一致（round1 已验：137 12月10日、138 12月9日晚、139 11月5日、140 2027年6月6日）；Q150 开放题标记与核心对应。
- 其余 117 题：键与 round1  spot-check 结论一致，fill 未触及任何练习键（无练习以 fill 新词为答案）。

## 7. 目检（fill 改动页卡面逐张看过）

- P1：大賞标题『りくりゅう』、top10 段、ベスト10 框、J1 简讯全在位，无溢出、无遮挡；页脚清晰。
- P3：第1夜填句完整，无溢出；`あなたは？` 框与分隔线分离；练习区干净。
- P4：J1 第18節 10 场比分通栏段完整，无溢出；练习区干净。
- P5：M-1 9组填句完整；TO-FILL 敗者復活桥在位（预期）；「M-1の数字」框 12,663 / 31 / 9 一致；无溢出。
- P7：B1 段ベスト10 完整；bridge gloss 已删；预告框与页脚间隙清晰（§4）；练习 105–108 干净。
- P2/P6/P8：fill 未改动，round1 目检结论沿用；门禁几何全绿。

## 8. 观察（非 blocking，不构成问题）

- Q32（紅白の放送はいつですか，键 A 12月31日）：12月31日未出现在 P3 正文段中（core 亦同，属 core 共有的出题设计；答案本身正确——紅白恒为 12月31日，2026年为木曜，与 it-fix 句「12月31日（木よう日）に放送されます」一致；同页 Q40 造句题给出该句）。留待协调员决定是否在后续轮次补入正文，本轮不定稿阻断。
- FNS 第1夜モナキ曲名『ほんまやで☆なんでやねん☆しらんけど』：检索片段确认モナキ出演第1夜，但未逐字确认该曲名；无反证。留观察。
- Q139 模范译文略写（round1 §8 已记）：`Номинации: 5 ноября.`，事实正确，沿用 round1 结论。
- P3 `あなたは？` 框底净空仅 1.55px（round1 §8 已记）：实测无重叠，俄语译文再 lengthen 时需复查。

## 9. 其他核对

- 无跨语种串词（sweep 0 flags；无 `Ver página` / `Zie pagina` 残留）；无 TODO/FIXME；ABSTRACT 为俄语一段，与本期一致（提及流行語大賞/FNS/M-1/紅葉/冬奖/年賀状）。
- 红线遵守：未改源码、未重渲染（门禁 freeze baseline 的 run.py 重建为工具内含步骤，产物 SHA 逐位不变）、未 commit/push、未跑 lint --write、未碰推循环/stash/核心/其他版；ja-zh-tw sync agent 并行运行中，未干预。
- 本报告外的工作产物存于 `scratch-ja-ru-round2/`（门禁日志 `gates-ru.log`、各 gate JSON/txt、run-gates-round2.sh、verify-fill.py 副本）。

## 结论

**ja-ru 定稿。** 阻塞问题 0 条；观察 4 条（§8，非 blocking，其中 2 条为 round1 已有观察的沿用）。
