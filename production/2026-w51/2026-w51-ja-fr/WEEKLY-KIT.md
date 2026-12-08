# WEEKLY-KIT — Lucerna 日本語版 VOL.8, lecteur français (W51, 14 Dec–20 Dec 2026)

Edition dir: `production/2026-w51/2026-w51-ja-fr/` (target=ja, reader=fr,
VOL.8, issue week Dec 14–20, 2026). Fan-out of the Japanese core
`production/2026-w51/core-ja/` (round-7 FINAL, 0 issues; re-fan-out
2026-12-07 for the Kiyomizu watermark crop only, see §11 fix 6).

Target-language content (Japanese articles, headlines, exercises, keys'
Japanese stems) is byte-identical to the core. The explanation layer —
glosses, exercise instructions, P8 answer notes, section headers, the
F-MAIL box — is fully in FRENCH. Build code is the core's
(`content12.py`, `content34.py`, `content56.py`, `content7.py`,
`content8.py`, `bslib4.py`, `svglib.py`, `run.py`, `render.py`,
`ja-core-checks.py`, `ja-core-bandscan.py`) with the explanation-layer
literals replaced in French; images in `assets/` (see §6).

## §1 Specification — SOP §1.1 visual system (as W47/W48/W49/W50)

- 8 pages, 1950×2700 px, 4 columns (COLX 90/542/994/1446, CW 422.5,
  GUT 29.5). Masthead VOL.8, week 2026年12月14日（月）〜12月20日（日）.
- Furniture (French, from the W50 ja-fr pattern, VOL.7→VOL.8):
  footer `Lucerna　HEBDOMADAIRE JAPONAIS VOL.8　Texte en japonais
  Explications en français`; page line `Page {n} sur {total}`; gloss
  prefix `Note — `; P8 answer separators `— Page {N} —`.
- Content in JAPANESE (target), explanations in FRENCH (reader).
  Japanese definitions inside glosses are kept and French is appended
  with ` — ` (W50 precedent); French answer notes quote the Japanese
  headword where the core note used simplified Chinese (e.g. 極大,
  物価の上振れリスク, 給付金, 減税, 言語化).
- ~150 exercises, unified numbering, registry-generated answers (REG in
  `bslib4.py`). P8 answer font size per the SOP §1.1 ladder (13.3 pt in
  the answers flow, 13.8 pt in the exercises flow).
- TO-FILL bridges (W50 pattern): facts landing after the Dec 7 build
  date are marked `f.bridge("TO-FILL：…")` and filled by later fix
  rounds after the events — NEVER invent results.
- Print PDF `Lucerna-VOL8-ja-fr.pdf` via the wired
  `tools/run_build.py` path (JPEG passthrough + A4 × 150 PPI q80 +
  font dedup), <1 MB target. Web PDF `Lucerna-VOL8-ja-fr.web.pdf`
  via `tools/webpdf.py`, with a real text layer.
- ABSTRACT.txt: one French line, practice framing, no ASCII double
  quotes.

## §2 Lead and page contents

**Lead (P1): film 『VIVANT』 — ¥5.8B in 3 days, all-time Japan record.**
Dec 4 (Fri) release, 443 cinemas (IMAX 65), day 1: 1.18M admissions /
¥1.9B, 3 days Dec 4–6: 3.58M / ¥5.8B+, both day-1 and 3-day all-time
Japan records (興行通信社調べ), beat 2025 『鬼滅の刃 無限城編』
¥5.52B; drama S2 finale 21.8% (Kanto, Video Research).

- **P1 (10 ex):** lead + cinema photo (row B) + Geminids mini-feature
  (peak ~23:00 Mon Dec 14, moon sets ~21:00, 35–40/hr ~21:00,
  ~60/hr 00:00–02:00 Tue Dec 15, NAOJ) + briefs (ちいかわ 136 days /
  13.26M / ¥19.36B, all-time #12, aiming ¥20B — Oricon, Dec 7; 日銀
  Dec 17–18; 宝くじ). Word of the week: 興行収入
  (= les recettes du box-office). French headers: À la une, Semaine en
  chiffres, On s'entraîne, Quiz éclair, Mot de la semaine, Dans ce
  numéro, En bref.
