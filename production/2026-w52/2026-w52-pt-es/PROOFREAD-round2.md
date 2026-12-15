# PROOFREAD round 2 (independent) — 2026-w52-pt-es

FINAL — 整轮全量校对零问题。

独立校对（新派、怀疑视角，只读；仅本报告可写），2026-12-14。
先读 SOP 全文 `/home/hatch/workspace/weekly-direct/SOP.md` 与 brief
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/brief-proofreader.md`，
及本版 WEEKLY-KIT.md / proofread-round1.md / SYNC-LOG.md。

## 四 SHA 复算（与派单、KIT 逐一一致）

核心 `/home/hatch/workspace/weekly-git/production/2026-w52/core-pt/`：

- text `2026-w52-pt-pt.text.md` 51,695 B · `9becced3ab6fad5d721184995cbdb2eb24cf06545864113dd6c4624e951138d0`
- print `A-Lucerna-VOL9.pdf` 960,965 B · `ee624410e9011675b0d3207d9fcb9e3c23f7cc6589af3fb8f125ff01394d6f06`
- web `2026-w52-pt-pt.web.pdf` 400,870 B · `19e2a5495686fea6424cc32dfd27bb1aec6be214659307aff836eae4d2f4c1a0`
- ABSTRACT `ABSTRACT.txt` 407 B · `76ad746eb882d9a8f3d1ba0b51ab599c25804ebe9404e5a8315cf6b9a148725d`

本版 `/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-pt-es/`：

- text `2026-w52-pt-es.text.md` 51,839 B · `1e3746abf57b96f62210ebc7bba8591453759f593be4e9f6b1e0b22911ab44f1`
- print `A-Lucerna-VOL9.pdf` 962,095 B · `e8e116d90d1683c1e5e9e5b6fab6ca22ae59f3569437f9bccb0a3f05aeb2c51a`
- web `2026-w52-pt-es.web.pdf` 401,993 B · `30d4cb826e2730fe90440bb34aff6aca78234297e06f539f9a8e4050950fbd3c`
- ABSTRACT `ABSTRACT.txt` 478 B · `4e9bcdb19524e7d72fb86f1c063a748b441b11f8e4a5267686265b4c51599755`

## 全量范围与结果

- P1–P8 全文逐行：核心↔本版 text.md 全量 diff 逐条审读 + 8 张 cards 逐版目检。
  葡语冻结：diff/freeze 移除串全部为葡语讲解层原件（家具、gloss、题型标签、
  桥、图注、¿Y tú? 题体、P7 教学桥、读者信披露、150 条答案注释）；
  文章、标题、题干、选项、配对定义、事实框、易错诊所、例句信、金句、
  下期预告、范文均未动。无溢出、重叠、压页脚、图注错位。
- 同串映射重点：Q134 答案键 `O Natal é na sexta, 25.` 保葡语原样
  （注释西语 `sujeto + verbo + tiempo`）；Q146 注释译西语
  `La Navidad es el viernes 25.`，两处未串。P5 事实框
  `Em Portugal, as aulas voltam na segunda, 4 de janeiro.` 保葡语原样；
  Q68 注释译西语 `En Portugal, las clases vuelven el lunes 4 de enero.`，
  两处未串。
- 150 题、答案键：编号连续 1–150（P1 1–10 … P8 113–150），逐题对题面/
  原文/图表复核，含合计与百分比（79+19=98、差 60 点、44,6%、0,4%、
  35%、88 天、15 km/55 mil、1 em 50.063.860）；键与核心一致
  （p8 compare keydiff=[]）。Q150 范文 86 词、80–100 要求内。
- TO-FILL 恰 2 处、与核心逐字一致（P4：Copa Intercontinental 16 de
  dezembro 结果；Liga Portugal 21/22/27 de dezembro 结果），无题依赖其结果。
- 西语讲解层忠实度/与纠错一致性：gloss 25 项词头均见于正文；葡语例子
  保留原形（如 `começar en presente (él): começa`、`«em» con la fecha:
  em 25 de dezembro`、`«na sexta, 25»`）；Papai Noel（Brasil）× Pai Natal
  （Portugal）、ceia × Consoada、Mega 抽奖周五 1 Jan 11h 非 31 Dec 午夜、
  投注截止 31 Dec 22h 等纠错在西语注释中无矛盾；首次/顺序无误
  （Vingadores 周三 16 在 Duna 周四 17 前、夏天周一 21 在圣诞周五 25 前、
  Rossio 市场周一 21 结束、葡萄牙周一 4 Jan 复课 vs 巴西 2 月）。
  截止语义：`hasta el 2 de marzo`（转会窗含 2 Mar）、
  `hasta febrero: 100 %` 与核心 `até` 口径一致。情态/口径强弱无放大
  （`proyecta`、`estimado`、`probabilidad` 均保留估计口径）。
  葡西假朋友：`bilhão/bilhões` 一律 `1.000 millones / mil millones`
  （Q23 `R$ 103,7 mil millones`、Q117/ABSTRACT `más de R$ 1.000 millones`），
  全文无 `billón`；`ceia`=cena de Nochebuena、`véspera`=víspera/ día
  anterior、`jornada`=cada ronda del campeonato portugués、`kit`=dorsal
  y camiseta、`janela`=período de los fichajes，均无误译。
- 日期星期 `date -d`（America/Sao_Paulo）复核：2026-12-16 Wed、
  12-17 Thu、12-18 Fri、12-21 Mon、12-24 Thu、12-25 Fri、12-26 Sat、
  12-27 Sun、12-29 Tue、12-31 Thu、2027-01-01 Fri、2027-01-04 Mon，
  与正文及西语注释全合。
- ABSTRACT：西语、单行、无 ASCII 双引号；刊名、目标语、讲解语、
  lunes 21 / viernes 25 顺序、panetone、Gramado、Lisboa、Copacabana、
  El Niño、Mega da Virada más de R$ 1.000 millones、150 ejercicios
  A2–B2、respuestas página 8 齐全，无核心外事实。

## 机械门（独立重跑，工具在 /home/hatch/workspace/weekly-git/tools/）

- `freeze.py diff`：p1 +28/−26、p2 +31/−31、p3 +34/−34、p4 +29/−29、
  p5 +33/−33、p6 +24/−24、p7 +35/−35、p8 +168/−181（计重数）；
  added CJK = 1 × U+3000（P1 报头家具全角空格，同 pt-fr/pt-en 良性件）；
  移除串逐条目检全为讲解层原件，无文章/题干/键文本被移除。
- `p8.py extract`：noted set 150/150。`p8.py compare`：CLEAN，
  missing=[]、extra=0、uncertain=[]、keydiff=[]（note-set 相等）。
- `occlusion_audit.py`（--core 对照）：selftest OK，0 flags，
  core 0、NEW vs core 0。
- `boxtitle_check.py`：20 titles、222 body lines，0 DEFECT / 0 OBSERVE /
  0 marginal。
- PDF：print 与 web 均 8 页、1462.5×2025 pt；`pdftotext` 两版各
  52,903 B 逐字节一致，`-layout` 亦逐字节一致，文字层在。

## Verdict

FINAL — 全量零问题。问题数 0，无修正建议。
