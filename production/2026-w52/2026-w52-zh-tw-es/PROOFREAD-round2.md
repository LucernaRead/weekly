# W52 zh-tw-es 独立校对 round2（全量，只读）

verdict: NOT FINAL

日期：2026-12-14。范围：SOP 全文
（/home/hatch/workspace/weekly-direct/SOP.md）、校对 brief、WEEKLY-KIT.md、
SYNC-LOG.md、proofread-round1.md；P1–P8 全文逐行（SVG 可见文本逐页 +
2026-w52-zh-tw-es.text.md + 8 卡逐张目检）；150 题题面与 P8 答案键逐题
对照（含计算重算）；西语讲解层逐条对繁中正文与核心英文讲解；机械门自跑；
四 SHA 复算。不改任何生产文件，只写本报告。共 6 项问题，均为西语讲解层
问题；繁中冻结层、答案键、机械门无问题。

## 问题清单（逐条）

1. **P4 马拉松 gloss 误译「完賽人數」**（text.md:2464；content34.py:146）
   印作：`Campeones y finalistas: [TO-FILL 2026-12-20].`
   正文：`男女冠軍和完賽人數，賽後補上 [TO-FILL 2026-12-20]。`
   `finalistas` 是「进入决赛者」，不是马拉松「完赛者」，且丢了「男女」
   与「人數」。同页 HBL gloss 同词再现（text.md:2556）：`Ocho
   finalistas:` 对正文`男子組八強名單`——八强是晋级八队，`finalistas`
   至多含混（易读成决赛入围者）。
   建议：马拉松改 `Campeones y campeona y número de corredores que
   terminan: [TO-FILL 2026-12-20].`（或 `Ganadores y finalizadores
   (número):`，须保留「人數」义）；HBL 改 `Los ocho clasificados:`。

2. **P3 两处 + P8 答案注 34「museo palacio」不合西语语法**
   （text.md:1683、1759、6348；content34.py:29、33、51）
   印作：`cierran las del museo palacio el 27 dic.`／`las del museo
   palacio cierran el 27 dic.`／`34. C — El museo palacio cierra el
   27 dic.`
   正文指故宮（國立故宮博物院）。西语名词叠加 `museo palacio` 不成立，
   须介词结构。
   建议：三处统一 `museo del Palacio`（如 `cierran las del Museo del
   Palacio el 27 dic.`、`El Museo del Palacio cierra el 27 dic.`）；
   注意改后行宽，P3 两处 gloss 须重排验宽。

3. **P7 B1 栏头 `Reservas` 丢「考試」**（text.md:4925）
   栏头繁中`訂票考試的話`，本栏四词为疏運、拼假、交換禮物、期末考，
   西语注亦作 `Cuatro palabras de fin de año: shuyun, pinjia,
   intercambio de regalos, exámenes finales.`，但栏头只剩 `Reservas`
   （订票），与本栏内容及核心栏头 `Travel words` 均不对齐，读者会以为
   本栏只讲订票。KIT 记为 HEAD TOO WIDE 后缩短，但缩短丢了半个主题。
   建议：改能同时覆盖两主题的短头并实测行宽，如 `Reservas y
   exámenes`；若超宽，`Viaje y examen` 或 `Palabras de viaje` 仍须
   在栏头或紧邻注中保留考试义，不得只剩 `Reservas`。

4. **P6 gloss 搭配错误 `libran dos oleadas`**（text.md:4302；
   content56.py:139）
   印作：`Quienes hacen puente libran dos oleadas de reservas: ida en
   Navidad, vuelta en Año Nuevo.`
   正文：`拼假十天的人，訂票戰要打兩波`。西语 `librar` 搭配
   `batalla`，不能直接接 `oleadas`。
   建议：`Quienes hacen puente afrontan dos oleadas de reservas: …`
   或 `…libran dos batallas de reservas: …`。

5. **P8 答案注 83 名词叠加不合语法**（text.md:6496；content56.py:162）
   印作：`83. A — La barra TRA Año Nuevo es la más larga.`
   题面为长条图台鐵元旦 139 列次最长。`barra TRA Año Nuevo` 缺介词。
   建议：`La barra de TRA en Año Nuevo es la más larga.`（验 P8 行宽；
   超宽可 `La barra TRA de Año Nuevo es la más larga.`）。

6. **P2 gloss 丢「常見」且成残句**（text.md:649–650）
   印作：`En el intercambio de regalos, presupuestos de 200, 300, 500
   o 1.000 NT$.`
   正文：`預算常見200、300、500、1,000元`；第 15 题亦问`常見預算
   最高多少`。西语注把常见预算写成既定预算，且无谓语。
   建议：`En el intercambio de regalos, presupuestos habituales de
   200, 300, 500 o 1.000 NT$.`

以上 6 项之外，西语讲解层逐条核过无其他误译：寄件截止
`antes de las 17:00 del 23 dic. con T-Cat, o del 22 dic. con
7-ELEVEN` 与正文两家同为下午 5 點前一致（省略成立）；顺序义
（P3 `ve primero las que cierran`、P8-142 `Tangyuan, luces y luego
concierto`、P7 先疏運再拼假正文未动）正确；易错诊所三注与纠错一致
（冬至 12/22 台湾时间、台湾行憲紀念日 vs 香港聖誕節、耶誕城 12/27
收官）；答案键与事实框无同串误译（p8 keydiff=[]，见下）；西语数字
格式（4,8 millones、1.000、1.280 HK$、356.738 km）与正文数值一致；
残留英文讲解扫描零命中（专名与 TO-FILL 除外）。

