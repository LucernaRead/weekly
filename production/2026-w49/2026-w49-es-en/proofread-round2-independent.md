# W49 es-en 独立校对报告（修复后第二轮，SOP §8.4）

对象：`/home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-en/`
（目标语西语、读者母语英语，VOL.6，8 版，150 题）
核心冻结版：`/home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-zh-cn/`
首轮报告：`hidden_files/w49/proof-es-en.md`（FAIL，F-01、F-02 两项，已修）
校对方式：只读全量复校，未改版目录任何文件，未 insert、未推送。不抽样：
8 版 cards 逐版目视、text.md 全 1,473 行通读、150 题逐题核键与简析、
西语与核心逐句 freeze 比对、门禁工具独立重跑。

## 结论：PASS（零缺陷）

150 题全核、8 版全看，首轮 2 项缺陷均已修复且无新缺陷引入。

## 哈希实测（与派单给定值一致，非 BLOCKED）

- print `La-Lucerna-VOL6-es-en.pdf`：1,549,211 B，
  SHA-256 `fbdbc2fdc0453bc3456c0d7c610aaf347e6afb9f05f738626b1c3701d9e0f529`
- web `La-Lucerna-VOL6-es-en-web.pdf`：417,904 B，
  SHA-256 `b60ae7579cfe9c6cbeb9d791a9a5483213b91fc6cc8dd91159cdad4e6786d452`
- text.md `2026-w49-es-en.text.md`：44,455 B / 1,473 行，
  SHA-256 `503d2368494849f10f3b587ed792f91dbe8463c2ee6d3693ff35e5f928648113`
- ABSTRACT.txt：405 B 一行英文，
  SHA-256 `e45723a255e09e182f82bb2521d65847c80a5a458cf2320b1936efadb030ef0b`；
  内容含刊名 VOL.6、29-N 结果、宪法日与十二月长周末、Teatro Real、
  Liga 第 15 轮、TikTok、A2–B2、150 题、答案英文讲解，与本期一致。

## 首轮 2 项复核（均已修复）

- **F-01 已修**：P8 答案 135 现为
  「135. El viernes empieza la jornada 15. — Time first, verb second」
  （text.md、print、web 文字层、P8 卡面四处一致），与核心冻结版
  「时间在前，动词第二」口径一致；133 同式、134「Time first」不变。
  答案 43「El Teatro Real ganó el premio en Viena. — Subject + verb +
  object + place」为真 SVO，正确保留，未被误改。
- **F-02 已修**：P7 Marta 信现为半角
  「— Marta (ejemplo, escrito por la redacción)」；全角括号
  U+FF08/U+FF09 在 text.md、print、web 文字层残留均为 0，西语词句未动。

## 全量校对结果

### 1. 8 版 cards 逐版目视（p1–p8 全看）
无溢出、重叠、压页脚、豆腐块。P1 刊头徽章
「TEXT IN SPANISH　EXPLANATIONS IN ENGLISH — THE EDITION FOR
ENGLISH-SPEAKING READERS」配对可见，页脚「Spanish text　English
explanations」、Page 1–8 of 8 在位；P1 结果框、目录 Pág.2–8 与级别
（A2 / A2→B1 / B1 / B1 / B2 / A2→B2 / todos）与各版一致。
P2 日历框、P3 版画与图注（Narciso Méndez Bringa 1890，dominio
público 出处在位）、P4 十场赛果表、P5 数据框、P6 结果框与两图表
（176/174、1/4/24 天）、P7 三栏框题（ERRORES TÍPICOS / LA PALABRA /
CARTAS DE LOS LECTORES 标题均在框内）、P8 答案区 1–150 均实际看过，
无贴碰遮挡（P4 Q59「del otoño」与左栏行尾相邻但不重叠，occlusion
0 flags 佐证）。

### 2. 西语正文 freeze（vs 核心冻结版，逐句）
- 源码差分（content12/34/56/7/8.py，core vs 本版）：删除行中无汉字者
  仅文件头注释、P1 刊头西语 tagline（换为英语读者配对标注）与 F-02
  全角括号行（西语词句不变、仅括号改半角）；其余删除行均为中文讲解层。
  无西语正文、题干、选项被删改。
- text.md 行级比对：本版非核心逐字行 400 行，逐行核过，全部为英文讲解、
  英文家具、译题（139/140 英文题干）与英文答案简析；其中夹带的西语
  词目（译注词、答案键）与核心一致。西语正文行与核心逐字相同
  （允许项 U+3000 家具分隔符除外）。
