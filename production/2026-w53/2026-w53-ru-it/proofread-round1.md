# Proofread round 1 (builder self-check) — 2026-w53-ru-it

Builder self-check only. NOT independent, NOT FINAL. A fresh full
independent proofread round with zero findings is still required
(SOP §8) before insert.

## Method

- SOP, fan-out brief, core KIT read in full; core FINAL
  (proofread-round4-independent, zero issues) and core four SHA
  re-verified before and after the build.
- Italian explanation layer read in full in the exported text.md
  (glosses, bridges, instructions, 150 registry notes against keys,
  captions, furniture, ABSTRACT); Russian core layer checked frozen
  via source diff + map reproduction + freeze.py diff adjudication.
- Weekdays verified with `date -d` Europe/Moscow (28 Dec 2026 Mon …
  3 Jan 2027 Sun; 7/9/10/11/14 Jan Thu/Sat/Sun/Mon/Thu).
- Arithmetic re-checked: 28,935 − 27,093 = 1,842 (+6.8%); 11 zones /
  10 hours; 31 Dec–10 Jan = 11 holiday days; week = 3 working + 4
  holiday days; model text 89 words.
- Mechanical gates run: run.py, check_core.py, occlusion_audit,
  boxtitle_check, spill_sweep, p8.py compare, freeze baseline+diff,
  style_check, pdf_edge_scan, pdftotext print/web cmp, pdffonts.
- 8 cards viewed page by page: no overflow, overlap, footer intrusion;
  captions match images and credits.

## Findings and fixes (all before final render)

1. boxtitle_check DEFECT ×3 on first build: `О ЧЁМ ПИШУТ　NELLE
   NOTIZIE` (+3.7 px), `В ЭТОМ НОМЕРЕ　QUESTO NUMERO` (+59.4 px),
   `ОШИБКИ　CLINICA DEGLI ERRORI` (+24.6 px). Shortened to NOTIZIE /
   SOMMARIO / GLI ERRORI in sources, gen_map.py and map.json; rebuilt,
   boxtitle 0 DEFECT / 0 OBSERVE / 0 marginal.
2. Note #3 `per ultimo Kaliningrad` → `per ultimo: Kaliningrad`
   (punctuation), sources + map updated, rebuilt and re-exported
   before the render chain.
3. Retained as core: check_core same-baseline collision p1 y=1712
   'полночь' vs '»' (word-of-week quote; card viewed clean); spill
   OBSERVE 190 (adjacent-column/head texts, as core); freeze diff
   added CJK = U+3000 only (47), added Latin = Italian layer.

## Result

Self-check complete; all gates green on the final build (see
WEEKLY-KIT.md §Gates). TO-FILL ×10 carried verbatim, none filled.
Ready for independent proofread. Not self-certified FINAL.
