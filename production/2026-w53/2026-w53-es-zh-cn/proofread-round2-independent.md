FINAL

# Proofread round 2（独立校对）— La Lucerna VOL.10 西班牙语周报（简体中文讲解版，W53，2026-w53-es-zh-cn）

独立校对员（怀疑视角，新派）。范围：SOP 全文、W53 校对 brief、本版
WEEKLY-KIT + proofread-round1、核心 core-es WEEKLY-KIT（核心独立校对
round6 首行 FINAL）、W52 同 slug es-zh-cn 家具/ABSTRACT 先例；渲染成品
上核：.text.md 全文逐版精读（西语正文、简体讲解、150 题题面/键/简析）、
8 卡逐版目检、机械门自跑（日志在 scratch-proof-es-zh-cn/，QC 图在
其 qc/ 子目录，card-p1…p8.jpg，非 f 前缀）。只写本报告，未改版文件、
未发布（run.py/dump_reg 只在 scratch 副本跑，未在版目录跑）。

## 四 SHA 复算（与 KIT 逐字一致）

- text 51,361 B `77a167daa475fbf2e92e53564d0989ec54db78f8b9e945687e9e3ffc001cc949`
- print 2,094,668 B `9e4ec4db067ff0b6df9daeee69e856f363455bc9ae7d4ead6cb6842d3f9c70b3`
- web 682,545 B `2b75baacf6c1fa97330c8dd84d4b615e6b8ba7152849eabad10be9d1f27e01c1`
- ABSTRACT 352 B `1d38c37ba4826e7ca890a223dc3f38d178cba90b36f0f14f7d34fa74a3b52d68`

核心四 SHA 亦复算一致（text 51,241 d4e937a0…、print 2,087,228
27a784aa…、web 675,636 aef7041d…、ABSTRACT 270 14518432…）。
print/web 均 8 页；pdftotext print 与 web 均 52,208 B，cmp 逐字节一致。

## 核查结论（逐条）

- 西语正文 freeze 零漂移：源 diff（bslib4/content12/34/56/7/8/svglib/
  run/dump_reg/render）与核心仅 7 处——页脚「正文西班牙语　讲解简体
  中文」、P1 刊别行「西班牙语正文　简体中文讲解 — 给简体中文读者的
  版本」、P8「— 第 {pg} 版 —」、题 148 简析、render 命名/docstring 3 处；
  content34/56/7、svglib、run、dump_reg 与核心逐字节相同。freeze
  baseline 核心 8/8 SVG byte-identical、核心未被改动；freeze diff 新增
  CJK 146（全家具+刊别行+P8 第 N 版×8+太阳门）、新增 Latin 1（题 148
  简析「148. A — Puerta del Sol 」讲解引用），删除串逐条为刊别行英文、
  页脚 LUCERNA SPANISH WEEKLY×8、— PÁGINA N —×8、题 148 旧简析两段。
  scratch 副本重建 8 SVG 与成品 SVG 逐字节相同，成品与源对应。
- P8 note 148：简析印「Puerta del Sol 太阳门」（P8 卡目检确认），旧
  「¿dónde está la plaza? 广场在哪」全文 0 残留；西语题干「¿Dónde está
  la ___ del Sol? (A. Puerta · B. Liga)」冻结，键 A 不变。
- 讲解全简体中文：繁体独有字扫描 0，简繁不混排；无西语讲解残留（西语
  仅正文、题面、词条引用、图说署名）；限定词不丢——往年惯例（rebajas
  1-6 线上/1-7 门店，*Fechas de costumbre 注）、待国会追认（养老金
  +3,5% 与交通，convalidación 明示、未写成定案）、农户个人说法非官方
  均价（产地价 1,50，图注 *Precio dicho por un agricultor, no media
  oficial）、12 月 20 日价（Aledo 3,99/白葡萄 2,95，P2/P6 均注日期）、
  上限 40,000（大众组，题 48 简析「大众组上限 40,000 人」；总计 hasta
  42.000）、预估非定版（IPC adelantado no es definitivo，金句与题
  95/96/140 一致）、上届收视标注（5,97 millones 为去年数）、DGT 预计
  口径（espera 23,9 millones）。
