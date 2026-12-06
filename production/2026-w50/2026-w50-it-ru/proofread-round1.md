# 校对报告 — Lucerna Weekly 2026-W50 it-ru（第 1 轮，续作重派）

- **结论：未定稿**
- **校对对象**：`production/2026-w50/2026-w50-it-ru/` —— print PDF `La-Lucerna-VOL7-it-ru.pdf`（12,240,028 B，sha256 `017919e310560552ea2802ef8bf81ae90b2bf179d61ae6055c74349fa99c7594`）、web PDF `La-Lucerna-VOL7-it-ru-web.pdf`（1,216,670 B，sha256 `556b19d23dfab339a803906c351b15e9c850cac2077953759734fc99fa383ed9`）、`.text.md`（50,089 B，1323 行，sha256 `d7bcfbc8314499587f8c4e8b418a55d2046c2ebf9552d2d367bd2b11087ffbc6`）、8 张 SVG + 8 张渲染卡 `cards/`、registry.json（150 题）、ABSTRACT.txt、WEEKLY-KIT.md
- **校对员**：独立校对员（第 1 轮续作；与构建者、上一任 round1 校对员无关；上一任 10:59 被中断，其 QC 裁图仅作参考，全部关键门禁本轮独立重跑，8 卡本轮逐张目检）
- **依据**：SOP.md 全文（§8 校对闭环、附则一几何审计、§1.1、§5）+ 核心 KIT 与核心 proofread-round6.md（仅作线索，全部结论自行核验）
- **校对日期**：2026-12-02（13:01–约 13:45 UTC）
- **门禁输出**：`hidden_files/w50/scratch-it-ru-round1b/`（gates-r1b.log、gates-ru.json、freeze-diff-ru.json、adjudicate-r1b.log 等）

---

## 一、问题清单（共 2 项，均为核心层阻塞项；本版自身零问题）

### R1-1 — 核心源码单改 7ª→6ª 在事实上是错的；本版印 7ª 是对的，绝不能改成 6ª

- 现状：核心源码 `content56.py:183` 于今日 10:38 被单改 `7ª`→`6ª`，未重渲染；本版如实印核心 build 11 成品 `7ª con 9,214`。Adjudicate 因此 FAIL（仅此一行，见 §二）。
- **本轮独立核实（推翻 KIT「事实核查」与任务 brief「确为第 6」的前提）**：2026 年 11 月 26 日周四欧联/欧协联比赛**之后**的赛季系数表为：1 英格兰 10,708、2 葡萄牙 9,900、3 比利时 9,725、4 德国 9,571、5 土耳其 9,500、**6 西班牙 9,281、7 意大利 9,214**。六个独立来源逐数一致：
- rivistalaroma.it：「l'Italia è settima con 9,214 punti, a 0,686 dal Portogallo, secondo a 9,900. In testa l'Inghilterra con 10,708」
- tuttomercatoweb.com、serieagoal.it（明言「Dopo gli incontri di Europa League e Conference League di giovedì 26 novembre, l'Italia occupa il settimo posto… con 9,214 punti」）、pianetatalanta.it、sportnetweek.it：同一张表
- tips.gg《UEFA Country Ranking Update — 26 November 2026》（11 月 27 日刊、28 日更新）：26/27 列英格兰 10,708、西班牙 9,281、意大利 9,214
- 另一口径（不含 bonus 分）的表：英格兰 9,722、葡萄牙 9,500、西班牙 9,281、意大利 8,357——意大利**同样第 7**。
- 「第 6」的表（英格兰 10,500、葡萄牙 9,900、比利时 9,600、德国 9,571、土耳其 9,500、意大利 9,214、西班牙 9,125）是**周四比赛前的快照**。Football Italia 11 月 27 日 14:40 的文章正文提到了周四胜仗，但其附表仍是赛前数（英格兰 10,500、西班牙 9,125），表未更新——该文不能作为「第 6」的依据。核心 round4/5/6 的结论（7ª 与 11 月 30 日成稿时点一致）正确；本版 KIT「事实核查」一节称「10:38 的源码改动在事实上是对的」「9,214 分对应第 6 名」**是错的，须更正**。
- 处理：本版**不要**改成 6ª（任务 brief 该句遵照执行）。正确归属是核心层：把核心源码改回 7ª，恢复源码与 build 11 成品一致；或协调员另有定夺。**在协调员定夺前，本版按 7ª 交付。**本项只报告、不修。

### R1-2 — 本轮校对进行中核心被 fix6 重渲染（build 12），核心现已自相矛盾

