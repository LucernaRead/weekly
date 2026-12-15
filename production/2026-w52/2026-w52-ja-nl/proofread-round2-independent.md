# Proofread round 2 (independent) — W52 ja-nl VOL.9
Verdict: NOT FINAL (4 issues below; all mechanical gates pass)

## Issues
1. text.md export incomplete/English: line 3 stub is English
   ("text exported from the source manuscript…"), page headings are
   "## Page 1–8" (English), and Dutch box titles/instructions/labels
   printed on cards are missing from text.md (Hoofdnieuws, In dit
   nummer, En jij? boxes, Oefeningen pagina N, invullen/combineren/
   meerkeuze/vertalen, Antwoorden…zoek je nummer, all 150 P8 answer
   notes). Stub/headings must be Dutch; box titles complete.
   First line OK: Lucerna Japans Weekblad VOL.9 + themes.
2. Person inconsistency: jij/jouw in En jij? boxes + jouw favoriet,
   but P7 clinic "gebruik je までに" and P8 "zoek je nummer" use je.
   KIT claims jij/jouw throughout — not true as printed.
3. P8 note 96 ungrammatical Dutch: "4.144 prijsstijgingen bekend
   voor tot en met april 2027" (scope kept, grammar broken; e.g.
   "bekend tot en met april 2027").
4. P8 note 93 drops denominator: "kreeg 20,8%" for 全部の投票の
   20.8% (cf. note 35 "van alle stemmen" kept).

## Verified clean
- Four SHA/bytes recomputed = task/KIT exactly: text 81ce386e…
  38,761 B; print 725d87a3… 701,110 B; web q80 3ddbf55b…
  1,344,055 B; ABSTRACT 6d4caa92… 314 B, Dutch single line, no
  ASCII double quotes. Cards/SVG/PDFs newer than sources (not stale).
- Core frozen: freeze diff added CJK 13 (quoted core vocab + 1
  ideographic space), added Latin 412 = KIT; TO-FILL 5 verbatim
  (M-1 champion, Kōhaku songs, skating, ekiden, Emperor's Cup).
- Facts checked in Dutch layer: 嵐 kanji of year, Kōhaku 21+21+2
  specials, Q31 A=42, 優勝=de titel winnen, 風物詩=typisch
  seizoensbeeld, winterzonnewende, 58+58 schools, 167 artikelen,
  品薄=schaars verkrijgbaar, までに inclusive (uiterlijk op/tot en
  met/genoemde dag telt mee), P7 letter disclosure complete
  (example+no real letter+best not received+VOL.10+new theme),
  Q96 scope tot en met april 2027. Dates/weekdays date -d Tokyo OK;
  45,473/218,570=20.8%, ratio 2.7, 5.6/7.5≈25% drop OK.
- 150 exercises continuous 1–150, A2 48/B1 75/B2 27, pages
  10/18/18/18/18/18/12/38 = KIT; p8 compare CLEAN 150/150,
  keydiff [137,138,139,140]; golden phrases PHRASE=1 each,
  kinsoku [], VOL.9=10/VOL.8=0, VOL.10 unbroken on P7.
- occlusion 0 flags (selftest OK, NEW vs core 0); boxtitle
  0 DEFECT/0 OBSERVE (35/449); spill 0 SPILL/119 OBSERVE.
- 8 cards viewed full-size: badges/footers/images clean, no
  badge/footer-over-image, no right-edge contact; P5 reader-box
  last baseline 1370.5 vs box bottom 1375 (tight, not crossing).
- PDFs 8 pp both; pdftotext print=web byte-identical 52,671 B;
  pdffonts JP faces only, no SC; web q80 vs web-raw2 render diff
  mean 0.000052 ≤0.0005 (per page ≤0.000124), q80 in KIT, no q85.
No insert/commit/push by this proofreader.
