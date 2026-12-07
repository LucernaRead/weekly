# 校对第 3 轮报告 — 2026-w50-pt-ru（葡萄牙语目标 · 俄语读者）

**结论：未定稿**

- 本轮**无新内容缺陷**：150 题逐题重推全过，日期全过，8 版逐版看图干净，机械门禁全绿，双语层审计全过；round1/round2 的已知项逐项复核，状态与 round2 一致。
- 仍不能定稿，原因：**R3-n1**（《复仇者联盟》上映日 17 日→16 日，P3 + P7 两处仍错）、**TO-FILL A–G**（12 处占位；A–E、G 的事件在 2026-12-06/07，截至本轮仍未发生；F 项事件已于本轮期间发生，见下）、**M9**（P4 模拟器数字未定）。
- **本轮新发现（相对 round2 的唯一变化）：F 项已可填**——Spotify Wrapped 2026 于今日 2026-12-02 08:00 EST 上线（见 §5.2）。填 F 时必须同步改 P5 段落 + ex. 69/81/125 三题键 + P8 对应三条答案注，否则填后三题变错。

校对员：第 3 轮独立校对，2026-12-02（08:05–08:45 EST）。校对对象：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-pt-ru/`，与 round2 同一批产物（SHA 未变，见 §一）。未改任何版文件，未跑 lint/insert，未取渲染锁，未 import 任何 `content*.py`。日志目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-ru-verify/`。Python：一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`。

---

## 一、三产物 SHA 核实（与 KIT §3、round2 逐项一致，未变）

| 产物 | 大小 | sha256 |
|---|---|---|
| print `A-Lucerna-VOL7.pdf` | 13,823,230 B · 8 页 · 1462.5×2025 pt | `086a5291b669c5103c92ca8c6644550c36bbc2a3ee2b7b92b14556d5cb08f273` |
| web `2026-w50-pt-ru.web.pdf` | 1,315,433 B · 8 页 · 1462.5×2025 pt | `5641a0e1dbe3d325d118b14229886559900d349069fb9faca50d31e617fb4fd8` |
| `.text.md` | 43,449 B · 797 行 · 150 题 | `0ddf86eb625309fbdfea0d58bd579e7bce1725c0a04e8e70497cbf2e12095c2e` |

KIT §3/§4 所写尺寸与 SHA 与实测一致；round1、round2 报告均存在；`ABSTRACT.txt`（俄语单行 398 字、无 ASCII 双引号）、`FIX1-LOG.md` 均存在。

---

## 二、机械门禁（独立重跑，日志见 scratch）

| 门禁 | 结果 |
|---|---|
| `tools/freeze.py baseline`（core-pt） | **8/8 OK**，core SVG 完整性复核通过（重跑后 core 未变） |
| `tools/freeze.py diff`（core vs 本版） | rc=0；p1 +80/−19、p2 +51/−31、p3 +80/−33、p4 +37/−27、p5 +63/−31、p6 +33/−23、p7 +108/−44、p8 +1733/−186；新增 CJK 42 个（全为 U+3000）；新增拉丁字符串 281；与 round2 数值逐项一致 |
| `tools/p8.py extract --total 150` | **150/150** noted |
| `tools/p8.py compare`（core vs 本版） | **CLEAN**：core 150、本版 150，missing=[]、extra_count=0、keydiff=[] |
| `tools/occlusion_audit.py`（--core） | 自检通过；**0 flags**；core 0；NEW vs core: 0 |
| `tools/boxtitle_check.py` | rc=0：24 标题、247 行正文，**0 DEFECT、0 OBSERVE、0 边缘** |
| `tools/spill_sweep.py` | rc=0：31 框、78 候选，**0 SPILL、78 OBSERVE** |
| print vs web 文字层 | `pdftotext -raw` **0 行差异**，各 56,279 字节 |
| P8 最小字号（PyMuPDF，web PDF） | p1 11.625、p2 12.750、p3 11.625、p4 12.750、p5 11.625、p6 12.750、p7 11.625、**p8 9.750 pt**（≥9.75 下限，通过） |
| 题号连续性（脚本） | 题干 1–150 连续无缺；答案区 1–150 齐全（正则多捕的 “6.” 与 “741.” 为答案值 “6” 与 “R$ 1.741.” 的误捕，已逐项排除）；范文 86 token 含独立破折号 1 个，去破折号后 85 词，与 KIT 宣称一致 |

---

## 三、全文精读（`.text.md` 797 行通读 + print PDF 文字层空白归一化对照）

- TO-FILL 标记：`.text.md` 与 print PDF 文字层均为 **12 处**，位置与 round2 一致（P1 §2、P1 §4、P4 正文、P4 表 ×4、P5 正文 ×4）。
- F1 句（P2）在 print PDF 文字层中 1 处：«mas é feriado estadual no Amazonas e no Maranhão.»；13 首府名单完整；Piauí/Sergipe 在版内 0 提及（仅 FIX1-LOG 与 round1 报告的日志叙述中有）。
- R3-n1 两处在 print PDF 文字层中均在：P3 «O filme estreia em 17 de dezembro.» ×1；P7 «Quinta, 17: estreiam» ×1。
- «Пояснение» ×5（P2–P6），每条注释的词均真实出现在当页葡语正文（round2 已逐项核实，本轮抽查 P2/P4 无误）；葡语说明残留 grep（«As respostas estão na página 8»/«Complete com o verbo»/«Leia o texto»/«Escolha a resposta»/«Ligue a palavra»）= 0；«ты» 称谓一致。
- 150 题逐题重推：题面、选项、键与 round2 逐题结论一致，无新出入（要点抽样：ex. 1–10 quarta/52/6/2/81/57、A/A/A/A；ex. 14 键 B 在收紧题干后严格为真；ex. 56–59 mais/menos/menos；ex. 64 «terminou em 10º no Catar»；ex. 76 «começará às 13h»——Fuvest 13h 开考、入场 12h–13h，与正文一致；ex. 92 «sexta, 18» 与法定截止 12-20（周日）不冲突；ex. 120 键 B（6 日）；ex. 129–132 Beatriz 读解；ex. 137–140 改写；ex. 150 范文 85 词）。
- P7 “FRASES DA SEMANA”8 条引文与正文原文及页码归属一致；P7 三级语言点（A2 «em» + 日期、B1 pretérito perfeito、B2 futuro do subjuntivo + crase）正确；«ERROS COMUNS» 4 条纠正均与正文一致。

## 四、日期/星期（`date -d`，America/Sao_Paulo，独立重验）

2026-12-02 周三、12-06 周日、12-07 周一、12-08 周二、12-16 周三、12-17 周四、12-20 周日、12-21 周一、12-25 周五、12-26 周六、12-27 周日、12-30 周三。**全部与版面日-星期配对一致**，含干扰项（ex. 9/30/33/47 的 «domingo, 27»、«quarta, 30» 等）。

## 五、事实：逐项新鲜核实（2026-12-02）

### 5.1 与 round2 一致、复核无变化

- **Libertadores 决赛**：Palmeiras 1×0 Estudiantes，Sosa 52'，周六 2026-11-28，Centenário；第 4 冠（1999/2020/2021/2026）✓
- **巴甲**：Flamengo 81 分冠军（第 10 冠）、Palmeiras 74；Flamengo 2×2 Coritiba，周日 2026-11-29；38 轮周三 2026-12-02 21:30，10 场同开 ✓
- **Copa 决赛**：Grêmio × Palmeiras，周日 2026-12-06 16h，Mané Garrincha；首个单场决赛；门票 R$ 189–R$ 798 ✓
- **12 月 8 日**：13 个首府名单与多家 2026-12-01/02 新鲜来源逐字一致；仅 Amazonas 与 Maranhão 两州为州假日——本轮另查州法层面：Sergipe 唯一州假日为 7 月 8 日（Emancipação Política），12 月 8 日在 Aracaju 只是市假日（Lei Orgânica art. 337）；Piauí 唯一州假日为 10 月 19 日（Dia do Piauí），12 月 8 日在 Teresina 只是市假日（Lei 2.847/1999）。“四州”之说仅见于 2023 年旧文与一篇教理博客，不成立。**F1 两州句正确** ✓
- **F1**：Antonelli 总冠军（墨西哥锁定，卡塔尔站周日 2026-11-29 夺冠）；Bortoleto 第 14 名、15 分，卡塔尔第 10；Haas 31 × Audi 29；阿布扎比 GP 周日 2026-12-06 10h（巴西利亚时间）✓
- **Fuvest**：二阶段周日 2026-12-06 + 周一 12-07；首日 10 道葡语论述 + 作文（100 分），次日 12 道专业题（100 分）；入场 12h–13h，时长 4h；考点 2026-11-20 公布；约 31,7 千人；Fortaleza 首次设考点；专项技能考试 2026-12-08–11；首批录取 2027-01-26 ✓
- **Unesp**：65,706 考生、5,850 名额、137 个专业；医学 90→105；一阶段 2026-11-22；结果 + 二阶段考点 2026-12-07；二阶段 2026-12-13–14；最终结果 2027-01-27 ✓（“35 个城市”为一阶段考点城市数，与 24 个“有专业的城市”口径不同，不构成冲突）
- **CCXP26**：2026-12-03–06，São Paulo Expo；《指环王》25 周年专场周五 12-04；Stallone + Samuel L. Jackson 周六 12-05；周六票售罄；Marta 专场周日 12-06 ✓
- **2027 最低工资**：PLOA 2027 拟 R$ 1.741（1621 × 1.0493 × 1.023 = 1740.04 → 向上取整）；+R$ 120 = +7.4%；正式值须总统令确定 ✓
- **13 薪**：第二期周五 2026-12-18 到账（法定截止 12-20 为周日）；第一期周一 2026-11-30；第二期扣 INSS 7.5–14%；13 薪 IR 免税至 R$ 5,000；INSS 退休人员预付 2026-04–06 月 ✓
- **圣诞树/将临期/Enem 补考/夏至等**：57 米、20 万+ LED，点灯周六 2026-12-05 19h，展期至 2027-01-03；Villa-Lobos 55 米；Natal Iluminado 2026-11-27 开幕至 2027-01-06；将临期主日 11-29/12-06/12-13/12-20；Enem 补考 12-15/16；夏至周一 2026-12-21 17:50 ✓
- **Amadeo**：周四 2026-12-03，2D，无 AI，104 分钟，第 50 届圣保罗影展，世界首映 2026 年 6 月上海 ✓

### 5.2 本轮新情况：Spotify Wrapped 2026 已上线（F 项可填）

- Consequence 2026-12-02 08:00:15 EST 发文（本轮打开原文核实）：«Spotify Wrapped 2026 has arrived… available as of today, December 2nd»，并列出 2026 完整榜单（Bad Bunny 全球第一艺人、19.5B 次播放、五度夺冠；Djo «End of Beginning» 全球第一单曲）。上线时间恰在本轮开始前后（round2 02:21–08:00 EST 期间尚未上线）。
- 因此 P5 段落 «Ainda sem data oficial: o Spotify não anunciou a data até agora. A imprensa aposta na quarta, 2 de dezembro — é aposta, não anúncio.» **自 08:00 EST 起已过期**；填数轮填 F（日期 = 周三 2026-12-02）时必须同步改：P5 段落、ex. 69 键 B→A（选项 A «já tem data oficial: 2 de dezembro» 已预置）、ex. 81 Falso→Verdadeiro、ex. 125 键 B→A，以及 P8 答案注 69/81/125 三条。填 F 前须以 Spotify 官方/app 为准再验一次上线时间（多家次级来源截至本轮仍写“未上线”，属滞后）。

### 5.3 R3-n1 复核（Avengers 上映日）

多家新鲜来源一致：巴西上映**周三 2026-12-16**（Disney Brasil 11 月 23 日官方通告；Ingresso.com 售票页同日；Cinepoca、Omelete、Querobolsa、Cenanauta）；美国 12-18；《沙丘：第三部》巴西 12-17（周四）无误。版面 P3 «17 de dezembro» 与 P7 «Quinta, 17: estreiam “Vingadores…” e “Duna…”» 两处仍错。

## 六、目检：8 页逐版看图（print PDF 导出，100 dpi，`pg-1.png`–`pg-8.png`）

P1–P8 逐版目检，无溢出/重叠/压页脚/裁切问题：P1 刊头、头条、Mané Garrincha 图及图注、快问均正常；P2 F1 句完整、13 首府名单完整、分栏正常；P3 Honthorst 图裁切正常；P4 足球周表正常（TO-FILL 标记清晰可见）；P5 图书馆图及图注正常；P6 柱状图正常（2027 柱略长于 2026，比例正确）；P7 分隔线已修清（«Domínio público / Wikimedia Commons» 行干净完整，其下留白，分隔线在其下约 36 pt 处，无横穿；引文区与下期预告框无碰撞）；P8 答案区 150 条、范文、Ferrigno 图及图注正常。P7 “CARTAS DOS LEITORES”栏明示为编辑部示例（非真实来信），属透明标注，非缺陷。

## 七、问题清单（未定稿的全部原因）

### P1 — R3-n1：《复仇者联盟》上映日仍错（round1 已发现，fix1 未动，本轮复核确认）

1. P3 正文：«O filme estreia em 17 de dezembro.»（应为 16 日）
2. P7 “A PRÓXIMA SEMANA”：«Quinta, 17: estreiam “Vingadores: Doutor Destino” e “Duna: Parte Três”.»（Avengers 应为周三 16 日；Duna 的 17 日无误）

修法：P3 改为 «O filme estreia em 16 de dezembro.»；P7 预告行拆开——«Quarta, 16: estreia “Vingadores: Doutor Destino”. Quinta, 17: estreia “Duna: Parte Três”.»（或等效重排）。ex. 31 与 P8 ex. 120/146 不受影响，无需动。

### P2 — TO-FILL A–G：12 处占位（round1 已列，fix1 未动）

| 项 | 位置 | 内容 | 事件日 | 本轮状态 |
|---|---|---|---|---|
| A | P1 §2、P4 表 | Copa 决赛结果（比分 + 进球者） | 周日 12-06 | 仍未发生 |
| B | P1 §4、P4 正文、P4 表 ×2 | 38 轮结果 + 两支最后降级队 | 周三 12-02 21:30 | 仍未发生（今晚） |
| C | P4 正文、P4 表 | 阿布扎比 GP 结果 | 周日 12-06 10h | 仍未发生 |
| D | P5 正文 | Fuvest 二阶段作文题 | 周日 12-06 18h | 仍未发生 |
| E | P5 正文 | Unesp 一阶段结果 + 二阶段考点 | 周一 12-07 | 仍未发生 |
| F | P5 正文 | Spotify Wrapped 2026 日期 | **已发生：周三 2026-12-02 上线** | **可填**（填时须同步改 P5 段落 + ex. 69/81/125 键 + P8 注，见 §5.2） |
| G | P5 正文 | CCXP26 闭幕亮点 | 周日 12-06 | 仍未发生 |

### P3 — M9：P4 模拟器数字未定（round1 已列，fix1 未动）

P4 正文：Valor Final 给出 Internacional 84,9%、Grêmio 63,9%、Botafogo 39,2%、Mirassol 12,0%；另一模拟器给出 Internacional 90,5%、Botafogo 47,5%、Grêmio 45,3%。正文已明示 «Os números do rebaixamento são projeções de modelos» 与 «Nenhum número é fato»，未作事实断言；第一组四数之和恰为 200.0%（两支降级名额），内部自洽；但模拟器未具名、数字未定，仍待填数轮定夺。

## 八、观察（不构成缺陷，不影响结论）

- **FIX1-LOG 与实物不符**：FIX1-LOG §一称 fix1 把 P2 州句改成了 4 州（Amazonas、Maranhão、Piauí、Sergipe），但 shipped 产物（`.text.md`、SVG、两份 PDF 文字层）均为 2 州句，且本轮州法核查证实 2 州正确（Piauí、Sergipe 的 12 月 8 日均为市假日，非州假日）。日志描述的是中间渲染态、未随终版更新——内容无错，但日志会误导后人，填数轮/协调员注意以实物为准。
- P1 “Nesta edição”栏写 «Pág. 7 Frases da semana (A2→B2)»，而 P7 版头为 «LÍNGUA»（«Frases da semana» 只是 P7 的一个栏目）。属核心冻结文本的简称写法，可理解，不列为问题。

## 九、修版轮待办（供编排）

1. **R3-n1**：改 P3 «17 de dezembro» → «16 de dezembro»；重排 P7 预告行（Avengers 移至周三 16 日，Duna 留周四 17 日）。
2. **填数轮**：TO-FILL A–G；F 项已可填（2026-12-02），填时同步改 P5 段落 + ex. 69/81/125 键 + P8 答案注 69/81/125；B 项今晚 21:30 后可填；A/C/D/G 在 12-06、E 在 12-07。
3. **M9**：模拟器数字定夺。
4. 修后须再跑一轮校对（R3-n1 修复 + 填数内容均须复核），本轮结论不变：**未定稿**。
