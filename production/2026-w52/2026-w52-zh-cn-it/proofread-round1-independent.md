FINAL — 独立校对 round 1（2026-12-15，zh-cn-it，VOL.9）：整轮零问题，可定稿。

对象：简体中文目标、意语讲解；核心 core-zh-cn（简体冻结，繁简独立，未参考繁体版）。
方法：SOP 全文、weekly-git/AGENTS.md、通用校对 brief、KIT、自校记录；
8 卡逐张目检 + 意语讲解层逐条对核心（freeze 差分全量 536 串）+ 150 题逐题键核
+ 机械门自跑。未改构建文件（本报告除外）、未 insert/commit/push、未在版目录跑 run.py。
杂散 2026-w52-zh-cn-zh-cn.text.md 经 cmp 与核心 text 逐字节相同，系核心副本，发布排除。

四 SHA 复算全对：text 734500ad…f755a（46,382B）、print d13f6bbc…21e6（883,484B）、
web q80 ca354afa…459a（733,279B）、ABSTRACT 8c9be7a1…dbca（378B）。

机械门（自跑）：occlusion_audit selftest 过、0 flags；boxtitle 56 titles/626 body
0 DEFECT/0 OBSERVE/0 marginal；spill 36 boxes 0 SPILL（104 OBSERVE 为邻框文本）；
p8 compare CLEAN 150/150 missing=[] extra=0 uncertain=[] keydiff=[]，note-set 相等；
freeze --strict-cjk rc=0，新增 CJK 0、新增 Latin 536 串，与 KIT 一致（每页 CJK
减少仅页脚/讲解家具字，正文无丢失）；pdftotext print=web 逐字节同（各 45,731B）；
pdfinfo 均 8 页 1462.5×2025pt；pdffonts 仅 SC 面（Serif/Sans CJKsc）+ Newsreader
+ UnifrakturMaguntia，无 TC/JP/KR 面。

意语层：限定全保留（范围 in questa lista、口径 secondo il rapporto/非官方、
quasi/oltre、总数 3.284、月份 dic./gen./nov./ott.、期限 fino al 23 dic. incluso /
dal 24 dic.）；金句 8 条与 E tu? 5 框对核心无添加事实；tu 人称全版一致（无 Lei/Voi）；
介词+冠词无误（con gli amici、con un clic、per la stagione、di una sola persona，
无 con dei 类）；英文残留 0（budget 为意语借词，注释已并列 bilancio）。
150 键逐题对题面/原文/图表复核，算术（358−328、328×3、1074−984、125/2、
240−125、预算合计 3284）全对；锚点 Q2=16、Q4=328、Q7=C、Q9=B、Q113=A、
Q116=A、Q121=A、Q122=B 全对。事实锚点全在版面：哈尔滨 12-16 10:00 开园、
298 元至 12-23、328 元自 12-24、冬至 12-22（date -d 验周二）、vivo S70
3399 元起 12-18 开售；TO-FILL-1…9 各恰 1 次、逐字同核心；红线未碰中国国内政治。

版面：8 卡徽章/页脚不压图、右缘不触边、CJK↔Latin 交界无粘连/吃空格、孤标点无、
VOL.9/VOL.10 不断行、7 图图注与授权小字齐；text.md 首行刊名+VOL.9+主题、
各版页眉意语；ABSTRACT 意语单行、无 ASCII 双引号、含刊名/分级/150 题。

裁定记录（非问题）：web q80 渲染差均值 0.000426、P1 0.001861 超 0.0005 门——
自渲 print/web P1 对照（100dpi，均值差 0.00152，差集中冰雕照片区），照片与文字
肉眼无可辨劣化、无马赛克/色块，q80 放行，不需 q85 重压。P6 图题 bilancio di
esercizio 与下注 dati di esercizio 及中文「练习预算」同境，意为练习预算，不误读。
