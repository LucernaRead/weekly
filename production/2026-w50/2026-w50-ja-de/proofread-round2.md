# 校对报告 — Lucerna Weekly 2026-W50 日语 × 德语读者版（第 2 轮）

- 刊期：2026-12-07–2026-12-13，VOL.7
- 校对员：第 2 轮独立校对，2026-12-05
- 校对对象：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-ja-de/`（fix1 重渲染后新产物）
- 依据：`/home/hatch/workspace/weekly-git/SOP.md` 全文，尤其 §8 与附则一、二、四
- 方法：8 版全文精读（`2026-w50-ja-de.text.md` 3975 行逐行）+ 150 题逐题重推 + 全部日期 `date -d`（Asia/Tokyo）核验 + 核心事实逐项新鲜查证 + 8 张渲染卡逐版目检 + 机械门禁独立重跑 + 德语讲解层逐串审计（含简体字探针）
- **结论：未定稿**（1 项轻微问题：P8 答案 139 德语钥为片段句；按 SOP §8.4，须修复并重渲染后从头再做一轮全量校对，零问题方可定稿）
- 只读核验：未改任何版文件、未重渲染、未跑 insert.py、未 commit、未 push、未跑 lint --write、未手改 index.json、未取渲染锁；freeze 重跑在工作区副本内进行，版内 SVG/PDF 未触动

---

## 零、三产物核实（与任务书给定值逐项比对，全部一致）

| 产物 | SHA-256 | 字节 | 核对 |
|---|---|---|---|
| print PDF `Lucerna-VOL7-JA-DE.pdf` | `d4a8f0e8ebe2bad5d05feb9c3b99ec480f34f83dd7149ef3711a81557df62c6b` | 19,421,062 | ✓ 一致 |
| web PDF `Lucerna-VOL7-JA-DE-web.pdf` | `f63d03f83f19f68d4b9db37569ca470f3178390a87f8424c6a8673b62b2ea907` | 2,328,278（< 7 MB） | ✓ 一致 |
| `.text.md` `2026-w50-ja-de.text.md` | `66fbe47ac2e44c24a4cf3fcc315272cccc96c9d23031581cf1eba45acf10f6b9` | 53,007 字节、3975 行 | ✓ 一致 |

- print/web 各 8 页；pdftotext 各 50,782 字节，逐字节一致；位置排序逐词比对 8/8 页 posdiff=0、msdiff=0。

---

## 一、问题清单

### M1（轻微 · 德语答案层）— P8 答案 139 翻译题钥为片段句，缺谓语

- **位置**：P8 答案区「— Seite 8 —」：`139. Schlagwort-Nominierungen: 5. November. — Vergleiche Seite 1`（print 文本；P8 卡面目视确认）。
- **题面**：E 节 139（Übersetzen）：「流行語のノミネートは、11月5日に発表されました。」→ `___`。
- **为什么是问题**：E 节是翻译题，答案钥是范文译句。同节其余三条全部是完整德语句——137「Der Beamtenbonus wird am 10. Dezember gezahlt.」138「Das FNS Kayōsai läuft am 9. Dezember abends.」140「Die J1-Saison endet am 6. Juni 2027.」；核心的 139 也是完整中文句「流行语提名在11月5日发表。」。本版 139 只有「Schlagwort-Nominierungen: 5. November.」——主题 + 日期，**缺谓语**（発表されました → wurden … verkündet / bekannt gegeben 全无）。学习者按钥自查时，写对完整句反显多余、写片段句反被认作范文；作为翻译范文，钥句不完整。
- **修复指向**：改为完整句 `Die Schlagwort-Nominierungen wurden am 5. November verkündet.`（动词 verkündet 与本版 1/7/113/120 题钥用词一致）。答案键不变（E 节无字母键），其余 149 条答案不受影响。修完重渲染 + 全部门禁重跑 + 从头再做一轮全量校对。

---

## 二、核实通过清单

### fix1 五处修正五层落地（SVG 拼接文本 + print 文本 + text.md 三方验）

| 修正 | P6 框 | P8 F-143 选项 a | P8 答案 143 | P7 诊所第 4 条 | P7 Satzmuster | P8 答案 81 |
|---|---|---|---|---|---|---|
| 新文 | `シリーズポイント — 2戦の合計点` | `a. 2戦の合計点` | `die Gesamtpunkte aus 2 Wettkämpfen` | `Die Zeitangabe steht am Satzanfang.` | `Muster: bitte bis … einwerfen.` | `Monakis erster Kōhaku-Auftritt` |
| 状态 | ✓ 在位 | ✓ 在位 | ✓ 在位 | ✓ 在位 | ✓ 在位 | ✓ 在位 |

- 全版 `6戦` 0 处、`6 Wettkämpfen` 0 处、`Zeitwort` / `einreichen` / `MONA-KI` 全部 0 处；print 文本 `2戦` ×2、`2 Wettkämpfen` ×1。
- 门禁脚本分片 run「— 2」/「a. 2」为已接受的分片形态：SVG 里数字 run 自成一个 `<text>`，拼接后全串正确；`.text.md` 中对应处为分片导出形态「— 2\n戦の合計点」「a. 2\n戦の合計点」，与 FIX1-LOG §4 一致，非内容错误。
- M2（round1）：ABSTRACT.txt 开头已改为德语 `Lucerna Japanische Wochenzeitung VOL.7:`，单行、无 ASCII 双引号，余皆合格 ✓。

### 内容与事实（8 版全文精读 + 外网新鲜复核）

- **150 题逐题重推**：题面/原文/图表/答案三方对照，除 §一 M1 外全部答案与正文一致；编号 1–150 连续无缺重；每版题量 10/18/18/18/18/18/12/38 与 KIT 一致；P8 答案按版分组正确；级别徽章冻结与核心一致（KIT A2 48 / B1 75 / B2 27）。
- **单选键分布健康**：64 道单选 A24/B23/C17（51 道三选 A17/B17/C17 + 13 道二选 A7/B6），无回退。
- **日期/星期全部核验**（`date -d`，Asia/Tokyo，34 个日期）：12 月 1 日二、2 日三、3 日四、4 日五、5 日六、6 日日、7 日一、8 日二、9 日三、10 日四、11 日五、12 日六、13 日日、14 日一、19 日六、20 日日、23 日三、24 日四、25 日五、27 日日、31 日四；11 月 4 日三、5 日四、6 日五、11 日三、12 日四、13 日五、18 日三、21 日六、28 日六、29 日日；2027-01-01 五、2027-02-13 六、2027-06-06 日。版面所标星期全部正确。
- **事实外网复核（本轮新鲜查证）**：
  - 給与法改正：11 月 11 日参院可决成立、11 月 18 日公布・施行（共同通信 2026-11-11 / LIMO 等一致）；ボーナス年 4.65→4.70 月、12 月期 2.375 月（LIMO 述「12月期のボーナスは2.375月分」）✓；738,500 / 702,200 円、民间 +3.0%（第一生命经济研究所 11 月 6 日予想）与 round1 一致。
  - M-1：12,663 组史上最多 ✓；31 组 = 30 组 + 外卡 Evers ✓；出順表末尾为豪快キャプテン = 大トリ ✓（ORICON/excite 出順表）；決勝 12 月 20 日 15:00 敗者復活 / 18:30 決勝、ABC·テレビ朝日系、赏金 1000 万円 ✓；去年亚军ドンデコルテ准准决赛败退 ✓。
  - 東京ミッドタウン日比谷イルミネーション：HIBIYA Magic Time Illumination 2026，2026 年 11 月 12 日（木）起 ✓；下鴨神社例年见頃 12 月上旬～12 月中旬（tenki.jp）✓。
  - 其余 round1 已验事实（流行語 30 提名、モナキ、FNS 两夜、GP 榜单与分数、J1 第 19 节 3+7=10 场、天皇杯 16 强 12 月 9 日、年賀状官方日程、今年の漢字、紅白 42=20+21+1、ちいかわ 186.6 億円/1277 万人、KFC 5,990−500=5,490、年末ジャンボ、秋春制日程）本轮重读正文逐项复核，无矛盾；P6「大企業 年間 5.2→5.4 か月、全産業 4.5→4.7 か月」检索未见矛盾，属核心已定稿内容，不另列。
  - 数字验算：2.375 = 1.2875+1.0875、30−28=2（Q93）、20+21+1=42、3+7=10（Q60）、1277 万人=12.77 百万、31=30+1、9 组决赛；范文 175 字实测 175 字。
- **P8 C 节/H 节时态**：C 节「火よう日（1日）には、流行語の発表を見ました」（过去形）+「12月のはじめの2週間」框架，与 H 节范文一致；范文内 12 日（土）J1 观赛与第 19 节赛程（12–13 日）一致。
- **红线**：无国际政治。W49 承诺兑现：流行語结果（含 TO-FILL）、M-1 预告、NHK 杯结果、J1 第 18 节赛程 + TO-FILL、GP 赛程已定、年賀状、京都红叶、读者来信栏（编辑示例 + 德语披露，无编造来信）。

### 德语讲解层审计（逐串扫描）

- **无中文残留**：freeze diff 新增 CJK 仅 13 字（U+3000 ×10、語 ×1、ま ×1、す ×1），皆可解释（页脚/刊头全角分隔符、P1 德文注中引用的日文词 `流行語`、P7 句式示例中的 `ます` 形引用）；简体-only 字符探针 0 命中（Python 逐字计数）。
- **无日语未译残留**：P7 gloss/Fehlerklinik/Satzmuster/Leserecke 全部有德语说明；诊所其余 3 条（未来形、ます后无です、て形连接）准确；8 句「今週のフレーズ」逐字出自本期正文，页码标注（S.1/S.2/S.3/S.4/S.5/S.6）全部正确，德译准确；P8 答案德语简析 150 条逐条核对，除 §一 M1 外无误；数字格式全为德式（12.663、12,77、305,31、3,0 %、5.490）。
- **家具**：页脚 `Lucerna　JAPANISCHE WOCHENZEITUNG VOL.7　Japanischer Text　Deutsche Erklärungen`；页码行 `Seite {n} von 8`；gloss 前缀 `Anm. — `；P8 分隔符 `— Seite {n} —`；8 版页脚齐全，无「·」。

### TO-FILL（继承项，非本轮新问题）

- 6 处带 `TO-FILL` 标签（P1×2、P2×1、P3×1、P4×1、P5×1）+ 3 处裸 `___`（P1「ベスト10」框、P1 短讯 J1 第 18 节、P7 B1「ベスト10」），位置与措辞与 round1 一致，填数轮统一处理。
- 连带状态：P1 头条正文仍为填数前口吻（12 月 1 日发表写未来形「発表されます」），P3 第 1 夜、P5 準決勝结果句同类，填数时须随结果一并改写；本轮不另列为问题。

### 8 版逐版看图（卡片目检）

- P1：干净。刊头/导读条/目录/本周词/TO-FILL 槽位 1–2 清晰；歌川広重浮世绘 + 图注 + 出处齐全；Q7–10 选项全部单行。
- P2：干净。TO-FILL 槽位 6 留空；Q11–24 全部清晰、选项单行；「宝くじ」gloss 单行入盒。
- P3：干净。TO-FILL 槽位 5 留空；东京塔夜景图 + 图注 + 出处齐全；Q29–46 全部清晰、选项单行。
- P4：干净。GP 总结带、TO-FILL 槽位 4 留空；Q47–64 全部清晰；Q57/Q58 为整选项换行、非选项内折行。
- P5：干净。嵐山图 + 图注 + 出处齐全；TO-FILL 槽位 3 留空；Q65–82 全部清晰、选项单行。
- P6：干净。右栏「GPのポイント」框卡面确认印 `シリーズポイント — 2戦の合計点`；图表柱形比例正确（30=30>28=28>24）；Q83–100 全部清晰。
- P7：干净。诊所第 4 条卡面确认印 `Die Zeitangabe steht am Satzanfang.`；Satzmuster 框末卡面确认印 `Muster: bitte bis … einwerfen.`；读者来信栏收进框内、8 句金句 + VOL.8 预告完整；Q101–112 选项单行。
- P8：150 题题面 + 150 条答案全部在位、分组正确、字号均匀；F 组选项 a 卡面确认印 `a. 2戦の合計点`；答案 143 卡面确认印 `die Gesamtpunkte aus 2 Wettkämpfen a`；答案 81 卡面确认印 `Monakis erster Kōhaku-Auftritt`；范文 175 字 + 嵐山红叶图 + 出处齐全。**唯答案 139 为片段句**（见 §一 M1）。

### 机械门禁（全部独立重跑，日志见工作区）

工作区：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-de-round2/`（`gates-round2.log` / `gates-round2.json` / `freeze-diff-current.json` / `p8-extract.json` / `p8-compare-current.json` / `occlusion.json` / `boxtitle/` / `spill/` / `work-log.md`）

