NOT FINAL

# Proofread round 2 (independent) — W53 ja-nl VOL.10

Fresh skeptical full round per `brief-proofreader.md`: SOP read in
full; edition KIT + ABSTRACT + builder round 1 + SYNC-LOG, core-ja
KIT, trend-ja read. All visible text read page by page (text.md +
PDF text layer + 8 rendered cards viewed 8/8); Dutch explanation
layer checked line by line against the Japanese core (source diff
core-ja → ja-nl, every changed literal); all 150 answers re-derived
against stems/articles/chart; dates/weekdays re-checked with
`date -d` Asia/Tokyo; mechanical gates re-run by me (scratch:
`hidden_files/w53/scratch-proof-ja-nl/`). No file modified except
this report; nothing published, no git/insert/index.json. The 6
by-design TO-FILL bridges do not by themselves make the verdict
NOT FINAL; the Dutch-layer findings below do.

## Findings (Dutch explanation layer only; Japanese core untouched)

1. **P8 H bridge, `content8.py:107`** — printed
   `Schrijfopdracht (geen enkel antwoord); voorbeeldtekst (150
   tekens) hieronder.` "Geen enkel antwoord" means "no answer at
   all / not a single answer"; the core says 写作题（无唯一答案）,
   i.e. no single correct answer. Should be e.g.
   `Schrijfopdracht (geen eenduidig antwoord); …`. As printed it
   contradicts the model text printed directly below it.
2. **P8 answer note 147, `content8.py:92`** — printed
   `147. B — laat betekent erg druk`. The stem is
   「1日です。遅いと、とても ___ 。(A. 空きます B. 混みます)」;
   遅い does not "mean" crowded — being late makes it crowded
   (core note: 晚了会很挤). Should be e.g.
   `als je laat bent, wordt het erg druk`.
3. **P8 answer note 73, `content56.py:105`** — printed
   `73. 10,000 — middelbare scholieren: ¥9.001–10.000`. The stem
   and article band is 高校生（と大学生）9,001–10,000円, while
   中学生 are in the lower 4,001–5,000円 band on the same page;
   in Dutch "middelbare scholieren" covers both groups, so the
   note mislabels the band and collides with the 中学生 figure.
   Should name the group as in the stem, e.g.
   `oudere scholieren (kōkōsei): ¥9.001–10.000` or equivalent
   that excludes the 中学生 band.
4. **初詣 gloss, `content12.py:217,250`, `content7.py:18,21`,
   `content8.py:85`** — `eerste tempelbezoek (van het jaar)`.
   The Japanese definition printed beside it is
   新年に初めて神社や寺へ行くこと (shrine or temple), and answer
   note 13 itself correctly says `heiligdom of tempel`; the gloss
   narrows it to temple only. Should be e.g.
   `eerste bezoek aan heiligdom of tempel`.