- **P2 (18 ex, A2) 年末のお金と宝くじ / L'argent de fin d'année et le
  gros lot:** electricity/gas discount from Dec usage, no application;
  gasoline subsidy shrinking from Dec; year-end tax adjustment cut
  ¥30,000–60,000/person; NO universal cash benefit (Oct 20 2025
  LDP–Ishin agreement); 就業者負担軽減支援金 ~¥25,000/yr max under
  deliberation, bill in House of Councillors, no vote date, Diet
  session ended Sat Dec 12; 年末ジャンボ Nov 24–Dec 25, ¥300/ticket,
  ¥1B incl. front/back prizes, ¥1M prizes 1.5× last year, draw Thu
  Dec 31; illuminations (Midosuji Nov 3–Dec 31, OSAKA Hikari
  Renaissance Dec 11–25, Christmas markets to Dec 25, Minamiza 顔見世
  to Dec 24, closed Dec 9 & 17); 奈良公園 winter deer gathering to
  Mon Dec 14; 年賀状 from Dec 20, deadline Dec 27, ¥85.
- **P3 (18 ex, A2→B1) 今年の漢字と紅白 / Le kanji de l'année et le
  Kōhaku:** Kanji of the Year Mon Dec 14, Kiyomizu-dera, since 1995,
  entries closed Wed Dec 9 18:00, postcards due Fri Dec 4; Kyoto maple
  peak ~Dec 14 (JMC Nov 4 forecast), Kōdai-ji/Tō-ji light-ups to Sun
  Dec 13; Chūshingura/Gishi-sai Dec 14 (Hōjū-ji, Bishamon-dō
  Yamashina); Kōhaku Thu Dec 31 19:20–23:45, 41 groups (red 20 / white
  21) + 1 special = 42 total, 7 debuts (=LOVE, CUTIE STREET, Ayumu
  Imazu, Aぇ! group, EBiDAN, マカロニえんぴつ, モナキ), special:
  Inaba Hiroshi (B'z) solo debut singing 「タッチ」, hosts Ashida
  Mana / Sakai Masato / Ninomiya Kazunari / Suzuki Naoko. Kiyomizu
  photo + culture calendar (14 Mon / 17 Thu / 18 Fri / 19 Sat / 20 Sun
  / 23 Wed).
- **P4 (18 ex, B1) 高校駅伝とJ1 / Le relais ekiden et la J1:**
  National High School Ekiden Sun Dec 20, Kyoto, Takebishi Stadium
  Kyoto start/finish, men 77th / women 38th, 58 schools, women 10:20
  (5 legs, 21.0975 km), men 12:30 (7 legs, 42.195 km), Saku Chōsei
  (Nagano, 29 consecutive, last time 10th, aiming to retake title
  after 2 years); J1 Wed Dec 16 19:00 postponed R16 ×2 (Kashima–
  Machida, G Osaka–Kashiwa), Sat Dec 19 R20 ×10 (incl. Kobe–Yokohama
  FM, Kawasaki F–Kashiwa, Nagasaki–Urawa, Kashima–Tokyo V); Table
  tennis mixed team World Cup Nov 29–Dec 6 Chengdu, final Japan 1–8
  China, Japan silver 2nd straight year, China 4 straight titles,
  Harimoto Tomokazu took game 3 (11-6) from Wang Chuqin, Harimoto
  Miwa vs Sun Yingsha, brother's cheer 「一生負けない、絶対負けない！」,
  mixed team is a new LA 2028 Olympic event. Closing strip: Sun Dec 20
  = ekiden by day, M-1 by night.
- **P5 (18 ex, B1) M-1決勝 / La finale du M-1:** final Sun Dec 20
  18:30 ABC/TV Asahi live, loser-revival 15:00 same day, record
  12,663 entries, semifinal Thu Dec 3, 9 finalists (真空ジェシカ,
  ヤーレンズ, 豪快キャプテン, しんみ, ダンビラムーチョ, ミキ,
  ジョックロック, 空前メテオ, アインシュタイン) + 1 revival = 10,
  prize ¥10M, first-time finalists Einstein / Kūzen Meteo / Shinmi,
  Shinmi formed ~4 months ago; live-action Mashle: Maeda Mackenyu
  lead, Fukuda Yuichi director, 16 extra cast announced Dec 1, opens
  Fri Mar 19 2027, anime S3 from Jan 9 2027; Lawson 詰めすぎ福袋 Dec 1
  07:00, ¥2,160 tax-incl., X teaser 1M impressions. Microphone photo.
- **P6 (18 ex, B2) 日銀と映画の記録 / La Banque du Japon et les
  records du cinéma:** BOJ policy meeting Thu Dec 17–Fri Dec 18, rate
  1.25% → 1.5% policy communicated to government (Kyodo, Dec 6
  report), if realized first ~1.5% since 1995 (~31 years), 3rd hike
  this year, fastest pace in 37 years, background: oil prices + weak
  yen → upside inflation risk, Gov. Ueda Nov 30 Nagoya speech
  「依然として警戒を怠れない」; chart (full width, real data): 3-day
  box office — 『VIVANT』 ¥5.8B vs 『鬼滅の刃』無限城編 ¥5.52B
  (bars val×22; note: ちいかわ ¥19.36B is a 136-day cumulative, not
  comparable).
- **P7 (12 ex, A2/B1/B2) ことば / Langue:** A2 流星群のことば
  (流星群/極大/月明かり/ふたご座, 三大流星群のひとつ); B1 流行語の
  ふり返り (大賞「りくりゅう」 — Miura Riku / Kihara Ryuichi,
  Milan-Cortina Winter Olympics pairs, Japan's first gold; top 10
  「言語化」「酷暑日」「ちいかわ（現象）」); B2 利上げのことば
  (利上げ/政策金利/物価の上振れリスク); error clinic (4 fresh items:
  未来形, て形接続, い形容詞て形, ので — French notes: « Avec
  「来週」, on met le futur. », « Relie deux actions avec la forme
  en て. », « Mets les adjectifs en い à la forme en て. », « Pour la
  cause, relie avec ので. »); frame of the week 「〜を見に行きます」
  (Structure : aller voir …); reader corner (editor's example letter +
  disclosure in French, see §4); kanji box (cols 0–2, y1180–1410) + 8
  golden phrases with French translations + page refs + next-issue
  preview VOL.9.
- **P8 (38 ex) テストと答え / Exercices et réponses:** A 週のクロニクル
  (8 two-option cloze, incl. Dec 23 天皇杯 QF + Dec 24 全日本フィギュア
  previews); B 一般問題 (8 MCQ); C 読んで答えましょう (4, passage
  about ユウ); D 文を作りましょう (4, golden-phrase sentences); E 翻訳
  (4, golden-phrase sentences → French,「Traduire」); F 今週のことば
  match (4: 流星群/利上げ/興行収入/敗者復活); G 会話 (5 two-option
  cloze, Geminids); H 作文 「私の今年の漢字」 (model text 166 chars,
  verified weekdays 14 Mon / 17 Thu / 19 Sat / 20 Sun). Tokyo Tower
  illumination photo col 3 + caption. Answers from y1264, grouped by
  page, with a short French note per answer.

**Exercise totals (registry, verified on build):** TOTAL 150 — P1 10,
P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38. By level: A2 48 /
B1 75 / B2 27 (same split as the core). By type: 完成句子 50,
单选 51, 词汇配对 12, 造句 8, 判断对错 11, 完形单选 13, 翻译 4,
写作 1. **MCQ key balance:** 51 three-option MCQs A17/B17/C17;
13 two-option MCQs A7/B6. P8 A-section uses the 2-option cloze format
`(A. 月　B. 火)` like W50.

## §3 Trend sources (all facts sourced, 7 Dec 2026 research — trend-ja.md; re-checked fresh for this edition, see proofread-round1.md)

- VIVANT box office / records: 興行通信社調べ (day-1 1.18M / ¥1.9B,
  3-day 3.58M / ¥5.8B+); drama S2 finale 21.8%: Video Research
  (Kanto); ちいかわ 136 days / 13.26M / ¥19.36B, all-time #12: Oricon
  (Dec 7 announcement).
- Geminids peak / hourly rates / moonset: 国立天文台 (NAOJ).
- BOJ rate-lift policy: 共同通信 (Dec 6 report); Gov. Ueda Nov 30
  Nagoya speech: 「依然として警戒を怠れない」.
- Kanji of the Year (Dec 14, Kiyomizu-dera, since 1995, entries closed
  Dec 9 18:00, postcards due Dec 4): 日本漢字能力検定協会.
- Kyoto maple peak ~Dec 14: 日本気象株式会社 (Japan Meteorological
  Corporation, Nov 4 forecast).
- Kōhaku (Dec 31 19:20–23:45, 41 groups + 1 special, 7 debuts, Inaba
  Hiroshi special, hosts): NHK announcement.
- M-1 (12,663 entries, semifinal Dec 3, 9 finalists + revival, ¥10M,
  Dec 20 18:30): ABC/TV Asahi.
- Ekiden (Dec 20, Kyoto, 58 schools, Saku Chōsei 29 consecutive):
  全国高校駅伝.
- J1 postponed R16 (Dec 16) / R20 (Dec 19): Jリーグ.
- Table tennis mixed team World Cup (Nov 29–Dec 6 Chengdu, Japan 1–8
  China, China 4 straight): ITTF / 日本卓球協会.
- Year-end money / lottery / illuminations / 年賀状: trend-ja.md
  (surveyed 2026-12-07).
- All dates verified with `TZ='Asia/Tokyo' date -d`: Dec 14 Mon,
  Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 23 Wed,
  Dec 24 Thu, Dec 31 Thu.

## §4 Promises honoured (from W50 JA VOL.7, KIT §10 + trend-ja.md §5)

All 7 W50 promises for ja are covered in W51 (same as the core):

1. 今年の漢字 announcement (Mon Dec 14, Kiyomizu-dera) — P3 feature +
   P7 kanji box; winning kanji is a TO-FILL slot (§10).
2. M-1 Grand Prix final (Sun Dec 20) — P5 feature; winner is a
   TO-FILL slot (§10).
3. Emperor's Cup quarter-finals (Wed Dec 23) — VOL.9-week date,
   preview only: P8 A Q119 + P7 next-issue preview.
4. All-Japan Figure Skating Championships (Dec 24–27) — VOL.9-week
   dates, preview only: P8 A Q120 + P7 next-issue preview.
5. Kōhaku song list announcement (紅白曲目発表) — TO-FILL slot in P3
   (§10); Kōhaku itself covered in P3.
6. Kyoto maple peak (Dec 14, forecast) — P3 feature.
7. Reader letters — print genuine letters in P7 if any arrive;
   otherwise repeat editor's example + disclosure and carry the promise
   again. **F-MAIL rule: ONLY letters the user sends directly count —
   NEVER invent a reader letter.** No real letter is known to have
   arrived by the Dec 7 build date, so P7 prints a NEW editor's example
   letter (middle-schooler, 今年の漢字「星」, Dec 14 Geminids with
   family) + the disclosure in French: « Une lettre d'exemple. Aucune
   vraie lettre ni devoir ; les deux dans VOL.9. Nouveau thème :
   « Mon kanji de l'année ». » New theme: 「私の今年の漢字」.
   Promise carried to VOL.9.

## §5 Golden phrases (each exactly 2× in the whitespace-stripped text)

Verbatim quotes from this issue's own articles (P7 reprints them with
French translations + page refs):

