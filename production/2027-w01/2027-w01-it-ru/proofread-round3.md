FINAL — 整轮零问题；TO-FILL 8 处/6 组按裁决设计内、不阻塞。
# 独立校对 round 3 — 2027-w01-it-ru（VOL.11，2027-01-04–01-10，修复后全轮重校）
范围：8 版可见文本逐版精读、150 题答案逐题复核、事实/星期新查、8 卡目检、机械门自跑；不改文件、不 git。
## round2 问题复核（已修复）
- P3 注释框五词俄语释义在位：la custode (смотрительница) · il cimitero (кладбище) · la trincea (траншея) · l'anteprima (предпоказ) · smontare l'albero (разбирать ёлку)；五词均真实出现在框前 P3 正文。
- 移位后版式：p3 卡目检注释框在第 2 栏中部（para 4 后），完整在栏内、远离练习分隔线，无压线/重叠/溢出；occlusion 0 flags 佐证。
## 文本与答案（零问题）
- 意大利语拼写/重音/性数配合/变位/标点、俄语讲解层全读者母语、无残留他语讲解（意语仅为被释词/例句/题干）；注释词均在正文出现；无重复词/截断句。
- 报头/徽章/页脚配对（ИТАЛЬЯНСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.11、ТЕКСТЫ НА ИТАЛЬЯНСКОМ/ОБЪЯСНЕНИЯ НА РУССКОМ）8 版一致；目录页码与级别、跨版引用（P3→P5、P7 金句出处页、VOL.12 预告）无误。
- 答案：150 题编号连续（P1 10/P2 18/P3 18/P4 18/P5 18/P6 18/P7 12/P8 38；A2 46/B1 71/B2 33），逐题对题面/正文/图表复核全对，reg.json 与印面一致。
- 算术验算：IRPEF 52.500→250、55.000→500、差 250、bonus mamme 100×12=1.200、500+1.200=1.700、sconto 30%→70/50%→50、metà 100→50；P6 图表比例与标注相符；范文实数 89 词（80–100 内）。
## 日期、事实、图片
- 星期 date -d Europe/Rome 复核：2027-01-02 周六、04 周一、05 周二、06 周三、07 周四、08 周五、09 周六、10 周日、02-16 周二、02-20 周六、2026-12-22 周二，与印面全符。
- 事实新查（网络来源）：Sanremo 2027（16–20/2 Ariston、De Martino 首次主持兼艺术总监、25 Campioni、Primogenito/Santamarea 并列及两歌名）、saldi（5/1 多数地区、Valle d'Aosta 2/1、prezzo precedente=近 30 天最低）与印面一致；核心层未动（核心 text SHA 复算一致），其余事实与 round2 新查结论无矛盾。
- 看图：8 卡逐版目检，无溢出/重叠/压页脚/豆腐块；7 图与俄语图注相符、PD/CC0 出处齐（Duomo CC0、Trieste 商店 PD、Pinelli CC0、Sailer 1956 PD、Mina 1960 PD、Manzoni/Hayez PD、Vermeer PD）。
- TO-FILL：text/print/web 各 8 处，与 KIT 6 组清单一致，未填、未误填；按裁决不阻塞 FINAL。
- ABSTRACT.txt：单行俄语、无 ASCII 双引号，含刊名/目标语/A2–B2/150 题与本期真实主题。
## 机械门（自跑）
- occlusion_audit：selftest 6 类全触发，0 flags。boxtitle_check：26 titles/297 body lines，0 DEFECT/0 OBSERVE/0 marginal。
- p8.py compare --total 150：CLEAN，core 150 noted = edition 150 noted，missing=[] extra=0 keydiff=[]。
- freeze.py diff core-it→it-ru：added CJK 34 字符全为 U+3000 家具分隔，无 CJK 字形新增；核心 text SHA 复算 575fa8f75f267a6ce8988241d8f33d84426c72351a03288a77dac60560ce266b 与派单一致。
- pdftotext -layout print vs web：各 120,753B，逐字节相同；两 PDF 均 8 页 1462.5×2025pt，web 字体子集嵌入（Newsreader/UnifrakturMaguntia/Noto Sans/Noto Serif 等）。
## 四 SHA 复算（与派单/KIT 一致）
- text 0b3dd3ec1b0669eb1231b4bc0b4077647d8943954580191b3b9903edb3db0f84 / 57,314B
- print 200e1b3a114b2f30ec092230b6a5c4630559948192cf2f5d2405edac7c57d1e5 / 749,344B
- web f3fc7b0b82952ddbde81a6e38e09fc372ce97abdfb18c42ba5754e16a6e3ba06 / 640,908B
- ABSTRACT e78819fd76c16a8af14b9287f385650ef190168682ef617724f4b066745e8193 / 600B
结论：FINAL，整轮零问题。未改任何文件（本报告除外）、未 git。