5. **帰省 gloss, `content12.py:218,252`** —
   `terug naar je geboorteplaats` / `naar je geboorteplaats =
   kisei`. The Japanese is ふるさとの家へ帰ること (back to the
   family home in one's hometown); geboorteplaats is the place
   of birth, which need not be the hometown/family home. Should
   be e.g. `terug naar huis in je geboortestreek` / `naar het
   ouderlijk huis`.
6. **P8 answer note 86, `content56.py:212`** —
   `furusato nozei telt naar betaaldatum` is not idiomatic Dutch
   for 決済が終わった日で決まります. Should be e.g.
   `furusato nozei wordt bepaald door de betaaldatum`.

Fixing any of these changes the Dutch layer, so per SOP §8 the
edition must be re-rendered and given a fresh full proofread
round; this round is therefore NOT FINAL. No other problems found
in the checks below.

## Four SHA (recomputed, match dispatch + KIT)

- `2026-w53-ja-nl.text.md` 37,400 B
  `3e87eb08121ce1dfeefc80db51fbf8acfdfcfa7b4c752d23191a3e619f0851fd`
- `Lucerna-VOL10-JA-NL.pdf` 725,095 B
  `0eb0ce492de175e0f1ceff1799c1b8bef7fa8d255e9cee2546918ba8ec531265`
- `Lucerna-VOL10-JA-NL-web.pdf` 1,385,028 B
  `80805fc02fb5161a34bea39e353e1664aa8638c01f08cf6be87c9f9cbce181d6`
- `ABSTRACT.txt` 467 B
  `8b4be25a39bcf2347ccd19ee9b18240a97597059dd8773615d54ac42eb7954f7`
- Core-ja four SHA also recomputed, match core KIT: text 37,106 B
  `17b32f17…0701`, print 916,662 B `bbc51212…ef8`, web
  1,764,869 B `9ca82918…719`, ABSTRACT 302 B `64f5c5a1…295`.

## Dutch layer (otherwise clean)

- Furniture verbatim vs my own `tables.py furniture nl --target ja
  --week 2026-w53` run: badge `TEKSTEN IN HET JAPANS　UITLEG IN
  HET NEDERLANDS — DE EDITIE VOOR NEDERLANDSTALIGE LEZERS` (P1
  subtitle slot, by design), footer `Lucerna　JAPANS WEEKBLAD
  VOL.10　TEKSTEN IN HET JAPANS　UITLEG IN HET NEDERLANDS`, page
  line `Pagina {n} van 8`, gloss prefix `Uitleg — `, P8
  separators `— Pagina {N} —` — all character-identical in source
  and print.
- de/het and verb position checked throughout (het Japanse
  weekblad / het jaar van het schaap / het Keizerlijk Paleis /
  de heenweg / de prognose / de donatie; subordinate-clause order
  in `Als je nieuwjaarsgeld kreeg, waaraan zou je het uitgeven?`,
  `het formulier moet uiterlijk 10 januari binnen zijn`, etc.).
  No errors beyond findings 1–6.
- Dutch number conventions in the Dutch layer: times `6.50 uur`,
  `9.15 uur`, `19.20 uur`; decimal commas `69,9% / 64,7% / 61,7%
  / 49,5% / 39,9% / 68,5%`, `100,0 km`, `38,89 / 38,08 miljoen`;
  thousand dots `¥24.039`, `¥45.000`, `¥2.001–3.000`,
  `¥9.001–10.000`, `810.000`. Retained by design: frozen
  Japanese answer keys / stems keep `69.9`, `24,039`, `100.0km`
  etc., with the Dutch note beside each in Dutch format.
- Gloss headwords all occur in the article text on their page
  (往路・復路・区間・予選会・大みそか / 帰省・指定席・参拝者・
  初売り・福袋・一般参賀 / 曲目・司会・初出場・煩悩・僧侶・候補 /
  補欠・実業団・開幕・準々決勝・準決勝 / 相場・目安・忌み数・貯金・
  使い道・推し / 予測・実績・寄附・決済・割合, plus P7 bridges);
  no residual Chinese explanation anywhere in print.
- ABSTRACT: Dutch single line, no ASCII double quotes, contains
  Lucerna / het Japanse weekblad VOL.10 / A2–B2 / 150
  oefeningen and the week's real topics; no internal semantics.
  Print text scan: SOP/proofread/occlusion/geometry/cover/
  2026-w53/ja-nl/VOL.9 all 0 (TO-FILL bridges excepted, below).

## Japanese core frozen / CJK layering

- `freeze.py diff --strict-cjk` vs core-ja: rc=0, **added CJK 0**
  on every page (added Latin 411 = the Dutch layer). Removed
  kana-bearing strings are only the P1 subtitle slot
  （日本語を学ぶ人のための週刊新聞 / 本物の日本を、日本語で， replaced
  by the tables badge) plus gloss/answer re-segmentation
  fragments; no article or exercise Japanese removed.
