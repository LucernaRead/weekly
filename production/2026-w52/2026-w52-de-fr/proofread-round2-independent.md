# FINAL — Independent proofread round 2, 2026-w52-de-fr (VOL.9)

Date: 2026-12-14. Independent proofreader, fresh skeptical pass.
Scope: full visible text read page by page (German core + French
explanation layer), all 150 answers rechecked against prompts,
articles, charts and calendar, all 8 cards viewed, mechanical gates
re-run by me (logs in scratch-proof-de-fr-r2). No files changed except
this report; no insert/commit/push.

## Findings

Zero findings. This round is clean.

## Four SHA recomputed (all match dispatch and KIT)

- text `2026-w52-de-fr.text.md` 44,655 B
  `2dff8ccafbfb895b618454491c819b1c646ab016c674797eb5a9e41dfb5459cd`
- print `Die-Lucerna-VOL9-de-fr.pdf` 607,957 B
  `b399e64993cf15823a55b27a0632ea04e75f20a6ea58f93774cb5561af5a08b6`
- web `Die-Lucerna-VOL9-de-fr.web.pdf` 318,797 B
  `2451dcb3e40dce43c4f43cfe486b09eac271e917a972c587592c5edaa5fca84e`
- ABSTRACT.txt 378 B
  `954d71da8bdfa517e85abff380c7a430bb066a940105d5df7d619fcff717e96d`
- Core four also recomputed, all match: text e27a13ed… 44,627 B;
  print bd8ed9bc… 602,160 B; web bdc70814… 312,986 B;
  ABSTRACT 4ba68580… 295 B.

## Frozen German core / French layer

- `freeze.py baseline` on core-de (scratch copy): 8/8 SVGs
  byte-identical, core integrity re-hash unchanged.
- `freeze.py diff` core vs edition: rc=0; added CJK 6 characters, all
  U+3000 furniture separators (p1 +3, p8 +3); 254 added Latin strings,
  all explanation layer / furniture. Full text.md diff read line by
  line: every changed line is explanation layer, furniture, instr or
  type label — no German article, prompt, option, matching definition,
  caption, head, box item, chart label, P7 lesson/example, clinic
  wrong/right sentence, reader letter, teaser, writing prompt, MUSTER
  text, key or note changed. Answer notes stay German per the W51
  de-fr precedent as instructed.
- Registry freeze vs core reg.json, checked by me: n/page/level/key/
  note identical 150/150; only `type` labels translated (8 labels,
  counts sum to 150). Numbering 1–150 continuous; pages
  {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38};
  levels A2 69 / B1 68 / B2 13.
- French layer read in full (bridges/glosses P1–P6, FESTWÖRTER,
  JUGENDWÖRTER, etvous ×4, P7 intro/toolbox/defer/phrases/clinic
  notes, word of week, NOCH EIN WORT, furniture, instr/type labels,
  P8 band and ANTWORTEN header): spelling, accents, agreement and
  French spacing before : ? ! checked; no leftover German explanation
  or furniture (HINWEIS, ERKLÄRUNGEN AUF DEUTSCH, Antworten auf
  Seite 8 as furniture, Und Sie? prompt all absent; German remains
  only where frozen). Every gloss headword occurs in its article
  (checked: Weihnachtssingen, Arena, Mitglied, Wintersonnenwende;
  Feiertag, Brückentag, Autobahn, je Meter, Tauwetter; Durchschnitt,
  Pfand, Ritual, Krone, Segen; Winterpause, Tabellenführer, Schanze,
  Eröffnung, erstmals; Köder, Provokantes, Algorithmus, Aufrufe;
  Anpassung, Haushalt, geheim, verfallen).
- Inherited W51 de-fr forms kept as-is (not new defects): BLITZQUIZ
  caption without final period, «Citées mot pour mot dans les
  articles…», «mot de jeunesse».

## Answers, facts, dates

- All 150 answers rechecked one by one against prompt/article/chart/
  calendar, including arithmetic: 2×25=50, 2×33=66, 5+5=10, 5 leave
  days = 11 free, 16 million trees; table 30/28/27/26, gap 4;
  comparatives mehr/später/früher/weniger; 36,5+33,8+29,7=100,0;
  14,60−13,90=70 Cent, ticket +3,80; 44 of 83 (42 needed, 39 own
  seats, ≥5 from others); passive/word-order/nicht rewrites all
  correct; Q150 open task. MUSTER recounted: exactly 100 words.
