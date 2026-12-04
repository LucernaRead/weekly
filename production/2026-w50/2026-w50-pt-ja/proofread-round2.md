# W50 pt-ja 独立校对 · 第 2 轮（Round 2）

- **版**：2026-w50-pt-ja（目标语 pt，读者 ja；VOL.7；2026年12月7日〜13日的週；8 页；150 题）
- **校对员**：独立校对员，第 2 轮全量校对（SOP §8）
- **校对日期**：2026-12-01（EST）
- **校对对象**：fix1 成品（print SHA c0e84f26…、web 305564af…、.text.md 206155f0…；SHA 已逐项复核一致，见文末）
- **本地仓 HEAD**：校对时未 fetch、不 reset、不 stash（隧道断，以本地 SOP commit 1462daca 为准）

## 结论：定稿

本轮全量校对**零新缺陷**。fix1 的 5 处改动全部落地（SVG 文本 + 渲染卡片双重核实）；全部机械门禁独立重跑全绿；150 题逐题重推无误；全部日期 `date -d` 核实；事实逐项以公开来源在 2026-12-01 新鲜核实；8 页逐版看图干净；.text.md 与 PDF 文字层一致。

- **新发现问题：0 项。** 观察项 1 项（O1，模型文词数标注，不阻定稿，见下）。
- 已知填数轮项（R3-n1、M9、TO-FILL ×12、core-pt .text.md 6 行不符）已核实存在，按任务指令不列为新发现，留待填数轮处理。

## 问题清单（本轮新发现）

无。观察项 1 项：

### O1 — Q150 模型文标注「85 palavras / 85語」，按常规计数为 86 词（核心级，非阻塞）

- 模型文与 core-pt 逐字同一，标注亦同一（core-pt P8 与 .text.md 均称 85 palavras；KIT 亦记「85語（コアと同一）」）。
- 实测：按空白分词（含独立符号 `×` 与 `—`）= **86 词**；按纯词形（排除 `×`、`—` 两个独立符号）= **84 词**；标注 85 仅在混合口径下成立（`×` 读作 versus 算 1 词、`—` 作标点不算，或反之）。
- 不影响实质要求：题目要求 80–100 词，三种口径（84/85/86）均在范围内；模型文本身无误。
- 建议（供协调员定夺，非本轮执行）：统一口径后把标注改为 86（空白分词，`wc -w` 一致），或保持 85 并在 KIT 注明口径；属核心级改动，须核心先改、各版跟进，不在本版单独改。

## fix1 五处改动核验（点名项，全部落地）

| 缺陷 | 位置 | 改后（SVG 文本 grep） | 卡片目视 |
|---|---|---|---|
| M1 | P1 `A SEMANA EM NÚMEROS` 框题 | `今週の数字` 出现 1 次；旧译 `数字で見る一週間` 全版 0 次 | 末字「字」完整落在米色框内，框右有余白 |
| M2 | P2 `E VOCÊ?` 框题 | `あなたについて話そう` 出现 1 次；旧译 `あなたのことを話しましょう` 全版 0 次 | 末字「う」完整落在框内 |
| M2 | P3 `E VOCÊ?` 框题 | 同上，各 1 次 / 0 次 | 同上 |
| M2 | P4 `E VOCÊ?` 框题 | 同上，各 1 次 / 0 次 | 同上 |
| M2 | P5 `E VOCÊ?` 框题 | 同上，各 1 次 / 0 次 | 同上 |

boxtitle 门禁佐证：24 titles、280 body lines，**0 DEFECT、0 OBSERVE、0 marginal**（round1 为 5 DEFECT）；gates_core 页框右缘最小余量 4.0px → 47.6px。

## 门禁表（本轮独立重跑，日志见 scratch）

