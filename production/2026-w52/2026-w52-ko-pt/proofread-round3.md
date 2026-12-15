FINAL — 独立校对 round 3（2026-w52-ko-pt，VOL.9，目标 ko、读者 pt，刊期 2026-12-21 至 2026-12-27）

日期：2026-12-14。范围：SOP 全文 + weekly-git AGENTS.md + 校对 brief 已读；ko 核心 KIT 与本版 KIT、proofread-round1（自校）、proofread-round2（独立 NOT FINAL 5 条）、SYNC-LOG 全读；本版 text.md 全文逐版精读并对照核心；150 题答案键与葡语注逐题复核（reg.json 全表 + P8 渲染）；cards p1–p8 逐版看图；机械门自跑（occlusion / boxtitle / spill / p8 compare / freeze diff / check_core / check_gloss / pdftotext / pdffonts / pdfinfo）；日期 date -d；算术复核；TO-FILL 与核心逐字同序比对。版目录内复制的核心文档（2026-w52-ko-zh-cn.text.md、FIX-LOG.md、core proofread-round2/3-independent）按 SYNC-LOG 注明非本版文件，未混淆。只读，未改任何文件（除本报告），未 insert/commit/push。

## 结论：整轮零问题，FINAL

round 2 五条逐条复核已修且在渲染成品上确认：
1. P8 F 题干「141–144. Una a palavra ao sentido」与 H 栏范文间距清晰、不压字；occlusion 0 flags（selftest 六类全触发）。
2. P3 确认框「Contaremos as duas noites do SBS Gayo Daejeon depois do espetáculo. Confirme o horário na programação oficial da SBS.」将来时 + 两晚宾语齐全。
3. Q32 注「Dois grandes filmes estrearam a 16 de dezembro.」过去时（Q40 同作 estrearam）。
4. Q30/Q44 注皆「em direto a 26 dez., 21h20」，与词表 생방송 em direto 一致。
5. Q90 注「7 a 12 anos: taxa de casos suspeitos de 125,9/1.000 doentes em ambulatório, a mais alta.」分母齐全，与 Q89/Q95/Q127 一致。

## 核过无误

