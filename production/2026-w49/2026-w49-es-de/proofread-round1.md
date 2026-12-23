# W49 es-de 独立校对报告（2026-12-23）

对象：`weekly-direct/production/2026-w49/2026-w49-es-de/`（西语目标、德语读者，VOL.6）
依据：SOP §8；本版 WEEKLY-KIT；核心 `weekly-git/production/2026-w49/core-es/WEEKLY-KIT.md`。
方法：8 版 text.md 全文逐版精读（1,469 行）+ SVG 文本节点与核心多重集差分 + 150 题逐题核键与德语简析 + 8 张 cards 逐版目视（含 P1 目录、P4 配对、P7 框题裁图放大）+ 机械门禁独立重跑。只读，未改源文件、未推送。

## 结论：FAIL（2 项真缺陷）

### 真缺陷

**F-01（P8 答案 135 简析成分分析错误）**
印刷：「135. El viernes empieza la jornada 15. — Subjekt + Verb + Objekt」。
正确分析：`El viernes` 是时间状语，`empieza` 是动词，`la jornada 15` 是主语（后置主语），全句无宾语。简析把时间状语误作主语、把主语误作宾语，成分全错。此错继承自核心中文简析「主语+动词+宾语」，德语版照译未纠。建议改如「Zeitangabe + Verb + Subjekt（kein Objekt）」或等义表述。键本身（句子）正确。

**F-02（P7 框题德语副题溢出框外）**
「ERRORES TÍPICOS　Typische Fehler」一行：德语副题 `Typische Fehler` 起于 x=1709.7（23px 粗体），右端越过浅底框右缘、也越过版心右缘（页脚右端约 x=1862），`Fehler` 大半落在框外白纸上（cards/p7-lengua.png 裁图目视确认）。occlusion_audit 对此 0 flags（框题非其 BOXTITLE 覆盖类），构建者「无溢出」自查未发现。须缩短副题或降字号后重渲复审。

### 观察项（非真缺陷，不单独阻断）

- **P1 目录 Pág.7 行**：标题「Tres niveles, tres herramientas」（17px，x=1527.5）与级别「A2→B2」（x=1770.9）墨迹间隙实测仅约 2px，目视读作「herramientasA2→B2」相贴；无重叠、occlusion 0 flags，系核心 F-08 既有排法（核心已接受）。其余目录行（Pág.2–6、8）标题/级别/页码均正确、间距正常。
- **P3 框题**「EL TEATRO REAL, EN TRES DATOS」右端同样越出浅底框（核心西班牙语原题，冻结未动）；与 F-02 同型，修 F-02 时可一并裁定口径。
- **P4 配对题 52–55 右栏 c/d 两行**越栏贴近相邻栏文字（「más tarde de」贴「del otoño。」、「gana o se」贴 D 栏题线），与核心逐像素同位，KIT 已声明为核心固有版式；无遮盖。
- **P1 译注**「elecciones anticipadas」在正文作「elecciones generales anticipadas」，两词真实出现但不连排；其余译注词（escrutinio general、mayoría absoluta、puente、festivo、pedir el día、Inmaculada、ópera、premio、director artístico、belén、vela、jornada、derbi、aplazado、eliminatoria、en abierto、freestyler、dembow、hombro、examen、modo estudio）均真实出现在对应版正文。
- **答案简析电报体**：多条为名词短语式（如 24「Madrids Lichter: an am 21. November」、89「nach Schließung」、95 尾词「umgekehrt」指与另两家方向相反，须结合正文理解）；60–64、75–78 九条仅西语公式（jugar →ha jugado 等），无德语词，与核心一致。66/80 以 Straße 译 acera/街头，不如 Gehweg 精确（71 条已正确注 Gehweg）。均可读、不误导键。
- **P3/P5「¿Y TÚ?」德语段**末句「Schreib uns zwei Sätze.」省去西语原句的「en español」（P2/P4 均译出）；P5 HINWEIS 末项无句号；P2「la Inmaculada = 8. Dezember.」省冠词。属润色级。
- KIT 记 P8 spans 402，实测 print/web 均为 405 spans（计数口径差，最小字号一致）。

## 逐项核验（通过部分）

