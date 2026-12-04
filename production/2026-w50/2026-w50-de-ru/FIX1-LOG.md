# FIX1-LOG — 2026-W50 de-ru (round2 R2-1 + R2-2 + 残留扫描补译)

- 版：`2026-w50-de-ru`（德语 × 俄语），VOL.7，刊期 2026-12-07–2026-12-13
- 修复员：de-ru fix1，2026-12-02 07:15–07:42 UTC
- 依据：`proofread-round2.md`（R2-1、R2-2）；追加指令：de-nl/de-ja round2 报告（残留扫描方法与同位置串表）；SOP 全文（本地版 commit 1462daca）
- 范围：只改 R2-1、R2-2 与残留扫描补译串；F-2（不成立）、T-1/T-2（不阻塞）、core ABSTRACT 不动
- **修完不等于定稿**：按 SOP §8.4，须另派 round3 从头全量校对，一整轮零问题方可定稿。本日志不是定稿结论。

## 1. 修复清单

### R2-1 — P7「SÄTZE DER WOCHE」8 条 gloss 译成俄语（`content7.py:114–123`，`phrases` 第二元）

对照 W50 de-fr/en/es/it 四版同位置译文逐条翻译；引句与页码标注 `Seite N · A2/B1/B2` 不动。

| # | 德语原文 | 俄语译文 |
|---|---|---|
| 1 | Der Sonntag, an dem die dritte Kerze brennt. | Воскресенье, когда горит третья свеча. |
| 2 | Advent, Chanukka und Lucia feiern Licht. | Адвент, Ханука и Люсия празднуют свет. |
| 3 | Advent heißt: Jemand kommt. | Адвент означает: кто-то придёт. |
| 4 | Das Ticket wird teurer: 66,80 Euro statt 63 Euro. | Билет дорожает: 66,80 евро вместо 63 евро. |
| 5 | Wrapped ist persönlich — und trotzdem teilen es alle. | Wrapped — это личное, и всё же им делятся все. |
| 6 | Nur die besten zwei Teams kommen weiter. | Дальше проходят только две лучшие команды. |
| 7 | 560,92 ist nicht der Beschluss. | 560,92 — это не решение. |
| 8 | Politik und Märkte — der Dezember kann beides. | Политика и рынки — декабрь может и то, и другое. |

译名与本版既有译法一致：`Люсия`（content34.py:52）、`свеча`（content12.py 桥接注）、`Beschluss = решение`（content56.py:162 词表）。

### R2-2 — P4 手球句恢复核心原文（`content34.py:150`）

- 改前（本版）：`… gegen Serbien (18 Uhr) — die Ergebnisse stehen noch aus.`
- 改后（核心原文，core-de `.text.md:427` 核实）：`… gegen Serbien (18 Uhr) — die Ergebnisse erscheinen in VOL.8.`
- 按协调员裁定执行：目标语正文冻结是硬规则，不接受版级改写；句本身为真不是改写的理由。本修复只改这一句，同页赛程注（`… stehen noch aus — sie erscheinen in VOL.8.`）与 DFB 句、Hochfilzen 句不动。
- 核实：改后 `.text.md` 全文 `die Ergebnisse stehen noch aus` 为 0 处。

## 2. 残留扫描（追加指令）

**方法**：与 de-nl round2 相同——`tools/freeze.py diff`（core-de SVG vs 本版 SVG）+ 残留扫描脚本（复用 `scratch-de-nl-round2-cont/residual_scan.py`）：取 fr/en/es/it 四版 freeze diff 的 removed 串交集，减去本版 removed 串，余下即“四版已译走、本版仍保留”的德语串；逐项核对源码与四版 `content*.py` 后裁定。扫描输入：新 SVG（R2-1/R2-2 修复后重建）的 freeze diff（`freeze-diff-ru-fix1b.json`）。

**结果：补译 12 串**（R2-1 的 8 条 gloss 已修，不在残留之列；扫描时已不再出现）。

