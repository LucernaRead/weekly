# W50 pt-ja 独立校对 · 第 1 轮（Round 1）

- **版**：2026-w50-pt-ja（目标语 pt，读者 ja；VOL.7；2026年12月7日〜13日的週；8 页；150 题）
- **校对员**：独立校对员，第 1 轮全量校对（SOP §8）
- **校对日期**：2026-12-01（EST）
- **本地仓 HEAD**：b9423b75（校对时未 fetch、不 reset、不 stash；版目录为未提交新目录）
- **核心**：core-pt 已定稿（填数前，round2 零问题；见 `../core-pt/proofread-round2.md`）

## 结论：未定稿

发现 **5 处真实版式缺陷**（M1 + M2×4），同根同因：日语框题译文长于葡语原文，框未随之加宽，墨迹溢出米色框。须修后重渲染，并按 SOP §8.4 从头再做一轮全量校对。

- 修法建议（供填数/修图轮，不由本轮执行）：缩短两处日译（如「E VOCÊ?」改短标题）或加宽对应米色框；P1 的「数字で見る一週間」亦同。
- 除 5 处缺陷外，本轮其余核查全部通过（见门禁表与专项核查）。

## 问题清单（本轮新发现，5 项）

### M1 — P1「A SEMANA EM NÚMEROS」数字框标题溢出（BODY，DEFECT）

- 框题葡语原文：`A SEMANA EM NÚMEROS`；日译：`数字で見る一週間`（fs 20.0，x=1282.6，y=820.2）。
- 框：[989.0, 786.2, 422.5, 350.0]，右缘 1411.5；墨迹 ink_l 1282.6 → ink_r **1462.6**，右溢 **+51.1px**（核心为 −18.0px，属对核心的回归）。
- 目视裁定：末字「間」在框缘处被截断，且溢出墨迹与右侧栏文本重叠（工具 overlap='text'）。
- 证据：scratch `crop-p1-title-zoom.png`（裁图目视确认）；boxtitle JSON `boxtitle-ja/2026-w50-pt-ja.json` flags[0]。

### M2 — P2–P5「E VOCÊ?」框标题溢出（TITLE，DEFECT ×4）

- 框题葡语原文：`E VOCÊ?`；日译：`あなたのことを話しましょう`（fs 24.0，x=1570.0）。
- 框：x=1439.5，宽 422.5，右缘 1862.0；墨迹 ink_r **1906.0**，右溢 **+44.0px**（核心为 −22.0px，属对核心的回归）。末字「う」落在米色框外的白纸上。
- 四页同一标题同一缺陷，裁图均目视确认：

| 页 | y | 框 [x, y, w, h] | 证据裁图 |
|---|---|---|---|
| P2 | 617.5 | [1439.5, 575.5, 422.5, 246.5] | `crop-p2-evoce.png` |
| P3 | 558.0 | [1439.5, 516.0, 422.5, 216.0] | `crop-p3-evoce.png` |
| P4 | 644.0 | [1439.5, 602.0, 422.5, 216.0] | `crop-p4-evoce.png` |
| P5 | 581.0 | [1439.5, 539.0, 422.5, 185.5] | `crop-p5-evoce.png` |

- P1 的「AGORA VOCÊ あなたの番です」未溢出，不在内。

## 门禁表（本轮独立重跑，日志见 scratch）

| 门禁 | 结果 |
|---|---|
| freeze baseline（core-pt 复现） | **通过 8/8**：8 张 SVG 逐字节一致；核心 SVG 跑前跑后重哈希无变化 |
| freeze diff（core vs ja） | **通过**：核心正文零改动；移除项全部是讲解层/家具（葡语译注、练习说明、P8 葡语简析、「Página N de 8」→日语页脚等）；新增 CJK 4,163 字全为日语讲解；新增拉丁串 289 条中长句均为葡语答案键与词头，无未译葡语讲解句 |
| p8.py extract --total 150 | **150/150** |
| p8.py compare（core vs ja） | **CLEAN**：missing=[]，extra=0，keydiff=[] |
| gates_core.py（18 项） | **18/18 PASS**，FAILURES: none |
| occlusion_audit.py | 自检通过，**0 flags**（core 0，新增 0） |
| boxtitle_check.py | **5 DEFECT**（M1 + M2×4；25 titles，279 body lines；marginal 0，observes 0） |
| spill_sweep.py | **0 SPILL**（103 candidates 全为 OBSERVE；P7「勝者。」ABOVE 观察项已目视裁定为相邻框末行，非溢出） |
| print/web 文字层 | **一致**：pdftotext（plain 与 -layout）逐字节一致（各 50,466 / 105,123 字节，diff 0 行） |
| P8 最小字号（PyMuPDF，web PDF p.8） | **10.125 pt**（≥9.75，SOP §1.1 让步内；spans 911） |
| web PDF | 1,489,070 B（<7 MB），8 页；print PDF 17,467,701 B，8 页 |

