# 校对报告 · 第 3 轮 — 2026-w50 it-en

**结论：定稿（0 项问题）**

本轮（round 3，盘上有 round1–2）对 2026-12-05 10:31 渲染成品（fix9+fix10 同步，core-it build 16）做了一整轮独立全量校对，**零问题**，满足 SOP §8「一整轮全量校对零问题」定稿门。校对员：独立校对员，怀疑视角，在渲染成品上核。

## 三产物 SHA 核对（全部一致）

| 产物 | 大小 | SHA-256（实测全长） | 核对 |
|---|---|---|---|
| Print `La-Lucerna-VOL7-it-en.pdf` | 12,072,464 B | `86336798ef105645b60521db70dff747a64310118f8c51859a074feb2fc936c3` | 与任务书 / SYNC-LOG §八 / KIT 一致 ✓ |
| Web `La-Lucerna-VOL7-it-en-web.pdf` | 1,073,077 B | `4b0344bbdc4761253ba6149159df08dcac2d3b254f61e5f2f3de0ab9b3d6500a` | 一致 ✓ |
| Text `2026-w50-it-en.text.md` | 44,516 B，1323 行 | `0e017bb4e163da5fe0d55e894d003762b64bfe693d3f824bc49c08b398b8004e` | 一致 ✓ |

核对前先验 SHA，不一致即停手——三产物均与任务书逐字节一致，方开工。门禁跑完后复验：三产物 + 8 张 SVG 哈希与开工前逐字节相同，校对过程未改动任何产品文件。

核心 build 16 指纹（本轮在盘上实测，与 FIX10-LOG §4 一致）：print `La-Lucerna-VOL7.pdf` 12,066,379 B `0b566ad7d79ce468e81597f625bd155950bc10dddaafdf5cd9406666d8e4cfd1`；web 1,067,157 B `719354c1ad005ba953ad40637ebacd26b686498f67f8beb1fb918b44d547a41c`；text 44,032 B `90914e8432e379ddd32433da255cea74787aeeebf5c0c1f700464c9706f6b622`。本版 it-en KIT 头仍引 build 14 指纹（历史记录），核验以 FIX10-LOG + 盘上实测为准。

## 门禁总表（全部独立重跑，`tools/venv/bin/python`，日志在 scratch-it-en-round3/）

| 门禁 | 实测值 |
|---|---|
| freeze.py baseline（核心自复现） | **8/8 SVG byte-identical，rc=0**；核心 8 张哈希与 FIX10-LOG build 16 逐一相同（p1 `016f81b8…`、p2 `45f190bd…`、p3 `7ea74521…`、p4 `565470fd…`、p5 `1be4e8f6…`、p6 `68758d92…`、p7 `cbd003e1…`、p8 `71ddf923…`）；核心 SVG 未动 |
| freeze.py diff（核心 build 16 vs 本版） | rc=0；新增 CJK 44（全 U+3000 全角空格）；新增 Latin 372（p1 24 / p2 37 / p3 32 / p4 28 / p5 29 / p6 27 / p7 46 / p8 149），与 round2 值相同 |
| p8.py extract | **150/150**，rc=0 |
| p8.py compare（对核心 P8，--total 150） | **CLEAN**，missing=[]，extra=0，keydiff=**[15, 150]**（见下「已裁定分叉」） |
| occlusion_audit.py | 自检 OK（6 类 planted 全触发，干净对照静默）；**0 flags**，核心 0，NEW vs core 0 |
| boxtitle_check.py | **0 DEFECT**，24 titles，208 body lines |
| spill_sweep.py | **0 SPILL**，29 boxes，64 candidates，64 OBSERVE（round2 为 62；+2 为 fix9 插句后盒位移动带来的同类 observe，逐项比对均为位置移动、无新增溢出） |
| Print/Web 文字层 | 各 8 页；pdftotext 各 **45,162 B，逐字节相同**；`-layout` 版各 102,831 B 亦逐字节相同；`6ª con 9,214` 各 1 处、`7ª` 各 0 处、`18.20` 各 3 处、`17.30` 各 0 处 |
| P8 最小字号（PyMuPDF） | print 与 web 均为 **9.75pt**（P8 与整本最小值相同，恰为 SOP §1.1 下限，与核心同） |
| `.text.md` 答案附录 | distinct **150**，missing=[]，extra=[] |
| 150 题逐题重推 | 全过（见下） |