- 实测时间线：10:53 上一任 freeze-diff 时核心 SVG 仍为 7ª（与本版无内容分歧）；**13:06:22–13:06:30 核心 8 张 SVG 被全部重渲染，13:08:05 print PDF 重出**（`scratch-core-it-fix6/render12.log`、`webpdf12.log`；render 过程 150 题分布与 build 11 相同）。
- 现状：核心 print PDF 现为 `b9bfeab416e5bb2e6b0efef4dbbadda07249eb1143675ce7c52c9d72a27a0004`（12,066,158 B，印 6ª），而核心 web PDF（`bde9d824…`，11 月 30 日）与核心 text.md（`199bf83e…`）仍印 7ª，核心 KIT 仍记 build 11 指纹。**核心印/网/文本三者现已不一致。**
- 影响范围核实：核心 SVG p2/p8 sha 与 round6 基线逐字节相同（`dddac2c6…`、`71ddf923…`）；freeze-diff 逐页核对，fix6 唯一内容改动就是 P6 排名句 7ª→6ª。其余页无意大利正文改动。
- 对本版的影响：本轮重跑的 freeze-diff 因此在 P6 出现一条真实的核心–本版内容分歧（core 6ª vs edition 7ª，10:53 时不存在）；本版自身文件未动（SVG 07:41–44、PDF 10:47），仍与 build 11 成品一致。本项须协调员先定夺核心（R1-1），再决定 it 家是否重 fan-out；本版不擅自跟改。

---

## 二、机械门禁独立重跑结果（本轮，scratch-it-ru-round1b）

| 门禁 | 实测结果 |
|---|---|
| `freeze.py diff` 核心 vs 本版 | rc=0；新增 CJK 36 字，全为 U+3000（家具分隔符）；新增 Latin 串 200 条（上一任 10:53 跑为 199 条，差 1 条即 P6 排名句，系 R1-2 的核心重渲染所致）；删除串为意大利语讲解层。**逐条核对新增/删除长串**：除 P6 排名句外，无任何意大利核心正文增删——删除的长串全部是应译成俄语的讲解层与 P8 意大利语答案注解，增加的 Latin 长串为 0（P8 仅 3 条范文换行碎片）；各页 p1 +142/−17、p2 +156/−27、p3 +134/−27、p4 +122/−23、p5 +118/−26、p6 +136/−22、p7 +304/−38、p8 +1134/−153 |
| `adjudicate_it_B.py` ru | **FAIL**（rc=1，仅 `content56.py:183`，即 R1-1；其余 content12/34/56/7/8 + bslib4 均与核心一致） |
| `p8.py extract` | **150/150**，编号集合 1–150 |
| `p8.py compare` vs 核心 | **CLEAN**，150/150 noted，missing=[]，extra=[]，keydiff=[150]（150 为 Scrittura 注解改向，与 it-ja / it-pt 先例相同，信息性） |
| `occlusion_audit.py` | 自检 OK（6 类 planted 全触发，干净对照静默）；**0 flags，核心 0 flags，NEW vs core 0** |
| `boxtitle_check.py` | **0 DEFECT**，32 titles，302 body lines，0 OBSERVE，0 marginal |
| `spill_sweep.py` | **0 SPILL**，29 boxes，117 candidates，117 OBSERVE |
| Print/Web 文字层 | 各 8 页，逐页字符数完全相同，各 **51,471 B，pdftotext 逐字节相同** |
| P8 最小字号 | print 与 web 均为 **9.75pt**（PyMuPDF，= SOP §1.1 下限，与核心同） |
| `.text.md` 答案附录 | distinct 150，missing=[]，extra=[] |
| Registry 对核心 | 150/150；n/page/level/key 仅 150 号 keydiff（开放写作题，预期内）；页分布 {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}，A2 47 / B1 70 / B2 33，与核心一致 |
| 核心指纹对照 | it-pt KIT 所记核心指纹与本版 KIT 所记一致（均为 build 11：print `5b7787f4…` 12,066,157 B、web `bde9d824…` 1,066,914 B、text `199bf83e…` 43,671 B）。**但 R1-2 之后核心 print 指纹已变**（`b9bfeab4…`、12,066,158 B），与两版 KIT 均不再一致；web/text 指纹仍一致 |

---

## 三、全文精读（.text.md 1323 行逐行读完）