1. 「『VIVANT』は、公開3日で58億円を超えました。」 (P1) —
   VIVANT : 58 milliards de yens en 3 jours. (p. 1)
2. 「ふたご座流星群は、14日（月よう日）の夜に極大になります。」 (P1) —
   La pluie de météores des Géminides atteint son maximum dans la nuit
   du lundi 14 décembre. (p. 1)
3. 「電気とガスの値引きは、12月から始まります。」 (P2) —
   La remise sur l'électricité et le gaz commence en décembre. (p. 2)
4. 「今年の漢字は、12月14日に発表されます。」 (P3) —
   Le kanji de l'année est annoncé le 14 décembre. (p. 3)
5. 「高校駅伝は、12月20日に京都で行われます。」 (P4) —
   Le relais ekiden des lycées a lieu le 20 décembre à Kyoto. (p. 4)
6. 「M-1の決勝は、12月20日です。」 (P5) —
   La finale du M-1, c'est le 20 décembre. (p. 5)
7. 「日銀は、12月17日と18日に会合を開きます。」 (P7 B2) —
   La Banque du Japon se réunit les 17 et 18 décembre. (p. 7)
8. 「流星は、ふたご座の方から流れてきます。」 (P7 A2) —
   Les étoiles filantes viennent des Gémeaux. (p. 7)

