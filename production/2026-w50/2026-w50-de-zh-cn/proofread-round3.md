# 校对报告 Round 3 — 2026-w50-de-zh-cn（德语目标 · 简体中文读者）

- 版：`2026-w50-de-zh-cn`，VOL.7
- 校对轮次：Round 3（2026-12-02，由第十五任恢复协调员派出）
- SOP：本地版 commit 1462daca（git fetch 失败、隧道断，以本地 SOP 为准）
- Core-de stand：fix4
- 既往报告：`proofread-round1.md`（2026-12-01）；de 家族同步核查 `hidden_files/w50/scratch-de-fix2-sync-check/DE-FIX2-SYNC-CHECK.md`（11/11 通过）
- 校对方式：只读；源码/SVG/print/web/.text.md 五层核对 + 8 张卡面逐张目检 + 150 题逐题重推 + 事实多源核实 + 日期星期 `date -d` 核对

## 结论：未定稿

**问题 1 项（轻微，讲解层）。**其余全部通过。按 SOP §8.4，零问题方可定稿，故本轮结论为未定稿。

---

## 问题清单

### 问题 1（轻微）—— P2 UND SIE 写作提示无中文翻译

- **位置**：P2 下部 UND SIE 框。
- **源码行**：`content12.py:204–210`（`etvous` 框只渲染德语原文，无翻译段落、无预留框高）。
- **五层证据**：
  - **源码**：`content12.py:204–210` 的 etvous 框只有德语 `etvous` 字符串；对照同版 P3/P4（`content34.py:66/:72`、`content34.py:164/:170`）与 P5（`content56.py:57/:63`），后三者均在德语原文后加灰色 20pt 无衬线中文翻译段落并预留框高。
  - **SVG**：P2 SVG 的 UND SIE 框内只有德语提示。
  - **print**：P2 卡面只显示德语提示 "Und Sie? Haben Sie ein Deutschlandticket? … Schreiben Sie zwei Sätze auf Deutsch!"；仅标题 "UND SIE? 你呢？" 有中文。
  - **web**：与 print 一致。
  - **.text.md**：P2 UND SIE 段落无中文翻译。
- **横向比对**：de-en、de-fr、de-es、de-it、de-nl、de-pt、de-ru、de-ja 均把 P2 UND SIE 提示译成读者语言（如 fr "Deutschlandticket? Allez-vous…"、it "E Lei? Ha un Deutschlandticket?"、en "And you? Do you have a…"）；de-zh-tw 与 de-ko 同样缺失（同为 C 组 fanout 遗漏，非本版独有）。
- **不属本问题**：WUSSTEN SIE DAS? 与 DIE ADVENTSZEIT 两框在全部版本均为纯德语，系 core 设计，不计入。
- **严重程度**：轻微。任务仍可理解（标题已译、"Schreiben Sie zwei Sätze auf Deutsch!" 透明），无事实错误。
- **修复指向**：在 `content12.py` 的 P2 etvous 框按 P3/P4/P5 模式加中文翻译段落并预留框高，重新渲染后重校。建议译文（修复方自定）："你有德国月票吗？取消还是继续？想买什么礼物？用德语写两句话发给我们。"

---

## Fix1–fix4 五层复核（全部在位）

| 项 | 源码 | SVG / print / web / .text.md |
|---|---|---|
| fix1 Donnerstag | `content12.py:169/:181/:241` — Donnerstag, dem 10. Dezember（×3）；content12.py 仅剩的 Mittwoch 在 P1 Champions League 行 `:134`（"Dienstag und Mittwoch, 8./9. Dezember"，合法） | 新串各层均在位，旧串 0 |
| fix2 E1 预算 | `content56.py:158` — Beschlussempfehlung des Haushaltsausschusses (Drucksache 21/9062)，555,94 beschlossen；`content7.py:123` — 新引句 "Wer 560,92 zitiert, zitiert einen alten Stand." + 注释 "560,92 不是决议。" | 各层在位 |
| fix2 E2 德国杯 | `content34.py:152` — "Das Achtelfinale wird am 1. und 2. Dezember gespielt" | 各层在位 |
| fix2 E3 联邦参议院 | `content56.py:161` — Bundesrat "befasst sich am Freitag, dem 18. Dezember…"；Q91 键 **A**（`content56.py:253–254`，"Der Termin steht fest"） | 各层在位 |
| fix2 E4 飞镖 | `content56.py:45` + `:124` — "der Pfeil — der Wurfpfeil"；练习注释 "Pfeil / 飞镖"，键 Pfeil | 各层在位（zh-cn 版词框保留德语原文 der Wurfpfeil 已裁定为已同步） |
| fix3 手球 | `content34.py:151` — "Deutschland spielt am Freitag, dem 4. Dezember, gegen Schweden…"；`spielte` 在 content34.py 中 0 次 | 各层在位 |
| fix4 P5 boxtitle | 24→23pt（按 KIT/SYNC-LOG） | boxtitle 门禁 0 缺陷 |

