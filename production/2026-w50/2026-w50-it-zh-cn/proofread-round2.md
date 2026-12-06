# 校对报告 · 第 2 轮 — 2026-w50 it-zh-cn

**结论：未定稿（1 项问题）**

- 版：it-zh-cn（目标语意大利语，读者母语简体中文），VOL.7，刊期 2026-12-07–2026-12-13
- 渲染：fix1 重渲染 2026-12-05 04:25 UTC；核心：core-it build 14（fix8）
- 校对：独立第 2 轮，怀疑视角；日期 2026-12-05（America/Toronto 2026-12-04 夜）
- 纪律：未改任何生产文件，未渲染，未取锁，未跑 lint，未做 git 操作，未碰其他版/其他周，未碰 rebase 状态。未运行 dump_reg.py，未 import content*.py。本文件为唯一新增生产文件；其余工作产物只在 `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-it-zh-cn-round2/`（门禁日志、PDF 文字层、notes.md）。
- 轮次：盘上已有 proofread-round1.md，本轮为第 2 轮；scratch 目录未被占用，未改名。

## 三产物 SHA 核对（与 FIX1-LOG 一致，全部通过）

| 产物 | 大小 | SHA-256 | 核对 |
|---|---|---|---|
| 印刷 PDF `La-Lucerna-VOL7-it-zh-cn.pdf` | 13,333,837 B | `3b38f0d63c0f1313c8d3c7e1a37b85cbcc680d34d16e6760071b1f23ed576aa0` | ✓ 一致 |
| 网页 PDF `La-Lucerna-VOL7-it-zh-cn-web.pdf` | 1,375,925 B | `81d2ebba39df77c0a0a1eb1cbce407f41664a29e38db6728a0cbe9bc557ebd06` | ✓ 一致 |
| 正文 `2026-w50-it-zh-cn.text.md` | 43,989 B，1329 行 | `2fd04aa83f5342fbd95cd9914d76f18acaef48360d6ce0e6fbdfb69dbeedbcbc` | ✓ 一致 |

## P-01–P-06 复核（全部落地）

### P-01（重大）· freeze baseline —— 已解决 ✓

- 本轮独立重跑 `freeze.py baseline`：**8/8 SVGs byte-identical，rc=0**；核心 SVG 前后重哈希确认未动。
- 核心 p2 现为重制一致（18.20 不一致已消除），与 FIX1-LOG 所述一致。

### P-02（重大，潜伏）· P6 排名句 —— 已解决 ✓，兼纠正 round1 点名核查①

- 成品三处一致：`content56.py:184` 源码、`text.md:717`、P6 SVG 与 P6 卡片均印 **`Nel ranking stagionale l'Italia è 6ª con 9,214 punti.`**；全文 `7ª` 0 命中（text.md、8 个 SVG、PDF 文字层三处核查）。
- **本轮独立外核（2026-12-05 新鲜搜索）支持 6ª，撤销 round1 点名核查①的"7ª 正确"结论**：Football Italia 2026-11-26 报道（欧冠第 5 轮后快照）："Italy remain sixth … England 10.500, Portugal 9.900, Belgium 9.600, Germany 9.571, Turkiye 9.500, Italy 9.214, Spain 9.125"，多家转载一致。round1 引用的 tips.gg 数字（England 10.708、Spain 9.281）是 MD6（12 月 9–10 日）之后的表，西班牙其时反超意大利——与本版文章时态不符（文章写于 MD6 之前，"La 6ª giornata è l'8 e il 9 dicembre"）。协调员 01:50 裁定（6ª 正确）属实。
- 框题 "L'Italia insegue il quinto posto" 与第 6 名自洽（追赶第五名）。源码与成品一致，潜伏缺陷已消除，无需再改。

### P-03（轻微）· 答案 100 繁体字 —— 已修复 ✓

- `text.md:1225`：`100. scaglione — 所得税第二档级距扩大至55,000欧元（第9条）。`；全文 `階` 0 命中；P8 卡片目检确认（"所得税第二档级距扩大至55,000欧元（第9条）。"清晰可读）。"流水"译法亦已修正。

