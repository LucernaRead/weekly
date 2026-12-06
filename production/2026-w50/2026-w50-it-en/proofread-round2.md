# 校对报告 · 第 2 轮 — 2026-w50 it-en

**结论：定稿（0 项问题）**

本轮（round 2，盘上已有 `proofread-round1.md`，无 `proofread-round2.md`，轮次正确；scratch 目录 `hidden_files/w50/scratch-it-en-round2/` 新建，未被占用）对 2026-12-05 04:33 渲染成品做了一整轮独立全量校对，**零问题**，满足 SOP §8「一整轮全量校对零问题」定稿门。

## 三产物 SHA 核对（全部一致）

| 产物 | 大小 | SHA-256（实测全长） | 核对 |
|---|---|---|---|
| Print `La-Lucerna-VOL7-it-en.pdf` | 12,072,251 B | `8787a6230219177dd04347f9fefbcc7a2a8e5643a8e28299172e438b1f450f3d` | 与 KIT / FIX1-LOG / SYNC-LOG §七一致 ✓ |
| Web `La-Lucerna-VOL7-it-en-web.pdf` | 1,072,866 B | `3e26d6247845af22528e4f728510a46116cf57a047f1fd597fdbcf1f7debe517` | 与 KIT / FIX1-LOG 一致 ✓（webpdf 非确定性 ±6 B 在预期内，文字层逐字节相同） |
| Text `2026-w50-it-en.text.md` | 44,155 B，1323 行 | `15aeb365e683f3b7e876b5e2bf2f5dbcc52ad577c174d8d368291599d06d9be5` | 一致 ✓ |

## 门禁总表（全部独立重跑，`tools/venv/bin/python`，日志在 scratch-it-en-round2/）

| 门禁 | 实测值 |
|---|---|
| freeze.py baseline（核心自复现） | **8/8 SVG byte-identical，rc=0**；核心 SVG 未动（跑前/跑后 30 文件哈希全验，0 写穿） |
| freeze.py diff（核心 vs 本版） | rc=0；新增 CJK 44（全 U+3000）；新增 Latin 372（p1 24 / p2 37 / p3 32 / p4 28 / p5 29 / p6 27 / p7 46 / p8 149） |
| p8.py extract | **150/150**，rc=0 |
| p8.py compare（对核心 P8，--total 150） | **CLEAN**，missing=[]，extra=0，keydiff=**[15, 150]**（Q15 为预期分叉：本版 13 vs 核心未修订版 14；Q150 信息性 open-task） |
| occlusion_audit.py | 自检 OK（6 类 planted 全触发，干净对照静默）；**0 flags**，核心 0，NEW vs core 0 |
| boxtitle_check.py | **0 DEFECT**，24 titles，208 body lines |
| spill_sweep.py | **0 SPILL**，29 boxes，62 candidates，62 OBSERVE |
| Print/Web 文字层 | 各 8 页；pdftotext 各 **44,784 B，逐字节相同**（另 -layout 版各 102,525 B 亦逐字节相同）；`6ª con 9,214` 各 1 处、`7ª` 各 0 处、`18.20` 各 3 处 |
| P8 最小字号（PyMuPDF） | print 与 web 均为 **9.75pt**（P8 与整本最小值相同，恰为 SOP §1.1 下限，与核心同） |
| `.text.md` 答案附录 | distinct **150**，missing=[]，extra=[] |
| 150 题逐题重推 | 全过（见下） |

## Round1 问题复核（F1/F2/F3 全部在成品中真正落地）

