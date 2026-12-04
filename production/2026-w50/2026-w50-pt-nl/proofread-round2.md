# PROOFREAD — ROUND 2 — 2026-w50-pt-nl

**定稿 — 一整轮全量校对零问题**

**版次：** 2026-W50，刊期 2026-12-07–2026-12-13 · VOL.7 · 目标语葡萄牙语，读者荷兰语
**校对员：** 独立第二轮（proof2）· **日期：** 2026-12-01
**校对对象（SHA-256 与任务书逐项核实一致）：**
- print PDF `A-Lucerna-VOL7.pdf` · 13,538,029 B · 8 pp · sha256 `834c0ef4821927f0da33cdede084cc281804bd03a9b8f82b42b90ab0af4a7d5d`
- web PDF `2026-w50-pt-nl.web.pdf` · 1,050,590 B · 8 pp · sha256 `60c1661bec57181bee6d8ab1bdd45f5a0bd8dc64ad2b85558f6048bf4edc0424`
- `.text.md` `2026-w50-pt-nl.text.md` · 41,515 B · 809 行 · sha256 `025e498b5704fae41b621a6e8c4931209a54232b6ee8c068ddf69fd0f51222bf`
- 8 SVG（`svg/`）+ 8 PNG 卡（`cards/`）+ `WEEKLY-KIT.md` + `ABSTRACT.txt`
- 对照基线：`core-pt` 同期产物（其 round2 结论为零问题；freeze baseline 8/8 本轮独立重跑通过，见 §2.1）

**方法：** 本轮全部结论独立重做，未采信 round1/scratch 旧提取：8 SVG 重新提文本并与 core-pt 全量 diff；`.text.md` 809 行全文精读 + 题干↔P8 键程序化三方对照；150 题逐题读过题干与 P8 键；日期星期 `date -d`（America/Sao_Paulo）逐项核验；算术重算；关键事实逐项外部核实（检索来源见 §2.4）；荷兰语讲解层逐项核查；机械门禁独立复跑；8 卡逐张目检。本轮只读核验，未改任何版文件，未跑 lint --write，未 commit/push，未 import content*.py。

---

## 1. fix1 九项逐项复核 — 全部落地

| # | round1 问题 | 复核结果 |
|---|---|---|
| M1 | `.text.md` 丢失 P1「A SEMANA EM DOIS TEMPOS」框 | ✅ 在版：`.text.md` 第 65–69 行，Sábado 28（17h）与 Domingo 6（16h）两项全文在，与 print/SVG 一致 |
| M2 | `.text.md` 丢失 P6「O QUE OS NÚMEROS DIZEM」4 行 | ✅ 在版：`.text.md` 第 521–527 行，Dizem ×2 + Não dizem ×2 全文在；P6 卡片目检 4 行在版 |
| M3 | `.text.md` 丢失全部练习说明行 | ✅ 在版：`Antwoorden op pagina 8` ×6（P1 quiz 1 次 + P2–P7 各 1 次，含「Vragen kunnen niveaus mengen; zoek op nummer」×6）；`Lees de tekst op pagina N…` ×5；`Vul in…` / `Gebruik de woorden…` / `Zet de woorden…` / `Kijk naar de twee kaders…` 全部在（`.text.md` 第 95/149/163/239/253/271/283/343/367/379/439/453/471/537/563/575 行） |
| M4 | `.text.md` 丢失练习小节标题、栏目标题与 kicker | ✅ 在版：P2–P6 练习小节标题全部在（第 147/161/175/187、237/251/269/281、341/355/365/377、437/451/469/481、535/551/561/573 行）；P7 三栏标题在（第 639/649/659 行）；P8 栏目标题 8 个在（第 695/713/731/743/753/763/773/785 行）；kicker 在（第 7 行 TODA SEMANA…、第 49 行 AGORA VOCÊ Jouw beurt、第 491 行 Het minimumloon van 2027, in cijfers、第 587 行 Drie niveaus, drie instrumenten、第 693 行 De grote toets van de week + alle antwoorden、第 669 行 De zinnen van de week） |
| M5 | P1「IN HET KORT」标题溢出框右缘 | ✅ 已修：标题改为「EM POUCAS PALAVRAS　KORT」，单行在框内；`boxtitle_check.py` 0 DEFECT；卡片目检 P1 右下框内无溢出 |
| M6 | P7「Veelgemaakte fouten」标题溢出框右缘 | ✅ 已修：标题「ERROS COMUNS　Veel fouten」单行在框内；`boxtitle_check.py` 0 DEFECT；卡片目检 P7 右上框内无溢出 |
| m1 | `.text.md` 自加 print 里没有的 "Kernwoorden｜" 标签 | ✅ 已修：`.text.md` 全文 grep "Kernwoorden" 为 0 |
| m2 | P8 答案简析 78/79/94 把 "sair/sairá" 译作 "vertrekken" | ✅ 已修：P8 SVG 中 "verschijnen" ×3（78. sairá — verschijnen in de toekomende tijd；79. 同；94. sai — verschijnen in de tegenwoordige tijd）；"vertrekken" 在全部 8 页 nl SVG 提取中为 0；P8 卡片目检三处在版 |
| m3 | `.text.md` 第 139 题复写主语 | ✅ 已修：`.text.md` 第 759 行恢复为空白 + 括号答案「139. O Palmeiras venceu o Estudiantes. → Os jogadores do Palmeiras ___ (Os jogadores do Palmeiras venceram o Estudiantes.)」，与 core 格式一致 |

