# 独立校对报告（修复后全量重校）— W49 es-pt（La Lucerna VOL.6，西语目标 × 葡语读者）

校对员：独立校对（只读 + 跑门禁，未改版目录任何文件、未 insert、未推送）
对象：`/home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-pt/`
核心冻结版：`/home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-zh-cn/`
首轮报告：`hidden_files/w49/proof-es-pt.md`（FAIL，F-01 / F-02 两项，已修）
方法（SOP §8.4，修后从头全量重校，不抽样）：text.md 全文 1,480 行逐版通读 +
150 题逐题重推键与简析 + 8 版 cards 逐版目视 + 机械门禁独立重跑
（工具 `weekly-direct/tools/`，venv `weekly-git/tools/venv`）。

## 结论：PASS（零缺陷）

**150 题全核（1–150 逐题键 + 葡语简析）、8 版全看（cards/p1–p8 逐版目视），
无缺陷。** 首轮 F-01、F-02 均已正确修复且无连带改动（见下）。可定稿。

## 哈希实测（与派单逐项一致，非 BLOCKED）

- print `La-Lucerna-VOL6-pt.pdf`：1,551,432 B，
  SHA-256 `30f6e5d79af42867bc3b47ee6a44ecf6e87188b251783cbd7e563ccd15b975d1`
- web `La-Lucerna-VOL6-pt-web.pdf`：420,161 B，
  SHA-256 `96c95c0a167128872592420eacc91853a7d9034e01bce6167712e5c5d73f7a66`
- text.md `2026-w49-es-pt.text.md`：45,382 B，1,480 行，
  SHA-256 `fd208ff6cae6765f049ebd88387ceeb8f621e17fd64ebb66b2f21def52170ada`
- ABSTRACT.txt：442 B，一行葡语，无 ASCII 双引号，
  SHA-256 `cab806cb26fe11ef92a814913dab14a56474ac9432da5beff78aa1e5466c425a`
- 两 PDF 均 8 页，1462.5×2025 pt；P8 最小字号 PyMuPDF 实测 print/web
  均为 10.12 pt（≥9.75 pt 下限）。

## 首轮 2 项复核

### F-01（答案 135 简析）— 已修正确
印刷（text.md:1459–1460，P8 目视同）：
`135. El viernes empieza la jornada 15. — Tempo primeiro, verbo a seguir`
与 133 注法一致，句法描述正确（`El viernes` 句首时间状语、主语后置
`la jornada 15`、无宾语）；键不变。折行正常，与相邻答案无接触。

### F-02（讲解层 subjuntivo → conjuntivo）— 已修正确，无漏改、无误改
独立 grep 核实（text.md、content*.py 源、print/web 文字层三处一致）：
- `conjuntivo` 共 **6 处**，全在葡语讲解层：P7 B2 bridge 注
  `«cuando» + futuro pede conjuntivo; …`（text.md:1070）、P7 错误诊所注
  `«cuando» + futuro: conjuntivo.`（text.md:1102）、答案 109
  `cuando + conjuntivo: sepa`、110 `es posible que + conjuntivo: sea`、
  111 `ojalá que + conjuntivo: haya`、112 `cuando + futuro: conjuntivo sepa`
  （text.md:1431–1434）。
- `subjuntivo` 全文件仅剩 **2 处**，均为西语目标语本身：栏题
  `B2　EL SUBJUNTIVO`（text.md:1059）与正文
  `Después de «cuando» con futuro, va el subjuntivo: …`（text.md:1060–1061）。
- 修复者「讲解层实为 6 处」属实；首轮报告称 7 处但逐项只列 6 处，
  无第 7 处漏改，西语两处未被误改。

## 全量通过项

### 1. 8 版目视（cards/p1–p8，1950×2700，逐版看过）
无溢出、重叠、压页脚、豆腐块、徽章/标题贴碰。P1 刊头配对标注
`TEXTOS EM ESPANHOL　EXPLICAÇÕES EM PORTUGUÊS — PARA LEITORES PORTUGUESES`
清晰可见，目录 Pág.2–8 与级别徽章齐；P7 金句框 8 句 + 葡语释义排版正常，
B2 栏与错误诊所已为 `conjuntivo`；P8 答案区 150 条齐全，109–112
`conjuntivo`、135 新注均清晰无接触，天鹅图与出处标注在位。P1 目录
Pág.7 行徽章、P4 练习 B 组 c/d 行与邻栏间距紧凑但无接触（与 occlusion
0 flags 一致），非缺陷。页脚 `Página N de 8` 与配对标注 8 版一致。

