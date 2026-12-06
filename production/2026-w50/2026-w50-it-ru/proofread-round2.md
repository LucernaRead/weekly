# Round 2 全量校对 — 2026-w50-it-ru

- 刊期：2026-12-07–2026-12-13，VOL.7
- 校对时间：2026-12-05 13:00–13:25 UTC（独立重校，不抄 round1 结论）
- 校对人：round2 独立校对代理
- **结论：定稿 FINAL — 本轮全量校对零问题（0 problems）**
- SOP §8：定稿仅当一整轮全量校对零问题；本轮满足。几何遮挡审计 0 flags。

## 1. 产物 SHA 核对（三产物与任务给定值一致）

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `La-Lucerna-VOL7-it-ru.pdf` | `ef2c1b6ea7bf4b87be956005e76033169c7ab0ad52e8a89bea3cb7cfbfbb3257` | 10,548,422 B |
| web `La-Lucerna-VOL7-it-ru-web.pdf` | `06743853c60deb604d05d7b1fc38696e43364740c7bcf94f20f1c2d0259807fb` | 1,152,204 B |
| text `2026-w50-it-ru.text.md` | `30d01bf9c85b384c61aa5869436e09ed5d9ef7690c62dced49639ff9eb7748f6` | 50,807 B，1323 行 |

门禁运行前后 72 个产物文件（SVG/PDF/text.md/py）SHA 复核：零文件被改动。

## 2. 门禁独立重跑（全部绿灯）

| 门禁 | 结果 |
|---|---|
| freeze baseline（core 重建 8 页 SVG） | 8/8 byte-identical |
| freeze-diff（core-fix 串 17.30 / 7ª / 18.20 / 6ª-ranking） | rc=0；增/删串全部为 0；CJK 增 36（全为 U+3000）、Latin 增 206（解说层） |
| p8 extract | 150/150 |
| p8 compare（答案 vs 注册表） | CLEAN；missing=[] extra=[]；keydiff=[150]（Q150 开放题，已知信息项，同 build 11） |
| occlusion（几何遮挡，自测 6 类全触发） | 0 flags |
| boxtitle | 32 标题、309 正文行，0 DEFECT |
| spill | 29 盒、118 候选，0 SPILL |
| sweep（右缘 >1890 或 y>2690） | 0 flags |
| adjudicate（A 层源码字面 / B 层渲染串） | **PASS**（首跑 rc=1 仅因本轮 harness 拷贝缺 `map_it` / `apply_fanout_it` 导入——harness 缺陷，非产品缺陷；补拷两文件后重跑 PASS，见 `adjudicate-ru.log` 末行） |
| print/web 文字层逐页比对 | 8 页全部 identical；pdftotext 各 52,054 B，byte-equal |
| P8 最小字号 | 9.75pt（keys 区与整页一致 = SOP §1.1 下限） |

## 3. Round1 两项复核

| Round1 项 | 核对结果 |
|---|---|
| R1-1 core 源误改 7ª→6ª，本版 7ª 正确 | **已推翻（见 §6）。本轮新鲜核实：6ª 正确。**本版印 `6ª con 9,214` ✓ |
| R1-2 core fix6 重渲染后 core print/web/text 不一致 | **已解决。**本轮 freeze baseline 8/8、print/web 文字层 8 页 identical、.text.md 与 PDF 一致。 |

## 4. Fix 逐项五层核对（源码 / SVG / print / web / .text.md）

### 4.1 13 处措辞对齐（`map_it.py` TR[ru] 值，FIX-LOG §1）

全部 13 处新串在源码 ×1、旧串 ×0；.text.md、print PDF、web PDF、SVG（去空白平铺）中 11 条 distinct 新串各 ×1，其中 match_set 指示语 ×3（P2/P4/P8 各一处）：

| # | 位置 | 新串（map TR[ru] 值） |
|---|---|---|
| 1 | `content12.py:269`（P2 match_set） | `Соотнесите слова и определения` |
| 2 | `content34.py:211`（P4 match_set） | 同上 |
| 3 | `content34.py:220` | `неправильная сравнительная степень — meglio` |
| 4 | `content56.py:69` | `Победителя выбирает музыкальное жюри, без телеголосования` |
| 5 | `content56.py:231` | `Каждая мера должна иметь своё финансирование` |
| 6 | `content7.py:35` | `Примечание — после «è bello che», «spero che», «penso che» употребляется настоящее время congiuntivo: sia, porti, vinca.`（全串在位） |
| 7 | `content7.py:58` | `После «se» + congiuntivo употребляется condizionale: resterei` |
| 8 | `content8.py:53` | `Во вторник 8 декабря Анна идёт на ярмарку на пьяцца Навона` |
| 9 | `content8.py:71` | `«ferie» — женский род, множественное число: le ferie` |
| 10 | `content8.py:73` | `13 декабря 2026 года — воскресенье, а не суббота` |
| 11 | `content8.py:75` | `После «se» употребляется имперфект congiuntivo: avessi` |
| 12 | `content8.py:86`（P8 match_set） | `Соотнесите слова и определения` |
| 13 | `content8.py:108` | `(открытое задание, образец текста ниже)` |

