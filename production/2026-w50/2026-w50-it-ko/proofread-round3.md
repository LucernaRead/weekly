定稿

# 校对报告 — Lucerna Weekly 2026-W50 it-ko（第 3 轮，独立全量校对）

- **版**：it-ko（目标语意大利语，读者母语韩语），刊期 2026-12-07–2026-12-13，VOL.7
- **校对对象**：`production/2026-w50/2026-w50-it-ko/` —— 现盘产物为 it-sync-C 于 2026-12-05 10:55 UTC 重渲染（fix9+fix10 同步后），即 print PDF `La-Lucerna-VOL7-it-ko.pdf`、web PDF `La-Lucerna-VOL7-it-ko-web.pdf`、文本 `2026-w50-it-ko.text.md`、8 张渲染卡 `cards/p1-prima.png` … `cards/p8-valutazione.png`、8 页 SVG `svg/`
- **核心对照**：`production/2026-w50/core-it/`（build 16，fix9+fix10；实测 SHA 见 §1）
- **校对员**：独立校对员（与构建者、fix1 修复员、round1/round2 校对员、it-sync-C 同步员及核心各轮校对员均无关；只认渲染成品，持怀疑视角；不采信任何旧结论，round1/round2、FIX1-LOG、WEEKLY-KIT、SYNC-LOG/WORK-LOG 仅作待复核的线索）
- **依据**：`SOP.md` 全文（§8 校对闭环、§1.1 视觉规范、§5 题量、附则一几何审计）+ 本轮独立实测
- **校对日期**：2026-12-05
- **纪律**：未改任何生产文件，未渲染，未跑 lint，未做 git 操作，未运行 dump_reg.py，未直接 import 任何 content*.py；只写本文件与 goals scratch 门禁日志（`hidden_files/w50/scratch-it-ko-round3/`）；未碰 `hidden_files/w50/ledger.md` 与 `run-log.md`；未碰 stash、推循环、其他周
- **前情**：盘上 round2（04:20，定稿）针对的是 fix1 04:07–04:09 产物（print `5d6cdc49…` 13,289,030 B）；其后 it-sync-C 于 10:55 重渲染（同步核心 fix9 的 5 处正文新句 + fix10 的 Q18 题干），三产物 SHA 全部改变，round2 结论已过期。本轮对现盘产物全量重校。

## 结论：定稿（0 项实质问题）

按 SOP §8，本轮完整独立全量校对零实质问题：150 题逐题重推一致（§4），日期星期、Nota 词、FRASI 引文、8 卡目检、TO-FILL、ABSTRACT 均无问题（§5–§8），门禁 9 项全部通过（§3），fix9+fix10 的 6 处同步改动全部在成品中落地且与核心逐字一致（§2）。round1 的 D1–D6、round2 的定稿结论在本轮现盘产物上全部复核无变化。

**观察项 O1–O7（不计为问题，见 §9）**：其中 O6 为 KIT 文档滞后——`WEEKLY-KIT.md` 仍登记 fix1 04:09 的三产物 SHA 与核心 build 14 指纹，与现盘 10:55 产物及核心 build 16 不符。**定稿针对的是本报告 §1 实测 SHA 的现盘产物**；KIT 须在入仓前由协调员按 §1 实测值刷新（只改 KIT 文字，不动产品字节，不触发重渲染；`insert.py` 按 AGENTS.md 从最终 web PDF 实测 pin，不受滞后 KIT 影响）。O6 按 round1 O6 的先例列为观察项，不阻塞定稿。

## 一、三产物 SHA-256 与大小实测（与 KIT/FIX1-LOG 所载逐项核对）

| 产物 | 大小 | SHA-256 | 核对 |
|---|---|---|---|
| print PDF `La-Lucerna-VOL7-it-ko.pdf` | 13,289,250 B，8 页 | `acf80b64f4082e77bb8e7c7f47cc84ddfef33753a258ccf1a37e7b6d9451b89a` | 与 KIT/FIX1-LOG 所载 fix1 值（13,289,030 B，`5d6cdc49…`）**不符**——现盘为 10:55 重渲染；与 `scratch-it-sync-C/render-C9-ko.log` 的 post-sync SHA **逐字节一致** ✓ |
| web PDF `La-Lucerna-VOL7-it-ko-web.pdf` | 1,272,700 B，8 页 | `a03227d7104ef07b6bb9f9ccd8957a5f2c6027faf1cd531c8202ff747660a26c` | 同上（KIT 载 1,272,492 B，`8b55c976…`）；与 render-C9-ko.log post-sync SHA 一致 ✓ |
| 文本 `2026-w50-it-ko.text.md` | 46,827 B，1329 行 | `184e5c926d6433cea1f209416fab18a68cb897ee03466b6961762390a6d88e42` | 同上（KIT 载 46,466 B，`6409f6ec…`，1329 行）；与 render-C9-ko.log post-sync SHA 一致 ✓ |

