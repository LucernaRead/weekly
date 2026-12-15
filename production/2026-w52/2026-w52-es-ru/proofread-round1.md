# Proofread round 1 (builder self-check) — 2026-w52-es-ru

Not a FINAL certification; independent proofreading still required.

Scope: full visible text read page by page (Spanish core against core-es,
Russian explanation layer natively), all 150 answers checked against stems
and articles, dates/weekdays verified with `date -d` (Europe/Madrid:
21 Mon, 22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 28 Mon, 31 Thu;
2027-01-05 Tue, 01-06 Wed, 03-22 Mon), 8 cards viewed.

Findings fixed in source and re-rendered:
- décimo glossed simply as «билет» (P1 gloss, answers 3/4/126/131/145/146,
  P3/P7 prompts): now «1/10 билета» / «за décimo», so the tenth-part
  meaning is kept everywhere.
- Shortening had dropped qualifiers: answer 85 restored «абсолютного
  большинства»; 46 «Косвенный вопрос: без ¿?»; 133/135 «Время впереди,
  глагол вторым»; 117 keeps the 8,6 % figure; 118 keeps the 56 % figure;
  65/79 «рассматривают подержанный подарок» (not «думают о подержанном»);
  56 «самая известная в Испании»; 149 «во сколько закрывается?»;
  132 title «Два города, одно Рождество» (not «одна неделя»);
  80 «Опросы разные: цифры не смешивают»; P2 besugo «−27 %» without the
  added «около».
- Russian thousands now use NBSP (400 000, 1 807, 15 304 …) so numbers
  cannot break across lines; decimals keep the Russian comma (8,6 %,
  42,7 %, 2,87 млрд). Spanish core figures keep Spanish punctuation.
- P1 masthead line ink margins were 11/6 px (spacing 6.5): spacing
  reduced to 3.2 so the line sits inside the page margins.
- P5 box title «Подарки в цифрах» touched the box edge: «Подарки: цифры».

Checked and kept:
- Serif Cyrillic inter-word gap measured on the card: 5 px blank at 21 px
  type between «104» and «палатки» (P3), positive gap, no ink overlap;
  narrow but legible, same mechanism as other ru-reader editions.
- TO-FILL 10 markers verbatim; 29-N proclamation stated incomplete at
  press time, no party seats printed as official.
- Column/section headers identical to core-es (Spanish), Russian
  sub-headers added; footer/badge Russian on all 8 pages.
- Answers: p8.py compare CLEAN, noted set 150 = core 150,
  keydiff=[137,138] only — the two translate-into-Russian items whose
  keys are Russian by design. All other keys identical to core.
- Tax arithmetic rechecked: 400 000 − 40 000 = 360 000, 20 % = 72 000,
  in hand 328 000; second prize 125 000 − 17 000 = 108 000.

Final self-check round after fixes: no remaining findings in the
Russian layer; Spanish core unchanged except the documented furniture
(masthead spacing, P8 photo credit shortened).
