NOT FINAL — 独立校对 round2（2026-w53-ru-ja，VOL.10，俄语目标 × 日语讲解）

问题清单（3 项，须修后整轮重校）：

1. P8 答案 46 / .text.md 答案区 46（及练习 46 的 key note）：
   原文「46. «Песню года» покажут 1 января. — 主語＋動詞＋時間」
   应改「目的語＋動詞＋時間」。
   证据：«Песню года» 是 покажут 的宾语（对格），покажут 为不定人称
   形式，句中无主语；现注把宾语标成主语，语法讲解错误。核心俄语注
   同误（подлежащее + глагол + время），但注属讲解层，本版可改，
   不触俄语正文冻结。

2. ABSTRACT.txt：
   原文「…今週の話題を素材にした150問の練習と8ページの答え付き。」
   应改如「…150問の練習問題（答えは8ページ）。」或 W52 同槽形
   「答えつきの…150問の練習問題」。
   证据：现文读作「8 页的答案」，与实物不符——答案只占 P8 下半，
   全刊共 8 页。150 问框架本身无误，无 ASCII 双引号，日语其余通顺。

3. P2 图注（印刷面与 .text.md 同）：
   原文「モスクワ、ボロトナヤ広場のスケートリンクのパビリオン。
   1月1日、リンクは普段より遅く開きます。」
   应改保留核心的泛称限定，如「1月1日、スケートリンクは普段より
   遅く開きます」并与照片对象脱钩，或删去该句。
   证据：核心图注为「1 января катки открываются позже обычного」
   （泛指各冰场）；日语用定指「リンクは」紧接博洛特纳亚冰场照片，
   读作该冰场 1 月 1 日晚开，本期正文无此事实（正文只给奥斯坦基诺
   冰场 13:00）。限定词丢失、引入无据具体事实。署名 CC0 无误。

## 四 SHA 复算（与派单/KIT 一致）
- text 69,863 B 7bcce7e790887074cb166ba444c2541252e341306481fce4ee7db23e3e1a2418
- print 763,893 B da188286de27eabbc056fb069c4d28167b830168ac8337f4b07cc96b963253b0
- web 1,014,948 B 6cb42021d5b8b6199c5c7e2aceee1b991f9930f222227b8d4c92198705c5add5
- ABSTRACT 731 B 33f5106cf694a7aa24db676d091109f802e3c5d9bd35e80c94d66bc03778af0f

## 机械门（自跑）
- occlusion_audit svg：自检 OK，0 flags。
- boxtitle_check 版目录：100 titles / 899 body lines，0 DEFECT /
  0 OBSERVE / 0 marginal。
- p8 compare（core vs edition，total 150）：CLEAN，150/150 noted，
  missing=[] extra=0 uncertain=[] keydiff=[]。
- freeze diff rc0：added CJK 3,202（日语讲解层，预期）；removed/
  added 长西里尔串均为 0，removed 为俄语讲解/家具/重排碎片；
  .text.md 题干 130 单题 + 20 组配对与核心逐字同，答案键 1–149
  与核心同，#150 仅 label 译出。俄语正文冻结成立。
- registry（scratch 副本 dump_reg，双方）：150/150，页/级别/key
  全同（题型名译出、#150 label 除外）；与印刷 P8 答案三方一致。
- check_core：golden 8 句 ×2（第 8 句 P7 内）、golden BAD 0、
  gloss fails 0；orphan line-starts 14 处经放大目视均为文本节点
  拆分假报（行首无 。、）」），同基线碰撞 1 处为核心已裁定项。
- pdfinfo 两 PDF 均 8 页 1462.5×2025pt；pdftotext print/web
  逐字节一致（64,898 B）；TO-FILL 两边各 10。
- pdffonts print/web：CJK 仅 JP 面（NotoSerifCJKjp /
  NotoSansCJKjp），无 SC/TC/KR；全部 emb/sub/uni = yes。
- 接缝几何扫（PDF 字符级）：跨脚本相邻负间隙 0、宽间隙 0；
  kinsoku 视觉行行首违规 0。P8 题干俄语词距窄（中位 2.49pt）
  与核心 FINAL 版逐处同形，非本版新缺陷，不判。
- .text.md 内部语义 grep（SOP/proofread/lint/scratch/occlusion/
  geometry/freeze/cover/excerpt/serif/sans/registry/build-log/
  色码）：0。练习阅读序、答案序、金句/来信/模範文（89 词实测）
  与印刷面一致；文末 Morozko 图注对应 P8 印刷图，与 W52 同槽。
- 日期星期 date -d（Europe/Moscow）全核：12-28 Mon、12-30 Wed、
  12-31 Thu、01-01 Fri、01-02 Sat、01-03 Sun、01-04 Mon、
  01-07 Thu、01-09 Sat、01-10 Sun、01-11 Mon、01-14 Thu、
  06-27 Sun，与正文/注/日历条一致。数字复算：28,935−27,093=
  1,842（+6.8%）、图表四值、11 时区/10 小时、假期 11 天均对。

## 日语讲解层精读（P1–P8）
家具照 W52 ru-ja 同槽（ロシア語週刊 VOL.9→10、footer、页码、
解説 — 前缀、盒题俄+日、题型/指示日语、答案头），badge/footer
配对可见；excerpt 与核心头条前三句逐字同，exercises=150。
gloss 见出し語均在正文（check_core gloss fails 0 + 逐项读）；
无俄语/中文讲解残留（俄语仅正文、引用、TO-FILL 原文标记）；
术语一致（真夜中/休日/祝日/約束/開く時刻の一覧等）。
TO-FILL 10 处与核心等值同序、未预写、无答案依赖（逐条比对同文）。
8 卡逐版看图：无溢出/重叠/压页脚；三图与图注署名相符
（Red Square CC0、Bolotnaya rink CC0、Morozko Bilibin 1932 公版，
P2 图注限定问题见问题 3）。
gloss 末行单字（P1 す。/ P2 图注 す。/ P3 い音楽劇。/ P4 り。/
P6 金。）裁定：窄栏正常换行，非 kinsoku 违规、非缺陷，不要求润色。

修完 3 项后须整轮全量重校（SOP §8），零问题方可 FINAL。
本报告只校对，未改版文件、未发布。QC 裁图在
hidden_files/w53/scratch-proof-ru-ja/qc/（无 f 前缀名）。
