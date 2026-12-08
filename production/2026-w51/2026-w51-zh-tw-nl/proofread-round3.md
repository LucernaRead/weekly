# Proofread round 3 — self-proofread, cascade fix (2026-12-08)

- Edition: `2026-w51-zh-tw-nl` (Traditional Chinese target, Dutch explanations), VOL.8.
- Proofreader: cascade fix agent (self round, same agent that made the fix).
  A fresh independent proofread follows per SOP §8 rule 4; this round is NOT the
  independent verdict.
- Scope: the cascade fix — P5 dates (Bocchi / Leslie / Hi-Life), P3 Monet caption,
  P6 band header — plus a full sweep of all 8 pages (text + cards) for regressions.
- Basis: round-2 independent report (NOT FINAL, 1 issue: P6 band header) + the three
  P5 dates it verified as wrong + the core build-7 Monet caption. Core on disk is
  build 7 (FINAL); all target-language strings copied byte-identical from it.

## What was checked

- **P5 text (full read, print PDF p. 5):** Bocchi para now
  「《孤獨搖滾！》動畫展11月13日起在啟德雙子匯。」; gloss
  "de Bocchi-anime-expo vanaf 13 november in Kai Tak"; Anime file
  「孤獨搖滾：11月13日起，啟德雙子匯」. DoReMi still
  「12月4日起」 (correct — Dec 4 is the DoReMi start, not Bocchi's).
  Leslie para now 「展到2027年1月4日」. Hi-Life para
  「萊爾富2027羊年福袋12月9日開賣」, gloss "sinds 9 december te koop",
  Lucky-bag file 「開賣：12月9日」. Registration
  「序號登錄12月9日到2027年2月17日」 and draw 2027年2月19日 unchanged and
  now consistent with the on-sale date. Frieren 11月24日–2027年1月3日,
  工展會 12月12日–2027年1月4日 unchanged. Exercises 65–82 all consistent
  with the articles (65 A 12月2日到3日; 67 C 旺角創興廣場; 69 A 249元;
  77 B 498元; matching 79–82 d 一袋249元，頭獎台積電股票).
- **Dutch-notes sweep (coordinator correction, zh-tw-fr trap):** every Dutch
  string in all five content modules was grepped for the three dates.
  Only two Dutch strings carried a stale date — the P5 glosses
  (`content56.py:30` Bocchi, `:34` Hi-Life) — and both were fixed in this
  cascade (date token only, no rewording). No Dutch note anywhere mentions
  the Leslie end date. Other Dutch "1 december" / "13 december" /
  "14 december" strings are different, correct facts (健康幣 exchange from
  Dec 1; WTT final day Dec 13; Geminiden maximum Dec 14; Taichung carnival
  Dec 14) and were left untouched. P7/P8 Dutch notes mention gelukszakjes
  only by price/count (249 dollar, 100,000 stuks), no dates.
- **P3 text (full read, print PDF p. 3):** Monet caption now reads
  「莫內《睡蓮》，1906年，美國芝加哥藝術學院藏。圖中這幅並非富邦美術館展出的版本。」
  / "Claude Monet, Water Lilies (1906), Art Institute of Chicago — Public
  domain (Wikimedia Commons)". Article facts unchanged and consistent
  (57件/53位, 12月12日–2027年4月13日, 400/500元). The article's
  「莫內《睡蓮》來台北了」 and ex. 66 note / key 37 stay true — the Toledo
  *Water Lilies* (c. 1922) IS the exhibited work; only the pictured AIC
  canvas was misidentified. Dune Dec 15 / Avengers Dec 16, 劉德華 Dec 18,
  Taichung Dec 14, German market Dec 18–20 Taoyuan all consistent with
  exercises 29–46.
- **P6 text (full read, print PDF p. 6):** band header now
  "Pagina 6　Warme winter in cijfers　Kleine lepelaars　Lees de tijdlijn";
  gloss "Ongeveer een derde van alle kleine lepelaars ter wereld…";
  keys 91/98 notes "Wetlands 七股/學甲: dé plek voor kleine lepelaars."
  (also seen on the P8 card). Timeline Dec 14–20 and all exercises 83–100
  cross-check against the articles (83 A, 84 B 1天, 85 C, 86 A 6天, 87 B,
  88 C, 89 A 12月8日, 90 B, 91 C, 92 A; fill-ins 93 時間軸, 94 31, 95 14,
  96 8, 97 三分之一, 98 七股, 99 18, 100 20).
- **P1/P2/P4/P7/P8:** SVG hashes unchanged from the round-2-verified build
  (p1 `9ae9baa07f03149e`, p2 `3c0c13744fdea872`, p4 `067ef868cf69d34d`,
  p7 `5fe620df67658835`, p8 `be587f99260ae515`), so their content is
  byte-identical to what round 2 verified; cards re-viewed anyway (below).
  P2 weather box TO-FILL still open (CWA forecast ~Dec 13), unchanged.
- **Cards viewed (all 8):** P1 front, P2 life, P3 culture, P4 sport,
  P5 youth, P6 deep, P7 lang, P8 test — no overflow, overlap, cut-off, or
  footer intrusion on any page. P3: new caption sits cleanly under the
  Monet image, box below unaffected; the lone "過。" at the top of column 2
  is the same one-character flow orphan round 2 already noted as standard
  and identical to the core. P5: all three fixed dates visible in para,
  gloss and file boxes; photo caption and boxes fit. P6: band header,
  gloss, timeline and Cijfers box all clean. P8: all 150 keys present,
  keys 91/98 read `kleine lepelaars`, keys end well above the footer.
- **P8 last baseline (measured, not flow cursor):** lowest key span origin
  on the print PDF is y=1907.0 pt (2542.7 px; key 38/78/117 row); page
  footer baseline y=1968.0 pt (2624 px). Gap 61 pt — keys end well above
  the footer. (Flow cursor said P8-keys 2301 px; the measured value is the
  one that counts.)
- **Mechanical gates (all re-run after the fix):** run.py TOTAL 150, 0
  overflow; checks.py PASS; freeze baseline 8/8; p8 extract 150/150,
  compare CLEAN; occlusion 0 flags; boxtitle 49/828 0/0/0; spill 0 SPILL
  (168 OBSERVE); D2 v2 scan print 1,357 / web 1,357 junctions, identical
  sets, 0 SPACE (the 4-junction delta vs 1,361 is exactly the removed old
  date/caption junctions vs the added new ones — verified by set diff);
  print/web text 109,645 B each via `pdftotext -layout`, whitespace-
  normalised identical (same single-line masthead spacing artifact as
  round 1); font minima per page unchanged, 0 spans below 9.75 pt.

## Verdict

**PASS — 0 issues.** The round-2 issue (P6 band header) and the three P5
dates plus the Monet caption are all fixed in the target text, the Dutch
glosses, the file boxes, the P8 keys (already correct) and the `.text.md`;
no stale date or wrong name remains anywhere in the edition (source, SVG,
both PDFs, `.text.md` — all swept). No other content changed: only p3/p5/p6
SVGs differ from the round-2 build; p1/p2/p4/p7/p8 are byte-identical.

## Open (unchanged, not mine to fix)

- P2 weather-box TO-FILL (daily temperatures Dec 14–20 after the CWA
  1-week forecast ~Dec 13) — carried by the core's fill round.
- Fresh independent proofread still required per SOP §8 rule 4 before FINAL.
