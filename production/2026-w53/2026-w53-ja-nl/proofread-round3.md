FINAL

# Proofread round 3 (independent re-proof) — W53 ja-nl VOL.10

Fresh skeptical full round per `brief-proofreader.md`: SOP read in
full; edition KIT + ABSTRACT + proofread-round1/2 + FIX-LOG and
core-ja KIT read. All visible text read page by page (text.md +
print PDF text layer + 8 rendered cards viewed 8/8); Dutch
explanation layer checked line by line against the Japanese core;
all 150 answers re-derived against stems/articles/chart; dates/
weekdays re-checked with `date -d` Asia/Tokyo; mechanical gates
re-run by me (scratch: `hidden_files/w53/scratch-reproof-ja-nl/`).
No file modified except this report; nothing published, no
git/insert/index.json. Zero findings this round. The 6 by-design
TO-FILL bridges remain for the post-event fill sweep + full
re-proofread before publication; they are not a finding.

## Round-2 fixes 1–6 confirmed on the page

1. P8 H bridge prints `Schrijfopdracht (geen eenduidig
   antwoord); voorbeeldtekst (150 tekens) hieronder.`
2. Answer note 147 prints `147. B — als je laat bent, wordt het
   erg druk`.
3. Answer note 73 prints `73. 10,000 — scholieren van de
   bovenbouw (高校生): ¥9.001–10.000` (excludes the 中学生 band).
4. 初詣 gloss `eerste bezoek aan heiligdom of tempel` ×5
   (content12 ×2, content7 ×2, content8 ×1; P7 bridge wraps
   after `eerste`). P2 word box has no `van het jaar` suffix —
   semantically complete beside 新年に初めて神社や寺へ行くこと,
   in-box on the card; the two answer notes keep
   `…van het jaar = hatsumode`.
5. 帰省 `terug naar het ouderlijk huis` (P2 word box) /
   `naar het ouderlijk huis = kisei` (note 18).
6. Answer note 86 prints `furusato nozei wordt bepaald door de
   betaaldatum`.
Old strings absent from print text (`geen enkel antwoord`,
`laat betekent`, `middelbare scholieren`,
`eerste tempelbezoek`, `geboorteplaats`,
`telt naar betaaldatum`: 0 hits each).

## Four SHA (recomputed, match dispatch + KIT)

- `2026-w53-ja-nl.text.md` 37,424 B
  `3ae161d4d3bcc81647f2f1fb68e376375f2533331c62c1d0b782983643991524`
- `Lucerna-VOL10-JA-NL.pdf` 725,191 B
  `8c849a6b3a66901f3c6b2a98a6b85d0ab1ff7630f06c00adf0a6d786e765f663`
- `Lucerna-VOL10-JA-NL-web.pdf` 1,385,141 B
  `ab03834d81e1477529ba6831460b73b4f919425bd2a79c1de7096d0e3aaa30b6`
- `ABSTRACT.txt` 467 B
  `8b4be25a39bcf2347ccd19ee9b18240a97597059dd8773615d54ac42eb7954f7`
- Core-ja four SHA also recomputed, match core KIT: text
  37,106 B `17b32f17…0701`, print 916,662 B `bbc51212…ef8`,
  web 1,764,869 B `9ca82918…719`, ABSTRACT 302 B
  `64f5c5a1…295`.

## Dutch layer (clean)

- Furniture verbatim vs my own `tables.py furniture nl --target
  ja --week 2026-w53` run: badge `TEKSTEN IN HET JAPANS　UITLEG
  IN HET NEDERLANDS — DE EDITIE VOOR NEDERLANDSTALIGE LEZERS`
  (P1 subtitle slot), footer `Lucerna　JAPANS WEEKBLAD VOL.10
  TEKSTEN IN HET JAPANS　UITLEG IN HET NEDERLANDS` on all 8
  pages, page line `Pagina {n} van 8`, gloss prefix
  `Uitleg — `, P8 separators `— Pagina {1..8} —` — all
  character-identical in SVG text and print.
- de/het, verb position, subordinate-clause order checked
  throughout (het Japanse weekblad / het jaar van het schaap /
  het Keizerlijk Paleis / de heenweg / de prognose / de
  donatie; `Als je nieuwjaarsgeld kreeg, waaraan zou je het
  uitgeven?`, `het formulier moet uiterlijk 10 januari binnen
  zijn`, etc.). Dutch number conventions in the Dutch layer:
  times `6.50 / 9.15 / 19.20 uur`; decimal commas `69,9% /
  64,7% / 61,7% / 49,5% / 39,9% / 68,5%`, `100,0 km`,
  `38,89 / 38,08 miljoen`; thousand dots `¥24.039`, `¥45.000`,
  `¥2.001–3.000`, `¥9.001–10.000`, `810.000`. Frozen Japanese
  keys/stems keep `69.9`, `24,039`, `100.0km` by design, Dutch
  note beside each in Dutch format.
