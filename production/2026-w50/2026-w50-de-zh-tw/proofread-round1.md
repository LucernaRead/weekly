# 2026-w50 de-zh-tw 第一轮校对报告（round 1，重派）

- **版次**：2026-w50-de-zh-tw（德语目标语 × 繁體中文读者，刊期 2026-12-07–2026-12-13，VOL.7）
- **校对员**：round 1（重派，独立完整一轮；前任做到 2026-12-01 02:45 后中断、无报告，本轮未沿用其结论，只取其门禁输出作参考）
- **校对时间**：2026-12-01（UTC 约 06:00–08:00）
- **校对对象**：本版 print PDF（渲染于 2026-12-01 02:22 UTC）与 web PDF；`.text.md` 全文 1193 行；cards/ 8 张卡面
- **工作日志**：`hidden_files/w50/scratch-de-zh-tw-proof1/worklog-round1-reprise.md`（本轮门禁输出后缀 `proof1b`）

## 结论：未定稿

**未定稿。** 本版繁中层本身没有发现版级问题（150 题逐题重推全对、全部星期+日期配对核实无误、繁中层无简体字渗漏、ABSTRACT 正确、全部门禁绿灯、8 张卡面无溢出无遮挡）。但 **5 项已知核心缺陷（K1、E1–E4）全部存在于本版已渲染的 PDF 中**，另有两处连带后果（Q91 答案键、B8 答案注 75）。本版 PDF 渲染于核心 fix1 落地（05:25 UTC）之前，尚未同步核心修复；须待核心 fix2 完成并重新同步+重渲染后，再做第二轮校对确认。

---

## 一、已知核心问题（全部核实存在于本版）

以下五项源自核心版 de-core，不列为本版（繁中层）问题；逐项在本版 print PDF 中核实存在，附公开来源核验与修复指向。

### K1 — P2 三处 "Mittwoch, dem 10. Dezember" 错误（2026-12-10 是星期四）

- **位置**：P2 正文 "…muss bis Mittwoch, dem 10. Dezember, kündigen."；右栏盒子 "Kündigen bis Mittwoch, 10. Dezember!"；页底 "Achtung: Die Kündigung … muss bis Mittwoch, dem 10. Dezember, bei der Bahn sein."
- **证据**（本版 print PDF 原文，三处均如此）：`Mittwoch, dem 10. Dezember` ×3。
- **核验**：`TZ=Europe/Berlin date -d 2026-12-10` = **Thursday**。同版 P3 "Am Donnerstag, dem 10. Dezember, startet „Der Kater mit Hut"" 与 P5 "Do 10.12." 均为星期四，版内自相矛盾。
- **定性**：核心事实错误（星期+日期配对错误），阻塞。
- **修复指向**：核心 fix1 已完成（core-de `content12.py` 三处 Mittwoch→Donnerstag；核心 P2 SVG 现为 `03559e46…`，核心 PDF 已于 05:25 UTC 重渲染落地）。本版须同步核心 P2 并重渲染。

### E1 — P6 "560,92 Milliarden Euro aus dem Entwurf ist falsch" 说反了

- **位置**：P6 正文 "Wichtig: Die Zahl 560,92 Milliarden Euro aus dem Entwurf ist falsch — sie war der Entwurf, nicht der Beschluss. Wer den Entwurf zitiert, zitiert einen alten Stand."；P7 金句 "Wer den Entwurf zitiert, zitiert einen alten Stand."（讲解 "草案還不是決議。"）。
- **证据**（本版 print PDF 原文）：同上。
- **核验**（公开来源）：
  - Bundestag 文本档案：2027 年联邦预算**政府草案（Regierungsentwurf）为 555,43 Mrd 欧元**；Drucksache 21/9062 是预算委员会**决议建议（Beschlussempfehlung）**，将 "555 435 744 000" 改为 "560 916 860 000"——即 560,92 Mrd 是预算委员会 11 月 13 日 Bereinigungssitzung 的数字，**不是草案数**。
  - 本版其余预算数字核实正确：2026-11-27（周五）90 分钟终辩、555,94 Mrd、316:260、无弃权、比 2026 年 +31,4 Mrd、dpa-AFX 317→316 更正。
