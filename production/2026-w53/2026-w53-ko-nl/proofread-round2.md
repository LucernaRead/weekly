NOT FINAL

# Proofread round 2 (independent) — 2026-w53-ko-nl, VOL.10

Fresh skeptical full round per `brief-proofreader.md`: SOP read in full;
edition WEEKLY-KIT + ABSTRACT + proofread-round1 + SYNC-LOG and core-ko
WEEKLY-KIT read. All visible text read page by page (text.md 1,145 lines
+ PDF text layer incl. all 150 P8 answer notes + 8 rendered cards viewed
8/8); Dutch explanation layer checked line by line against the Korean
core; all 150 answers re-derived against stems/articles/chart;
dates/weekdays re-checked with `date -d` Asia/Seoul; mechanical gates
re-run by me (scratch:
`hidden_files/w53/scratch-proof-ko-nl/`). No file modified except this
report; no git/insert/index.json/publish. The 14 by-design TO-FILL
bridges do not by themselves make the verdict NOT FINAL; the Dutch-layer
findings below do. Korean core layer is untouched and clean.

## Findings (Dutch explanation layer only)

1. **P8 answer note 89** (`content56.py:219`) — printed
   `89. A — Premie nationale pensioen: 10 procent`. *Pensioen* is a
   het-word; without the article the adjective takes no -e. Should be
   `Premie nationaal pensioen: 10 procent` or simply
   `Pensioenpremie: 10 procent`.
2. **P8 answer note 80** (`content56.py:120`) — printed
   `Woordvolgorde: onderwerp + bereik + werkwoord` for
   기록 방식은 사람마다 달라요. *Bereik* (reach/range) does not render
   사람마다 (per person / from person to person) and mislabels the
   middle slot for the learner. Should be e.g.
   `onderwerp + per persoon + werkwoord`.
3. **P8 answer notes 66/71/72/76** (`content56.py:86,98,100` + 76) —
   `BTS live kijken, 29 dec. 20.45 uur`, `Kaartje live kijken:
   59.000 won`, `Live kijken, 20.45 uur`. *Live kijken* is a verb
   phrase used as a noun; note 72 in particular lacks the preposition
   (a ticket *for* the live viewing). Should use a noun, e.g.
   `livevertoning` (`Kaartje voor de livevertoning: 59.000 won`).
4. **ABSTRACT + P8 answer note 31** — `zes grote eindejaarsshows in de
   laatste drie avonden` / `Zes grote shows in de laatste drie
   avonden`. Dutch takes *op* with evenings: `op de laatste drie
   avonden`.