两处预期残留（非问题）："Ein Termin steht noch nicht fest" 在 text.md 中 1 次（Q91 选项 B，题干内预期）；"spielte" 仅作 Q118 选项 C（text.md:1073）。两处 flat 模式零值是换行伪影："Drucksache 21/9062" 在 print-p6.txt 第 109/113 行断行；"spielt am Freitag, dem 4. Dezember" 在 `-layout` 模式可见（print-p4.layout.txt 第 21/23 行）。

---

## 门禁实测值（只读重跑，2026-12-02）

- freeze baseline：**8/8 SVG 字节一致**
- freeze diff（core vs 本版）：新增 CJK **2140**，新增 Latin **231**，旧德语残留 **0**
- p8 extract：**150/150 已登记**；p8 compare vs core：**CLEAN**，missing=[] extra=[] keydiff=[]
- occlusion_audit：自检通过（6 类植入全部触发、干净对照静默），**0 flags**
- boxtitle_check：**0 DEFECT，0 OBSERVE**（35 标题，300 正文行）
- spill_sweep：**0 SPILL，84 OBSERVE**（与 sync-C 相同的 84 项，已裁定非溢出）
- sweep_text_overflow：**0 flags**
- adjudicate_de_c：工具 FAIL，人工 PASS——Layer B 0 项未解释；Layer A 仅 3 删 + 4 增，均为有意新增译文（`560,92 不是决议。` / `die Kerze = 蜡烛` / `日期已定` / `飞镖`）；CODE-DIFF 仅两个 PDF 文件名
- P8 最小字号（PyMuPDF）：print 与 web 均为 **9.75pt**（p1 最小 11.62，p2/p6 最小 12.75，p8 最小 9.75）
- 印/网文字层逐页一致：各 8 页，逐页字节一致，共 46,757 B（与 KIT 一致）

## 三产物 SHA（实测，与 KIT §9 一致）

| 产物 | 字节 | SHA-256 |
|---|---|---|
| print `Die-Lucerna-VOL7-de-zh-cn.pdf` | 15,653,992 | `ae2fae9cae61ac3e07d1a80181762ca2f7669171cfd27a77a0426cf21168e7ff` |
| web `Die-Lucerna-VOL7-de-zh-cn-web.pdf` | 1,997,653 | `af7c2b445dd7fb7c0960a67e81f369ac44539245228c5042b461f739c60ed745` |
| text `2026-w50-de-zh-cn.text.md` | 45,983（1193 行） | `3dd069b9bc9601bf5226ae76cda5340a04334f717e26e7b587076c60526b190b` |
| ABSTRACT.txt | 334 | `b87ca80ca87a2d7814fad067554fca8edff24bae8092de1e12b667294aec398f` |

Core-de 三产物亦已核对，与 KIT §5 一致：print `ca9f8cdc29655ba35d3dc1571e1812244e99d736dd19c15c4e4af4f2f2467248`（14,186,574 B）、web `896e6717ac40999c29769bf0a08b3c4a354f78d1bc4a14f86daea54f604c243c`（1,672,388 B）、text `370a0feb64f4c245dc499cf951d6c7c48eef5fa6c646809b90a3db3df72fd568`（45,813 B）。

---

## 150 题逐题重推

- **150/150 与 P8 答案附录一致**。答案键 1–150 各出现恰一次；题干 137 个行首 + 分组区间 25–28 / 52–55 / 141–144 + Q150 开放写作题。
- MUSTER 文本恰 **100 词**。
- 8 句 Sätze der Woche 引言逐字核对正文（含新引句 "Wer 560,92 zitiert, zitiert einen alten Stand."，Seite 6 · B2）。
- Q91 键 A、Q75 Pfeil（飞镖）三方一致（题干/答案键/注释）。

## 日期星期核对

- **56 对日期–星期**以 `date -d`（TZ Europe/Berlin）逐一核对，**0 不符**；周计划缩写 Mo–So 07.12–13.12 全部正确；将临期主日 2026-11-29 / 12-06 / 12-13 / 12-20 均为周日。

## 算术核对（全部通过）

66,80−63=3,80；3,80×12=45,60；58→63=+5；49→58=+9；316+260=576；3500×0.0195×1.19≈81.2 €；(2.05−0.1)×1.19≈2.32 ct；20.50 €/MWh=2.05 ct/kWh；1 €/MWh=0.1 ct/kWh；1+2+…+8=36 支蜡烛 + Schamasch；5+10+1=16 个联邦州；13.12+7 天=20.12；13.12→24.12 为 11 天。

## 讲解层核对

- 全文繁体字扫描 **0 命中**；zh-cn 与 zh-tw 各自原生制作，无互译。
- P6 DIE ZAHLEN 框与图表（49/58/63/66,80）与正文一致。
- 6 张图片说明 + 来源均以简体中文 present 于 text.md。
- TO-FILL 计数（text.md）：`stehen noch aus` 3；`erscheinen in VOL.8` 6；`voraussichtlich` 8；`Auslosung` 0；`nach dem 11. Spieltag` 2；`ein Termin stand nicht fest` 0。（4→3 / 5→6 的变化源于 fix3 手球改写，与 KIT 一致。）
- ABSTRACT.txt：单行简体中文，5559.4 亿欧元换算正确，无 ASCII 双引号，提及 150 道练习与 A2–B2 分级。