- **定性**：核心事实错误（草案数与委员会数张冠李戴），阻塞。P7 金句同源错误。
- **修复指向**：核心 fix2 已改源码（`content34.py`）："Die Zahl 560,92 Milliarden Euro ist nicht der Regierungsentwurf — sie stand in der Beschlussempfehlung des Haushaltsausschusses (Drucksache 21/9062). Beschlossen wurden 555,94 Milliarden Euro. Wer 560,92 zitiert, zitiert einen alten Stand."；P7 金句改为 "Wer 560,92 zitiert, zitiert einen alten Stand."（讲解 "560,92 ist nicht der Beschluss."）。本版待同步。

### E2 — P4 DFB-Pokal 八分之一决赛 "wurde … gespielt" 时态错误（截稿时尚未开赛）

- **位置**：P4 "DFB-Pokal: Das Achtelfinale wurde am 1. und 2. Dezember gespielt — alle acht Ergebnisse erscheinen in VOL.8."
- **证据**（本版 print PDF 原文）：同上。
- **核验**（公开来源）：截稿时间为 2026-11-30（周一）；八场赛程为 12 月 1 日（周二 18:00 Kiel–Köln、Stuttgart–Dresden；20:45 Bayern–Hertha、Gladbach–Darmstadt）与 12 月 2 日（周三 18:00 Leverkusen–Leipzig、Kaiserslautern–Freiburg；20:45 Frankfurt–Dortmund、Bochum–Augsburg），截稿时一场未赛。"已赛"与"结果见 VOL.8"自相矛盾；本版其余各处对未出结果均诚实标注 "stehen noch aus" / "erscheinen in VOL.8"，此处是唯一破例。
- **定性**：核心事实错误（时态/截稿逻辑），阻塞。
- **修复指向**：核心 fix2 已改源码（`content56.py`）："Das Achtelfinale wird am 1. und 2. Dezember gespielt — alle acht Ergebnisse erscheinen in VOL.8." 本版待同步。

### E3 — P6 Bundesrat "muss sich noch … befassen — ein Termin stand nicht fest" 两处不实

- **位置**：P6 "Offene Frage: … Der Bundesrat muss sich noch mit dem Begleitgesetz befassen — ein Termin stand nicht fest."
- **证据**（本版 print PDF 原文）：同上。
- **核验**（公开来源）：
  - 预算陪同法（Haushaltsbegleitgesetz）为 **Einspruchsgesetz**：Bundesrat 同意**非必需**，只能提出异议（Einspruch einlegen）；"muss sich noch befassen" 误导为须经其同意。
  - 下一次 Bundesrat 全会**在截稿前已排定**：**2026-12-18（周五）**（Bundesrat Sitzungskalender；多来源一致）。"ein Termin stand nicht fest" 不实。
  - 本版 P6 其余数字核实正确：电税 20,50→1 €/MWh、居民 2,05→0,1 ct/kWh、含增值税约 2,3 ct、限至 31.12.2027、减收 4,98 Mrd、含糖饮料税、烈酒税 +20%、联邦养老补贴削减；3,500 kWh 家庭年省约 €81 与 baden24 表格值 80,50 € 一致。
- **定性**：核心事实错误（程序定性 + 日期未核实），阻塞。
- **修复指向**：核心 fix2 已改源码（`content56.py`）："Der Bundesrat befasst sich am Freitag, dem 18. Dezember, mit dem Begleitgesetz — seine Zustimmung ist nicht nötig, er kann nur Einspruch einlegen." 本版待同步。
- **连带后果 — Q91 答案键错误**：本版 Q91 题干 "Was gilt für den Bundesrat? A. Der Termin steht fest. · B. Ein Termin steht noch nicht fest. · C. Er hat schon zugestimmt."，本版答案键为 **B**（P8 答案 "91. B（日期未定）"），跟随有缺陷的正文；核心 fix2 已将键改为 **A**（题干不变）。同步时须一并改键。

### E4 — P5 词表 "der Pfeil — Darts-Wurf" 释义错误（镖 ≠ 投掷动作）