- 8 张卡合计 7,289,581 B（KIT 载 7,235,024 B，滞后，见 O6）；单卡 mtime 均为 2026-12-05 10:54–10:55，与 10:55 渲染一致。
- 核心对照实测（build 16，未动）：print 12,066,379 B `0b566ad7d79ce468e81597f625bd155950bc10dddaafdf5cd9406666d8e4cfd1`；web 1,067,157 B `719354c1ad005ba953ad40637ebacd26b686498f67f8beb1fb918b44d547a41c`；text 44,032 B `90914e8432e379ddd32433da255cea74787aeeebf5c0c1f700464c9706f6b622`——与 `core-it/FIX10-LOG.md` §4 所载 build 16 值逐字节一致；核心 SVG 哈希 p1 `016f81b8…`、p2 `45f190bd…`、p3 `7ea74521…`、p4 `565470fd…`、p5 `1be4e8f6…`、p6 `68758d92…`、p7 `cbd003e1…`、p8 `71ddf923…`，与 FIX10-LOG 一致。
- 本版无独立 `SYNC-LOG.md`（版目录内不存在；`scratch-it-sync-C/SYNC-LOG.md` 是 it-zh-tw 的，见 O7）。同步记录见 `scratch-it-sync-C/WORK-LOG.md`（ko 条目 10:53–13:17，仅作线索）。

## 二、fix9+fix10 同步改动逐项复核（6 处，成品四处一致：SVG + .text.md + print 文字层 + 卡片目检）

核心 fix9（5 处正文新句，R2-1 Nota 词入正文）+ fix10（Q18 题干加动词提示）均已同步进本版源码并在 10:55 产物中落地；与核心 `2026-w50-it.text.md`（build 16）逐字一致，各 ×1：

| # | 改动 | 本版位置 | 核对 |
|---|---|---|---|
| S1 | P2 新句 «In molte piazze c'è anche il presepe, con le statuine e le luci.» | p2 SVG / text.md / print P2 / 卡 P2 | ✓ 在位；旧裸句 0 处。通用真陈述（意大利广场圣诞 presepe），无新事实 |
| S2 | P4 «…Sassuolo–Napoli 0–0 — due pareggi senza gol.» | p4 SVG / text.md / print P4 / 卡 P4 | ✓ 在位。纸面自洽：P4 赛果中两场 0–0（Venezia–Bologna 0–0、Sassuolo–Napoli 0–0），均为无进球平局 |
| S3 | P4 «La Roma, seconda a due punti, sogna la rimonta sulla Lazio capolista.» | p4 SVG / text.md / print P4 / 卡 P4 | ✓ 在位。纸面自洽：classifica Lazio 35、Roma 33，相差 2 分（Q85 已验 35−33=2）；前瞻编辑句，未编造赛果 |
| S4 | P4 «Domenica 6 dicembre, a Belfast, l'Italia scopre il girone di Euro 2028: i dettagli sono a pagina 1.» | p4 SVG / text.md / print P4 / 卡 P4 | ✓ 在位。日期/地点与 P1 一致；2026-12-06 为星期日（`date -d` 已验，§5）；跨页引用先例成立 |
| S5 | P6 «Ogni misura deve avere la sua copertura: i soldi per pagarla devono essere già previsti.» | p6 SVG / text.md / print P6 / 卡 P6 | ✓ 在位。前半句与 Q99 答案键逐字一致；后半句为通用预算规则，无新事实 |
| S6 | Q18 题干 «Noi ___ (andare) al mercatino di Bolzano.» | p2 SVG / text.md / print P2 / 卡 P2 | ✓ 在位；旧裸题干 «Noi ___ al mercatino di Bolzano.» 全版 0 处；答案键 `andiamo` 未变（§4 Q18） |