### P-04（轻微）· P8 答案 117/118/119 —— 已修复 ✓

- `text.md:1263/1265/1267` 与 P8 卡片均带中文：
  - `117. A — 米兰大教堂圣诞市场12月1日开市。`
  - `118. B — 圣雷莫青年组决赛在12月11日周五。`
  - `119. A — 预算法案修正案约6,558条。`
- 与相邻 116/120 体例一致。

### P-05（轻微，SOP §8.1）· P4 Nota "il girone" —— 未动，已知待修项，不计为新问题

- 仍在：P4 译注栏 `la capolista · il pareggio · la rimonta · il girone · i rigori`（`text.md:413`）。
- 本轮精确核查：P4 全页 "girone" 仅出现 1 次，即 Nota 行本身；除 Nota 行外，P4 正文、练习 A–D、赛程表均无该词。属核心层待 fix9 项，按任务指令不重复计为问题。

### P-06（轻微，目检）· E TU? 框中文句号孤立 —— 已修复 ✓

- **P2**：SVG 文本元素实测三行（数字为独立元素，已拼合核对）：`圣母节桥周你做什么？写两句意大利语寄` / `给编辑部，最好的将登载在第8期第7版读` / `者来信栏。`——末行句号有所依附；P2 卡片目检确认。
- **P5**：SVG 实测单行 `最喜欢哪位年轻歌手？写两句意大利语。`；卡片目检确认。
- **P5 同类桥接句**：SVG 实测单行 `用正文中的单词填空。注意有些词要用复数。`；卡片目检确认。
- **全版孤儿标点扫描**：8 个 SVG 中单字标点元素共 13 处（P7 8 处、P8 5 处），逐一按坐标核对：全部与同基线相邻文本紧贴（如 `giocherà ， vincerà ，`、`vedremo 。`、`… vinca 。`），为拆分渲染产物、视觉上已依附，无真孤儿。

## 问题清单

### P-07（轻微）· P8 答案附录 137/138/140 仍为意大利语-only 解释，与同组 139 不一致

- 位置：`text.md:139` 所在答案组 E（TROVA L'ERRORE），P8 卡片答案附录"— 第 8 版 —"区；源码层为 `content8.py` 答案串（本轮只报告，不改源码）。
- 现状（text.md 与 P8 卡片一致）：
  - `137. Il sorteggio — «sorteggio» è maschile → il sorteggio`
  - `138. le ferie — «ferie» è femminile plurale → le ferie`
  - `139. Domenica — 2026年12月13日是周日，不是周六。`
  - `140. avessi — Dopo «se» va il congiuntivo imperfetto → avessi`
- 证据：
  1. 同组四条中仅 139 有中文解释，137/138/140 无；139 的中文是 fix1 之后的状态——说明讲解层对本组并非"一律不译"，三条属遗漏而非设计。
  2. 全附录其余意大利语-only 条目均为裸动词变位键（16–20、40–43、60–64、76–79、93–96、101–103、105–107、109–111，形如 `sono — essere: i mercatini → sono`），无解释性从句；137/138/140 含解释性从句（`è maschile` / `è femminile plurale` / `Dopo «se» va il congiuntivo imperfetto`），与 P-04（117–119 整句未译）同类。
  3. P7 ERRORI TIPICI 对同一三处纠正均有中文版（"阳性，不是阴性。" / "阴性复数。" / B2 栏 se + 未完成虚拟式译注），补中文有现成措辞可循；核心 P8 原文三条亦为意大利语-only，属讲解层漏补，非核心错。
- 严重度：轻微（不影响答案键正确性，只影响中文读者对"为什么错"的理解）。
- 建议修法（供 fix 员定夺）：按 139 体例各补一句中文，如 137 补"阳性，不是阴性。"、138 补"阴性复数。"、140 补"«se»后面用未完成虚拟式。"；修后重渲 + 全部门禁 + 第 3 轮校对。

## 观察（不计为问题）

