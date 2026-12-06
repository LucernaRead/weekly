# Round 2 全量校对 — 2026-w50-it-ja

- 刊期：2026-12-07–2026-12-13，VOL.7
- 校对时间：2026-12-05 13:00–13:20 UTC（独立重校，不抄 round1 结论）
- 校对人：round2 独立校对代理
- **结论：定稿 FINAL — 本轮全量校对零问题（0 problems）**
- SOP §8：定稿仅当一整轮全量校对零问题；本轮满足。几何遮挡审计 0 flags。

## 1. 产物 SHA 核对（三产物与任务给定值一致）

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `La-Lucerna-VOL7-it-ja.pdf` | `3c11d0e41aa4ec667a612d9964e38034c822358b3a1a2cba3b62a553d6c25efe` | 19,132,635 B |
| web `La-Lucerna-VOL7-it-ja-web.pdf` | `e74f6a930a8ef1a13daf0be59d439a401d2719cd81ef89ed9ce558de77c76348` | 1,484,503 B |
| text `2026-w50-it-ja.text.md` | `3c6f4bef524d2c93e46409c7c12b316426d1b5e0030a3e7a8ee3e1616ca52710` | 47,054 B，1331 行 |

门禁运行前后 72 个产物文件（SVG/PDF/text.md/py）SHA 复核：零文件被改动。

## 2. 门禁独立重跑（全部绿灯）

| 门禁 | 结果 |
|---|---|
| freeze baseline（core 重建 8 页 SVG） | 8/8 byte-identical |
| freeze-diff（core-fix 串 17.30 / 7ª / 18.20 / 6ª-ranking） | rc=0；增/删串全部为 0；CJK 增 3380、Latin 增 248（均为解说层） |
| p8 extract | 150/150 |
| p8 compare（答案 vs 注册表） | CLEAN；missing=[] extra=[]；keydiff=[150]（Q150 开放题，已知信息项，同 build 11） |
| occlusion（几何遮挡，自测 6 类全触发） | 0 flags |
| boxtitle | 24 标题、244 正文行，0 DEFECT |
| spill | 29 盒、89 候选，0 SPILL |
| sweep（右缘 >1890 或 y>2690） | 0 flags |
| adjudicate（A 层源码字面 / B 层渲染串） | PASS（REMOVED 0 / ADDED 0；Layer B 0/0） |
| print/web 文字层逐页比对 | 8 页全部 identical；pdftotext 各 47,949 B，byte-equal |
| P8 最小字号 | 9.75pt（keys 区与整页一致 = SOP §1.1 下限） |

## 3. Round1 五项 fix 逐项五层核对（源码 / SVG / print / web / .text.md）

| Round1 项 | 核对结果 |
|---|---|
| R1-1 P6 UEFA 排名称应为 7ª | **已推翻（见 §6）。本轮新鲜核实：6ª 正确。**两版均印 `6ª con 9,214`。 |
| R1-2 freeze baseline 7/8（core p2 17.30/18.20 不同步） | **已解决。**本轮 freeze baseline 8/8；core-fix 串增/删全 0。 |
| R1-3 P8 答案 117–119 无日语注 | **已修。**P8 答案 117/118/119 现均带日语注（卡面 P8 目检三条在位；SVG 平铺计数：mercatino 注 ×1、sanremo 注 ×1、emendamenti 注 ×2，与 FIX-LOG 计数一致）。 |
| R1-4 P4 E TU? 无日语 | **已修。**见下。 |
| R1-5 P7 `girone` 注时态错（"決まる" → "決まった"） | **已修。**P1 LA PAROLA 与 P7 LA PAROLA 均为 `girone = 組。日曜日の夜に決まった。`；旧形 ×0。 |

### P4 E TU? 日语行（重点复核）

- 源码 `content34.py:159,165`：一行换行（20pt），间距 `+14` 两处（原 +20）✓
- 五层计数：`12月13日の試合を2文で書こう。` 在源码 ×1、SVG（去空白平铺）×1、print PDF ×1、web PDF ×1、.text.md ×1；旧两行句 ×0 ✓
- 几何（PyMuPDF，print PDF p4）：日语行 y 831.6–853.4pt（基线 ≈849pt = 1132px），字底 853.4pt = 1137.9px；赛程带顶 1156px = 867pt；净空 ≈18px。E TU? 盒 y=927.45 h=222.5 → 底 1149.95px；首行赛程（VEN 11.12 / Udinese – Frosinone）在 876.2/883.9pt，无重叠，单行确认 ✓
- 卡面 P4 目检：日语行一行在位、完整可见，下方与赛程表净空清晰，无裁切无重叠 ✓
- SVG 变更集（vs sync-B `postsync-svg-ja.txt`）：**仅 p4 变更**（`6fefb989…` → `c2f7f42d…`）；p1/p2/p3/p5/p6/p7/p8 byte-identical ✓

