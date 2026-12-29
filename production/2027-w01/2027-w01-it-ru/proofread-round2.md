NOT FINAL — 1 项问题（P3 注释层未译）；TO-FILL 8 处/6 组按裁决不计。
# 独立校对 round 2 — 2027-w01-it-ru（VOL.11，2027-01-04–01-10）
范围：8 版可见文本逐版精读、150 题答案逐题复核、事实/星期新查、8 图目检、机械门自跑；不改文件。
## 问题
1. P3 注释框（text.md:588-590，p3 卡图同）：原文「Примечание — la custode · il cimitero · la trincea · l'anteprima · smontare l'albero.」只有意大利语词表、无一词俄语释义，违反讲解层全读者母语（SOP §3、brief 范围 1）；本版其余注释框均带俄语释义（如 P2/P4/P5/P6），同族 es/fr/pt 版此框亦有母语释义。五词均真实出现在 P3 正文，缺的只是释义。应为如：la custode (смотрительница) · il cimitero (кладбище) · la trincea (траншея) · l'anteprima (предпоказ) · smontare l'albero (разбирать ёлку)。修后须整轮重校。
## 其余核查（零问题）
- 文本：意大利语拼写/重音/性数/变位/标点、俄语讲解（除上条）无残留他语讲解；注释词均在正文出现；报头/徽章/页脚配对（ИТАЛЬЯНСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.11、ТЕКСТЫ НА ИТАЛЬЯНСКОМ/ОБЪЯСНЕНИЯ НА РУССКОМ）8 版一致，目录页码与级别、跨版引用无误。
- 答案：150 题编号连续（P1 10/P2 18/P3 18/P4 18/P5 18/P6 18/P7 12/P8 38；A2 46/B1 71/B2 33），逐题对题面/正文/图表复核全对；算术验算：IRPEF 52.500→250、55.000→500、差 250、bonus mamme 100×12=1.200、500+1.200=1.700、sconto 30%→70/50%→50；范文实数 89 词（80–100 内）。翻译/配对键读者语+反向题干按裁决合法。
- 日期星期：date -d Europe/Rome 复核 2027-01-02 周六、04 周一、05 周二、06 周三、07 周四、08 周五、09 周六、10 周日、02-16 周二、02-20 周六、2026-12-22 周二，与印面全符。
- 事实新查（网络来源，非 KIT 自述）：Sanremo 2027（16–20/2、Ariston、De Martino 首次主持兼艺术总监、25 Campioni、Primogenito/Santamarea 并列及两歌名）、Lotteria Italia（6/1 21 时后 Rai 1、票 5 欧、头奖 500 万、纸票至 20.30）、saldi（5/1 多数地区、Valle d'Aosta 2/1、Lazio 至 1/3、Lombardia 至 5/3、Veneto 至 28/2、prezzo precedente=近 30 天最低）、manovra（Camera 22/12 以 210–139 通过、IRPEF 33% 延至 55.000、bonus mamme 100/月）均与印面一致；其余赛程/影讯/校历与 trend-it.md 来源清单逐项对合，无矛盾。
- 看图：8 卡逐版目检，无溢出/重叠/压页脚/豆腐块；7 图与图注相符、PD/CC0 出处齐（Duomo CC0、Trieste 商店 PD、Pinelli CC0、Sailer 1956 PD、Mina 1960 PD、Manzoni/Hayez PD、Vermeer PD），P6 图表比例与标注相符。
- TO-FILL：text.md/print/web 各 8 处，与 KIT 6 组清单一致（Lotteria 中奖票、影市排行、Serie A 18ª/19ª、Val di Fassa/Adelboden、SuperLega 14ª、manovra 参议院终票+Gazzetta 日期），未填、未误填；按裁决不阻塞。
- ABSTRACT.txt：单行俄语、无 ASCII 双引号，含刊名/目标语/A2–B2/150 题与本期真实主题。
## 机械门（自跑）
- occlusion_audit：selftest 6 类全触发，0 flags。boxtitle_check：26 titles/295 body lines，0 DEFECT/0 OBSERVE/0 marginal。
- p8.py compare --total 150：CLEAN，core 150 noted = edition 150 noted，missing=[] extra=0 keydiff=[]。
- freeze.py diff core-it→it-ru：added CJK 34 字符全为 U+3000 家具分隔，无 CJK 字形新增；核心 text SHA 复算 575fa8f75f267a6ce8988241d8f33d84426c72351a03288a77dac60560ce266b（49,869B）与派单一致。
- pdftotext -layout print vs web：各 120,260B，逐字节相同；两 PDF 均 8 页 1462.5×2025pt，web 字体子集嵌入（Newsreader/UnifrakturMaguntia/Noto Sans/Noto Serif 等）。
## 四 SHA 复算（与派单/KIT 一致）
- text 253294c3dc40f0553d1de5142e92dfea75f2cca07244b24b31693384553d91da / 57,196B
- print bbf8a4fc9b943fdddfc5b022846fe6c37ff79f193bba7b660dc97451bcb07c02 / 748,952B
- web 65772dd8c3c06cc8164597c3c201bfe845a062a298daa27d5f1096541a7b2c3c / 640,499B
- ABSTRACT e78819fd76c16a8af14b9287f385650ef190168682ef617724f4b066745e8193 / 600B
结论：NOT FINAL，仅问题 1 一项；修复 P3 注释俄语释义后整轮重校。未改任何文件、未 git。