- **位置**：P5 JUGENDWÖRTER "der Pfeil — Darts-Wurf"；P8 答案注 "75. Pfeil (擲鏢)"。
- **证据**（本版 print PDF 原文）：同上。
- **核验**（公开来源）：Duden 定义 **Wurfpfeil** 为 "(zu einem Spiel gehörender) kurzer Pfeil, der geworfen wird"；Darts 即 "(Wurf)pfeil"。der Pfeil 是镖本身（物件），"Darts-Wurf" 是投掷动作。Q75 本身（"Bei Darts wirft man einen Pfeil"）答案正确，只有释义/注释错。
- **定性**：核心释义错误（词义），阻塞（虽小，但为词表教学内容）。
- **修复指向**：核心 fix2 已改源码（`content7.py`）：词表改为 "der Pfeil — der Wurfpfeil"；Q75 注释改为 "(der Wurfpfeil)"。本版同步时 P8 繁中注 "75. Pfeil (擲鏢)" 须相应改为 "75. Pfeil（鏢）" 之类。

---

## 二、版级问题（繁中层）：无

本轮对本版繁中层做完整一轮校对，**未发现版级问题**。核验范围与结果：

- **150 题逐题重推**：全部答案键核实正确（对题干、正文、图表逐项核对；含算术 Q16–20、Q56–59、Q86–88；配对题选项字母顺序对照 SVG 核对：Q25–28、Q52–55、Q141–144；P7 八句金句逐句对照本期正文原文，全部逐字一致）。唯一须说明的细微处：Q116 "schaut" 为唯一正确选项，因 Lena 第三人称单数的 "sehen" 应为 "sieht" 而非 "sehen"。
- **全部星期+日期配对**：以 `TZ=Europe/Berlin date -d` 逐项核对：2026-12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日；12-01 周二、12-02 周三、12-03 周四、12-04 周五、12-05 周六、12-06 周日；11-27 周五、11-29 周日（第一主日）、11-30 周一、12-18 周五、12-20 周日、12-21 周一、12-24 周四。**除 K1 外全部正确**。降临期日期：第一主日 11 月 29 日、第二主日 12 月 6 日、第三主日 12 月 13 日、第四主日 12 月 20 日，均为周日，正确。
- **繁中层**：全文 `.text.md`、SVG、print PDF 文字层扫描简体字表（为/说/读/对/个/这/学/过/还/让/时/实/广/长/门/开/关/会/国/华/马/乐/电话/语/体/头发/从来/两/见/观点/应当/无/爱/亲/达/运/连/远/选/发/后/里/么/干）——**零渗漏**；唯一出现的 "台" 在 "燭台"（烛台）中，繁体用法正确。P3 "發給我們" 等均为繁体（目检初读曾误读为简体，以字符扫描为准）。
- **ABSTRACT**：343 字节，无引号；"5559.4 億歐元" 正确（核心 ABSTRACT 的 "555.94 亿欧元" 10 倍错误未带入本版）；"150 道以本週話題為素材的練習" 符合 SOP 措辞。
- **事实逐项核查**（公开来源，全部正确，见第四节摘要）：德甲第 11 轮后积分榜、欧冠第 5 轮后积分、德甲第 13 轮赛程、女子手球欧锦赛（赛程、主教练 Markus Gaugisch、队长 Antje Döll、2025 世锦赛银牌）、"Der Kater mit Hut" 12 月 10 日（周四）德国上映、2026/27 圣诞假期（5 州 12 月 21 日、10 州 12 月 23 日、巴伐利亚 12 月 24 日，KMK 校历）、Spotify Wrapped（截至 11 月 30 日未确认、预测 12 月 2 日周三、自 2021 年起五期均为 11 月 29 日–12 月 4 日间的周三、统计 1 月 1 日至约 11 月中旬）、Dschungelcamp 第 20 季 2027 年 1 月、首次 18 集、主持 Zietlow/Köppen、截至 11 月 30 日 RTL 零确认、Bild 点名仅作未证实传闻（加 "soll"）、纽伦堡圣诞市场搜索量第一（Ferienwohnungen.de，2025 年 11/12 月每千居民搜索量：纽伦堡 1,345 / 亚琛 1,257 / 埃尔福特 1,236，版内已注明是搜索兴趣非游客数）、光明节 2026（12 月 4 日周五日落开始、12 月 12 日周六夜幕结束、第八支烛 12 月 11 日周五、两个安息日、共 36 支烛 + Schamasch）、冬季两项 Le Grand-Bornand 12 月 10–13 日（首场集体出发为 12 月 13 日周日）、飞镖世锦赛 12 月 11 日周五开赛、Alexandra Palace、首次启用 Great Hall、每场 5,000+ 观众、卫冕冠军 Littler、至少九名德国选手、抽签 11 月 30 日（本版诚实省略抽签结果）、Deutschlandticket（66,80 € 自 2027 年 1 月 1 日、2026 年 10 月 15 日前订户须于 11 月 30 日前同意否则 12 月 31 日解约、每月 10 日前可取消，均经 bahn.de 核实）、"约 60% 用 KI 工具找礼物"（Google Shopping Report 2026 / Google 官方博客同口径；另见"观察"第 3 条）。
- **TO-FILL 诚实标注**：本版 "voraussichtlich" 8 次、"stehen noch aus" 4 次、"erscheinen in VOL.8" 5 次、"Auslosung" 0 次、"nach dem 11. Spieltag" 2 次——未出结果处均已标注，抽签结果诚实省略；唯一破例是 E2（见上）。
- **读者面内部标签**：print PDF 文字层扫描 "TO-FILL" / "TODO" / "SOP" / "proofread" / "PLACEHOLDER" / "占位" 均为 0；"VOL.6" 仅出现 1 次，在 P7 编辑部说明 "上期（VOL.6）承諾的真實來信…" 中，属对读者的正常期号引用，非内部标签。
- **8 张卡面目检**：P1–P8 逐张看过（见第三节），无溢出、无遮挡、无文字压图、页脚完整（"第 N 頁／共 8 頁"）；P2 的 K1 三处、P4 的 E2、P5 的 E4、P6 的 E1/E3、P7 的 E1 金句、P8 的 Q91 键 B 与注 75 均在卡面上可见，与文字层一致。

