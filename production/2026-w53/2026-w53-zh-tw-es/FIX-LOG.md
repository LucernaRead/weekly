# FIX-LOG — W53 zh-tw-es round 2 fix (VOL.10)

Fix agent for the independent proofread round 2 NOT FINAL
(`proofread-round2-independent.md`): 3 findings, all in the Spanish
explanation layer, fixed per coordinator adjudication. Traditional
Chinese frozen layer and answer keys untouched. Whole issue rebuilt
and re-rendered; no insert/commit/push, `index.json` untouched,
not self-certified FINAL — a fresh independent round is still
required (SOP §8), after the TO-FILL fill.

## Fixes (build source, count-asserted replacements)

1. P1 Notas (`content12.py`) and P8 note 122 (`content8.py`): the
   live audience vote was overstated as covering all Ultimate Song
   Chart awards; only My Favourite Song is voted live.
   - P1: 「Hong Kong celebra los premios Ultimate Song Chart, con
     My Favourite Song votada en directo por el público.」
   - P8 122: 「122. C — My Favourite Song, votada en directo.」
   (Consistent with the already-correct P5 gloss and note 66.)
2. P3 Notas (`content34.py`): missing subject noun and the eight
   viewing points read as launch points.
   - 「El de Hong Kong es en el puerto: 15 minutos desde 23
     embarcaciones en total, gabarras con pontones, a lo largo de
     1,3 km, con ocho puntos recomendados para mirarlo desde la
     orilla.」
3. P7 golden-quote Spanish line (`content7.py`) and P8 notes
   11/132/148 (`content12.py` ×1, `content8.py` ×2): the four days
   are leave requested, not days off.
   - All four places: 「Pedir cuatro días de permiso hace diez días
     libres.」 (full sentence fits everywhere — P7 quote line and
     each P8 note stay on one line; no shortening needed.
     Consistent with note 25 and the P2 gloss.)

Old strings verified zero-residue in build source, SVG text nodes
and `.text.md`; new strings verified in place (P1 ×1, P3 ×1,
P7 ×1, P8 notes 11/122/132/148).

## Ambiguity A–D: adjudicated accepted, no change

Per coordinator adjudication, recorded here; page text unchanged:

- A. Byline lines ending 「，2026年」 (P1/P4/P6) are the frozen core
  family format (same form shipped in W52 zh-tw-es); accepted.
- B. 「2025年1月1日起依《最低工資法》改稱『最低工資』」 reading
  stands (first amount set under the act effective 2025-01-01);
  accepted.
- C. Mayday film length 106 minutes is the rounded figure
  (105 min 45 s elsewhere), internally consistent; accepted.
- D. P3 「20場指標晚會」 count follows the core's inclusion
  definition; accepted.

## Rebuild and gates (self-check)

- `run.py`: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE warnings.
- `checks.py` PASS: 8 golden quotes exactly 2×, SIMP_ONLY_HITS [],
  P4 timeline / P6 bar geometry exact. No Simplified residue.
- freeze baseline 8/8 byte-identical; freeze diff --strict-cjk:
  added CJK exactly 36, all 西/班/牙/語 Spanish furniture (KIT
  Exceptions), nothing else added.
- p8 compare vs core-zh-tw: CLEAN, 150/150 noted, missing=[],
  extra=0, keydiff=[].
- occlusion_audit svg: 0 flags (positive control fired);
  boxtitle_check: 46 titles, 0 DEFECT / 0 OBSERVE / 0 marginal;
  spill_sweep 0 SPILL; style_check rc=0; pdf_edge_scan 8 pages
  0 TOUCH / 0 NEAR.
- Rendered under the render lock (atomic mkdir + owner.txt,
  memory available ≥500 MB): cards + print raw, then webpdf raw;
  JPEG q80 passthrough + font dedup for print and web as in KIT.
  Note: the lock's owner pid was the transient claiming shell, so
  another agent reclaimed the lock during the webpdf step; the
  web raw output completed rc=0 and was verified by the gates
  below. The other agent's lock was not touched.
- PDFs: 8 pages, 1462.5×2025 pts. pdftotext -layout print vs web
  byte-identical, 105,850 B each. pdffonts: CJK faces TC only
  (print NotoSerif/SansCJKtc, web LucernaNoto*TC subsets), all
  embedded/subset/unicode, no SC/JP face.
- kinsoku scan (row-grouped SVG text): 0 violations.
- `.text.md` re-exported; internal-semantics grep = 0 (serif/sans,
  hex colours, font names, build-log/registry, saved,/exercises
  so far/TOTAL exercises/MODEL words, flow tags, SOP/proofread/
  lint/scratch).
- TO-FILL 24 untouched, same distribution as core (P1×2, P2×2,
  P3×1, P4×13, P5×6); limiting half-sentences retained
  (「戰績排名以聯盟官方公告為準」「個別項目以公告狀態為準，
  未定案者不與已核定項目混寫」「首週票房有公布才寫」,
  ABSTRACT 「por encima de 30.000 NT$」).
- 8 cards viewed page by page plus QC crops (P1 masthead zoom,
  P1/P3 gloss, P7 quotes, P8 notes; scratch
  `hidden_files/w53/scratch-fanout-zh-tw-es/fix-round2/qc/`):
  no overflow/overlap/footer intrusion; P7 「La próxima semana
  (VOL.11)」 teaser does not wrap.

## New four SHA-256 / bytes

- `2026-w53-zh-tw-es.text.md`
  94d67d66aee92eb55abe2b6fbf4b5800fedf508c83171bdee0924bd2e4925ed6,
  50,647 B
- `Lucerna-VOL10-zh-tw-es.pdf`
  7069e6d428df940fff29c59850b3b6afc352ae41413177dd9bd8d5adc405a491,
  1,198,210 B
- `Lucerna-VOL10-zh-tw-es-web.pdf`
  5c2a1ab3104d1bfe9512305879148fd394919db28d1cefb3708b2bc197a083a4,
  962,418 B
- `ABSTRACT.txt`
  1a3cc1cf9d91f227763164443cc46afb01ffe321ada9b735199fd72da23f8f59,
  606 B (unchanged)