旧串（`неправильный компаратив`、`Победителя выбирает жюри, без`、`Каждая мера должна иметь финансирование`、`Соотнесите слова"` 等）在 SVG / text.md / print PDF 中均为 ×0。另：`content56.py:105`（`Победителя выбирает жюри, а не телеголосования`，另一 map 条目）按 FIX-LOG 未动 ✓。

### 4.2 P5 E TU 跟进句

`E tu? Quale giovane cantante ti piace di più? Напишите два предложения по-итальянски.`——源码、.text.md、print、web、SVG、卡面 P5 六层均在位 ✓。其余三处 etvous 仍用非正式 `Напиши`（P2/P3/P4）——FIX-LOG 已记为开放一致性项，见 §9.2，本轮未改。

### 4.3 patch_ru 锚点 typo 修（`apply_fanout_it.py:274`）

- 打补丁后的 core `svglib.py` SHA `4007754d…` == 本版 `svglib.py` SHA `4007754d…`——**SVGLIB-REPRODUCED-EXACTLY** ✓
- 锚点现为 `w = _pil(kind, bold, cls, size).getlength(t) if t else 0.0` ✓

### 4.4 版内 bslib4.py 两处纯版式修

- P8-keys 行距钳：`bslib4.py:120–121`（`lh > 1.08 → 1.08`）✓
- `match_set` 指示语折行：`bslib4.py:236`（`Flow.match_set`，宽 `self.w - 196`，实测 190.9/129.9px ≤ 226.5px）✓
- SVG 变更集（vs sync-B `postsync-svg-ru.txt`）：变 p2/p4/p5/p7/p8；p1/p3/p6 不变 ✓（C7a 的 `presync-svg-ru.txt` 为中间态，不得作基线）
- `match_set` 指示语在 SVG 中：P2/P4/P8 各为 `Соотнесите слова и` ×1 + `определения` ×1，单行全串 ×0——正是预期的两行折行 ✓

### 4.5 P8-keys 溢出修（重点复核）

- 几何（print PDF p8）：答案 149 y 1819.6–1833.6pt，答案 150 y 1840.2–1854.2pt——基线分明，无重叠；150 底 1854.2pt = 2472px，远高于 2552px 流底 / 页脚带 ✓
- 卡面 P8 目检：149 与 150 各占一行、字迹清晰；末行远离页脚 ✓
- P2/P4 卡面目检：两行指示语在栏内、无溢出无重叠（P4 的 B 组头与下方 52. la capolista 间距正常；round1-fix 所述 P4 TEXTX 重叠已消除）✓

## 5. 150 题逐题重推

- 题号：1–150 全数在位，missing [] extra []（p8-compare CLEAN）
- `registry.json`（150 项）vs 答案附录：**0 mismatches**
- 抽查重推（题干→答案一致）：Q25–28 (c/a/d/b)、Q52–55 (d/a/c/b)、Q141–144 (b/d/c/a)；算术 Q85 35−33=2 (B)、Q86 33+32=65 (A)；比较级 Q56 più / Q57 meno / Q58 più bella / Q59 meglio；变位 Q40–43、Q60–64、Q76–79、Q93–96、Q101–103、Q105–107、Q109–111、Q112 resterei、Q104 vedrò、Q108 vinca；P8 Q113–149 答案键与题干全部一致；Q150 开放题
- Q150 模型文：91 词 ✓
- **未发现错键。**

## 6. .text.md 全文通读（1323 行，P1–P8 + 答案附录）

- 意大利语核心正文拼写、性数配合、变位、标点：无新错误（freeze-diff 证实 core 与 round1 核查过的 core 逐字节一致）
- 解说层：每条注的词头均确实出现在正文内；解说未引入新事实
- 红线：无国际政治；manovra 属目标国国内政治（允许）
- TO-FILL：7 处（5 项，与 it-ja 相同）——按设计保留，待 12-06 填数轮，非缺陷

## 7. 事实外部新鲜核实（2026-12-05 当日来源，不凭记忆）

| 事实 | 结论 | 证据（当日来源） |
|---|---|---|
| UEFA 赛季系数排名：意大利第 6（`6ª con 9,214`） | **正确** | 同 it-ja §6：Kicker 表（2026-11-26 23:59），意大利 9.214 第 6，西班牙 9.125 第 7；称第 7 的表用另一口径。本版 `6ª con 9,214` ✓。Round1 R1-1 已推翻。 |
| 12-07 周一停课 14 个大区/自治省 | **正确** | 同 it-ja §6：Molise DGR 124/2026；Bolzano 12-05–08；14 = 12 大区 + Trento + Bolzano；开课 7 个，名单与本版一致。 |
| Gubbio 亮灯 18.20 | **正确** | 同 it-ja §6：Comune di Gubbio 官网节目单（2026-11-27），亮灯 18.20，Bebe Vio Grandis 点灯，灯亮至 2027-01-10。本版 18.20 ×3、17.30 ×0。 |
| Serie A 第 13 轮周一结果（TO-FILL 参考） | 与占位一致 | Lecce–Atalanta 1–2、Calgiari–Milan 0–1（Rabiot 8'）；Milan 30 分第 4。多源一致。 |
| 其余事实（Scala Prima、Sanremo、manovra、Santa Lucia、BookCity、影片） | 无异常 | Round1 已当日新鲜核实；core 逐字节未变；全文通读未发现矛盾 |