| # | 位置 | 源码 | 德语原文 | 俄语译文 |
|---|---|---|---|---|
| R-1 | P1「DAS WORT DER WOCHE」释义 | `content12.py:110` | Das Licht: hell und warm, gegen die Dunkelheit. Drei Feste feiern es in dieser Woche. | Das Licht: светлый и тёплый, против темноты. Три праздника отмечают его на этой неделе. |
| R-2 | P2「UND SIE?」邀约 | `content12.py:204` | Und Sie? Haben Sie ein Deutschlandticket? Kündigen Sie — oder bleiben Sie? Was suchen Sie als Geschenk? Schreiben Sie zwei Sätze auf Deutsch! | А вы? У вас есть Deutschlandticket? Вы отмените подписку — или останетесь? Что вы ищете в подарок? Напишите два предложения по-немецки! |
| R-3 | P3「UND SIE?」邀约 | `content34.py:65` | Und Sie? Welches Lichterfest feiern Sie? Advent, Chanukka oder Lucia? Schreiben Sie zwei Sätze auf Deutsch! | А вы? Какой праздник света вы отмечаете? Адвент, Хануку или Люсию? Напишите два предложения по-немецки! |
| R-4 | P4「UND SIE?」邀约 | `content34.py:162` | Und Sie? Hoffenheim oder Bayern? Wer gewinnt das Topspiel am Sonntag? Schreiben Sie zwei Sätze auf Deutsch! | А вы? Hoffenheim или Bayern? Кто выиграет главный матч в воскресенье? Напишите два предложения по-немецки! |
| R-5 | P5「UND SIE?」邀约 | `content56.py:56` | Und Sie? Wer ist Ihr Top-Künstler 2026? Was steht auf Ihrer Top-5-Liste? Schreiben Sie zwei Sätze auf Deutsch! | А вы? Кто ваш самый слушаемый артист 2026 года? Что входит в ваш топ-5? Напишите два предложения по-немецки! |
| R-6 | P7 页首说明句 | `content7.py:15` | Alles auf dieser Seite steht auf Deutsch: Lektionen, Beispiele, Übungen und die Leserbriefe. Die Erklärungen sind kurz und einfach — sie gehören zum Leseniveau der Spalte. | Всё на этой странице на немецком языке: уроки, примеры, упражнения и письма читателей. Пояснения короткие и простые — они соответствуют уровню своей рубрики. |
| R-7 | P7「FEHLERKLINIK」注释 1 | `content7.py` clinic[0] | Das Verb steht an zweiter Stelle — auch wenn das Subjekt nicht am Satzanfang steht. | Глагол стоит на втором месте — даже если подлежащее не в начале предложения. |
| R-8 | P7「FEHLERKLINIK」注释 2 | `content7.py` clinic[1] | sinken (intransitiv) — senken (transitiv): Der Preis sinkt. Der Staat senkt den Preis. | sinken (непереходный) — senken (переходный): цена падает. Государство снижает цену. |
| R-9 | P7「FEHLERKLINIK」注释 3 | `content7.py` clinic[2] | Der Advent ist maskulin, nicht neutrum. Aber: das Adventswochenende. | Der Advent — мужского рода, а не среднего. Но: das Adventswochenende. |
| R-10 | P7「FEHLERKLINIK」注释 4 | `content7.py` clinic[3] | die Steuer (Singular) — die Steuern (Plural): Einzahl und Mehrzahl nicht mischen. | die Steuer (единственное число) — die Steuern (множественное число): не смешивайте единственное и множественное число. |
| R-11 | P7「LESERBRIEFE」无来信说明 | `content7.py:87` | Bis Redaktionsschluss sind keine echten Briefe oder Texte eingegangen — sie erscheinen in VOL.8. | К моменту сдачи номера настоящих писем и текстов не поступило — они появятся в VOL.8. |
| R-12 | P7「NOCH EIN WORT」 | `content7.py:106` | «das Licht» (Seite 1): hell und warm, gegen die Dunkelheit. Drei Feste feiern es in dieser Woche. | «das Licht» (Страница 1): светлый и тёплый, против темноты. Три праздника отмечают его. |