- freeze.py diff（core svg vs edition svg）：新增 CJK 共 7 个，
  全部为 U+3000（p2–p8 各 1，p1 为 0）；汉字新增 0。

### 3. 英语讲解层全量通读 + 150 题逐题核键
- 译注（P1 snap general election / official count / absolute majority /
  long weekend；P2 public holiday / book a day off / feast of the
  Immaculate Conception；P3 opera / prize / artistic director /
  nativity scene / candle；P4 matchday / derby / postponed / knockout
  tie / free to air；P5 freestyle rapper / dembow beat / shoulder /
  exam / study mode）、各版英文副题、¿Y TÚ? 英文、P7 三栏英文桥与
  四条错误诊所英文、P7 金句 8 句英文 gloss（页码标注 Página
  1/1/2/2/3/4/5/6 正确）、P8 题型说明逐条读过，语法、拼写、与西语
  对应均无误。P7 双语披露（西语 Nota de la redacción + 英语 From the
  editors…）在位，Marta 信标注 ejemplo / 编辑部撰写，未编造获奖者。
- **150 题逐题核完**：题号 1–150 连续无缺重（分版
  10/18/18/18/18/18/12/38）；每题键与简析对照题干与正文逐题验过，
  含匹配组（25–28、52–55、141–144）、时态组（未来时 16–20、
  比较级 56–59、现在完成时 60–64 与 101–104、过去时 105–108、
  虚拟式 109–112、动名词 75–78）、造句（43–46、133–136，含 43 真
  SVO 与 135 时间在前）、翻译（137「Sunday is voting day.」、
  138「On Monday we buy a book online.」、
  139「El escrutinio general es del 4 al 7 de diciembre.」、
  140「Cada escaño tiene que contar.」均正确）、150 范文实测 99 词。
  无错键、无错简析。

### 4. 数字 / 事实 / 残留
- 与核心一致；算术复核：35.958.711+2.769.645=38.728.356；
  PP+Vox=132+52=184、+UPN-PP=186；民调差 31,9−31,6=0,3、
  32,5−26,5=6；第 15 轮十场合计 44 球。
- 日期星期以 Europe/Madrid 核验：2026-11-21 周六、11-23 周一、
  11-29 周日、11-30 周一、12-01 周二、12-04 周五、12-05 周六、
  12-06 周日、12-07 周一、12-08 周二、12-22 周二、12-23 周三，
  与纸面一致。
- TO-FILL：text.md / print / web / 8 SVG 均为 0。
- CJK 残留：text.md、print、web 汉字均为 0（text.md 仅 U+3000 ×203
  家具分隔符）；全角括号 0。abstract 为英语，masthead badge 配对可见。

### 5. 门禁复核（只读独立重跑，工具在 weekly-direct/tools/）
- `occlusion_audit.py svg`：自检 OK（6 类 planted 全触发），**0 flags**。
- `p8.py extract --total 150`：noted set **150/150**。
  `p8.py compare`（core es-zh-cn vs edition）：**CLEAN**，
  missing=[]、extra=0、keydiff=[137, 138]（es→en 翻译键按读者语重瞄，合法）。
- `freeze.py diff`：新增 CJK 7 个，全部 U+3000；汉字 0（见上）。
- pdftotext -layout：print / web 均为 103,845 字节、8,191 词，
  词多重集差双向均为 **0**；两 PDF 均 8 页、1462.5×2025pt，
  web 带文字层。

## 观察项（非缺陷，不阻塞；首轮已记，本轮未变）

1. P1 译注前缀「Note |」、P2–P5「Note —」，全期不一致（核心同式照译）。
2. Q2 键 20:00 未限定半岛，简析已注 (mainland)，与核心同题同键。
3. 答案 137/138 简析「As in the text」为宽松表述，译文本身正确。
4. 答案 150「✓Model text…」勾与文字间无空格；P1 目录 Pág.7 行标题与
   A2→B2 徽章相贴。均为排版紧贴，目视可读，occlusion 0 flags。
5. P3/P5/P7 中栏下半留白为核心版式继承，非本版引入。

## 处置

PASS，零缺陷。首轮 FAIL 的 F-01、F-02 已修复并经本轮全量复校确认，
无新缺陷；本版可按正常流程 insert（本校对未 insert、未推送）。
