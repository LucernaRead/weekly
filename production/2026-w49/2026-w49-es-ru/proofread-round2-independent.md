# W49 es-ru 修复后全量独立校对报告（r2）

**结论：PASS（零缺陷；150 题全核、8 版全看；未改版目录任何文件）**

版目录：`/home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-ru/`
核心冻结版：`/home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-zh-cn/`

## 构建哈希（实测与给定一致，非 BLOCKED）

- print `La-Lucerna-VOL6-es-ru.pdf`：1,827,553 B，sha256 `35a301b6b76e1aca0471e949ff7041dfd7b65248979fd15c77553c3afb975b24` ✓
- web `La-Lucerna-VOL6-es-ru-web.pdf`：670,921 B，sha256 `0108ab8fcedd0abc623a8b9911365094b5e519491b1664d19dd5ae831499ffb3` ✓
- text.md `2026-w49-es-ru.text.md`：52,726 B，sha256 `325385aa2f153a60eb50f6a2988623f018b0839159b98bd9a2c3062512609ef4` ✓
- 校对结束时复测三哈希不变。

## 首轮 3 项缺陷复核（均已修复）

- **D1 答案 135**：P8 答案区与 text.md 均为 `135. El viernes empieza la jornada 15. — время в начале, глагол второй`，与核心「时间在前，动词第二」一致；放大裁切目视确认。✓
- **D2 P7 Marta 信括号**：版面与 text.md 均为半角 `(ejemplo, escrito por la redacción)`；全角括号 U+FF08/U+FF09 在 text.md、双 PDF、8 个 SVG 中残留 0。✓
- **D3 P5 数字框空格**：裁图放大目视确认四行均有可见空格——`748,6 млн просмотров`、`264 200 видео`、`172,4 млн просмотров`、`38 млн просмотров`，无数字与俄语词粘连。✓

## 全量核查记录

- **8 版 cards 逐版目视（p1–p8 全看）**，另放大裁切 P1 目录、P4 练习下部、P5 数字框、P7 CARTAS 框、P8 答案 128–150：无溢出、重叠、压页脚、徽章贴碰；P7 各框题（ERRORES TÍPICOS / LA PALABRA / CARTAS DE LOS LECTORES / LA PRÓXIMA SEMANA）完整在框内；P8 答案区完整、150 条齐。
- **西语 freeze 逐句比对**：核心 text.md 拉丁行成句后逐句在俄语版 text.md 中核对（归一 U+3000、Marta 半角括号、箭头/空格分段差异），西语正文句无差异；反向核对差异仅为家具语本地化（目录 Pág. 行、徽章）、俄语释义嵌入的西语片段与分段。`freeze.py diff`（weekly-git venv，Pillow 13.0.0）：added CJK 仅 U+3000×7（允许项），无新增 CJK 字。
- **俄语讲解层全量通读**（text.md 1,493 行全读）：语法、拼写、与西语对应无误；abstract 为俄语且内容对应（选举、宪法日、Teatro Real、15-й тур、TikTok、150 упражнений A2–B2）；masthead 徽章配对可见（ИСПАНСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.6 + 页脚 ТЕКСТЫ НА ИСПАНСКОМ / ОБЪЯСНЕНИЯ НА РУССКОМ）；H-01 双语披露在位（P7 西语 Nota + 俄语 Примечание，Marta 示例标注在）。
- **150 题逐题核键与简析（1–150 全核，不抽样）**：键全对，简析成分/对应正确；137/138 俄译键正确（Воскресенье — день голосования / В понедельник мы покупаем книгу в интернете）；139/140 西语键与俄语题干对应正确。
- **数字/事实与核心一致**：数字多重集差异仅为俄语侧格式本地化（38 728 356、748,6 / 172,4 млн、264 200、0,3 пункта 等）与核心中文数字表述，西语正文数字不变。
- **TO-FILL 0**（print/web/text.md 均为 0）；**CJK 可见残留 0**（仅 U+3000 分隔符；P1 SVG 蛾标 `<title>Lucerna 三色蛾</title>` 为不可见元数据，不计）。
- **门禁复核（只读，weekly-git venv Pillow 13.0.0）**：
  - `occlusion_audit.py`（--core 核心版）：edition 0 flags，core 0 flags，NEW 0 ✓
  - `p8.py compare` vs core：core 150 noted / edition 150 noted，status CLEAN，missing=[]，keydiff=[137, 138]（俄语翻译题，属预期）✓
  - pdftotext print/web 词多重集 diff：各 8,110 词，only-print 0 / only-web 0 ✓；双 PDF 均 8 页，文本层无 CJK/全角残留 ✓

## 观察项（非缺陷，不阻塞）

- O1 P4 练习 52–55 选项 c/d 行尾（`más tarde de`、`gana o se`）与相邻栏（59 题 `del otoño`、D 栏下划线）栏距极窄，放大目视仍有间隙、无字形重叠，occlusion 亦 0 flag。仅记录。
- O2 D3 修复在 text.md 留下双空格（`264 200  видео`、`172,4  млн`），版面空格正常、PDF 文本层无粘连；仅 text.md 字面双空格。
- O3 首轮观察项 O1–O5（P1 目录 Pág.7 行距、配对题简析尾部重复字母、P2 ¿Y TÚ? 将来时对应条件式、答案 56 椭圆、蛾标 title）复核仍属可懂/不可见，不构成缺陷。

零缺陷，PASS。
