# Proofread round 2 (independent) — 2026-w53-ko-fr (VOL.10)

FINAL — 整轮零问题。独立校对（怀疑视角），2026-12-22。只校对，未改
任何构建文件、未发布。

## 范围与方法
读 SOP 全文、校对 brief、版目录 WEEKLY-KIT.md / proofread-round1.md、
core-ko；8 版 cards 逐版目检（含 P1 报头顶行/徽章/日期串放大裁图）；
机械门自重跑（occlusion、p8 compare、check_core、check_gloss、
Hangul 多重集逐页比对、text.md 内部语义 grep、pdftotext print/web
比对、pdffonts、四 SHA 复算、date -d 星期核验）。

## 逐项结论
- **P1 报头**：顶行 `VOL.10 제10호` / `매주 한국어로 Chaque semaine
  한국 사람이 읽는 한국어를 읽어요` / 日期串 `2026년 12월 28일(월) ~
  2027년 1월 3일(일)` 放大裁图核：三段互不碰撞、间距充足；刊别行
  `한국어판 VOL.10 제야의 종 첫 해 사흘 연휴` 无 text-text 碰撞；
  页脚徽章 `HEBDOMADAIRE CORÉEN VOL.10　TEXTE EN CORÉEN
  EXPLICATIONS EN FRANÇAIS` 配对可见、无重叠。8 版无溢出/重叠/
  压页脚/截断，图注与图相符（日出/DDP/演唱会/篮球馆/冰球 1893/
  滑雪场），出处齐。
- **韩语冻结**：逐页 Hangul 多重集 vs core——P1–P5 完全相等；
  P6 −9（图表副题 `（행정안전부 공식 예상）` 译为法语
  `Foules attendues (estimation du ministère de l'Intérieur)`，
  韩语主标题 `연말연시 예상 인파` 与来源行 `자료: 행정안전부
  2026년 12월 17일 발표…` 原样保留）；P7 +5（法语诊所/结构注中
  引用的韩语助词 날/에/기/번/전）；P8 −2（答案注 111 的中文注中
  韩字 안내 随讲解层译出）。三处均为讲解层、与参照版 ko-en 同
  模式（同为 P6 −9 / P7 +5 / P8 −2），正文/题干/金句逐字未动，
  裁定非缺陷。matching/cloze 题干韩语冻结（P2 25–28、P3 43–46、
  P4 61–64、P8 141–144 及全部 cloze）。
- **讲解层法语**：全法语原生，无中文/英文讲解残留（Han 0）；
  gloss 词均在正文出现（check_core/check_gloss fails 0）；
  P7 金句 8/8 逐字 + 法语译 + 页码来源（1–7면）齐；TOC 页码
  2–8면 与级别齐。
- **来源限定半句保留**：疑似患者 `48,6 cas suspects / 1 000
  consultations externes`（注 90/91/95，127 作 `pour 1 000
  patients en consultation externe`）；票价 `selon l'annonce`
  （注 72 的 59,000、注 78 的 132,000）；Alpha Sheep `est la
  prospective des auteurs`（注 69）；预计人潮部会归属在 P6 图表题
  法语 + 韩语来源行双保留。
- **text.md**：40,857B / 1,141 行；内部语义 grep = 0（standalone
  serif/sans、色值、Newsreader/Noto/Unifraktur 字体名、FLOW
  OVERFLOW 等构建日志碎片、P*-col* 流标签、slug、core-ko、SOP、
  proofread、occlusion、VOL.9、译注 均为 0）；题干/金句来源/
  TOC 页码齐；TO-FILL 恰 14 处原样携带；U+FFFD 0。
- **ABSTRACT**：法语单行 623B，无 ASCII 双引号，框架
  「150 exercices à partir des thèmes de cette semaine」，
  事实（33 次、7 h 31、37 组、10 700、10%）与正文一致。
- **P8**：note-set 150/150，p8 compare CLEAN，keydiff 仅
  [137, 138, 139]（KO→FR 法语键）；Q140 FR→KO 题干
  `Du vendredi au dimanche, trois jours de congé.` 键韩语，
  与 KIT 标注一致。答案逐题对题面/原文核：数字日期无误
  （含 86 差 95,000、87 合 430,000、94 差 380）。
- **机械门**：occlusion_audit 0 flags（selftest 触发、NEW vs
  core 0）；pdftotext print = web 逐字节一致 52,973B > 0；
  pdffonts 仅 Newsreader / Noto Serif·Sans CJK KR /
  UnifrakturMaguntia，无 SC 面、无豆腐块。
- **日期星期**：date -d（Asia/Seoul）核 2026-12-24 Thu …
  12-31 Thu、2027-01-01 Fri、01-02 Sat、01-03 Sun、01-09 Sat、
  01-10 Sun、01-15 Fri、02-04 Thu、02-07 Sun，与正文/ABSTRACT
  全部一致。

## 四 SHA 复算（与 KIT / 派单一致）
- text `227c30c4…` 40,857B ✓
- print `359f1b69…` 658,847B ✓
- web `ac020c32…` 1,233,917B ✓
- ABSTRACT `7441026b…` 623B ✓

## 结论
FINAL。零问题，无待裁决项（Q140 方向与 flu.jpg 未印为 KIT 已
标注的协调员事项，非本版缺陷）。