---

## 2. 已核验通过的部分

### 2.1 葡萄牙语核心层冻结无改动
- `tools/freeze.py baseline`（core-pt 重建）：**8/8 SVG byte 相同**，rc=0；core 原文件重建前后 hash 不变。
- `tools/freeze.py diff`（core vs nl）：445 新增拉丁串 / 42 新增 CJK（**全部为 U+3000 分隔符**），与 KIT 一致；移除串共 328 条、**无一条 >60 字符**，逐页检查均为讲解层（说明行、词汇表、图注、家具、P8 荷兰语简析）与家具，无葡萄牙语正文/题干/答案键改动。P1 图注为唯一重写的长串（荷兰语重写），与 KIT 一致。
- P5「OS JOVENS EM NÚMEROS」数字框三行保持葡萄牙语原文（已裁决）。

### 2.2 150 题逐题复核（三方对照）
- 编号 1–150 连续无缺重：`.text.md` 题干 150/150；`p8.py extract --total 150` = 150/150；`p8.py compare`（core vs nl）：**CLEAN**，missing=[] extra=0 keydiff=[]。
- 题干↔答案键程序化对照：`.text.md` 题干内联答案与文末 Respostas 键逐题比对，150/150 一致（12 处配对题 25–28/52–55/141–144 为「词 — 字母」格式，字母与键一致，无括号答案，属题型格式而非不符）；150 道题干逐一在对应页 SVG 提取中定位到，全数在版。
- 答案正确性逐题读过：词汇配对（25–28、52–55、70–75、97–100、141–144）映射全对；比较级 56–59（mais/menos/menos/mais）全对；动词变位（现在时/过去完成时/将来时/虚拟式将来时）全对；P7「本周金句」8 句均为本期原文逐字引用、页码全对（P1×2、P2、P3×2、P4、P5、P6）；P7「易错诊所」4 条全对；范文 85 词（按 round1 已裁定的计数口径：空格分词 86 含独立破折号 "—" 一词，80–100 范围内）；P1 头条 34 字（≤56）。
- 算术重算：R$ 1.621 × 1,0493 × 1,023 = R$ 1.740,04 → R$ 1.741 ✓；R$ 120 / R$ 1.621 = 7,40% ✓。
- TO-FILL 12 处：`.text.md` 与 print 文字层均为 12 处一致（P1 ×2、P4 ×6、P5 ×4），无一处预写比分/胜者/日期。