**译法说明**：

- R-5 的 `самый слушаемый артист` 沿用本版 P5 词表既有译法（`der Top-Künstler — самый слушаемый артист`，content56.py:41）；队名 Hoffenheim/Bayern、Deutschlandticket、Das Licht 与四版一样保留原文作专名。
- R-12 初版译文（`…Три праздника отмечают его на этой неделе.`）为 4 行，`spill_sweep.py` 报 1 SPILL（P7 NOCH EIN WORT 框，`неделе` 溢出框底 15.33px）；遂缩短为上表版本（3 行，与德语原文行数相同，`wrap()` 实测），重渲染后 spill 复测 0 SPILL。P1 释义（R-1）保留完整句，不受此限。
- R-7–R-10 的诊所注释：round2 §3 曾称其为“核心设计”而排除；但四版 `content7.py` 直接核对证实 fr/en/es/it 全部译成读者语（de-fr：`Le verbe est en deuxième position…`；de-en：`The verb comes second…`），且 de-nl/de-ja round2 均将其列为同类漏译，故按追加指令一并补译。P7 三栏课程正文、例句、FALSCH/RICHTIG 句对、读者来信例文、邀稿句、`IN DER NÄCHSTEN AUSGABE` 段仍为德语（四版均保留，核心层，不动）。

**扫描排除项（逐项核实，未改）**：

- P4 手球句两片段（`die Ergebnisse erscheinen in VOL.8.`、`Die besten zwei Teams jeder Gruppe`）：扫描误报。两串均为德语核心正文（R2-2 恢复后与核心逐字相同）；四版 freeze diff 之所以“删掉”它们，只因四版手球句仍为 `stehen noch aus`、段落换行不同导致行片段对不上。de-fr P4 SVG 核实：该句片段在四版中因换行不存在，属行切分伪影，非讲解层残留。
- P1 刊头 gloss（de-ja #1，`WÖCHENTLICH AUF DEUTSCH` 无读者语 gloss）：本版不适用——de-ru 刊头已有俄语行 `НЕМЕЦКИЙ ЕЖЕНЕДЕЛЬНИК　VOL.7　ТРЕТЬЕ ВОСКРЕСЕНЬЕ АДВЕНТА И ТРИ ПРАЗДНИКА СВЕТА`（content12.py:18）。
- P7 导语首句 `Diese Seite gehört der Sprache: …`（content7.py:14）：四版（de-fr/de-en 核实）均保留德语，属核心层，不动。

**复扫**：全部 21 处改动落盘并重建 SVG 后，残留扫描重跑——除上述 2 个 P4 误报片段外，0 残留（`residual-scan-b.txt`）。源码 grep 核实：12 条德语旧串在 `content*.py` 中 0 残留。

## 3. 重渲染

- `run.py`：rc=0，**zero FLOW OVERFLOW / TOO WIDE**，TOTAL 150（`run-fix1c.log`；R2-1/R2-2 初版 `run-fix1.log` 同样 0 溢出/150 题）。
- 渲染锁：token `de-ru-fix1-2026-12-02T07:18:51Z`；等待 07:18:51–07:25:55（其间持锁者 pt-ru-fix1、zh-cn-render-de、it-fanout-A）；取锁 07:25:55，内存 1636–2075 MB（每步 ≥500 MB 门）；串行渲染 `render_serial.py` 8 页 + PDF 合并 + `webpdf.py`，07:37:54 完成；锁于 07:42:27 释放（读 `owner.txt` 验明本人 token 后删除；锁目录本身未动；无他人锁被删，无 stale 处理）。
- 两次渲染：第一次（R2-1/R2-2 + 12 残留）因 NOCH EIN WORT 溢出 1 SPILL 而作废，第二次为最终产物（R-12 缩短版）。中间件 `freeze-baseline-ru-fix1`（31M）已清，`tmp/` 为空。

## 4. 新产物（三产物 SHA-256）

