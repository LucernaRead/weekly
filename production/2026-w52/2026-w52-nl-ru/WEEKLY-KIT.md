# WEEKLY-KIT — W52 nl-ru, De Lucerna VOL.9 (21–27 December 2026)

Target language nl; explanation layer Russian (reader language ru).
Fan-out of production/2026-w52/core-nl (FINAL round 3); Dutch core
frozen, only the explanation layer translated (see SYNC-LOG.md).
Headline: "Van Glazen Huis naar Top 2000" (24 non-whitespace chars,
limit 56). First sentence: "Nederland luistert de kerst door."
Masthead article: De (Dutch). Furniture in Russian: НИДЕРЛАНДСКИЙ
ЕЖЕНЕДЕЛЬНИК VOL.9, footer «Страница N из 8».

## Contents
- P1 A2 front page: Serious Request Glazen Huis closes Thu 24 Dec
  20:00, Openingsshow 23:00, Top 2000 starts Fri 25 Dec 00:00;
  agenda, contents, word of week het Glazen Huis, briefs, lightning
  quiz (ex 1-10).
- P2 A2 life: two Christmas days, gourmetten, kerststol, solstice
  Mon 21 Dec 21:50, Amsterdam 08:48-16:29 (7h41), Van Dale TO-FILL
  T3 (ex 11-28).
- P3 A2->B1 culture: Top 2000 top 10 in full, Jolene 98->10, Touch
  Me No.2000, Cafe sellout, Christmas markets to 27 Dec, Light
  Festival 19 works (ex 29-46).
- P4 B1 sport: Eredivisie MD16 results + Twente-Sparta postponed,
  standings PSV 38/Ajax 35/Heerenveen 33/Twente 30 (15 played), NK
  Allround & Sprint Thialf 27-28 Dec, WK darts (ex 47-64).
- P5 B1 youth: Winter Efteling evening ticket 33 euro from 16:00,
  Dag van de Korte Film 21 Dec, Expeditie Robinson, Winter Vol
  Liefde 4 Jan (ex 65-82).
- P6 B2 deep read: fireworks ban (Wet veilige jaarwisseling, F1
  only), Belastingplan vote TO-FILL T2, real-data Top 2000 movement
  chart (Jolene +88, Avond +2, Black +1, Roller Coaster -2; source
  NPO Radio 2, top 10 of 7 Dec, labelled in Dutch and Russian)
  (ex 83-100).
- P7 language: A2 Christmas words + Van Dale T3, B1 ordinal
  numbers, B2 als-sentences/inversion, error clinic, word of the
  week, reader corner (editor example + disclosure, promise to
  VOL.10), golden sentences verbatim from P1-P6 with Russian
  translations, VOL.10 preview (ex 101-112).
- P8 assessment + answers (ex 113-150); model essay 92 words.

## Registry (measured 2026-12-15, dump_reg.py both editions)
TOTAL 150. Levels A2 47, B1 71, B2 32. Pages 10/18/18/18/18/18/12/38.
Types: complete-sentence 64, MC 45, matching 8, true/false 7,
sentence building 8, cloze MC 13, translation 4, writing 1.
Page/level vs core 150/150 identical; registry keydiff [137, 138,
150] (Russian translation/writing keys, sanctioned); stems 139/140
Russian with Dutch keys frozen. Answers registry-generated.

## TO-FILL (9 printed markers, Dutch frozen, never invented)
T1 Serious Request final amount (P1); T2 Belastingplan Eerste Kamer
vote (P1, P6); T3 Van Dale Woord van het Jaar 2026 (P2, P7); T4
Dutch-language songs in full Top 2000 (P3); T5 Eredivisie standings
after MD17 (P4); T6 leaders after day 1 NK Allround & Sprint (P4);
T7 Dutch darts players into round 3 (P4).

## Russian layer notes
- Reader address вы throughout (ты/тебя/твой 0 occurrences).
- Band subs measured one by one, right edge x=1832, clear of the
  left band title; tightest gap P6, 134.6 px.
- Fonts: Dutch serif Newsreader; Russian sans Noto Sans; Russian
  serif runs set in the Noto Serif CJK SC face (svglib _D5_READER
  "ru"), Cyrillic space run measured 5.23 px at 21.5 px, no
  collapse. Web PDF font families: Newsreader, Noto Sans, Noto
  Sans/Serif CJK SC, UnifrakturMaguntia (subset, renamed).
- ABSTRACT.txt: Russian, single line, no ASCII double quotes,
  835 B, contains De Lucerna VOL.9, target-language name, A2-B2,
  150 exercises.

