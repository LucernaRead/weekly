# 独立校对 Round 1 — 2026-w50-it-ja（目标语 it × 读者母语 ja）

- 校对员：独立校对员，第 1 轮（怀疑视角，不采信旧结论）
- 校对时间：2026-12-04 20:28 EST – 2026-12-05 02:10 UTC（校对时点：2026-12-05 01:28 UTC 起）
- 校对对象：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-it-ja/`（2026-12-02 19:21 渲染产物；核心 `core-it/` build 13，round6 未定稿）
- 依据：SOP.md §8 全量校对；版内 WEEKLY-KIT.md；brief-coordinator.md；协调员 2026-12-04 裁定（P6 UEFA 排名 7ª、P2 Gubbio 18.20）
- 纪律：未改任何生产文件，未渲染，未跑 lint，未做 git 操作，未碰其他版/其他周。只写本报告。

## 结论：未定稿（NOT FINAL）

**问题共 5 项：1 项重大事实错误 + 1 项门禁失败 + 3 项日语讲解层缺陷。** 按 SOP §8.4，须改源码 → 整期重渲染 → 从头再做一轮全量校对，直到一整轮零问题才算定稿。

| # | 级别 | 位置 | 问题 |
|---|---|---|---|
| R1-1 | 重大 | P6 UEFA 框 | 印的是 `6ª`，应为 `7ª`（赛季系数表赛后：意大利 9,214 分第 7） |
| R1-2 | 门禁失败 | 核心 freeze baseline | 7/8，不是 8/8：核心 p2 源码与成品 SVG 不一致（源码 18.20 / 成品 17.30） |
| R1-3 | 次要 | P8 答案 117–119 | 答案简析无日语，只有意大利语原文（其余 147 题均有日语） |
| R1-4 | 次要 | P4 E TU? 栏 | 无日语译文（其余三处 E TU? 均有） |
| R1-5 | 次要 | P7 LA PAROLA 日语注 | 「日曜日の夜に決まる」时态错：抽签已在 12 月 6 日结束，应为「決まった」 |

Gubbio 点灯 18.20：**核实正确，无问题**（版内 3 处均为 18.20，17.30 零残留）。

## 问题清单（逐项带证据）

### R1-1（重大）— P6 UEFA 排名句印错：`6ª` 应为 `7ª`

- 版内印刷（SVG p6、print/web PDF 第 6 页、.text.md 三处一致）：`Nel ranking stagionale l'Italia è 6ª con 9,214 punti.`
- 正确值：`Nel ranking stagionale l'Italia è 7ª con 9,214 punti.`（分数 9,214 本身正确，不动）
- 独立新鲜核实（2026-12-05 01:28 UTC 现查，非旧结论）：tips.gg 赛季系数实时表（2026-11-28 更新）26/27 赛季列：英格兰 10.708、葡萄牙 9.900、比利时 9.725、德国 9.571、土耳其 9.500、西班牙 9.281、意大利 9.214 → 意大利第 7。所谓「第 6」的表（Kicker / Football Italia「Italy remain sixth」，英格兰 10.500、葡萄牙 9.900、比利时 9.600、德国 9.571、土耳其 9.500、意大利 9.214、西班牙 9.125）是 11 月 26 日 23:59 的赛前快照，已被赛后表取代。协调员裁定一致。
- 影响面：仅此一句；P6 练习 83–88 考的是 Serie A 图表，不引用 UEFA 框，答案键不受影响；框题 `L'Italia insegue il quinto posto`（追赶第 5）与第 7 亦相容，无需改动。
- 同步状态（只报告，不改）：本版源码 `content56.py:184` 在 2026-12-05 01:26 UTC 时点已是 `7ª`（渲染 19:21 之后被改回，未重渲染）；核心源码 `content56.py:183` 同样已是 `7ª`（2026-12-05 01:23 UTC 改动）。即**源码已对、成品仍错**，修复 = 重渲染即可，无需再改源码。核心层待同步修（本版只报告）。
- 旁证：freeze diff（核心 SVG vs 本版 SVG）的 added-Latin 清单中，唯一一条核心正文级差异正是 `Nel ranking stagionale l'Italia è 6ª con 9,214 punti.`（其余 248 条均为讲解层引用/家具，见门禁节）。

### R1-2（门禁失败）— freeze.py baseline 7/8：核心源码与核心成品 p2 不一致