---

## 三、卡面目检（8 张，逐张）

| 页 | 文件 | 结果 |
|---|---|---|
| P1 | p1-front.png | 干净。头版、头条、"DIE WOCHE IN ZAHLEN"、"JETZT ÜBEN"、"FRAGEN DER WOCHE"、"IN DIESER AUSGABE"、"DAS WORT DER WOCHE"、"KURZ & GUT"、BLITZQUIZ Q7–10 均完整，无溢出。图片说明 "19世紀的紐倫堡聖誕市集…" 换行正常。 |
| P2 | p2-leben.png | 干净，无溢出。K1 三处在卡面上可见（正文、右栏盒子、页底 Achtung）。练习 11–28 齐全。 |
| P3 | p3-kultur.png | 干净，无溢出。P3 "Am Donnerstag, dem 10. Dezember" 正确（与 P2 的 K1 形成版内矛盾）。图片 + 说明、练习 29–46 齐全。 |
| P4 | p4-sport.png | 干净，无溢出。E2 句在卡面上可见。第 2 栏首行 "erscheinen in VOL.8." 为第 1 栏段落的正常跨栏续接，非缺陷。赛程表、练习 47–64 齐全。 |
| P5 | p5-jugend.png | 干净，无溢出。E4 "der Pfeil — Darts-Wurf" 在 JUGENDWÖRTER 中可见。周计划表、图片 + 说明、练习 65–82 齐全。 |
| P6 | p6-vertiefung.png | 干净，无溢出。E1 与 E3 句在卡面上可见。价格走势条形图、"DIE ZAHLEN"、练习 83–100 齐全。 |
| P7 | p7-sprache.png | 干净，无溢出。E1 金句 "Wer den Entwurf zitiert, zitiert einen alten Stand." 在 "SÄTZE DER WOCHE" 中可见。三个小课、工具箱、读者来信、金句、纠错诊所、VOL.8 预告齐全。 |
| P8 | p8-uebungen.png | 干净，无溢出。练习 113–150、G 对话、H 写作、范文、全部答案（第 1–8 页）齐全；答案区小字密集但清晰可读。P8 最小字号实测 9.75pt（见门禁表）。 |

---

## 四、门禁结果（只读重跑，输出后缀 proof1b）

