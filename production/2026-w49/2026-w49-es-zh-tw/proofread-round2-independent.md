# W49 es-zh-tw 修复后全量独立校对报告（第 2 轮，SOP §8.4）

- 对象：`/home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-zh-tw/`（目标语西语、读者母语繁體中文台灣用語，VOL.6，8 版）
- 核心冻结版：`/home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-zh-cn/`
- 方式：只读不改，未 insert、未推送、未改版目录任何文件。8 版 cards/*.png 逐版目视全看、text.md 全 1,454 行通读、150 题逐题核键与繁體简析、西语与核心逐句 freeze 比对、门禁独立重跑。繁體独立阅读核查，未以简繁转换代替阅读（OpenCC 仅作残留扫描辅助）。
- **结论：PASS（零缺陷）。150 题全核、8 版全看。**

## 哈希实测（与修复后给定值全对，非 BLOCKED）

- print `La-Lucerna-VOL6-es-zh-tw.pdf`：3,410,427 B，SHA-256 `e3581147466b187834b31fbe2a88b5fa231b01453d20ed796e6cd084efa15fa4` ✓（e3581147…5fa4）
- web `La-Lucerna-VOL6-es-zh-tw-web.pdf`：905,564 B，SHA-256 `bab7b9521493190c66b9b44c082af05c5f75539d194fedc89341d5d771d36cfc` ✓（bab7b952…cfc）
- `2026-w49-es-zh-tw.text.md`：45,165 B，1,454 行，SHA-256 `0e146ef1f9d6d63e750fad6c501be0892adc2932c0dcbca3e9cf4108d5e8926c` ✓（0e146ef1…926c）
- `ABSTRACT.txt`：405 B，SHA-256 `42fba29f2898a54f…`，繁體摘要（含 VOL.6／150 道／A2–B2），无简体残留。

## 首轮 2 项真缺陷复核（均已修复）

- **F-01（P8 答案 135 简析）已修**：现文 `135. El viernes empieza la jornada 15. — 時間放前面，動詞排第二`（text.md 第 1436 行，P8 渲染图答案区同文目视确认）。与核心「时间在前，动词第二」语义一致，与同组 133/134 表述自洽，不再误标主詞/受詞。
- **F-02（P1 目录 Pág.7 标题与徽章相贴）已修**：现行 `Pág. 7Tres niveles, tres herramientas　A2→B2`（标题与徽章间全形空格 U+3000，属允许项）。PDF 文字框实测（PyMuPDF，print 第 1 页）：标题右缘 x=1311.58 pt、徽章 `A2` 左缘 x=1328.18 pt，**间隙 16.60 pt**，与修复者量测一致；P1 渲染图目视间距与其它 6 行同级，无相贴。

## 逐项核查结果

### 1. 8 版目视（cards/p1–p8 逐版全看）
- 无溢出、无重叠、无压页脚、无徽章贴碰、无豆腐块；TC 字形正确（週／讀／講／繁體等）。
- P1：masthead 配对可见（「西班牙語週報 VOL.6」+ 页脚「正文西班牙語 講解繁體中文」）；目录 Pág.2–8 标题/徽章（A2 / A2→B1 / B1 / B1 / B2 / A2→B2 / todos）与各版一致；投票箱插图及标注正常。
- P7：A2 EL PRETÉRITO PERFECTO / B1 DOS PASADOS / B2 EL SUBJUNTIVO 三框题与正文无贴碰；ERRORES TÍPICOS、LA PALABRA、CARTAS DE LOS LECTORES（双语披露在位：西语 Nota + 繁體編輯部說明，覆盖来信+P8 作文两项、顺延 VOL.7，Marta 标注 ejemplo/escrito por la redacción）、FRASES DE LA SEMANA 8 句（Página 1/1/2/2/3/4/5/6）、下期预告 VOL.7 均正常；祈祷书首字母图及 PD 署名正常。
- P8：题目区 113–150 与 RESPUESTAS 答案区（依版面分頁）完整，天鹅钢笔图注在 RESPUESTAS 线前收尾，未压页脚；答案 135 简析修复文目视确认。
- 页脚第1–8版／共8版齐全，VOL.6 一致，VOL.5 出现 0 次。

### 2. 西语正文 freeze（与核心冻结版逐句比对）
- content*.py 无 CJK 字面量多重集与核心**逐项全等：973 = 973**，core-only / tw-only 双向差集皆空——西语正文、题干、选项、答案键西语部分零增删改（拼写、重音、性数、变位、标点随核心冻结）。
- 含 CJK 的混合字面量中拉丁片段差异仅 2 处，均属读者讲解层、非西语正文：核心 P4 桥接语括注「pretérito perfecto:」本版作「把句子改寫成現在完成式（he/has/ha＋-ado/-ido）」（指令完整可懂）；核心 P5 版头中文「抖音：GTA6 与一个肩膀」本版作「#gta6與一個肩膀」（台灣用語处理）。不构成西语差异缺陷。
- 允许项 U+3000 全形空格分隔（如 Pág.7 行）不计差异。

### 3. 繁體讲解层全量通读 + 150 题逐题
- 全文通读：台灣用語原生（網路星期一、影片、電玩、國王盃、歐冠、將臨期、單字、虛擬式、身分證件、巴塞隆納、畢爾包、聖馬梅斯、多明尼加、塞爾塔、馬拉加等），讲解与西语逐处对应（译注词均真实出现在同版正文）。
- 简体残留：常用简体字表扫描 text.md + ABSTRACT 零命中；OpenCC s2t 扫描 text.md 仅 2 处差异，均为「布」（布置聖誕樹、公布的數據），系台灣正字，非残留；ABSTRACT 0 差异。
- 150 题逐题核键与简析：编号 1–150 连续无缺无重（答案区实测 150 条、顺序完整）；与核心逐键比对，147 条带「—」键行逐字一致，137「星期日是投票日。」138「星期一，我們在網路上買一本書。」繁體译文正确，139/140 中译西键正确，150 范例文章实测 99 词；每题繁體简析逐条读过，成分/时态/事实说明均正确（43 主詞＋動詞＋受詞＋地點、44 地點放前面動詞排第二、73 exámenes、93/94 民调差 0.3/6 个百分点、95 CIS el PSOE 領先、135 已修，余同）。
- 观察项（非缺陷，不拦，沿首轮）：P5 译注末尾无句号；配对题简析选项字母与释义相连（如 `25. c — puente＝連假c`），继承核心排式、可辨认。

### 4. 数字/事实、TO-FILL、字体、abstract/masthead
- 数字复算与核心一致：选民 35.958.711 + 2.769.645 = 38.728.356；PP 132 + Vox 52 = 184，加 UPN-PP 2 = 186；350 席、絕對多數 176；P4 十场比分合计 44 球；79,52 %、9.203.551 等 P1/P6 两处口径一致（席位正式计票含 CERA、得票/投票率 Interior 临时 99,99 %，来源 JEC / Interior 已标注）。
- 日期/星期实测（Europe/Madrid `date`）：11-21 周六、11-23 周一、11-27 周五、11-29 周日、11-30 周一、12-01 周二、12-02 周三、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-22 周二、12-23 周三，与纸面全符。
- TO-FILL：text.md 与 8 个 SVG 均 0。
- `pdffonts`：print 与 web 均 CJK TC 24 项（NotoSansCJKtc 16 + NotoSerifCJKtc 8；web 为 LucernaNoto* CJKTC 同数）、**CJK SC 0 项**。两 PDF 均 8 页。
- abstract 繁體（见哈希节）；masthead badge 配对可见（P1「西班牙語週報 VOL.6」、各版页脚「正文西班牙語 講解繁體中文」、版头 NIVEL/级别徽章）。

### 5. 门禁复核（只读重跑，工具 `/home/hatch/workspace/weekly-direct/tools/`，venv `weekly-git/tools/venv`）
- `occlusion_audit.py svg`：自检 OK（6 类 planted 全触发、clean controls 静默），**0 flags**。
- `p8.py extract --total 150`：noted set = 150 of 150。`p8.py compare`（核心 vs 本版）：**CLEAN**，missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]（西译中翻译题，答案本为读者语，繁體译文已核正确）。
- `pdftotext -layout` print/web：各 105,032 字节，`cmp` 逐字节一致；词多重集 diff 双向均为 0（各 6,956 tokens）。web PDF 905,564 B 带文字层。
- P8 最小字号：PyMuPDF 实测 print/web 均 10.125 pt（825 spans）。

## 结论

**PASS，零缺陷。** 首轮 F-01、F-02 均已修复并实测确认；150 题全核、8 版全看、西语 freeze 全等、繁體讲解层无简体残留、门禁全绿。可进入 insert 流程（本校对未做 insert/推送，未改版目录任何文件）。