- 本轮独立重跑：`freeze.py baseline` 7/8，`p2-vita.svg` DIFF——源码重跑得 `dddac2c6…`（build 11 的 p2），成品核心 SVG 为 `2b704ea8…`（build 13）。
- 原因（实测）：核心源码 `content12.py` 现为 `18.20` ×3（2026-12-02 18:36 UTC 改回），而核心成品 SVG p2 与核心 text.md 仍为 build 13 态 `17.30` ×3（2026-12-02 15:58–16:01 渲染）。即核心源码已被改回正确值，但未重渲染，源码与成品脱节。其余 7 页 8/8 一致；核心成品自完整性校验通过（重跑未改动成品 SVG）。
- 定性：这是**核心层**的待重渲染问题，不是本版 fan-out 的错；但任务门禁要求 baseline 8/8，本轮实测为 7/8，门禁未通过。本版 Gubbio 印 18.20 与已修正的核心源码一致，是对的（见下「点名核查」）。

### R1-3（次要）— P8 答案附录 117–119 无日语简析

- 附录中 117/118/119 三条只有意大利语句子，CJK 字符数 0（邻条 116 为 13、120 为 11）：
  - `117. A — Il mercatino del Duomo apre il 1º dicembre`
  - `118. B — La finale di Sanremo Giovani è l'11 dicembre`
  - `119. A — Gli emendamenti alla manovra sono circa 6.558`
- 其余 147 题答案均有日语简析。P8 卡片目检已 visually 确认（右栏 117–119 三行纯意大利语）。系从 it×it 核心原样携带（核心读者为意大利人时正确），fan-out 时漏译。修复：在讲解层补日语句（例：117「ドゥオーモの市場は12月1日に開く」等），答案键 A/B/A 不动。

### R1-4（次要）— P4 E TU? 栏无日语译文

- P4 卡片：`E TU?　あなたは？` 栏只有意大利语 `E tu? Quale partita guardi domenica 13 dicembre? Scrivi due frasi in italiano.`，无日语句。
- 对照：P2 / P3 / P5 三处 E TU? 栏均有日语译文（P2「無原罪の御宿りの連休には何をする？…」、P3「今年はどんなオペラや映画を見た？…」、P5「どの若手歌手が一番好き？…」）。核心 P4 E TU 本身只有意大利语（核心读者意大利人），fan-out 漏译。修复：补一句日语（例：「12月13日日曜日はどの試合を見る？イタリア語で2文書いてください。」）。

### R1-5（次要）— P7 LA PAROLA 日语注时态错

- P7 卡片 LA PAROLA 栏：`girone = 組。日曜日の夜に決まる。1ページを見なさい。`
- 抽签是 2026 年 12 月 6 日（周日）18:00，已在刊期（12 月 7–13 日）之前结束；P1 同词日语注正确写了过去时「日曜日夜6時、ベルファストでイタリアの組が決まった」，P7 A2 栏意大利语例句也正确用了过去时「Domenica abbiamo saputo il girone」。P7 注「決まる」（未定）与之矛盾。修复：改为「決まった」。

## 点名核查（协调员裁定）

- **P6 UEFA 排名：版内印 `6ª` → 有问题（R1-1）。** 应为 `7ª`，证据见 R1-1（tips.gg 赛后赛季表独立核实 + 协调员裁定一致）。
- **P2 Gubbio 点灯：版内印 `18.20` ×3，`17.30` ×0 → 正确，无问题。** 独立新鲜核实：preghiere.ai 引 2026-11-27 更新的官方节目单——16.45  piazza Quaranta Martiri 开场、17.15 表演、17.50 第一次梵蒂冈连线、**18.20 第二次连线时点灯**；Comune di Gubbio 官网（comune.gubbio.pg.it，2026-12-01）确认仪式 16.45 开始、当晚与梵蒂冈直播连线。版内三处（正文、LO SAPEVI?、GUBBIO 宽栏）均为 18.20，卡片目检确认。

## 门禁逐项结果（全部本轮独立重跑，Python 一律 tools/venv/bin/python；scratch：本版 `scratch-it-ja-round1/`，TMPDIR 指向该目录）