## 事实新鲜核实（多源，2026-12-02）

- **预算**：联邦议院 2026-11-27，90 分钟终辩，555.94 Mrd €，316:260，零弃权（bundestag.de）；Drucksache 21/9062 列于预算委员会 Beschlussempfehlung 文件；560.92 为旧数。
- **联邦参议院**：下次全会 2026-12-18；Begleitgesetz Drucksache 688/26，截止 12-18；无需同意，仅可异议。
- **电力税**：20.50→1 €/MWh，0.1 ct/kWh 欧盟最低，2027 年减收 4.98 Mrd €（NWB）。另一来源约 5.06 Mrd € 为不同口径的总成本；本报 4.98 与 NWB 一致，不列问题。
- **女子手球欧锦赛**：德国–瑞典 12-04 周五、–塞尔维亚 12-06 周日、–斯洛伐克 12-08 周二，均为 18:00，布拉迪斯拉发，F 组；决赛周末 12-18–20 卡托维兹，决赛 12-20。
- **德甲**：第 11 轮后积分榜恰为多特 24 / 拜仁 23 / 弗赖堡 23 / 莱比锡 22 / 勒沃库森 22（bundesliga.com、DFB Datencenter）；第 13 轮赛程 12-11–13 与 P4 赛程表全部一致（HSV–沙尔克 周五 20:30、霍芬海姆–拜仁 周日 17:30 等）。
- **欧冠**：第 5 轮后多特 10 / 拜仁 8 / 斯图加特 7 / 莱比锡 6（FBref 等）；第 6 轮对阵：拜仁–斯拉维亚 12-08、曼联–莱比锡 12-08、多特–国米 12-09、斯图加特–里尔 12-09，均为 21:00 CET。
- **飞镖世锦赛**：2026-12-11–2027-01-03，Alexandra Palace，首次启用 Great Hall，每场 5000+ 观众（原约 3200），Littler 卫冕，九名德国选手。
- **光明节 2026**：12-04 周五日落至 12-12 周六夜幕；第八支蜡烛 12-11 周五；两个安息日（Hebcal、muenchen.de）。
- **Spotify Wrapped**：2021-12-01、2022-11-30、2023-11-29、2024-12-04、2025-12-03，均为 11-29 至 12-04 之间的周三；2026 年 12-02 周三在本报中明确表述为预测。
- **丛林营**：第 20 季 2027-01，18 集（史上最长），RTL 未确认任何人选；Bild 点名 Michelle、Serkan Yavuz、Thomas Helmer（Serkan 11-22 否认传闻——本报以 `sollen` 正确表述三人均为未确认传闻）。
- **Der Kater mit Hut**：德国院线 2026-12-10，动画电影。
- **德国月票**：63→66.80 € 自 2027-01-01，价格指数首次适用；须于 2026-12-10 前取消；同意截止 2026-11-30（bahn.de、联邦政府）。
- **德国杯**：八分之一决赛 2026-12-01–02；四分之一决赛 2027-02。
- **冬季两项**：Le Grand-Bornand 12-10–13，集体出发 12-13 周日（女子 12:15、男子 14:45）；Hochfilzen 12-04–06。
- **学校假期**：5 州自 12-21 周一（汉堡、梅前、萨尔、萨安、石荷）；10 州自 12-23；巴伐利亚自 12-24（KMK 校历）。
- **Antje Döll**：德国女足手球队长，已确认（kicker、handball-world、DHB 报道）。
- **"Rund 60 Prozent … KI-Tools"**：Google Shopping Report 2026（Ipsos，4095 人，2025-10–2026-01 调查），"Rund 60 Prozent" 表述一致。
- **纽伦堡圣诞市场排名**：Ferienwohnungen.de，1,345 / 1,257 / 1,236（每千居民搜索量，纽伦堡/亚琛/埃尔福特），住宿中位价 187 / 158 / 150 €，约 712,000 次搜索——与本报数字全部一致。

## 卡面目检（P1–P8，`cards/` PNG 逐张）

版式干净，无溢出、无遮挡，图片与说明就位：fix1 在 P2 可见（Donnerstag ×3 含框内）；E1/E3 + Q91 在 P6；E2 + fix3 在 P4；E4 "der Pfeil — der Wurfpfeil" 在 P5 JUGENDWÖRTER；P7 "die Kerze = 蜡烛"（round1 问题 2 已修）；P8 答案块密集但完整、在页内，Q118 选项为 spielt / spielen / spielte。

---

## 待修复方处理

仅问题 1 一项：`content12.py:204–210` P2 etvous 框加中文翻译段落并预留框高，重新渲染后重校。