- 意大利语核心正文：拼写、性数配合、变位、标点逐行核对；freeze-diff 证明与核心 build 11 逐字相同（除 R1-2 的 P6 句外），无新增错漏。P7 «Domenica abbiamo saputo il girone» 为核心原文（相对刊期 12 月 7–13 日，12 月 6 日抽签已过，passato prossimo 合理），非问题。
- 俄语讲解层：逐项对照正文。注释的词均真实出现在正文里；俄语语法无误。抽查：P1 «il sorteggio / testa di serie / il girone» 注解、P2 «fare il ponte»、P7 诊所四条（род/число/星期均对）、P7 读者来信「Пример от редакции: ни одно настоящее письмо не пришло вовремя」（与核心披露句一致，未虚构来信）、P8 答案注解 150 条。唯一可议：答案 31 «Мён-Вун Чунг» 是按意大利印文 Myung-Whun Chung 直译的音译（Wh→В），非标准韩语音译「Мён Хун」——但与印文拼写对应、读者可对照，不构成问题，仅记录。
- P8 简析：150 条中 130 行带西里尔注解；其余为意大利语动词范式/句型/算式注解（`essere: …`、`… al passato prossimo: …`、`Soggetto + verbo …`、`se + congiuntivo`、`35 − 33 = 2` 等），按 it-B 组约定原样保留意大利语，与 it-pt 组同一做法，非问题。
- TO-FILL：7 处（本版 text.md 第 43、45、309、401、407、431、535 行），与核心 7 处（第 55、59、426、584、614、631、780 行）事项完全相同：Euro 2028 抽签分组、Serie A 第 13 轮周一场次、Coppa Italia 16 强结果、Torino Film Festival 获奖者、Sarà Sanremo 优胜者 + 23 Big。均为裸占位、无预写结果。
- ABSTRACT.txt：俄语单行，无 ASCII 双引号；含真实主题（Euro-2028 抽签、Scala《Otello》、Immacolata、Serie A、Sarà Sanremo、manovra）、刊名、目标语名、A2–B2、150 题。符合 SOP §9。
- 红线扫描：正文无国际政治内容；manovra 为目标国国内政治（红线允许）。

## 四、150 题逐题重推（抽查重算 + 全量核对）

- 编号 1–150 连续无缺重；每页题量与登记表一致；答案键与 registry 逐项比对仅 150 号 keydiff（预期内）。
- 全部算术/百分比题重算：85 题 35−33=2 ✓；86 题 33+32=65 ✓；69 题 Emma Marrone 30,7% ✓（与正文一致）；56/57 题比较级（35>33 用 più、21<29 用 meno）✓；59 题 meglio ✓。
- 全部配对题重推：25–28（ponte=c、casetta=a、presepe=d、albero=b）✓；52–55（capolista=d、rigore=a、pareggio=c、rimonta=b）✓；141–144（sorteggio=b、capolista=d、presepe=c、Avvento=a）✓。
- 全部变位题重推：40 ha aperto、41 è andata、42 portava、43 si è chiusa、60 ha vinto、61 ha segnato、62 sono arrivati、63 abbiamo guardato、64 ha pareggiato、76 vedremo、77 ci sarà、78 canteranno、79 durerà、93 cambi、94 voti、95 trovi、96 decida、101 giocherà、102 vedremo、103 vincerà、105 porti、106 vinca、107 sia、109 cambierebbero、110 leggeremmo、111 avessi——全部正确。
- 全部改错题重推：137 il sorteggio（阳性）✓、138 le ferie（阴性复数）✓、139 Domenica 13（非 sabato）✓、140 avessi（se 后不用 condizionale）✓。
- P8 范文逐词重数：**91 词**（SOP 80–100 范围内），与核心一致。
- 选择题逐项对正文核对：7（domenica）✓、9（35）✓、15（14）✓、23（lunedì 7）✓、29（7 dicembre）✓、30（Verdi）✓、31（Chung）✓、32（domenica 13）✓、33（22–28 novembre 2027）✓、47–51、65–69、83–92、113–132——全部与正文一致，无一错键。

## 五、事实外部新鲜核实（本轮新查；其余沿用核心 round6 零问题结论，意大利正文与之逐字相同）