| 门禁 | 结果 |
|---|---|
| freeze.py baseline（核心自复现） | **7/8，未通过（R1-2）**：仅 p2 DIFF（源码重跑 `dddac2c6…` vs 成品 `2b704ea8…`）；其余 7 页 byte-identical；成品完整性校验通过。freeze build-copy 已按惯例删，只留日志 |
| freeze.py diff（核心 SVG vs 本版 SVG） | rc=0；新增 CJK 3325 字（日语讲解层），新增 Latin 串 249；其中核心正文级差异仅 1 条（R1-1 的 6ª 排名句），其余均为讲解层引用/家具；删除串均为意大利语讲解层（Nota、题干说明、FRASI 意大利语注、家具），无正文丢失 |
| p8.py extract（本版 P8 SVG） | **150/150 noted**（1–150 全集） |
| p8.py compare vs 核心 | **CLEAN**，missing=[]，extra=0，keydiff=[150]（Q150 注解改向，信息性，与既往轮次同） |
| occlusion_audit.py | 自检 OK（6 类 planted 全触发，干净对照静默）；**0 flags** |
| boxtitle_check.py | **0 DEFECT**（24 titles，239 body lines，0 OBSERVE，0 marginal） |
| spill_sweep.py | **0 SPILL**（29 boxes，84 candidates，84 OBSERVE） |
| print/web 文字层 | 各 8 页；pdftotext 各 **47,518 B，逐字节相同**；PyMuPDF 逐页 8/8 相同（P1 4911 / P2 5006 / P3 4766 / P4 4497 / P5 3994 / P6 4799 / P7 4878 / P8 13492 B） |
| P8 最小字号 | print 与 web 均为 **9.75pt**（P8 spans 828，最小 9.75，恰为 SOP §1.1 下限） |
| .text.md 答案附录 | distinct **150**，missing=[]，extra=[]（附录区重计， ranged 行已按单号展开核对） |
| 练习总数/分布 | 150 题；页分布 {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}；级别 A2 47 / B1 70 / B2 33；P8 H 模型文 91 词（实数） |

## 三产物 SHA-256（实测，与 KIT 交付物节一致）

| 产物 | 字节 | SHA-256（前 8 位） | SHA-256 全值 |
|---|---|---|---|
| `La-Lucerna-VOL7-it-ja.pdf`（print） | 19,131,429 | `ce8e533b` | `ce8e533bc968298d20041feebcc102fbd6bc8a2f15f813da4b3660afc7c3f5d5` |
| `La-Lucerna-VOL7-it-ja-web.pdf`（web） | 1,483,169 | `d2cbbbd9` | `d2cbbbd9b38ef669e5e15bf72b3df6adf9e85ea90cbca0c6776f9b045053a278` |
| `2026-w50-it-ja.text.md` | 46,642（1329 行） | `741f440b` | `741f440bbfde812031d0a111d50086ed4a00fc486b6d345ec0c3ae4b90288ab4` |

注：本版源码 `content56.py:184` 在校对时点已是 `7ª`（2026-12-05 01:26 UTC 改动，渲染之后），故上述 SHA 对应的是印 `6ª` 的旧成品；重渲染后 SHA 必变，须刷新。

## 150 题逐题重推（答案键与 registry 逐项比对）

全文精读 .text.md 1329 行 + p8 compare CLEAN 交叉核对。全部 150 题逐题重推无误（题干、选项、图表算式、变位均与答案附录一致），包括：

- 匹配题：Q25–28（c/a/d/b）、Q52–55（d/a/c/b）、Q141–144（b/d/c/a）与附录一致；
- 图表算式：Q85 35−33=2（B）、Q86 33+32=65（A）；Q56 più / Q57 meno / Q58 più bella / Q59 meglio；
- 变位：Q40 ha aperto、Q41 è andata、Q42 portava、Q43 si è chiusa；Q60–64 ha vinto / ha segnato / sono arrivati / abbiamo guardato / ha pareggiato；Q76–79 vedremo / ci sarà / canteranno / durerà；Q93–96 cambi / voti / trovi / decida；Q101–103 giocherà / vedremo / vincerà；Q105–107 porti / vinca / sia；Q109–111 cambierebbero / leggeremmo / avessi；Q112 resterei（B）、Q104 vedrò（B）、Q108 vinca（B）；
- P8 综合卷 Q113–149：113 A（6）、114 B（testa）、115 A（35）、116 A（3–0）、117 A（1º）、118 B（11）、119 A（6.558）、120 B（8）；121 B、122 A、123 A、124 B、125 B、126 B、127 B、128 B；129 B、130 A、131 A、132 A；133–136 造句；137 Il sorteggio / 138 le ferie / 139 Domenica / 140 avessi；141–144 见上；145 A、146 A、147 B、148 A、149 A；150 作文（模型文 91 词，keydiff=[150] 仅注解措辞差异）。
- 意大利语正文：拼写/性数/变位/标点逐行精读无误。抽查要点：`il sorteggio` 阳性（P7 诊所已纠）、`le ferie` 阴性复数、`28º`（il Napoli）/ `12ª`（l'Inter）/ `25ª`（la Roma）性数正确、`Vince chi sceglie la commissione musicale` 宾语关系正确、`La 6ª giornata di Champions` 与排名句分属两事无混淆。
- 日语讲解层：逐项对照正文，注释词均真实出现在正文（`inedito` P5 正文/注各 1 处等）；除 R1-3/R1-4/R1-5 三项外，日语译文忠实、无新事实。FRASI 8 句引文与正文逐字一致，页码标注（Pagina 1/2/3/4/5/6）正确。
- 红线扫描：`Ucraina` 0、`Russia` 0、`Putin` 0、`guerra` 0；无国际政治；VOL 号仅 VOL.7（正刊）与 VOL.8（下期预告/读者来信承诺）。