## 4. 150 题逐题重推

- 题号：1–150 全数在位，missing [] extra []（p8-compare CLEAN）
- 抽查重推（题干→答案一致）：Q25–28 (c/a/d/b)、Q52–55 (d/a/c/b)、Q141–144 (b/d/c/a)；算术 Q85 35−33=2 (B)、Q86 33+32=65 (A)；比较级 Q56 più / Q57 meno / Q58 più bella / Q59 meglio；变位 Q40–43、Q60–64、Q76–79、Q93–96、Q101–103、Q105–107、Q109–111、Q112 resterei、Q104 vedrò、Q108 vinca；P8 Q113–149 答案键与题干全部一致；Q150 开放题
- Q150 模型文：91 词 ✓
- **未发现错键。**

## 5. .text.md 全文通读（1331 行，P1–P8 + 答案附录）

- 意大利语核心正文拼写、性数配合、变位、标点：无新错误（freeze-diff 证实 core 与 round1 核查过的 core 逐字节一致）
- 解说层：每条注的词头均确实出现在正文内；解说未引入新事实
- 红线：无国际政治；manovra 属目标国国内政治（允许）
- TO-FILL：7 处（5 项：Euro 2028 抽签分组、Serie A 第 13 轮周一两场、Coppa Italia 16 强结果、Torino Film Festival 获奖者、Sarà Sanremo 胜者 + 23 Big）——按设计保留，待 12-06 填数轮，非缺陷

## 6. 事实外部新鲜核实（2026-12-05 当日来源，不凭记忆）

| 事实 | 结论 | 证据（当日来源） |
|---|---|---|
| UEFA 赛季系数排名：意大利第 6（`6ª con 9,214`） | **正确** | Football Italia / livescore / onefootball，援引 Kicker 表（2026-11-26 23:59）：英格兰 10.500、葡萄牙 9.900、比利时 9.600、德国 9.571、土耳其 9.500、**意大利 9.214（第 6）**、西班牙 9.125。称第 7 的表（tips.gg，西班牙 9.281 在前）用另一口径；本刊用 EPS 表口径，与协调员 01:50 UTC 更正一致。Round1 两版 R1-1（称 7ª）均已推翻。 |
| 12-07 周一停课 14 个大区/自治省 | **正确** | 协调员 run-log 4408 裁定；独立核实：Molise 按大区决议 DGR 124/2026（2026-04-28，一手来源）停课；Bolzano 12-05–08 停课；停课 = 12 大区 + Trento + Bolzano = 14；开课 = Emilia-Romagna、Lazio、Lombardia、Marche、Sardegna、Toscana、Basilicata = 7；共 21 个实体，自洽。称 13/8 者（it-en F3）依据 informazionescuola.it 对 MIM 汇总表的解读，该文自认表中有明显笔误且漏了 Molise 决议；edunews24 标题数即 14 且开课名单与本版一致。it-en 已改回 14。 |
| Gubbio 亮灯 18.20 | **正确** | Comune di Gubbio 官网节目单（2026-11-27）及多源：仪式 16:45 Piazza Quaranta Martiri，梵蒂冈连线首场 17:50，**亮灯 18.20** 与 Piazza San Pietro 同步；Bebe Vio Grandis 点灯；灯亮至 2027-01-10。本版 18.20 ×3、17.30 ×0。17:30 是梵蒂冈仪式开始时间，非 Gubbio 点灯时间——旧混淆来源。 |
| Serie A 第 13 轮周一结果（TO-FILL 参考） | 与占位一致 | Lecce–Atalanta 1–2（Elmas 5'、Krstović 6'、Berisha 9'）、Cagliari–Milan 0–1（Rabiot 8'）；Milan 30 分第 4、Como 29 分第 5。多源（AFP/vavel/williamhillnews）一致。 |
| 其余事实（Scala Prima 12-07 18:00《Otello》、Sanremo 六位决赛选手/曲目、manovra 数字、Santa Lucia、BookCity、影片） | 无异常 | Round1 已当日新鲜核实；core 逐字节未变；全文通读未发现矛盾 |