- O-1（round1 承接）：P1 日程 "GIO 10 — Coppe europee: Juventus, Milan e Atalanta in campo" 与本期自洽（P4 欧冠球队为 Como/Napoli/Inter/Roma，Juve/Milan/Atalanta 踢周四欧联/欧协联），无矛盾。
- O-2（round1 承接）：P6 框题 "L'Italia insegue il quinto posto" 与第 6 名自洽。
- O-3（round1 承接）：P2 第 1 栏末行 "E a scuola? Lunedì 7 dicembre le" 断在冠词后、续于第 2 栏（KIT 已披露为核心沿袭的悬行）；卡片目检确认存在，非本版新缺陷。
- O-4（round1 承接，本轮已解决关闭）：P7 下期预告 "Natale al cinema (16 dicembre): «Avengers: Doomsday» e «Dune – Parte Tre»"——本轮新鲜搜索：多家意大利信源一致确认两片均 2026 年 12 月 16 日（周三）在意大利上映（nssmag、youmark、cineverse、imoviez、wonderchannel、UCI Cinemas），round1 的"证据混杂"已消除，日期无误。
- O-5（round1 承接）：P3 "la Prima Diffusa … in circa 40 luoghi di Milano"，一信源作 "oltre 30 istituzioni culturali"——数字口径软差异，未记为问题。
- O-6（round1 承接）：P8 阅读 C 段 Anna 在罗马准备 cuccìa（西西里菜）——属构造练习文本，非事实主张。
- O-7（round1 承接）：P1 "«I Swear» al cinema"（12 月 9 日）等次要节目单条目未逐项外核，无矛盾发现。
- O-8（本轮新增观察）：P6 中栏译注框下有大片留白（round1 同记），属版式留白，非缺陷。

## 门禁逐项结果（全部独立重跑，工具为 tools/venv/bin/python）

| 门 | 工具/方法 | 结果 |
|---|---|---|
| freeze baseline 8/8 | `tools/freeze.py baseline`（--out 指本轮 scratch） | **PASS 8/8，rc=0**。核心 SVG 前后重哈希未动。见 P-01 |
| freeze diff 核心 vs 版 | `tools/freeze.py diff`（无 --strict-cjk） | **PASS rc=0**。新增 CJK 2450 字（round1 为 2411，+39 为 fix1 的 P-04 中文 + P-06 改写）；新增拉丁串 246（与 round1 相同）。p2 +51/-26、p5 +46/-26、p8 +721/-187，其余各页与 round1 相同 |
| p8 extract 150/150 | `tools/p8.py extract` | **PASS**。核心 150/150，本版 150/150 |
| p8 compare vs 核心 | `tools/p8.py compare` | **CLEAN**。missing=[]，extra=0，keydiff=[150]（Q150 写作题，无键，信息性） |
| occlusion audit | `tools/occlusion_audit.py`（--selftest） | **0 flags**，本版与核心各 0；自检 OK（6 类植入全部触发，干净对照静默） |
| boxtitle check | `tools/boxtitle_check.py` | **0 DEFECT**。24 标题，228 正文行（round1 为 229，桥接句由 2 行并为 1 行所致），0 OBSERVE，0 marginal |
| spill sweep | `tools/spill_sweep.py` | **0 SPILL**。29 框，86 候选，86 OBSERVE |
| print/web 文字层逐页一致 | pdftotext（raw + -layout） | **PASS**。raw 各 44,665 B，`cmp` 逐字节相同；-layout 各 100,415 B，逐字节相同。两 PDF 各 8 页，1462.5×2025 pt |
| P8 最小字号 ≥9.75pt | PyMuPDF 逐 span | **PASS**。print 与 web 各 833 spans，0 个低于 9.75pt；最小值恰为下限 9.75pt |
| .text.md 答案附录 150 distinct | 脚本统计 | **PASS**。150 个不同题号，missing=[]，extra=[] |
| 红线扫描 | 关键词扫描 | **0 命中**。Ucraina / Russia / Putin / guerra / Zelensky / NATO 各 0 次；无中国国内政治内容 |
| ABSTRACT.txt | 人工 | **PASS**。单行中文（259 B），无 ASCII 引号；与 round1 全文一致 |

## 三产物指纹（2026-12-05 实测 sha256sum，与 FIX1-LOG 一致）