## 日期星期表（TZ='Europe/Rome'，`date -d` 全量核对，全部正确）

| 日期 | 星期（实测） | 版内写法 | 结论 |
|---|---|---|---|
| 2026-11-23 | lunedì | lunedì 23 novembre（Monza–Fiorentina） | ✓ |
| 2026-11-27 / 28 / 29 | ven / sab / dom | dal 27 al 29 novembre（13ª giornata） | ✓ |
| 2026-11-29 | domenica | domenica 29 novembre（BookCity 闭幕） | ✓ |
| 2026-11-30 | lunedì | lunedì 30 novembre（Lecce–Atalanta、Cagliari–Milan） | ✓ |
| 2026-12-01 | martedì | martedì 1º dicembre（Duomo/Navona 开市；Inter–Genoa） | ✓ |
| 2026-12-02 | mercoledì | mercoledì 2 dicembre（Torino FF 闭幕；Como–Cremonese） | ✓ |
| 2026-12-03 | giovedì | giovedì 3 dicembre（Juventus–Sassuolo；manovra 首轮投票） | ✓ |
| 2026-12-04 | venerdì | venerdì 4 dicembre（Under 30 预演；manovra 投票） | ✓ |
| 2026-12-06 | domenica | domenica 6 dicembre（Euro 抽签 18:00，贝尔法斯特） | ✓ |
| 2026-12-07 | lunedì | lunedì 7 dicembre（Scala Prima 18:00；Sant'Ambrogio；Gubbio 点灯） | ✓ |
| 2026-12-08 | martedì | martedì 8 dicembre（Immacolata） | ✓ |
| 2026-12-09 | mercoledì | mercoledì 9 dicembre（manovra 复会；«I Swear» 上映） | ✓ |
| 2026-12-10 | giovedì | giovedì 10 dicembre（欧战：Juventus、Milan、Atalanta） | ✓ |
| 2026-12-11 | venerdì | venerdì 11 dicembre（«Sarà Sanremo» 21.30） | ✓ |
| 2026-12-12 | sabato | sabato 12 dicembre | ✓ |
| 2026-12-13 | domenica | domenica 13 dicembre（德比 12.30；Santa Lucia） | ✓ |
| 2026-12-14 | lunedì | lunedì 14 dicembre（15ª giornata 周一场次） | ✓ |
| 2026-12-16 | mercoledì | 16 dicembre（manovra 委员会收尾；Avengers/Dune 上映） | ✓（未注星期，日期对） |
| 2026-12-18 | venerdì | 18 dicembre（Aula） | ✓（未注星期，日期对） |
| 2026-12-30 / 31 | mer / gio | 30–31 dicembre（最终批准） | ✓（未注星期，日期对） |
| 2027-01-07 | giovedì | giovedì 7 gennaio 2027（返校） | ✓ |
| 2027-02-16 | martedì | 16–20 febbraio（Sanremo 2027，未注星期） | — |
| 1976-12-07 | martedì | 7 dicembre 1976（首届电视直播 Prima，未注星期） | — |

故意错误项（P7 ERRORI TIPICI 与 P8 E，正确标错）：「Lunedì 1º dicembre」错（1 日是周二）、「Sabato 13 dicembre」错（13 日是周日），两处均已纠正为 Martedì 1º / Domenica 13。✓

## 事实外部新鲜核实（2026-12-05 现查，不用旧结论）

