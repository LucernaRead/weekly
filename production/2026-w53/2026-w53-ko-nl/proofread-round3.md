FINAL

# Proofread round 3 (independent re-proof) — 2026-w53-ko-nl, VOL.10

Fresh skeptical full round per `brief-proofreader.md`: SOP read in full;
edition WEEKLY-KIT + ABSTRACT + proofread-round1 + proofread-round2 +
FIX-LOG and core-ko WEEKLY-KIT read. All visible text read page by page
(text.md in full + PDF text layer incl. all 150 P8 answer notes + 8
rendered cards viewed 8/8); Dutch explanation layer checked line by
line against the Korean core; all 150 answers re-derived against
stems/articles/chart; dates/weekdays re-checked with `date -d`
Asia/Seoul; mechanical gates re-run by me (scratch:
`hidden_files/w53/scratch-reproof-ko-nl/`). No file modified except
this report; no git/insert/index.json/publish. Zero findings. The 14
by-design TO-FILL bridges are printed as in the core and do not make
the verdict NOT FINAL.

## Round-2 fixes confirmed on the page (7/7)

1. Answer note 89: `Premie nationaal pensioen: 10 procent` (P8 card +
   PDF text); old `Premie nationale pensioen` absent.
2. Answer note 80: `Woordvolgorde: onderwerp + per persoon +
   werkwoord`; old `bereik` slot label absent.
3. `livevertoning` nominalised ×4: notes 66/71
   `BTS-livevertoning, 29 dec. …`, 72 `Kaartje voor de
   livevertoning: 59.000 won`, 76 `Livevertoning, 20.45 uur`;
   `live kijken` absent from the PDF text.
4. `op de laatste drie avonden` ×2: ABSTRACT.txt and answer note 31
   `Zes grote shows op de laatste drie avonden`; old `in de laatste
   drie avonden` absent.
5. P5 gloss: `띠 dierenriem · 입춘 lentebegin · 전망 vooruitzicht ·
   제시하다 presenteren` (card + text; shortened forms as recorded in
   FIX-LOG, gloss fits its box, no overflow).
6. P3 gloss: `생방송 live-uitzending · 진행 presentatie · 편성표
   uitzendschema` (card + text, fits, no overflow).
7. P7 disclosure: `Let op: er waren nog geen echte brieven of beste
   teksten van pagina 8 binnengekomen, dus het voorbeeld blijft
   staan, tot VOL.11.` — no `deadline` framing (the one remaining
   `deadline` in the issue is the P5 gloss `마감 de deadline` for the
   Golden Disc voting deadline, legitimate reader-facing Dutch).

## Four SHA (recomputed by me, match dispatch/KIT exactly)

Edition: text 41,047 B
`9d0f0c2f3034763f7a242b73dd3df50b2d59ce5c9fdc8b4ed543f22863cbf606`;
print 653,379 B
`9ab6ecf557ede4f1fd7f9654f10cc446457e4613323fe3d74fd336c7bd15e1e7`;
web 1,228,356 B
`ba861201952f9d150029689b32ffaca86d0e48a2df2dd8b626915a1e1639e683`;
ABSTRACT 664 B
`a184600054bbf0cd0460b547c72ddd2c5e1df66ddead586f0223b232ce571c26`.
Core-ko: text 40,171 B
`6ee08fe7d62c35ad77ddd6a69b4185527940c48c894ae0b77aa03a5eee18ff54`;
print 790,098 B
`6f74232f6a40a259f2ed7e39e80bcb2229153a43d6da9ed774e4cddc6c2bfade`;
web 1,538,824 B
`a16e7957f5c6e0576fabd6e87054134ed94ec2f77a062d3d96c350361e5b5596`;
ABSTRACT 348 B
`c8322f52cd1fca4cc66a6b6c632c7efc97225c8ebd1298ac1d65b9cf13c9f846`.

## Mechanical gates (self-run, shared tools)

- freeze.py diff core→edition rc=0: added CJK = 5 (날·에·기·번·전, all
  Korean particles quoted in Dutch P7 clinic/pattern notes,
  adjudicated explanation-layer); 484 added Latin strings, all Dutch
  explanation/furniture; removed strings all Chinese
  explanation/furniture. Korean target layer frozen outside the
  explanation layer; Han ideographs in text.md = 0, U+FFFD = 0.
- p8.py extract 150/150; compare **CLEAN**, missing=[],
  extra_count=0, uncertain=[], keydiff=[137, 138, 139] (Dutch
  translation keys only; Q140 stem NL→KO with Korean key as in core).
- occlusion_audit.py: selftest fired (6 planted classes), 0 flags,
  NEW vs core 0. boxtitle_check.py: 77 titles, 1017 body lines,
  0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep.py: 53 boxes,
  0 SPILL (390 OBSERVE, adjudicated non-spill). style_check.py rc=0:
  8 pages, P8 min font 9.98pt, paper #fbfaf6, badges 138
  (A2 44 / B1 70 / B2 24), no mismatches. pdf_edge_scan.py rc=0:
  8 pages, 0 TOUCH, 0 NEAR.
