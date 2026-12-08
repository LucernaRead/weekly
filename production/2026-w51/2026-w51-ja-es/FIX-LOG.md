# FIX-LOG — 2026-w51-ja-es

All fixes applied in the fan-out scratch
(`hidden_files/w51/scratch-fanout-ja-es-dec07/`) via `new_translations.py`,
rebuilt with `build_translations.py` + `apply_fanout_ja_es.py`,
rebuilt in a scratch copy, SVGs re-copied into the edition dir.

## 1. P8 answer-overflow, round 1 (6 notes shortened)

Build 1: TOTAL 150 but P8-keys FLOW OVERFLOW ×10, flow ended col 3 y=2569
(bottom 2540). Cause: P8 answer entries render in Newsreader (serif);
wrap must be measured with `wrap(s, "serif", False, 13.3, 422.5)`.

- Q6/Q9 `双子座流星雨极大在12月14日夜` → `Las Gemínidas llegan a su máximo la noche del 14`
- Q18 `年末巨奖卖到12月25日` → `Los boletos del gordo se venden hasta el 25 de diciembre`
- Q20 `贺年卡须在12月27日前寄出才能元旦送达` → `Echa la carta antes del 27 de diciembre para Año Nuevo` (NEW override of W50 reuse)
- Q68 `肌肉魔法使真人电影2027年3月19日上映` → `La película de Mashle se estrena el 19 de marzo de 2027`
- Q74 `罗森福袋预告获得100万次展示` → `El avance de Lawson llegó a 1 millón de visualizaciones`
- Q128 `肌肉魔法使真人电影主演是前田真剑佑` → `Mashle está protagonizada por Mackenyu Maeda`

## 2. P8 answer-overflow, round 2 (22 shortenings, all serif-verified 1-line)

Build 2: still overflow ×6, flow ended 2569. Round-1 fixes for Q21/Q23/Q35/Q38/
Q59/Q60 had been tested but never applied; applied here together with the rest.

Notes:
- Q21 `年末调整每人减税3万至6万日元` → `Ajuste de fin de año: 30.000–60.000 yenes`
- Q23 `100万日元中奖本数是去年的1.5倍` → `Los premios de 1 millón son 1,5 veces los del año pasado`
- Q35 `京都红叶在12月14日前后进入见赏期` → `Las hojas de Kioto llegan a su mejor momento el 14` (NEW override of reuse)
- Q38 `吉伊卡哇电影观影1326万人次` → `13,26 millones vieron la película de Chiikawa`
- Q59 `混合团体是2028年洛杉矶奥运会新项目` → `Equipo mixto: novedad en Los Ángeles 2028`
- Q60 `J1第20轮焦点战是神户对横滨水手` → `El destacado de la jornada 20: Kobe contra Yokohama FM`
- Q82 `罗森福袋12月1日发售` → `La bolsa de Lawson salió a la venta el 1 de diciembre`
- Q91 `吉伊卡哇电影累计票房193.6亿日元` → `El total de Chiikawa es de 19.360 millones de yenes`
- Q95 `植田总裁名古屋演讲在11月30日` → `El discurso de Ueda en Nagoya fue el 30 de noviembre`
- Q98 `日本银行加息尚未决定，只是方针已传达` → `La subida no está decidida; solo se ha comunicado el plan`
- Q110 `中央银行决定的利率叫政策利率` → `El tipo del banco central es el tipo oficial` (NEW override of reuse)
- Q111 `物价上行风险＝物价涨过头的担忧` → `物価の上振れリスク = precios que suben demasiado`
- Q114 `J1第16轮延期比赛在12月16日（周三）` → `Partidos aplazados de la jornada 16: 16 de diciembre` (weekday dropped)
- Q115 `日本银行会议在12月17日（周四）开始` → `La reunión del Banco de Japón empieza el 17 de diciembre`
- Q116 `日本银行决定结果在12月18日（周五）揭晓` → `La decisión del Banco de Japón sale el 18 de diciembre`
- Q119 `天皇杯四分之一决赛在12月23日（周三）` → `Cuartos de final de la Copa del Emperador: 23 de diciembre`
- Q120 `全日本花滑锦标赛在12月24日（周四）开幕` → `El Campeonato de Japón de patinaje: 24 de diciembre`
- Q137 note `对照第1版` → `Ver pág. 1`
- Q139 note `对照第4版` → `Ver pág. 4`
- Q140 note `对照第7版` → `Ver pág. 7`

