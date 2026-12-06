# 校对报告 Round 2 — 2026-w50-it-nl

**结论：未定稿**

版：`production/2026-w50/2026-w50-it-nl/`（目标语 it，读者母语 nl；刊期 2026-12-07–2026-12-13，VOL.7）。
校对员：round2（2026-12-05 10:32 UTC 派出）。独立全量校对一整轮：全文重读、150 题逐题重推、外部事实新鲜核实、日期星期全核、8 卡逐版目检、共享门禁全部独立重跑。
核对产物（与任务所给 SHA 逐字节一致，见末节）：print `La-Lucerna-VOL7-it-nl.pdf`（12,071,124 B，sha256 `5a44eb26d775032cf196088a4ee9db1eb5e20b8c3a4bd70a29d0deb7e16340cb`）、web `La-Lucerna-VOL7-it-nl-web.pdf`（1,071,758 B，sha256 `bc0236492e5a9b866c6bf48311b1860fe989d32dca45c1f8c8a3f0acb3215a24`）、`.text.md`（44,971 B，1323 行，sha256 `f24a23eb3f06bf0e63db2f71a34bfd10424c9777e4444007da0fa79cefbb52ac`）——均为 it-sync-B fix9+fix10 同步后产物。

## 问题清单（只报告、不修）

### R2-1 — P5 E TU 框指令句未译成荷兰语（本版唯一问题，阻断定稿）

- 版面印（P5 `E TU? EN JIJ?` 框，卡片目检确认）：`E tu? Quale giovane cantante ti piace di più? Scrivi due frasi in italiano.`
- 问题：后半句指令 `Scrivi due frasi in italiano.` 仍是意大利语；同版 P2/P3/P4 的同类指令句均已译成荷兰语（P2 `Schrijf twee zinnen in het Italiaans en stuur ze naar de redactie: …`、P3 同式、P4 `Schrijf twee zinnen in het Italiaans.`）。同一栏目四处，三处译、一处不译，属 fanout 漏译。
- 根因已定位（只查、不改）：共享 `map_it.py` 的 nl 段只有 3 条 etvous 译文（第 469–471 行：P2/P3/P4），P5 这条无 nl 条目；pt 段有对应条目（第 263 行 `Escreve duas frases em italiano.`），故 pt 版已译、nl 版回退意大利原文。`content56.py:48` 源码句与核心一致，核心无错。
- 修复方向（供协调员派 fix）：map 补 nl 条目 `"E tu? Quale giovane cantante ti piace di più? Scrivi due frasi in italiano.": "E tu? Quale giovane cantante ti piace di più? Schrijf twee zinnen in het Italiaans."`，重渲染后整轮重校。提问句本身（`E tu? Quale giovane cantante…`）为冻结意大利语题面，保持不动，只译指令句。
- 附带提示（不在本版核对范围，未展开核实）：ru 段（第 675–677 行）同样只有 3 条 etvous 译文、缺 P5 这条，it-ru 版可能印同一处意大利语原文，请协调员顺查。

### 已撤回的疑点 — Gubbio 18.20（本轮初查存疑，一手来源核实后确认无误，不构成问题）

- 本轮初查时 holiday.it 等二手来源称“两树 17:30 同时点亮”，一度疑 18.20 有误；随后查到一手来源后撤回：
  - **Comune di Gubbio 官方公告 2026-11-27《Accensione dell'Albero, ecco tutti gli orari del 7 dicembre》**（comune.gubbio.pg.it）：16.45 开场、17.15 演出、17.50 第一次梵蒂冈连线、**18.20 第二次连线即两树点灯时刻**（`Ore 18.20 - Secondo collegamento con il Vaticano, in occasione del momento delle accensioni degli Alberi`）。Bebe Vio Grandis 点灯。
  - 梵蒂冈城国政府公告（vaticanstate.va）：圣彼得广场仪式 17:30 **开始**，当晚与 Gubbio 直播连线同时点灯——17:30 是仪式开始时间，不是按按钮时刻；holiday.it 把仪式开始时间当成了点灯时刻。
  - 纸面自洽：`i due alberi si accendono insieme`（两树一起点亮）与 18.20 并不矛盾——两树同在 18:20 第二次连线时点亮。