- 同步前后 SVG 变化面：仅 p2、p4、p6 改变（与 `presync-svg-it-ko.txt` → `postsync-svg-C9-ko.txt` 一致）；p1、p3、p5、p7、p8 与 fix1 产物逐字节相同。
- 6 处改动未波及任何题键：`p8.py compare` CLEAN（§3 G3）；P8 SVG 与 fix1 产物逐字节相同（`dc9097d81d179ec93a93d08e734f602ab69497bcf1961d81118ad4f19baf5497`）。
- D1–D5（round1）复核无变化：P6 `6ª con 9,214` ×1、`7ª` 0 处；`나흐`/`젖은` 0 处、`나흘` 3 处、`젊은` 2 处；P1 masthead `매주 이탈리아어로` 在位、旧译 0 处；P8 附录 117–119 韩语讲解在位（§8 卡面记录）；P2 `18.20` ×3、`17.30` 0 处。

## 三、门禁逐项结果（全部独立重跑，Python 一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`；输出在 `goals/.../hidden_files/w50/scratch-it-ko-round3/`，脚本为 `gates-round3.sh`，由 round2 脚本改址复用）

| # | 门禁 | 结果 | 证据 / 说明 |
|---|---|---|---|
| G1 | freeze.py baseline 8/8 | **通过 8/8** | `g1.log`：`baseline: 8/8 SVGs byte-identical`，p1–p8 全 OK；核心 SVG 渲染前后未变（integrity 行确认）；核心哈希与 build 16 一致（§1） |
| G1b | freeze.py diff 核心 vs 本版 | 通过 | `freeze-diff-ko.json`：新增 CJK **2981 字**、新增 Latin 串 **240**，与 round2 实测完全一致（fix9/10 新句在核心与本版共有，不增差分）。removed/added 串已逐条核过——全部是讲解层（核心意大利语注释/题干说明 → 本版韩语注释；答案键动词形、语法标签 `(passato prossimo)`/`(imperfetto)`/`(futuro semplice)`、`(Pagina N)`、VOL.7/VOL.8、`RISPOSTE`、`LA PROSSIMA SETTIMANA` 等）与家具串（`Pagina N di 8`、`SETTIMANALE ITALIANO VOL.7`、`SPIEGAZIONI IN ITALIANO`、`TESTI IN ITALIANO`）；**无新增意大利语目标语正文句、无删失意大利语正文句**。注：P1 removed «Il girone dell'Italia si è conosciuto domenica 6 dicembre, alle 18, a Belfast.» 是核心 LA PAROLA 栏的意大利语讲解句，本版对应为韩语 «“il girone”: 조. 일요일 저녁 6시, 벨파스트에서 이탈리아의 조가 정해져요.»，事实一致 |
| G2 | p8.py extract 150/150 | **通过** | `p8-extract-ko.json`，150/150 noted，set 1–150 |
| G3 | p8.py compare vs 核心 CLEAN | **通过** | `p8-compare-ko.json`，missing=[]，extra=0，keydiff=[150] 仅 Q150 答案指向模范答案（信息性，与 round1/round2 同） |
| G4 | occlusion_audit.py 0 flags | **通过** | `occlusion-ko.json`；本版 0、核心 0、NEW vs 核心 0；自测 6 类 planted 缺陷均触发、干净对照静默 |
| G5 | boxtitle_check.py 0 DEFECT | **通过** | `boxtitle-ko/`，32 标题，310 正文行，0 OBSERVE，0 marginal |
| G6 | spill_sweep.py 0 SPILL | **通过** | `spill-ko/`，29 框，131 候选，131 OBSERVE，0 SPILL |
| G7 | print/web 文字层逐页一致 | **通过** | pdftotext 逐页比对，8 页逐字节相同：p1 4970、p2 5202、p3 4909、p4 4833、p5 4113、p6 5059、p7 4966、p8 13610 B；合计 47,662 B（较 round2 的 47,284 B +378 B，恰为 fix9 5 句 + fix10 题干所致：p2 +83、p4 +203、p6 +92，其余页不变）；两 PDF 均为 8 页，页尺寸 1462.5×2025 pt。`txt-print/`、`txt-web/` |
| G8 | P8 最小字号 ≥ 9.75pt | **通过** | PyMuPDF 实测 print 与 web 均为 **9.75pt**（恰为 §1.1 下限，与核心相同） |
| G9 | .text.md 答案附录 150 distinct | **通过** | 附录（`RISPOSTE　정답` 起）编号行 150 条，distinct 150，missing=[]，extra=[]；全文 `^\d+\. ` 共 300 行（题干 150 + 附录 150；P8 题干 113–150 逐行核过在位，25–28/52–55/141–144 为范围行） |

