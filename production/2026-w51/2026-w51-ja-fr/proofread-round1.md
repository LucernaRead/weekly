# Proofread round 1 — 2026-w51-ja-fr (self-proofread, 2026-12-07)

Builder's own full proofread of the rendered edition (print PDF, web PDF,
8 cards), fresh eyes, against new sources. The Japanese target content is
the W51 core-ja (round-4 FINAL, 0 issues); this round checks the French
fan-out layer, the layout, the keys, and the facts as rendered.

## Method

- Read all 8 rendered cards (`cards/*.png`) visually, top to bottom.
- Re-checked the headline facts against fresh live sources on 2026-12-07
  (see §Facts).
- Verified all 18 dates that carry a weekday with `date -d` (Asia/Tokyo).
- Verified all 150 keys: `p8.py extract` 150/150 + visual read of the P8
  answers zone + spot-checks of ~40 keys against their exercises.
- Checked the French layer for leftover Chinese (grep over the edition
  sources: 0 markers) and read every French gloss, instruction, answer
  note and the F-MAIL box in the cards.
- Gates were re-run on the final artifacts (see WEEKLY-KIT.md §8).

## Facts re-checked (fresh sources, 2026-12-07)

- **VIVANT**: Dec 4 release, 443 theatres incl. 65 IMAX; day-1 1.18M /
  ¥1.9B; 3 days 3.58M / ¥5.8B; all-time Japan records (Kogyo Tsushinsha);
  passes Demon Slayer's ¥5.52B (2025). Confirmed: Real Sound, Mynavi,
  Natalie, Nikkan Sports, THR Japan. Edition matches.
- **Geminids**: peak Dec 14 ~23:00, moon sets ~21:00, 35–40/hr at 21:00,
  ~60/hr 00:00–02:00 Dec 15. Confirmed verbatim: NAOJ
  (nao.ac.jp/astro/sky/2026/12-topics02.html). Edition matches.
