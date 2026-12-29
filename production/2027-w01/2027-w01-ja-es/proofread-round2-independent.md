NOT FINAL — 8 findings in the Spanish layer (core-ja unchanged; 7 TO-FILL preserved, not counted as findings per dispatch)

# Independent proofread round 2 — 2027-w01-ja-es (VOL.11)

Scope: SOP + brief + KIT + trend-ja + w53 promises read; full visible
text (text.md 39,203 B + all 8 cards viewed page by page + P8 answers);
all 150 keys rechecked against stems/core (AST ex() diff: only
#137–140 Spanish translation keys + #150 writing key differ, as
expected; translation keys 137–140 correct Spanish, W53 precedent);
dates/weekdays verified `date -d` Asia/Tokyo (Jan 4 Mon … Jan 11 Mon,
Jan 16 Sat, Jan 17 Sun, Jan 23–24 Sat–Sun — all match print);
chart 7+2+1=10, names 8+2=10, 52+52=104; model text 154 chars as
printed; promises: 仕事始め lead, reader-letter/best-writing
disclosure + deferral to VOL.12, 紅白/箱根 TO-FILL bridges present.
Images match captions/credits (Syced/Ocdp/HAGAT hOMSZE/Kelly
Sikkema, CC0 per assets/CREDITS.md); no overflow/overlap/footer
strike seen on any card.

## Findings (Spanish layer only; fix via map, re-render, full re-proof)

1. ABSTRACT.txt: "las finales de vóley y rugby escolar en Hanazono"
   — the vóley final is at Tokyo Gymnasium (P4), only rugby is in
   Hanazono; as written both finals are placed in Hanazono.
   Should be e.g. "las finales de vóley escolar y de rugby en
   Hanazono".
2. P8 answer note 59: "Campeón anterior: Tōyama" — 東山（京都） is
   Higashiyama, not Tōyama (Kyoto's Higashiyama boys, defending
   Harukō champions). Should be "Higashiyama".
3. P2 gloss: "松の内 adornos de Año Nuevo" — 松の内 is the period
   (in Kantō until Jan 7) during which New Year decorations stay
   up, not the decorations themselves (core gloss: 正月装饰期； text:
   「1月7日までが松の内」). Should be e.g. "periodo de los adornos
   de Año Nuevo".
4. P4 gloss: "連覇 títulos　挑む buscar" — 連覇 is consecutive
   titles (core 连冠； P8 note 57 itself says "Títulos seguidos");
   挑む here is "aspirar a", not bare "buscar". Should be
   "títulos seguidos / aspirar a".
5. P2 gloss: "小寒 shōkan" — romanisation only, no Spanish meaning
   for the Spanish reader (core gloss 小寒 works for Chinese
   readers only). Should add e.g. "shōkan, frío menor".
6. P7 heading: "Frases de la semana (citadas de este número)" —
   ungrammatical preposition. Should be "(tomadas de este número)"
   or "(citadas en este número)".
7. P7 frame note: "Estructura: hazlo antes de la fecha indicada"
   — 〜までに is inclusive ("by Jan 10", application must arrive
   Jan 10), "antes de" excludes the date. Should be e.g. "hazlo a
   más tardar en la fecha indicada".
8. Spanish typography: P8 note 75 "Día 1: Lengua Japonesa" (should
   be "lengua japonesa"); P8 note 36 "4,000 por sesión" (Spanish
   thousands separator: "4.000"); P5 gloss "情報 Informática"
   capitalised mid-gloss (should be "informática").

Retained (not findings): W53 furniture precedents "Cuéntanos de ti",
"Semanario Japonés", exercise-type labels; gloss pairs wrapping
headword/gloss across lines (readable, gates green); "Adulto a los
18, fiesta a los 20" as headline gloss; answer note 15 "Ambos"
(= 成人の日 + 鏡開き， both Jan 11, per core note).

## Mechanical gates (re-run by proofreader)

- freeze.py diff --strict-cjk RC=0, TOTAL added CJK = 0.
- p8.py compare --total 150 RC=0, CLEAN, 150/150 noted,
  missing=[], extra_count=0, keydiff=[137,138,139,140].
- occlusion_audit.py RC=0, selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check.py RC=0, 35 titles, 481 body lines, 0 DEFECT.
- pdftotext print/web byte-identical, 52,654 B each (>0); both
  PDFs 8 pages, 1462.5×2025 pt.
- pdffonts: JP faces only (Noto Sans/Serif CJK JP) + Newsreader +
  UnifrakturMaguntia; no SC face.
- TO-FILL 7 in text.md/PDF, matching KIT list verbatim; VOL.11 ×10,
  VOL.10 ×0 in extracted text.

## Four SHA (recomputed, match dispatch/KIT exactly)

- text 14d2cf76c16f7a186dcdac669ce41efc517f48b4b650e3b3b02bb2813e46f496 (39,203 B)
- print 57109a47f257688a5a65ca4f1a2782bc94e3e7788402a5d0d543307b1e788b7b (747,434 B)
- web b102a30bb6ec10632e69f31d88cb97dc4c75fd04b0d35b71c81ccf7525f6d6c3 (1,374,339 B)
- ABSTRACT 3640bcd34fb00ef1ceb3b71d1d0288eedcfa0a52aae425041854e18717593970 (343 B)

Not published, no git. Fix the 8 findings, re-render, then a fresh
full independent round; publication additionally waits on the
post-event TO-FILL fill + re-proofread (SOP §8).