## §6 Images

All public domain / CC0, verified on their Wikimedia Commons file pages;
captions + source in Japanese in the edition; full credits in
`assets/CREDITS.md` (synced byte-identical to the core r4 file, incl.
the fix-14 wording).

| File | Subject / page | Source / license |
|---|---|---|
| `cinema-opera.jpg` | Cinema facade (exterior), Reims — P1 row B (VIVANT lead) | Renhour48, CC0, 960×640 |
| `kiyomizu-red-house.jpg` | Kiyomizu-dera morning — P3 col 3 (Kanji of the Year) | HAGAT hOMSZE, CC0, 960×668 (cropped from 960×720 on 2026-12-07 to remove a phone watermark burned into the bottom corners; core r5 fix, cascaded here) |
| `microphone-blue.jpg` | Blue condenser microphone — P5 col 3 (M-1) | Kelly Sikkema (Unsplash), CC0, 960×636 |
| `tokyo-tower-illumination.jpg` | Tokyo Tower illumination — P8 col 3 | Syced, CC0, 1200×903 (copied from W50 core-ja assets, already verified there) |

**No Geminid photo used:** no PD/CC0 Geminid image could be verified
(IAU OAE Geminid images are CC BY 4.0; APOD Geminid images carry
photographer copyright). Geminids are covered in text only (P1
mini-feature, P7 A2 column). Recorded in `assets/CREDITS.md`.