| 门禁 | 独立重跑结果 |
|---|---|
| freeze repro（副本重跑 run.py，8 SVG sha256） | **8/8**，rc=0，TOTAL 150，HEAD/FLOW/BOXTITLE 均为 0 |
| freeze diff vs 现行核心 | 新增 CJK 13 字（U+3000 ×10、語 ×1、ま ×1、す ×1，皆可解释）；CJK 总量 13073 → 10594；Latin added 410（德语讲解层 + 家具，预期） |
| p8.py extract | 150/150（noted set 全量） |
| p8.py compare vs 现行核心 | **CLEAN**，keydiff=[137, 138, 139, 140]（E 节翻译题，预期） |
| 单选键分布 | 64 个单字母键 A24/B23/C17 = 三选 A17/B17/C17 + 二选 A7/B6，未回退 |
| occlusion_audit.py（阳性对照先过，6 类全触发；--core 比对） | 0 flags；core 0 flags；NEW vs core 0 |
| boxtitle_check.py | 44 titles、516 body lines、**0 DEFECT**、0 OBSERVE |
| spill_sweep.py | 36 盒、129 候选、**0 SPILL**、129 OBSERVE |
| web PDF 文字层（pdftotext 字节 print = web，> 0；web < 7 MB） | print = web = 50,782 字节；web 2,328,278 字节 |
| print/web 文字逐位比对（PyMuPDF 位置排序） | 8/8 页，posdiff=0，msdiff=0 |
| P8 答案区最小字号 | **9.98 pt**（≥ 9.75 pt 门；≈ 核心实测 9.975 pt） |
| P8 level-chip 计数 vs core | A2 9 / B1 24 / B2 2，两边一致 |
| fix1 五层 SVG 拼接核验 | 6戦 全版 0 处；2戦 / 2 Wettkämpfen / Zeitangabe / einwerfen / Monakis 全部在位；旧串 0 处 |

