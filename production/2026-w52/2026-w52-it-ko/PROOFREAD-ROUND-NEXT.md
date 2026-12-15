# FINAL — 2026-w52-it-ko 独立全量校对（build 3，D-1 修复后新一轮）
独立校对员（新派、怀疑视角），2026-12-15。SOP/AGENTS/brief-proofreader 全文先读；
text.md 全文精读、150 答案逐题复核、8 卡逐张目检、机械门全部自己重跑。零问题。
## 四 SHA 与基本门（实测＝派单＝KIT §5）
- text 60890cb0…7f4 50,603B；print 3293151f…75e 488,880B；web 5985581e…a55 770,994B；ABSTRACT b90897f3…7d8 430B。
- 核心四 SHA 前缀 ea4a3694/83c8c4ca/59f8a14f/1e8f85c0 实测相符。两 PDF 均 8 页 1462.5×2025pt。
- ABSTRACT 单行韩语（无换行）、无 ASCII 双引号，含 VOL.9/A2–B2/연습문제 150개/한국어 해설、练习框架。
- TO-FILL 11 处，上下文多重集与核心逐处相同，未填未改字。pdftotext plain print=web 逐字节同 51,294B，-layout 同 106,082B。
- pdffonts 两 PDF 仅 Noto Sans/Serif CJK KR 子集（+Newsreader/UnifrakturMaguntia），无 SC 面。
## D-1 交界修复（最终 print PDF 独立真墨迹复测）
- 无空格 Latin/数字↔Hangul 313 处：min +0.829pt，负间隙 0，<0.5pt 者 0（L→H min +0.853、D→H +0.829、H→D +2.871、H→L +3.373）。
- 点名处：andare의/vedere의/vincere의 +0.892/+0.951/+0.892、arrivare는 +0.892、essere와 +0.912、manovra는 +0.951、1위부터 +0.951、La Vigilia는 +0.960pt，均有清晰墨迹间隙（P8 卡目检同）。
- 含标点扫描 673 处（H→P 326/P→H 34 等）min 仍 +0.829pt；带空格交界 32 处 min +2.262pt，未恶化。
- SVG 修前/修后逐页比：文本节点全同（377/404/371/354/334/335/469/1772），y 全不变，x 只增不减（dx≥0，P8 最大 +3.5px），无换行重排；svglib.py D2d 只在无空格 Hangul 交界抬 advance、text_w 不变。
## 全版常规轮
- 冻结：freeze baseline 自己重跑 8/8 byte-identical；diff 新增 CJK 3,695 全 Hangul+U+3000、无汉字，新增 Latin 266 为韩语注释内意语词/VOL.9/署名、无英语讲解词，removed 最长 97 字（P1 图注）、无正文被删。
- p8 compare 自己重跑 CLEAN：note-set 150/150、missing=[]、extra_count=0、keydiff=[]；150 答案对题面/原文/图表逐题合（含 39−34=5、34+34=68、42.0/38.8/181.60、范文 95 词）。
- 讲解层全韩语原生：해설/页脚/页码/题型标签/box titles/answers heading 全韩语，无 Pagina/Nota/SPIEGAZIONI 残留；注释词均在正文，缩短未丢范围/分母/模态/总数/期限/月份（如 89/91/100/122 期限、67/82 增长非总量、P6 인쇄 시점 未终表决）。
- 金句 8 条逐字在本期文章（checks PASS，计数 1,3,2,1,1,1,1,1，页码 (1면)…(6면)）；And-you/teaser 短串限定词在位（42.0% 이탈리아인、25명、39점）。
- 意语：con dei 类介词+部分冠词误用扫描 0；拼写/重音/性数/变位随冻结核心，无新增意语错误。
- 事实：Supercoppa Inter–Lazio 12-22 周二 21:00 San Siro 单场决赛、四届 Riyadh 后回意大利，外查来源相符；日期星期 date -d Europe/Rome 逐日核（21 Mon…27 Sun、31 Thu、1-02 Sat、2-16/20）全对。
- P7 来信：编辑示例（esempio della redazione/편집부의 예시예요）+ 제때 도착한 실제 편지는 없었어요 + 여러분의 편지를 보내 주세요 + 좋은 글은 VOL.10에 실려요，下期预告 le vostre lettere vere e i testi migliori，披露完整、与核心逐义同。
- 人称：E TU? 당신은요?（单数对 tu）×4、LETTERE 여러분의（对全体读者）×1，语境分工一致；指令/box titles/ABSTRACT/金句无人称冲突。
- text.md 首行起 masthead La Lucerna/이탈리아어 주간지 VOL.9/SUPERCOPPA NATALE CINEMA 主题在位，导出完整；报头徽章（이탈리아어 주간지 VOL.9）+页脚配对（텍스트는 이탈리아어　해설은 한국어、제 N 면/총 8 면）×8。
- 几何：occlusion_audit 自己重跑 0 flags（selftest OK）；boxtitle 37 titles/331 lines 0 DEFECT/0 OBSERVE/0 marginal；spill 29 boxes 0 SPILL（159 OBSERVE 为 head/band 邻边，与核心几何同）；日志与实测一致。
- 8 卡逐张目检：无溢出/重叠/压页脚/box 边缘墨迹问题；徽章、页脚、图片与韩语图注/出处（퍼블릭 도메인/CC0）逐卡相符。
- q80 栅格差抽查（raw vs final，72dpi 灰度）：print worst 0.000019、web worst 0.000312，与声称一致，≤0.0005。
- KIT build 3 四 SHA 与实测一致；FIX-LOG build 3（D2d）条目在，含 coordinator promotion note。
## 处置
FINAL，零问题。只读校对，未改任何文件（本报告除外），未 insert/commit/push。