- check_core.py / check_gloss.py: gloss fails 0 (every glossed word
  occurs in its article body), P7 phrases 8/8 verbatim, orphan
  issues 0.
- pdftotext print = web byte-identical, 52,583 B each (>0); both
  PDFs 8 pages, 1462.5×2025 pt. pdffonts print+web: Newsreader +
  Noto Serif/Sans CJK **KR** + UnifrakturMaguntia only — no SC face.
- Furniture vs `tables.py furniture nl --target ko --week 2026-w53`:
  badge `TEKSTEN IN HET KOREAANS　UITLEG IN HET NEDERLANDS — DE
  EDITIE VOOR NEDERLANDSTALIGE LEZERS` verbatim on P1 (SVG text nodes
  split at the U+3000, concatenation exact; clear of the moth on the
  card); footer `Lucerna　KOREAANS WEEKBLAD VOL.10　TEKSTEN IN HET
  KOREAANS　UITLEG IN HET NEDERLANDS` 8/8; `Pagina {n} van 8` 8/8;
  gloss prefix `Uitleg — ` throughout P1–P6.

## Content checks (full, no sampling)

- Dutch prose clean page by page: de/het correct wherever an article
  is printed; verb-final subordinate clauses and separable verbs
  correct (`Stray Kids treden op 1 januari op`, `worden die avond
  live bekendgemaakt`, `komt de eerste zon … op` in ABSTRACT);
  prepositions op donderdagavond / op de laatste drie avonden /
  vanaf / tot en met correct; Dutch time `7.31 uur`/`20.50 uur`,
  decimal comma `48,6`/`20,1`, thousands dot `10.700`/`28.000`/
  `210.000` consistent in the Dutch layer (Korean-format keys frozen
  as core). Q137–139 keys and Q140 stem correct Dutch. ABSTRACT is a
  Dutch single line, no ASCII double quotes, facts all from this
  issue, A2–B2 and 150 exercises stated.
- Answers 1–150 re-derived: numbering continuous, page groups and
  level badges agree with stems; arithmetic rechecked (wage
  10.700−10.320=380, +3,68%≈3,7%; monthly 10.700×209=2.236.300;
  chart 210.000−115.000=95.000, three places 430.000; crowd period
  24 Dec–3 Jan = 11 days; flu 54,1→48,6, 65+ 19,3→20,1; pension own
  share 5 of 10 procent). No key contradicts its stem/article/chart.
- Dates/weekdays `date -d` Asia/Seoul: 2026-12-24 Thu, 12-25 Fri,
  12-26 Sat, 12-28 Mon, 12-29 Tue, 12-30 Wed, 12-31 Thu,
  2027-01-01 Fri, 01-02 Sat, 01-03 Sun, 01-09 Sat, 01-10 Sun,
  01-15 Fri, 01-19 Tue, 02-04 Thu, 02-07 Sun — Dutch layer agrees
  throughout (31 december donderdag, 1 januari vrijdag, 7 februari
  Koreaans nieuwjaar, 4 februari lentebegin).
- TO-FILL: 14 markers, one-to-one and same order/dates as core
  (31,31,29,31,30,31,31,25,26 Dec; 31 Dec; 1 Jan; 29,31 Dec;
  24 Dec), none pre-written; Dutch layer adds no result, time or
  figure beyond the core.
- Cards p1–p8 viewed in full: no overflow, overlap, footer intrusion
  or tofu; Korean glyphs KR throughout, no SC-shaped glyphs; 6
  printed photos match captions/credits (sunrise/DDP/concert/
  basketball/rink/ski, 자료 사진); P1 badge clear of moth, shortened
  box titles (Cijfers/Zonsopgang/Middernacht) fit their boxes; the
  seven round-2 fixes all visible in place.
- Reader-facing text carries no internal semantics (no SOP/proofread/
  lint/scratch/cover wording) except the by-design TO-FILL bridges
  and VOL. numbering.

## Retained as-is (with reason, not findings)

- Article-less terse glosses on P2–P6 (e.g. `풍습 gebruik`,
  `공연 voorstelling`, `최저임금 minimumloon`, `띠 dierenriem`,
  `입춘 lentebegin`): dictionary-style headwords, documented
  space-forced shortening; not incorrect Dutch, and every article
  that *is* printed is correct.
- `Seoel` (Dutch exonym) vs `Seoul Samsung` (team name as in core);
  `28.000 vuurpijlen` for fireworks shells; `vermoedelijke
  patiënten` for 의사환자; `Welk podium … zien` for 보고 싶은 무대
  (literal 무대); P7 quote page refs `(1면)` etc. and P1 톱 뉴스
  tight under the band (inherited core geometry).

## Verdict

FINAL — one full independent round, zero findings. Round-2's seven
Dutch-layer fixes are all on the page; Korean core layer frozen,
keys clean except the sanctioned 137–139, TO-FILL set equal and in
order, all mechanical gates green, four SHA match dispatch/KIT.
