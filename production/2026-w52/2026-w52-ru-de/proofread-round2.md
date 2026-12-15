# Proofread round 2 (independent) — 2026-w52-ru-de

NOT FINAL — 4 issues (below). Full round done on the rendered product:
8 cards viewed page by page, core-vs-edition text.md diff read in full,
SVG text-node diff vs core-ru per page, all 150 keys/levels compared,
mechanical gates re-run by me. Fix + re-render + a fresh full round
required (SOP §8.4).

## Issues

1. **P4 KHL table cell mistranslated in the rendered PDFs/cards (same-string
   map collision, fact box).** Print PDF, web PDF and `cards/p4-sport.png`
   print `Lokomotive gegen ZSKA` in the КХЛ: 22–27 ДЕКАБРЯ table (Чт 24.12.
   row), where core has «Локомотив» — ЦСКА and every other cell is Russian.
   The answer-note string was mapped onto the table cell. Source
   (`content34.py:198`), SVG and text.md were already restored to Russian
   (14:21–14:25), but cards (14:16) and both PDFs (14:17) predate the fix
   and were never re-rendered — deliverables are mutually inconsistent.
   Evidence: `pdftotext` of print PDF contains `Lokomotive gegen ZSKA`
   twice (table + answer 50 note; only the note is correct); SVG p4 contains
   no `Lokomotive`. Fix: re-render cards + print + web from current source,
   new SHA, re-verify.
2. **P1 German grammar:** box head `СЕЙЧАС ВЫ　JETZT SIE DRAN` — missing
   verb. Should be `JETZT SIND SIE DRAN`.
3. **WEEKLY-KIT.md is not this edition's KIT.** It is byte-identical to
   `core-ru/WEEKLY-KIT.md` (`cmp` clean): titled core-ru, says explanations
   in Russian, gives core build commands and core SHA. No edition KIT
   (German layer, this edition's four SHA, gates) exists; SYNC-LOG.md only
   partially covers it.
4. **text.md export drops 7 box headings** present in core text.md and in
   the PDF: КАК ПРОВЕСТИ ВЕЧЕР (P3), ФИГУРНОЕ КАТАНИЕ (P4), ХОККЕЙ: НЕДЕЛЯ
   (P4), СЛОВА СПОРТА (P4), ПЛАН НА 1 ЯНВАРЯ (P5), НЕДЕЛЯ 21.12–27.12 (P6),
   ЗА И ПРОТИВ (P6). Each: core text=1, PDF=1, edition text.md=0.

## Checked clean

- Core four SHA re-verified unchanged: text
  `f8295e3261b1a7f9b5f3df1f1a9f317e4e00e6bd14e494b7bdcfdde1cc9e09f5`
  74,591 B; print
  `4c965ecf258129daf4c1e80f4e26e9a53850d41f7a68c14021f1739b4a187ae2`
  596,250 B; web
  `15ea7954970013a9504dcbd29ef151a4161aaeee9d3731d6084c3e4f2c666fba`
  569,015 B; ABSTRACT
  `72a2bceb9ea8fed7e6fcf9909c3b4181a0bed7a4486941742bee148903c000dc` 700 B.
- Deliverables present: 8 SVG, 8 PNG cards, print+web PDF (8 pp each),
  text.md, ABSTRACT.txt, SYNC-LOG, proofread-round1 (builder self-check).
  KIT present but wrong (issue 3); cards/PDF stale vs source (issue 1).
- TO-FILL: 19 markers, verbatim identical to core (list equality checked),
  in text.md and PDF text layer.
- German layer read in full (text diff + SVG node diff + cards): glosses,
  instructions/types, answer notes, error clinic, golden phrases, reader
  disclosure, band/box appends, P6 chart/calendar appends, footer/page
  line (`Seite N von 8`, all 8 pp). No other mistranslation, modality or
  scope weakening, deadline/first-vs-order error found. Russian examples
  inside German notes correct (error clinic, «25 декабря» Genitiv etc.).
  Dates German format (25. Dezember, 17.–20. Dezember, 22.–27. DEZEMBER);
  thousands with space grouping (1 200 Rubel) is valid German.
- 150 exercises: p8 compare CLEAN (150 noted both, missing=[] extra=0
  keydiff=[]); registry key+level diff vs core: none. Matching left items
  (25/31 декабря, 22 декабря, нишевый) correctly Russian in source/SVG/text.
- Gates re-run: occlusion_audit 0 flags (selftest OK); boxtitle 82 titles
  0 DEFECT/OBSERVE/marginal; spill_sweep 0 SPILL (200 OBSERVE);
  check_core golden 8, BAD 0, gloss fails 0, collisions 0;
  freeze diff added CJK = 71 chars, all U+3000, no other CJK.
- pdftotext print vs web byte-identical (65,098 B each); fonts embedded.
- Junction gaps: PyMuPDF word pairs 5,462, negative gaps 0, min gap
  +2.29 pt (P8 дорого→дороже). No Cyrillic↔Latin overlap.
- ABSTRACT.txt: German, single line, no ASCII double quote, facts match
  issue (VOL.9, 21.–27. Dez., A2–B2, 150 Übungen).
- Dates/weekdays verified with `date -d` (Europe/Moscow): 21 Dec Mon …
  27 Dec Sun, 25 Dec Fri, 31 Dec Thu, 1 Jan 2027 Fri, 6 Feb 2027 Sat —
  all printed weekday claims agree. Badges/footers correct on all pages.
- Images/captions: P1 Red Square, P2 rink, P7 Morozko present with
  Russian captions + CC0/PD credits (SOP §6, retained as in round 1).

## This edition's four SHA (self-computed, current files)

- text `2026-w52-ru-de.text.md` 69,566 B
  `e73b038e2430033d15b269d7fc39b9531580f3bf947235c6c8865a1953e9f75a`
- print `Lucerna-VOL9-ru-de.pdf` 603,257 B
  `5bf95eb1a71de0067368525c66b8e5fcf5cf2c830f8ae9206b04ffc8639e1ed0`
- web `Lucerna-VOL9-ru-de.web.pdf` 590,473 B
  `26e3fc8e50832a27a9404119acd5eaea0af824d375638ee7de18db9748e4da25`
- ABSTRACT `ABSTRACT.txt` 560 B
  `71e285667ee7da1f56dbebc2089c9389be16a112037467a63028ae57a1d64250`

Note: print/web SHA will change on the required re-render (issue 1);
text SHA will change if issue 4 is fixed in the export.