Scratch：`~/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-ja-round1/`（门禁日志、SVG 文本提取、裁图均在此）。

## 已知裁决项（不列为本版问题、不阻定稿）

### R3-n1 — P3 复仇者上映日 17 日应为 16 日（核心级，填数轮 12-02/06 统一修）

- P3 正文「O filme estreia em 17 de dezembro」（复仇者）应为 **16 日**。本轮新鲜核实：Disney Brasil 现行日期为 12 月 16 日（Omelete、Legião dos Heróis、Prensa Mercosur、Próxima Estreia 均称 16 日；另有旧源称 17 日）；Duna: Parte Três 确为 12 月 17 日（Warner Brasil）。
- 连带影响：P7 下期预告「Quinta, 17: estreiam «Vingadores: Doutor Destino» e «Duna: Parte Três»」中复仇者一句亦随 R3-n1 走（填数轮统一修）。

### M9 — P4 模拟器三数无具名来源（核心级，填数轮统一修）

- P4 模拟器三数（Valor Final 84,9%/63,9%/39,2%/12,0%；另一模拟器 90,5%/47,5%/45,3%）无具名来源。注：UFMG 数学系 2026-11-30 更新的数字与之不同（Inter 88,8%、Grêmio 66,4%、Botafogo 35,2%、Mirassol 9,5%），按任务指令不列为本版问题。

### TO-FILL A–G（7 项、12 处标记，填数轮待填）

核心 round2 已裁定为“诚实占位、非问题”。本版 `.text.md` 与 SVG 中均为 12 处：P1×2、P4×6（含「A semana do futebol」表内 4 处）、P5×4。P8 答案 120、47、69/125 亦受 TO-FILL 影响，但题面/答案键本身不受影响。

## 专项核查

### 1. P8 简析 8 处是否漏译（pt-zh-cn/zh-tw 同源漏键教训）

**全部已译为日语，无漏译。**逐条核对：

| 题 | 简析（本版日语） |
|---|---|
| 20 | 現在形で落ちる（彼）：cai |
| 36 | acender = 光をともす |
| 40 | 過去形でともす（彼女）：acendeu |
| 41 | 過去形で開く（彼）：abriu |
| 43 | 過去形でともす（彼女）：acendeu |
| 74 | chamada = 合格者リスト |
| 76 | 未来形で始める：começará |
| 95 | 現在形で伴う：acompanha |

对照：zh-cn M1（46 题答案键须为葡语句子）本版正确（「O Natal é na sexta, 25 de dezembro. — 主語＋動詞＋時間」）；zh-cn M2（Honthorst 译名）本版正确（「ヘラルト・ファン・ホントホルスト」）；zh-cn M5（.text.md 缺答案）本版无此问题——.text.md 含全部 150 题答案（程序核对 1–150 无缺失）。

### 2. P5「OS JOVENS EM NÚMEROS」数字框（冻结正文，三行须留葡语）

协调员 2026-12-01 18:33 裁定三行在所有版中都须留葡语；**本版已落实**，三行全为葡语（卡片目检确认）：

- 「A Fuvest tem cerca de 31,7 mil convocados para a 2ª fase.」
- 「A Unesp tem 65.706 candidatos para 5.850 vagas.」
- 「A CCXP26 foi de quinta, 3, a domingo, 6.」

### 3. 150 题逐题重推

已逐题核对题面与 P8 答案（.text.md 全文 + P8 SVG 文本提取 952 节点逐行读过）；答案键与核心一致（p8 compare keydiff=[]）。抽查要点均正确：比较级 56–59、Q64 Bortoleto 卡塔尔第 10、Q76 começará（13h 开考）、Q103 é、Q108 B venceram、Q112 B levantar、Q137–140 时态转换、Q141–144 配对（taça-b、13º-a、vela-c、rebaixamento-d）、Q148 票价 R$189–R$798、Q150 作文 85 词。