## 8. 日期 / 星期核对（`date -d`，Europe/Rome）

与 it-ja 完全相同，全部吻合：2026-11-23 一、11-27 五、11-28 六、11-29 日、11-30 一、12-01 二、12-02 三、12-03 四、12-04 五、12-06 日、12-07 一、12-08 二、12-09 三、12-10 四、12-11 五、12-12 六、12-13 日、12-14 一、12-16 三、12-18 五、12-30 三、12-31 四、2027-01-07 四、2027-02-16 二、1976-12-07 二。P7 ERRORI TIPICI / P8 E 的故意错误项在正文内已正确纠正（Lunedì 1º → Martedì 1º；Sabato 13 → Domenica 13）。

## 9. 卡面逐张目检（8/8，cards/*.png，1950×2700）

| 页 | 目检结果 |
|---|---|
| P1 prima | 干净：masthead、头条、TO-FILL 框、ADESSO TU 1–6、LA SETTIMANA、IN QUESTO NUMERO、LA PAROLA（俄语注在位）、球场图 + 图注、LA DOMENICA DEL 13、IN BREVE、QUIZ LAMPO 7–10、页脚。无溢出无重叠。 |
| P2 vita | **重点页，干净**：D 组头 `Соотнесите слова и / определения` 两行在栏内、无溢出；Gubbio 宽栏 18.20；LO SAPEVI?；E TU?；练习 11–28 齐全。 |
| P3 cultura | 干净：Verdi 肖像 + 图注、IL PROGRAMMA、E TU?（`Напиши два предложения…`）、练习 29–46 齐全。 |
| P4 sport | **重点页，干净**：B 组头 `Соотнесите слова и / определения` 两行在栏内，与下方词表无重叠；CLASSIFICA 7 行齐全；赛程表齐全；E TU?；练习 47–64 齐全。 |
| P5 giovani | **重点页，干净**：Mina 1960 图 + 图注、IL PIANO、I GIOVANI IN NUMERI、E TU?（新跟进句 `Напишите два предложения по-итальянски.` 在位）、练习 65–82 齐全。 |
| P6 approfondimento | 干净：manovra 正文、LA STRADA DELLA MANOVRA 时间线、LEGGERE I NUMERI、柱状图（35/33/32/29/27/23/21）、UEFA 框 "l'Italia è 6ª con 9,214 punti"、练习 83–100 齐全。第 2/3 栏中部留白为 core 原样，非缺陷。 |
| P7 lingua | 干净：A2/B1/B2 三栏、Примечание 注（`…настоящее время congiuntivo: sia, porti, vinca`；`se + имперфект congiuntivo → настоящее время condizionale`）、ERRORI TIPICI 4 项、LA PAROLA（`Определилась в воскресенье вечером`，过去时正确）、LETTERE、FRASI 8 句 + 页码、LA PROSSIMA SETTIMANA VOL.8、练习 101–112 齐全。 |
| P8 valutazione | **重点页，干净**：练习 113–150 齐全；F 组头两行折行干净；RISPOSTE 1–150 四栏，149/150 各占一行无重叠；模型文；Vermeer 图 + 图注；末行远离页脚。 |

## 10. 观察（非阻塞，不阻定稿）

1. **P2 返校句（core 层，非本版缺陷）：**与 it-ja 相同——正文 "…si rientra giovedì 7 gennaio 2027." 绝对表述，但 Sicilia 返校为 2027-01-08 周五。it-en 自行在己版加了例外句，core 仍无此句；同族版以同一句子定稿。单在本版改会破坏 freeze/adjudicate——如需改，须 core-it 修 + 全族重同步，由协调员定夺（先例：it-en round3 同类 core 层开放项不阻本版定稿）。
2. **E TU? 称呼不一致（版内开放项，非错误）：**P2/P3/P4 用非正式 `Напиши`，新加的 P5 跟进句用正式 `Напишите`。两句各自语法正确、意思清楚；是否统一由协调员定夺（FIX-LOG 已记）。本轮未改。
3. TO-FILL 7 处待 12-06 填数轮补数（§6），非缺陷。

## 11. 工作记录

- 本轮未改源码、未重渲染、未 commit、未 push、未跑 `lint --write`、未碰推循环与 stash。
- 门禁日志与 JSON：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-it-ja-ru-round2/`（`gates-ru.json`、`pdf-gates-ru.json`、`adjudicate-ru.log`、`run-gates-round2-ru.out` 等；门禁前后 72 文件 SHA 复核零改动；注：`gates-ru.json` 内 adjudicate 一栏仍为首跑 rc=1 的 harness 缺陷记录，重跑 PASS 以 `adjudicate-ru.log` 为准）。
