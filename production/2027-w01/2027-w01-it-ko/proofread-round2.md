NOT FINAL — 2027-w01-it-ko round 2 独立校对：4 类问题（韩文空格/摘要），余项全过
范围：SOP+brief 全文；text.md 逐版精读（意核心+韩讲解）；150 题逐题复核；
8 cards 逐版看图（含 P8/页脚裁图放大）；机械门自跑；日期 date -d；TO-FILL/承诺/SHA。

## 问题清单（逐条）
1. [D2 页脚空格被吃，8/8 页] 页脚印作「텍스트는 이탈리아어 해설은한국어」，
   应为「해설은 한국어」（KIT 自述亦作此式；已 FINAL 的 de-ko 页脚空格正常）。
   证据：p1–p8 cards 页脚 + P8 页脚裁图放大核实，非低分辨率伪影。
2. [D2 P8 答案区韩文词间空格成片被吃] 例：2「베파나는양말에과자를넣어요」、
   5/11「세일은1월5일에시작해요」、12「발레 다오스타에서는세일이」、
   14「온라인에서는14일」、15「시칠리아에서는1월」、23「세일 상품도2년이에요」、
   24「세일은주현절」、48「길이가2.500미터예요」、50「활강은1월」、
   56「표고차보다길어요」、58「기다려지는경기예요」。源文 text.md 空格俱在，
   系渲染 junction 垫距失效；须修 svglib 垫距后整期重渲再全量复校。
3. [D2 交界空格零星] P1 해설「la calza:베파나의…」冒号后无空格；
   P8 图注「Wikimedia Commons,퍼블릭 도메인」逗号后无空格；
   P7 해설「sconto del 30% = 70% 를 내요」助词 를 与前词脱开（应「70%를」）。
4. [ABSTRACT 韩文不顺] 「이탈리아 사람들이 읽는 이탈리아어로 읽으며 배우는
   A2–B2 수준 연습 150제」同义叠用、修饰关系拗口；应改顺（如「…를 소재로 한
   연습 150제, A2–B2 수준으로 이탈리아어 읽기를 배우는 한국어 독자를 위한 판」式）。
   其余摘要要素齐：刊名/VOL.11/日期/主题词/A2–B2/150제/한국어 해설，单行无 ASCII 引号。

## 已核无误
- 四 SHA 自算全符派单/KIT：text 2104ddf7…/52,896B；print(无 .web 后缀)
  a08fb87a…/516,787B；web 2fef0c6f…/757,681B；ABSTRACT 960fcde6…/392B。
  注：派单把 print/web 字节数写反，SHA 与文件/KIT 一致，非本版缺陷。
  核心 text 575fa8f7… 复算不变。
- 答案：150 题编号连续、级别/页码/目录/跨版引用无误；p8 compare CLEAN
  150/150 keydiff=[]；逐题对原文复核无误；IRPEF 0/250/500、bonus 年 1,200、
  合计 1,700、折扣 70/50、范文实数 89 词（80–100 内）均验算正确。
- 讲解层全韩文、无他语讲解残留（Vero o falso/esempio della redazione 仅在核心
  题干/署名内）；注释词均见于正文且带韩文释义；意核心层未动。
- 事实/星期：date -d Europe/Rome 核 1/2 周六、4 周一–10 周日、13 周三、
  2/16 周二–2/20 周六全符；与 trend-it.md 对照无新事实、无红线问题；
  图 7 张出处/授权与 assets/CREDITS.md 及图注相符，图注与图相符。
- TO-FILL 8 处/6 组与 KIT 清单一致（text/print/web 各 8），设计内不阻塞；
  VOL.12 预告/读者来信承诺已印（P2/P5/P7/P8），待下期兑现。
- 机械门自跑：occlusion 0 flags（selftest 过）；boxtitle 36 题 0 DEFECT/
  0 OBSERVE；spill 29 框 0 SPILL/153 OBSERVE；freeze baseline 8/8 字节同、
  diff 增 CJK 3,623（韩讲解层）；pdftotext print=web 111,033B 逐字节同；
  双 PDF 8 页 1462.5×2025pt；pdffonts 仅 Newsreader/UnifrakturMaguntia+
  Noto Sans/Serif CJK KR，emb=yes，无 SC/TC/JP、无豆腐块。
- 8 版看图：无溢出/重叠/压页脚；P1 徽章配对、页脚配对（空格问题见上）；
  除问题 1–3 外版面干净。

## 结论
NOT FINAL：修问题 1–4（尤其 svglib junction 垫距）→ 整期重渲 → 从头全量复校。
未改任何文件（本报告除外）、未 git、未发布。