| 门禁 | 结果 |
|---|---|
| freeze baseline（核心 build 目录） | **8/8 SVG 字节一致**，rc=0 |
| freeze diff（核心 vs 本版） | 新增 CJK **2147**、新增拉丁字符串 **248**；全部非讲解层差异恰为 K1/E1–E4（P2 星期四/星期三 ×3；P4 "wird"/"wurde"；P5 "der Wurfpfeil"/"Darts-Wurf"；P6 Bundesrat 12 月 18 日 + 新增 E1 句；P7 金句 + 讲解；P8 答案注 75） |
| p8 compare（核心 vs 本版 P8） | **CLEAN，150/150 已注，missing=[]，extra=0，keydiff=[91]**（核心键 A、本版键 B，E3 连带） |
| occlusion audit（--core core-de/svg） | 自测通过（6 类植入全部触发、干净对照静默）；**0 flags**，核心 0，新增 vs 核心 0 |
| sweep_text_overflow | **0 flags**（right>1890 或 y>2690） |
| print/web 文字层 | 各 **46,619 字节，字节一致**；均为 8 页，1462.5 × 2025 pt |
| P8 最小字号（PyMuPDF） | print 与 web 均为 **9.75pt**（恰在下限） |
| print SHA-256 | `53a53b872d079d722378da4caed39bf58192b95bd88744222306024786ae4eed`（16,113,500 B） |
| web SHA-256 | `c45c05ef720c10e9e830f1c807fcea3a23d335e8a01644bf71984cbd49704149`（2,132,630 B） |

---

## 五、观察（非阻塞、不列入问题清单）

1. **P1 无首字下沉（drop cap）**：SOP §1.1 要求 lead 段首字下沉；本版 P1 沿用核心版式，无 drop cap。核心 KIT §8 已将其列为协调员事项（非本版新增、非本版可单修），此处仅记录、不作版级问题。
2. **手球德国–塞尔维亚 12 月 6 日开球时间**：handball-world.news 与球迷站称 18:00（本版值），ran.joyn.de 称 15:30，存在来源冲突；核心 KIT §2 T6 已裁定为 18:00，本版沿用裁定，不作问题。
3. **"约 60% 用 KI 工具" 的调查期**：Google 官方博客与本版口径一致（"rund 60 %"）；etailment 指出该 Ipsos 调查实地为 2025 年 10 月–2026 年 1 月（即 2025 年圣诞季）。本版未声称调查期为 2026 年，且与 Google 官方表述一致，不作问题；仅作记录。
4. **核心 fix2 进行中**：本轮校对时核心源码已改（05:42–05:46，`content34.py` / `content56.py` / `content7.py`），核心 SVG 已更新（P4 `6345f1f2…`、P5 `c6016125…`、P6 `30b1be21…`、P7 `7d41baa9…`、P8 `8b7d9c89…`，均异于 02:44 基线），但核心 PDF 仍为 05:25 的 fix1 渲染，fix2 渲染待完成。本版同步须待 fix2 渲染落地后进行。

---

## 六、来源（公开核验所用）

- Bundestag 文本档案（2027 预算草案 555,43 Mrd）与 Drucksache 21/9062（决议建议 560 916 860 000）
- bahn.de：Deutschlandticket 66,80 €（2027 年 1 月 1 日起）、30.11.2026 同意截止、每月 10 日前取消
- DFB 赛程（sportradar / langerball / coppadiem）：DFB-Pokal 八分之一决赛 12 月 1–2 日
- Bundesrat Sitzungskalender（baden24 / innoo / ev.guru）：下次全会 2026-12-18（周五）；Einspruchsgesetz 程序定性
- Duden / DWDS：Wurfpfeil、Darts 定义
- Hebcal / muenchen.de：光明节 2026（12 月 4 日日落–12 月 12 日夜幕，第八烛 12 月 11 日）
- KMK Ferienkalender：2026/27 圣诞假期分州日期
- Google 官方博客（blog.google）与 etailment：Google Shopping Report 2026（约 60% KI 工具；PS5 / iPhone 18 Pro / Switch 2 为 Black Friday 搜索前三）
- DHB / kicker / handball-world：Antje Döll 队长、Markus Gaugisch 主教练、2025 世锦赛银牌（决赛 20:23 负挪威）
- 各联赛官方积分榜（截至 2026-12-01 更新）：德甲第 11 轮后、欧冠第 5 轮后
- 日历核对：`TZ=Europe/Berlin date -d`（全部星期+日期配对，见第二节）
