# 校对记录 Round 1 — 2026-w50-de-es（德语 × 西班牙语读者版）

- 版：`production/2026-w50/2026-w50-de-es/`，VOL.7，刊期 2026-12-07–2026-12-13
- 校对员：round1（重派，独立完整一轮；前任做到 02:58 中断无报告，本轮未只补尾，全部内容重新核查一遍）
- 校对时间：2026-12-01（UTC 05:10–约 06:30）
- 核对对象：print PDF `Die-Lucerna-VOL7-de-es.pdf`（14,193,068 字节）、web PDF
  `Die-Lucerna-VOL7-de-es-web.pdf`（1,678,891 字节）、`2026-w50-de-es.text.md`
  （45,659 字节）、8 张 `svg/*.svg`、8 张 `cards/*.png`、`WEEKLY-KIT.md`、`ABSTRACT.txt`
- SHA-256（实测，与 KIT §9 一致）：
  - print：`34f9bae31560302613f4eb6a1e6fde030cacf16c7bd64a74ad9a7529ef78da07`
  - web：`8de81da68734b69bf2937d91fc23c1cce69aa1e26a06a7503cb72669038702e6`
  - text.md：`0e983102dca3e6d2c10b0150524f8d4558ff130f1b8169e0d9d8ecef124ae0d1`

## 结论：未定稿

**未定稿。** 本版除已知核心缺陷外无其他问题，但 P2 三处星期错误仍在版内（见“已知核心问题”）。
待核心修复同步到本版、重渲染后，须按 SOP §8.4 从头再做一轮全量校对，零问题方可定稿。

## 已知核心问题（不计入本版问题清单，待核心修复后同步）

**K-1（核心级，P2 三处）：“Mittwoch, dem 10. Dezember”——2026-12-10 是星期四。**

- 证据（本版内实测，三处全在 P2，均仍为 Mittwoch）：
  1. P2 正文：„Wer kündigen will, muss bis **Mittwoch, dem 10. Dezember**, kündigen.“
     （`svg/p2-leben.svg`、`content12.py` 均有；text.md 约 L278）
  2. P2 右栏 callout：„Kündigen bis **Mittwoch, 10. Dezember!**“（text.md 约 L233）
  3. P2 底部 Achtung 框：„Die Kündigung des Deutschlandtickets muss bis **Mittwoch, dem 10.
     Dezember**, bei der Bahn sein.“（text.md 约 L330）
- 日历核验：`date -d 2026-12-10`（Europe/Berlin）= Thursday；同期 P3（„Am Donnerstag,
  dem 10. Dezember, startet ‚Der Kater mit Hut‘“）、P5 Wochenplan（Do 10.12.）均写 Donnerstag，
  P2 三处与之自相矛盾。
- 核心修复状态（本轮校对进行中核实）：2026-12-01 05:13–05:14 UTC，`core-de/content12.py`
  与 `core-de/svg/p2-leben.svg` 已改好——core P2 现为 3× „Donnerstag, dem 10. Dezember“、
  0× Mittwoch（core 仅剩 1 处 Mittwoch 是正确的 „Dienstag und Mittwoch, 8./9. Dezember“
  欧冠行）；本版 `svg/p2-leben.svg` 仍为 3× Mittwoch、0× Donnerstag，**同步尚未发生**。
- 影响范围：Q12 答案为 „10. Dezember“（不含星期），答案本身不受影响；缺陷只在正文三处。
- 修复指向：fan-out 同步核心修复（三处 Mittwoch→Donnerstag）→ 重渲染 → 全部门禁重跑 →
  新一轮全量校对（round 2）。

## 版级问题清单

**无阻塞性版级问题。** 仅以下 2 条轻微观察，均不阻塞定稿（可随 K-1 同步时顺手改，也可留待以后）：

**M-1（轻微，P5 词汇注释 + P8 答案 75）：„der Pfeil — un lanzamiento de dardos“ 释义不精确。**
- 证据：P5 JUGENDWÖRTER 与 P8 答案 75 均写 „der Pfeil — un lanzamiento de dardos“。
- 定性：轻微。Pfeil 是飞镖本身（un dardo），„un lanzamiento de dardos“ 指的是“掷镖”这个动作。
  本版内部三处一致，且沿用核心 gloss „(Darts-Wurf)“、KIT §7 已裁定复核过；学习者按此理解不会做错题。