## §7 Proofread record

**Builder round 1 (2026-12-07, self-proofread, `proofread-round1.md`
in this dir):** all 8 rendered cards read visually; all 150 keys
checked; all headline facts re-checked against fresh live sources
(NAOJ, Kyodo/Reuters/Jiji, Oricon, NHK, ITTF, Kanken); all 18
weekday-carrying dates re-verified with `date -d`; French layer read
in the cards. **Verdict: FINAL — 0 issues.** No fixes needed in this
round; the fixes below were all made during the build, before the
final render.

**Cascade self-proofread round 3 (2026-12-07, `proofread-round3.md`
in this dir):** after the watermark-only re-fan-out from the fixed
core-ja (round-7 FINAL). Watermark verified GONE in the rendered P3
photo at 2× (bottom strip at 3×); placed asset verified 960×668,
SHA-256 `4c0b0ace…`; caption `映画館の外観` still correct, `客席`
0×; all 8 cards read visually; all gates re-run green (see §8).
**Verdict: FINAL — 0 issues.**

## §8 Gates (all green — final artifacts, 2026-12-07)

- `run.py` registry: **TOTAL 150** (P1 10 / P2 18 / P3 18 / P4 18 /
  P5 18 / P6 18 / P7 12 / P8 38), levels A2 48 / B1 75 / B2 27;
  **0 FLOW OVERFLOW / 0 HEAD TOO WIDE / 0 BOX TITLE TOO WIDE**.
  P8-keys flow ends col 3/3 y=2457 (bottom 2540). P7 teaser ends
  2553.94 (identical to the core, inside the 2560 guide).