**附：冻结裁决 adjudicate（不在本次门禁清单内，额外重跑，供参考）**：用本轮新鲜 `freeze-diff-ko.json` 重跑 `adjudicate_it_c.py ko` → **Layer B（渲染串）0 未解释 / 0 未解释，干净**；**Layer A（源码字面）flagged 12 条**，verdict FAIL（rc=1），日志 `adjudicate-ko-round3.log`。12 条与 FIX1-LOG 所列逐字相同，**全部恰为 D2–D5 的修正字面本身**（REMOVED 3 条为 117–119 的意大利语旧 note；ADDED 9 条为 `GIOVANI　젊은이`、`OGNI SETTIMANA IN ITALIANO　매주　이탈리아어로`、117–119 三条韩语讲解、`어떤 젊은 가수가…`、나흘 ×3）。原因：裁决池（`tables_ko.py` SEG/EVOUS_EXTRA、`furniture_it_c.py` FURN['ko'] band_titles）仍存旧的错误字面，未随修正更新——池过期，不是内容缺陷；与 round2 的处理一致（不列为门禁），留待协调员决定是否由 fan-out 侧统一更新池。

## 四、150 题逐题重推核对

- 150 题全部按题干/正文/图表重新推导，与 P8 RISPOSTE 附录逐项比对，**全部一致**；无编号空缺、重复；页分布与 KIT 宣称一致（{1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}，合计 150；按题号段独立验过：P1 1–10、P2 11–28、P3 29–46、P4 47–64、P5 65–82、P6 83–100、P7 101–112、P8 113–150）。分级 A2 47 / B1 70 / B2 33；model words 91。
- 逐题结论（键 = 附录答案；每题均已重推）：
  - P1：1. 6 ✓ · 2. girone ✓ · 3. testa ✓ · 4. marzo ✓ · 5. Belfast ✓ · 6. 35 ✓ · 7. B ✓ · 8. B ✓ · 9. C ✓ · 10. A ✓
  - P2：11. 8 ✓ · 12. 7 ✓ · 13. 112 ✓ · 14. 750 ✓ · 15. 14 ✓ · 16. sono ✓ · 17. apre ✓ · 18. andiamo ✓（新题干 `(andare)`，键未变）· 19. accendiamo ✓ · 20. dura ✓ · 21. B ✓ · 22. A ✓ · 23. C ✓ · 24. B ✓ · 25. c ✓ · 26. a ✓ · 27. d ✓ · 28. b ✓
  - P3：29. B ✓ · 30. C ✓ · 31. A ✓ · 32. B ✓ · 33. A ✓ · 34. Prima ✓ · 35. regia ✓ · 36. diretta ✓ · 37. cast ✓ · 38. processione ✓ · 39. bilancio ✓ · 40. ha aperto ✓ · 41. è andata ✓ · 42. portava ✓（imperfetto，习惯性）· 43. si è chiusa ✓ · 44. La Scala apre la stagione con Otello. ✓ · 45. Santa Lucia è domenica 13 dicembre. ✓ · 46. La diretta è su Rai 1 dalle 17.45. ✓
  - P4：47. B ✓ · 48. B ✓ · 49. A ✓ · 50. C ✓ · 51. B ✓ · 52. d ✓ · 53. a ✓ · 54. c ✓ · 55. b ✓ · 56. più ✓ · 57. meno ✓ · 58. più bella ✓ · 59. meglio ✓ · 60. ha vinto ✓ · 61. ha segnato ✓ · 62. sono arrivati ✓ · 63. abbiamo guardato ✓ · 64. ha pareggiato ✓（Napoli 2–2 Manchester，见 P4 正文）
  - P5：65. B ✓ · 66. B ✓ · 67. C ✓ · 68. A ✓ · 69. A ✓ · 70. finalisti ✓ · 71. brano ✓ · 72. commissione ✓ · 73. vincitore ✓ · 74. direttore ✓ · 75. canzoni ✓ · 76. vedremo ✓ · 77. ci sarà ✓ · 78. canteranno ✓ · 79. durerà ✓ · 80. Vero ✓ · 81. Falso ✓ · 82. Falso ✓（Torino FF 闭幕 12 月 2 日，非 11 月 24 日）
  - P6：83. B ✓ · 84. A ✓ · 85. B ✓（35−33=2）· 86. A ✓（33+32=65）· 87. B ✓ · 88. A ✓（图表注 «dati reali»）· 89. B ✓ · 90. A ✓ · 91. A ✓ · 92. B ✓ · 93. cambi ✓ · 94. voti ✓ · 95. trovi ✓ · 96. decida ✓ · 97. manovra ✓ · 98. deficit ✓ · 99. copertura ✓（与 S5 新句逐字一致）· 100. scaglione ✓
  - P7：101. giocherà ✓ · 102. vedremo ✓ · 103. vincerà ✓ · 104. B ✓ · 105. porti ✓ · 106. vinca ✓ · 107. sia ✓ · 108. B ✓ · 109. cambierebbero ✓ · 110. leggeremmo ✓ · 111. avessi ✓ · 112. B ✓
  - P8：113. A ✓ · 114. B ✓ · 115. A ✓ · 116. A ✓ · 117. A ✓ · 118. B ✓ · 119. A ✓ · 120. B ✓ · 121. B ✓ · 122. A ✓ · 123. A ✓ · 124. B ✓ · 125. B ✓ · 126. B ✓ · 127. B ✓ · 128. B ✓ · 129. B ✓ · 130. A ✓ · 131. A ✓ · 132. A ✓ · 133. Venerdì è l'11 dicembre. ✓ · 134. Il sorteggio è a Belfast. ✓ · 135. A che ora è la Prima? ✓ · 136. Il mercatino apre a Bolzano. ✓ · 137. Il sorteggio ✓ · 138. le ferie ✓ · 139. Domenica ✓（2026-12-13 为星期日，见 §5）· 140. avessi ✓ · 141. b ✓ · 142. d ✓ · 143. c ✓ · 144. a ✓ · 145. A ✓ · 146. A ✓ · 147. B ✓ · 148. A ✓ · 149. A ✓ · 150. 模范答案逐词数 = **91 词**（脚本独立重数，与宣称一致；80–100 词要求内）