### 2.3 荷兰语讲解层
- 逐项对照葡萄牙语正文：词汇表 6 页 ×5 词，词头均真实出现在正文；荷兰语译文准确；P7 读者来信明确标注非真实来信（"Voorbeeld van de redactie — geen echte brief" + "Nota van de redactie: geen echte brieven…"），无编造。
- 葡语残留核查：nl SVG 提取全文 grep 葡萄牙语说明句式（"As respostas estão na página 8"、"Complete com o verbo"、"Leia o texto"、"Ligue a palavra"、"EXPLICAÇÕES EM PORTUGUÊS" 等）为 0。命中项均为冻结的葡萄牙语题干/栏目标题（与 pt-de、pt-en 等姊妹版惯例一致）；"(Página N)" 页码指引与 "Domínio público / Pintura:" 图注署名行在姊妹版 `.text.md` 中同样保留，属全版通用家具惯例，非本版残留。
- P8 荷兰语简析逐条读过（如 11. deadline 18 日因 20 日为周日；48. Sosa 52 分钟；128. Honthorst 1619–1620），与题面/答案一致。

### 2.4 事实与日期星期（外部核实）
`date -d`（America/Sao_Paulo）逐项核验，全部与正文、练习、P8 键及荷兰语译文中的星期一致：28/11 周六、29/11 周日、30/11 周一、2/12 周三、3/12 周四、4/12 周五、5/12 周六、6/12 周日、7/12 周一、8/12 周二、9/12 周三、10/12 周四、11/12 周五、12/12 周六、13/12 周日、14/12 周一、15/12 周二、16/12 周三、17/12 周四、18/12 周五、20/12 周日、21/12 周一、25/12 周五、26/12 周六、27/12 周日、1/11 周日、20/11 周五、31/8 周一、2027-01-03 周日、2027-01-06 周三、2027-01-26 周二、2027-01-27 周三、2027-02-11 周四。"Qui 10 — faltam 15 dias para o Natal"（10→25 日 = 15 天）✓；将临期主日 29/11、6/12、13/12、20/12 均为周日 ✓。