- **BOJ**: meeting Dec 17–18; policy rate 1.25% → 1.5% communicated to
  the government (Kyodo, Dec 6); 1.5% first since 1995 (~31 years);
  3rd hike this year, first 3-in-a-year in 37 years (since 1989); Ueda
  Nov 30 Nagoya speech. Confirmed: Kyodo via NEWSjp, Reuters, Jiji.
  The edition frames it as communicated/planned, NOT decided, and keeps
  the Dec 18 decision as TO-FILL — correct. P8 Q98 note ("La hausse
  n'est pas encore décidée, juste annoncée") is exactly right.
- **M-1**: final Sun Dec 20, 18:30–22:10, ABC/TV Asahi; revival round
  15:00 same day; record 12,663 entries; 9 finalists from the Dec 3
  semi (Shinku Jessica, Yarenzu, Gokai Captain, Shinmi, Danbira Mucho,
  Miki, Jock Rock, Kuzen Meteo, Einstein); +1 from the revival = 10;
  ¥10M prize; Shinmi ~4 months old; Einstein / Kuzen Meteo / Shinmi
  first-time finalists. Confirmed: Oricon, jife.com. Edition matches.
- **Kanji of the Year**: Dec 14 (Mon), Kiyomizu-dera; applications until
  Dec 9 (Wed) 18:00 web, postcards Dec 4 must-arrive; since 1995 (32nd);
  2025 was 「熊」. Confirmed: Japan Kanji Aptitude Testing Foundation
  via NACK5 / line-kiwami. Edition matches.
- **Kohaku**: 77th, Dec 31 (Thu) 19:20–23:45; red 20 + white 21 = 41;
  first-timers 7 (=LOVE, CUTIE STREET, Ayumu Imazu, Aぇ! group, EBiDAN,
  Macaroni Enpitsu, Monaki); special: Inaba Koshi solo, 「タッチ」;
  hosts Ashida Mana / Sakai Masato / Ninomiya Kazunari / Suzuki Nahoko.
  Confirmed: NHK lineup reports. Edition matches.
- **Ekiden**: Dec 20 (Sun), Takebashi Stadium Kyoto; women 10:20 /
  men 12:30; men 7 sections 42.195 km / women 5 sections 21.0975 km;
  men 77th / women 38th; 58 schools each; Saku Chosei 29 straight
  years. Confirmed: Resemom, Wikipedia. Edition matches.
- **Table tennis**: final Dec 6, Chengdu; China 8–1 Japan; China 4th
  straight title (since 2023); Japan 2nd straight runner-up; Harimoto
  Tomokazu took 1 game (11-6 in game 3 vs Wang Chuqin); mixed doubles
  Matsushima/Odo 0–3 Lin/Kuai (6-11, 7-11, 3-11); Miwa Harimoto 0–3
  Sun Yingsha (13-15, 6-11, 4-11); tournament Nov 29–Dec 6; mixed team
  a new LA 2028 event. Confirmed: Xinhua, Rallys. Edition matches.
- **Chiikawa**: Jul 24 release; 136 days, 13.26M admissions, ¥19.36B;
  all-time #12; weekend #4 (Dec 4–6). Confirmed: Oricon, Dec 7.
  Edition matches.

## Dates verified with `date -d` (Asia/Tokyo) — all match the edition

Dec 3 Thu (M-1 semi), Dec 4 Fri (VIVANT release), Dec 6 Sun (table
tennis final), Dec 7 Mon (Chiikawa announcement), Dec 9 Wed (kanji
deadline), Dec 12 Sat (Diet session end), Dec 14 Mon (kanji + Geminids),
Dec 16 Wed (J1 postponed matches), Dec 17 Thu (BOJ day 1), Dec 18 Fri
(BOJ day 2), Dec 19 Sat (J1 round 20), Dec 20 Sun (ekiden + M-1),
Dec 23 Wed (Emperor's Cup QF), Dec 24 Thu (figure skating), Dec 25 Fri
(lottery deadline), Dec 27 Sun (nengajo deadline), Dec 31 Thu (Kohaku
+ lottery draw), 2027-03-19 Fri (Mashle film). Q113–Q120 weekday keys
(Mon/Wed/Thu/Fri/Sat/Sun/Wed/Thu) all agree with these dates.

## Cards — visual read (all 8)

- **P1**: masthead, headline, lead article, Geminids mini-feature,
  numbers box, practice box, trend rail, contents, word of the week,
  briefs, quiz Q7–Q10. No overflow, overlap or clipping. The cinema
  photo is the facade (exterior) — the caption 「映画館の外観。」 is now
  correct (core fix 14, picked up in this edition).
- **P2**: year-end money article, glosses, numbers/words rails,
  「あなたは？」 box, 4-word band, exercises Q11–Q28. Clean.
- **P3**: kanji + Kohaku article, Kiyomizu photo, culture calendar,
  exercises Q29–Q46. Both P3 TO-FILL boxes present, unfilled.
- **P4**: ekiden + J1 article, table-tennis result rail, numbers box,
  exercises Q47–Q64. Clean. TO-FILL (ekiden winners) present.
- **P5**: M-1 article, microphone photo, numbers box, exercises Q65–Q82.
  Clean. TO-FILL (M-1 winner) present.
- **P6**: BOJ article, chart (VIVANT 58 / Demon Slayer 55.2 bars, labels
  clear of the bars), exercises Q83–Q100. Clean. TO-FILL (BOJ
  decision) present.
- **P7**: A2/B1/B2 language columns Q101–Q112, error clinic (4 items,
  French notes), frame box, reader-letter box, kanji teaser, 8 golden
  phrases with French + page refs, VOL.9 teaser. Teaser ends 2553.94,
  inside the 2560 guide. Clean.
- **P8**: sections A–H, Q113–Q150, Tokyo Tower photo, answers zone
  Q1–Q150 grouped by page, last baseline y=2531.98 (inside the 2560
  guide). All 150 keys present; spot-checked keys agree with their
  exercises (e.g. Q7 A, Q10 A, Q14 B, Q15 C, Q31 A, Q47 C, Q49 B,
  Q50 C, Q61 Faux, Q63 Vrai, Q65 C, Q66 A, Q67 B, Q68 C, Q69 A,
  Q75 Vrai, Q76 Faux, Q83 B, Q84 C, Q85 A, Q86 B, Q87 C, Q98 Faux,
  Q113 A, Q114 B, Q115 A, Q116 B, Q117 A, Q118 B, Q119 A, Q120 B).

## French layer

- No leftover Chinese explanation markers in the edition sources (grep:
  0). All glosses, exercise instructions (Compléter / Associer /
  Former une phrase / Vrai ou faux / Traduire / Rédaction / Choix
  multiple), section headers, P8 answer notes and the F-MAIL box are in
  French. The 4 P8 E-section keys are French translation prompts by
  design (p8 compare keydiff=[137,138,139,140], same as W50 ja-fr).
- French reads correctly throughout (checked in the cards, not just in
  the sources): e.g. 「Note — 興行収入 映画のチケットの売り上げ —
  les recettes du box-office」, 「Et toi ? Achèterais-tu un billet du
  gros lot de fin d'année ?」, 「Le moment où l'on en voit le plus
  s'appelle 極大」. Japanese headwords quoted inside French notes are
  intentional (W50 precedent); they account for the 25 added CJK
  characters in the freeze diff, all adjudicated (see KIT §8).

## D2 cross-script junctions — measured, with core comparison

Measured with `d2_junctions.py` (v3, mask-ink boxes + run-level
kerning-aware advances; the v2 readings of -2.00 px were a measurement
artifact — PIL `getbbox` returns the advance box, not ink — and were
discarded): 1235 junctions in this edition, minimum ink gap **-1.32 px**
(P8 key 「1000万円」, 「0」→「万」). The core's own SVGs measure the
same: minimum -1.32 px, the identical junction at the identical
position. Sub-zero gaps: 84 in this edition vs 97 in the core — every
one is an inherited junction type (Newsreader Latin glyphs whose ink
reaches past their advance — digits, V, T, A — meeting a Noto CJK glyph
whose ink starts at its cell edge); the only 2 entries not matching the
core by (page, y, pair, gap) are the same 「『VIVANT」 junction at
shifted y after French reflow, with the identical -0.50 px gap the core
shows for that junction elsewhere. **The French layer introduces no new
junction type and no new sub-zero gap.** All French↔Japanese junctions
are space- or 「 — 」-separated by construction. The sub-pixel overlaps
(≤1.32 px ≈ 0.06 em at 19.5–22 pt) are invisible on the rendered cards
— no touching glyphs were seen in the 8-card visual read. This is a
property of the shared D5 build, identical in the FINAL core; it is
recorded here, not hidden, and no edition-side fix exists (the text is
the core's, byte-identical).

## TO-FILL — 5 slots, all boxed and unfilled

1. P3 winning kanji (Dec 14). 2. P3 Kohaku song list. 3. P4 ekiden
   winners, men + women (Dec 20). 4. P5 M-1 winner (Dec 20). 5. P6 BOJ
   decision result (Dec 18). None filled, none invented.

## Issues found

None.

**Verdict: FINAL — 0 issues.**