- 配对题选项与答案集一致：Q25–28（il ponte=c、la casetta=a、il presepe=d、l'albero=b）、Q52–55（capolista=d、rigore=a、pareggio=c、rimonta=b）、Q141–144（sorteggio=b、capolista=d、presepe=c、Avvento=a）。
- D1 的排名错误不波及任何题键（Q83–88 考 P6 积分柱状图，与排名无关）；S1–S6 同步改动中仅 S5 与题键相关（Q99 `copertura`，正文新句与键逐字一致，无冲突）。

## 五、日期星期核对表（TZ='Europe/Rome'，`date -d` 独立实测）

| 日期 | 星期 | 版内表述 | 核对 |
|---|---|---|---|
| 2026-11-22 | 星期日 | BookCity 闭幕周日（11-22–28 下届） | ✓ |
| 2026-11-23 | 星期一 | 12ª giornata 周一收官（Monza–Fiorentina） | ✓ |
| 2026-11-27 | 星期五 | Bolzano 开市 | ✓ |
| 2026-11-29 | 星期日 | BookCity 闭幕；13ª giornata 周末 | ✓ |
| 2026-11-30 | 星期一 | 周一补赛 Lecce–Atalanta、Cagliari–Milan；Prima Diffusa 起 | ✓ |
| 2026-12-01 | 星期二 | 12月1日周二（Duomo 开市、Coppa Inter–Genoa） | ✓ |
| 2026-12-02 | 星期三 | Torino FF 闭幕周三；Como–Cremonese | ✓ |
| 2026-12-03 | 星期四 | manovra 委员会投票周四；Juventus–Sassuolo | ✓ |
| 2026-12-04 | 星期五 | Scala Under-30 预演周五 | ✓ |
| 2026-12-05 | 星期六 | ponte 首日（5–8 日） | ✓ |
| 2026-12-06 | 星期日 | Euro 2028 抽签周日 18:00（S4 新句同日） | ✓ |
| 2026-12-07 | 星期一 | 刊期首日周一；Scala Prima；Sant'Ambrogio；Gubbio 点灯 | ✓ |
| 2026-12-08 | 星期二 | Immacolata 周二；教宗西班牙广场 16:00 | ✓ |
| 2026-12-09 | 星期三 | manovra 复会周三；«I Swear» 上映周三 | ✓ |
| 2026-12-10 | 星期四 | 修正案截止周四；欧联/欧协联比赛日 | ✓ |
| 2026-12-11 | 星期五 | «Sarà Sanremo» 周五 21:30；15ª giornata 开赛 | ✓ |
| 2026-12-12 | 星期六 | Serie A 周六场；manovra 投票周六 | ✓ |
| 2026-12-13 | 星期日 | 德比周日 12:30；Santa Lucia 周日 | ✓ |
| 2026-12-14 | 星期一 | 15ª giornata 周一场 | ✓ |
| 2026-12-16 | 星期三 | 委员会收官 12月16日周三；«Avengers»«Dune» 上映 | ✓ |
| 2026-12-18 | 星期五 | Aula 12月18日周五 | ✓ |
| 2026-12-23 | 星期三 | 圣诞假期多地 12月23日起 | ✓ |
| 2026-12-30 | 星期三 | 最终批准预期 12月30–31日 | ✓ |
| 2027-01-07 | 星期四 | 返校 2027年1月7日周四 | ✓ |
| 2027-02-16 | 星期二 | Sanremo 2027 首夜周二 | ✓ |
| 2027-02-20 | 星期六 | Sanremo 2027 决赛周六 | ✓ |
| 2027-11-22 | 星期一 | 下届 BookCity 首日周一 | ✓ |
| 2027-11-28 | 星期日 | 下届 BookCity 闭幕周日 | ✓ |
| 1976-12-07 | 星期二 | 1976 年首次电视直播 Prima（Otello） | ✓（星期核对） |