| 产物 | 尺寸 | SHA-256 |
|---|---|---|
| Print PDF `Die-Lucerna-VOL7-de-ru.pdf` | 14,403,856 B | `0af62163451a0f9d5285e679bd767cce5bbf8ade94b6c96af6cd2023c43f7f8a` |
| Web PDF `Die-Lucerna-VOL7-de-ru-web.pdf` | 1,786,587 B（< 7 MB） | `412dc2e503d16a71d1896e2230ce999de1d438aa18b7efda1fb024de60b7482c` |
| `.text.md` `2026-w50-de-ru.text.md` | 50,490 B，1185 行 | `8e7f1a254fa1921ebdc3e43633fb292f30338d1e107ef90d76836f8752703a74` |

旧产物（round2 核对）：print `f0c7c2c0…eb3d513`（14,342,127 B）、web `ebe7511b…55e5d`（1,764,486 B）、`.text.md` `822675bc…a8c762`（49,450 B）——均已被替换。
SVG 哈希（16 位前缀）：p1 `0dd84151d98a86b8`、p2 `eae21665d8063c87`、p3 `89b804e600e79362`、p4 `90d7a37c82b66c1d`、p5 `da5567bcc6bffb70`、p6 `a4762eeea77f19fd`、p7 `be7b495a807123a0`、p8 `72988ca22d0ed1ed`。Cards 8 张共 8,879,746 B。
`.text.md` 抽查：8 条俄语 gloss（行 949–991）、R-1（行 135）、R-6（行 861）、R-11（行 933）、R-12（行 941）、诊所注释（行 1007 起）、4× `А вы?`、手球恢复句（行 427）均在位。

## 5. 机械门禁（最终产物，全量重跑，日志 `hidden_files/w50/scratch-de-ru-fix1/gates-fix1.log`）

| 门禁 | 结果 |
|---|---|
| `run.py` | rc=0，zero FLOW OVERFLOW / TOO WIDE，TOTAL 150 |
| `freeze.py baseline` | **8/8 SVGs byte-identical**，rc=0；核心 SVG 运行前后哈希不变 |
| `freeze.py diff`（core-de vs 本版） | rc=0；added CJK 3（仅 U+3000）；added Latin 201（讲解层俄译，含新增俄语串的行切分） |
| `p8.py extract` | 150/150，set 1–150 全数 |
| `p8.py compare` | **CLEAN**：missing=[] extra_count=0 uncertain=[] keydiff=[] |
| `occlusion_audit.py` | 自检 OK（6 类 planted 全触发，clean 对照静默）；**0 flags** |
| `boxtitle_check.py` | 26 titles，482 body lines，**0 DEFECT，0 OBSERVE，0 marginal** |
| `spill_sweep.py` | 32 boxes，99 candidates，**0 SPILL，99 OBSERVE**（初版 1 SPILL 已修，见 §2 R-12） |
| `sweep_text_overflow_de.py` | **0 flags**（right>1890 或 y>2690 或 left<0） |
| print/web 文字层 | pdftotext 各 **52,116 字节，逐字节一致**；8 页，1462.5×2025 pt |
| P8 最小字号（PyMuPDF，双 PDF） | **9.75pt**，恰在 §1.1 下限（≥9.75pt） |
| `.text.md` 重导出（`export_de.py`） | 50,490 B，150 exercises，591 recorded strings |

## 6. 未动项

- F-2（Wrapped 口径）：round2 已裁决不成立，不动。
- T-1（P8 字号低于阶梯）、T-2（P1 无首字下沉）：继承模板偏差，不阻塞，不动。
- core-de ABSTRACT「555.94 亿欧元」10 倍错：核心填数轮事项，本版 ABSTRACT 正确（`555,94 миллиарда евро`），不动。
- 未 commit、未 push、未跑 `node lint.mjs --write`、未手改 index.json、未碰其他周或其他版。

## 7. 下一步

按 SOP §8.4，协调员另派 round3 从头全量校对；一整轮零问题方可定稿。