### 4. 日期星期（`date -d`，America/Sao_Paulo，全部通过）

2026-11-28 六、11-29 日、11-30 一、12-02 三、12-03 四、12-05 六、12-06 日、12-07 一、12-08 二、12-09 三、12-10 四、12-11 五、12-12 六、12-13 日、12-14 一、12-15 二、12-16 三、12-17 四、12-18 五、12-20 日、12-21 一、12-25 五、12-26 六、11-01 日、11-20 五、2027-01-03 日、01-06 三、01-26 二、01-27 三、02-11 四、2026-08-31 一。附带：12 月 10 日→圣诞 15 天 ✓；12 月 20 日为周日（答案 11 注「20日は日曜日」✓）；12 月 27 日周日、12 月 30 日周三（干扰项正确）。

### 5. 8 页逐版看图

8 张 cards 已逐张看过。P1–P8 除上述 5 处缺陷外干净；图片 5/5（Mané Garrincha、Honthorst、Lusíadas 1572、图书馆、Rua 25 de Março 1894）与图注/出处无问题；P7「ERROS COMUNS」4 条全在框内；P7「FRASES DA SEMANA」8 条引文逐字出自本期；P8 答案区 8 个分栏（— 1 ページ — 至 — 8 ページ —）齐全；页脚「N ページ（全 8 ページ）」8/8。

### 6. .text.md 与 PDF 文字层逐行对照

print 与 web 的 pdftotext（plain 与 -layout）逐字节一致（各 50,466 / 105,123 字节，diff 0 行）；.text.md 41,389 B，含全部 150 题答案；无葡语讲解残留（「EXPLICAÇÕES EM PORTUGUÊS」「As respostas estão na página 8」「Complete com o verbo」「Leia o texto」等 13 个葡语讲解短语在 SVG 中均为 0 命中）。ABSTRACT.txt 为日语单段，含真实主题、150 问、A2〜B2、答えは8ページ，无 ASCII 双引号。

### 7. 事实新鲜核实（公开来源，2026-12-01 检索，全部通过）

核心 round2 未独立核实过的项目本轮已补齐；其余以新鲜检索复核确认：

