FINAL — 独立校对 round 3（2026-w53-zh-tw-ja，VOL.10，整轮全量重校，零问题）

四 SHA 复算与派单/KIT 一致：
- text 53,894 B a6c55de26f2f569347bada0d7097dae244810de5cb9dd1593193e9396b87ca9a
- print 1,394,814 B 6bf39f73494a00f6e7c7d38cb69c9c5c30edd8f19e060237ae2a7830dc38bfb8
- web 1,159,064 B 49170d0f53c8828c8e3774101472e6cd701a98e3a440e705d7709e885701c2e1
- ABSTRACT 558 B c317683e487d64b6b18aefb8a3061d7e9adc75d003cd89c83bf3f56b6c219c75
核心四 SHA 亦与核心 KIT 一致（text 48,810 c9fc505a…、print 1,193,368 ff50ce79…、web 957,561 77853000…、ABSTRACT 494 c087605b…）。

上一轮 6 项逐项验证关闭（渲染成品 + 去空白文本实测）：
1. P5「12月28日からあと25日です」在册（あと25日 1 处）。
2. P7 金句与 ABSTRACT 均为「一つの真夜中、二つの都市、3連休」；「一つの深夜」0 处；「深夜0時」5 处均带 0時 限定，保留成立。
3. 散場→退場 7 处（P2 栏目条、P7 B1 标题/释义/金句、答案 19/135/149）；帰路 grep 0（text.md、print 文本层）。
4. P7 B1「學測（大学入試）」在册；答案 107「學測は1月22日から」。
5. P2「1月1日0時から6時に南京三民駅か臺北小巨蛋駅から乗ると無料です」。
6. KIT 计数实测一致：freeze 新增 CJK 4,355、JP sans 节点 837、pdftotext -layout 90,634 B。

整轮全量核过、无问题：
- freeze baseline 8/8 byte-identical、核心完整性复核通过；strict-CJK diff rc=1，新增 CJK 4,355 全为日语讲解层（裁定成立，同 W52 同槽类）。TC 面节点 diff：serif 仅 P3「仰望・河口」一处 ・ 切分至 JP serif（JP serif 1 节点即此 ・）；sans 增删仅 badge/页码行/注釈前缀｜/今週のことば段（英译日）。繁體正文冻结逐字零改动。checks.py PASS（金句 8 条各 2 次、SIMP_ONLY_HITS []、P4 dots [582.5, 977.0, 1371.5]、P6 bars [548.0, 634.6, 935.6, 980.0]）。
- 双 CJK 分层：SVG census 仅 Noto Serif/Sans CJK TC（serif 1,337、sans 154）+ JP（sans 837、serif 1）+ Newsreader/DejaVu/UnifrakturMaguntia，无 SC/KR 面；TC 面节点无假名串入；pdffonts print/web 仅 TC+JP（+Newsreader/DejaVu/UnifrakturMaguntia），全部 emb/sub/uni=yes。JP 面繁體字形均为被讲解的繁體术语/专名，与同槽先例一致。
- 日语讲解 P1–P8 逐页精读（SVG 行重构 + 8 卡渲染成品对照）：术语一致（最低工資/本薪（基本給）区分、NT$ 不换円、躉船と浮船あわせて23隻、おすすめ観覧場所は両岸に8か所、HBL男子ベスト8と女子の進み具合）；gloss 見出し語均在正文出现；限定词（約/逾/首度/あと等）保留；无英文讲解残留、无截断句/重复词。
- 接缝双向几何扫（自写，PIL 实测字宽，TC index 3 / JP index 0 核名）：2,838 个接缝候选，最小 gap −0.08px（舍入），重叠（<−0.5px）0；kinsoku 行首违例 0。occlusion_audit 自跑 0 flags（阳性对照六类全触发）；boxtitle 48 titles 0 DEFECT/0 OBSERVE；spill 0 SPILL。8 卡逐页看图无溢出/重叠/压页脚，图注与图相符、出处齐（Belinda CC0、作者不明 PD、Bain News Service PD、Thought Catalog CC0、Eli Francis CC0）；P8 答案区全覆盖裁图（qc/p8-answers.png）目视无遮挡，答案最小字号 13.0px=9.75pt、末基线 y=2542.16、页脚带 2580、余量 37.84px。
- 答案三方：p8 compare CLEAN 150/150、keydiff=[]；编号 1–150 连续、页序分隔在册；逐题对题面/原文复核无误。金句 8 条逐字（各 2 次）、来信编辑范例 + 延期披露在册、範文 136 字与核心一致。算术复核：999−360=639、13分14秒=794秒、30,900−29,500=1,400、30,900−20,008=10,892、1,400/29,500=4.745%、106分=1時間46分、12月28日→1月22日=25天、360秒=6分。
- .text.md 内部语义 grep 全类 0：serif/sans/色码/SOP/proofread/lint/scratch/freeze/registry/occlusion/cover/Noto。TO-FILL 24 处逐页与核心等值（P1×2 P2×2 P3×1 P4×13 P5×6；日期多重集 2027-01-01×8、2027-01-03×10、2026-12-27×6），未预写任何结果。
- 家具同 W52 zh-tw-ja 同槽：badge「繁體中文正文　日本語解説」P1+每页页脚、VOL.10、页码行「第Nページ／全8ページ」。excerpt 与已发布 donor zh-tw-de/it/ru frontmatter 逐字一致，exercises=150。
- date -d（Asia/Taipei）核星期：12/25 Fri、12/28 Mon、12/30 Wed、12/31 Thu、1/1 Fri、1/2 Sat、1/3 Sun、1/5 Tue、1/21 Thu、1/22 Fri、1/24 Sun、2/25 Thu、3/27 Sat，与版面全合。
- ABSTRACT 日语单行、无 ASCII 双引号，150問/A2～B2/日本語注釈框架齐，事实只取本期内容。
- pdfinfo 双 PDF 均 8 页 1462.5×2025pt；pdftotext -layout print=web 逐字节一致（90,634 B），TO-FILL 各 24。

结论：整轮全量重校零问题，FINAL。
