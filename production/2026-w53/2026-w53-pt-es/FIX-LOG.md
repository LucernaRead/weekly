# FIX-LOG — 2026-w53-pt-es, independent round 2 (1 problem)

2026-12-22. Fix only + self-check; no insert/commit/push, index.json untouched.

## Problem

P1 masthead top line (y=92): centred pairing string
`CADA SEMANA EN PORTUGUÉS　TEXTOS EN PORTUGUÉS, EXPLICACIONES EN ESPAÑOL`
ran past x=1347.2 where the date string starts on the same baseline;
`ESPAÑOL` / `28 DE DICIEMBRE` overprinted (occlusion audit missed the
text–text collision).

## Fix

Preferred adjudication applied: dropped the redundant segment from the
top line in `content12.py` — top line is now just
`CADA SEMANA EN PORTUGUÉS` (centred, 17px, spacing 1.7 unchanged).
The badge line directly under the masthead still carries the full
pairing `TEXTOS EN PORTUGUÉS　EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA
LOS LECTORES HISPANOHABLANTES`, and the footer pairing is unchanged on
all 8 pages. No other content touched; p2–p8 SVG hashes identical to
pre-fix, only p1 changed.

Rebuilt (`run.py`, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE),
re-exported `2026-w53-pt-es.text.md` (top line updated), re-rendered
print + web + cards under the shared render lock (atomic mkdir
`tools/render.lock.d`, owner.txt verified own `w53-fix-pt-es`,
1,142 MB available ≥ 500 MB, claimed attempt 1645, released by owner;
render/webpdf/flate_to_jpeg q80 ×2 all rc 0).

## New four SHA / bytes

- text `2026-w53-pt-es.text.md` 52,301 B ·
  `2a600f75e11c545cc7bbdeab7675b1da3f82b486f2933a975145320bd24deab1`
- print `A-Lucerna-VOL10.pdf` 881,772 B ·
  `5d42db8f30dbccd84fc6c43f37acdc5385933c84551c387adfb636c53dfe50ca`
- web `2026-w53-pt-es.web.pdf` 383,349 B ·
  `b151411fedd920a4b6fc331390a9a6f2aa78a7382df72dbf6f0ddf511a37a7a2`
- ABSTRACT `ABSTRACT.txt` 532 B (unchanged) ·
  `035cb91c82a2fa34cb1e0e59eea7dd2089d51576eb9341f0842ba52fc2cee853`

KIT updated with the new SHAs/bytes, head-line spec, freeze numbers,
p1 SVG hash `ae6c97bdd061c26dc843ec98ef0fff937d3f8170b5f352d1568a981e47650d18`.

## Self-check (all green)

- Visual: P1 top enlarged crop (`qc/qc-p1-top.png`, `qc/qc-p1-topline.png`
  in scratch-fix-pt-es) — top line now reads
  `VOL. 10 DÉCIMA EDICIÓN` · `CADA SEMANA EN PORTUGUÉS` ·
  `28 DE DICIEMBRE DE 2026 AL 3 DE ENERO DE 2027` with clear gaps, no
  collision; badge pairing fully legible. All 8 cards viewed
  (`qc/qc-contact.png`): no overflow/overlap/footer intrusion.
- `freeze.py baseline`: 8/8 byte-identical. `freeze.py diff` vs core-pt:
  p1 +27/−25 (was +29/−25), p2 +30/−31, p3 +35/−35, p4 +27/−28,
  p5 +33/−34, p6 +24/−24, p7 +38/−39, p8 +180/−174; added CJK =
  1 × U+3000 only (was 2).
- `p8.py extract`: noted 150/150. `compare`: CLEAN
  (missing=[], extra=0, uncertain=[], keydiff=[]).
- `occlusion_audit.py`: 0 flags (selftest OK; core 0, NEW vs core 0).
- `boxtitle_check.py`: 20 titles, 0 DEFECT / 0 OBSERVE / 0 marginal.
- `spill_sweep.py`: 31 boxes, 0 SPILL, 61 OBSERVE.
- three-way / text.md grep: TO-FILL SVG 14 = core = text.md 14;
  internal-semantics grep 0 (serif/sans/hex/font names/FLOW OVERFLOW/
  font-family); `TEXTOS EN PORTUGUÉS` ×1 in text.md (badge line),
  `EXPLICACIONES EN ESPAÑOL` ×9 (badge + 8 footers); qualifiers present,
  `billón` 0; frozen-position changes = the 3 known
  `futuro del subjuntivo` grammar-name notes only.
- Text layer: print vs web `pdftotext` 53,344 B each, byte-identical
  (plain and `-layout`, 111,009 B each); both 8 pp, 1462.5×2025 pt.

Not final — awaits a further independent proofreading round.