- 结论：**18.20 正确**，三处（正文、LO SAPEVI?、GUBBIO 宽框标题）均无误；round1 的 17:30 主张被一手来源推翻。01:50 协调员裁定（18.20 正确）成立。

## fix9+fix10 同步验证（六处全在位，三层一致）

| 改动 | SVG（提取文本计） | .text.md | print 文字层 |
|---|---|---|---|
| P2 presepe 句 `In molte piazze c'è anche il presepe, con le statuine e le luci.` | ×1 | ×1 | ×1 |
| P4 `— due pareggi senza gol.` | ×1 | ×1 | ×1 |
| P4 `La Roma, seconda a due punti, sogna la rimonta sulla Lazio capolista.` | ×1 | ×1 | ×1 |
| P4 `Domenica 6 dicembre, a Belfast, l'Italia scopre il girone di Euro 2028: i dettagli sono a pagina 1.` | ×1 | ×1 | ×1 |
| P6 `Ogni misura deve avere la sua copertura: i soldi per pagarla devono essere già previsti.` | ×1 | ×1 | ×1 |
| Q18 题干 `Noi ___ (andare) al mercatino di Bolzano.`（键 `andiamo` 不变） | ×1 | ×1 | ×1 |

- 旧裸题干 `Noi ___ al mercatino di Bolzano.` 全版 ×0；`è 6ª con 9,214` ×1、`7ª` ×0；`18.20` ×3、`17.30` ×0（可见文本；SVG 原始文件内有一处 `17.30` 命中在图片 base64 数据中，非可见文字，已排除）。
- 核心 build 16 指纹与 KIT 所载一致（未动核心）：print `0b566ad7…` 12,066,379 B、web `719354c1…` 1,067,157 B、text `90914e84…` 44,032 B / 1658 行（本轮实测核对）。

## 门禁独立重跑（本轮，`scratch-it-nl-round2/`）

| 门禁 | 结果 |
|---|---|
| freeze baseline（自复现） | rc=0，**8/8 SVG byte-identical**；8 个 SVG sha256 与 KIT/SYNC-LOG 所列逐一一致（p2 `9a73ef05…`、p4 `805e5c24…`、p6 `72b7fca7…`，其余 5 张与 fix1 后相同） |
| freeze diff（核心 build 16 SVG vs 本版） | rc=0；新增 CJK 36 字，全为 U+3000（家具分隔符）；新增 Latin 串 372 条，均为荷兰语讲解层（工具按 CJK 版口径标 unexpected，属口径标注）；核心修正串 added/removed `17.30`/`7ª`/`18.20`/`6ª` 均为 0 |
| p8 extract | **150/150** noted |
| p8 compare vs 核心 | **CLEAN**，missing=[]，extra=[]，keydiff=[150]（Q150 注解改向，信息性，与 build 11 同） |
| occlusion_audit | 自检 OK（6 类 planted 全触发）；**0 flags** |
| boxtitle_check | **0 DEFECT**，24 titles，209 body lines |
| spill_sweep | **0 SPILL**，29 boxes，64 candidates，64 OBSERVE |
| sweep_it_B（溢出扫查） | **0 flags** |
| 冻结裁决 adjudicate_it_B.py | **PASS**（注：首跑 rc=1 仅因我漏拷 `map_it.py`/`apply_fanout_it.py` 到本轮 scratch 目录，补拷后 rc=0 PASS；非版面问题） |
| 印/网文字层 | 各 8 页，PyMuPDF 逐页 sort 文本相同；pdftotext 各 **45,762 B，逐字节相同**（另 `-layout` 两版亦已由同步 B 轮验过，本轮未重跑） |
| P8 最小字号（印 + 网） | **9.75pt**（keys-zone 与整页最小值同，恰为 SOP §1.1 下限，与核心同） |
| .text.md RISPOSTE | distinct 150，missing=[]，extra=[]；题干编号 1–150 连续无缺重 |