| 门禁 | 结果 |
|---|---|
| freeze baseline（core-pt 复现） | **通过 8/8**：8 张 SVG 逐字节一致；核心 SVG 跑前跑后重哈希无变化 |
| freeze diff（core vs ja） | **通过**：核心正文零改动；新增 CJK 4,148 字（round1 4,163，差 −15 = 5 处短译缩减的字符数）；新增拉丁串 289 条，与 round1 一致 |
| p8.py extract --total 150 | **150/150** |
| p8.py compare（core vs ja） | **CLEAN**：missing=[]，extra=0，keydiff=[] |
| gates_core.py | **17/17 PASS**，FAILURES: none |
| occlusion_audit.py | 自检通过，**0 flags**（core 0，新增 0） |
| boxtitle_check.py | **0 DEFECT**（24 titles，280 body lines；marginal 0，observes 0） |
| spill_sweep.py | **0 SPILL**（31 boxes，103 candidates 全为 OBSERVE；P7「勝者。」ABOVE 本轮看图复核：为「A PALAVRA」框内末行，非溢出） |
| print/web 文字层 | **一致**：pdftotext plain 各 50,421 B、-layout 各 105,078 B，diff 0 行 |
| P8 最小字号（PyMuPDF，web PDF p.8） | **10.125 pt**（≥9.75，SOP §1.1 让步内；spans 911） |
| web PDF / print PDF | web 1,487,605 B（<7 MB），8 页；print 17,466,010 B，8 页 |

注：round1 报告写 gates 为「18/18」，实为误记——round1 日志本身亦为 17 行 PASS（本轮复核 round1 日志确认）；工具输出两轮均为 17/17，内容无变化，非缺陷。

## 已知裁决项（已核实存在，不列为本版问题、不阻定稿）

- **R3-n1 — P3 复仇者上映日 17 日应为 16 日（核心级，填数轮统一修）**：P3 正文「O filme estreia em 17 de dezembro」仍在；P7 下期预告「Quinta, 17: estreiam «Vingadores: Doutor Destino» e «Duna: Parte Três»」中复仇者一句亦在。本轮新鲜检索复核：Disney Brasil 现行日期为 16 日（Keeta/Ibirapuera 通稿亦称 16 日），但 Omelete 同期文章称复仇者与 Duna 同日 17 日——来源冲突与 round1 记录一致，留待填数轮裁定。Duna: Parte Três 确为 12 月 17 日（Warner Brasil，多源一致）。
- **M9 — P4 模拟器三数无具名来源（核心级，填数轮统一修）**：P4 两组模拟器数字（84,9%/63,9%/39,2%/12,0%；90,5%/47,5%/45,3%）仍在，正文自带「Nenhum número é fato: é a conta de um modelo」限定。
- **TO-FILL A–G（7 项、12 处标记，填数轮待填）**：SVG 与 .text.md 中均为 12 处（P1×2、P4×6、P5×4），与 round1 一致。P8 答案 120、47、69/125 受 TO-FILL 影响，但题面/答案键本身不受影响。
- **core-pt .text.md 6 行不符（导出器 bug，不碰核心）**：按任务指令未核查核心导出器，仅确认本版 .text.md SHA 未变（206155f0…，与 fix1 一致）。

## 专项核查

### 1. 150 题逐题重推

已逐题核对题面与 P8 答案（.text.md 全文 + P8 SVG 文本提取 952 节点逐行读过）；答案键与核心一致（p8 compare keydiff=[]）；.text.md 内联答案与 P8 答案逐项比对无差异（比对脚本 1 处解析伪报 Q6，已手工复核：P8「6. 57」与 .text.md「6. 57」一致）。抽查要点均正确：比较级 56–59、Q64 Bortoleto 卡塔尔第 10、Q76 começará（13h 开考）、Q103 é、Q108 B venceram、Q112 B levantar、Q137–140 时态转换、Q141–144 配对（taça-b、13º-a、vela-c、rebaixamento-d）、Q148 票价 R$189–R$798（本轮新鲜核实：CBF 决赛票价确为 R$189–R$798）、Q150 模型文 85 词标注（见 O1）。

### 2. 日期星期（`date -d`，America/Sao_Paulo，全部通过）

2026-11-28 六、11-29 日、11-30 一、12-02 三、12-03 四、12-05 六、12-06 日、12-07 一、12-08 二、12-09 三、12-10 四、12-11 五、12-12 六、12-13 日、12-14 一、12-15 二、12-16 三、12-17 四、12-18 五、12-20 日、12-21 一、12-25 五、12-26 六、11-01 日、11-20 五、2027-01-03 日、01-06 三、01-26 二、01-27 三、02-11 四、2026-08-31 一、11-27 五。附带：12 月 10 日→圣诞 15 天 ✓；12 月 20 日为周日（答案 11 注「20日は日曜日」✓）；12 月 27 日周日、12 月 30 日周三（干扰项正确）。

### 3. 8 页逐版看图

