# FIX-LOG — W52 zh-tw-nl round-2 fix (2026-12-15)

Takeover after previous fixer was killed by restart drain. State found:
source fixes already applied 2026-12-14 22:01 (content12/56/7), SVG
regenerated and text.md exported 22:04, but cards/PDFs were still the
pre-fix render (21:34-21:41) and KIT still carried old SHA + Latin 472.
Verified each item in source, completed the one gloss to the report's
exact wording, re-rendered and re-ran all gates. Core core-zh-tw
frozen, four SHA re-verified unchanged. TO-FILL 19 unchanged. 150
exercises. No insert/commit/push. Not FINAL: fresh independent round
required.

## Fixes (count-verified, each exactly 1x in source)

1. P8 note 15 (content12.py): `Cadeuabudgetten` -> `Cadeaubudgetten:
   200 tot 1.000.` Same-class sweep: all cadeau* forms now correct
   (cadeauruil, cadeaukaarten, Cadeaus, cadeaus); `Cadeua-` count 0.
2. P8 note 106 (content7.py): `Brug vier dagen voor tien dagen vrij.`
   -> `Neem vier dagen verlof voor tien dagen vrij.` (report's
   alternative). `Brug vier` count 0; no bare brug verb remains.
3. overbruggen object x3:
   - P6 gloss (content56.py): `Wie verlof overbrugt, ...` ->
     `Wie de periode met verlof overbrugt, krijgt twee
     boekingsgolven: heen met Kerst, terug met Nieuwjaar.`
     (previous fixer had `Wie met verlof overbrugt`; completed to
     report wording, 1x.)
   - P6 Drie vragen (content56.py): `Verlof overbruggen of niet?`
     -> `Met verlof overbruggen of niet?`
   - P8 note 26 (content12.py): `Verlof overbruggen: 28-31 dec., ...`
     -> `Met verlof overbruggen: 28-31 dec., tien dagen vrij.`
   `Verlof overbruggen` / `Wie verlof overbrugt` counts 0.
4. KIT Latin-string count 472 -> 471, measured by freeze.py diff
   (TOTAL added Latin strings: 471). No product text affected.

## Rebuild / gates (2026-12-15)

- run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE warnings.
- checks.py PASS (SIMP_ONLY_HITS [], chart dots/bars exact).
- occlusion_audit.py svg (real run, positive control fired): 0 flags.
- boxtitle_check: 46 titles, 609 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- spill_sweep: 0 SPILL (158 OBSERVE).
- p8.py compare vs core: CLEAN, 150/150 both sides, missing=[],
  extra=0, uncertain=[], keydiff=[].
- freeze.py diff --strict-cjk rc=1 adjudicated: added CJK only
  (badge+footer, 27 multiset); added Latin 471.
- Render lock claimed atomically (owner.txt) at avail 1075 MB
  2026-12-15T01:49Z after tight polling; only own lock released.
  render.py (8 cards + print raw 7,970,955 B) + webpdf.py
  (web raw 2,147,421 B) under lock; flate_to_jpeg q80 + font_dedup
  outside lock for print and web.
- Render diff raw->final (100 dpi, mean abs/255): print max
  0.000045, web max 0.000205; both <=0.0005 at q80, no q85 needed.
- pdftotext -layout: raw->final byte-identical both PDFs;
  print 113,499 B vs web 113,500 B, differ only by one masthead
  centering space. Web PDF has real text layer. TO-FILL 19 in
  print, web and text.md.
- pdffonts: TC face only (NotoSerifCJKtc / NotoSansCJKtc print,
  LucernaNoto*TC web; no SC/JP face), Latin Newsreader.
- All 8 cards viewed in full after re-render: no overflow, overlap,
  footer intrusion or broken Dutch wraps; P6 gloss/Drie vragen and
  P8 notes 15/26/106 read correctly on the page.

## New four SHA

- text `0909549025e8c1879d8e32e1499c7943ed2143a75cf924665fa1c3a666613106` 51,536 B
- print `e42c6e42e6620088564b388f71ed519a944359d881734ac241649b010f740737` 1,139,761 B
- web `4ec26b1a3b2671f24b8802024b88ca9dd272b29fbdf363a8746273f2ebbd0392` 907,870 B
- ABSTRACT `0dd0f8833d957485e843904d2a607f7312b94f4839993febdf04b84313c93e17` 603 B (unchanged)