## Images (same 9 assets as core-nl, byte-identical)
gracht.jpg (P1), westertoren.jpg (P2), fietsen.jpg (P3),
elftal1912.jpg (P4), strand.jpg (P5), binnenhof.jpg (P6),
boeken.jpg (P7), pen.jpg (P8), lucerna-moth.svg. Credits and
licences as in core-nl WEEKLY-KIT (all PD/CC0).

## Build / gates (fix round 2026-12-15, proofread-independent-round1)
F1-F7 fixed: Russian svg truly rendered (cards/print/web were
core-nl Chinese copies before); this KIT written for nl-ru; P6
chart Russian source note completed («десятка от 7 декабря»); P7
golden-sentence F1 translation lists all four items (бенгальские
огни, хлопушки, хлопушки на шнурке, маленькие фонтанчики); P7
reader corner Russian restored «лучших текстов со с. 8»; P7 word
gloss restored dj's/week/charity («диджеи неделю ведут эфир ради
благотворительности»); text.md English stub lines (answer note,
answers heading, page footer) re-exported in Russian matching the
SVG. Same-class sweep: enumeration/digit short-string scan clean
(2 false pairs); no other English residue in reader lines.
- Clean re-render under tools/render.lock.d (owner w52-nl-ru-fix,
  MemAvailable 1604 MB at claim): old cards/PDFs deleted first,
  run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE
  TOO WIDE; P7 col3 ends 1918.0 (above golden-sentence rule 1937).
- 8 cards re-rendered from Russian svg (md5 all differ from core);
  P1/P6/P7 viewed clean.
- Print PDF raw 4,315,347 B -> flate_to_jpeg q80 1,170,122 B.
  Web PDF (tools/webpdf.py, text layer) raw 2,079,062 B ->
  flate_to_jpeg q80 758,551 B. Render diff vs raw at 72 dpi mean:
  print 0.000083, web 0.000140 (both <= 0.0005, q80 kept).
- pdftotext print == web byte-identical, 60,957 B, Russian
  explanation («НИДЕРЛАНДСКИЙ» x9, Chinese 0); both PDFs 8 pages,
  1462.5 x 2025 pt.
- Gates re-run: freeze baseline 8/8 SVGs byte-identical (core
  integrity re-hashed); freeze diff added CJK 9 (all U+3000),
  added Latin 181 (run-split fragments, no new Dutch tokens);
  p8 compare CLEAN 150=150, keydiff [137, 138]; occlusion_audit
  selftest OK, 0 flags, NEW vs core 0; boxtitle_check 25 titles /
  301 body lines, 0 DEFECT / 0 OBSERVE; spill_sweep 26 boxes,
  0 SPILL / 72 OBSERVE.
- P8 answers min font-size 13.5 (SVG units), last answer baseline
  y=2552.96 (measured from SVG text nodes, footer excluded).
- Four SHA: text
  46975cb6a462546290e5a4b40f4c82e197563d173ad728a204d403e7e12bb880
  62,690 B; print
  7f3d2682ca88ef79c79b534701b8ebace78862cbafbb6a4fad972350cd53f880
  1,170,122 B; web
  9966f83793cb4352fa3c2ecf736fcc35cbf940a276a00be2edbdb7a656cb1933
  758,551 B; ABSTRACT
  a1f12ffeca98570e39c7d6bd2a50f7729ed97af0494d5d473f4afaee578284d8
  835 B (unchanged).
- NOT FINAL; independent re-proofread required. No insert, no
  commit, no push; index.json untouched.

- Fix round 2026-12-15 (proofread-round2 F1): text.md header four
  English export-stub lines re-exported in Russian (title carries
  De Lucerna / VOL.9 / theme «От «Стеклянного дома» к Top 2000» /
  21-27 декабря 2026, matching nl-it/ja/ko/zh-cn reader-language
  headers); same-class sweep found EXERCISE x150 exercise labels
  in English (siblings use reader language) -> УПРАЖНЕНИЕ x150.
  No other English residue (## Page P1-P8 structural, The Doors
  proper name); box titles and reader-letter VOL.10 disclosure
  unbroken. Export-stub only: header/labels absent from SVG and
  pdftotext, so SVG/cards/print/web unchanged (SHA as above);
  pdftotext print == web 60,957 B re-verified. Gates re-run:
  150 exercises sequential, TO-FILL 9, freeze added CJK 9 /
  Latin 181, p8 CLEAN 150=150 keydiff [137, 138], occlusion
  0 flags NEW 0, boxtitle 0 DEFECT/0 OBSERVE, spill 0 SPILL/
  72 OBSERVE, 8 cards viewed badge/footer clear of images.