5. **P5 gloss** — `입춘 lente`. 입춘 is the *start* of spring (the
   article's zodiac-boundary date, 4 February), not spring itself;
   answer note 73 itself correctly says `Begin van de lente,
   4 februari`. Gloss should match: `입춘 begin van de lente`.
6. **P3 gloss** — `생방송 live · 진행 presentatie · 편성표 schema`.
   생방송 is a noun (live broadcast) glossed with the adverb *live*,
   and 편성표 (broadcast schedule) glossed with bare *schema*, which
   alone is ambiguous. Should be e.g. `생방송 live-uitzending` and
   `편성표 uitzendschema` (het), space permitting via the builder's
   usual gloss shortening elsewhere on the line.
7. **P7 reader-letter disclosure** — `Let op: bij de deadline waren er
   nog geen echte brieven of beste teksten van pagina 8 binnen, dus
   het voorbeeld blijft staan, tot VOL.11.` The Korean says only
   독자 편지와 8면 쓰기 우수작은 아직 오지 않았어요 (none have arrived
   yet); *bij de deadline* imports production-internal framing onto
   the reader page and adds a fact the core does not state. Should be
   e.g. `Let op: er zijn nog geen echte brieven of beste teksten van
   pagina 8 binnengekomen, dus het voorbeeld blijft staan, tot
   VOL.11.`

## Four SHA (recomputed by me, match dispatch/KIT exactly)

Edition: text 41,038 B
`7ebc5a248a850a6e4327028bbdcb89f46634c3be310daf925a09b326e45ca247`;
print 653,384 B
`9c91a22a2cca0865a8a97472fd76d9ad93f2718ef8903fbe82409d11ebcefccd`;
web 1,228,354 B
`468360d23a7ce40332cffe8ebd5541154931f03f282f77b5ef0875ee87994735`;
ABSTRACT 664 B
`97b70d40360b19ae14d02a3f1ac339ff82c6ac0cf924f147b86f8e4a7eb2da95`.
Core-ko: text 40,171 B `6ee08fe7…ff54`; print 790,098 B
`6f74232f…fade`; web 1,538,824 B `a16e7957…5596`; ABSTRACT 348 B
`c8322f52…f846` (full values as in core KIT, recomputed identical).

## Mechanical gates (self-run, shared tools)

- freeze.py diff core→edition rc=0: added CJK = 5 (날·에·기·번·전, all
  Korean particles quoted in Dutch P7 clinic/pattern notes,
  adjudicated explanation-layer); 484 added Latin strings, all
  Dutch explanation/furniture; removed strings all Chinese
  explanation/furniture. Korean target layer frozen outside the
  explanation layer; Han ideographs in text.md = 0, U+FFFD = 0.
- p8.py extract 150/150; compare **CLEAN**, missing=[],
  extra_count=0, uncertain=[], keydiff=[137, 138, 139] (Dutch
  translation keys only; Q140 stem NL→KO with Korean key as in core).
- occlusion_audit.py: selftest fired (6 planted classes), 0 flags,
  NEW vs core 0. boxtitle_check.py: 77 titles, 0 DEFECT/0 OBSERVE/
  0 marginal. spill_sweep.py: 53 boxes, 0 SPILL (393 OBSERVE,
  adjudicated non-spill). style_check.py rc=0: 8 pages, P8 min font
  9.98pt, paper #fbfaf6, badges 138, no mismatches. pdf_edge_scan.py
  rc=0: 0 TOUCH, 0 NEAR.
- check_core.py / check_gloss.py: gloss fails 0 (every glossed word
  occurs in its article body), P7 phrases 8/8 verbatim.
- pdftotext print = web byte-identical, 52,576 B each (>0); both PDFs
  8 pages, 1462.5×2025 pt. pdffonts print+web: Newsreader +
  Noto Serif/Sans CJK **KR** + UnifrakturMaguntia only — no SC face.
- Furniture vs `tables.py furniture nl --target ko --week 2026-w53`:
  badge `TEKSTEN IN HET KOREAANS　UITLEG IN HET NEDERLANDS — DE
  EDITIE VOOR NEDERLANDSTALIGE LEZERS` verbatim on P1 (clear of the
  moth on the card); footer `Lucerna　KOREAANS WEEKBLAD VOL.10
  TEKSTEN IN HET KOREAANS　UITLEG IN HET NEDERLANDS` 8/8;
  `Pagina {n} van 8` 8/8; gloss prefix `Uitleg — ` P1–P6.

## Content checks (full, no sampling)

- Dutch prose otherwise clean: de/het correct wherever an article is
  printed (het podium/vasteland/aftellen/vuurwerk/evenement/concert/
  dirigeren/kijkfeest/scherm/niveau/plan/aandeel/aantal keren; de
  zonsopgang/menigte/ondertitel/volgorde/belofte/berichtgeving/
  uitvoering/omroep/plaats/sporthal/veiligheid/helm/wandeling/
  stemming/deadline/bekendmaking/melding/datum/periode…); verb-final
  subordinate clauses and separable verbs correct (opkomen in
  ABSTRACT, `Stray Kids treden op 1 januari op`, `worden die avond
  live bekendgemaakt`); prepositions op donderdagavond / vanaf /
  tot en met correct; Dutch time `7.31 uur`/`20.50 uur`, decimal
  comma `48,6`/`20,1`, thousands dot `10.700`/`28.000`/`210.000`
  consistent in the Dutch layer (Korean-format keys frozen as core).
  Q137–139 keys and Q140 stem correct Dutch.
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
  Koreaans nieuwjaar, 4 februari begin van de lente).
- TO-FILL: 14 markers, one-to-one and same order/dates as core
  (31,31,29,31,30,31,31,25,26 Dec; 31 Dec; 1 Jan; 29,31 Dec;
  24 Dec), none pre-written; Dutch layer adds no result, time or
  figure beyond the core.
- Cards p1–p8 viewed in full: no overflow, overlap, footer intrusion
  or tofu; Korean glyphs KR throughout, no SC-shaped glyphs; 6
  printed photos match captions/credits (sunrise/DDP/concert/
  basketball/rink/ski, 자료 사진); P1 badge clear of moth, shortened
  box titles (Cijfers/Zonsopgang/Middernacht) fit their boxes.
- Reader-facing text carries no internal semantics (no SOP/proofread/
  lint/cover/scratch wording) except the by-design TO-FILL bridges,
  VOL. numbering, and finding 7's *deadline*.

## Retained as-is (with reason, not findings)

- Article-less terse glosses on P2–P6 (e.g. `풍습 gebruik`,
  `공연 voorstelling`, `최저임금 minimumloon`): dictionary-style
  headwords, documented space-forced shortening in round 1; not
  incorrect Dutch, and every article that *is* printed is correct.
  Inconsistent with the article-carrying glosses elsewhere, but a
  style variance, not an error — coordinator may still choose to
  regularise if space is found while fixing the findings.
- `Seoel` (Dutch exonym) vs `Seoul Samsung` (team name as in core);
  `28.000 vuurpijlen` for fireworks shells; `vermoedelijke
  patiënten` for 의사환자; `Welk podium … zien` for 보고 싶은 무대
  (literal 무대); P7 quote page refs `(1면)` etc. and P1 톱 뉴스
  tight under the band (inherited core geometry).

## Verdict

NOT FINAL — 7 Dutch-layer findings above (1 grammar, 1 mistranslated
note label, 1 noun-phrase, 1 preposition ×2 places, 2 gloss
precisions, 1 internal-framing disclosure). Fix in the explanation
layer only, rebuild/re-render whole issue, then a fresh full
independent round. Korean core, keys (except 137–139), TO-FILL set
and all mechanical gates are clean.