- **UEFA 赛季系数**：见 R1-1（意大利第 7；9,214 分正确）。
- **Gubbio 18.20**：见点名核查（正确）。
- **Serie A 13ª giornata（8/10 场）**：全部核实——Venezia–Bologna 0–0、Frosinone–Parma 3–0、Torino–Lazio 1–2、Inter–Genoa 4–0、Udinese–Fiorentina 1–0、Sassuolo–Napoli 0–0、Roma–Monza 4–0、Como–Juventus 3–0；积分 Lazio 35 / Roma 33 / Inter 32 / Como 29 / Milan 27（赛 8 场时）/ Frosinone 23 / Juventus 21 与版内 classifica 盒一致。另：周一两场现已有结果（Lecce–Atalanta 1–2、Cagliari–Milan 0–1，11 月 30 日），属 TO-FILL 待填项；填数时 classifica 须同步更新（Milan 30 分升第 4、Como 29 分第 5）——填数轮注意，非本轮问题。
- **Monza–Fiorentina 3–0（12ª giornata，11 月 23 日）**：核实——Varela 45' 点球、51'、Robinson 59'，与版内一致。
- **UCL MD5**：Como–AEK 1–0、Man City–Napoli 2–2、Inter–Stoccarda 2–0、PSG–Roma 2–2；版内排名 Como 3º 12 分、Inter 12ª 9 分、Roma 25ª 5 分、Napoli 28º 4 分与既往核实一致。
- **Scala Prima**：2026 年 12 月 7 日 18:00《Otello》，Myung-Whun Chung 首任音乐总监首秀、Damiano Michieletto 首个 Prima 导演、Jagde/Buratto/Salsi 主演，Rai 1 17:45 起直播，Under-30 预演 12 月 4 日周五，1976 年 12 月 7 日首届电视直播 Prima 亦为《Otello》（Kleiber/Zeffirelli），Prima Diffusa 约 40 个地点——全部核实。
- **Santa Lucia（Siracusa）**：2026 官方节目单（11 月 20 日发布）：13 日周日 pontificale 10.30（Lomanto 总主教）、processione 15.00 出发，银像 1599 年 Pietro Rizzo——与版内一致。
- **Sarà Sanremo**：六位决赛选手及曲目全对（Florinda «Senza 'e te»、Petit «Sei tu»、Santamarea «Tutto questo mare dentro»、Lens «Che scemo»、Nausica e l'Inganno «Ancora»、Primogenito «Ho già le mie battaglie»）；2026 年 12 月 11 日周五 21.30、Rai 1、Teatro del Casinò，音乐委员会主席 Stefano De Martino 评选、无 televoto、胜者为第 24 位 Big、同晚公布其余 23 位 Big；Sanremo 2027 为 2 月 16–20 日 Teatro Ariston——全部核实。
- **Manovra**：约 26 亿、157 条、CdM 2026 年 10 月 28 日通过、11 月 17 日 18 时修正案截止约 6,600 件（版内「circa 6.558」在约数范围内）、Irpef 33% 档延至 55,000 欧元（第 9 条，仅 2027 年）、forfettario 100,000 欧元（待欧盟批准）、Fondo sanitario 146.3 亿（+3.4 亿）、DPB 10 月 15 日送布鲁塞尔——全部核实。
- **电影**：«I Swear» 意大利上映 12 月 9 日周三；«Avengers: Doomsday» 与 «Dune – Parte Tre» 意大利同日上映 12 月 16 日周三——与版内一致。
- **学校放假**：12 月 7 日停课 14 个实体（12 大区 + Trento/Bolzano 自治省）、其余 7 大区上课（Emilia-Romagna、Lazio、Lombardia、Marche、Sardegna、Toscana、Basilicata），14+7=21 个实体与意大利行政区划一致；圣诞假期 12 月 23 日起、2027 年 1 月 7 日周四返校——星期已核对。

## TO-FILL 登记（只登记，不填数；共 7 处印刷标记、5 项）

1. Euro 2028 抽签分组（P1 `IL GIRONE (TO-FILL)` 栏头 + 段落）——抽签 12 月 6 日周日 18:00，贝尔法斯特。
2. Serie A 第 13 轮周一 30 日场次（P4 段落 + classifica 盒注）——Lecce–Atalanta 18:30、Cagliari–Milan 20:45。（现已有公开结果，见上节，供填数轮用。）
3. Coppa Italia 16 强结果（P4 段落）——Inter–Genoa（12 月 1 日）、Como–Cremonese（12 月 2 日）、Juventus–Sassuolo（12 月 3 日）。
4. Torino Film Festival 获奖者（P3 段落）——闭幕 12 月 2 日，三项竞赛。
5. Sarà Sanremo 优胜者 + 23 Big（P5 段落）——12 月 11 日周五晚 Rai 1。