| 产物 | 大小 | SHA-256（前 8 位） |
|---|---|---|
| 印刷 PDF `La-Lucerna-VOL7-it-zh-cn.pdf` | 13,333,837 B | `3b38f0d6` |
| 网页 PDF `La-Lucerna-VOL7-it-zh-cn-web.pdf` | 1,375,925 B | `81d2ebba` |
| 正文 `2026-w50-it-zh-cn.text.md` | 43,989 B，1329 行 | `2fd04aa8` |

## 150 题核对

- 150 题逐题由题干/正文/图表重推，答案键与核心键逐项比对，**全部一致**（Q150 写作题除外，无键）。
- 抽查要点：算术 35−33=2（85 题）、33+32=65（86 题）；比较级 più/meno/più bella/meglio（56–59 题）；虚拟式/条件式/将来时变位（93–96、101–112 题）；配对键 25c/26a/27d/28b、52d/53a/54c/55b、141b/142d/143c/144a；82 题 Falso（都灵电影节闭幕为 12 月 2 日，非 11 月 24 日）；17 题 "il mercatino del Duomo apre" 单数主语配 `apre`（正文复数 `aprono` 指 le casette，主语不同，答案无误）；140 题 "Se avrei tempo" 之错在 `avrei`，应为 `avessi`（未完成虚拟式）。
- 题型分布：单项编号 138 题 + 25–28、141–144 两组配对 = 150。
- Q150 范文脚本实数 **91 词**（SOP 80–100 词 ✓），见 P8 卡片。
- 答案附录 150 distinct，题号 1–150 无缺无重。

## 日期星期表（TZ='Europe/Rome'，`date -d` 核对，2026-12-05）

| 日期 | 星期 | 出处/用途 | 核对 |
|---|---|---|---|
| 2026-12-06 | 星期日 | 抽签日、周日 | ✓ |
| 2026-12-07 | 星期一 | 斯卡拉首演、圣安布罗焦、周一 | ✓ |
| 2026-12-08 | 星期二 | 圣母无原罪节 | ✓ |
| 2026-12-09 | 星期三 | 预算法案复会 | ✓ |
| 2026-12-10 | 星期四 | 欧联/欧协联、修正案截止 | ✓ |
| 2026-12-11 | 星期五 | Sarà Sanremo、乌迪内斯–弗罗西诺内 | ✓ |
| 2026-12-12 | 星期六 | 意甲第 15 轮周六场、周六表决 | ✓ |
| 2026-12-13 | 星期日 | 德比、圣露西娅、周日表决 | ✓ |
| 2026-12-14 | 星期一 | 意甲第 15 轮周一场 | ✓ |
| 2026-11-29 | 星期日 | BookCity 闭幕 | ✓ |
| 2026-11-30 | 星期一 | 意甲第 13 轮周一场、TotoFestival 数据日 | ✓ |
| 2026-12-01 | 星期二 | 意大利杯 16 强首场、米兰/罗马市场开市 | ✓ |
| 2026-12-02 | 星期三 | 意大利杯、都灵电影节闭幕 | ✓ |
| 2026-12-03 | 星期四 | 意大利杯、预算法案首轮表决 | ✓ |
| 2026-12-04 | 星期五 | 预算法案表决、Under 30 预演 | ✓ |
| 2026-12-05 | 星期六 | 桥周首日（dal 5 all'8，六至二） | ✓ |
| 2027-01-07 | 星期四 | 寒假返校 | ✓ |
| 2027-01-10 | 星期日 | 古比奥亮灯结束（正文未标星期，无误） | ✓ |
| 2027-11-22 | 星期一 | 下届 BookCity 开幕（2027 年 11 月 22–28 日） | ✓ |
| 2027-11-28 | 星期日 | 下届 BookCity 闭幕 | ✓ |
| 2026-11-23 | 星期一 | 意甲第 12 轮收官（蒙扎–佛罗伦萨） | ✓ |
| 2026-11-20 | 星期五 | 特伦托市场开市（正文未标星期） | ✓ |
| 2026-11-21 | 星期六 | 奥斯塔市场开市（正文未标星期） | ✓ |
| 1976-12-07 | 星期二 | 五十年前斯卡拉首播（正文未标星期） | ✓ |
| 2026-12-16 | 星期三 | 下期预告电影日、预算法案委员会收尾（正文未标星期） | ✓ |