## fix9 + fix10 同步验证（本轮重点，全部落地）

- **五词补入正文**（SVG 去标签+空白归一化后各 ×1；`.text.md` 各 ×1；print 文字层因 pdftotext 栏间交错不呈连续串，已在 SVG 层逐句验真——提取顺序伪影，非内容缺陷）：
  - P2 `In molte piazze c'è anche il presepe, con le statuine e le luci.` ✓
  - P4 `Sassuolo–Napoli 0–0 — due pareggi senza gol.` ✓（两场 0–0 均为无进球平局，与本期已核实赛果一致）
  - P4 `La Roma, seconda a due punti, sogna la rimonta sulla Lazio capolista.` ✓（35−33=2，与积分榜一致）
  - P4 `Domenica 6 dicembre, a Belfast, l'Italia scopre il girone di Euro 2028: i dettagli sono a pagina 1.` ✓（日期/地点与 P1 一致）
  - P6 `Ogni misura deve avere la sua copertura: i soldi per pagarla devono essere già previsti.` ✓
- **Q18 题干 `(andare)`**：P2 练习 B 题干现为 `Noi ___ (andare) al mercatino di Bolzano.`（SVG ×1、print 文字层 ×1、`.text.md` ×1）；旧裸题干 0 处。P8 答案 **18 仍为 `andiamo`**（print 文字层 `18. andiamo — andare: noi andiamo al mercatino`；P8 卡目视确认；键未变）✓
- **6ª**：P6 UEFA 框印 `Nel ranking stagionale l'Italia è 6ª con 9,214 punti.`（源码/SVG/`.text.md`/双 PDF 各 1 处）；全版 `7ª` 0 处 ✓
- **18.20**：三处一字未动，`17.30` 全版 0 处 ✓
- SVG 变化与 SYNC-LOG §八一致：仅 p2/p4/p6 变，其余 5 张逐字节相同；p8 SVG 与同步前逐字节相同（`34277c31…`）。

## Round1 问题复核（F1/F2/F3 全部在成品中真正落地，与 round2 结论一致）

- **F1**：Q45 键现为意大利语 `Santa Lucia è domenica 13 dicembre.`（P8 卡目视 + `.text.md` 行 1103 附近 + 双 PDF 文字层一致）✓
- **F2**：Q134 键现为 `Il sorteggio è a Belfast.`（同上）✓
- **F3**：P2 正文现为 `sospese in 13 …; restano aperte Emilia-Romagna, Lazio, Lombardia, Marche, Molise, Sardegna, Toscana e Basilicata.`；Q15 键为 13（`.text.md` 行 1041 附近、P8 卡 `15. 13` 目视确认）；全版 `14 tra regioni` 0 残留 ✓

## 已裁定分叉（非问题，记录在案）

- **p8 keydiff [15, 150]** 与 round2 相同：Q15 本版键 13（正确，见 F3）vs **核心 build 16 P8 仍印 14**——核心从未接 F3 修复，属核心侧遗留，非本版缺陷；Q150 为信息性（本版 `(open task, model text below)` vs 核心无此注）。两项均已裁定接受，不阻定稿。提请协调员注意：core-it 的 Q15 仍为错误值 14。
- **TO-FILL 仍为 7 处 / 5 项**（`.text.md` 行 43/45、309、401、407、431、535），原样保留，按 KIT 披露。校对时（2026-12-05 11:41 CET）抽签（12 月 6 日）尚未发生；周一两场、Coppa 16 强结果、TFF 获奖者现已可查但占位仍按设计保留，填数是协调员决定，不属校对问题。

## 150 题逐题重推（全过）

`.text.md` 全文 1323 行逐行精读，题干、答案键、讲解、译文逐题核对：

