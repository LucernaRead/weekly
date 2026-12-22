# FIX-LOG — 2026-w53-ko-ru, after independent proofread round 2

2026-12-21. Round 2 verdict NOT FINAL: 4 Russian-layer problems + 2 minor
(`proofread-round2.md`). All six fixed with the proofreader's suggested
wording; Korean core text untouched. Build-source edits via count-asserted
Python replace (`scratch-fix-ko-ru/fix.py`, 8 replacements, each count=1,
two-phase verify-then-write). No git/insert/publish. A fresh full
independent proofreading round is required before FINAL.

## Fixes
1. P7 «Строки недели (дословно)» + P8 Q138 key:
   «Дом ттоккука — лунный Новый год.» →
   «Настоящее место ттоккука — лунный Новый год.» (content7.py, content8.py)
2. P7 quote + P8 Q126 note:
   «Записи у каждого свои» → «Способ ведения записей у каждого свой»
   (content7.py with final period, content8.py note without)
3. P7 pattern note: «…«перед тем как», действие первым.» →
   «…«перед тем как»; первым выполняется действие.» (content7.py)
4. P2 gloss: «평년 средний год» → «평년 обычный год» (content12.py)
5. Minor P7 quote: «Главный приз объявят в прямом эфире в тот вечер.» →
   «Результаты главного приза объявят в прямом эфире в тот вечер.»
   (restores 결과; single line in the 873px quote column) (content7.py)
6. Minor P2 gloss: «떡국 суп,» → «떡국 суп ттоккук,» (content12.py)

## Rebuild
run.py TOTAL 150 zero warnings (P2 feature 1529/1540, P7 col3 1794.88,
teaser 2536.88, P8 keys 2502/2540) → dump_reg → textmd (562 items) →
render lock (own lock, MemAvailable 1072MB, released) cards + print-raw +
webpdf web-raw → flate_to_jpeg q80 + font_dedup (print), flate_to_jpeg q80
(web). Scratch: `scratch-fix-ko-ru/` (logs, reg.json, qc/ crops).

## New four SHA
- text.md 42,689 B
  `db77f709f4526762bffc52c0b553c63114b39fa2ced43d871a6f48853b877dce`
- print PDF 826,851 B
  `1316f5612fb5a7b2947a1353a240dea1e82ecfc99aece3739856d87c913f414e`
- web PDF 1,402,361 B
  `93d2880c5130ca2f128251398cd4606ec1bf059f2f86414886166406a36a9a65`
- ABSTRACT.txt 856 B (unchanged)
  `0c8b3ccd30d598054fee8286579b3ee69a9c4ed5e80d31988d3e5a364e754020`

## Gates re-run (all green)
- run.py rc 0, zero warnings, TOTAL 150 (A2 50/B1 73/B2 27).
- freeze.py baseline 8/8 byte-identical, core SVGs unchanged;
  freeze.py diff added CJK = 5, all P7 (날/에/기/번/전 in Russian notes).
- p8.py compare CLEAN, 150/150 noted, missing=[], extra=0,
  keydiff=[137, 138, 139] (Q138 key reworded, still a translation key).
- occlusion_audit 0 flags (selftest fired); boxtitle 77 titles / 1009
  body lines 0 DEFECT / 0 OBSERVE / 0 marginal; spill 53 boxes 0 SPILL
  (392 OBSERVE); style_check 8 pp, min font P1–P4/P7 11.62pt, P5–P6
  12.75pt, P8 9.98pt, badges 138 no mismatches; pdf_edge_scan 0 TOUCH
  0 NEAR; check_core gloss fails 0, P7 quotes 8/8 verbatim, orphan 0;
  check_gloss gloss fails 0.
- pdftotext print = web byte-identical 57,071 B; raw vs slimmed text
  byte-identical both; raster raw-vs-slim 100dpi print max 0.000081,
  web max 0.000289 (≤0.0005); pdffonts KR only, no SC face; Han 0,
  U+FFFD 0; leakage scan 0; TO-FILL exactly 14, unchanged.
- 150 answers: registry vs pre-fix registry differs in exactly 2 entries
  (Q126 note, Q138 key — the adjudicated fixes); all other keys/notes
  byte-identical. P8 last answer baseline 1888.63 pt (unchanged).
- Visual: all 8 cards viewed; P2 both fixed glosses sit inside their
  19px boxes (3 lines each, no overflow); P7 quotes single-line, pattern
  note 2 lines inside its box; P8 Q126 note single line, Q138 key wraps
  cleanly, answers clear of the footer. QC crops in scratch qc/.
