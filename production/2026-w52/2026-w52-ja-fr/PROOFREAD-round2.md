# PROOFREAD round 2 (independent) — W52 ja-fr VOL.9

## Verdict: FINAL

Full independent round, zero issues. Read-only proofread; no file
other than this report was modified.

## Scope read in full

- SOP `/home/hatch/workspace/weekly-direct/SOP.md` and brief
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/brief-proofreader.md`.
- Edition WEEKLY-KIT.md, builder proofread-round1.md, SYNC-LOG.md,
  assets/CREDITS.md.
- `2026-w52-ja-fr.text.md` P1–P8 line by line (1,013 lines), diffed
  against core `2026-w52-ja-zh-cn.text.md`: every changed line is
  explanation-layer/furniture (SC→FR) or slug/title; no Japanese
  core line differs.
- All 150 exercises and all 150 printed keys/notes (P8 SVG/PDF
  extraction), each key checked against its stem, article, chart
  and options; numbering continuous 1–150
  (P1 1–10, P2 11–28, P3 29–46, P4 47–64, P5 65–82, P6 83–100,
  P7 101–112, P8 113–150).
- All 8 rendered cards viewed full-page, plus enlarged crops
  (P1 gloss note, P6 gloss note, P7 error clinic, P8 answers):
  no overflow, overlap, footer intrusion, or CJK↔Latin ink
  overlap/space collapse; junctions are space-separated.
  Photo captions match images (P1 microphone/Kelly Sikkema CC0,
  P2 osechi/Ocdp CC0, P3 Kiyomizu-dera/HAGAT hOMSZE CC0,
  P8 Tokyo Tower/Syced CC0).

## SHA-256 recomputed (all match dispatch and KIT)

Core `/home/hatch/workspace/weekly-git/production/2026-w52/core-ja/`:

- text `2350bdcd0d3aa54d62913e34a9150b75a0d6d4b07fa8a289d05dedca8e7aa81c` 38,325 B
- print `26867896ba1cbe5fbf8a0ebc583ac11838c712b0cf0c7c6c3916e5dca46b8bf2` 916,947 B
- web `74f12d2b6470b1806214cad2eec2482df1b70fbe3bceaa2da9f18bb1a4c8736d` 1,732,763 B
- ABSTRACT `6552c7689405203926f2ff3e0e9648a0593b07e67f5855da3c39225191a63b87` 357 B

Edition `/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ja-fr/`:

- text `884432bc21b0da2b181427fce1c274d348741c4d424273e95396d8a2fb90ba19` 38,949 B
- print `d0b53daf4bb92108237ac5a2a7b8634d6bed1d422d6fefda8d4429d4cef61204` 707,484 B
- web `fcbf5fe83c77a921cc152aebe1644c85e6e0fd9c83ab513337f03b14ac6d2bab` 1,353,622 B
- ABSTRACT `3cdef166bc5b3b09c108a5d2a988d871936d0c96bd975cd88724945cdece5b80` 555 B

## Mechanical gates re-run independently

- freeze.py diff (core svg vs edition svg): added CJK = 62,
  added Latin strings = 431 (the French layer). `--strict-cjk`
  exits 1 on the 62, adjudicated below; no other CJK added.
- p8.py compare: CLEAN, 150/150 noted both sides, missing=[],
  extra=0, uncertain=[], keydiff=[137, 138, 139, 140] — exactly
  the P8 E-section translation keys, printed in French as
  required (137 kanji de l'année, 138 solstice, 139 Bondoro,
  140 hausses de décembre), each faithful to its Japanese stem.
- occlusion_audit.py (selftest OK): edition 0 flags, core 0,
  NEW vs core 0.
- boxtitle_check.py: 35 titles, 453 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal.
- pdftotext print vs web: byte-identical, 53,421 B each (>0);
  pdfinfo: 8 pages both, 1462.5 x 2025 pts.
- pdffonts print and web: Noto Serif/Sans CJK JP faces +
  Newsreader + UnifrakturMaguntia only; no SC face, no
  Simplified-Chinese glyph forms.
- ja-core-checks.py: kinsoku 0, golden PHRASE=1 each (8),
  TO-FILL=5, VOL.9=10, VOL.8=0.

## Adjudications

- Added CJK 62 = 7 × U+3000 (French furniture separators) +
  55 Japanese kana/kanji quoted in original form inside French
  notes (りくりゅう ×4, ゆず湯, 敗者復活, 稲葉浩志, 紅白に,
  初めて, 言語化, 値上げ, 満月, 家計, particles は/で/です/に,
  etc., per freeze JSON multiset). Zero Simplified-Chinese
  characters added; claim in KIT verified true. Band titles
  スポーツ　体育 / 若者・エンタメ　青年 retained from core
  (Japanese section names, W51 ja-fr precedent).
- TO-FILL 5 printed bridges byte-identical to core (P1 M-1
  champion; P3 Kōhaku song list; P4 figure-skating champions,
  ekiden champion schools, Emperor's Cup results).
- Deadline semantics: までに rendered `au plus tard`
  (Q19, Q132 dernier jour pour poster, P7 clinic and frame
  `veuillez … au plus tard le …`); Q96 `D'ici avril 2027`
  for 4月までに is the same by-deadline sense.
