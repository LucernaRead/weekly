# Proofread round 2 — 2026-w51-ja-fr (independent, 2026-12-07)

Independent round-2 proofread of the rendered edition (print PDF, web PDF,
8 cards), by an agent who did NOT build it. The Japanese target content is
the W51 core-ja (round-4 FINAL); this round verified the French fan-out
layer, the layout, the keys, and the facts from scratch against fresh
sources — not from the builder's claims.

## Method

- Verified all 4 artifact SHAs/sizes by hashing the actual files (all match
  the task's stated values).
- Read all 8 rendered cards (`cards/*.png`) visually, top to bottom; zoomed
  crops for the P3 photo, the P8 answers zone, and the P8 model text.
- Re-checked the headline facts against fresh live sources on 2026-12-07
  (see §Facts); verified all 18 weekday-carrying dates with `date -d`
  (Asia/Tokyo).
- Verified all 150 keys: `p8.py extract` 150/150 + `p8.py compare` vs the
  core (CLEAN, keydiff=[137,138,139,140] as designed) + visual spot-checks
  of keys against their exercise stems, incl. all 8 weekday keys Q113–Q120
  and the Q126 prize trap (see §Keys).
- Re-ran the gates myself with `tools/venv/bin/python` only (see §Gates):
  `run.py` totals, `p8.py` extract/compare, `occlusion_audit.py`,
  `boxtitle_check.py`, `spill_sweep.py`, `freeze.py` diff + baseline,
  `ja-fr-checks.py`, `ja-fr-bandscan.py`, `d2_junctions.py`, and a fresh
  `run.py` reproduction of the shipped SVGs.
- Checked the French layer for leftover Chinese, the reader-facing hygiene
  rules, print/web text identity, and the 5 TO-FILL slots.

## Facts re-checked (fresh sources, 2026-12-07)

- **VIVANT**: Dec 4 release, 443 cinemas incl. 65 IMAX; day-1 1.18M /
  ¥1.9B; 3 days Dec 4–6: 3.58M / ¥5.8B; day-1 and 3-day all-time Japan
  records (Kogyo Tsushinsha); beats 2025 『鬼滅の刃 無限城編』 ~¥5.52B;
  drama S2 finale 21.8% (Kanto). Confirmed: Mynavi, Natalie, eiga.com,
  Real Sound. Edition matches.
- **Geminids**: peak Dec 14 ~23:00, moon sets ~21:00, 35–40/hr at 21:00,
  ~60/hr 00:00–02:00 Dec 15. Confirmed verbatim: NAOJ
  (nao.ac.jp/astro/sky/2026/12-topics02.html). Edition matches. The same
  NAOJ page confirms Dec 24 as 2026's closest full moon — the P7
  next-issue preview's スーパームーン（12月24日） is right.
- **BOJ**: meeting Dec 17–18; policy rate 1.25% → 1.5% communicated to
  the government (Kyodo, Dec 6); 1.5% first since 1995 (~31 years);
  3rd hike this year, first 3-in-a-year in 37 years; background oil
  prices + weak yen → upside inflation risk; Gov. Ueda Nov 30 Nagoya
  speech. Confirmed verbatim: Kyodo via NEWSjp/Reuters. The edition
  frames it as communicated/planned, NOT decided, and keeps the Dec 18
  decision as TO-FILL — correct.
- **M-1**: final Sun Dec 20, 18:30–22:10, ABC/TV Asahi; revival round
  15:00 same day; record 12,663 entries; semifinal Thu Dec 3; 9
  finalists (真空ジェシカ, ヤーレンズ, 豪快キャプテン, しんみ,
  ダンビラムーチョ, ミキ, ジョックロック, 空前メテオ, アインシュタイン)
  + 1 revival = 10; ¥10M prize; Shinmi formed ~Aug 2026 (~4 months);
  Einstein / Kūzen Meteo / Shinmi first-time finalists. Confirmed:
  Oricon, Wikipedia, NEWSjp. Edition matches.
- **Kanji of the Year**: Dec 14 (Mon), Kiyomizu-dera; web entries until
  Dec 9 (Wed) 18:00, postcards due Dec 4; since 1995; 2025 was 「熊」.
  Confirmed: Kanken via NACK5 / yabai.fr. Edition matches.
- **Kōhaku**: 77th, Dec 31 (Thu) 19:20–23:45; red 20 + white 21 = 41 +
  1 special = 42; 7 debuts (=LOVE, CUTIE STREET, Ayumu Imazu, Aぇ!
  group, EBiDAN, マカロニえんぴつ, モナキ); special: Inaba Hiroshi
  (B'z) solo, 「タッチ」; hosts Ashida Mana / Sakai Masato / Ninomiya
  Kazunari / Suzuki Naoko. Confirmed: NHK lineup reports. Edition
  matches.
- **Ekiden**: Dec 20 (Sun), Takebishi Stadium Kyoto; women 10:20 /
  men 12:30; men 7 legs 42.195 km / women 5 legs 21.0975 km; men 77th /
  women 38th; 58 schools each (47 prefectural + 11 regional); Saku
  Chōsei 29 consecutive, last time 10th, 2023–24 champion (so 2年ぶり
  の王座奪還 is right). Confirmed: Resemom. Edition matches.
- **Table tennis**: mixed team World Cup Nov 29–Dec 6 Chengdu; final
  Japan 1–8 China; Japan silver 2nd straight year; China 4 straight
  titles (since 2023); Harimoto Tomokazu took game 3 (11-6) from Wang
  Chuqin; mixed doubles Matsushima/Odo 0–3 Lin/Kuai (6-11, 7-11,
  3-11); Miwa Harimoto 0–3 Sun Yingsha (13-15, 6-11, 4-11); mixed team
  a new LA 2028 Olympic event. Confirmed: NEWSjp/NTV. Edition matches.
- **Chiikawa**: Jul 24 release; 136 days, 13.26M admissions, ¥19.36B;
  all-time #12; weekend #4 (Dec 4–6). Confirmed: Oricon, Dec 7.
  Edition matches.
- **Year-end money (P2, not re-checked in round 1 — checked fresh here)**:
  gasoline subsidy shrinking from Dec (170→172→174→175 yen within
  December, NEWSjp/Yomiuri); year-end tax adjustment ¥30,000–60,000/
  person (¥300,000 higher deduction × 10%/20% rate, taxlabor/PR
  Times); NO universal cash benefit (LDP–Ishin agreement Oct 20,
  2025: the ¥20,000 handout "will not be carried out"); 就業者負担軽
  減支援金 ~¥25,000/yr max under deliberation, bill in the House of
  Councillors, no vote date, Diet session ends Sat Dec 12 (both
  confirmed Dec 5–7). Edition matches, including the past tense
  「会期末は、12月12日（土よう日）でした」 (the issue week starts
  after the session ended).
- **Lottery**: 年末ジャンボ Nov 24–Dec 25, ¥300/ticket, ¥1B incl.
  front/back prizes, ¥1M prizes 1,380 = 1.5× last year's 920, draw
  Thu Dec 31. Confirmed: Oricon/J-CAST. Edition matches.
- **Illuminations / events**: Midosuji Nov 3–Dec 31, OSAKA Hikari
  Renaissance Dec 11–25 (Osaka City); Minamiza 顔見世 Dec 1–24,
  closed Dec 9 & 17; Nara winter deer gathering Dec 1–14 (except
  Dec 13); 年賀状 acceptance from Dec 20, New Year's Day delivery
  deadline Dec 27, ¥85 (Japan Post 2027 rates); Kodai-ji / To-ji
  light-ups to Sun Dec 13; Kyoto maple peak ~Dec 14 (JMC Nov 4
  forecast); Gishi-sai Dec 14 (Hōjū-ji memorial service + Yamashina
  Gishi Matsuri, Bishamon-dō → Oishi Shrine). All confirmed.
  Edition matches.
- **Mashle**: live-action opens Fri Mar 19 2027, Maeda Mackenyu lead,
  Fukuda Yuichi director, 16 extra cast announced Dec 1; anime S3
  from Jan 9 2027 (Sat 24:00). Confirmed: Natalie, official anime
  site. Edition matches.
- **Lawson 詰めすぎ福袋**: Dec 1 (Tue) 07:00, ¥2,160 tax-incl., X
  teaser 1M impressions (Toyo Keizai, Dec 4). Confirmed. Edition
  matches.
- **流行語**: grand prize 「りくりゅう」 — Miura Riku / Kihara Ryuichi,
  Milan-Cortina Winter Olympics pairs, Japan's first gold; top 10
  「言語化」「酷暑日」「ちいかわ（現象）」. Confirmed: Oricon, Dec 1.
  Edition matches.
- **Previews (P7)**: Emperor's Cup QF Wed Dec 23 (JFA); All-Japan
  Figure Skating Championships Dec 24–27, Kadoma (JSF/Nikkan).
  Edition matches.
- **No international politics** anywhere in the edition. The BOJ /
  tax / subsidy items are domestic Japanese news, allowed.

## Dates verified with `date -d` (Asia/Tokyo) — all match the edition

Dec 3 Thu (M-1 semi), Dec 4 Fri (VIVANT release), Dec 6 Sun (table
tennis final), Dec 7 Mon (Chiikawa announcement), Dec 9 Wed (kanji
deadline), Dec 12 Sat (Diet session end), Dec 14 Mon (kanji +
Geminids), Dec 16 Wed (J1 postponed matches), Dec 17 Thu (BOJ day 1),
Dec 18 Fri (BOJ day 2), Dec 19 Sat (J1 round 20), Dec 20 Sun (ekiden
+ M-1), Dec 23 Wed (Emperor's Cup QF), Dec 24 Thu (figure skating +
supermoon), Dec 25 Fri (lottery deadline), Dec 27 Sun (nengajo
deadline), Dec 31 Thu (Kōhaku + lottery draw), 2027-03-19 Fri (Mashle
film). Q113–Q120 weekday keys (Mon/Wed/Thu/Fri/Sat/Sun/Wed/Thu) all
agree.

## Cards — visual read (all 8)

- **P1**: masthead, headline, lead article, Geminids mini-feature,
  numbers box, practice box, trend rail, contents, word of the week,
  briefs, quiz Q7–Q10. No overflow, overlap or clipping. The cinema
  photo is the facade (exterior) and the caption reads
  「映画館の外観。」 — the core r4 fix is present (外観 1×, 客席 0×
  on the card; do NOT re-flag).
- **P2**: year-end money article, glosses, numbers/words rails,
  「あなたは？」 box, 4-word band, exercises Q11–Q28. Clean. The
  4-word band's 4th word is イルミネーション ("Les illuminations
  dans la rue"), not 値引き — correct.
- **P3**: kanji + Kōhaku article, Kiyomizu photo, culture calendar,
  exercises Q29–Q46. Both P3 TO-FILL boxes present, unfilled. **The
  Kiyomizu photo carries the phone watermark — see Issue 1.**
- **P4**: ekiden + J1 article, table-tennis result rail, numbers box,
  exercises Q47–Q64. Clean. TO-FILL (ekiden winners) present.
  Q50's options (A. 8-1 / B. 3-0 / C. 1-8) and key C are consistent
  with the article ("日本は中国に1-8で敗れ").
- **P5**: M-1 article, microphone photo, numbers box, exercises
  Q65–Q82. Clean. TO-FILL (M-1 winner) present.
- **P6**: BOJ article, chart (VIVANT 58 / Demon Slayer 55.2 bars,
  labels clear of the bars, 58 − 55.2 = 2.8 as Q90 asks),
  exercises Q83–Q100. Clean. TO-FILL (BOJ decision) present.
- **P7**: A2/B1/B2 language columns Q101–Q112, error clinic (4 items,
  French notes — all four Japanese corrections are grammatically
  right: 未来形 after 「来週」, て形 connection, い-adjective て形,
  ので for cause), frame box, reader-letter box (editor's example +
  French disclosure, no invented real letter), kanji teaser, 8 golden
  phrases with French + page refs, VOL.9 teaser. Teaser ends 2553.94,
  inside the 2560 guide. Clean.
- **P8**: sections A–H, Q113–Q150, Tokyo Tower photo, answers zone
  Q1–Q150 grouped by page, last baseline y=2531.98 (measured myself
  from the SVG `<text y>`, see §Gates). All 150 keys present.

## Keys — verified

- `p8.py extract`: 150/150 noted. `p8.py compare` vs core: CLEAN,
  keydiff=[137, 138, 139, 140] — the 4 P8 E-section keys, which are
  translation-exercise prompts and MUST be French (same as W50 ja-fr).
- Key balance: 64 single-letter keys, A24 / B23 / C17 (= 51
  three-choice A17/B17/C17 + 13 two-choice A7/B6). No reshuffle
  regression.
- Spot-checked keys against stems (incl. the trap cases): Q7 A, Q10 A,
  Q14 B, Q15 C, Q21 「3万〜6万」, Q22 「2万5000」, Q31 A (42組),
  Q50 C (1-8), Q58 C (2年ぶりの王座奪還), Q59 A (2028 LA), Q60 B
  (神戸対横浜FM), Q61 ×, Q63 ○, Q65 C, Q68 C (2027-03-19), Q75 ○,
  Q76 ×, Q77 ○, Q78 ×, Q83 B, Q84 C, Q85 A, Q86 B, Q87 C, Q90
  「2.8」, Q98 × (not decided), Q99 ○, Q100 ○, Q101 A, Q103 A,
  Q105 C, Q107 A, Q109 B, Q111 C, Q113–Q120 weekday keys all correct,
  Q121 A, Q122 B, Q123 B, Q124 A, Q125 B, Q126 C, Q127 A, Q128 B,
  Q133–Q136 golden-phrase sentences, Q145 A, Q146 B, Q147 B, Q148 A,
  Q149 A, Q150 ✓ (model text present).
- **Q126 cleared, not a finding:** on the small card image I first
  read the answer as "126. A", which would have been wrong (A =
  100万円, but the note says 10 millions de yens). The SVG and the
  `p8-extract.json` both say **126. C** — C = 1000万円 = 10 million
  yen. Correct.
- **Model text cleared, not a finding:** on the small card image I
  first misread the closing sentence; the actual text (verified in
  `content8.py:106`, byte-identical to the core) is
  「今年は、楽しいことが多い一年でした。」 — 166 characters,
  counted independently. Correct.

## French layer

- No leftover Chinese explanation markers: simplified-only character
  scan of the text export finds only 税 (a kanji shared with Japanese,
  in 減税/所得税); no 兴/发/给/语/习/读/练/视/剧/电/让/边/达/过/
  还/这/那/为/与/从/说/请/谢/对/错/题/课. Zero TODO/FIXME markers
  in the content sources.
- All glosses, exercise instructions (Compléter / Associer / Former
  une phrase / Vrai ou faux / Traduire / Rédaction / Choix multiple /
  Texte à trous), section headers, P8 answer notes and the F-MAIL box
  are in French. Japanese headwords quoted inside French notes are
  intentional (W50 precedent); they account for the 25 added CJK
  characters in the freeze diff, all adjudicated (see §Gates).
- French reads correctly throughout (checked in the cards): e.g.
  「Note — 興行収入 映画のチケットの売り上げ — les recettes du
  box-office」, 「Et toi ? Achèterais-tu un billet du gros lot de
  fin d'année ?」, 「Le moment où l'on en voit le plus s'appelle
  極大」, Q98 note "La hausse n'est pas encore décidée, juste
  annoncée" (exactly right).
- ABSTRACT.txt: one French line, practice framing ("apprenez le
  japonais aux niveaux A2–B2 avec 150 exercices"), no ASCII double
  quotes, 302 B, SHA matches.
- Excerpt/title hygiene: title (headline 『VIVANT』、公開3日で58億円！)
  contains no masthead name; no "cover" and no week codes in the text
  export; excerpt is Japanese, shared across natives (cover-level
  concern, not an edition-file defect).

## Gates re-run (all green)

- **SHAs**: print `76863134…44a3ca` (806,135 B, <1 MB), web
  `b7407377…7c980c` (2,383,984 B), text `a199aad3…b10fb`
  (54,952 B), ABSTRACT `1f1af450…be901` (302 B) — all match the
  task's stated values.
- **`run.py` in a scratch copy**: TOTAL 150 (P1 10 / P2 18 / P3 18 /
  P4 18 / P5 18 / P6 18 / P7 12 / P8 38), levels A2 48 / B1 75 /
  B2 27; **0 FLOW OVERFLOW / 0 HEAD TOO WIDE / 0 BOX TITLE TOO
  WIDE**; P8-keys ends y=2457; P7 teaser ends 2553.94; model chars
  166. The fresh run reproduces the shipped SVGs **8/8
  byte-identical**.
- **`freeze.py baseline` (core)**: 8/8 SVGs byte-identical;
  shipped core SVGs unchanged by the run.
- **`freeze.py diff` (core-ja vs this edition)**: total added CJK
  **25** (U+3000 ×10; 興/収 — the Japanese headword 興行収入 quoted
  in the French P1 word-of-week note; 週 ×1 — wrap fragment of the
  identical title 今週のフレーズ; P8 ×13 — 極大, 物価の上振れリスク,
  給付金, 減税, 言語化 quoted in French answer notes), added Latin
  416 strings (the French layer, expected). Identical to the
  builder's adjudication; no new Japanese target text.
- **`p8.py extract`**: 150/150 noted. **`p8.py compare`**: CLEAN,
  keydiff=[137, 138, 139, 140] (designed).
- **P8 rule (measured myself)**: last content baseline on the
  rendered P8 card **y=2531.98** (Q37 answer
  「— Hiroshi Inaba chante « Touch »」, true SVG `<text y>`,
  footer at y=2624 excluded), inside the 2560 guide. Matches the
  builder's claim exactly.
- **Print vs web text**: `pdftotext` plain + layout byte-identical
  (52,813 B plain, 106,158 B layout); PyMuPDF text chars 28,846 on
  both; web PDF has a real text layer, 8 pages.
- **`occlusion_audit.py`**: 0 flags; 0 new vs core.
- **`boxtitle_check.py`**: 0 DEFECT (41 titles, 491 body lines).
- **`spill_sweep.py`**: 0 SPILL (35 boxes, 114 candidates).
- **`ja-fr-checks.py`**: 8 golden phrases PHRASE 1 each, BARE counts
  identical to the core, kinsoku visual-line-start hits [], P6 chart
  rects identical.
- **`ja-fr-bandscan.py`**: left ends 244.80, centre 651.61–1298.39,
  right starts 1420.44, collisions ok ok; chart labels 『VIVANT』
  ink end 221.08 < bar 338, 『鬼滅の刃』無限城編 ink end 308.0 <
  bar 338.
- **D2 cross-script junctions** (`d2_junctions.py` v3, re-run on both
  this edition and the core): 1235 junctions, minimum ink gap
  **-1.32 px** (P8 key 「1000万円」, 「0」→「万」) — the identical
  junction at the identical position in the core's own SVGs (core
  minimum also -1.32 px). Sub-zero gaps: 84 in this edition vs 97 in
  the core; the 10 tightest junctions are identical between edition
  and core. **The French layer introduces no new junction type and
  no new sub-zero gap.** All French↔Japanese junctions are space- or
  「 — 」-separated by construction. No touching glyphs were seen in
  the 8-card visual read.

## TO-FILL — 5 slots, all boxed and unfilled

1. P3 winning kanji (Dec 14). 2. P3 Kōhaku song list. 3. P4 ekiden
   winners, men + women (Dec 20). 4. P5 M-1 winner (Dec 20). 5. P6 BOJ
   decision result (Dec 18). `grep -c TO-FILL` = 5 in the text export
   and 5 in the content sources. None filled, none invented.

## Issues found

### Issue 1 (KNOWN PENDING — independently confirmed, not a new discovery)

- **Page:** P3, Kiyomizu photo (top-right, col 3), caption
  「清水寺の朝の風景。今年の漢字の発表は、12月14日です。」
- **Defect:** the photo `assets/kiyomizu-red-house.jpg` carries a
  phone watermark burned into its bottom corners, legible on the
  rendered P3 card: bottom-left **"REDMI NOTE 13 PRO"** and
  bottom-right **"2026.06.18 06:49"**.
- **Evidence (verified myself, not taken from the task):** I cropped
  the photo region out of `cards/p3-bunka.png` and enlarged it 2–3×.
  On the rendered card the bottom-right timestamp "2026.06.18 06:49"
  is clearly legible in white; the bottom-left "REDMI NOTE 13 PRO"
  is legible where it crosses the dark pillar/sky (partly over the
  orange pillar, readable). In the source asset the watermark is
  fully legible in both corners. Zoomed crops saved in the round-2
  scratch dir (`p3-photo-bottom.png`, `asset-bottom.png`).
- **Status:** known-pending. The independent core-ja round-5
  proofreader already adjudicated this a DEFECT; a core fix (crop
  the bottom strip) is in progress, and this edition will be
  re-fanned-out after the core fix lands (round-7 FINAL). No
  edition-side fix is possible here — the image is the core's.

## Issues found — summary

Exactly 1 issue: the known-pending P3 Kiyomizu phone watermark.
Everything else in this edition — facts, dates, keys, French layer,
layout, geometry, gates, hygiene, TO-FILL slots — verified clean from
scratch. The P1 caption reads 外観 (the core r4 fix is present); the
two items I first misread on small images (Q126's key letter, the
model text's closing sentence) were checked against the SVG and the
sources and are correct.

**Verdict: NOT FINAL — 1 issues.**