- `svglib.py` JP face index resolves to 0 for all four TTCs
  (SC index 2 unused: layer markers are identity in this
  edition). SVG font-family census: Newsreader 1994, Noto Serif
  CJK JP 1483, Noto Sans CJK JP 295, UnifrakturMaguntia 1 —
  **no SC face anywhere**. `pdffonts` print and web: Noto
  Sans/Serif CJK JP + Newsreader (+ masthead) only, no SC.
- All 8 cards viewed full-size: Japanese glyph forms throughout
  (no Simplified-default forms), no overflow/overlap/footer
  intrusion; images match captions with CC0 credits (Kelly
  Sikkema microphone P1, Ocdp osechi P2, HAGAT hOMSZE Kiyomizu
  P3, Syced Tokyo Tower P8).
- `ja-core-checks.py`: golden PHRASE=1 each (8 phrases, verbatim
  from this issue, page refs 1/1/2/3/4/5/6/7 correct), kinsoku
  [], TO-FILL=6, VOL.10=10, VOL.9=0.

## TO-FILL (by design, 6, verbatim, same order, not pre-filled)

Count 6 in SVG, 6 in text.md, 6 in print, identical strings and
order vs core: P1 Hakone winners; P3 Kōhaku order/result; P3
Record Taisho winner; P4 Hakone overall/seed; P4 New Year
Ekiden winner; P4 university-rugby semi-finals. No result
pre-written. Publication still requires the post-event fill
sweep + full re-proofread.

## Answers / arithmetic / dates

- `p8.py compare` vs core: **CLEAN, 150/150 noted both sides,
  keydiff [137, 138, 139, 140]** — exactly the four Dutch
  translation keys, verified correct Dutch (heenweg 2 januari;
  zonsopgang Tokio 1 januari rond 6.50 uur; jaar van het
  schaap; JTB prognose 3 december).
- All 150 keys re-derived against stems/articles/chart:
  numbering continuous 1–150 (141 registry calls; 3 matching
  sets × 4 = 150), levels A2 48 / B1 75 / B2 27, per page
  10/18/18/18/18/18/12/38, badges match levels (141 badges,
  matching sets share one). Writing model 150 chars (prompt
  150–200). No key errors; note wording errors are findings
  2, 3, 6 above.
- Arithmetic: 10+10+1=21 teams, 21×16=336, 21+21=42 acts,
  Dec 26–Jan 3 = 9 days, JTB 3,808+81=3,889万人， chart order
  69.9>64.7>61.7>49.5>39.9 with 1998 68.5 — all consistent
  between article, chart, exercises and notes.
- Dates/weekdays `date -d` Asia/Tokyo: Dec 18 Fri, 25 Fri,
  26 Sat, 27 Sun, 28 Mon, 29 Tue, 30 Wed, 31 Thu; Jan 1 Fri,
  2 Sat, 3 Sun, 4 Mon, 5 Tue, 7 Thu, 10 Sun, 11 Mon — every
  printed weekday (incl. P8 chronicle 113–120 and the P3
  calendar) matches. Facts spot-checked against trend-ja
  (Hakone/Kōhaku/bell/chart/soccer/rugby/otoshidama/JTB
  figures all as sourced there; JTB labelled 予測， not 実績）.

## Mechanical gates (re-run by me)

- occlusion_audit: selftest OK, **0 flags**, NEW vs core 0.
- boxtitle_check: 35 titles, 480 body lines, **0 DEFECT**.
- spill_sweep: 35 boxes, **0 SPILL** (113 OBSERVE, adjudicated
  neighbouring-column/box-title lines on the cards).
- style_check rc=0 (8 pages, P8 min font 9.98pt, badge fills
  match levels, badge text Latin-only).
- pdf_edge_scan: 8 pages, **0 TOUCH, 0 NEAR**.
- pdftotext print = web byte-identical, 51,137 B each (>0);
  both PDFs 8 pages, 1462.5×2025 pt.