- 修复指向（可选）：改为 „der Pfeil — un dardo“；若改，答案 75 的括号注同步改。

**M-2（轻微，P5 Nota）：„die Session — una partida de la noche“ 释义不精确。**
- 证据：P5 Nota „die Session: una partida de la noche“；JUGENDWÖRTER 同样。
- 定性：轻微。飞镖赛的 Session 是一节比赛时段（含下午场与夜场多个对阵），不是“一场夜赛”；
  „partida“ 指单场比赛。读者能大致理解，不影响做题（Q74 答案 Session 正确）。
- 修复指向（可选）：改为 „die Session — una sesión (bloque de partidos)“。

## 核查说明（查过、不是问题）

- **N-1（P6 联邦参议院）**：正文 „Der Bundesrat muss sich noch befassen — ein Termin stand
  nicht fest.“个别二手来源称联邦参议院“预计”12 月 18 日审议（„voraussichtlich“），但议程席位
  在截稿时并未确定；„stand nicht fest“（未确定）与“预计”并不矛盾，不构成事实错误。
  Q91 答案 B（„Ein Termin steht noch nicht fest“）与正文一致。
- **N-2（时态）**：P4 „Das Achtelfinale wurde am 1. und 2. Dezember gespielt“ 用过去时——
  刊期 12-07–13 读者视角下 12-01–02 已是过去，时态正确；赛果“stehen noch aus / erscheinen
  in VOL.8”是 KIT §6 登记的 TO-FILL 披露机制（共 9 项），正文无字面 TO-FILL（text.md 计数 0）。

## 校对范围与方法

1. **全文精读**：`2026-w50-de-es.text.md` 全 1962 行逐行读完（P1–P8 正文、讲解层、全部练习、
   P8 答案附录）；另核对 8 张卡面原图。
2. **150 题逐题重推**：按版核对题号连续性（P1 1–10、P2 11–28、P3 29–46、P4 47–64、
   P5 65–82、P6 83–100、P7 101–112、P8 113–150，无缺重）；每题对照正文/图表重算答案，
   包括全部算术（63+3,80=66,80；3,80×12=45,60；13.12.−2 天=11.12.；20.12.−13.12.=7 天；
   49→58 +9、58→63 +5、63→66,80 +3,80；3500 kWh×1,95 ct×1,19≈81 欧元）、积分表
   （Bundesliga MD11：Dortmund 24 / Bayern 23 / Freiburg 23 / Leipzig 22 / Leverkusen 22；
   欧冠第 5 轮：Dortmund 10 / Bayern 8 / Stuttgart 7 / Leipzig 6）、全部赛程时刻与配对题。
   结果：150/150 答案正确；B2 题 13 道（P6 9 道 + P7 109–112），与 KIT 一致。
3. **全部“星期 + 日期”逐项核查**：用 `date`（Europe/Berlin）核对 2026-11-27 至 2027-01-01
   全部相关日期；除 K-1 三处外全部正确，包括：第三主日 12-13 周日、Chanukka 12-04 周五开始
   至 12-12 周六结束（第八烛 12-11 周五）、Luciafest 12-13、第四主日 12-20 周日、圣诞假期
   12-21 周一（5 州）、Bundesliga 第 13 轮 12-11 周五–12-13 周日、欧冠 12-08 周二/12-09 周三、
   手球 EM 12-04 周五/12-06 周日/12-08 周二（均为 18:00）、„Der Kater mit Hut“ 12-10 周四、
   Spotify Wrapped 预测 12-02 周三、Dschungelcamp 2027 年 1 月、P5/P7 全部星期缩写（Mo–So）。