- `freeze.py baseline`: **8/8 SVGs byte-identical** (repointed build
  re-run reproduces the shipped SVGs); core integrity: shipped core
  SVGs unchanged by the run.
- `freeze.py diff` (core-ja vs this edition): added CJK 25 characters,
  all adjudicated — U+3000 ×10 (ideographic spaces: French footer
  carries 3 vs the core's 2, + wrap fragments); 興/収 (the Japanese
  headword 興行収入 quoted in the French P1 word-of-week note, where
  the core note used simplified 兴行收入); 週 ×1 (wrap fragment of the
  identical title 今週のフレーズ); p8 ×13 (Japanese terms quoted in
  French answer notes: 極大, 物価の上振れリスク, 給付金, 減税, 言語化
  — the core notes used simplified Chinese or no Japanese). Added
  Latin 416 strings (the French layer, expected). Total CJK: edition
  11,125 vs core 13,653 — the Chinese explanation layer is gone.
- `p8.py extract`: **150 of 150 noted**; `p8.py compare` (core P8 vs
  edition P8, total 150): **CLEAN, keydiff=[137, 138, 139, 140]** —
  expected: the 4 P8 E-section keys are translation-exercise prompts
  and MUST be French (same as W50 ja-fr, which shipped
  CLEAN keydiff=[137,138,139,140]).
- Single-choice key distribution: 64 single-letter keys,
  **A24 / B23 / C17** (= 51 three-choice A17/B17/C17 + 13 two-choice
  A7/B6; no reshuffle regression).
- Print/web text: **8/8 pages, posdiff=0, msdiff=0** (PyMuPDF
  position-sorted token diff); `pdftotext` plain + layout
  byte-identical, 52,813 B each.
- P8 answer-zone min font size **9.98 pt** (≥ 9.75 pt gate), median
  9.98 pt, 295 spans.
- P8 level chips vs core: A2 9 / B1 24 / B2 2 — identical.
- §1.1 SVG audit: off-palette {}, no gold, 0 stroked rects, VOL.8=10
  (core 10), paper #fbfaf6 ×8, footer '·' 0.
