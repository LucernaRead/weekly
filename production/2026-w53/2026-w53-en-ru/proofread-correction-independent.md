FINAL — 2026-w53-en-ru correction fix2, independent full proofread (2026-12-22)

Independent reviewer (fresh, sceptical). No files changed except this report;
nothing published. SOP and proofreader brief read in full; KIT, FIX-LOG and
the previous NOT FINAL report read. Whole edition re-checked, not only the
fix2 diff.

## Previous 5 groups — all closed

1. Residual flow tags P3-col3/P4-col3/P5-col3/P6-col3/P7-col3 deleted with
   blank separators. `^P\d+-[a-z0-9-]+$` = 0, bare `^P[1-6]$` = 0.
2. Header/answers internal semantics cleaned: title `# The Lucerna — Английский еженедельник VOL.10 (28 декабря 2026 — 3 января 2027)`;
   reader line `Тексты на английском, пояснения на русском. Уровни A2–B2. 150 упражнений.`; exporter preamble deleted; answers heading
   `## Ответы (страница 8)`.
3. Golden-sentence attributions are full reader-language sentences
   `—— Со страницы N этого выпуска. (N=1,2,3,4,5,6,1,3)`, 8 in order; orphan split fragment deleted. All 8 golden
   sentences occur exactly twice in the export (article + golden list).
4. Cloze standalone `. [` deleted (standalone count 0; the 150 `. [` hits are
   the legitimate numbered answers `N. [level]`); dialogue levels restored
   to `Уровни: 145–149 [A2]`. Cloze 8 blanks + 8 option lines, dialogue 5 blanks,
   71 `___` intact.
5. Q150 key in reader language in source, body and answers:
   `открытый вопрос — см. блок письменной работы; модельный текст в блоке` (2 occurrences in .text.md, 1 in content8.py,
   `open question` = 0 everywhere). Re-render verified below; Q150 fits
   above the P8 footer on the card.

Text diff vs text-before-fix2.md is exactly these five groups
(2,515 → 2,495 lines), no other line changed.

## Full-edition verification

- **Grep suite all 0:** flow tags incl. col3, bare P1–P6, col3,
  registry/registro/реестра, content*.py and any `.py`, 2026-w53/2026-W53,
  open question, standalone `. [`, saved,/exercises so far/TOTAL exercises/
  MODEL words, standalone middle/end/key/note/type/serif/sans, font names,
  hex colours, FLOW OVERFLOW/TOO WIDE, export/manuscript/scratch/proofread/
  lint/SOP, Edition/Target:, double-blank runs.
- **Full read:** English core read in full (articles, stems, options, chart,
  golden sentences, model text); Russian layer read in full (cases/aspect/date-time/decimal forms 1 157, 13:00, 5:46 consistent); Cyrillic seam clean: zero Cyrillic↔Latin adjacency without space in .text.md, pdftotext Cyrillic intact, pdffonts Noto Sans/Serif Cyrillic + Newsreader English, all embedded/subset/unicode; no replacement characters. Dates/weekdays verified
  (Dec 28 Mon, Dec 31 Thu, Jan 1 Fri, Jan 2 Sat, Jan 3 Sun, Jan 4 Mon);
  chart numbers (1,157; nearly nine in ten; £5m/£1m; 60 hours; 31 days;
  107th; 18 countries) match the articles. Only duplicate long lines are
  the 2 intentional P8 re-asks.
- **150 answers:** numbered 1–150 sequential, levels A2 60/B1 68/B2 22;
  keys 1–149 identical across en-it/en-ja/en-ru and to core (p8 compare
  below), only Q150 differs by reader language. TO-FILL = 8 in .text.md
  and in print pdftotext (T1/T2, T7, T2, T1, T6/T7, T3/T4, T5, T8).
- **Mechanical gates (self-run):** freeze baseline 8/8 byte-identical, core
  integrity unchanged; freeze diff reader-layer only (added CJK is U+3000
  furniture / the Japanese explanation layer; no core article/stem/key
  removed); p8.py compare CLEAN, noted 73/150 = core 73, missing=[],
  extra_count=0, uncertain=[], keydiff=[150] exactly; occlusion_audit
  selftest OK, 0 flags; boxtitle 29 titles/285 body lines 0 DEFECT/0 OBSERVE;
  spill 45 boxes/209 candidates 0 SPILL.
- **PDFs:** pdfinfo print/web 8 pages, 1462.5 x 2025 pts; pdftotext print
  vs web byte-identical, 56,455 B each, TO-FILL 8, Q150 reader-language
  present, no `open question`.
- **Scratch rebuild:** run.py run only in a scratch copy; TOTAL 150,
  MODEL 94, P8-keys 2532/2560; all 8 produced SVGs byte-identical to
  the shipped SVGs.
- **Visual:** all 8 cards inspected (contact sheet) + masthead zoom +
  P8 bottom crop: no overflow/overlap/footer intrusion; masthead VOL.10
  and pairing badge fit on one line; VOL.11 never broken across lines
  (SVG text nodes carry VOL.11 whole); images match captions and credits.

## Four SHA recomputed (match KIT fix2 section and FIX-LOG full codes)

- text: 73,849 B `4d1e37ea7c8dba308a22100a8ecaf5cd804a68ac3577431e4ac05ffdb393e856`
- print: 988,474 B `8b83783a935620473c7c6ea750dc6469b8d2c2d7747d53ef05ac8f19fa1a5bf0`
- web: 610,373 B `3e3487e2fc7487a55b870ba41b5908344743597717a5aacf59b47eba64ff5481`
- ABSTRACT: 879 B `192558eb920ddb53bb7bdc9bf5486fed150c21908bed8b77a71fee096dca1453`

## Verdict

FINAL. One full independent round, zero problems. The five fix2 groups are
closed, no other defect found in text, answers, geometry, fonts or PDFs.