P7 ERRORI TIPICI 三处故意错星期教学例（Lunedì 1º dicembre、Sabato 13 dicembre）为教学用例，正文已正确纠正（12 月 1 日为星期二，12 月 13 日为星期日），不计问题。P7 B2 栏 "Se avrei tempo" 为教学用例错句，正文已纠正，不计问题。

## Nota 词逐页核对

| 页 | Nota 词 | 核对 |
|---|---|---|
| P1 | sorteggio / testa di serie / girone | ✓ 均在本页正文出现 |
| P2 | ponte / ferie / patrono / casetta / presepe（练习 D）/ albero | ✓ 均在本页出现 |
| P3 | Prima / direttore（musicale）/ regia / cast / diretta | ✓ 均在本页正文出现 |
| P4 | capolista / pareggio（练习 B）/ rimonta（练习 B）/ rigori（正文）/ **il girone** | ✓ 前四项在位；**il girone 仅见于 Nota 行本身**（见 P-05，已知待 fix9） |
| P5 | finalista / brano / inedito / commissione / pronostico（正文为复数 pronostici） | ✓ 均在本页出现 |
| P6 | emendamento / scaglione / relatore / copertura / deficit | ✓ 均在本页出现 |
| P7 | 语法术语（futuro semplice / congiuntivo / periodo ipotetico）+ LA PAROLA girone | ✓ 均有中文译注对应；girone 见第 1 版 |

## 8 卡目检记录（逐张看过，`cards/*.png`）

| 页 | 卡片 | SHA 前 8 位 | 目检结果 |
|---|---|---|---|
| P1 | `p1-prima.png` | `33cc45e0`（与 round1 相同） | 通过。刊头、横幅、头条、练习 1–10、快问 7–10、页脚齐全，无溢出/重叠/压字 |
| P2 | `p2-vita.png` | `d8fe8e47`（fix1 后变化） | 通过。18.20 三处一致；第 1 栏末行悬句 "E a scuola? Lunedì 7 dicembre le"（O-3，核心沿袭）；E TU? 框中文三行末行 "者来信栏。"句号已依附（P-06 已修） |
| P3 | `p3-cultura.png` | `77cd6873`（与 round1 相同） | 通过。威尔第像、练习 29–46 齐全，无溢出/重叠/压字；E TU? 框中文句号依附 |
| P4 | `p4-sport.png` | `b54859b0`（与 round1 相同） | 通过。积分榜 7 行、第 15 轮赛程表、练习 47–64 齐全，无溢出/重叠/压字 |
| P5 | `p5-giovani.png` | `68f6f7e8`（fix1 后变化） | 通过。米娜像、练习 65–82 齐全；E TU? 框中文已为单行（P-06 已修）；练习桥接句已为单行 |
| P6 | `p6-approfondimento.png` | `ee4c2cbd`（fix1 后变化） | 通过。柱状图比例与分数一致（拉齐奥 35 最长、尤文 21 最短）；UEFA 框印 **6ª**；练习 83–100 齐全。中栏译注框下有大片留白，属版式留白（O-8） |
| P7 | `p7-lingua.png` | `3431ed99`（与 round1 相同） | 通过。曼佐尼像、ERRORI TIPICI（含中文纠正）、本周金句 8 条（中文释义+页码引用齐全，均逐字出自本期文章）、下期预告齐全，无溢出/重叠/压字 |
| P8 | `p8-valutazione.png` | `75a58595`（fix1 后变化） | 通过。练习 113–150、答案附录 150 条、范文齐全，无截断；答案 100 中文已修（P-03）、117–119 中文已补（P-04）；137/138/140 意大利语-only 肉眼确认（P-07） |

总评：8 页无溢出、无重叠、无压字、无压框线；页脚配对徽章 "La Lucerna 意大利语周报 VOL.7 正文意大利语 讲解简体中文" 8 页齐全。

## TO-FILL 登记（只登记，不填数；与 round1 相同，7 处）