版内所有星期表述均与上表一致，无星期错误。

## 六、Nota 词核对（SOP §8.1：注释的词必须真实出现在正文里）

逐页 `해설｜` 词表核对（词干含复数形变体均计在位；S1–S5 的 5 个 fix9 词已在正文新句中在位）：

| 页 | 词表 | 核对 |
|---|---|---|
| P1 | il sorteggio · la testa di serie · il girone | 全部在正文 ✓ |
| P2 | il ponte · le ferie · il patrono · la casetta · il presepe · l'albero di Natale | 全部在正文 ✓（il presepe 现于 S1 新句） |
| P3 | la Prima · il direttore musicale · la regia · il cast · la diretta | 全部在正文 ✓ |
| P4 | la capolista · il pareggio · la rimonta · il girone · i rigori | 全部在正文 ✓（il pareggio 现于 S2 «due pareggi» 复数；la rimonta 现于 S3；il girone 现于 S4；i rigori 现于 «direttamente ai rigori»） |
| P5 | il finalista · il brano · l'inedito · la commissione · il pronostico | 全部在正文 ✓ |
| P6 | l'emendamento · lo scaglione · il relatore · la copertura · il deficit | 全部在正文 ✓（la copertura 现于 S5 新句；l'emendamento / il relatore 在正文为复数 emendamenti / relatori，属 round7 已接受的变体做法） |

P7 «FRASI DELLA SETTIMANA» 8 条引文与本期正文逐字一致（脚本计数，每条在正文 + 引文共出现 ≥2 次：«L'Italia è testa di serie» ×3、«il ponte va dal 5 all'8 dicembre» ×3、«Facciamo il ponte!» ×2、«la serata più importante dell'anno» ×2、«La Lazio vince 2–1 a Torino» ×3、«non c'è il televoto» ×2、«il calendario è stretto» ×2、«approvato dal governo non vuol dire già legge» ×2）。P1 «LA PAROLA DELLA SETTIMANA»（il girone）与 P7 «LA PAROLA»（il girone）一致。

## 七、8 卡目检记录（逐张看过，1950×2700）

| 卡 | 目检结果 |
|---|---|
| p1-prima | 无溢出/重叠/压字/压框线。masthead 副标 «매주 이탈리아어로» 在位（D4）；版头、标题栏、三栏、照片+图注、底部 quiz（Q7–10）均完整；TO-FILL 框在位；页脚 «제 1 면 / 총 8 면» 清晰 |
| p2-vita | 无溢出/重叠/压字/压框线。S1 新句 «In molte piazze c'è anche il presepe, con le statuine e le luci.» 在位；Q18 «Noi ___ (andare)» 在位；Gubbio 三处 «18.20» 均在位；해설词表盒现位于第三栏上方、其下留白（fix9 已裁定的版式空白，非缺陷）；照片+图注、LO SAPEVI / E TU / GUBBIO 宽框、练习 A–D 均完整；页脚清晰 |
| p3-cultura | 无溢出/重叠/压字/压框线。Verdi 照片+图注、IL PROGRAMMA / E TU 框、练习 A–D 均完整；TO-FILL（TFF 获奖名单）在位；页脚清晰 |
| p4-sport | 无溢出/重叠/压字/压框线。S2/S3/S4 三处新句均在位；해설词表盒在第三栏完整；LA CLASSIFICA 框（7 行+注脚）与 15ª giornata 赛程表完整，练习 A–D 均完整；TO-FILL 3 处在位；页脚清晰 |
| p5-giovani | 无几何缺陷；版头 «GIOVANI　젊은이»、E TU «어떤 젊은 가수가 가장 좋아요?» 在位（D3）；Mina 照片+图注、IL PIANO / I GIOVANI IN NUMERI / E TU 框、练习 A–D 均完整；中部留白较大（见 §9 O5，未动）；页脚清晰 |
| p6-approfondimento | 无溢出/重叠/压字/压框线。S5 新句 «Ogni misura deve avere la sua copertura…» 在位；积分柱状图（Lazio 35 … Juventus 21）与 IL RANKING UEFA 框完整；«l'Italia è 6ª con 9,214 punti» 在位，与框标题 «L'Italia insegue il quinto posto» 自洽（D1）；LA STRADA DELLA MANOVRA / LEGGERE I NUMERI 框、练习 A–D 均完整；页脚清晰 |
| p7-lingua | 无溢出/重叠/压字/压框线。语法三栏、ERRORI TIPICI、LA PAROLA、LETTERE、Manzoni 照片+图注、FRASI DELLA SETTIMANA（«나흘 휴가»«나흘을 쉬어요» 在位）、下周预告框均完整；页脚清晰 |
| p8-valutazione | 无溢出/重叠/压字/压框线。练习 A–H（113–150）与 RISPOSTE 附录（三栏）均完整，最小字号区可读；附录 117/118/119 韩语讲解在位（D5）；模范答案（91 词）与 Vermeer 照片+图注完整；答案区末行远在页脚之上；页脚清晰 |

