FINAL
# Proofread round 2 (independent) — 2027-w01 ru-nl (VOL.11)

Zero findings. Full read of all visible text (text.md 922 lines + 8 cards
full-page + SVG side boxes), all 150 answers rechecked against stems,
articles and chart, Dutch explanation layer read against the Russian core.

## SHA (recomputed, all match dispatch/KIT)
- text 1d847f59069f73edc4193e7715088f303f065271198b8c19e19719e84dfb179c
- print 80a950f0e04254cd2e2dbb7830611768dd0ae09ef103edb6a8897ffc73097d04
- web 6ed6084a8377e0141ef5c5626bc177cd46f6468ce406ce9a659f14110545d304
- ABSTRACT 622b1bef403b91ab2bee854e47a43752b339bdc98e09e5137f22bf07130aa01d
- core-ru text 4fc7d22514922f479907944b9b1c555e7cc1664b372f553e2cd55f0c134ccb4e

## Checks
- Dates/weekdays `date -d` Europe/Moscow: 2026-12-31 Thu, 2027-01-04 Mon,
  01-06 Wed, 01-07 Thu, 01-08 Fri, 01-09 Sat, 01-10 Sun, 01-11 Mon,
  01-14 Thu — all agree with text, tables, calendar strip and Dutch notes.
- Numbers: 11 holiday days (31 Dec–10 Jan), Jan 15 workdays + 16 off = 31,
  MROT 28 935 − 27 093 = 1 842 (+6.8%), minima 20 227/22 047/17 395/19 620,
  chart max 28 935, tickets 350/1000/1200/1500 — all verified.
- Exercises 1–150 continuous, no gaps/dupes; A2 41 / B1 84 / B2 25;
  matching keys 25–28/39–42/57–60/75–78/141–144 verified item by item;
  model text 81 words (80–100 required). Golden phrases each occur twice
  in SVG (article/side box + P7 list).
- Facts vs trend-ru.md: Vologda programme, Moscow festival/rinks, four
  films + «Грузовички» 4 Jan, KHL fixtures, school holidays, MROT/pensions
  — agree. Promises (w53-promises ru): Рождество 7 Jan, Vologda closing
  9 Jan, holidays to 10 Jan, back 11 Jan, Старый Новый год 14 Jan preview,
  skating + games/«Алиса» reader solicitations — all delivered.
- Dutch layer: glosses, word boxes, instructions, captions, furniture,
  all 150 answer notes in Dutch, no residual other-language explanation;
  glossed words occur in the issue text. ABSTRACT single Dutch line,
  no ASCII double quotes, facts match issue.
- Cards p1–p8 viewed: no overflow, overlap or footer intrusion; images
  (St Basil's CC0, Bolotnaya pavilion CC0, Bilibin Morozko 1932 public
  domain) match captions/credits; P6 chart bars proportional.

## Mechanical gates (rerun by proofreader)
- occlusion_audit.py svg: selftest OK, 0 flags.
- boxtitle_check.py: 76 titles, 797 body lines, 0 DEFECT/OBSERVE/marginal.
- p8.py compare vs core: 150/150 noted, CLEAN, missing=[] extra=0 keydiff=[].
- freeze.py diff vs core: added CJK only U+3000 ×47; added Latin 460
  (Dutch layer). Russian core frozen.
- PDFs: print/web both 8 pages 1462.5×2025 pts; pdftotext byte-identical
  61,311 B each; TO-FILL ×6 in both.
- TO-FILL 6, verbatim from core, matching KIT list; by design, not blocking
  (coordinator ruling).