- P7 quotes verified verbatim against P1/P2/P3/P4/P5/P6 articles,
  page/level tags correct; clinic corrections correct.
- Dates/weekdays re-verified with `date -d`, TZ=Europe/Berlin:
  8 Tue, 11 Fri, 18 Fri, 19 Sat, 20 Sun, 21 Mon, 22 Tue, 23 Wed,
  24 Thu, 25 Fri, 26 Sat, 27 Sun, 28 Mon, 29 Tue, 31 Thu Dec 2026;
  1 Fri, 3 Sun, 8 Fri Jan 2027 — all as printed (incl. sport calendar
  Mo 21.12.–So 27.12., Fr 08.01.; P7 teaser Do 31. / Fr 1.).
- Facts cross-checked against trend-de.md (singing 23 Dec Düsseldorf
  40.000+, five linked stadiums, Union 89 in 2003 / 28.500 in 2025,
  solstice 21 Dec 21.50, shops 14 Uhr, markets, Glühwein 4,60,
  Aschenbrödel, Jumanji 23 Dec, Sternsinger 29 Dec Münster,
  Winterpause to 8 Jan, Vierschanze 27 Dec women at all four,
  darts nine Germans / final 3 Jan, Ragebait 36,5/33,8/29,7,
  Anpassungskrise 11 Dec, budget 556 Mrd. 316:260, Mindestlohn
  13,90→14,60, ticket 63→66,80). Nothing invented beyond TO-FILL.
- W51 de promises (8): Heiligabend covered P1/P2; solstice P1/P2;
  MD14 = TO-FILL 3; Handball-EM = TO-FILL 2; Darts = TO-FILL 4;
  Bundesrat = TO-FILL 1; Sachsen-Anhalt reported (44/83, 8 Dec);
  reader letters = editor example + disclosure, TO-FILL 10 to VOL.10.
- TO-FILL: exactly 10, verbatim, in text.md, print PDF text and web
  PDF text (1 Bundesrat, 2 Handball, 3 Bundesliga, 4 Darts,
  5 Sportler, 6 singing attendance, 7 weather, 8 box office,
  9 chart, 10 letters) — matches KIT list.

## Mechanical gates (re-run by me)

- `p8.py compare --total 150`: core 150 noted, edition 150 noted,
  CLEAN, missing=[], extra_count=0, uncertain=[], keydiff=[].
- `occlusion_audit.py svg --core core/svg`: selftest OK (6 planted
  classes fired), 0 flags, NEW vs core 0.
- `boxtitle_check.py`: 28 titles, 233 body lines, 0 DEFECT, 0 OBSERVE.
- `spill_sweep.py`: 32 boxes, 88 candidates, 0 SPILL, 88 OBSERVE
  (P7 NOCH EIN WORT inside its box on the card).
- `pdftotext` print vs web: byte-identical, 45,706 B each (cmp clean);
  TO-FILL count 10 in each. Both PDFs 8 pages, 1462.5×2025 pts.
- Web pdffonts: embedded subset Newsreader Regular/Bold/Italic +
  UnifrakturMaguntia + Noto Sans/Serif CJK SC (U+3000/symbols only);
  no CJK text in the edition.
- ABSTRACT.txt: French, one line (single trailing newline), no ASCII
  double quote, names VOL.9, dates, themes, 150 exercices, A2–B2.
- Assets byte-identical to core (5 photos + CREDITS.md cmp clean).

## Visual (8/8 cards viewed)

P1 Adventskranz four flames (three violet, one rose) match caption,
CC0 credit present; P3 Dresden Stallhof market matches caption;
P4 headball photo matches caption/credit; P7 reading-room photo and
credit; P8 1905 football photo matches caption. No overflow, overlap,
truncation, footer intrusion or image/caption mismatch on any page;
P8 answers end clear of the footer; French furniture and
«Page N sur 8» on all 8 pages.

Known inherited shortfalls (core, unchanged, not findings of this
edition): P8 answers at 9.75 pt floor; TO-FILL results pending by
press date.
