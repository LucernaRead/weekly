NOT FINAL — 2027-w01 es-fr 独立校对 round 2（VOL.11，刊期 2027-01-04–01-10）

独立校对员全量一轮：SOP 与 brief 全文、KIT/SYNC-LOG/自校 round1/trend-es/承诺清单、text.md 全文精读（西语核心+法语讲解层）、150 题逐题对题面/原文/图表复算、8 张 cards 逐版看图、事实新查、机械门自重跑。未改任何文件（本报告除外）、未发布、未 git；run.py 只在 scratch 副本跑（OUT 改 scratch-out）。

## 问题清单（6 项，须修复后整期重渲、从头再校一轮）

1. **源码与渲染成品不一致（可复现性破裂）**：scratch 副本重跑 run.py（零 FLOW OVERFLOW/HEAD TOO WIDE，TOTAL 150，MODELO 83 词），P1–P5 SVG 与版目录逐字节一致，**P6/P7/P8 不一致**。源码（content56.py/content7.py/content8.py，mtime 13:09 UTC）含修正版文字，SVG/cards/PDF/text.md（SVG 13:08、text 13:10、PDF 13:59 UTC）仍是旧版；KIT 四 SHA 描述的是旧成品，重建即变。以下 2–4 项即其具体差分。
2. **P6 法语注事实错误**：成品「20 — euros, el décimo del Niño (le billet à 20 euros)」；应为源码的「le dixième à 20 euros」。证据：正文同页「El décimo cuesta 20 euros y el billete entero, de diez décimos, 200」，本页词表亦作「el décimo, le dixième de billet」——billet（整张）是 200 欧元，20 欧元的是 décimo。
3. **P8 答案简析同类错误 ×4**：24 与 83「El Niño : 200 000 euros par billet」、126「Le billet coûte 20 euros」均应为 par dixième / Le dixième（源码已改）；91「Moins de 2 000 euros : au bureau」应为源码的「au bureau de loterie」（正文：en una administración）。答案字母本身（24 B、83 B、91 C、126 A）无误，错在法语简析。
4. **P7 全角括号残留**：成品读者来信「— Marta （ejemplo, escrito por la redacción）」为全角（）（CJK 家具字形，卡片上可见宽间隙），源码为半角「(ejemplo, escrito por la redacción)」。KIT §9 称此为「核心原样保留」，但源码已改半角，成品与源码必居其一为准——现状态两者矛盾。
5. **P1 法语行溢出框外（看图发现，机械门未拦）**：CINCO CLAVES 框底行「Chars mardi, couronne mercredi, soldes jeudi.」x=1461.5、字号 19，框右缘 x=1862（1439.5+422.5）、框底 y=1308，基线 y=1300；卡片裁图确认文字越出米色框右缘、压在框底边上。occlusion 0 flags、spill 0 SPILL（该行仅记 OBSERVE「ABOVE -12.00px」），属工具盲区，须缩短该行或换行后重渲。
6. 由 1 推论：**KIT §7 与自校 round1 的「freeze/p8/occlusion 全绿」结论只对旧成品成立**；修复 2–5 后须整期重渲并更新 KIT 四 SHA 与 SVG SHA，再送独立校对整轮复核，不得只补渲 P6–P8 后沿用本轮结论。

## 其余核查（零问题部分）

- **150 题逐题复算**：编号 1–150 连续（P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38；A2 43/B1 79/B2 28，与 registry 一致），答案与题面/原文/图表逐题相符（含配对 25–28/52–55/141–144、翻译 137–140、范文实测 83 词∈80–100）；数字复算：200.000−40.000=160.000、20%=32.000、净 168.000，二等净 68.000，大衣例真原价 64、「antes 100」为假且标注 EJEMPLO。法语简析除问题 3 外与事实相符，千分空格/百分比前空格正确。
- **文本精读**：讲解层全法语、CJK 汉字可见字符 0；全部译注词在正文真实出现；金句 8 句逐字摘自 P1–P6 且页码标注正确；目录/跨版引用/级别徽章（141 枚，style_check 错配 0）无误。西语核心与 core-es 冻结一致（见 freeze）。
- **日期星期**：Europe/Madrid `date -d` 复核 2027-01-03 周日、01-04 周一、01-05 周二、01-06 周三、01-07 周四、01-08 周五、01-09 周六、01-10 周日、01-11 周一、01-14 周四，正文与法语注逐一相符。
- **事实新查**（不信 KIT 自述）：Alcoy 1866 首记/1885 连续/Bando 1924/1914 雪停、Igualada 1895、Granada 1912（BOE-A-2011-3415 等）；El Niño 55 系列、37.922 奖/系列、头奖 200.000/ décimo、净 168.000、三 reintegros、10:00 停售；Copa 八强 1-5–1-7 全部对阵与时刻、Europa–Real Madrid 唯一 en abierto（La 1/TV3）——均与正文一致。rebajas 标为 costumbre、roscón 价格标为 12 月快照，状态语义正确。
- **8 版看图**：除问题 4、5 外无溢出/重叠/压页脚；图片与出处、图注相符（P1 Velázquez 1619 PD、P3 Alcoy CC0 Zarateman、P5 线描标注非照片、P7/P8 PD）。P7 中栏下半留白为核心版式密度。
- **TO-FILL 与承诺**：SVG 与 text.md 各 11 处（P1×1、P3×1、P4×6、P6×3），与 KIT §5 清单及核心同槽位逐字一致，未预写结果；读者来信示例+披露、承诺顺延 VOL.12，兑现方式与承诺清单一致。
- **机械门自重跑**（scratch：hidden_files/w01/scratch-proof-es-fr-r2）：occlusion_audit 阳性对照 OK、0 flags；boxtitle_check 48 titles/290 行、0 DEFECT/0 OBSERVE/0 marginal；spill_sweep 38 boxes、0 SPILL（147 OBSERVE，含问题 5 该行）；p8.py compare core 150/edition 150、CLEAN、keydiff=[137,138]（法语参考答案，预期）；freeze diff 新增 CJK 8 全 U+3000、新增 Latin 429（法语讲解层）；style_check 8 页、纸色 #fbfaf6、P8 最小字号 10.12pt、CJK 可见 0；pdf_edge_scan 0 TOUCH/0 NEAR；pdftotext print/web 各 52,461 B、cmp 逐字节一致；pdffonts 双 PDF 全部 emb/sub/uni（Newsreader+UnifrakturMaguntia+Noto CJK SC 家具子集，web 为 Lucerna* 改名子集）；checks.py 断言（徽章×1、TO-FILL 11、CJK 0、ABSTRACT 单行无引号）与实测相符。
- **四 SHA 复算**（与派单及 KIT 一致，但如问题 1 所述为旧成品）：text `5e37af1efd85e94add40799de1ad980f2472ebb674999df2914b6c0e4dfe81df`（51,451 B）；print `8e9bc4fe84a8eaa60a881601104d84b7e13a421b8e7d695882a7906a8ccf7bbb`（535,275 B，8 页）；web `1e0d295692500f242d722af0c0e2833081a702da6a252f605f308333c000760f`（300,092 B，8 页）；ABSTRACT `e2a831652619544a492166e0893cec07a75d26c8512a2424d26ed1aee5d14597`（311 B，法语单行）。

结论：NOT FINAL。修复路径明确（源码已有 2–4 的修正、问题 5 缩短 P1 法语行），整期重渲后更新 KIT 并重新送整轮独立校对。
