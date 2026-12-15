NOT FINAL — 2026-w52-es-ru 独立校对 R2（2026-12-14，渲染成品 8 cards + print/web PDF 全量核）

## 问题（俄语讲解层；西语正文冻结无误）

1. **P7 金句译文丢限定**：第 7 句西语 «Para presidir en la primera votación hacen falta 176 votos, la mayoría absoluta de 350.» 俄译只剩 «176 голосов — абсолютное большинство из 350.»，丢「主持（主席选举）+ 首轮投票 + 需要」；核心中文为「首轮当选主席需要 176 票，即 350 席的绝对多数」。第 4 句 «El anuncio de la Lotería de Navidad…» 俄译 «Реклама лотереи вышла 6 ноября» 丢 de Navidad（圣诞彩票）。
2. **P7 B2 桥注俄语拼写/表述**：«cuando о будущем — сослагательное; так же es probable que и quizá без уверенности.» 中 «так же» 应为 «также»；且未明说 es probable que / quizá 后接 сослагательное（核心中文桥注有此限定）。
3. **P8 答案简析限定丢失/误述**：
   - 79：«56 % рассматривают подержанный подарок (>54 % в 2025-м)» 读作 2025 年 >54%，原文为 56% 高于 2025 年的 54%（frente al 54 % de 2025）。
   - 118、128：«56 % — подержанный подарок» 丢情态 «рассматривают дарить»（核心「56% 考虑送二手礼物」，65/79 有此词、此二处无）。
   - 67：«Бюджет молодёжи — 177 евро» 丢 «средний»（presupuesto medio，核心「平均 177 欧元」）。
   - 21：«Король: Сочельник, 21:00» 丢 «обращение»（mensaje del rey，核心「国王致辞平安夜 21:00」）。
4. **P7 读者园地俄语披露缩水**：«Настоящих писем нет: пример, обещание — VOL.10.» 丢「截稿时 / 本期登载示例 / 承诺顺延」限定（核心中文三项齐全；西语 Nota 本身完整）。
5. **P5 PARA SEGUIR 俄语摘要丢限定**：«цена и серия с субтитрами 25-го» 丢「每件价格与总价」及「西语字幕/西语剧集」（西语：precio de cada uno y el total；episodio en español con subtítulos en español；核心中文保留）。

## 已核无误

- 四 SHA/字节与派单及 KIT 一致：text 60,684B 883eb9b3…f2e；print 831,578B b58637fb…b56；web q85 552,251B 11e72c47…900；ABSTRACT 600B 53256e8f…cc6（俄语单行、无 ASCII 双引号、含刊名/VOL.9/主题/150 题/A2–B2）。8 SVG SHA 与 KIT 一致。
- 西语冻结：content diff 非讲解行仅 P8 图注缩短（Dominio público…，KIT 已记）与报头家具；El Gordo 周二 12-22、新 Cortes 周三 12-23、29-N 宣告未完成且不印党派席位为正式结果（no imprime escaños… 在文），TO-FILL 共 10 处与 KIT 清单一致。日期星期 date -d（Europe/Madrid）全对（21 周一…27 周日、28 周一、31 周四、2027-01-05 周二、01-06 周三、03-22 周一）。
- 150 题：编号 1–150 连续，级别 A2 48/B1 74/B2 28、题型 47/52/16/7/6/4/13/4/1、范文 89 词，实测与 KIT 一致；答案逐题对题面/原文复核（含税 400000−40000=360000、20%=72000、到手 328000；二奖 108000），键与核心一致，p8 compare CLEAN、noted 150=150、keydiff=[137,138]（译俄题，设计如此）。金句西语 8 句逐字在正文+P7 各 1 次。
- 机械门自跑：freeze diff 新增 CJK 9（全 U+3000）、新增拉丁 201（逐条裁定为重排西语碎片/家具/答案注碎片）；occlusion 0 flags（阳性对照 OK，NEW vs core 0）；boxtitle 47 titles/465 行 0 DEFECT（盒标题齐）；spill 38 boxes 0 SPILL；pdf_edge_scan 8 页 0 TOUCH/0 NEAR；style_check rc=0（8 页、纸色、徽章 138 错配 0、CJK 可见 0、P8 最小 10.12pt）；checks.py PASS。
- pdftotext print=web 逐字节一致（61,486B；-layout 125,430B 亦一致），web 文字层完整，pdffonts 子集字体齐全。
- 8 cards 逐版目检：无溢出/重叠/压页脚，图片与出处齐。西里尔 serif 词距窄但为正：P8 答案词距实测中位 0.236em（拉丁 0.244em，parity 接近），裁图可见间隔、无墨迹粘连。右缘 ink：P2 一行距右缘 52.7pt（其余版 ≥64.5pt），与核心同行同值、edge scan clean，为核心继承、非本版新增。
- text.md 首行 `# 2026-w52-es-ru` 为 es 家族 slug 惯例（核心及同族各版同），紧随报头块含 La Lucerna / VOL.9 / EL GORDO·LAS CORTES·LA NAVIDAD，未作缺陷计。

修复上述 5 项后须整轮复校至零问题方可 FINAL。本轮未改构建文件，未 insert/commit/push。