8 张 cards 已逐张看过。除 fix1 五处（已修）外干净；图片 5/5（Mané Garrincha、Honthorst、Lusíadas 1572、图书馆、Rua 25 de Março 1894）与图注/出处无问题；P7「ERROS COMUNS」4 条全在框内；P7「FRASES DA SEMANA」8 条引文逐字出自本期、页码标注全对（第 8 条标 Página 3 正确）；P8 答案区 8 个分栏（— 1 ページ — 至 — 8 ページ —）齐全；页脚「N ページ（全 8 ページ）」8/8。P3、P5、P7 中部有大面积留白，与核心版式一致，非缺陷。

### 4. .text.md 与 PDF 文字层逐行对照

print 与 web 的 pdftotext（plain 与 -layout）逐字节一致（各 50,421 / 105,078 字节，diff 0 行）；.text.md 41,389 B，含全部 150 题答案（程序核对 1–150 无缺失）；无葡语讲解残留（「EXPLICAÇÕES EM PORTUGUÊS」「As respostas estão na página 8」「Complete com o verbo」「Leia o texto」等 13 个葡语讲解短语在 SVG 中均为 0 命中）。ABSTRACT.txt 为日语单段，含真实主题、150 问、A2〜B2、答えは8ページ，无 ASCII 双引号。

### 5. P8 简析 8 处是否漏译（pt-zh-cn/zh-tw 同源漏键教训）

**全部已译为日语，无漏译。**逐条核对（与 round1 一致，无变化）：20 cai、36 acender、40 acendeu、41 abriu、43 acendeu、74 chamada、76 começará、95 acompanha。

### 6. P5「OS JOVENS EM NÚMEROS」数字框（三行须留葡语）

三行全为葡语（卡片目检确认）：「A Fuvest tem cerca de 31,7 mil convocados para a 2ª fase.」「A Unesp tem 65.706 candidatos para 5.850 vagas.」「A CCXP26 foi de quinta, 3, a domingo, 6.」

### 7. 事实新鲜核实（公开来源，2026-12-01 检索，全部通过）

- **Copa 决赛**：12 月 6 日（周日）16h、Mané Garrincha、史上首次单场决赛、38 届以来首次；票价 R$189–R$798 ✓。
- **Libertadores**：Palmeiras 1–0 Estudiantes，Sosa 52 分钟，Centenário，2026-11-28 周六，四冠（1999/2020/2021/2026）✓。
- **Brasileirão**：Flamengo 81 分冠军、第十冠（11 月 21 日提前锁定）；Palmeiras 74 分第二；Chapecoense 24 分已降级；Flamengo 2–2 Coritiba（11 月 29 日，37 节）；38 节 12 月 2 日 21h30、Maracanã 颁奖 ✓。
- **F1**：Haas 31 分第 7、Audi 29 分第 8；Bortoleto 第 14 名 15 分、卡塔尔第 10；Câmara Haas 0 分；Antonelli 墨西哥锁定冠军、卡塔尔获胜；车手季军争夺中（Russell 282、Hamilton 275、Norris 274）；阿布扎比 12 月 6 日 10h Yas Marina，排位赛周六 11h ✓。
- **圣诞树/灯会**：Ibirapuera 57 米、20 万+ LED、12 月 5 日 19h、9–10 号门、Marvel 主题、内部参观、湖上灯光秀、至 2027 年 1 月 3 日、烟花 ✓；Villa-Lobos 55 米 ✓；Natal Iluminado 11 月 27 日 Sé 广场开幕、Viaduto do Chá 23 米树、Patriarca 溜冰场、Santa Ifigênia 金色灯光隧道、至 2027 年 1 月 6 日 ✓（Prefeitura 官网）。
- **夏至**：2026 年 12 月 21 日（周一）17h50（巴西利亚时间），南半球最长日 ✓。
- **13º**：一期 11 月 30 日（周一）、二期 12 月 18 日（周五；法定 12 月 20 日为周日故提前）；INSS 7.5%–14%；IR 减免至 R$5,000（Lei 15.270/2025）；扣款仅在二期 ✓。INSS 退休金 13º 提前发放 4–5 月；5 月起新领者 11 月 24 日–12 月 7 日一次性发放 ✓。
- **SP 校历**：州立最后上课日 12 月 18 日、休假 12 月 19–31 日、2027 年 2 月 11 日开学；市立至 12 月 22 日 ✓（Seduc-SP 官网）。
- **Fuvest/Unesp**：Fuvest 二阶段 12 月 6–7 日（6 日葡语 10 题+作文 100 分；7 日专业 12 题 100 分；12h–13h 入场、13h 开考、4 小时；31,682 人，报纸「约 31,7 千」涵盖；一阶段 11 月 1 日 80 题；考点 11 月 20 日公布；专项 12 月 8–11 日；一榜 2027 年 1 月 26 日；Fortaleza 首次设考点）✓；Unesp 65,706 人/5,850 名额、医学 90→105、12 月 7 日公布一阶段结果、二阶段 12 月 13–14 日（36 题+作文，35 城）、终榜 2027 年 1 月 27 日 ✓。
- **CCXP26**：12 月 3–6 日 São Paulo Expo；LOTR 25 年 panel 周五 12 月 4 日；Stallone + Samuel L. Jackson 周六 12 月 5 日；Marta + 女足世界杯 panel 周日 12 月 6 日；周六票售罄 ✓。
- **13 个首都 12 月 8 日 Conceição 节假日**：名单与报纸逐字一致（13 名全对）✓。
- **最低工资算术**：1,621×1.0493×1.023=1,740.04→1,741、+R$120、+7.4%、PLN 24/2026、2026-08-31 送交国会 ✓（gov.br PLOA 2027 原文）。
- **Enem 补考**：2026 年 12 月 15–16 日（周二、周三）✓（Inep 11 月 27 日公布）。
- **Amadeo**：2026-12-03（周四）首映、2D、无 AI、104 分钟、世界首映 6 月上海电影节、50ª Mostra ✓。
- **Spotify Wrapped**：截至 12 月 1 日官方未公布日期（11 月 30 日仅发 "drops soon" 预告）；媒体按 2021 年起五年皆周三（11 月 29 日–12 月 4 日）推测 12 月 2 日（周三）；报纸「A imprensa aposta na quarta, 2 de dezembro — é aposta, não anúncio」表述准确 ✓。
- **Encontro de Natal / Réveillon**：Encontro de Natal 12 月 26 日周六（Palco Rio，Zeca Pagodinho + Alcione + Jorge Aragão）✓；Réveillon 12 月 31 日 Copacabana、13 舞台、70+ 演出 ✓（Riotur 11 月 19 日公布）。