- Gloss headwords all occur in the article text on their page;
  no residual Chinese explanation anywhere in print.
- ABSTRACT: Dutch single line, no ASCII double quotes, contains
  Lucerna / het Japanse weekblad VOL.10 / A2–B2 / 150
  oefeningen and the week's real topics. Print text scan:
  SOP/proofread/occlusion/geometry/cover/2026-w53/ja-nl/VOL.9/
  scratch/lint all 0 (TO-FILL bridges excepted, below).

## Japanese core frozen / CJK layering

- `freeze.py diff --strict-cjk` vs core-ja: rc=0, **added CJK
  0** on every page (added Latin 413 = the Dutch layer).
- SVG font-family census: Newsreader 1996, Noto Serif CJK JP
  1484, Noto Sans CJK JP 295, UnifrakturMaguntia 1 — **no SC
  face**. `pdffonts` print and web: Noto Sans/Serif CJK JP +
  Newsreader (+ masthead) only, no SC.
- All 8 cards viewed full-size: Japanese glyph forms
  throughout (no Simplified-default forms), no overflow/
  overlap/footer intrusion; P2 word boxes in-box, P7 bridge
  wraps cleanly, P8 answer block ends well above the footer;
  images match captions with CC0 credits (Kelly Sikkema
  microphone P1, Ocdp osechi P2, HAGAT hOMSZE Kiyomizu P3,
  Syced Tokyo Tower P8).
- `ja-core-checks.py`: golden PHRASE=1 each (8 phrases,
  verbatim, page refs 1/1/2/3/4/5/6/7 correct), kinsoku [],
  TO-FILL=6, VOL.10=10, VOL.9=0.

## TO-FILL (by design, 6, verbatim, same order, not pre-filled)

Count 6 in text.md, 6 in print, strings identical and in the
same order vs core text.md: P1 Hakone winners; P3 Kōhaku
order/result; P3 Record Taisho winner; P4 Hakone overall/
seed; P4 New Year Ekiden winner; P4 university-rugby
semi-finals. No result pre-written.

## Answers / arithmetic / dates

- `p8.py compare` vs core: **CLEAN, 150/150 noted both sides,
  keydiff [137, 138, 139, 140]** — exactly the four Dutch
  translation keys, verified correct Dutch (heenweg 2 januari;
  zonsopgang Tokio 1 januari rond 6.50 uur; jaar van het
  schaap; JTB prognose 3 december).
- All 150 keys re-derived against stems/articles/chart:
  numbering continuous 1–150, levels A2 48 / B1 75 / B2 27,
  per page 10/18/18/18/18/18/12/38; style_check badges 141
  (matching sets share one), fill matches level on every
  badge, badge text Latin-only. Writing model 150 chars
  (prompt 150–200). No key or note errors.
- Arithmetic: 10+10+1=21 teams, 21×16=336, 21+21=42 acts,
  Dec 26–Jan 3 = 9 days, JTB 3,808+81=3,889万人， chart order
  69.9>64.7>61.7>49.5>39.9 with 1998 68.5 — consistent
  between article, chart, exercises and notes.
- Dates/weekdays `date -d` Asia/Tokyo: Dec 18 Fri, 25 Fri,
  26 Sat, 27 Sun, 28 Mon, 29 Tue, 30 Wed, 31 Thu; Jan 1 Fri,
  2 Sat, 3 Sun, 4 Mon, 5 Tue, 7 Thu, 10 Sun, 11 Mon — every
  printed weekday matches.

## Mechanical gates (re-run by me)

- occlusion_audit: selftest OK, **0 flags**, NEW vs core 0.
- boxtitle_check: 35 titles, 480 body lines, **0 DEFECT**.
- spill_sweep: 35 boxes, **0 SPILL** (114 OBSERVE, adjudicated
  neighbouring-column/box-title lines on the cards).
- style_check rc=0 (8 pages, P8 min font 9.98pt, badge fills
  match levels).
- pdf_edge_scan: 8 pages, **0 TOUCH, 0 NEAR**.
- pdftotext print = web byte-identical, 51,241 B each (>0);
  both PDFs 8 pages, 1462.5×2025 pt.
