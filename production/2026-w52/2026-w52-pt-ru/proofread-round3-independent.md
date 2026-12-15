FINAL — 2026-w52-pt-ru independent proofreading round 3 (2026-12-14)

Fresh skeptical whole round after the round-2 fixes, against frozen
core-pt. Zero findings. All 10 round-2 findings verified fixed in
source and in print, the same-class sweep re-audited clean, and the
full edition re-proofed end to end (SOP §8.4).

## Round-2 findings: fix verification (10/10)

1. Q22 scope restored: «Одежда и обувь — около 35 % рождественских
   продаж.» (content12.py:250; P8).
2. Q23 scope restored: «CNC прогнозирует рождественские продажи на
   R$ 103,7 млрд.» (content12.py:252; P8).
3. Q90 denominator restored: «76 % потребителей собираются купить
   подарки, в среднем четыре.» (content56.py:213; P8).
4. Q117 estimate restored: «Приз Mega da Virada оценивается больше
   чем в R$ 1 млрд.» (content8.py:24; P8).
5. Q85 total + inclusive deadline: «Общая вероятность Эль-Ниньо по
   февраль включительно — 100 %.» (content56.py:202; P8).
6. Q100 next draw: «acumular = приз уходит на следующий тираж»,
   matching the P6 gloss «переносить приз на следующий тираж»
   (content56.py:237/130). Residual «другой тираж» = 0.
7. Sentence-building terms: all 7 notes now «подлежащее + глагол +
   время/прилагательное/мера/дополнение» (content34.py:107,109,111;
   content8.py:60,62,64,66). Residual субъект/объект = 0.
8. Q66 rewritten grammatically: ««Dunesday» — так фанаты называли
   премьеру обоих фильмов в один день.» (content56.py:70; P8).
9. «varejo» retail sense: P2/P6 glosses «розничная торговля»,
   Q28/Q98 notes «розничные магазины» (content12.py:170,264;
   content56.py:130,233). Tautology residuals = 0.
10. Q13 destination restored, natural Russian: «Ресифи — самое
    искомое направление на длинные выходные.» (content12.py:228; P8).

Same-class sweep re-audit (all 150 notes + glosses/bridges/captions/
instructions vs core, qualifier by qualifier — scope, denominator,
modality, total, deadline anchor): the FIX-LOG R2 sweep items are in
place (Q30 Рождественская ярмарка Россиу; Q32/Q125 Prêmio Multishow
full name, «взяла пять трофеев»; Q65/Q80 «вышел»; Q69 «летних
каникул»; Q68 «Португалия: занятия снова…» subject restored;
Q81 «в Португалии занятия — с 4 января»; Q128 «Рисунок Томаса
Наста»; Q132 «шоу с Копакабаны»; P2 gloss panetone «итальянский
кекс бразильского Рождества», temporário «работник только на
декабрь»). No further shorten-dropped qualifier found anywhere in
the layer: denominators present (Q11/Q21/Q126 «продаж», Q90
«потребителей»), estimates kept as estimates (Q12 «реальный рост»,
Q23 «прогнозирует», Q99 «оценка на будущее», Q117 «оценивается»),
inclusive dates explicit (Q48 «по 2 марта», Q85 «по февраль
включительно»), negation/modality kept (Q31 «бесплатно», Q89
«складывать их нельзя», Q91 «без переноса», Q92 «о всём сезоне, а
не о дожде 24-го»). The layout compactions (Q49 «Rio Ave×Benfica,
Famalicão×Porto», Q68/Q97/Q100) lose no qualifier.

## Full-round proof (Russian layer vs Portuguese core)

- All 421 changed strings (AST-aligned 1:1, content12/34/56/7/8 +
  bslib4, same string count per file as core) read against their
  Portuguese originals: furniture, glosses, bridges, «А вы?»
  prompts, captions, instructions/type names (Дополнить
  предложение / Выбрать ответ / Подобрать слово / Составить
  предложение / Верно или неверно / Переписать / Написать, uniform),
  all 150 answer notes. Russian grammatical throughout; no
  Portuguese explanation leakage (unchanged strings are core
  articles/stems/options/keys, Portuguese box/section heads per
  KIT, and retained grammar terms); «feriado prolongado» =
  «длинные выходные» uniformly (P1 gloss, P7 bridge, Q13/Q116,
  ABSTRACT). Glossed words all occur in the core text.
