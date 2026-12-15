NOT FINAL — W52 zh-tw-nl (VOL.9) independent proofread round 2

Independent proofreader, fresh/sceptical pass. Read SOP.md
(/home/hatch/workspace/weekly-direct/SOP.md), weekly-git AGENTS.md and
brief-proofreader.md in full. No source modified; this report is the only
file written. No insert/commit/push.

## Findings (3 items, all Dutch explanation layer)

1. P8 answer note 15 — Dutch spelling error.
   Printed: `15. B — Cadeuabudgetten: 200 tot 1.000.`
   Should be: `Cadeaubudgetten` (cadeau + budgetten). The transposed
   `Cadeua-` is not a Dutch word; cf. sibling edition spelling
   `cadeaubudget` (2026-w52-es-nl) and this edition's own correct
   `cadeauruil / cadeaukaarten / Cadeaus` elsewhere.

2. P8 answer note 106 — non-existent Dutch verb form.
   Printed: `106. B — Brug vier dagen voor tien dagen vrij.`
   `Brug` is the noun "bridge" (plural `bruggen`); the verb is
   `overbruggen`, imperative `Overbrug`. Should be e.g.
   `Overbrug vier dagen voor tien dagen vrij.` or
   `Neem vier dagen verlof voor tien dagen vrij.`
   Core stem: 請四天假連放十天，叫什麼？(拼假).

3. Same 拼假 construction, object misassigned (3 locations):
   - P6 gloss: `Wie verlof overbrugt, krijgt twee boekingsgolven: …`
   - P6 Drie vragen: `Verlof overbruggen of niet?`
   - P8 answer note 26: `Verlof overbruggen: 28–31 dec., tien dagen vrij.`
   One overbrugt a period/gap *with* leave; `verlof` itself is not the
   thing bridged. Should be e.g. `Wie de periode met verlof overbrugt, …`
   / `Met verlof overbruggen of niet?` / `Met verlof overbruggen: …`.
   Fix together with item 2 so the 拼假 wording is consistent.

No other findings. In particular the dispatch trap list was verified
string-by-string against the Traditional Chinese core and is clean:
Hong Kong 25 + 27 Dec (Kerstmis + eerste zondag na Kerstmis) distinct
from Taiwan 連假; 連假 = drie vrije dagen achter elkaar / vrije dagen
(never feestdagen for 26–27 Dec); Taiwanse dollars (no NT$/bare dollars
in the Dutch layer; HK$ 1.280 kept); Nationaal Paleismuseum with
exhibitions closing (`Expo's … sluiten 27 dec.`), not the museum;
八強 = acht jongensteams door; HBL girls sluiten af 27 dec. (not
finale); answer 66 full scope (eerste Japanse soloartiest met een
soloconcert in de Taipei Dome); 加班車 = extra treinen, New Year 28 =
extra treinen na de aftelling; 台鐵 = conventionele spoorwegen (van
Taiwan) incl. chart line and answer 83 `Nieuwjaarsbalk van de
conventionele spoorwegen`; 公眾假期 = officiële feestdag; 自由座 =
niet-genummerde stoel(en), geen reservering nodig; answer notes not
weakened (26 nov. om 00.00 uur; dalen tot 14 graden; normaal tot
warmer; 907 treinen in vijf dagen; uiterlijk 23/22 dec. om 17.00 uur
both carriers); 聖誕大餐 = feestmaal / kerstavonddiner; 《沙丘：第三部》
Taiwan Shaqiu, derde deel vs Hongkong Shaqiu Hanzhan, derde hoofdstuk;
福袋 = gelukszakken; full marathon max. 9.000 / 6.30 uur vs half
19.000 / 7.00 uur distinguished; P7 column heads vs core: A2
`Vrije dagen`, B1 `Reis, examen` (booking + exams, 訂票考試的話),
B2 `Twee woordlijsten`. ABSTRACT Dutch, one line, Hongkong holidays
25 + 27 as above.

## SHA re-verification (all match dispatch/KIT)

Edition:
- text 36200d96b888b62daedd5740445bea5cd3fdec69f16b3e89695590acecbe939a
  51,506 B
- print d73da5585fc05c6065d1b5040e0e6b203f8baf8b74e2176210ae3e6ad66f9796
  1,139,664 B
- web cd13d3ef5333900d89c79271dcd02e7d1c3ba039bdb12016baa4de5339046930
  907,778 B
- ABSTRACT 0dd0f8833d957485e843904d2a607f7312b94f4839993febdf04b84313c93e17
  603 B

Core core-zh-tw (unchanged):
- text be28c8dc4596a3412e03df35425f41dc463ae6da2ed066b642bb7ad84aa04bfd
- print 392ed9bb524eb504343fc4d2444dde40cdd8f16d8b808803e1b5ac85123a972e
- web cbd344583b63339ca6161135b6f9509e621d974ad22d7da819d8043da1959114
- ABSTRACT b866c129fa7e759ab4df7d6e1f92310315d0a19b48df18d5ce6d3960632f9c04

## Mechanical gates re-run by proofreader

- occlusion_audit svg: 0 flags (positive control fired).
- boxtitle_check: 46 titles, 609 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- spill_sweep: 0 SPILL (158 OBSERVE, neighbouring column/box text).
- p8.py compare vs core: CLEAN, 150/150 noted both sides, missing=[],
  extra=0, uncertain=[], keydiff=[] — printed keys identical to core,
  150 exercises.
- freeze.py diff --strict-cjk: rc=1 adjudicated — added CJK only
  荷蘭語 (badge + footer, 27 multiset); no new target-language text.
  (Added Latin strings measured 471; KIT says 472 — count-only
  discrepancy in KIT, no product text affected.)
- pdftotext -layout: print 113,457 B, web 113,458 B; differ only by one
  masthead centering space. Web PDF has a real text layer.
- pdffonts: TC face only (NotoSerifCJKtc / NotoSansCJKtc print,
  LucernaNoto*TC web; no SC/JP face), Latin Newsreader.
- TO-FILL 19 in SVG (P2x2, P3x1, P4x13, P5x3), same as core, verbatim
  in web PDF; none filled or invented.
- Dates/weekdays checked with date -d (20 Dec Sun … 27 Dec Sun,
  1 Jan 2027 Fri, 3 Jan Sun) — all consistent with the paper.
- All 8 cards viewed in full: no overflow, overlap, footer intrusion,
  broken Dutch wraps or caption/image mismatch.

Verdict: NOT FINAL — fix items 1–3 above, re-render, then a fresh full
independent round is required. Everything else in this round was clean.
