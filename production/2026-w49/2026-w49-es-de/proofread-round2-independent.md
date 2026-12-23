# W49 es-de 修复后全量独立校对报告（r2，2026-12-23）

对象：`weekly-direct/production/2026-w49/2026-w49-es-de/`（目标语西语、读者母语德语）
核心冻结版：`weekly-direct/production/2026-w49/2026-w49-es-zh-cn/`
依据：SOP §8.4（修后从头再校一轮）；首轮报告 `proof-es-de.md`（F-01、F-02 已修）。
方法：只读。8 版 cards 逐版目视 + text.md 全文通读（1,470 行）+ 西语与核心逐句比对 + 150 题逐题核键与德语简析 + 机械门禁独立重跑。未改版目录任何文件，未 insert、未推送。

## 结论：PASS（零缺陷）

150 题全核、8 版全看，无真缺陷。首轮 F-01、F-02 均已修复并复核通过（见下）。

## 哈希实测（与派单给定值一致）

- print `La-Lucerna-VOL6-es-de.pdf`：1,557,346 B，SHA-256 `32f6ceb1b9eb84ffc0f56b679491083c7f95a32d4230f21d41e42164a684c413`
- web `La-Lucerna-VOL6-es-de-web.pdf`：423,264 B，SHA-256 `e3a705f52ed997406aa1be42489c358463ea551480809ff07fcc4fdb99aeb12b`
- `2026-w49-es-de.text.md`：45,118 B，SHA-256 `ba4385b00f42cdb024c4f787a434b7c6c636fbebf63a5a9591535a3a37da187e`

## 首轮缺陷复核

- **F-01（答案 135 简析）已修**：现印「135. El viernes empieza la jornada 15. — Zeitangabe zuerst, Verb an 2. Stelle, Subjekt danach」，与核心已改简析「时间在前，动词第二」一致，成分分析正确（El viernes 时间状语、empieza 动词、la jornada 15 后置主语）。P8 卡片与 text.md、PDF 文字层三处一致。
- **F-02（P7 框题溢出）已修**：「ERRORES TÍPICOS　Typische Fehler」完整落在浅底框内（副题 18.5pt，x=1705.2，框右缘 x=1862；cards/p7-lengua.png 目视确认副题右端在框内，未越版心）。

## 全量核验

- **8 版目视（P1–P8 全看）**：无溢出、重叠、压页脚、徽章贴碰、豆腐块。P7 框题见上；P8 答案区完整，图注在 RESPUESTAS 分隔线之上；8 版页脚 Seite 1–8 von 8 齐全；masthead 配对可见（SPANISCHE WOCHENZEITUNG VOL.6 / TEXT AUF SPANISCH / ERKLÄRUNGEN AUF DEUTSCH，P1 另有 SPANISCH, WIE SPANIEN ES LIEST）。首轮观察项（P1 目录 Pág.7 标题与 A2→B2 间隙紧、P3 框题「EL TEATRO REAL, EN TRES DATOS」右端越浅底框、P4 配对题 52–55 c/d 两行贴邻栏）本轮仍在，均为核心固有版式、首轮已裁定不拦，本轮不另计缺陷。
- **西语正文 freeze**：核心 text.md 全部非汉字行（≥12 字符）规范化空白后逐行在德语版中查存，仅 3 行不在：版 slug 行及两处中文标点碎片（「he/has/ha + -ado/-ido）。」「sonido «Dame Hombro»（《Dame」），无西语正文、题干、选项、图注、金句差异。SVG 文本多重集差分：新增汉字 0，仅 U+3000（各版 5–14 个，含 P8「　✓」）；移除项为中文讲解与家具及其重排碎片。翻译题 137–140 按读者语言重瞄（137/138 西→德、139/140 德→西），属允许项。
- **德语讲解层全量通读**：拼写、大小写、性数格、与西语对应无误；数字注德语小数逗号/千分点正确（38,7 Mio.、748,6 Mio.、172,4 Mio.、31,9 %、0,3 Punkte、264.200 Videos），与纸面西语数字对应。ABSTRACT 为一行德语，主题/题数（150）/分级（A2–B2）属实。
- **150 题逐题核键与简析**：1–150 全部核过，键与核心一致（p8 compare keydiff 仅 [137, 138]，为翻译题重瞄，德语译文正确）；简析除已修 135 外成分/事实无误。范文 99 词属实。
- **数字/事实**：与核心一致（29-N、132 席、176 多数、38.728.356 选民、79,52 %、jornada 15 比分、748,6 M 等）。
- **残留**：text.md、print/web 文字层汉字均为 0（U+3000 除外，text.md 内 211 个全角空格；另有全角｜（）标点，非汉字）；TO-FILL 为 0。

## 机械门禁（独立重跑，只读）

- `occlusion_audit.py svg`：自检 OK（6 类 planted 全触发），**0 flags**。
- `p8.py extract --total 150`：noted set = 150 of 150。
- `p8.py compare`（核心 vs 本版）：**CLEAN**，missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]。
- `pdftotext -layout` print/web：各 102,952 字节、7,568 词，逐字节相同（cmp 一致），词多重集 diff 双向 0；两版均 8 页，web 带文字层。
- 注：`freeze.py diff` 因 `tools/venv` 不存在（系统 Pillow 10.2.0，工具拒绝运行）未能直跑；西语 freeze 改以 SVG 文本多重集差分 + text.md 逐行查存等价核验（见上），结论不变。
