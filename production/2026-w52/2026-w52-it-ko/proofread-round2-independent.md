# NOT FINAL — 2026-w52-it-ko 独立校对 round 2

独立校对员（新派、怀疑视角），2026-12-14。完整一轮：SOP 全文 +
brief-proofreader.md + WEEKLY-KIT/自校 round1/FIX-LOG/SYNC-LOG +
trend-it.md；text.md 全文精读、150 答案逐题对题面/原文/图表复核、
8 卡逐版目检 + P8 答案区四栏放大、机械门全部自己重跑。
结论：**NOT FINAL**，问题 1 类（18 处负间隙交界，见 §1）；其余各门全过（§2）。

## §1 问题清单

### D-1（唯一问题类）P8 答案区 Latin→韩语助词交界真墨迹重叠（负间隙）18 处

位置：P8 RISPOSTE 答案注释，9.75pt，意语词后直接接韩语助词
（는/의/와/으로）或数字接韩语量词处，无空格。
证据：① 放大目检（答案区四栏 2× 裁图）可见字形相叠，如
101–103「andare의 / vedere의 / vincere의」末尾 e 与 의 墨迹相连、
63/64「arrivare는 / guardare는」e 被 는 压住、97「manovra는」a/는 相贴、
71「1위부터」1 与 위 相叠；② 量化：print PDF 逐字 origin +
PIL getmask 真墨迹边（Newsreader / Noto Serif CJK KR，400px 掩模缩放），
全 8 页 Latin↔Hangul、Digit↔Hangul 交界 313 处，真墨迹间隙 <0 共
18 处，全部在 P8 答案区：

| 题号 | 交界 | 真墨迹间隙 |
|---|---|---|
| 22 | La Vigilia는 | −1.07pt |
| 111 | avere의 | −0.87pt |
| 71 | 1위부터 | −0.85pt |
| 102 | vedere의 | −0.85pt |
| 76 | vedere의 | −0.84pt |
| 41 | svelare는 | −0.68pt |
| 97 | manovra는 | −0.62pt |
| 103 | vincere의 | −0.35pt |
| 63 | arrivare는 | −0.32pt |
| 50 | 3Tre는 | −0.19pt |
| 79 | durare의 | −0.19pt |
| 64 | guardare는 | −0.17pt |
| 42 | vincere의 | −0.16pt |
| 41 | avere와 | −0.09pt |
| 64 | avere와 | −0.09pt |
| 51 | 12월 | −0.07pt |
| 36 | prenotazione으로 | −0.04pt |
| 77 | esserci의 | −0.01pt |

另有 7 处间隙仅 +0.03…+0.24pt（100 esercizio provvisorio가 +0.03、
78 cantare의 +0.12、101 andare의 +0.14、43 essere의 +0.22、
10/128 세리에 A는 +0.23、40 uscire는 +0.24），渲染上同样贴连，
修 D-1 时应一并留出余量。带空格的交界无此问题（249 处，
最小间隙 +2.26pt，D2c 修复有效）；问题只在无空格的
Latin 词尾→韩语助词方向（D2c 只修了 CJK run 的 advance，
未覆盖 Latin run 末尾接韩语助词的 advance）。
应为：Latin→Hangul 无空格交界真墨迹间隙 ≥0（建议 ≥0.5pt），
修后整期重渲染并从头再做一轮全量校对（SOP §8.4）。

## §2 其余各门（全部通过，证据）

- **四 SHA 复算**：核心 text ea4a3694…732b 47,151B、print
  83c8c4ca…40c4 428,296B、web 59f8a14f…32f 358,207B、ABSTRACT
  1e8f85c0…d07 263B；本版 text 60890cb0…7f4 50,603B、print
  c75bde3b…d00 488,913B、web c12372f0…c2af 771,015B、ABSTRACT
  b90897f3…7d8 430B——与派单及 KIT §5 逐一相符。
- **意语正文冻结（freeze diff 自己重跑）**：新增 CJK 3,695 字，
  全为 Hangul + U+3000，无汉字；新增 Latin 266 串均为韩语注释内
  引用的意语词/词形、VOL.9、图注署名、范文重排行，无英语讲解词
  （the/and/with/page/answer 等扫描 0 命中）；removed 最长 97 字
  （P1 图注），全为讲解层（Nota/图注/答案简析/家具），无正文被删。
- **讲解全韩语**：해설 前缀、页脚（텍스트는 이탈리아어　해설은 한국어）、
  页码（제 N 면 / 총 8 면）、题型标签（빈칸 채우기/객관식/단어 짝짓기/
  문장 만들기/참 거짓 판단/고치세요/쓰세요）全韩语；P7 FRASI 页码
  已为 (1면)…(6면)，8 页 SVG 文本节点及 text.md 无 Pagina 残留，
  无 Nota —/SPIEGAZIONI 家具残留。意语词表式 해설（P2–P6）与核心
  Nota 词表同构，为目标语词汇表，非讲解残留。韩语注释逐条对意语
  例句核：无误译、无与 ERRORI TIPICI 更正矛盾（화요일/여성형/금요일/
  39점四条一致）；期限语义准确（89/125「12월 31일까지 승인」= entro、
  91「16일까지 마쳐요」、100「31일까지 법이 없으면」、122「16일부터
  20일까지」、P6「인쇄 시점에는 마지막 표결이 아직 끝나지 않았어요」
  与核心 a stampa 义合）。
- **TO-FILL**：11 处，核心与本版上下文逐处相同（多重集一致），
  未填、未改字。
- **P8 note-set（p8.py compare 自己重跑）**：core 150 noted、
  edition 150 noted，CLEAN missing=[] extra_count=0 keydiff=[]。
  150 答案逐题复核：编号连续、键与题面/原文/图表相符
  （含 85: 39−34=5、86: 34+34=68、42.0/38.8/181.60 等数字、
  58 più bella、71 classifica、145 biglietti 与核心注义合）；
  范文 95 词，与核心逐词同。
- **字体**：pdffonts print/web 均只有 Noto Sans/Serif CJK **KR**
  子集（+ Newsreader/UnifrakturMaguntia），无 SC 面。
- **日期星期**：date -d Europe/Rome 逐日核 12-13…12-31、01-02、
  01-06/07/08、02-16/20 及 12-03/07/08/09/11——正文、练习、
  答案、ERRORI TIPICI 中星期全对（如 22 Tue、25 Fri、26 Sat、
  31 Thu、2 Jan Sat、11 Dec Fri）。
- **几何门**：occlusion_audit 自己重跑 0 flags（selftest OK）；
  boxtitle_check 37 titles / 331 body lines，0 DEFECT 0 OBSERVE
  0 marginal。8 卡目检：无溢出、重叠、压页脚；图片与韩语图注相符，
  出处（퍼블릭 도메인/CC0）齐全。
- **PDF**：print/web 均 8 页、1462.5×2025pt；pdftotext plain
  逐字节同（51,294B）、-layout 逐字节同（106,082B）。
- **ABSTRACT**：韩语单行（430B，无换行）、无 ASCII 双引号，
  含 VOL.9、A2–B2、연습문제 150개、한국어 해설，练习框架表述合规。
- **读者来信（F-MAIL）**：P7 LETTERE DEI LETTORI 为编辑部示例
  （esempio della redazione）+ 韩语披露（편집부의 예시예요. 제때
  도착한 실제 편지는 없었어요… 좋은 글은 VOL.10에 실려요），在位。

## §3 处置

只读校对，未改任何文件（本报告除外），未 insert/commit/push，
未碰 weekly-direct。D-1 修后须整期重渲染 + 新一轮独立全量校对，
零问题才可 FINAL。
