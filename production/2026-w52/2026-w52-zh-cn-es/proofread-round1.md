# proofread-round1 — 2026-w52-zh-cn-es（builder/takeover 自校，非 FINAL）

范围：西语讲解层全量（map.json 301 条替换逐条对照核心英文讲解层 +
SVG/text.md 全文扫描）。核心简体中文冻结，未改。

## Takeover 核验（前任进度可信度）

- 核心四 SHA 复算与核心 KIT 一致（text 61f6a388…/44,888 B、print
  b2a6fdb3…/889,824 B、web df7ebce1…/739,621 B、ABSTRACT
  a911424a…/307 B）。
- 前任源文件与翻译表可信；但其 p3–p6 SVG 来自单独重跑
  content34/content56（run2 日志 TOTAL 72，题号自 1 起编），与全量
  run.py 产物不一致——该批 SVG 与旧 text.md 作废，已全量重跑覆盖
  （TOTAL 150，零 OVERFLOW/TOO WIDE），text.md 重新导出。
- 前任各门结论（freeze baseline 8/8、diff、p8 CLEAN、occlusion 0、
  boxtitle 修复后 0、spill 0）在全量重建后逐项复跑，结论一致。

## 自校发现与修复（FIX-LOG F2）

1. 「Más de 500 millones de yuanes a 10 dic.」缺冠词 → 「al 10 dic.」
   （content34 Q37 简析、content8 P8 简析各 1 处）。
2. 读者园地编辑注「sin cartas reales hasta el 14 dic.」未明示含当日
   （中文「截至12月14日」）→ 「hasta el 14 dic., inclusive.」
   （content7）。

## 逐项核对（零其他问题）

- 限定保留：328 元「desde el 24 dic.（298 hasta el 23 dic.）」全版
  一致；P6 图注补「desde el 24 dic.」限定；票房「Más de…al 10 dic.」
  「Casi 70」「Más de 6,3 millones」；冰雪经济「según el informe /
  no estadística oficial」；练习数据「Solo datos de práctica / no
  precios reales」；滑雪「abrió primero en esta lista」；圣诞
  「no es día festivo oficial en el continente」；跨年晚会「Espera
  el anuncio oficial」；夯爆了「Úsala entre amigos, no en escritura
  formal」；金句西语注与中文金句逐条对位、无丢限定。
- 添事实：无（「publicado por Yaowen Jiaozi」对应中文发布口径；
  jiaozi/tangyuan 保留拼音名，不引入新事实）。
- 人称：全版 tú（Lee/elige/Completa/Escribe/¿Y tú?），usted/
  vosotros 扫描 0 命中。
- 西语数字格式：小数逗号（1,25 / 6,3 / 2,8 / 62,5）、千分点
  （3.284 / 1.200 / 10.053 / 1.074）、序数（28.º / 14.º / 11.º）、
  日期（22 dic.、21–27 dic.、1-3 ene.）、时刻 04:50 / 10:00。
- 盒标题对位：boxtitle 56 titles 0 DEFECT/0 OBSERVE/0 marginal
  （含前任 F1 两处缩短：Palabras del juego / Palabras clave，
  限定未丢——中文盒题「看比赛的中文」「这一周的高频词」仍在）。
- text.md 首行「## 头版　Portada」+ VOL. 9 + 主题行，与核心/de
  同版惯例一致；8 节标题西语副题齐全。
- TO-FILL-1 至 TO-FILL-9 各恰出现 1 次（text.md 计数），到期日
  照核心。
- 键复核（registry）：Q2=16、Q4=328、Q7=C、Q9=B、Q113=A、
  Q116=A、Q121=A、Q122=B，与核心一致；p8 compare CLEAN
  150/150、keydiff=[]。
- 英语残留扫描（checks.py ENGSCAN 23 词）：0 命中；体育栏头
  「体育　Deporte」、7 图注「Foto: … Dominio público」已译。
- CJK：freeze diff 新增 CJK 仅徽章「西班牙」各 1 + 每页全角空格
  1；无新目标语正文。svglib.py 与核心逐字节相同（D1/D2 修复在）。
- ABSTRACT：西语单行 369 B，无 ASCII 双引号，含刊名/VOL.9/日期/
  A2–B2/150 题/真实主题。
- 日期星期 date -d（Asia/Shanghai）：12-16 周三、12-18 周五、
  12-21 周一至 12-27 周日、12-22 周二、12-24 周四、12-25 周五、
  12-31 周四、2027-01-01 周五至 01-03 周日，与版面一致。
- 红线：无中国国内政治、无国际政治；简繁独立（未参考繁体版）。

## 保留项

- 页脚全西语（「Lucerna　SEMANARIO CHINO SIMPLIFICADO VOL.9
  TEXTO EN CHINO SIMPLIFICADO　EXPLICACIONES EN ESPAÑOL」+「Página
  N de 8」），刊头徽章保留中文配对串「简体中文正文　西班牙语
  讲解」；与前任 checks 设计一致，待独立校对裁定。

未自认证 FINAL，待独立校对整轮零问题。

## Takeover 3 渲染验收（2026-12-15）

- 渲染锁 16:05:48 UTC 抢到（available 743MB ≥500MB），只释放自有锁。
- cards 8 张逐张目检：无溢出/重叠/压页脚，CJK↔Latin 接缝无粘连/
  豆腐块，7 图图注与图面相符。
- print 893,088 B / web 742,894 B（q80 + font_dedup）；pdftotext
  print=web 46,016 B 逐字节一致；pdfinfo 双 8 页；pdffonts 仅 SC 面；
  web-vs-print 渲染差均值 0.000426 ≤0.0005，q80 保留未用 q85。
- 四 SHA 与全部实测数见 WEEKLY-KIT.md。未 insert/commit/push，
  未自认证 FINAL，待独立校对。