- Section/box heads (Portuguese, byte-identical to core) match
  their contents on all 8 pages (VIDA/CULTURA/ESPORTE/JOVENS/
  APROFUNDAMENTO/LÍNGUA/AVALIAÇÃO E RESPOSTAS and every A–H
  exercise head checked against the exercises under it).
- 150 exercises, numbering continuous 1–150, keys identical to
  core (p8 compare below, keydiff=[]); spot arithmetic re-verified
  (79+19=98, 79−19=60, 44,6 % / 35 % / 0,4 % / 76 % denominators,
  1 из 50 063 860, R$ 103,7 млрд, 88 дней, 15 км / 55 тысяч).
- Dates/weekdays re-verified with `date -d`: 21 Mon, 24 Thu,
  25 Fri, 26 Sat, 27 Sun, 29 Tue, 31 Thu, 1 Jan 2027 Fri,
  4 Jan Mon, 18 Fri, 16 Wed, 17 Thu — all match print.
- Russian number formats consistent («44,6 %», «79 %», «R$ 6,00»,
  «11:00», «86 слов», «150 заданий»); no digit–word glue.
- ABSTRACT.txt: Russian, single line + trailing newline, 669 B,
  no ASCII double quotes, VOL.9 / 21–27 Dec 2026 / A2–B2 / 150
  tasks, topics all in-issue.
- TO-FILL exactly 2, verbatim from core (P4 Intercontinental
  final 16 Dec; P4 Liga Portugal 21/22/27 Dec); no exercise
  depends on either.

## Visual (all 8 cards viewed)

No overflow, overlap, truncation or footer intrusion; images match
Russian captions and credits (Copacabana P1, panetone P2, Igreja
Matriz São Pedro P3, Washoe Theater P5, Thomas Nast P7, Copacabana
1927–1933 P8). Cyrillic word spacing present everywhere incl. P1
head line, serif «E VOCÊ?» boxes, captions and P8 notes — measured
in the print PDF: no inter-word gap below 0.12× line height on any
page (typical space ≈ 0.17–0.19× line height). Right edge: max word
x1 = 1396.5 pt on all 8 pages (page 1462.5 pt, 66 pt margins);
min x0 = 66.0 pt; lowest word y1 = 1971.7 pt, above the footer
band. P8 answer font 9.9 pt (SOP §1.1 floor 9.75 pt).

## Mechanical gates (re-run independently)

- Four SHA re-computed, match dispatch and KIT exactly:
  text 59,930 B `728a2f5a…f8bc6`; print 1,226,750 B
  `9333695e…5eaa`; web 663,786 B `216a8a97…9b04`;
  ABSTRACT 669 B `dca743d5…7999`. Core-pt four SHA match the
  frozen values (text `9becced3…38d0`, print `ee624410…6f06`,
  web `19e2a549…1a0`, ABSTRACT `76ad746e…25d`). SVG sha256 match
  KIT (p1 `e0ae5a8a…` … p8 `319c897f…`); cards (21:31–21:32Z)
  and PDFs (21:34Z) postdate the final SVG (21:25–21:26Z) — not
  stale.
- 8 pages both PDFs, 1462.5×2025 pt. pdftotext print vs web
  byte-identical: 60,449 B plain, 120,522 B `-layout` (cmp clean).
- `p8.py compare`: CLEAN, 150/150 noted, missing=[], extra=0,
  keydiff=[].
- `occlusion_audit.py`: 0 flags (selftest OK, 6 classes fired;
  core 0; NEW vs core 0).
- `boxtitle_check.py`: 0 DEFECT / 0 OBSERVE / 0 marginal
  (20 titles, 337 body lines). `spill_sweep.py`: 0 SPILL,
  64 OBSERVE (same below-threshold class as core).
- `freeze.py diff`: added CJK = 1 × U+3000 (P1 head separator);
  added Latin strings 275, all Russian-layer re-wrap fragments /
  retained Portuguese terms — no Portuguese core string altered
  beyond the explanation layer (AST diff above).
- pdffonts (web): Newsreader, UnifrakturMaguntia, Noto Sans,
  Noto Serif, Noto Sans/Serif CJK SC, all embedded subset +
  ToUnicode.

## Verdict

FINAL — whole round zero findings; all 10 round-2 fixes in place,
same-class sweep clean, 150/150 keys equal to core, all gates green.
