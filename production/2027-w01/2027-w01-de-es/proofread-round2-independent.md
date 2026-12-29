# NOT FINAL — proofread round 2 (independent) — 2027-w01-de-es

Scope: SOP + brief + KIT + builder round1 + trend-de + w53-promises (de entry);
full text.md read (German core vs Spanish layer, diff vs core-de), all 150 keys
rechecked against stems/articles/charts (arithmetic: 16−3=13, 8+2+5+1=16,
66,80−63=3,80, 31−29=2, 55/44/41 %), weekdays `date -d` Europe/Berlin
(2026-12-27 Sun, 12-29 Tue, 12-31 Thu; 2027-01-01 Fri, 01-03 Sun, 01-04 Mon …
01-10 Sun, 01-11 Mon, 01-13 Wed — all as printed), 8 cards viewed, gates re-run.

## Issues (4)

1. ABSTRACT.txt: «el nueve dardos perfecto de Schindler» — number agreement
   broken (singular article/adjective + plural noun), the same slip the builder
   fixed on P4. Should be «el nueve perfecto de Schindler» (as P4 ¿Y usted? box
   and P8 caption correctly print) or «los nueve dardos perfectos».
2. P1 masthead strap «TRES PAÍSES TIENEN FIESTA» mistranslates core
   «DREI LÄNDER HABEN FREI»: the Länder are federal states, not países, and
   «tener fiesta» reads as partying, not a public holiday. Should be e.g.
   «EN TRES LÄNDER ES FESTIVO». Same Länder→países slip in the word-of-week
   gloss P1 and P7 «NOCH EIN WORT»: «pero no es igual en todos los países»
   should be «…en todos los Länder / estados federados» (the article's point
   is variation among the 16 Länder, P6).
3. P7 intro: «Todo en esta página está en alemán: lecciones, ejemplos,
   ejercicios y cartas de los lectores. Las explicaciones son breves…» — false
   in this edition: the toolbox, sentence glosses, clinic explanations and
   reader-letter disclosure on P7 are in Spanish. Core sentence was true only
   for core-de. Adapt, e.g. «Las lecciones, los ejemplos, los ejercicios y las
   cartas están en alemán; las explicaciones, en español y breves…».
4. Spanish layer mixes address forms: exercise instructions use tú
   («Completa», «Lee… y elige», «Decide», «corrige… y compara») while every
   «¿Y usted?» box uses usted («¿Tiene libre…? ¡Escriba dos frases!»).
   Pick one register for the explanation layer.

## Gates / verification (all pass)

- Four SHA recomputed, match dispatch/KIT: text a4e26471… (45,134 B), print
  6a9a3970… (644,290 B), web 1e5cddc9… (357,535 B), ABSTRACT c72c7d38… (493 B).
  Core-de text 1da8cb8e… matches.
- occlusion_audit svg/: selftest OK, 0 flags. boxtitle_check: 28 titles,
  225 body lines, 0 DEFECT/OBSERVE/marginal.
- p8 compare: CLEAN, 150/150 noted both, missing=[], extra=0, keydiff=[150]
  (label translated). freeze diff: added CJK = 4× U+3000 only, 371 added Latin
  strings (Spanish layer); core layer otherwise frozen per text diff.
- pdftotext print vs web byte-identical (46,203 B); both PDFs 8 pages,
  1462.5×2025 pt. TO-FILL 18 literal markers in text.md and pdftotext print
  (12 items, per ruling not blocking FINAL; none filled/invented).
- 8 cards viewed: no overflow/overlap/footer intrusion; captions match images
  and credits (Sternsinger KF public domain; Lenz CC0; Wilse 1907 public
  domain; Highsmith public domain; Nick2024a CC0); badge pairing P1, footer
  pairing every page; numbering 1–150 continuous.
- Promises: de VOL.11 preview items covered (Sternsinger, school start,
  finals week); reader letters disclosed as editorial example + TO-FILL 12,
  none fabricated; VOL.12 preview printed P7.