---

## 三、观察（非问题，记入档）

- **O1 家具与 tables.py 不符（KIT §2 已载明，round1 同项）**：成品 gloss 前缀 `Anm. — `、P8 分隔符 `— Seite {n} —`，而 `tools/tables.py furniture de --target ja` 给出 `HINWEIS　` / `— SEITE {n} —`。成品沿用 W49 ja-de 已出版家具，家族内一致；是否对齐 tables.py 须协调员裁定，本轮不列为内容问题。
- **O2**：P8 答案 24「Party-Eimer」（パーティバーレル）译法可接受；P7 金句「J リーグは、秋春制になりました」德译「Die J. League spielt jetzt im Herbst-Frühjahr-System.」略生硬但意思正确；均未列为问题。
- **O3**：E 节答案 137/138/140 的出处标注写法不统一（`Siehe S. 2` / `Siehe S. 3` / `Siehe Seite 6`），139 修为完整句时可顺带统一为 `Siehe S. 1`，不单独列项。

---

## 四、修复指向汇总

1. **唯一修复**：P8 答案 139 改为完整德语句 `Die Schlagwort-Nominierungen wurden am 5. November verkündet.`（源码 `content8.py` 答案 139 德语简析一处；答案键不变，E 节无字母键）。
2. 修完重渲染 + 全部门禁重跑 + **从头再做一轮全量校对**，零问题方可定稿。TO-FILL 槽位 1–6 按填数轮另行处理，不在本轮修复范围内。
