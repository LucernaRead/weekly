# W49 es-ru 独立校对报告

**结论：FAIL（3 处真缺陷，须修后重校；未改版目录任何文件）**

版目录：`/home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-ru/`
核心冻结版：`/home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-zh-cn/`

## 构建哈希（实测一致，非 BLOCKED）

- print `La-Lucerna-VOL6-es-ru.pdf`：1,827,701 B，sha256 `d22b3a075f1f3e758a1104265710fe3989e04ddacd1711c6525339fb7bb2ba9c` ✓
- web `La-Lucerna-VOL6-es-ru-web.pdf`：671,085 B，sha256 `56bffa4a60dcb5cecd84c2ce161880a885604686ea7abd8e22914b963193e7fe` ✓
- text.md `2026-w49-es-ru.text.md`：52,710 B，sha256 `66643115be4adb6b05a059b313051e2d2ab269aa14efdc404da57edd1a3a4df1` ✓

## 真缺陷清单

### D1（重点）答案 135 俄语简析成分错误——继承错误未改
- 位置：P8 答案区；`content8.py:65`；`2026-w49-es-ru.text.md:1473`
- 原文：`135. El viernes empieza la jornada 15. — подлежащее + глагол`
- 问题：`El viernes` 是时间状语（不是主语），`empieza` 是动词（第二位），`la jornada 15` 才是主语且在动词之后，无宾语。现简析把句首误标为主语，与核心冻结版已修正的简析「时间在前，动词第二」（核心 text.md:1434）不一致；同组 133/134 均正确写「время впереди」，唯 135 错。
- 建议修法：改为 `время в начале, глагол второй`（或 `время впереди, глагол — второй, подлежащее после глагола`），重渲后复核 P8 与 text.md。

### D2 P7 Marta 信全角括号未本地化，CJK 可见残留 2 字
- 位置：P7 CARTAS DE LOS LECTORES 框；`content7.py:99`；`2026-w49-es-ru.text.md:1122-1123`
- 原文：`— Marta （ejemplo, escrito por la redacción）`（U+FF08 / U+FF09 全角括号，卡片放大目视可见宽括号与大间距）
- 问题：校对口径 CJK 可见残留须为 0，允许项是「Marta 信半角括号本地化」；本版保留了核心版全角括号。实测 print/web pdftotext 均含这 2 个全角字符，text.md 同。freeze diff「added CJK 0」只说明没新增（核心本有），不等于可见残留为 0。
- 建议修法：改为半角 `(ejemplo, escrito por la redacción)`，重渲 P7 并重出 text.md / 双 PDF。

### D3 P5 数字框两处俄语词前空格在版面上消失
- 位置：P5 TIKTOK EN CIFRAS 框；源 `content56.py:26-27`（源串有空格，渲染分段拼接后消失，卡片放大目视确认）
- 原文（版面）：`«Dame Hombro» — 264 200видео`、`#larevuelta — 172,4млн просмотров`
- 问题：数字与俄语词粘连（同框 `748,6 млн`、`38 млн` 均有正常空格），属可见排版缺陷。
- 建议修法：修分段空格保留（如在俄语段首加不可断空格或调整拼接），重渲后放大复核该框四行。

## 观察项（非缺陷，不阻塞）

- O1 P1 目录 Pág.7 行 `Tres niveles, tres herramientas A2→B2`：标题与徽章间距明显窄于其他行，但放大目视仍有清晰空隙、未贴碰；occlusion 亦 0 flag。仅记录。
- O2 配对题答案简析尾部重复字母（如 `25. c — puente = длинные выходные, c`、141–144 同式）：冗余但不错。
- O3 P2 ¿Y TÚ? 俄语「Что вы сделаете за четыре дня」用将来时对应西语条件式 `¿Qué harías…?`，语气略偏，意思可懂。
- O4 答案 56 简析「важнее товарищеского」省略了「матча」，椭圆可懂。
- O5 P1 SVG 内蛾标 `<title>Lucerna 三色蛾</title>` 3 个汉字为不可见元数据，不计可见残留。

## 全量核查记录（其余均过）

- **8 版 cards 逐版目视**（p1–p8 全看，含 P1 目录、P5 数字框、P7 框、P8 答案区放大裁切）：除 D1–D3 外无溢出、重叠、压页脚；P7 各框题（ERRORES TÍPICOS / LA PALABRA / CARTAS DE LOS LECTORES / LA PRÓXIMA SEMANA）完整在框内；P8 答案区完整、150 条齐。
- **西语 freeze**：与核心逐句比对 + SVG 拉丁串多重集 diff，差异仅为分段/俄语释义嵌入/家具语本地化（VOL.6、页脚等），无西语正文句差异；数字/事实与核心一致（俄语侧数字格式本地化如 38 728 356、748,6 正常）。
- **俄语讲解层全量通读**（text.md 1,492 行全读）：除 D1、D3 外语法拼写与西语对应无误；abstract 为俄语且内容对应；masthead 徽章配对可见（ИСПАНСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.6 + 页脚 ТЕКСТЫ НА ИСПАНСКОМ / ОБЪЯСНЕНИЯ НА РУССКОМ）；H-01 双语披露在位（P7 西语 Nota + 俄语 Примечание，Marta 示例标注在，唯括号见 D2）。
- **150 题逐题核键与简析**：键全对（与核心 p8 compare 互证，见下）；简析除 135（D1）外成分/对应正确；137/138 俄译键正确（Воскресенье — день голосования / В понедельник мы покупаем книгу в интернете）。
- **门禁复核（只读）**：
  - `occlusion_audit.py`（--core 核心版）：edition 0 flags，core 0 flags，NEW 0 ✓
  - `p8.py compare` vs core：core 150 noted / edition 150 noted，status CLEAN，missing=[]，keydiff=[137, 138]（俄语翻译题，属预期）✓
  - `freeze.py diff`（weekly-git venv Pillow 13）：added CJK 仅 U+3000×7（允许项）；注 D2 全角括号为继承、非新增
  - pdftotext print/web 词多重集 diff：各 8,108 词，only-print 0 / only-web 0 ✓；双 PDF 均 8 页
  - TO-FILL：print/web/text.md 均为 0 ✓；CJK 可见残留：除 D2 两字外为 0（U+3000 分隔符除外）

修完 D1–D3（必然改变哈希）后须按新哈希重新全量校对，方可 PASS。