`text.md` 内 TO-FILL 标记共 7 处，分属 5 项，与 KIT 一致：

| # | 事项 | text.md 行 | 状态 |
|---|---|---|---|
| 1 | 欧洲杯 2028 分组抽签结果（分组、对手、赛程、意大利首战） | 43、45 | 待填（抽签 12 月 6 日 18:00，成稿时未开奖） |
| 2 | 意甲第 13 轮周一两场比分（莱切–亚特兰大、卡利亚里–米兰） | 311 | 待填（12 月 1 日/11 月 30 日赛后，现已知 1–2、0–1，但本轮只登记） |
| 3 | 意大利杯 16 强三场结果（国米–热那亚、科莫–克雷莫内塞、尤文–萨索洛） | 405 | 待填 |
| 4 | 都灵电影节三竞赛单元获奖者 | 411 | 待填 |
| 5 | Sarà Sanremo 优胜者 + 其余 23 位 Big | 435、539 | 待填（12 月 11 日揭晓） |

## 全文精读备注

- `text.md` 1329 行逐行读过：意大利语正文拼写/性数/变位/标点未见错误；简体中文讲解层逐项对照，除 P-07 外未见错误。
- 意大利语细节抽查：`Stoccarda`（斯图加特意译）、`l'albero più grande del mondo`、`È bello che … porti`（虚拟式）、`Se avessi tempo, leggerei`（虚拟式未完成 + 条件式现在时）、`cinquant'anni fa` 省音、分数 `9,214` 千位点号，均正确。
- 本周金句 8 条逐条核对原文出处：P1 "L'Italia è testa di serie"、P2 "il ponte va dal 5 all'8 dicembre" / "Facciamo il ponte!"、P3 "la serata più importante dell'anno"、P4 "La Lazio vince 2–1 a Torino"、P5 "non c'è il televoto"、P6 "il calendario è stretto" / "approvato dal governo non vuol dire già legge"——全部逐字出自本期文章，页码引用正确。
- 8 页页眉/页脚、级别标（A2/A2→B1/B1/B2）、页码（第 1–8 版／共 8 版）齐全一致。
- 未发现内部结构语义外泄（无周次/语言代码、仓库链接、SOP/proofread 等内部流程词）；LETTERE DEI LETTORI 明确标注"编辑部示例：截稿时未收到真实来信"，无伪造读者来信。
- 数字自洽抽查：14 停课 + 7 开课 = 21 个大区/自治省；24 位 Big = 优胜者 1 + 其余 23；TotoFestival 30.7/22.8/22.5% 与 P5 一致。

## 事实外核摘要（2026-12-05 新鲜搜索，非旧结论）

- **UEFA 赛季排名**：见 P-02。Football Italia 2026-11-26（MD5 后）：意大利第 6，9.214 分；前五为英格兰 10.500、葡萄牙 9.900、比利时 9.600、德国 9.571、土耳其 9.500；西班牙 9.125 居第 7。✓ 6ª 正确。
- **下期预告电影**：见 O-4。Avengers: Doomsday 与 Dune – Parte Tre 均 2026 年 12 月 16 日在意大利上映，多家意大利信源一致。✓
- 其余事实（意甲第 13 轮比分与积分榜、第 15 轮赛程、欧冠第 5 轮、斯卡拉《奥泰罗》、Sarà Sanremo、TotoFestival、博尔查诺市场、预算法案数字、锡拉库萨圣露西娅、BookCity、古比奥）round1 已逐项外核通过；本轮重读全文未发现与之矛盾的新表述，不再重复外核。

## 待办（供协调员）

1. 本版内容：P-07（附录 137/138/140 补中文简析，体例同 139；P7 ERRORI TIPICI 已有中文措辞可循）——修后重渲 + 全部门禁 + 第 3 轮校对。
2. 核心层：P-05（P4 Nota "il girone"，待 fix9）仍待修。
3. 5 项 TO-FILL 按刊期填数后重跑全部门禁，再做一轮校对。
4. 注意：round1 点名核查①的结论（P6 应为 7ª）已被本轮新鲜外核推翻，6ª 为正确值；后续轮次不要再把 7ª 当作正确值复核。