Keys (key-cat only; var-cat values unchanged):
- Q139 key `高中接力赛在12月20日于京都举行。` → `La ekiden escolar es en Kioto el 20 de diciembre.`
- Q140 key `日本银行在12月17日和18日召开会议。` → `El Banco de Japón se reúne el 17 y 18 de diciembre.`

Build 3 result: TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE /
0 BOX TITLE TOO WIDE; P8-keys ended col 3/3 y=2413 (bottom 2540).

## 3. P1 gloss occlusion (LINEX, NEW vs core)

Occlusion audit on build 3: 1 flag — `[LINEX] p1-hyoushi.svg 'entradas.'`:
the P1 para gloss `興行収入 = la recaudación en taquilla, la venta de entradas.`
wrapped to 2 lines in Spanish; the full-width hline at y=1884.0 cut through the
top of the `entradas.` glyphs. Real visual defect.

Fix: para value `兴行收入＝ 电影票房收入。` →
`興行収入 = la recaudación en taquilla.` — measured 1 line, 323.4 px
(`wrap(..., "serif", False, 19, 422.5)`; also 1 line in sans).

## 4. P7 frame-title boxtitle defect

Boxtitle check on build 3: 1 DEFECT — P7 `[TITLE] 'Estructura de la semana'`
over +52.8 px right (core −22.0 px).

Fix: text value `今週のフレーム　本周句式` → `今週のフレーム　Estructura`
(NEW override of the W50 reuse value).

Build 4 result (after fixes 3 + 4): TOTAL 150, 0 overflow / 0 too wide;
P8-keys ended col 3/3 y=2413; occlusion 0 flags; boxtitle 0 DEFECT;
spill 0 SPILL; freeze repro 8/8. Only p1 and p7 SVGs changed vs build 3.

## 5. Cascade re-fan-out from FIXED core-ja (2026-12-07, round-7 FINAL core)

Trigger: core-ja round-7 FINAL carried two fixes vs the r3 core this
edition was built from; this edition's round-2 proofread was NOT FINAL
on the caption issue only.

Method (scratch:
`hidden_files/w51/scratch-cascade-ja-es-dec07/`): copied the original
fan-out scripts (`apply_fanout_ja_es.py`, `build_translations.py`,
`new_translations.py`, `dump_inventory.py`, `gates_w51.py`,
`export_textmd.py`) and repointed every path to the cascade scratch
(the one stale `scratch-fanout-ja-es-dec07` reference in the apply
script's ja-core-text.txt dump path was fixed before running).
Re-dumped candidates from the fixed core: 730/730, no additions or
removals (the caption is a frozen role). Rebuilt `translations.json`:
semantically identical to the original build (TR + FURN equal;
253 unmapped Japanese-only literals, same as before). Ran the apply
script against the fixed core: ALL BUILT OK, 0 problems (the edition
dir's docs/PDFs/cards/proofreads were backed up first and restored
after; only the two fixes + the translation layer differ from core).

Fixes landed:
- P1 caption `映画館の客席` → `映画館の外観。` (`content12.py:122`;
  `assets/CREDITS.md` → "Cinema facade (exterior)"). P1 SVG text diff
  vs the old build is exactly this one string; `客席` 0× in all SVGs,
  both PDFs, `.text.md`, and all `.py` sources.
- Kiyomizu asset cropped 960×720 → 960×668
  (SHA `4c0b0aced0fc008934e85a0247b26436d5964127341d8da27adcbc0d7266b7e6`).
  P3 SVG embeds exactly that asset (embedded JPEG SHA matches);
  placement x=1439.5 y=200 w=422.5 h=290 unchanged; P3 text identical.

Rebuild: scratch-copy `run.py` TOTAL 150, 0 overflow; only p1 and p3
SVGs changed vs the old build (other 6 byte-identical) — only those two
were copied in. Render lock 22:24:05–22:27:13Z (1,194 MB available).
Print PDF slimmed by the wired path to 803,507 B (< 1 MB, no extra
slimming). Web PDF rebuilt. Full gate suite ALL PASS (see KIT §4);
P8 true last baseline 2530.3 (SVG `<text y>` = PDF span-origin).
Self-proofread `proofread-round3.md`: **FINAL — 0 issues.**
(A fresh independent round follows per SOP §8.)