- **F1**：Q45 键现为意大利语 `Santa Lucia è domenica 13 dicembre.` — 源码 `content34.py:105–106`、P8 SVG、`.text.md` 行 1103、print/web 文字层四层一致；Q32 的英文句仅为选择题 note（设计如此，未动）。
- **F2**：Q134 键现为 `Il sorteggio è a Belfast.` — 源码 `content8.py:62`、P8 SVG、`.text.md` 行 1291、双 PDF 文字层一致；填空题英文 note 未动。
- **F3**：P2 正文现为 `sospese in 13 …; restano aperte Emilia-Romagna, Lazio, Lombardia, Marche, Molise, Sardegna, Toscana e Basilicata. … si rientra giovedì 7 gennaio 2027, tranne in Sicilia dove si rientra venerdì 8 gennaio.`（源码 `content12.py:172`）；Q15 键为 13（源码 `:233`、`.text.md` 行 1041）。全版 `7ª` 0 处、`17.30` 0 处、`14 tra regioni` 0 残留。
- **6ª 同步**：P6 UEFA 框印 `6ª con 9,214`（源码 `content56.py:183`、p6 SVG `9c877635…`、`.text.md` 行 711、双 PDF 各 1 处）；核心 p6 同为 6ª。卡片目检 P6 框内 6ª 清晰在位。
- 全部 7 道 Make-sentences 键（44/45/46/133/134/135/136）均为意大利语。

## 全量校对实测摘要（本轮独立重做，非复用 round1 结论）

- **150 题逐题重推**：题干、答案键、讲解、译文逐题核对，全过。含：Q25–28 / Q52–55 / Q141–144 三组配对键逐项对位正确；Q85 35−33=2 ✓；Q86 33+32=65 ✓；Q150 model text 实数 **91 词**（80–100 范围内）✓；页分布 10/18/18/18/18/18/12/38 = 150；级别 A2 47 / B1 70 / B2 33。
- **日期星期**：`date -d`（TZ=Europe/Rome）实测 33 个日期全部与文中星期一致，含 2026-12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、2027-01-07 周四、2027-01-08 周五（Sicilia 返校）、2027-02-16 周二、2027-02-20 周六、2026-12-05 周六（ponte 5–8 日为周六至周二，四天 ✓）。
- **Nota 词**：逐页核对（排除 Nota 行自身）：P1/P2/P3/P5/P6 全部在当页正文或练习中出现；P3 `cast`（词库+题干）、P5 `brano`（正文 `un brano inedito`+词库）、P6 `emendamento`/`relatore` 仅复数形出现（lemma 注释，正常）。P4 `il girone` 在 P4 除 Nota 行外 0 出现——**已知项，按任务指令不当问题报**（待 fix9 核心层填数轮处理）。
- **8 卡逐张目检**：P1–P8 全部干净，无溢出/重叠/错字/压页脚。P2 的 F3 段落、P6 的 6ª 框、P8 附录的 45/134 意大利语键与 15 的 13 均在版上目视确认。
- **事实新鲜核查**（本轮新搜，非复用 round1）：GIO 10 欧战 Juventus/Milan/Atalanta 10 Dec（Hapoel Beer Sheva–Juventus 18:45、Milan–Sunderland 21:00、Riga–Atalanta 18:45）✓；《I Swear》意大利 9 Dec 上映 ✓；Gubbio 8,500 米电缆（Regione Umbria 数据门户 + en.wiki 8.5 km 佐证；另有 7,500 米一系来源，属来源分歧，本文数字有据，不作问题）✓；Siracusa 银 simulacro 1599（Pietro Rizzo）、pontificale 10.30、processione 15.00、cuccìa ✓；Monza–Fiorentina 3–0、Varela 45' 点球 + 51'、Robinson 59'（acmonza.com 官网）✓；Serie A 14ª giornata 4–7 Dec 全程 ✓；1976 年 12 月 7 日首个电视直播 Prima、Kleiber 指挥 + Zeffirelli 导演（Rai Cultura）✓。
- **未独立核实项**（无反证，不作问题）：TotoFestival 数字（游戏数据，无法公开核查）；其余 round1 已核实项本轮抽查复核无反证。
- **红线扫描**：无国际政治；英文版无美国新闻。TO-FILL 仍为 7 处 / 5 项（`.text.md` 行 43/45、309、401、407、431、535），原样保留。ABSTRACT.txt 为英语单行，无 ASCII 双引号。

## 落盘说明

本报告由协调员据校对员超时中断时回告的完整报告内容落盘（校对员已完成全部校对工作与全部独立重跑门禁，门禁日志在 `hidden_files/w50/scratch-it-en-round2/`；仅报告文件本身因 cron 超时未及写盘）。