- `spill_sweep.py`: **0 SPILL**.
- `occlusion_audit.py`: **0 flags**; 0 new vs core.
- `boxtitle_check.py`: **0 DEFECT**.
- `ja-core-checks.py` (adapted to this edition's svg dir): 8 golden
  phrases PHRASE 1 each, BARE counts identical to the core, kinsoku
  visual-line-start hits [], P6 chart rects identical.
- `ja-core-bandscan.py` (adapted: French strip centre
  「毎週、日本語で　Hebdomadaire　日本人が読んでいる日本語を読む」):
  left ends 244.80, centre 651.61–1298.39, right starts 1420.44,
  collisions ok ok; chart labels 『VIVANT』 ink end 221.08 < bar 338,
  『鬼滅の刃』無限城編 ink end 308.0 < bar 338.
- P8 rule: last content baseline on the rendered P8 card **y=2531.98**
  (Q37 answer 「— Hiroshi Inaba chante « Touch »」, true SVG
  `<text y>`, footer at y=2624 excluded), inside the 2560 guide.
  (Flow cursor 2457 is NOT the acceptance number.)
- D2 cross-script junctions (`d2_junctions.py` v3, mask-ink boxes +
  run-level kerning-aware advances): 1235 junctions measured, minimum
  ink gap **-1.32 px** (P8 key 「1000万円」, 「0」→「万」) — the
  identical junction at the identical position in the core's own SVGs
  (core minimum also -1.32 px). Sub-zero gaps: 84 in this edition vs
  97 in the core; all are inherited junction types (Newsreader Latin
  glyphs whose ink reaches past their advance meeting a Noto CJK glyph
  whose ink starts at its cell edge); the French layer introduces no
  new junction type and no new sub-zero gap. All French↔Japanese
  junctions are space- or 「 — 」-separated by construction. Full
  record in `proofread-round1.md`.
- `verify_fanout_ja.py fr`: **problems=0** (frozen roles byte-identical
  to the current core, incl. the r4 caption fix; all 466 replacements
  applied, 0 missing-role problems).
- Render (2026-12-07 22:27–22:30 UTC, cascade re-render after the
  core r7 watermark fix; 5 s tight poll, claimed attempt 60,
  1,493 MB available): print `Lucerna-VOL8-ja-fr.pdf` **804,707
  bytes** (<1 MB — JPEG passthrough + font dedup, A4 × 150 PPI q80),
  8 pages, SHA-256
  `50ad17bca5d9f3984986c2d35ccee6ada5bede563ddfe8accd5fcd5cab13f208`;
  web `Lucerna-VOL8-ja-fr.web.pdf` **2,371,518 bytes**, 8 pages,
  SHA-256
  `a50250bc9fa7eb6f9b67e65b0766cd5a224a6457bfab9e58d3fe5e4bd629b01b`,
  52,813 text bytes (print vs web text byte-identical). Render lock
  claimed with the tight 5 s claim loop (contention that night:
  fix-it-fr-r2, then cascade-ja-es) and released cleanly 22:30:05Z.
  Supersedes the pre-cascade build (print 806,135 B,
  `76863134502090f381111bdd7f8d0ea1c7dbee864f2bb6adcfd7326eb244a3ca`;
  web 2,383,984 B,
  `b740737797432ff6a404d4ff827a6e3bd391f86eb1e925aed13d59bb427c980c` —
  stale: built with the watermarked Kiyomizu asset; never reported
  as final).
- Core r7 SHAs cited (verified by hashing the actual core files):
  print `Lucerna-VOL8.pdf` 930,374 bytes, SHA-256
  `1c5d6e60350f0652275f269232ced38d27e68f2ab8e9252f9fb3c641b76c1b2c`;
  web `Lucerna-VOL8-ja-web.pdf` 2,626,490 bytes, SHA-256
  `989f5da1ba4330770be22adf1bda16bec5cf2b3ec9f6bb585fd98ff5c38bab99`.

## §9 Reproduction

```sh
PY=/home/hatch/workspace/weekly-git/tools/venv/bin/python   # ONLY this venv
ED=/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-ja-fr
S=/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-ja-fr-dec07
# claim the render lock first (tight 1 s mkdir loop; write owner.txt; release promptly)
$PY /home/hatch/workspace/weekly-git/tools/run_build.py --build $ED --out $S/run-build --steps run,render
# copy build-copy/svg/*.svg -> $ED/svg, build-copy/cards/*.png -> $ED/cards,
#      build-copy/Lucerna-VOL8-ja-fr.pdf -> $ED/
$PY /home/hatch/workspace/weekly-git/tools/webpdf.py $ED/svg $ED/Lucerna-VOL8-ja-fr.web.pdf
$PY $S/export-textmd-fanout.py fr        # -> $ED/2026-w51-ja-fr.text.md
# gates (from $S): freeze.py baseline/diff, gates_post_ja.py fr,
#   ja-fr-checks.py, ja-fr-bandscan.py, d2_junctions.py $ED
```

Note: the build runs `run.py` + `render.py` inside a scratch copy via
the wired `run_build.py` (which also applies jpeg_passthrough +
font_dedup to the print PDF). This deviates from the literal "run
render.py in the edition dir" instruction — that path would produce a
~15 MB print PDF and contradict the <1 MB slim requirement.

## §10 TO-FILL slots (fill after the dated events — NEVER invent)

1. P3 winning kanji (announced Mon Dec 14, Kiyomizu-dera).
2. P3 Kōhaku song list.
3. P4 ekiden winners, men + women (Sun Dec 20).
4. P5 M-1 winner (Sun Dec 20).
5. P6 BOJ decision result (Fri Dec 18).
All 5 print boxed and unfilled in this edition (verified in the cards
and in the sources: `grep -c TO-FILL` = 5).

## §11 Fix record — fan-out build (2026-12-07)

1. **Multi-role translation entries.** A literal can appear under
   several AST roles; the first apply missed 255 role-literals. Fixed:
   `造句`/`单选`/`翻译`/`写作` entered in both `typ` and `instr`;
   the 4 golden-phrase sentences entered in both `var` and `key` (they
   are also the P8 E-section translation-exercise keys, which MUST be
   French); the 3 「你呢？…」 strings entered in `common` (they appear
   as both `var` and `para`). The content8 writing-type check was made
   tolerant of the `写作` literal already replaced via TR. Final
   apply: replaced=466, missing-role-literals=255, problems=0;
   `verify_fanout_ja.py fr` problems=0.
2. **P8-keys overflow (4× FLOW OVERFLOW, end y=2569 vs bottom 2540).**
   Fixed by shortening 17 French P8 answer notes only (never touching
   Japanese content or layout code), following the W50 `fix_fr_p8.py`
   precedent: Q21, Q22, Q23, Q59, Q60, Q81, Q87, Q98, Q110, Q112,
   Q114, Q115, Q116, Q118, Q119, Q120, Q137. Total answer lines
   169→158; P8-keys flow ends y=2457; last baseline y=2531.98.
   (A faithful flow simulator in scratch reproduced the real end-y
   exactly; the naive wrap-count tool was NOT sufficient — the flow
   advance per para is `size + nlines*size*lh + gap` and whole paras
   jump columns unsplit.)
3. **P7 teaser overflow (ended 2580.46, past the 2560 guide).** Cause:
   exactly one extra wrapped line in error-clinic item 3. Fixed by
   shortening 「Relie les adjectifs en い avec la forme en て.」 →
   「Mets les adjectifs en い à la forme en て.」 Teaser now ends
   2553.94 (identical to the core).
4. **Core r4 caption sync (after the core's round-4 fix, 21:22 UTC).**
   The core changed the P1 cinema caption 客席→外観 (the photo is the
   facade, not the seats) and `assets/CREDITS.md` "Cinema auditorium"
   → "Cinema facade (exterior)" AFTER this edition's last apply, so
   the edition briefly carried the stale caption. Caught by the freeze
   diff (added CJK 客/席) and fixed: surgical replacement in
   `content12.py:122` + verbatim copy of the core's current
   `assets/CREDITS.md`; re-verify problems=0; full re-render. The
   freeze diff's added CJK dropped from 27 to 25 (客/席 gone).
5. **D2 measurement method.** The first D2 script reported 0 junctions
   (it looked inside single `<text>` elements; the D5 build splits
   text into per-font-run elements, so junctions live BETWEEN
   elements). The second version reported 1025 sub-zero gaps — a
   measurement artifact: PIL `getbbox` returns the advance box, not
   ink, and single-char advance sums ignore kerning (e.g.
   getlength('す。') = 38 vs 40 summed). The v3 tool uses
   `font.getmask(ch).getbbox()` for true ink boxes and run-level
   `getlength(prefix)` for the last char's pen. Results in §8 / the
   proofread: minimum -1.32 px, identical to the core.
6. **Cascade watermark re-fan-out (2026-12-07).** The core's round-5
   fix cropped `assets/kiyomizu-red-house.jpg` 960×720 → 960×668
   (bottom 52 px removed at y=668) to remove the phone watermark.
   This edition was re-fan-out from the fixed core with the original
   `apply_fanout_ja.py` + `translations.json` (repointed to a staging
   dir; never run against the live edition dir): replaced=466,
   missing-role-literals=255, problems=0; the fresh build differed
   from the live edition in the asset only (P8/P7 shortenings and
   caption sync already folded in). Only the fixed asset and the
   rebuilt `svg/p3-bunka.svg` (image bytes only) were copied in;
   full re-render + gates + self-proofread round 3, all green.
   See FIX-LOG.md, cascade section.