4. **事实逐项查公开来源**：预算（bundestag.de：2026-11-27 周五、90 分钟终辩、555,94 亿、
   316:260、无弃权、比 2026 年多 31,40 亿、草案 560,92 亿、两名 CDU 反对、糖税 2028 起）；
   Deutschlandticket 66,80 欧元（deutschlandticket.de / Bundesregierung：2027-01-01 起、
   首次价格指数、10.12.2026 前可退订）；电力税 20,50→1 欧元/MWh、2,05→0,1 ct/kWh、
   含税约 2,3 ct、4,98 亿减收、仅限 2027 年、联邦参议院待议；Bundesliga 第 13 轮全部 9 场
   对阵与开球时间、MD11 积分表（bundesliga.com / DFB）；欧冠第 5 轮积分（FBref）与第 6 轮
   对阵；手球女欧锦赛 F 组 Bratislava、主轮 Katowice、半决赛 12-18、决赛 12-20、队长 Antje
   Döll（DHB / kicker）；飞镖世锦赛 12-11–01-03、Great Hall 每节 5000+ 观众、九名德国选手
   创纪录、卫冕冠军 Luke Littler（kicker / dartsnews）；Dschungelcamp 第 20 季 18 集史上最长、
   RTL 未确认任何候选人、Bild 点名 Michelle、Serkan Yavuz、Thomas Helmer（GMX / prisma）；
   „Der Kater mit Hut“ 德国 12-10 上映（Kinopolis / Warner）；Spotify Wrapped 2021–2025 均在
   11-29 至 12-04 之间的周三（Wikipedia：12-01、11-30、11-29、12-04、12-03），2026 预测
   12-02 明确标注为预测；Chanukka 5787 年 12-04 日落–12-12 夜、36 烛 + Schamasch、两安息日
   （Hebcal / Wikipedia）；圣诞假期 5 州 12-21、10 州 12-23、拜仁 12-24（KMK）；冬季两项
   Le Grand-Bornand 12-10–13、周日 12-13 首场集体出发（女子 12:15）；DFB-Pokal 16 强 12-01–02、
   八强 2027 年 2 月。以上全部与正文一致。
5. **德语语言**：拼写、变位、性数配合、语序、标点通读无误；P7 金句 8 条逐字核对与 P1–P6
   原文一致（含页码标注 Seite 1/3/3/2/5/4/6/6）；P7 Fehlerklinik 四组正误对照正确
   （sinken/senken、der Advent、die Steuer 单复数、动词第二位）；范文逐词数 = 100 词。
6. **西班牙语讲解层**：全部注释、题干、答案简析通读；与德语正文逐项对照（注释的词均真实
   出现在正文里）；无德语残留简析；ABSTRACT.txt 一行西班牙语、无 ASCII 双引号、事实与本期一致。
7. **8 张卡面目检**：p1–p8 逐张看过——无溢出、无遮挡、无压页脚、无截断句；P3 中部留白、
   P2 练习 D 节跨栏排版为版式常态，无缺陷。

## 机械门禁（本轮只读重跑，日志见 scratch-de-es-proof1/）

| 门禁 | 结果 |
|---|---|
| freeze diff（core-de SVG vs 本版 SVG） | rc=0；新增拉丁串 336 条（KIT 记 333 条，+3 的原因是校对进行中核心修了 K-1：核心 3 行 Mittwoch→Donnerstag，本版 3 行 Mittwoch 现为“新增”串，属预期）、新增 CJK 6 字（全为 U+3000 全角空格分隔符，P1 3 + P8 3）；其余德语正文冻结 |
| p8.py extract（本版 P8） | 150/150 |
| p8.py compare（核心 vs 本版） | **CLEAN**（missing=[]、extra_count=0、keydiff=[]） |
| occlusion_audit.py | 自检 OK（6 类 planted 全触发，clean controls 静默）；**0 flags** |
| print/web 文字层 | pdftotext 各 46,876 字节，**逐字节一致** |
| P8 最小字号（PyMuPDF，web PDF） | **9.75 pt**（≥ SOP §1.1 下限 9.75 pt） |
| sweep_text_overflow_de.py | **de-es 0 flags**（右缘 >1890 或 y>2690；同脚本 de-en/fr/it 亦 0） |

门禁日志：`hidden_files/w50/scratch-de-es-proof1/` 内 `freeze-diff-r1.txt`、
`p8-extract-r1.json`、`p8-compare-r1.json`、`occlusion-r1.json`、`occlusion-r1.log`、
`print-r1.txt`、`web-r1.txt`、`sweep-r1.log`（前任 02:56 的同名旧文件保留作参照，
本轮为独立重跑）。

## 待办（给协调员）

1. 将核心 K-1 修复同步到本版（content12.py 三处 + 重渲染 SVG/PDF/cards/text.md）。
2. 同步后只读重跑全部门禁（freeze、p8、occlusion、print/web、P8 字号、sweep）。
3. 按 SOP §8.4 从头再做一轮全量校对（round 2）；零问题方可定稿。
4. M-1、M-2 为可选轻微项，可随同步顺手改，不改也不阻塞。