几何审计工具结果与目检一致：occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL。

## 八、TO-FILL 登记与 ABSTRACT

- **TO-FILL 原样保留 7 处**（`.text.md` 内 7 次、SVG 内 7 处、print 文字层 P1 2 处、P3 1 处、P4 3 处、P5 1 处，共 7 处；行号 43、45、311、405、411、435、539）：T1 P1 IL GIRONE 框（标题 + 正文，2 处）Euro 2028 抽签分组；T2 P4 正文段 + classifica 注脚（2 处）Serie A 13ª giornata 周一两场；T3 P4 正文段（1 处）Coppa Italia 16 强三场赛果；T4 P3 TORINO FILM FESTIVAL 段（1 处）第 44 届获奖名单；T5 P5 正文段（1 处）«Sarà Sanremo» 优胜者 + 23 位 Big。无一处被填数。P7 读者来信为已披露的编辑示例，非 TO-FILL。
- **ABSTRACT.txt**：韩语单行，无 ASCII 双引号；内容与本期一致（유로 2028 조 추첨、오텔로 스칼라 프리마、성모 무염시태 축일 연휴、세리에 A、사라 산레모와 예산안；8쪽、A2–B2、연습 150문제와 정답）。核心 ABSTRACT 为意大利语（核心自有，无须一致）。

## 九、事实核实摘要与核心对齐

- **本轮新内容（S1–S6）**：事实逐项复核见 §2——S1 通用真陈述；S2/S3 由本报自有赛果与积分榜验算（两场 0–0；Lazio 35 − Roma 33 = 2）；S4 日期/地点与 P1 一致且星期已验；S5 与 Q99 键逐字一致；S6 仅加动词提示，键未变。6 处均未引入核心报以外的新事实。
- **其余事实**：本轮重渲染只改动 S1–S6 的 6 处文本，其余内容与 round2 核实过的 fix1 产物逐字相同（SVG 变化面仅 p2/p4/p6；p1/p3/p5/p7/p8 逐字节相同）；round1 于 2026-12-04 新鲜核实的事实（Euro 2028 抽签、Serie A 13ª/12ª giornata 与积分榜、欧冠 MD5、Scala《Otello》、Gubbio 18.20、Sanremo、manovra、BookCity、Santa Lucia、圣诞市场、学校停课、15ª giornata、Torino FF、Coppa Italia、电影上映日）均未改动，本轮逐项对照正文复核无变化，不再重复引源。UEFA 赛季排名（D1，意大利第 6、9.214）由 round2 于 2026-12-05 新鲜核实（uefa.com EPS 官方表 + 多家同表转载），本轮句子未动，复核无变化。
- **本版体育宇宙说明**：P4/P6 的 Serie A 与欧冠赛果属本报自洽的赛季设定（P1 日历 «GIO 10 — Coppe europee: Juventus, Milan e Atalanta in campo» 与 P6 «giovedì 10 dicembre tocca a Europa League e Conference League» 内外一致），不按现实 2026–27 欧战参赛队逐队比对；round1/round2 亦按此口径处理。
- **红线扫描**：全版无国际政治（manovra 为意大利国内政治，允许；Euro 2028 / Scala / Sanremo / 体育 / 文化均非政治）。无凭空填数。
- **核心对齐**：freeze diff 逐条核过（§3 G1b），意大利语正文与核心 build 16 无分歧；P2 返校句与核心逐字一致（«si rientra giovedì 7 gennaio 2027»，核心同句；核心 P2 无 Sicilia 附加句，本版亦无——任务书所指 it-en 版多一句 Sicilia 8 日返校说明的已知分歧，在本版不存在，不算问题）。核心 LA PAROLA 栏讲解句 «Il girone dell'Italia si è conosciuto domenica 6 dicembre, alle 18, a Belfast.» 在本版为对应韩语译文，事实一致，属讲解层正常替换。
- **意大利语正文核查**：核心正文逐页精读：拼写、重音、性数配合、变位、标点均干净，未发现意大利语缺陷。内部交叉一致：P1 数字（54 / 12 / 35 / 3–0）与 P4 / P6 一致；P4 classifica 与 P6 柱状图一致（同为「8 场后」口径）；P7 «FRASI DELLA SETTIMANA» 引文与本期正文逐字一致（§6）；P8 C 部分 Luca / Anna 短文与 P1–P5 事实一致；P1 目录 7 条的页码与级别正确（O3 措辞项除外）；P1 «LA SETTIMANA» 日历与各版事实一致（Scala 12-07、Immacolata 12-08、manovra 12-09、Sanremo 12-11、德比 12-13）。
- **未独立核实 / 未核查**：同 round2（教宗 12-08 16:00 传统时刻；DPB 送交日期；Gubbio 树 750 m / 线缆长度 / 吉尼斯年份等未另查项；Verdi 生卒、Manzoni / Hayez、Vermeer 画作等常识项）。