外部核实（2026-12-01 检索，来源见工作记录）：
- **夏至时刻**：12 月至日 2026-12-21 20:50 UTC = 巴西利亚时间 17:50，正文「o verão começa na segunda, 21, às 17h50」✓（timeanddate / Starwalk / USNO 表）。
- **Fuvest**：二阶段 12 月 6–7 日，首日 10 道葡语论述 + 作文（100 分）、次日 12 道专业题（100 分），闸门 12h 开、13h 关、考试 4 小时，专项技能考试 12 月 8–11 日，一阶段 11 月 1 日 80 道选择题，首轮录取 2027 年 1 月 26 日，约 31,7 千人进二阶段，Fortaleza 首次设考点——除 Fortaleza 一项外全部核实 ✓（Fuvest 官方日历与多家报道）。
- **Unesp**：65.706 人报考、5.850 名额、医学 90→105 名额、一阶段结果 12 月 7 日、二阶段 12 月 13–14 日（36 道论述 + 作文、同 35 城）、最终结果 2027 年 1 月 27 日 ✓。
- **最低工资**：PLOA 2027（PLN 24/2026）R$ 1.621→R$ 1.741、+R$ 120、7,4%、INPC 4,93%、PIB 2,3%、算式 R$ 1.621×1,0493×1,023=R$ 1.740,04、2026 年 8 月 31 日送交国会、官方值待 12 月法令 ✓（国会预算咨询文件、B3/Serasa 报道）。
- **Ibirapuera 圣诞树**：57 米、>200.000 LED、12 月 5 日 19h、9/10 号门、焰火、复仇者主题 + 内部参观、至 2027 年 1 月 3 日；Villa-Lobos 55 米 ✓。**附带确认已裁决项 R3-n1：复仇者电影巴西上映日为 12 月 16 日（非 17 日），由填数轮处理，本轮不列为问题。**
- **Libertadores 决赛**：11 月 28 日周六 17h、Centenário、Montevidéu、Palmeiras 1–0 Estudiantes、Sosa 52 分钟（FIFA/Opta/ESPN/Sportradar 一致）、Palmeiras 第四冠（1999、2020、2021、2026）✓。
- **巴西杯决赛**：12 月 6 日周日 16h、Mané Garrincha、首届单场决赛、38 届历史、门票 R$ 189–R$ 798（Q148 答案 798 ✓）、Grêmio 争第六冠、Palmeiras 争第五冠 ✓。
- **CCXP26**：12 月 3–6 日 São Paulo Expo；指环王 25 周年 panel 周五 4 日；Elijah Wood 3–4 日；Samuel L. Jackson 与 Stallone 周六 5 日 Paramount+ panel；Marta 女足世界杯 panel 周日 6 日；周六票售罄 ✓。
- **13º 工资**：首期 11 月 30 日周一（无扣款）、二期 12 月 18 日周五（法定 20 日为周日故提前）、INSS 7,5%–14%、Lei 15.270/2025 规定 13º ≤ R$ 5.000 免 IR ✓。
- **Enem 补考**：2026 年 12 月 15–16 日（周二、周三），Inep 官方 ✓（下期预告）。
- **Amadeo**：2D、无 AI、104 分钟、12 月 3 日上映、世界首映 6 月上海电影节、第 50 届圣保罗 Mostra ✓。
- **Spotify Wrapped**：「自 2021 年起总在周三、11 月 29 日–12 月 4 日之间」与历年日期一致（2021-12-01、2022-11-30、2023-11-29、2024-12-04 均为周三）。
- 无国际政治内容。F1 2026 赛季情节（Antonelli 夺冠、Bortoleto 第 14 名 15 分、Haas 31 × Audi 29）为核心层赛季推演内容，前后一致（正文、数字框、Q63/Q64 一致），随 core-pt round2 零问题结论承接；模拟器三数（M9）属已裁决项。

### 2.5 `.text.md` 完整性（三方对照）
- `.text.md`（809 行）与 print/SVG 双向比对：P1–P8 全部正文、练习、说明行、小节标题、图注、表格/时间线、目录、TO-FILL（12 处）均在；150 题题干与答案键均在；P8 答案附录 150/150 在。round1 的 M1–M4/m1/m3 类丢失/错误均已修复（§1）；其余同类项（配对词、5 张图注、表格/时间线、目录 "Nesta edição"）全在。
- 与 core-pt `.text.md` 对照：本版无 core 式 6 行错配；P8 答案在 `.text.md` 里压缩为 "N. 答案 · …"（无逐条简析）、每道填空题前的 "Vul in" 小标签与 "Combineer de woorden" 指示行未入 `.text.md`——与 core `.text.md` 同样的导出器行为（round1 已注），非本版新增问题。

### 2.6 ABSTRACT.txt
单行荷兰语，事实与本期一致：Copa 决赛 Grêmio × Palmeiras、Palmeiras Libertadores 四冠、第 38 轮、Fuvest/Unesp 第二阶段、13º 第二期、Ibirapuera 圣诞树、预期最低工资 R$ 1.741、150 练习、A2–B2、答案第 8 页。无本期外事实。

### 2.7 机械门禁（独立复跑，输出见 scratch）
| 门禁 | 结果 |
|---|---|
| `tools/freeze.py baseline`（core-pt） | **PASS — 8/8 SVG byte 相同**，rc=0 |
| `tools/freeze.py diff`（core vs nl） | rc=0 — 445 新增拉丁串 / 42 新增 CJK（全 U+3000），与 KIT 一致 |
| `tools/p8.py extract --total 150` | **PASS — 150/150** |
| `tools/p8.py compare`（core vs nl） | **CLEAN** — missing=[] extra=0 keydiff=[] |
| `tools/occlusion_audit.py` | **PASS** — selftest OK，0 flags（core 0，NEW vs core 0） |
| `tools/boxtitle_check.py` | **PASS** — 24 titles，228 body lines，0 DEFECT，0 OBSERVE，0 marginal |
| `tools/spill_sweep.py` | **PASS** — 31 boxes，**0 SPILL**，76 OBSERVE |
| print vs web 文字层 | pdftotext 各 49,271 字节（本机 plain pdftotext 口径），diff 0 行；web PDF 1,050,590 B < 7 MB |
| P8 最小字号（PyMuPDF，web PDF p.8） | **9.750 pt**（≥9.75，SOP §1.1 让步下限；print 版同为 9.750 pt） |
| 页脚 | `Pagina N van 8`，8/8 |