## 四 SHA 复核（亲算，与派单/KIT 全符）

核心 core-zh-tw：
- text be28c8dc4596a3412e03df35425f41dc463ae6da2ed066b642bb7ad84aa04bfd，49,446 B ✓
- print 392ed9bb524eb504343fc4d2444dde40cdd8f16d8b808803e1b5ac85123a972e，1,137,577 B ✓
- web cbd344583b63339ca6161135b6f9509e621d974ad22d7da819d8043da1959114，905,689 B ✓
- ABSTRACT b866c129fa7e759ab4df7d6e1f92310315d0a19b48df18d5ce6d3960632f9c04，465 B ✓

本版 2026-w52-zh-tw-es：
- text 44e8aff6d236ad6c6eeea84c704bb4f4d15f4efef1945640ceb6cc5644303000，51,090 B ✓
- print f5faa2c98f012380d49cb695f0ac4c69f6fc312ae5a4705dce3e99a604130e6f，1,141,999 B ✓
- web 4e073e2fa07550ac634609b7a3c30b7d5c62d482a87d7bf0210513d076a07231，910,111 B ✓
- ABSTRACT f13b649ece5de0a98880f77b64b0bb432a9d13035854eafe82111c751ee734bd，599 B ✓

ABSTRACT 西语单行、无 ASCII 双引号，含刊名/目标语/A2-B2/150 题与本期
真实主题 ✓。

## 机械门（自跑，tools/venv）

- occlusion_audit.py svg：0 flags（阳性对照六类全 fired）✓
- boxtitle_check.py：46 titles，0 DEFECT / 0 OBSERVE / 0 marginal ✓
- spill_sweep.py：0 SPILL（158 OBSERVE）✓
- checks.py PASS：8 金句各恰 2 次、SIMP_ONLY_HITS []、P4 时间轴点
  [188.0, 864.29, 1371.5]、P6 长条 [578.1, 782.6, 521.7, 980.0] ✓
- p8.py compare：core 150 noted、edition 150 noted、missing=[]、
  extra_count=0、keydiff=[]，status CLEAN ✓（P8 note-set 相等）
- freeze.py diff --strict-cjk：新增 CJK 仅`西班牙語`家具（P1×2
  badge+footer、P2–P8×1 footer，共 36 字），被替换的仅核心家具
  `英文`；逐页 CJK 多重集亲算无其他增删，冻结繁中逐字节未动 ✓
  （strict 模式因家具`西班牙語`报 FAIL，属已裁定家具，非正文新增）
- TO-FILL：SVG 共 19 处原样（P2×2 2026-12-21、P3×1 2026-12-27、
  P4×13、P5×3 2026-12-26），与核心逐页计数一致 ✓
- PDF：print/web 均 8 页、1462.5×2025 pts；pdftotext -layout 两版
  逐字节一致，各 109,378 B，文字层非空 ✓
- pdffonts：print 仅 NotoSerifCJKtc / NotoSansCJKtc + Newsreader /
  DejaVuSans-Bold / CairoFont；web 仅 LucernaNotoSerifCJKTC /
  LucernaNotoSansCJKTC + LucernaNewsreader / DejaVu /
  UnifrakturMaguntia。无 SC/JP 面，TC 字形正确；SVG font-family
  亦只有 Noto Serif/Sans CJK TC ✓
- CJK↔Latin 交界扫描（亲算）：相邻 run 交界 1,136 处，按 CairoSVG
  不 kern 的 unkerned 宽度算间隙，负间隙 0 处；最小间隙 +0.46px
  （P1/P5 `Mr.Children|同/在`，PIL kern 口径 +2.90px），目检无粘连
  无重叠 ✓

## 全量内容核查（问题清单之外）

- 150 题编号 1–150 连续无缺重，页分布 10/18/18/18/18/18/12/38；
  P8 键逐题对题面/正文/图表无错键；计算重算全合：500×2=1,000、
  10−3=7、45 天（11/13–12/27 含首尾）、1,280−180=1,100、
  1,800×2=3,600、12/21–24 共 4 天、12/20→12/27 隔 7 天、
  12/22→12/25 隔 3 天、111−82=29、82+74=156、111+139=250、
  9,000+19,000=28,000；配对 25–28/43–46/61–64/79–82 与正文合；
  写作范文亲数 132 字（120–180 内），注 `132 caracteres` 属实。
- 日期星期（Asia/Taipei date -d 全核）：12/20 日、22 二、24 四、
  25 五、26 六、27 日、31 四、1/1 五、1/3 日，与正文及西语注一致。
- 8 卡逐张目检：无溢出、重叠、压页脚；五图图注与图相符（P2 雨滴
  伞面、P3 维港约 1920 年旧照、P4 骑马篮球旧照、P5/P8 笔记本、
  P7 旧书堆），西语 credit 与授权一致；P6 长条 82/111/74/139 与
  标注一致，P4 时间轴三点位置正确。

## 结论

NOT FINAL：6 项西语讲解层问题（P4 finalistas 误译、P3/P8 museo
palacio 语法、P7 Reservas 栏头丢考试、P6 libran dos oleadas 搭配、
P8-83 barra TRA Año Nuevo 语法、P2 presupuestos 丢「常見」）。
修复后须整期重渲染并从头再做一轮全量校对；其余（冻结繁中、150 题
答案键、TO-FILL 19、机械门、四 SHA、ABSTRACT）本轮全部通过。