- **西语正文与核心一致性**：SVG 文本差分显示西语正文、题干、选项、数字、图注、金句未改；移除项为中文讲解与家具，新增项为德语讲解（freeze diff：新增 CJK 仅全角空格 U+3000 共 11 个，汉字新增 0）。唯一西语面例外为翻译题重瞄（见下）与家具德语化。
- **德语讲解**：逐版精读，拼写/大小写/性数格无误（der Kalender、die Schlagzeile、das lange Wochenende、künstlerischer Leiter、amtliche Auszählung、absolute Mehrheit 等）；数字注德语小数逗号/千分点正确（38,7 Mio.、748,6 Mio.、172,4 Mio.、31,9 %、0,3 Punkte、264.200 Videos），与纸面西语数字对应。
- **150 题键与注**：逐题复核，键与核心一致；p8 compare 独立重跑 CLEAN，keydiff=[137,138]。137「Sonntag ist Wahltag.」、138「Am Montag kaufen wir online ein Buch.」德语译文正确；139/140 题面德语、键与核心逐字相同（El escrutinio general es del 4 al 7 de diciembre. / Cada escaño tiene que contar.）。其余简析除 F-01 外成分/事实无误（43 Subjekt+Verb+Objekt+Ort、44 Ort zuerst、45 Subjekt+Verb+Zeit、46 间接问句、133/134 时间状语在前、136 疑问词句首均正确）。范文实测 99 词。
- **H-01 双语披露**：P7 西语披露句冻结在位（sin cartas reales ni textos de la página 8… ambas promesas pasan al VOL.7）+ 德语披露句在位（Keine echten Briefe, keine Seite-8-Texte — Beispiel gedruckt, beide Versprechen auf VOL.7），同时覆盖来信与最佳 P8 作文、顺延 VOL.7；示例信 Marta/Pekín/ejemplo 标注在位，未编造获奖者；P7 下期预告含 tus cartas y los mejores textos de la página 8。
- **目录/页码/徽章/金句**：P1 目录 Pág.2–8 标题与级别（A2、A2→B1、B1、B1、B2、A2→B2、todos）正确（Pág.7 间距见观察项）；8 版页脚 Seite 1–8 von 8 齐全；VOL.6 共 9 处 + VOL. 6 顶栏 1 处，无误写；P7 八句金句逐字摘自本期正文，规范化空白后每句在 text.md 恰出现 2 次（正文+P7），德语译注与页码标注（Página 1/1/2/2/3/4/5/6）正确。
- **中文残留**：print/web 文字层、text.md、ABSTRACT 汉字均为 0，TO-FILL 为 0；ABSTRACT 一行德语 446 字节、无 ASCII 双引号，主题/题数/分级属实。
- **8 版目视**：P1–P8 逐版看过；除 F-02 与观察项外，无溢出、重叠、压页脚、豆腐块；P3 版画及署名、P7 祈祷书图、P8 天鹅图及图注（在 RESPUESTAS 分隔线之上）均完整。

## 机械门禁（独立重跑，2026-12-23）

- `occlusion_audit.py svg`：自检 OK（6 类 planted 全触发），**0 flags**。
- `p8.py extract --total 150`：noted set = 150 of 150。
- `p8.py compare`（核心 vs 本版）：**CLEAN**，missing=[]、extra=0、keydiff=[137, 138]。
- `freeze.py diff`：新增汉字 0（仅 U+3000 ×11）；各版 CJK 计数 15–21 全为全角空格。
- print/web 文字层：`pdftotext -layout` 两版均 103,529 字节、7,995 词，逐字节相同（cmp 一致），词级多重集 diff 双向 0；web 423,238 字节 <7MB 且带文字层。
- P8 最小字号：PyMuPDF 实测 print/web 均 **10.12 pt**（405 spans），≥ SOP §1.1 下限 9.75 pt。
- 页数：print/web 均 8 页。

## 哈希实测（与 KIT §6 一致）

- print `La-Lucerna-VOL6-es-de.pdf`：1,557,314 字节，SHA-256 `96d5ab0a5adb4adf5c33de950fb8ff4afbea723a25cc78e72ed31bdaea55dcac`
- web `La-Lucerna-VOL6-es-de-web.pdf`：423,238 字节，SHA-256 `e3e19d662e9d30a04f350cb63ae6f67aef33195675ce72533a05c3a0e374e04e`
- `2026-w49-es-de.text.md`：45,089 字节，SHA-256 `49d146413fe88c2529d44fba17c14f8740d943e83d9f71751527ca639e629aef`
- `ABSTRACT.txt`：446 字节，SHA-256 `d05ec52dc0b96f6b448d03b42a0ba1b78e0c0ca2a8b8d0e913c2030a7dcaf4e6`
- 8 SVG 前 8 位与 KIT 一致：p1 f4793962、p2 68465c0f、p3 ecbfa30e、p4 2c8f7108、p5 f08110d5、p6 5ef2891a、p7 de704e8a、p8 42fc2b10。

## 处置建议

修 F-01（135 简析）与 F-02（P7 副题溢出）后整期重渲，并按 SOP §8 从头再做一整轮全量校对；观察项由协调员裁定是否顺手处理（Pág.7 间距、P3 框题与 F-02 同型，建议同批裁定口径）。