### 2.8 8 卡逐张目检
P1–P8 逐张看过：无溢出（M5/M6 两处已在框内）、无重叠、无压页脚、无截断句、无孤儿标题；5 图均在版且无裁切问题（Garrincha 体育场完整、Honthorst 人像完整、《卢济塔尼亚人之歌》1572 年版完整、图书馆完整、Rua 25 de Março 完整）；"VOL.7"、刊期、页眉页脚、级别徽章全对。P6「O QUE OS NÚMEROS DIZEM」4 行与条形图在版；P8 78/79/94「verschijnen」在版。

---

## 3. 已裁决项（本轮未再列为问题）

- R3-n1（复仇者上映日 17→16 日）：P3 正文「O filme estreia em 17 de dezembro」与 P7 下期预告「Quinta, 17: estreiam «Vingadores: Doutor Destino»…」仍写 17 日，由填数轮统一修；外部检索已证实 16 日为正确日期。
- M9 模拟器三数（P4 保级概率两组模型数）：由填数轮处理；正文已明确标注「Nenhum número é fato: é a conta de um modelo」。
- core-pt `.text.md` 6 行错配：属 core 导出器问题，不列为本版问题。
- P5「OS JOVENS EM NÚMEROS」数字框三行保持葡萄牙语原文：符合裁决。

## 4. 非阻塞备注（不计入问题数）

1. 与 core 共有的导出器行为（core `.text.md` 同样如此，不作本版问题）：P8 答案简析在 `.text.md` 里压缩为 "N. 答案 · …"；"Vul in"/"Combineer de woorden" 指示行未入 `.text.md`。修导出器时宜一并处理。
2. 范文词数口径：P8 称 85 词，空格分词为 86（含独立破折号 "—" 一词）；按 round1 已裁定的口径（去破折号计 85），在 80–100 范围内，无问题。
3. `assets/CREDITS.md` 首行仍写 "VOL.6 (PT core, W49)"，是 W49 遗留文本；本期 5 图的授权与署名以 KIT §6 与各页图注为准，读者面无影响（round1 已注，本轮复核仍如此）。
4. 一项未能由本轮独立复核：Fuvest 首次在 Fortaleza 设考点——一次检索调用报工具错误，按指令未重复；该事实属核心层，已由 core-pt round2 零问题结论承接，非本版新增内容。
5. 填数轮（TO-FILL A–G）完成后按 SOP §8.4 须重渲染并从头再做一轮全量校对；本轮结论只针对当前 12 个 TO-FILL 标记版。

---

## 5. 工作记录

- 方法与门禁输出：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-nl-round2/r2/`（`freeze-baseline-r2.log`、`freeze-nl-r2.json`、`freeze-removed-r2.txt`、`freeze-added-r2.txt`、`p8-nl-r2.json`、`p8-compare-r2.json`、`occlusion-nl-r2.json`、`boxtitle-r2.log`、`spill-r2.log`、`print.txt`、`web.txt`、`print-web.diff`、`p8-fontsize-r2.log`、`nl-*.svg.txt`、`pt-*.svg.txt`、`r2-nl-*.sorted`、`r2-pt-*.sorted`）
- 未改动任何版文件；未 commit/push；未跑 insert.py / lint --write；未取渲染锁；未 import content*.py。
- 本报告副本存于 scratch 备份：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-nl-round2/r2/proofread-round2.md`
