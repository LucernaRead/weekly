NOT FINAL — 2026-w52-pt-ru independent proofreading round 2 (2026-12-14)

Fresh skeptical round against frozen core-pt. Portuguese core layer,
150 keys, geometry and PDFs pass (below); the Russian explanation
layer has 10 findings, mostly scope/modal losses in shortened
answer notes. Fix, re-render, then a whole new zero-finding round
is required (SOP §8.4).

## Findings (Russian layer vs Portuguese core)

1. **Q22 note, scope lost** (content12.py:250; P8).
   PT: «Roupas e calçados são cerca de 35% das vendas de Natal.»
   RU: «Одежда и обувь — около 35 % продаж.» — «de Natal» dropped;
   35 % of all sales is not what the core says.
   Should be: «…около 35 % рождественских продаж.»
2. **Q23 note, scope lost** (content12.py:252; P8).
   PT: «A CNC projeta vendas de Natal de R$ 103,7 bilhões.»
   RU: «CNC прогнозирует продажи на R$ 103,7 млрд.» — Christmas
   scope dropped (the stem has it, the P8 note stands alone).
   Should be: «CNC прогнозирует рождественские продажи на …»
3. **Q90 note, denominator lost** (content56.py:213; P8).
   PT: «76% dos consumidores pretendem comprar presentes, em
   média quatro.»
   RU: «76 % собираются купить подарки, в среднем четыре.» —
   76 % of whom is unstated.
   Should be: «76 % потребителей собираются…»
4. **Q117 note, estimate turned into fact** (content8.py:24; P8).
   PT: «A Mega da Virada tem prêmio estimado de mais de
   R$ 1 bilhão.»
   RU: «Приз Mega da Virada — больше R$ 1 млрд.» — «estimado»
   dropped; P1/P6 core keeps it an estimate.
   Should be: «Приз … оценивается больше чем в R$ 1 млрд.»
5. **Q85 note, total + deadline blurred** (content56.py:202; P8).
   PT: «A probabilidade total de El Niño, até fevereiro, é de
   100%.»
   RU: «Вероятность Эль-Ниньо по февраль — 100 %.» — «total»
   dropped and «по февраль» does not say inclusive.
   Should be: «Общая вероятность Эль-Ниньо по февраль
   включительно — 100 %.»
6. **Q100 note, wrong draw** (content56.py:237; P8).
   PT: «acumular = juntar o prêmio para o próximo concurso»
   RU: «acumular = переносить приз на другой тираж» — «другой»
   (another) for «próximo» (the next); the P6 gloss itself
   correctly says «на следующий тираж». Make Q100 match.
7. **Sentence-building terms wrong** (content34.py:107,109,111;
   content8.py:60,62,64,66; P8 notes Q44–46, Q133–136).
   PT «sujeito + verbo + tempo/adjetivo/objeto» rendered
   «субъект + глагол + время/прилагательное/объект» (7 notes).
   Russian school grammar for sentence parts is «подлежащее» and
   «дополнение» (as other W52 Russian editions use), not
   «субъект/объект».
8. **Q66 note, ungrammatical** (content56.py:70; P8).
   PT: ««Dunesday» é o nome que os fãs davam à estreia dos dois
   filmes no mesmo dia.»
   RU: ««Dunesday» — имя премьер обоих фильмов в один день у
   фанатов.» — broken Russian; the fans-as-namers relation is
   lost. Should be e.g. ««Dunesday» — так фанаты называли
   премьеру обоих фильмов в один день.»
9. **«varejo» gloss mistranslated** (content12.py:170,264;
   content56.py:130,233; P2/P6 glosses, Q28/Q98 notes).
   PT «as lojas que vendem ao público» rendered «магазины,
   продающие покупателям» / «магазины для покупателей» —
   tautology that does not convey retail. Should be «розничные
   магазины» / «розничная торговля».
10. **Q13 note, awkward and destination lost**
    (content12.py:228; P8).
    PT: «Recife lidera as buscas do feriado.» (stem: most
    searched destination)
    RU: «Ресифи лидирует в поисках на длинные выходные.» —
    unnatural Russian. Should be e.g. «Ресифи — самое искомое
    направление на длинные выходные.»

Checked and clean in the Russian layer: «feriado prolongado» =
«длинные выходные» uniformly (P1 gloss, P7 bridge, Q13/Q116
notes, ABSTRACT); instruction/type names uniform; Russian
number formats («44,6 %», «79 %», «R$ 6,00», «1 из 50 063 860»,
«11:00», «86 слов», «150 заданий») with no digit–word glue;
dates/weekdays verified with `date -d` (21 Mon, 24 Thu, 25 Fri,
26 Sat, 27 Sun, 29 Tue, 31 Thu, 1 Jan 2027 Fri, 4 Jan Mon,
18 Fri, 16 Wed, 17 Thu — all match print); ABSTRACT.txt Russian,
single line (669 B, one trailing newline), no ASCII double
quotes, VOL.9 / 21–27 Dec 2026 / A2–B2 / 150 tasks, topics all
in-issue. Word-spacing: all 8 cards viewed; the F1/F2 serif and
head-line collapses are fixed — measured inter-word gaps in the
print PDF are normal (~0.24 em; P1 head line, serif E VOCÊ?
boxes, captions incl. P3 «São Pedro в Грамаду» and P5 «Washoe
Theater в Монтане», P8 notes), no glued Cyrillic pairs. Section
and box heads (Portuguese, per KIT) match their contents on all
8 pages; images match Russian captions and credits.

## Mechanical gates (re-run independently)

- Four SHA re-computed, match dispatch and KIT exactly:
  text 59,654 B `57373a13…50e70`; print 1,226,589 B
  `9e8d0068…cd560`; web 663,604 B `169f5394…b8395`;
  ABSTRACT 669 B `dca743d5…7999`. Core-pt four SHA also match
  the frozen values. SVG sha256 match KIT; cards (20:44–20:45Z)
  and PDFs (20:48Z) postdate the final SVG (20:33–20:35Z) — not
  stale.
- 8 pages both PDFs, 1462.5×2025 pt. pdftotext print vs web
  byte-identical: 60,160 B plain, 118,383 B `-layout`.
  TO-FILL exactly 2 in print text, verbatim from core (P4
  Intercontinental final; P4 Liga Portugal 21/22/27 Dec).
- `p8.py compare`: CLEAN, 150/150 noted, missing=[], extra=0,
  keydiff=[] — 150 exercises, keys identical to core.
- `occlusion_audit.py`: 0 flags (selftest OK; NEW vs core 0).
- `boxtitle_check.py`: 0 DEFECT / 0 OBSERVE / 0 marginal
  (20 titles). `spill_sweep.py`: 0 SPILL, 64 OBSERVE.
- `freeze.py diff`: added CJK = 1 × U+3000 (P1 head separator);
  added Latin strings 273, all Russian-layer re-wrap fragments /
  retained Portuguese terms — no Portuguese core string altered
  beyond the explanation layer (AST string diff vs core: every
  changed string is furniture/gloss/bridge/instruction/note/
  caption).
- pdffonts (web): Newsreader, UnifrakturMaguntia, Noto Sans,
  Noto Serif, Noto Sans/Serif CJK SC, all embedded subset +
  ToUnicode.

## Verdict

NOT FINAL — 10 findings above, all in the Russian explanation
layer; no Portuguese core, key, geometry or PDF findings.