- **Amadeo**：2026-12-03（周四）首映、2D、无 AI、104 分钟、世界首映 6 月上海电影节、50ª Mostra ✓。
- **CCXP26**：12 月 3–6 日 São Paulo Expo；LOTR 25 年 panel 周五 12 月 4 日；Stallone + Samuel L. Jackson 周六 12 月 5 日；Marta + 女足世界杯 panel 周日 12 月 6 日；周六票售罄 ✓。
- **13º**：一期 11 月 30 日、二期 12 月 18 日（周五；法定 12 月 20 日为周日故提前）；INSS 7.5%–14%；IR 减免至 R$5,000（Lei 15.270/2025）；扣款仅在二期 ✓。
- **INSS 退休金 13º**：提前发放 4–5 月（一期 4 月 24 日–5 月 8 日，二期 5 月 25 日–6 月 8 日）；5 月起新领者 11 月 24 日–12 月 7 日一次性发放 ✓。
- **SP 校历**：州立最后上课日 12 月 18 日、休假 12 月 19–31 日、2027 年 2 月 11 日开学；市立至 12 月 22 日 ✓（Seduc-SP 官网）。
- **F1**：Haas 31 分第 7、Audi 29 分第 8；Bortoleto 第 14 名 15 分；Câmara Haas 0 分；Antonelli 墨西哥锁定冠军、卡塔尔获胜；车手季军争夺中（Russell 282、Hamilton 275、Norris 274）；阿布扎比 12 月 6 日 10h Yas Marina；Bortoleto 卡塔尔第 10 ✓。排位赛周六 11h（18h 当地）、正赛周日 10h（17h 当地）与阿布扎比标准时间表一致 ✓。
- **圣诞树/灯会**：Ibirapuera 57 米、20 万+ LED、12 月 5 日 19h、9–10 号门、Marvel 主题、内部参观、湖上灯光秀、至 2027 年 1 月 3 日、烟花 ✓；Villa-Lobos 55 米 ✓；Natal Iluminado 11 月 27 日 Sé 广场开幕、Viaduto do Chá 23 米树、Patriarca 溜冰场、Santa Ifigênia 金色灯光隧道、至 2027 年 1 月 6 日 ✓（Prefeitura 官网）。
- **夏至**：2026 年 12 月 21 日（周一）17h50（巴西利亚时间），南半球最长日 ✓。
- **38 节**：12 月 2 日（周三）21h30 十场同时；Flamengo × Chapecoense（Maracanã）、Palmeiras × Coritiba（Nubank Parque）、Grêmio × Mirassol、Cruzeiro × Internacional（Mineirão）✓；积分榜：Flamengo 81 分冠军、Palmeiras 74 分、Chapecoense 24 分、Remo 32 分已降级，Inter/Grêmio 41、Botafogo 43、Mirassol 44 ✓。
- **解放者杯/巴西杯**：Palmeiras 1–0 Estudiantes，Sosa 52 分钟，Centenário，2026-11-28 周六，四冠（1999/2020/2021/2026）✓；Flamengo 巴西冠军 81 分、第十冠 ✓；Flamengo 2–2 Coritiba（11 月 29 日，37 节）✓。
- **Enem 补考**：2026 年 12 月 15–16 日（周二、周三）✓（Inep 11 月 27 日公布）。
- **Fuvest/Unesp**：Fuvest 二阶段 12 月 6–7 日（6 日葡语 10 题+作文 100 分；7 日专业 12 题 100 分；12h–13h 入场、13h 开考、4 小时；约 31.7 千人——官方 31,682 人，报纸「约 31,7 千」涵盖；一阶段 11 月 1 日 80 题；考点 11 月 20 日公布；专项 12 月 8–11 日；一榜 2027 年 1 月 26 日；Fortaleza 首次设考点）✓；Unesp 65,706 人/5,850 名额、医学 90→105、12 月 7 日公布一阶段结果、二阶段 12 月 13–14 日（36 题+作文，35 城）、终榜 2027 年 1 月 27 日 ✓。
- **13 个首都 12 月 8 日 Conceição 节假日**：名单与报纸逐字一致 ✓。
- **最低工资算术**：1,621×1.0493×1.023=1,740.04→1,741、+R$120、+7.4%、PLN 24/2026、2026-08-31 送交国会 ✓。
- **Encontro de Natal / Réveillon**：Encontro de Natal 12 月 26 日周六（Palco Rio，Zeca Pagodinho + Alcione + Jorge Aragão）✓；Réveillon 12 月 31 日 Copacabana、13 舞台、70+ 演出 ✓（Riotur 11 月 19 日公布）。

## 观察项（非问题，不阻定稿）

- **O1 — P4「A semana do futebol」末轮对阵顺序**：表内写作「Internacional × Cruzeiro」。官方赛程为主队在前：Cruzeiro × Internacional（Mineirão）。配对与日期正确，无场馆断言，仅主客场列出顺序与表内其余场次（Flamengo × Chapecoense、Palmeiras × Coritiba 均为官方主队在前）不一致。核心层原文；填数轮顺带修可。
- **O2 — IR 减免表述**：法条减免看的是 13º 本身金额（≤R$5,000），报纸写「月収 R$5,000 まで」是针对全勤工作者的简化，报纸自带「em regra」限定，方向无误。
- **O3 — P6 双「Fonte:」行**：核心 round2 已记为无害冗余。

## 成品指纹（校对时）

- `2026-w50-pt-ja.text.md`：41,389 B；SHA-256 `206155f0722d17cd457f7fdc721d16709656fbcb70b5deeac5b81609b4f0eaa1`
- `A-Lucerna-VOL7.pdf`（print）：17,467,701 B，8 页；SHA-256 `23dabc9496daaab4e8fe767737b31350ea0f5de598b8fde9b31fe873c77c84e3`
- `2026-w50-pt-ja.web.pdf`（web）：1,489,070 B，8 页；SHA-256 `654e6e17652b82a838b44fa5232ad9ffad2fc909a0b04d185ea811185be4b83d`

## 校对方法

- 只读门禁：未改版文件，未 commit/push，未跑 lint --write，未取渲染锁，未碰其他周，未发 Discord。
- 未直接 import 本版 content*.py（会覆写 P8 SVG）；content 文件仅作文本读取；gates_core.py 仅读 SVG 与 content7.py 文本。
- 8 页 cards 逐张目视；P8 SVG 文本提取 952 节点逐行读过；150 题逐题重推；日期全部 `date -d` 核实；事实逐项公开来源新鲜核实（2026-12-01 检索）。