- First-time vs sequence kept exact: 7 débuts au Kōhaku
  (Q36/Q137-note class), 42 groupes = 21 rouges + 21 blancs
  with 2 numéros spéciaux en plus (Q31, not folded into 42),
  programme libre des femmes le 26 / des hommes le 27
  (Q49/Q60/Q118/Q119), 22e titre (Q4), première sélection
  du kanji (P3).
- No same-string mapping errors: reported figure stays
  reported (`Plus de 30 millions vendus, selon la presse`,
  Q66/Q79/Q125); selection priority not guarantee
  (`prioritaires pour les Mondiaux 2027`, Q58); 品薄 =
  `stock faible`, not rupture (P5 gloss, Q80); 優勝 =
  `la victoire`; sentence-building notes are accurate
  (Thème は + nom/temps + です/verbe; Lieu で + sujet +
  verbe; Sujet + temps + ゆず湯に + verbe) and do not copy
  inaccurate subject/object labels.
- French-layer arithmetic/conversions verified: 45,473 /
  218,570 = 20.8 %; 45,473 / 17,076 ≈ 2.7; 1,000万円 =
  10 millions de yens; 3,000万 = 30 millions; 1,328万人 =
  13,28 millions d'entrées; 193.8億円 = 19,38 milliards de
  yens; 5.6億枚 = environ 560 millions; 約57万個 = environ
  570 000 lumières; model essay 152 caractères (within
  150–200).
- Dates/weekdays verified with `date -d` Asia/Tokyo:
  2026-12-14 Mon, 20 Sun, 22 Tue, 23 Wed, 24 Thu, 25 Fri,
  26 Sat, 27 Sun, 28 Mon, 29 Tue, 31 Thu; 2027-01-02 Sat,
  03 Sun, 04 Mon, 10 Sun — all match articles, calendar,
  Q113–Q120 keys and French notes.
- French explanation layer: glosses match the Japanese terms
  they annotate and those terms occur in the articles;
  no residual Chinese explanation; gender/number agreement
  and accents clean throughout (incl. `la personne ou la
  chose préférée`, `Phrases … tirées de ce numéro`).
- ABSTRACT.txt: French, single line, no ASCII double quotes,
  carries VOL.9, A2 à B2, 150 exercices and this issue's real
  topics (M-1, kanji « 嵐 », Noël/solstice, cartes de Nouvel
  An, patinage, Coupe de l'Empereur, Bondoro, 167 articles,
  Kōhaku); no fact beyond the issue.

## Issues

None. FINAL.