## 观察项（非问题，不阻定稿）

- **O1**：见上（Q150 模型文词数标注 85，常规计数 84–86，口径问题；80–100 要求满足）。
- **O2 — P4「A semana do futebol」末轮对阵顺序**（沿用 round1）：表内写作「Internacional × Cruzeiro」。官方赛程为主队在前：Cruzeiro × Internacional（Mineirão）。配对与日期正确，无场馆断言，仅主客场列出顺序与表内其余场次不一致。核心层原文；填数轮顺带修可。
- **O3 — IR 减免表述**（沿用 round1）：法条减免看的是 13º 本身金额（≤R$5,000），报纸写「月収 R$5,000 まで」是针对全勤工作者的简化，报纸自带「em regra」限定，方向无误。
- **O4 — P6 双「Fonte:」行**（沿用 round1）：核心 round2 已记为无害冗余。

## 成品指纹（校对时，复核与 fix1 一致）

- `2026-w50-pt-ja.text.md`：41,389 B；SHA-256 `206155f0722d17cd457f7fdc721d16709656fbcb70b5deeac5b81609b4f0eaa1`
- `A-Lucerna-VOL7.pdf`（print）：17,466,010 B，8 页；SHA-256 `c0e84f26fac20380015a0ce5c624af5dae88f97bae74e051cdf10434c9217e5d`
- `2026-w50-pt-ja.web.pdf`（web）：1,487,605 B，8 页；SHA-256 `305564af41a5cfadc673337a32eb48ebe232a7ef7911c1d355435222d2678572`

## 校对方法

- 只读门禁：未改版文件，未 commit/push，未跑 lint --write，未取渲染锁，未碰其他周，未发 Discord，未 import 本版 content*.py（content 文件仅作文本读取；gates_core.py 仅读 SVG 与 content7.py 文本）。
- 8 页 cards 逐张目视；P8 SVG 文本提取 952 节点逐行读过；150 题逐题重推；日期全部 `date -d` 核实；事实逐项公开来源新鲜核实（2026-12-01 检索，12 组搜索）。
- Scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-ja-round2/`（门禁日志、SVG 文本提取、比对日志均在此；boxtitle-ja.log 与 spill-ja.log 为本轮独立重跑的新日志）。