- **UEFA 赛季排名**：见 R1-1。**7ª 正确，6ª 错误。**（rivistalaroma.it、tuttomercatoweb.com、serieagoal.it、pianetatalanta.it、sportnetweek.it、tips.gg；Football Italia 附表为赛前快照）
- **La Scala《Otello》**：2026 年 12 月 7 日周一 18:00 开幕，Chung 首任音乐总监、Michieletto 首个 Prima、主演 Jagde/Buratto/Salsi、Prima Diffusa 11 月 30 日–12 月 7 日（约 40 地）、Under 30 预演 12 月 4 日、1976 年首度电视直播（Kleiber/Zeffirelli，50 周年）——多源一致，纸面全对。
- **Sanremo 2027**：2027 年 2 月 16–20 日、Teatro Ariston、De Martino 艺术总监兼主持、24 位 Big（23 + Sarà Sanremo 胜者）、12 月 11 日 21:30 Rai 1 揭晓——多源一致，纸面全对。
- **Sanremo Giovani 六强 + 曲名**：Florinda «Senza 'e te»、Petit «Sei tu»、Santamarea «Tutto questo mare dentro»、Lens «Che scemo»、Nausica e l'Inganno «Ancora»、Primogenito «Ho già le mie battaglie»——RAI 官方与多家媒体逐字一致，纸面全对。（个别来源称 Lens 参赛曲为 «Margherita》，系 Area Sanremo 选拔曲，非决赛曲；纸面从 RAI 官方决赛名单，无误。）
- **P6 框标题 «L'Italia insegue il quinto posto»**：与 tuttomercatoweb 当日标题 «corsa al 5° posto» 一致，指追逐第 5 个欧冠名额；与第 7 名自洽，非问题。
- **欧冠第 6 轮 12 月 8–9 日、欧联/欧协 12 月 10 日**：与赛程一致（12 月 8–9 日周二/周三、12 月 10 日周四）。

## 六、日期星期逐项核对（TZ='Europe/Rome' date -d）

全部一致：12 月 6 日周日（抽签）、7 日周一（Scala/Sant'Ambrogio）、8 日周二（Immacolata）、9 日周三、10 日周四（欧战）、11 日周五（Sarà Sanremo）、12 日周六、13 日周日（德比/Santa Lucia）；11 月 29 日周日（BookCity 闭幕）、30 日周一（第 13 轮周一场）、12 月 1 日周二（Inter–Genoa）、2 日周三（Torino 电影节闭幕）、3 日周四、4 日周五（Under 30）；第 13 轮 11 月 27–29 日周五–周日；第 12 轮收官 11 月 23 日周一；2027 年 1 月 7 日周四（返校）；1976 年 12 月 7 日周二（正文未标星期，仅称「Cinquant'anni fa」，50 年无误）。

## 七、8 卡目检（cards/ P1–P8 逐张看完）

**8/8 通过**，无溢出、重叠、压页脚、图片缺失：P1 头版 + 球场图 + TO-FILL 栏 + Quiz 7–10；P2 桥日 + 圣诞市场图 + Gubbio 宽框；P3 斯卡拉 + Verdi 肖像 + Torino 电影节 TO-FILL；P4 赛程表 + 积分榜 + 1938 国家队图 + 两处 TO-FILL；P5 Mina 图 + Sanremo TO-FILL；P6 积分条形图 + UEFA 排名框（纸面印 `7ª con 9,214`，目检确认）；P7 三级语法栏 + Manzoni 肖像 + 读者来信（编辑部示例）+ 下期预告；P8 综合评估 113–150 + RISPOSTE 1–150 四栏 + Vermeer 图 + 91 词范文。页脚均为 `La Lucerna　ИТАЛЬЯНСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.7　ТЕКСТЫ НА ИТАЛЬЯНСКОМ　ОБЪЯСНЕНИЯ НА РУССКОМ`，页码 `Страница N из 8`。

## 八、结论

**未定稿。**本版自身全量校对零问题（门禁除 adjudicate 外全绿、全文精读零问题、150 题全对、事实新鲜核实通过、日期全对、8 卡全过）；唯二两项均为核心层阻塞项（R1-1 源码错改 + R1-2 核心重渲染致自相矛盾），须协调员先定夺核心：

1. 确认 7ª 正确（本轮已独立核实，六源一致），把核心源码改回 7ª、恢复与 build 11 成品一致，并更正本版 KIT「事实核查」一节的错误结论；**本版绝不改成 6ª**。
2. 核心 fix6 重渲染后印/网/文本不一致（print 6ª vs web/text 7ª），须核心侧先收敛到自洽状态并重走核心校对，再决定 it 家 12 版是否重 fan-out。
3. 核心收敛后，本版须重跑 adjudicate + freeze-diff（届时应全绿），再由下一轮独立全量校对确认定稿。

本轮未跑 insert.py，未 commit，未 push，未发 Discord；未跑 node lint.mjs --write，未手改 index.json；未改动本版任何文件（只读校对 + 报告写入）。