- **页分布** 10/18/18/18/18/18/12/38 = 150；级别 A2 47 / B1 70 / B2 33；Q150 model text 实数 **91 词**（80–100 范围内）✓
- **配对题**：Q25–28（ponte c / casetta a / presepe d / albero b）、Q52–55（capolista d / rigore a / pareggio c / rimonta b）、Q141–144（sorteggio b / capolista d / presepe c / Avvento a）逐项对位正确 ✓
- **算术**：Q85 35−33=2 ✓；Q86 33+32=65 ✓；Q56 più（35>33）✓；Q57 meno（21<29）✓
- **变位/时态抽核**：Q18 andiamo ✓；Q40 ha aperto ✓；Q41 è andata（la Prima，阴性）✓；Q42 portava（习惯性 imperfetto）✓；Q43 si è chiusa ✓；Q62 sono arrivati（essere，复数）✓；Q93–96 congiuntivo cambi/voti/trovi/decida ✓；Q101–103 futuro giocherà/vedremo/vincerà ✓；Q109–111 cambierebbero/leggeremmo/avessi ✓；Q104 B vedrò ✓；Q108 B vinca ✓；Q112 B resterei ✓；Q140 avessi ✓
- **Make-sentences 键**（44/45/46/133/134/135/136）全部为意大利语 ✓
- **跨页引用**：P1「结果与排名在 pagina 4」✓；P2「bilancio 在 pagina 3」「ne parliamo a pagina 3」✓；P4「dettagli 在 pagina 1」✓（fix9 新句）；P7 FRASI 六条页码（1/2/2/3/4/5/6）✓；P7 LA PAROLA「see page 1」✓；P1 IN QUESTO NUMERO 七行页码与级别 ✓
- **讲解层**：英语注释与正文逐项对照，无错译、无多余事实；P7 三级语法栏（futuro / congiuntivo / periodo ipotetico）规则陈述正确；ERRORI TIPICI 四条纠错正确（sorteggio 阳性、ferie 阴性复数、12 月 1 日是周二、13 日是周日）。

## Nota 词逐页核对（排除 Nota 行自身，允许复数变体）

P1 sorteggio / testa di serie / girone ✓；P2 ponte / ferie / patrono / casetta / presepe / albero di Natale ✓（presepe 为 fix9 新补）；P3 Prima / direttore musicale / regia / cast / diretta ✓；P4 capolista / pareggio / rimonta / girone / rigori ✓（pareggio、rimonta、girone 均为 fix9 新补，**P4 il girone 的已知缺口已闭合**）；P5 finalista / brano / inedito / commissione / pronostico ✓；P6 emendamento / scaglione / relatore / copertura / deficit ✓（copertura 为 fix9 新补；其余四词以复数形见于正文，属已接受的词位-变体做法）；P7 girone ✓。**全部 31 个 Nota 词均在当页正文或练习中出现，零缺口。**

## 日期星期（`date -d`，TZ=Europe/Rome，实测 32 个日期全部与文中星期一致）

2026-12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、11-27 周五、11-29 周日、11-30 周一、12-01 周二、12-02 周三、12-03 周四、12-04 周五、11-23 周一、12-16 周三、12-18 周五、12-30 周三、12-31 周四、10-15 周四、10-28 周三、11-20 周五、11-21 周六、2027-01-07 周四、2027-01-08 周五、2027-02-16 周二、2027-02-20 周六、2027-11-22 周一、2027-11-28 周日、1976-12-07 周二、2026-12-05 周六。文中另有「ponte 5–8 日为周六至周二，四天」✓。

## 事实新鲜核查（本轮新搜，非复用 round1/2 结论；其余 round1/2 已核实项抽查复核无反证）

- **UEFA 排名 6ª（新鲜重核）**：euroranking.net EPS 表（2026-11-26 更新）：英格兰 10.500、葡萄牙 9.900、比利时 9.600、德国 9.571、土耳其 9.500、**意大利 9.214 第 6**、西班牙 9.125 第 7；football-italia.net / livescore.com 等多源一致 ✓。纸面「L'Italia insegue il quinto posto」（追第五名、争欧冠附加名额）仅在第 6 名成立，内洽 ✓
- **Gubbio 18.20（新鲜重核，回应次级来源的 17:30/18:00 说法）**：Comune di Gubbio 官网 2026-11-27 通告「Accensione dell'Albero, ecco tutti gli orari del 7 dicembre」：Piazza Quaranta Martiri 16.45 开始，两次与梵蒂冈连线，**高潮时刻 18.20**；preghiere.ai 同引该节目单（16.45 开始、17.15 表演、17.50 首次连线、**18.20 第二次连线即点灯时刻**）。次级旅游站的 17:30 是梵蒂冈仪式开始时间、18:00 是旧版节目单简化说法，均非本次官方节目单的点灯时刻。18.20 成立 ✓。另核：46ª 点灯、Bebe Vio Grandis 点灯、灯至 2027-01-10、Guinness 1991、Alberaioli 自 1981、750 米/约 450 米底宽，均与官方口径一致 ✓
- **fix9 新句事实**：两场 0–0（Venezia–Bologna、Sassuolo–Napoli）均为无进球平局 ✓；Roma 落后 Lazio 两分（35−33）✓；抽签 12 月 6 日贝尔法斯特 ✓；copertura 句为通用预算规则（每项措施须有资金来源），无新事实 ✓；presepe 句为通用真陈述 ✓
- **未独立核实项**（无反证，不作问题）：TotoFestival 数字（游戏数据，无法公开核查）；Gubbio「8.500 米电缆」（round2 已注来源分歧，本文数字有据）；Monza–Fiorentina 进球者细节（Varela 45' 点球 + 51'、Robinson 59'，round2 已核官网比分 3–0）。