## 全文精读与 150 题逐题重推

- 意大利语正文逐版精读：拼写、重音、性数配合、变位、标点无问题；荷兰语讲解层逐项对照正文，无漏译、无错译（注释的词均真实出现在正文里）——除 R2-1 一处指令句外。
- 150 题逐题对照题面、原文、图表重推：**全部键正确**。抽查要点：Q18 `andiamo`、Q19 `accendiamo`、Q40 `ha aperto`、Q41 `è andata`、Q42 `portava`、Q43 `si è chiusa`、Q56 `più` / Q57 `meno` / Q58 `più bella` / Q59 `meglio`、Q62 `sono arrivati`、Q76 `vedremo` / Q77 `ci sarà` / Q78 `canteranno` / Q79 `durerà`、Q85 `35−33=2`、Q86 `33+32=65`、Q93–96 congiuntivo（cambi/voti/trovi/decida）、Q101–112（giocherà/vedremo/vincerà/vedrò/porti/vinca/sia/cambierebbero/leggeremmo/avessi/resterei）、Q133–136 Riordina 句、Q137–140 改错（`Il sorteggio`/`le ferie`/`Domenica`/`avessi`）、Q150 范文逐字计数 **91 词**（在 80–100 范围内）。
- 编号连续 1–150 无缺重；目录（P1 IN QUESTO NUMERO）与跨版引用、页码、级别徽章均与正文一致；P7「本周金句」8 条全部摘自本期正文（P1/P2/P3/P4/P5/P6 各有出处）；P7 诊所四条星期纠错（1 日星期二、13 日星期日）正确。
- 日期星期逐项核对（`date -d`，Europe/Rome）：2026-11-23 一、11-27 五、11-29 日、11-30 一、12-01 二、12-02 三、12-03 四、12-04 五、12-05 六、12-06 日、12-07 一、12-08 二、12-09 三、12-10 四、12-11 五、12-12 六、12-13 日、12-14 一、12-16 三、12-18 五、2027-01-07 四、2027-01-10 日、2027-02-16 二、2027-02-20 六、2027-11-22 一、2027-11-28 日——版内全部星期表述与之相符。

## 事实外部新鲜核实（本轮新核实 + 沿用 round1 已核实项复核）

