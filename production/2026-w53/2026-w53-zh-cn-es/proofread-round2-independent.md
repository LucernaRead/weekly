FINAL — 2026-w53-zh-cn-es（簡體中文×西班牙語 VOL.10）独立校对整轮零问题。

范围：SOP 全文 + brief-proofreader + 版目录 WEEKLY-KIT/proofread-round1 +
core-zh-cn 对照；怀疑视角在渲染成品上核全书（8 卡拼图逐版目检 +
P1 报头顶行/日期串放大裁图 + P1 徽章行、P6 图表、P7 金句、P8 答案
下半裁图），可见文本全量精读（.text.md 西语行全扫 + 中文冻结差分），
机械门独立重跑。只校对，未改任何成品文件、未发布。

## 逐项核验（全过）

- P1 报头顶行与日期串 text-text 碰撞（pt-es 同类缺陷专项）：放大裁图
  目检无碰撞——左「VOL. 10　第10号」、中「每周读中文　LEE CHINO DE
  VERDAD, CADA SEMANA」、右「2026年12月28日—2027年1月3日」三段
  间距宽裕；SVG 坐标复核同（左止 ~x248、中 x719 起、日期 x1571 起，
  同 baseline y92）。徽章行 baseline y434/字号14、橄榄线 y420，字顶与
  线约 4px 间隙，与核心同几何，非压线。
- 中文正文冻结逐字：content*.py AST 纯中文串多重集与 core-zh-cn 全同
  （484/484，missing=0、extra=0）；matching/cloze 题干中文冻结含在内。
  freeze diff --strict-cjk 新增 CJK 11 字逐项裁定为家具：徽章「西班牙」
  3 字（P1）+ 每页页脚全角空格 1×8，无新目标语正文。
- 拼音 shàitú 声调全（content56.py / .text.md / PDF 三处），核心
  shàitu 缺调串零残留。
- SC 面：pdffonts print = NotoSerifCJKsc / NotoSansCJKsc + Newsreader +
  UnifrakturMaguntia，web = LucernaNotoSerifCJKSC /
  LucernaNotoSansCJKSC + LucernaNewsreader +
  LucernaUnifrakturMaguntia；无 TC/JP/KR 面，全部
  embedded/subset/unicode。
- 讲解层全西班牙语原生：西语行全扫（291 行）重音/性数/¿?¡! 齐，
  意大利语/英语残留扫查为 0（专名 Zhou Shen / Ruyue / Genshin
  Impact / Bilibili / Dune 3 / Huojiujiu 照核心口径）；日期短式
  dic/ene、千分位点（43.000）、小数逗号（1,25 millones）一致。
- 来源限定半句保留：Tongcheng mensual más de +225% / +337%
  (Tongcheng)、Meituan interanual en torno a +10% / +677% interanual
  (Meituan)、CCTV hasta el 17 dic、P6 图注「Tongcheng, respecto al
  mes anterior, hacia el 17 dic. El calor de las reservas no es flujo
  de pasajeros.」均在；预订热度≠客流句保留。P6 图表目检：337/325/316
  条长与「全部出发 超过225%」延伸段标注相符。
- .text.md 内部语义 grep = 0（standalone serif/sans、色值、字体名
  Newsreader/Noto/Unifraktur、CairoSVG/FLOW OVERFLOW/HEAD TOO WIDE
  构建日志碎片、流标签 P*-col*）；题干齐（150 题连续）、金句 8 条中文
  逐字 + 西语注 + pág. 1/2/3/4/5/6/6/1 来源齐、TOC 页码 2–8 齐全
  且与版面一致。
- ABSTRACT：西班牙语单行（1 行、532B、无 ASCII 双引号），含框架
  「150 ejercicios hechos a partir de los temas de esta semana」，
  刊名/VOL.10/日期/A2–B2/主题词齐，事实只取本期。
- P8 note-set：p8.py compare CLEAN，core 150 noted / edition 150
  noted，missing=[] extra=0 uncertain=[] keydiff=[]（150/150）；
  150 条简析逐条对键/原文/图表一致，算术 430+487=917、
  337−325=12、337−316=21、Q91 界 100、2+4+3=9 复核无误；P8 答案
  下半裁图无溢出/压页脚，页脚「Página 8 de 8」完整。
- 几何门独立重跑：occlusion_audit selftest 通过、0 flags；
  boxtitle_check 62 titles / 671 body lines，0 DEFECT / 0 OBSERVE /
  0 marginal。8 卡目检无溢出/重叠/压页脚，图注与图面相符、Foto: CC0
  署名齐。
- TO-FILL 7 项原样携带：.text.md 中 TO-FILL-1 两处、TO-FILL-2..7
  各一处（共 8 处标记），与核心同序等值，未预写结果。
- 日期星期 date -d（Asia/Shanghai）复核全对：12-17 周四、12-21 周一、
  12-26 周六、12-28 周一、12-31 周四、2027-01-01 周五、01-02 周六、
  01-03 周日、01-04 周一、01-05 周二、02-06 周六；P1 本周日历
  12-28 周一至 01-03 周日逐日一致，西语 jueves/viernes/sábado/lunes
  标注一致。
- pdftotext print = web 逐字节一致，各 52,187B（>0，文字层合格）；
  pdfinfo 8 页、1462.5×2025pt。

## 四 SHA 复算（与 KIT 一致）

- text 2026-w53-zh-cn-es.text.md：
  70d5b7ad7422f55d83ce105e2b5897a4906d3f359a18a963b66f80f931298f3f
  （52,836 B）
- print Lucerna-VOL10-zh-cn-es.pdf：
  65ca9fa7b72cfb965d923b3a4d53e0fd1596a6d3fce80e4cf40b5d85d0399777
  （897,875 B）
- web Lucerna-VOL10-zh-cn-es-web.pdf：
  0716f377fca2b9b8a449691c47e38a03a771cf1d36288742f606f09451c22a6f
  （735,469 B）
- ABSTRACT.txt：
  9d1d4a8e5391256f0a16b5f6501dd7f8d159d70da77ebd72816c5acadb7ff56a
  （532 B）

## 问题清单

无。整轮零问题，结论 FINAL。