## 8 卡逐张目检（cards/ P1–P8 全部看过）

| 卡 | 结果 |
|---|---|
| P1 p1-prima.png | 干净。刊头、头条条、TO-FILL 盒、数字盒、QUIZ LAMPO、球场照+图说、页脚均无溢出/重叠 |
| P2 p2-vita.png | 干净。presepe 新句在位；Q18 `(andare)` 在位；Nota 盒现居第三栏顶（fix9 插句后移位，版式空白已裁定非缺陷）；Gubbio 宽盒 18.20 在位；13 地区 + Molise 清晰 |
| P3 p3-cultura.png | 干净。Verdi 肖像+图说、TFF TO-FILL、BookCity、练习区无溢出/重叠 |
| P4 p4-sport.png | 干净。三句 fix9 插入（due pareggi / rimonta / girone）在位；classifica 7 行 + 注；15ª 赛程表清晰 |
| P5 p5-giovani.png | 干净。Mina 照、IL PIANO、数字盒、E TU、练习 A–D 均清晰；中部空白为既有版式空白 |
| P6 p6-approfondimento.png | 干净。copertura 新句在位；UEFA 框 `6ª con 9,214` 清晰；柱状图可读；LA STRADA / LEGGERE I NUMERI 盒对齐 |
| P7 p7-lingua.png | 干净。三级语法栏、Manzoni 肖像、ERRORI TIPICI、LA PAROLA、LETTERE、FRASI、VOL.8 预告均清晰 |
| P8 p8-valutazione.png | 密但干净。答案附录 150 条全部可读：15=13、18=andiamo、45/134 意大利语键、150 模型文（91 词）均在位；Vermeer 图+图说；答案区止于页脚上方 |

**目检结论：8/8 干净，无几何缺陷**（与 occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL 一致）。

## 其他核查

- **红线扫描**：无国际政治；英文版无美国新闻（Euro 2028、Scala、Sanremo、Serie A、manovra 均为意大利内容）✓
- **ABSTRACT.txt**：英语单行 233 字符，无 ASCII 双引号；内容为本期真实主题 + 题数 + 分级。末句 "Learn Italian by reading the news" 已对照 SOP §9 核查：SOP 正文明确以 "learn French by reading" 为摘要可用的学习者搜索短语示例，故不构成违规 ✓
- **版式**：8 页，1950×2700；页脚「Page N of 8」齐全；P8 最小字号 9.75pt 恰为 SOP §1.1 下限（与核心同，非本版独有）
- **未核实/未改动**：未跑 `lint --write`，未跑 insert.py，未 git add/commit/push，未渲染（未取渲染锁），未改任何产品文件；只读 + 写本报告与日志。

## 落盘说明

- 本报告：`production/2026-w50/2026-w50-it-en/proofread-round3.md`
- 工作日志与门禁输出：`hidden_files/w50/scratch-it-en-round3/`（`freeze-baseline.log`、`freeze-diff.log/.json`、`p8-extract-en.log/.json`、`p8-compare-en.log/.json`、`occlusion-en.log/.json`、`boxtitle-en.log`、`spill-en.log`、`print.txt`/`web.txt`（各 45,162 B，逐字节相同）、`print-layout.txt`/`web-layout.txt`（各 102,831 B，逐字节相同）、`presha.txt`、`baseline-it/`）