- 韩语正文冻结：freeze diff added Han 0、added CJK 59 全为葡语层引用韩字（P7 诊所/框架词 15、P8 作品名与配对词头 44）、added Latin 479；text.md 汉字 0、TO-FILL 7 处与核心同序逐字（2026-12-26、12-25、12-25、12-20、12-25、12-25、12-18），与 KIT 清单一致；150 题编号连续 1–150，分布 P1 10 / P2–P6 各 18 / P7 12 / P8 38，级别 A2 50 / B1 73 / B2 27；范文去空格 158 字。
- 讲解全葡语原生：词表、框尾、读者提问、P7 诊所/框架/金句译文/披露、150 条 P8 注、Q137–139 翻译键、Q140 葡语题干皆葡语，无他语讲解残留；葡语句中无未译韩语（팥죽 papa de feijão vermelho、Gwangju FC、An Yu-jin、Jisoo、Ha-eun、Seoul E-Land、Muju Deogyusan、Idail 已译/罗马化；作品原题与配对词头韩语保留，属既定裁定）。check_core gloss fails 0、P7 金句 8/8 逐字、orphan 0；check_gloss 11 misses 全为韩语题干保留 + -부터/-까지/-이래 附着误报。
- 徽章/页脚葡语：P1「TEXTOS EM COREANO　EXPLICAÇÕES EM PORTUGUÊS — / A EDIÇÃO PARA LEITORES DE PORTUGUÊS」避蛾清晰；每页页脚「Lucerna　SEMANÁRIO COREANO VOL.9　TEXTO EM COREANO　EXPLICAÇÕES EM PORTUGUÊS」+「Página {n} de 8」；P8 分隔「— PÁGINA {pg} —」。
- 缺陷类逐项：연휴 全程 fim de semana prolongado，feriado 仅 공휴일 feriado oficial 一处；首次主持范围 Q74/Q112 皆「gala musical de fim de ano」，An Yu-jin 注 Q69/Q128 保留 Gayo Daejeon + pelo quinto ano；의사환자 분율 Q89/Q90/Q95/Q127 率+分母齐全，접종률 词表与 Q92/Q100 皆 taxa de vacinação（77,3% / 65,6%）；연장 전반 Q48/Q62 皆「primeira parte do prolongamento」min. 3；P6 横幅「Gripe: máximo em 7 anos」忠实核心 독감, 7년 만의 최다，ABSTRACT 与 Q110/Q111 用精确口径「o valor mais alto desde o pico de janeiro de 2020 / máximo desde o pico de jan. de 2020」，流感住院主语 1.738 internados 非纪录表述； 마감 prazo final、Q15「fecha a 23 dez.」截止语义正确；葡语数字格式 1.738 / 1.000 / 54,1 / 68,4% / 21h20 / 1h00 da madrugada 正确，韩语核心数字与答案键原样。
- 答案逐题对题面/原文/图表复核无误：p8 compare CLEAN，150 noted = 150 noted，missing=[]，extra=0，uncertain=[]，keydiff=[137,138,139]（葡语翻译键，Q140 键韩语不变）；算术 1,738−441=1,297、1,188/1,738=68.4%、1,738>2×708、86≈1.83×47；P6 图表柱 441/460/930/1,361/1,738 正确，图注标官方数据非练习数据。
- 日期 date -d 全对：2026-12-21 Mon、12-22 Tue、12-24 Thu、12-25 Fri、12-26 Sat、12-27 Sun；12-09 Wed、12-11 Fri、12-12 Sat、12-16 Wed、12-18 Fri、12-31 Thu、2027-01-01 Fri。
- 机械门自跑：occlusion_audit 0 flags；boxtitle_check 102 titles / 975 body lines，0 DEFECT / 0 OBSERVE / 0 marginal；spill_sweep 52 boxes / 377 candidates，0 SPILL；freeze diff 见上；pdftotext print = web 逐字节一致，各 53,014 B（>0，web 文字层在）；pdfinfo 双 8 页 1462.5×2025 pt；pdffonts 双 KR 面 only（Noto Serif/Sans CJK KR + Newsreader + UnifrakturMaguntia），无 SC 面；assets 与核心 diff -rq 一致（6 图 PD/CC0，出处印出）；cards p1–p8 逐版看图，无溢出/重叠/截断/压页脚/错图。
- ABSTRACT 葡语单行、无 ASCII 双引号，含刊名 VOL.9/目标语 coreano/A2–B2/150 exercícios 与本期真实主题；KIT 为本版自有、self-proof round1 在；text.md 8 页齐、框题（各版 A–D 节、P8 A–H 节）齐全。
- 承诺兑现：SBS 가요대전（TO-FILL 待演出后）、圣诞、冬至皆覆盖；读者来信葡语披露在 P7（「até ao fecho não chegaram cartas reais…passa para o VOL.10」）。

## 四 SHA 复核（与派单/KIT 一致，核心未改）

核心 core-ko（冻结）：
- text cd5d874757e20fedde99efbab9fa42847d0923f518ef88490987cc37b962f1ef 39,888 B
- print 13fff154091eda55fbbd9ada58011da399c8a573bb76b862c12d28349d8db958 725,160 B
- web ac66fdc60cffc3306ece7fa757b86e25b67e755af794c26f333e48b7c02f68e6 1,494,217 B
- ABSTRACT 491789d0e15820131185c8e086c2ac6e005faadc0554f2aa454f3810d5565dd1 320 B

本版 2026-w52-ko-pt：
- text 29a122a6daaef8466f11093fb3433bd50c481a07ceac99b0e1c13eb4ea879fa1 40,755 B
- print 6e280880f3f2c516513accdbd5ce5cdbf2d4000cd0876957a694ca865bd1390d 598,777 B
- web 0d3aeea37c1e910affd36278cecfc2b1c976e70ae44ef64b81399c9935af7ea6 1,203,521 B
- ABSTRACT c9bd70684f0f4dd706b4ce5fa410ceadb45c6365884a50186707d2564162a94e 541 B

Verdict: FINAL — 一整轮全量校对零问题。
