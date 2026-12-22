# Proofread round 2 (independent) — W53 nl-es, De Lucerna VOL.10

FINAL — 整轮全量校对零问题。

校对员独立、怀疑视角；只校对，未改任何构建文件、未发布。
先读 SOP 全文、brief-proofreader.md、版目录 WEEKLY-KIT.md 与
proofread-round1.md、core-nl。核对对象为渲染成品（8 张 cards
逐版看图 + P1 报头顶行/日期串放大裁图）与 .text.md 全文精读。

## 逐项结果（无问题）

- **P1 报头顶行与日期串**：放大裁图核过——
  `ELKE WEEK IN HET NEDERLANDS　CADA SEMANA　WEEK VAN 28 DECEMBER
  2026 TOT EN MET 3 JANUARI 2027` 三段间距清晰、无 text-text
  碰撞/重叠；刊别 `SEMANARIO NEERLANDÉS VOL.10 OUD EN NIEUW`、
  徽章行 `TEXTO EN NEERLANDÉS / EXPLICACIONES EN ESPAÑOL —
  EDICIÓN PARA HISPANOHABLANTES` 完整无截断。日期串与刊期
  28 Dec 2026–3 Jan 2027 一致。
- **8 版逐版看图**：P1–P8 无溢出、重叠、压页脚、出页边；栏目条
  双语副题、页脚 `Página {n} de 8` 齐全；8 图与图注相符
  （bevroren gracht / bakker met oliebollen / cabaret /
  veldrijden 1987 / sneeuw in Londen / Binnenhof 1934 / poes bij
  oliebollen / vulpen），出处/CC0·publiek domein 标注保留，
  archiefbeeld 字样保留。
- **荷兰语正文冻结逐字**：与 core-nl .text.md 全量 diff，被删行
  仅为核心讲解层（中文注）与答案简析的重排，无荷兰语正文/
  标题/图注行被改；freeze diff 新增 CJK 17 全为 U+3000 分隔符，
  无新增汉字，新增 Latin 443 串为西语讲解层。matching
  （25–28、141–144）与 cloze 题干荷兰语逐字保留；制裁例外仅
  137/138 西语键、139/140 西语题干荷兰语键、150 西语说明。
- **讲解层全西班牙语原生**：逐项对照正文精读（Nota 词表词均真实
  出现在正文、家具/指令/栏目副题/金句译文/答案简析全西语），
  无他语讲解残留；重音与标点（¿…?、¡…!、á/é/í/ó/ú/ñ）正确。
  已核非问题项：金句来源 `(Pagina n)` 为荷兰语家具词（核心
  保留）；答案 138 注「Frase de la página 2」成立（该句亦见
  P2「Drie dingen」）；byline `Leesniveau` 为核心家具。
- **来源限定半句保留**：P6 正文 `volgens mediaberichten` 与
  答案 91 注 `(según la prensa)` 均在；oliebollen 价格仍限定
  「één bakkerij, geen landelijke prijs」；carbid 例子带市镇名
  （Zutphen / Hof van Twente / Terschelling）。
- **.text.md 内部语义 grep = 0**：standalone serif/sans、色值
  `#[0-9a-f]{6}`、字体名（Newsreader/Unifraktur/Noto）、构建
  日志碎片（FLOW OVERFLOW/HEAD TOO WIDE/BOX TITLE）、wrap
  字面量、流标签 `P*-col*` 全零命中。题干齐（1–150）、金句
  来源 8 条 Pagina 1/1/2/3/4/5/6/5、TOC Pag. 2–8 齐全。
- **ABSTRACT**：西语单行、无 ASCII 双引号，含框架句
  「150 ejercicios hechos a partir de los temas de esta
  semana」、刊名/VOL.10/日期/A2–B2 与本期真实主题。
- **答案逐题复核 1–150**：对题面/原文/图表全验（含 30+15=45、
  98−10=88、9 首歌、14% 为猜测非证据、范文实数 90 词）；
  编号连续无缺重，级别徽章与分布一致。p8 compare 独立重跑：
  CLEAN，note-set 150/150 两边相等，missing=[]，extra=0，
  keydiff 仅 [137, 138]。
- **几何门独立重跑**：occlusion_audit selftest OK，0 flags，
  NEW vs core 0；boxtitle 25 titles / 230 body lines，
  0 DEFECT / 0 OBSERVE；spill_sweep 26 boxes，0 SPILL
  （65 OBSERVE 为框外正常文本，经看图裁定非缺陷）。
- **TO-FILL 8 原样携带**：T1×2、T2×2、T3、T4、T5、T6，
  .text.md 与 print PDF 提取文本各 8 处，内容/到期/来源与
  KIT 清单一致，无预写结果。
- **日期星期全对**：TZ=Europe/Amsterdam `date -d` 核全部
  星期-日期对（24 Thu、25 Fri、27 Sun、28 Mon、29 Tue、
  30 Wed、31 Thu Dec；1 Fri、2 Sat、3 Sun、4 Mon、8 Fri、
  10 Sun Jan），正文/agenda/练习/答案无一处错位。
- **PDF**：print/web 均 8 页、1462.5×2025 pt；pdftotext
  print == web 逐字节一致（53,773 B），文字层存在。

## 四 SHA 复算（与 KIT 一致）

- text `2026-w53-nl-es.text.md` 53,129 B
  fec1cf50ede15822bf8514ccaf0040e5d178d5253f0c6a928d9f3f5e62f648f0
- print `De-Lucerna-VOL10.pdf` 878,589 B
  7d52b231b4c9e6c82c78be39efc49af639e55654a79d2280d1c3cd506dd24ad0
- web `De-Lucerna-VOL10-web.pdf` 467,339 B
  b098b332ab81502db2e23157fb676a23485ad8e03186af96ccd868c039232133
- ABSTRACT `ABSTRACT.txt` 675 B
  6666264c8bda79bc5808f3ad36dd7aab90cb4c5ff6048d9ccaddc6a8d21d48b0

结论：FINAL，零问题，无待裁决项。
