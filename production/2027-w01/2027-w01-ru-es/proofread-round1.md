# Proofread round 1 — builder self-check (2027-w01-ru-es, VOL.11)

Not independent, does not certify FINAL. Independent proofread still
required (SOP §8).

## Scope
- SOP, fan-out brief, core KIT, W53 ru-es KIT, trend-ru.md read in full.
- Core FINAL verdict + four SHA re-verified before copying.
- Full read of the Spanish explanation layer in
  `2027-w01-ru-es.text.md` (922 lines, 310 blocks): gloss boxes,
  bridges, bylines, captions, word lists, clinic explanations,
  golden glosses, ABSTRACT. Russian core layer untouched (source
  diff vs core is explanation/furniture lines only).
- All 150 registry notes checked against keys (dump_reg.py):
  dates in Spanish form, verb-form arrows, definition notes match
  the keyed word; match-set notes keep the correct letter
  (25–28, 39–42, 57–60, 75–78, 141–144 verified against the
  printed a–d options on the cards). Numbering continuous 1–150;
  by page 10/18/18/18/18/18/12/38, by level A2 41 / B1 84 / B2 25.
  Model essay 81 words.
- Weekdays verified with `date -d` Europe/Moscow: 2027-01-04 Mon …
  01-07 Thu (Рождество), 01-09 Sat, 01-10 Sun, 01-11 Mon, 01-14 Thu;
  all weekday mentions agree. Arithmetic: 28 935 − 27 093 = 1 842;
  January 15 workdays + 16 days off = 31.
- All 8 cards viewed in full: no overflow, overlap or footer
  intrusion; three photos match their Spanish captions and credits.

## Defects found and fixed
1. P1 word-box note «No los confundas: Святки son los días después
   de Navidad.» wrapped to a second line crossing the rule below
   (occlusion LINEX). Shortened to «Ojo: Святки, los días tras la
   Navidad.» (one line); map_entries.py amended to match; run.py
   and occlusion re-run: 0 flags. Final render after the fix.

## Mechanical gates (final build)
- run.py TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE.
- check_core.py golden 8 ×2, BAD 0, gloss fails 0, orphan [], collisions 0.
- occlusion_audit.py 0 flags; boxtitle_check.py 0 DEFECT/OBSERVE/marginal;
  spill_sweep.py 0 SPILL.
- p8.py compare CLEAN (150/150 both, keydiff []).
- freeze.py baseline 8/8 byte-identical; diff added CJK only
  U+3000 ×47, added Latin 465 strings (Spanish layer).
- pdftotext print = web byte-identical (61,892 B); render diff
  web raw vs flate q80 max 0.000363 ≤ 0.0005.
- Seam scans: pattern 0/0/0/0; geometry 46 seams, min gap
  2.340 pt, 0 collapsed, print = web.
- TO-FILL ×6 verbatim; Пояснение 0; internal-semantics grep 0 hits.

## Conclusion
Self-check clean after the one fix. Ready for independent
proofread; not FINAL.