- **UEFA 赛季排名 6ª（核实无误）**：Football Italia《Italy cut gap in race for extra Champions League spot》：「Italy remain sixth」；赛季表 England 10.500、Portugal 9.900、Belgium 9.600、Germany 9.571、Türkiye 9.500、**Italy 9.214**、Spain 9.125（Kicker 11 月 26 日 23:59 表，多源一致）。框题 `L'Italia insegue il quinto posto`（追第 5 名土耳其）与第 6 名自洽。
- **Gubbio 18.20（核实无误，见上“已撤回的疑点”）**：Comune di Gubbio 官方节目单 18.20 为点灯时刻。
- **意甲第 15 轮赛程（本轮新核实，10 场全对）**：tuttomercatoweb 15ª giornata：Udinese–Frosinone 11/12 20.45、Cagliari–Venezia 12/12 15.00、Lecce–Sassuolo 18.00、Como–Bologna 20.45、Lazio–Roma 13/12 12.30、Inter–Torino 15.00、Parma–Fiorentina 18.00、Napoli–Milan 20.45、Atalanta–Genoa 14/12 18.30、Juventus–Monza 20.45——与 P4 赛程表逐场一致。
- **TotoFestival（本轮新核实，round1 未能核实）**：All Music Italia 11 月 30 日更新：`quasi 16.000 schedine`，Emma 30,7%、Alfa 22,8%、Jalisse 22,5%（另 Tananai 22,2%、The Kolors 20,4%）；多源一致。Q69 键 Emma 正确。
- **BookCity 2027（本轮新核实，round1 未能核实）**：官方闭幕通稿：`BookCity Milano dà appuntamento alla prossima edizione, che si terrà dal 22 al 28 novembre 2027`；537 场为官方口径（策划场 537 + 城市/省场，官方总数 1,360 场）。
- **《I Swear》12 月 9 日上映（本轮新核实，round1 未查）**：多源一致（Fandango 发行，Kirk Jones，12 月 9 日周三）。
- **停课 14 区（复核，round1 存疑项已解决）**：edunews24《Le 14 regioni che chiudono il 7 dicembre e le 7 che restano aperte》所列 14 停课 + 7 开课名单与本版逐字相同；round1 的“13”源于部分汇总漏计 Bolzano 自治省（Bolzano 12 月 7–8 日停课，见教育部汇总表）。Basilicata 是否停课在各来源间有分歧（教育部汇总表 + edunews24 称开课；spaggiari + orizzonteinsegnanti 指南称停课），本版取教育部汇总表口径，有据可依，不构成已证实错误，仅列备查。
- **沿用 round1 已核实无误的要点**（本轮抽查复核无矛盾）：Euro 2028 抽签（12 月 6 日周日 18:00 贝尔法斯特、54 队、12 组、意大利第一档避开 11 队）；意甲第 13 轮积分（Lazio 35 / Roma 33 / Inter 32 / Como 29 / Milan 27 / Frosinone 23 / Juventus 21）与 8 场结果逐项加算吻合；欧冠第 5 轮后排名（Como 第 3 12 分、Inter 第 12 9 分、Roma 第 25 5 分、Napoli 第 28 4 分）；La Scala《Otello》12 月 7 日 18:00、Chung/Michieletto/Jagde/Buratto/Salsi、1976 年同剧首度电视直播；Santa Lucia（锡拉库萨 12 月 13 日周日、10:30 弥撒、15:00 银像出堂、1599 年银像、cuccìa 与 arancine、北方夜送礼）；Sarà Sanremo（12 月 11 日周五 21:30、Rai 1、6 位决赛选手及曲名、音乐委员会定胜负、无 televoto、Sanremo 2027 为 2 月 16–20 日）；预算案（DPB 10 月 15 日、2027 增长 +0,8%、赤字 3,4%、10 月 28 日通过、约 260 亿、157 条、修正案 6,558 件、Irpef 33% 档至 55,000 欧元、forfettario 100,000 欧元、卫生基金 146,3 亿）；圣诞集市（Bolzano 112 间、11 月 27 日起；Trento 11 月 20 日、Aosta 11 月 21 日、Verona 11 月 20 日、Milano Duomo 与 Roma Navona 12 月 1 日）；Torino Film Festival 第 44 届、11 月 24 日–12 月 2 日；Coppa Italia 16 强对阵与日期、单场定胜负、平局直进点球；Avengers: Doomsday 与 Dune – Parte Tre 均 12 月 16 日周三意大利上映；圣诞假期多数地区 12 月 23 日起、2027 年 1 月 7 日周四返校（Sicilia 例外 1 月 8 日）。

未独立核实（非错误，仅列备查）：「约 700 件 segnalati」修正案（委员会程序细节，未逐项核实）；Q69 之外的 TotoFestival 第 4–5 名（Tananai 22,2%、The Kolors 20,4%，本轮已顺带核实，见上）。

## 8 卡逐版目检（cards/ P1–P8 PNG，1950×2700）