### 观察项（不计为问题）

- O1（沿用 round1/round2）：P7 «FRASI DELLA SETTIMANA　이번 주의 명문장（이번 호 기사에서 그대로 인용）»——韩语中使用全角 CJK 括号 （），与其他韩语行文的半角括号风格不一致。
- O2（沿用）：P3 «la Prima Diffusa … porta l'opera in circa 40 luoghi di Milano»——来源称 «oltre 30 istituzioni»；«circa» 为软化表述，未证伪，不计问题。
- O3（沿用）：P1 目录 «Pag. 5 Sarà Sanremo: i sei finalisti» 与 P5 实际标题 «Sarà Sanremo: sei voci, un posto» 措辞不同（目录为意译），其余 6 条目录标题与版内标题一致。
- O4（沿用）：P6 正文与 Q90 «circa 6.558 emendamenti»——外部来源为 6,559 件，有 «circa» 兜底且选项 B/C 远离，不计问题。
- O5（沿用）：P5 中部留白较大（正文短、练习区靠下），属版式密度问题，无溢出/重叠。
- **O6（新增，本轮）**：`WEEKLY-KIT.md` 滞后——所载三产物 SHA/大小仍为 fix1 04:09 值（print 13,289,030 B `5d6cdc49…`；web 1,272,492 B `8b55c976…`；text 46,466 B `6409f6ec…`；卡合计 7,235,024 B），与现盘 10:55 产物不符（§1 实测：print 13,289,250 B `acf80b64…`；web 1,272,700 B `a03227d7…`；text 46,827 B `184e5c92…`；卡合计 7,289,581 B）；所引核心指纹仍为 build 14（print `b9bfeab4…` 12,066,158 B），核心现为 build 16（§1 实测）。成因：it-sync-C 10:55 渲染后被中断，KIT 未及更新（见 WORK-LOG.md）。须由协调员在入仓前按 §1 实测值刷新 KIT（只改 KIT 文字，不动产品字节）；`insert.py` 从最终 web PDF 实测 pin，不受滞后 KIT 影响。本项按 round1 O6（KIT 核心指纹过期）的先例列为观察项。
- **O7（新增，本轮）**：本版目录内无 `SYNC-LOG.md`（任务书所指的 SYNC-LOG 在 `scratch-it-sync-C/` 内是 it-zh-tw 的）；it-ko 的同步记录只在 `scratch-it-sync-C/WORK-LOG.md` 的 ko 条目中。建议协调员在 KIT 刷新时一并确认同步记录归档位置。非内容问题。

---

*校对员注：本轮为 10:55 重渲染（fix9+fix10 同步）后的完整独立全量校对；round2 的定稿结论因产物 SHA 改变而过期，本轮已对现盘产物从头重校：150 题逐题重推、日期星期全表重验、6 处同步改动四处核对、门禁 9 项全部独立重跑、8 卡逐张目检，零实质问题。定稿以本报告 §1 实测 SHA 为准。*