## 7. 日期 / 星期核对（`date -d`，Europe/Rome）

全部吻合：2026-11-23 一、11-27 五、11-28 六、11-29 日、11-30 一、12-01 二、12-02 三、12-03 四、12-04 五、12-06 日、12-07 一、12-08 二、12-09 三、12-10 四、12-11 五、12-12 六、12-13 日、12-14 一、12-16 三、12-18 五、12-30 三、12-31 四、2027-01-07 四、2027-02-16 二（Sanremo 2027 开幕，正文未标星期）、1976-12-07 二（正文未标星期）。P7 ERRORI TIPICI / P8 E 的故意错误项在正文内已正确纠正（Lunedì 1º → Martedì 1º；Sabato 13 → Domenica 13）。

## 8. 卡面逐张目检（8/8，cards/*.png，1950×2700）

| 页 | 目检结果 |
|---|---|
| P1 prima | 干净：masthead、头条、TO-FILL 框、ADESSO TU 1–6、LA SETTIMANA、IN QUESTO NUMERO、LA PAROLA（girone "決まった" 在位）、球场图 + 图注、LA DOMENICA DEL 13、IN BREVE、QUIZ LAMPO 7–10、页脚。无溢出无重叠。 |
| P2 vita | 干净：Gubbio 宽栏 18.20、LO SAPEVI?、E TU?（日译在位）、练习 11–28 齐全。P2 第 1 栏底孤行 "E a scuola? Lunedì 7 dicembre le" 续于第 2 栏顶 "San Pietro."——core 原样，已知（round1 披露），非缺陷。 |
| P3 cultura | 干净：Verdi 肖像 + 图注、IL PROGRAMMA、E TU?（日译）、练习 29–46 齐全。 |
| P4 sport | **重点页，干净**：E TU? 日语行一行在位、与赛程表净空清晰；CLASSIFICA 7 行齐全；赛程表齐全；练习 47–64 齐全。 |
| P5 giovani | 干净：Mina 1960 图 + 图注、IL PIANO、I GIOVANI IN NUMERI、E TU?（日译）、练习 65–82 齐全。 |
| P6 approfondimento | 干净：manovra 正文、LA STRADA DELLA MANOVRA 时间线、LEGGERE I NUMERI、柱状图（35/33/32/29/27/23/21）、UEFA 框 "l'Italia è 6ª con 9,214 punti"、练习 83–100 齐全。第 2/3 栏中部大片留白为 core 原样（round1 已披露），非缺陷。 |
| P7 lingua | 干净：A2/B1/B2 三栏、Manzoni 肖像、ERRORI TIPICI 4 项（故意错误已纠正）、LA PAROLA "日曜日の夜に決まった"、LETTERE（编辑部示例披露）、FRASI 8 句 + 页码、LA PROSSIMA SETTIMANA VOL.8、练习 101–112 齐全。 |
| P8 valutazione | 干净：练习 113–150 齐全；RISPOSTE 1–150 四栏，117/118/119 日语注在位；模型文；Vermeer 图 + 图注；末行远离页脚。 |

## 9. 观察（非阻塞，不阻定稿）

1. **P2 返校句（core 层，非本版缺陷）：**正文 "…si rientra giovedì 7 gennaio 2027." 绝对表述，但 Sicilia 返校为 2027-01-08 周五（ascuolaoggi；sannioportale 列 Sicilia 假期至 1 月 7 日）。20/21 个实体 1 月 7 日返校正确。it-en 自行在己版加了例外句（"tranne in Sicilia dove si rientra venerdì 8 gennaio"），core 仍无此句；同族版（如 it-pt round3）以同一句子定稿。单在本版改会破坏 freeze/adjudicate（意大利语 core 串冻结）——如需改，须 core-it 修 + 全族重同步，由协调员定夺。先例：it-en round3 同类 core 层开放项明确记为不阻本版定稿。
2. TO-FILL 7 处待 12-06 填数轮补数（§5），非缺陷。
3. P2 孤行与 P6 留白为 core 原样，已披露，非缺陷。

## 10. 工作记录

- 本轮未改源码、未重渲染、未 commit、未 push、未跑 `lint --write`、未碰推循环与 stash。
- 门禁日志与 JSON：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-it-ja-ru-round2/`（`gates-ja.json`、`pdf-gates-ja.json`、`run-gates-round2-ja.out` 等；门禁前后 72 文件 SHA 复核零改动）。