- P1：版面干净，无溢出/重叠；`IL GIRONE (TO-FILL)` 为核心原有占位；头条、热搜榜、目录、快讯、Quiz Lampo 完整；页脚 `Pagina 1 van 8` 正常。
- P2：Gubbio 三处 `18.20` 在位（正文、LO SAPEVI?、页底通栏标题），presepe 句在位，Q18 题干 `Noi ___ (andare) al mercatino di Bolzano.` 在位；Zajicek 图 + 出处；无溢出。
- P3：干净，无溢出；Verdi 图 + 出处；Torino TO-FILL 为核心原有占位；Q46 单独居第 4 栏顶（分栏落点，非缺陷）。
- P4：三处 fix9 补入均在位（pareggi / rimonta / girone）、Nota 盒完整、classifica + 15 轮赛程表 + 练习区完整；配对指引短版 `Koppel woorden` 无压字；无溢出。
- P5：Sanremo 六进一、Mina 图 + 出处正常；E TU 框印意大利语指令句（即 R2-1，版式本身无溢出）；无溢出。
- P6：copertura 句在位、UEFA 框 `è 6ª con 9,214 punti` 在框内、图表 + 练习区完整；无溢出。
- P7：三级语言点、ERRORI TIPICI、LA PAROLA、读者来信、下期预告均正常；Manzoni 图 + 出处；无溢出。
- P8：150 题题面 + 全部答案与简析完整（45/134 键为意大利语原键，Q150 范文 91 词）；Vermeer 图 + 出处；页脚正常；无溢出。

## 已裁定接受（不构成问题）

- **38 条动词范式注解原样留意大利语**（P8 答案简析，round1 已裁定，与 it-pt 先例一致；其余 112 条简析均为荷兰语，无漏译）。
- **TO-FILL 7 处**（5 项，核心 KIT 披露的印前填数项，非本版缺陷）。
- **P8 最小字号 9.75pt**：恰为 SOP §1.1 下限，与核心同值，接受。
- **ABSTRACT.txt**：荷兰语单行，无 ASCII 双引号，内容与本期主题一致。
- **停课 Basilicata 口径**：见事实节，本版取教育部汇总表口径，有据可依。

## 三产物 SHA 核对（本轮实测，与任务所给一致）

| 产物 | 字节 | SHA-256 | 核对 |
|---|---|---|---|
| print `La-Lucerna-VOL7-it-nl.pdf` | 12,071,124 | `5a44eb26d775032cf196088a4ee9db1eb5e20b8c3a4bd70a29d0deb7e16340cb` | ✓ 一致 |
| web `La-Lucerna-VOL7-it-nl-web.pdf` | 1,071,758 | `bc0236492e5a9b866c6bf48311b1860fe989d32dca45c1f8c8a3f0acb3215a24` | ✓ 一致 |
| `2026-w50-it-nl.text.md` | 44,971（1323 行） | `f24a23eb3f06bf0e63db2f71a34bfd10424c9777e4444007da0fa79cefbb52ac` | ✓ 一致 |

## 报告与门禁存档

- 本报告：`production/2026-w50/2026-w50-it-nl/proofread-round2.md`
- 门禁重跑日志：`hidden_files/w50/scratch-it-nl-round2/`（`gates-round2-rerun.log`、`gates-nl.json`、`pdf-gates-round2.log`、`pdf-gates-nl.json`、`freeze-baseline-nl.log`、`freeze-diff-nl.json/.log`、`p8-extract-nl.json/.log`、`p8-compare-nl.json/.log`、`occlusion-nl.json/.log`、`boxtitle-nl/`、`boxtitle-nl.log`、`spill-nl/`、`spill-nl.log`、`sweep-nl.log`、`adjudicate-nl.log`、`print.txt`、`web.txt`、`core-vs-nl-text.diff`、`run_gates_round2.py`、`run_pdf_gates_round2.py`）
- 本轮只读 + 写报告/日志，未改任何产品文件，未渲染（未取渲染锁），未跑 insert.py，未 commit，未 push，未跑 lint --write，未手改 index.json，未动其他周。