### 2. 西语正文与核心冻结版逐句比对（freeze）
- `freeze.py diff`（core es-zh-cn svg vs edition svg）：新增 CJK 仅
  U+3000 全角空格 6 个（允许项），汉字 0。
- 长字符串（>25 字符）字面量差分（content*.py）：核心 377 条中不在本版
  的仅讲解层条目——含汉字讲解的条目（葡语替换，西语前缀逐字保留）、
  刊头英文 tagline（换葡语配对标注，KIT 已披露）、Marta 示例信
  （仅全角括号改半角，KIT 已披露）。新增 197 条全为葡语讲解层/双语栏题。
  西语正文、题干、选项、数字无任何差异。
- 数字多重集 core vs edition 差异全部可解释：葡语小数逗号
  （31,9 / 0,3 等）、葡语千分空格（38 728 356 等）、中文月份数字消失；
  西语数字本身逐字保留。合计复核：选民 35.958.711 + 2.769.645 =
  38.728.356；PP+Vox = 184（+UPN-PP = 186）；350−176 = 174；
  民调差 0,3 / 6 / 约 10 点；第 15 轮 10 场比分相加 44 球，均与正文一致。

### 3. 葡语讲解层全量通读 + 150 题逐题核对
- P1–P8 全部葡语逐版通读：语法、拼写、重音、性数、动词变位与附着代词
  （`Lê/escolhe/Completa/Ordena/Olha/Procura`、`envia-as`、`Escreve-nos`、
  `acende-se`、`constituem-se`、`joga-se`）、欧葡词形与术语
  （`prémio`、`diretor`、`dérbi`、`eliminatória`、`secção`、`passeio`、
  `pretérito perfeito simples`、`particípio`、`imperfeito`、`conjuntivo`）
  均正确且全版一致；译注词逐词在同版西语正文核到。
- **150 题逐题核对完毕**：编号 1–150 连续无缺重（P8 答案区程序核
  恰为 1..150），分版 10/18/18/18/18/18/12/38 与徽章相符；每题键
  独立重推与印刷键一致，每条葡语简析与西语原文对应关系正确
  （含配对题 25–28 / 52–55 / 141–144、翻译题 137–140、开放题 150
  范文实测 99 词）。
- P7 金句 8 句逐字摘自本期 P1–P6（程序核每句全文恰出现 2 次：
  正文 + P7），葡语释义与页码标注正确；读者来信示例标注与西+葡
  双语披露（两项承诺顺延 VOL.7）在位，未编造获奖者。

### 4. 残留与标注
- TO-FILL：text.md、print、web 文字层均为 0。
- CJK 汉字：text.md、print、web 文字层均为 0（U+3000 全角空格为
  已知允许项，freeze 新增 6 个）。
- ABSTRACT 葡语正确（含刊名、目标语、A2–B2、150 题、本期主题，
  `estão a ler` 欧葡进行体）；masthead badge 配对 8 版可见（见 §1）。

### 5. 门禁复核（只读独立重跑，2026-12-23）
- `occlusion_audit.py svg`：自检 OK（6 类 planted 全触发、clean
  controls 静默），**0 flags**，exit 0。
- `p8.py extract --total 150`：noted set = **150 of 150**。
- `p8.py compare`（core es-zh-cn vs edition）：status **CLEAN**，
  missing=[]，extra_count=0，uncertain=[]，keydiff=[137, 138]
  （翻译题键随读者语，符合预期）。
- `freeze.py diff`：新增 CJK 仅 U+3000 ×6，汉字 0（见 §2）。
- print/web 文字层：`pdftotext -layout` 两版均 103,126 字节，
  词级多重集 diff 双向 **0**；web 420,161 B < 7 MB 且带文字层。
