# Proofread round 1 — 2027-w01-es-ko (builder self-check, NOT FINAL)

Full self-check of the Korean explanation layer against the frozen
Spanish core, all 150 registry keys/notes, furniture, dates and the
8 rendered cards. Independent proofreader decides FINAL.

## Findings (3, all layout, all fixed and re-rendered)
1. P1 box title «LA SEMANA EN CIFRAS　숫자로 보는 한 주» overran its
   column into the CINCO CLAVES box (occlusion COVER ×2, boxtitle
   DEFECT +18.3 px). Shortened to «LA SEMANA EN CIFRAS　숫자».
2. P3 box title «LA TRILOGÍA DE ALCOY　알코이의 3부작» overran into
   the ¿Y TÚ? box (occlusion COVER + TEXTX). Shortened to
   «LA TRILOGÍA DE ALCOY　3부작».
3. P4 D-section bridge in Korean wrapped to one line (core Chinese:
   two), so Q64 stayed in column 3 and the unconditional PARA SEGUIR
   box at e.y+24 fell below the footer (occlusion EDGE ×4, boxtitle
   BODY DEFECT). Bridge lengthened («아래 문장을 현재완료(pretérito
   perfecto)로 바꿔 쓰세요.») to wrap two lines as in the core;
   P4-ex now ends col3 y=1865, box on-page.

After fixes: full rebuild + render, all gates re-run green
(occlusion 0 flags / NEW 0, boxtitle 0 DEFECT, spill 0, p8 CLEAN
keydiff [137,138], freeze diff rc=0, checks PASS, seam min gap
0.84 pt, pdftotext print/web byte-identical 54,862 B).

## Checked, no findings
- Korean layer native 해요체 throughout; terms consistent
  (동방박사/동방박사의 날, 로스콘, 장식 마차, 겨울 세일, 종전 가격,
  복권 10분의 1장, 원금 환급상); every glossed Spanish word occurs
  in its page's body text.
- All 150 keys verified against stems/body/charts; registry vs core:
  n/page/level identical, key diffs only [137, 138, 150]
  (reader-language), notes changed 141/150, note-set equality holds.
- Golden sentences ×2 verbatim (body + P7; #5 also P8 stem = ×3);
  badge ×1, footer ×8, page lines 제 n 면 / 총 8 면 ×1 each;
  Han 0, kana 0, TO-FILL 11 carried verbatim, no internal labels.
- Dates/weekdays `TZ='Europe/Madrid' date -d`: 2027-01-04 Mon …
  01-10 Sun, 01-11 Mon, 01-14 Thu — all match print.
- 8 cards viewed in full: no overflow/overlap/footer intrusion,
  KR glyph forms, badge/footer pairing every page, image credits
  as core (Velázquez PD, Alcoy CC0 Zarateman, editorial drawing,
  P7/P8 PD).
- P8 note 148 gloss matches this week's stem (plaza de Cibeles);
  no W53-style correction needed.

Conclusion: self-check round zero new findings after the 3 fixes.
Not self-certified FINAL; independent full round required (SOP §8.4).