- 字体面：pdffonts print 为 Newsreader + UnifrakturMaguntia + Noto
  Serif/Sans CJK SC，web 为 Lucerna* 子集改名版（同 SC 面）；无 TC/JP/KR。
  SVG 文本节点核：含汉字节点全在 Noto Serif/Sans CJK SC 面，Newsreader
  节点汉字 0，汉字不上拉丁面。kinsoku 碎片（行首标点文本节点 16 处）
  与核心逐字相同、为核心 FINAL 既有排版，本版零新增。
- 答案三方 150/150：scratch 登记表（dump_reg）与核心 diff 仅题 148
  简析一行，键 150/150 不变（A2 43/B1 79/B2 28；按版
  10/18/18/18/18/18/12/38；范文 83 词）；p8 extract 150/150；p8 compare
  CLEAN，missing=[] extra=0 uncertain=[] keydiff=[]（note-set equality）。
  150 题逐题对题面/原文/图表复核无误，含图表算术（1.286−1.221=65、
  65/1.221=5,3%、1.286×14=18.004、1,29/0,045=28,67、40.000+2.000=
  42.000、MEI 0,17+0,83=1）。
- 机械门自跑全绿：occlusion_audit 自检 OK（6 类 planted 全触发）、
  0 flags、NEW vs core 0；boxtitle_check 48 titles/397 body lines、
  0 DEFECT；spill_sweep 38 boxes、0 SPILL（173 OBSERVE）；style_check
  rc=0（8 页、纸色 #fbfaf6、徽章 141 A2 40/B1 76/B2 25 错配 0、CJK
  可见 455、P8 最小 10.12 pt、余 11.62–12.75 pt，palette 外色为 moth
  自带+继承色）；pdf_edge_scan 8 页、0 TOUCH、0 NEAR。
- TO-FILL 11 处与核心等值同序未预写：SVG 逐处清单与核心逐字相同
  （P1 收视 1、P3 圣门实况 1+票房 1、P4 成绩/比分 5、P6 IPC 预估 2），
  .text.md 计数同为 11；刊期内结果无一预写。
- .text.md 内部语义全类 grep 0：saved,、exercises so far、TOTAL
  exercises、MODEL words、wrap 字面、serif/sans 独立词、色值、字体名
  （Newsreader/Noto/Unifraktur）、SOP/proofread/lint/scratch、flow 标签、
  cover/placeholder/占位均 0；连续重复非空行 0。首行 slug 标题与已发布
  donor es-en 同式，非内部语义残留。
- excerpt 与 donor 一致：已发布 es-en、es-de frontmatter excerpt 逐字
  相同「El jueves 31 de diciembre, España come doce uvas a medianoche.
  Una uva por cada campanada, un deseo por cada mes.」，exercises=150、
  vol=10、pages=8；本版 KIT 记录与之逐字一致，excerpt 为 P1 头条前两句
  整句。金句 8 句正文+P7 各出现 1 次（全文各 2 次）逐字一致。
- 日期星期 date -d（Europe/Madrid）核：2026-12-28 周一、12-30 周三、
  12-31 周四、2027-01-01 周五、01-02 周六、01-03 周日、01-05 周二、
  01-06 周三、01-07 周四、01-14 周四、2027-07-25 周日，全对，与正文
  星期标注一致。承诺兑现同核心（Inocentes/Nochevieja/San Silvestre/
  LaLiga 双德比/cabalgata 预告/读者来信示例披露顺延 VOL.11，P7 中西
  披露完整、VOL.11 不断行）。
- ABSTRACT 352 B 简中单行、无 ASCII 双引号，含刊名/VOL.10/主题/
  150 道 A2–B2，与 W52 同 slug 框架一致。
- 8 卡目检：无溢出/重叠/压页脚/触边，badge 与页脚配对「正文西班牙语
  讲解简体中文」8 版齐，P8 分组「— 第 1 版 —」至「— 第 8 版 —」；
  图注与图相符（P1 Paret 1773 PD、P3 圣门关闭 CC0、P5 线描标注非照片、
  P7 祈祷书/P8 天鹅钢笔 PD），P6 两图条形与数值相符；P1 CINCO CLAVES
  橄榄条与核心卡相同、无文字被盖。

## 问题清单

零问题。TO-FILL 11 处为设计内待填（与核心等值同序），填数后残留须为
0 并复校；本轮整轮零问题，verdict FINAL。
