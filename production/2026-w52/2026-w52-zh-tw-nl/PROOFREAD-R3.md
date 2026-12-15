FINAL — W52 zh-tw-nl (VOL.9) independent proofread round 3 (post-fix full round)

Independent proofreader, fresh/sceptical pass on the rendered product
(8 cards + print/web PDF). Read SOP.md
(/home/hatch/workspace/weekly-direct/SOP.md), weekly-git AGENTS.md,
brief-proofreader.md, core WEEKLY-KIT.md, edition WEEKLY-KIT.md,
FIX-LOG.md and round-1/round-2 reports in full. No build file modified;
this report is the only file written. No insert/commit/push.

## Verdict: FINAL — zero findings in this full round

- Traditional Chinese body frozen verbatim vs core-zh-tw: freeze diff
  added CJK only 荷蘭語 (badge+footer, 27 multiset), no new
  target-language text. Family points verified on the page: 冬至湯圓，
  Taiwan/Hong Kong 25–27 Dec. break with Hong Kong holidays 25 + 27
  (Kerstmis + eerste zondag na Kerstmis) distinct from Taiwan
  Dag van de Grondwet, Christmasland sluit 27 dec. (45 dagen,
  4,8 miljoen bezoeken tot en met 4 dec.), 連假 = drie vrije dagen
  achter elkaar / vrije dagen (never feestdagen for 26–27 Dec.),
  Taiwanse dollars (no NT$/bare dollars in the Dutch layer; HK$ 1.280
  kept), 八強 = acht jongensteams door, HBL girls sluiten af 27 dec.
  (not finale), Nationaal Paleismuseum with exhibitions closing,
  conventionele spoorwegen (van Taiwan), hogesnelheidstrein (never
  TGV), niet-genummerde stoel(en) / geen reservering nodig,
  feestmaal / kerstavonddiner, Dune Taiwan/Hongkong title contrast,
  gelukszakken, marathon full (max. 9.000, 6.30 uur) vs half
  (19.000, 7.00 uur).
- Dutch explanation layer read sentence by sentence against the core:
  qualifiers/modals kept (kan … dalen tot rond 14 graden, meer dan
  22 meter, ongeveer, maximaal, normaal tot warmer), inclusive
  deadlines with both carriers (uiterlijk op 23 dec. om 17.00 uur
  T-Cat, uiterlijk op 22 dec. om 17.00 uur 7-ELEVEN, aankomst
  uiterlijk op 24 dec.; van 25 dec. tot en met 3 jan.; t/m 27 dec.),
  person/tense consistent (past results past, scheduled events
  present), Dutch number/time format (9.000, 28.000, 4,8 miljoen,
  356.738 km, 1.280, 6.30/9.28/17.00/00.00/1.30 uur), golden quotes
  (8, blz. refs correct), En jij? boxes and VOL.10 preview checked
  against core. P7 heads: A2 Vrije dagen, B1 Reis, examen (covers
  訂票 + 考試）, B2 Twee woordlijsten.
- Round-2 fixes re-verified on the rendered page: P8 note 15
  `Cadeaubudgetten: 200 tot 1.000.`; P8 note 106
  `Neem vier dagen verlof voor tien dagen vrij.`; overbruggen object
  at all three sites (`Wie de periode met verlof overbrugt, …` P6
  gloss, `Met verlof overbruggen of niet?` P6 Drie vragen,
  `Met verlof overbruggen: 28–31 dec., …` P8 note 26); old forms
  count 0 in print text. KIT Latin-string count 471 measured by
  freeze diff (TOTAL added Latin strings: 471).
- 150 exercises, continuous; p8.py compare vs core CLEAN, 150/150
  noted both sides, missing=[], extra=0, uncertain=[], keydiff=[]
  (P8 note set identical to core). Answer arithmetic spot-recomputed
  (45 days 13 nov.–27 dec., 1.280−180=1.100, 111−82=29, 82+74=156,
  111+139=250, 1.800×2=3.600). Dates/weekdays checked with date -d
  Asia/Taipei (20 Dec. Sun … 27 Dec. Sun, 31 Dec. Thu, 1 Jan. Fri,
  3 Jan. Sun) — all consistent.

## Mechanical gates re-run by proofreader

- occlusion_audit svg: 0 flags (positive control fired).
- boxtitle_check: 46 titles, 609 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- spill_sweep: 0 SPILL (158 OBSERVE, neighbouring column/box text).
- freeze.py diff --strict-cjk rc=1 adjudicated: added CJK 27
  （荷蘭語 badge+footer only), added Latin 471 = Dutch layer.
- Right-edge ink (PyMuPDF char bboxes, print): max x1 1397.31 pt of
  1462.5 pt page width (65.19 pt right margin), no edge intrusion.
  CJK↔Latin junctions: 1,126 measured, min gap 0.30 pt, negative 0.
- pdffonts print+web: TC face only (NotoSerifCJKtc / NotoSansCJKtc
  print, LucernaNoto*TC web; no SC/JP face), Latin Newsreader.
- pdftotext -layout: print 113,499 B, web 113,500 B, differ only by
  one masthead centering space; web PDF has a real text layer.
  TO-FILL 19 in print, web and text.md (P2x2 2026-12-21, P3x1
  2026-12-27, P4x13 = 8x 2026-12-20 + 5x 2026-12-27, P5x3
  2026-12-26), verbatim, none filled or invented.
- ABSTRACT.txt: Dutch, one line, no ASCII double quotes, Hongkong
  holidays 25 + 27 as above. text.md H1
  `Lucerna — Weekblad in traditioneel Chinees, VOL.9`; box titles in
  Dutch (export-template English page headings retained, as siblings).
- All 8 cards viewed in full: no overflow, overlap, footer intrusion,
  broken Dutch wraps or caption/image mismatch (harbour.jpg is the
  c.1920 public-domain photo, caption says so).

## SHA re-verification (all match dispatch/KIT)

- text `0909549025e8c1879d8e32e1499c7943ed2143a75cf924665fa1c3a666613106` 51,536 B
- print `e42c6e42e6620088564b388f71ed519a944359d881734ac241649b010f740737` 1,139,761 B
- web `4ec26b1a3b2671f24b8802024b88ca9dd272b29fbdf363a8746273f2ebbd0392` 907,870 B
- ABSTRACT `0dd0f8833d957485e843904d2a607f7312b94f4839993febdf04b84313c93e17` 603 B

Core core-zh-tw unchanged (text be28c8dc…04bfd 49,446 B; print
392ed9bb…a972e 1,137,577 B; web cbd34458…59114 905,689 B; ABSTRACT
b866c129…9c04 465 B).

Verdict: FINAL — one full independent round, zero findings.