（另：P7 读者来信栏为编辑部示例，已按核心披露句译出日语说明；无真实来信到达，绝不虚构。VOL.8 承诺：最佳来信 + 最佳 P8 作文。）

## 8 卡目检记录（cards/ P1–P8 PNG 逐张看过）

| 页 | 目检结果 |
|---|---|
| P1 Prima | 无溢出/重叠/压字。刊头、横幅、头条、ADESSO TU 1–6、LA SETTIMANA、IN QUESTO NUMERO、LA PAROLA（日语注「決まった」在位）、球场图+图注、IN BREVE、QUIZ LAMPO 7–10、页脚「1 ページ（全 8 ページ）」均正常 |
| P2 Vita | 无溢出/重叠/压字。Gubbio 宽栏「Lunedì 7 dicembre, ore 18.20」在位；LO SAPEVI?「7 dicembre, ore 18.20」在位；Zajicek 图+出处；E TU? 日语译文在位；练习 A–D 11–28 完整。观察（非问题，核心原样携带）：「E a scuola? Lunedì 7 dicembre le」一行悬于第 1 栏底，句在第 2 栏续完，Gubbio 宽栏隔于其间——与核心卡片逐字相同，KIT 已披露 |
| P3 Cultura | 无溢出/重叠/压字。Verdi 肖像+出处、IL PROGRAMMA、E TU? 日语译文、练习 A–D 29–46 完整。观察：D 组 44–45 在第 3 栏、46 在第 4 栏顶——核心版式，无重叠 |
| P4 Sport | 无溢出/重叠/压字。classifica 盒 7 行完整、15ª giornata 赛程表完整、练习 A–D 47–64 完整。**确认 R1-4：E TU? 栏无日语译文**（其余三处均有） |
| P5 Giovani | 无溢出/重叠/压字。Mina 1960 图+出处、IL PIANO DELLA SETTIMANA、I GIOVANI IN NUMERI、E TU? 日语译文、练习 A–D 65–82 完整（Q82 在第 4 栏顶） |
| P6 Approfondimento | 无溢出/重叠/压字。manovra 时间轴、图表 7 条柱（35/33/32/29/27/23/21）、练习 A–D 83–100 完整。**确认 R1-1：UEFA 框印「Nel ranking stagionale l'Italia è 6ª con 9,214 punti.」**。观察：第 2 栏 Nota 框与图表之间留白较大——空白，非缺陷 |
| P7 Lingua | 无溢出/重叠/压字。A2/B1/B2 三栏、Manzoni 图+出处、ERRORI TIPICI 4 条、LA PAROLA、LETTERE（编辑部示例+日语披露）、FRASI 8 句（页码标注正确）、LA PROSSIMA SETTIMANA（VOL.8）均正常。**确认 R1-5：LA PAROLA 日语注「日曜日の夜に決まる」** |
| P8 Valutazione | 无溢出/重叠/压字。A–H 113–150、模型文（91 词）、Vermeer 图+出处、RISPOSTE 附录 1–150 完整，答案区末行在页脚之上。**确认 R1-3：附录 117–119 三行纯意大利语、无日语** |

## 后续（供协调员）

1. 核心层：重渲染 core-it（源码已是 18.20 / 7ª），使 freeze baseline 回到 8/8，刷新核心成品 SHA（现 build 13：print `40b3c785…`、web `a268a620…`、text `e178e712…`）。
2. 本版：从已修正的源码（`content56.py:184` 为 `7ª`）重渲染 + 补 R1-3/R1-4/R1-5 三处日语讲解层，然后**另派独立校对员从头做一轮全量校对**（SOP §8.4；本轮报告不得复用为定稿依据）。
3. 填数轮（TO-FILL 5 项）仍待各事件后进行；MD13 周一场次填数时 classifica 盒须同步更新（Milan 30 分第 4、Como 29 分第 5）。

## 校对日志

`scratch-it-ja-round1/`：freeze-baseline.log（7/8）、freeze-diff.log/.json（CJK 3325 / Latin 249）、p8-extract-ja.log/.json（150/150）、p8-compare-ja.log/.json（CLEAN，keydiff=[150]）、occlusion-ja.log/.json（0 flags，自检 OK）、boxtitle-ja.log（0 DEFECT）、spill-ja.log（0 SPILL）、print.txt / web.txt（各 47,518 B，逐字节相同）。freeze build-copy 已删（省盘 32M），只留日志。
