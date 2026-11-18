# WEEKLY-KIT — Lucerna 日本語版 VOL.5 (W48, 23–29 Nov 2026)

Slug: `2026-w48-ja-zh-cn`. Target language: Japanese. Reader language:
Simplified Chinese (the core edition IS the zh-cn edition, as in W47:
no separate `weekly-report-w48-ja-zh-cn` build dir exists).

## §1 Specification — SOP §1.1 visual system (as W47, Round 5)

- 8 pages, 1950×2700, 4 columns. Paper `#fbfaf6`, ink `#302c28`,
  body `#3a3631`, caption `#6f675d`, fine line `#d8d2c4`, book-green
  cloth `#37402f`, olive `#46581f`, goose-yellow `#f6e08e`,
  on-cloth text `#f4efe1`. Level badges: A2 `#5c6e30`, B1 `#46581f`,
  B2 `#37402f`, white text. No gold, no brick-red, no near-black
  backgrounds; no double outer frame.
- Footer every page: `Lucerna　日语周报 VOL.5　LUCERNA JAPANESE WEEKLY`
  (full-width spaces), page line `第 N 版／共 8 版` (full-width ／).
  Top strip: `VOL.5　第5号` / `毎週、日本語で　每周一期　日本人が読んでいる日本語を読む` /
  `2026年11月23日（月）〜29日（日）`.
- Masthead `Lucerna` (tables.json: no article for Japanese).
  P1 masthead rule: olive line at y=420 with the tricolor moth
  (`assets/lucerna-moth.svg`, same as core-en) centred on the line;
  band below is cloth-green with cream title + goose-yellow subtitle.
- P1 badge (same geometry as W46/W47): `日本語版　VOL.5　勤労感謝の日　黒い金曜日　相撲　紅葉`.
- Section bands are cloth-green with cream text; side boxes have a
  light fill (`#f0eee5`) and no stroke; captions in GREY; section
  rules olive.
- P1 lead headline (14 chars whitespace-stripped, cover.mjs LIMITS
  headline for CJK is 30): 「勤労感謝の日と、黒い金よう日」.
- Explanation layer: Japanese articles (です・ます, full weekday forms,
  no ruby) + small grey Simplified Chinese glosses/notes/answer notes.
- Exercises: 150 total, continuous numbering 1–150, registry-generated
  P8 answers. Measured: A2 48 · B1 73 · B2 29. By page:
  10/18/18/18/18/18/12/38. By type: 完成句子 50 · 单选 51 ·
  完形单选 13 · 词汇配对 12 · 判断对错 11 · 造句 8 · 翻译 4 · 写作 1.
- P8 model text 172 characters (printed range 150–200). The model
  text's 金よう日 is 20 Nov (Black Friday sales start), 土よう日 21,
  日よう日 22, 月よう日 23 — the 3-day weekend Sat–Mon plus the
  Friday sale preview.
- Furniture: `tools/tables.py furniture zh-cn --target ja --week
  2026-W48` errors (`no established furniture column for native
  'zh-cn'`; established: de, es, fr, it, nl, pt) — the W46-established
  furniture strings were reused with VOL.5. No furniture string was
  invented. `tools/tables.py vol 2026-W48` returns vol 5.
- `svglib.py` is the W47 D5 template (JA port; `wrap()` has kinsoku
  NO_START/NO_END handling), copied unchanged except BASE paths.
- Kinsoku gate note: the element-based line-start scan is NOISY on
  the D5 build — per-glyph font routing splits one visual line into
  several `<text>` elements, so an element starting with ）」etc. is
  usually mid-line. W47's own delivered SVGs trip the element scan
  31×. The gate is the LINE-AWARE check in `ja-core-checks.py`
  (elements grouped by baseline y, first glyph of each visual line):
  0 hits for this build.

## §2 Lead and page contents

- P1 front, A2 — lead: 勤労感謝の日 (Mon 23 Nov) + ブラックフライデー
  (Fri 27 Nov). Numbers box 23/27/30/1; trend box (4 topics, dated
  sources); contents; word of the week 勤労感謝; Hokusai rice-harvest
  photo; buzzword nominees mini-feature; briefs (sumo / 紅葉 / J1);
  lightning quiz ex 7–10. Lead fill-ins ex 1–6.
- P2 life, A2 — 勤労感謝の日と3連休 + 新嘗祭 / 大雪 (7 Dec); words
  strip 勤労感謝/3連休/新嘗祭/感謝祭. No photo. Ex. 11–28.
- P3 culture, A2→B1 — ブラックフライデーと収穫 + 新嘗祭; Kichijoji
  Sun Road photo; culture calendar box (23 Mon / 26 Thu Thanksgiving /
  27 Fri BF / 28–29 J1 MD17 / 29 Sun ginkgo peak / 1 Dec buzzword).
  Ex. 29–46.
- P4 sport, B1 — Sumo Kyushu basho days 1–3, 8, 9 + star-record box +
  full-width closing strip (champion undecided, final result promised
  via patch round before insert) + J1 matchday 17 note. No photo
  (the sumo triptych is on P7, where the language focus is).
  Ex. 47–64.
- P5 youth, B1 — Buzzword award 30 nominees + Arashiyama photo
  (Togetsukyo + autumn mountains, peak ~26 Nov). Ex. 65–82.
- P6 deep read, B2 — Foliage moving to Tokyo + labelled REAL-DATA
  chart (days from 23 Nov to forecast peak: 大阪のイチョウ 4 /
  東京のイチョウ 6 / 東京のカエデ 7 / 大阪のカエデ 13 /
  京都のカエデ 21; bars at x=338, width days×40; source line
  cites JMC 4 Nov forecast — real data, NOT practice data;
  ex 99 tests exactly this). Ex. 83–100.
- P7 language focus, A2/B1/B2 — Language columns (勤労感謝 words;
  buzzwords; sumo numbers), error clinic ×4, frame 『〜に感謝します』,
  readers' corner (editor's example + JA/ZH disclosure, see §4),
  8 golden phrases, VOL.6 teaser. Kuniyoshi sumo triptych.
  Ex. 101–112.
- P8 assessment + writing + all keys — A chronicle cloze 8, B MC 8,
  C reading about ユウ 4 (Mon 23 holiday / Fri 27 sale / Sun 29
  photos), D sentence building 4, E translation JA→ZH 4 (unified
  direction), F matching 4, G shopping-dialogue cloze 5, H writing
  『私の11月の3連休』 (150–200字). Ex. 113–150.

## §3 Trend sources (all facts sourced, 16 Nov 2026 research)

- **Sumo Kyushu basho** (Fukuoka Kokusai Center, 8–22 Nov 2026).
  Days 1–3 as in W47 KIT §3. Day 8 (15 Nov): Ōnosato beat Takayasu
  (yorikiri), 7th straight win; Hōshōryū lost to Hakuōhō (oshidashi),
  4–4, 4th kinboshi given; Kirishima beat Kotosakura (yorikiri) 7–1;
  Aonishiki lost to Fujinokawa (2nd straight loss); Atami-fuji beat
  Tōseiun, held 7–1. Leaders 7–1: Ōnosato, Kirishima, Atami-fuji,
  Wakamotoharu, Kinbōzan. Day 9 (16 Nov): Ōnosato beat Takerufuji
  (yorikiri), 8 straight wins, kachi-koshi; Hōshōryū lost to
  Atami-fuji (oshidashi), 5th loss, 4–5 (first yokozuna with 5 losses
  by day 9 excl. fusenshō since Kisenosato 2017); Atami-fuji 8–1,
  kachi-koshi; leaders 8–1: Ōnosato, Kirishima, Atami-fuji,
  Wakamotoharu; Kinbōzan 7–2. Jūryō Wakatakakage 9 straight wins;
  Tamawashi (42) first win day 9; Atami-fuji ōzeki promotion needs
  13+ wins and the title (SportsHochi/Excite, 16 Nov). Hōshōryū
  returned after 3 straight basho absences (Sanspo 5 Nov, Sponichi,
  Hochi 6 Nov — re-verified 16 Nov 2026).
- **Buzzword award** (2026 新語・流行語大賞): 30 nominees announced
  Thu 5 Nov 2026; top 10 + grand prize **Tue 1 Dec 14:00, Tokyo
  Kaikan**; prediction campaign 5–30 Nov. Full 30 (50音順): 青切符,
  あかり、信じてるからな, AI暴走, キオクシア, ギルティ, 警戒レベル5,
  言語化, 声の権利, 酷暑日, 消費税1%, 好きすぎて滅！, スクイーズ,
  スマホ農場, setlog, だけ弁当, ちいかわ（現象）, データセンター,
  ドパガキ, ナフサ, なんとかなれーッ, NISA貧乏, パンチくん,
  ピックルボール, フィジカルAI, フレネミー, ホビ垢,
  ボンボンドロップシール（ボンドロ）, モナキ, 夜の踊り子,
  りくりゅう. Details used: 青切符 = bicycle traffic-violation
  ticket system from Apr 2026 (16+, ながらスマホ etc.); りくりゅう =
  Miura Riku + Kihara Ryuichi pair, Milan-Cortina 2026 Winter Olympics
  gold, first Japanese pair gold; ちいかわ = hit manga by Nagano,
  film July 2026; 好きすぎて滅！ = M!LK song.
- **Foliage**: Japan Meteorological Corporation 3rd forecast
  (4 Nov 2026): maple Tokyo 30 Nov (+2), Osaka 6 Dec (+5), Kyoto
  14 Dec (+9), Fukuoka 7 Dec; ginkgo Tokyo 29 Nov, Osaka 27 Nov,
  Kyoto 30 Nov. 1st forecast (2 Sep): Tokyo 29 Nov, Osaka 4 Dec
  (forecast moved 1–2 days later). Weathernews Arashiyama spot page
  (8 Nov reading): ~20% coloured, peak from ~26 Nov, leaf-fall
  from ~12 Dec.
- **Calendar**: 勤労感謝の日 Mon 23 Nov (public holiday); 3-day
  weekend Sat 21 – Mon 23 Nov, last 3-day weekend of the year;
  US Thanksgiving Thu 26 Nov; Black Friday Fri 27 Nov; Cyber Monday
  Mon 30 Nov. Japan BF sales: Costco 20–29 Nov, Aeon 20–29 Nov,
  Amazon pre-sale 25 Nov + main 27 Nov–4 Dec, Rakuten 20 Nov 20:00–
  27 Nov 01:59, Don Quijote / Mitsui Outlet 13–29 Nov. Black Friday
  sales spread in Japan from ~2016. J1 2026-27, matchday 17 on
  28–29 Nov (Kawasaki vs Gamba Osaka 29 Nov 15:00; Yokohama FM vs
  FC Tokyo 29 Nov; Nagoya vs Fukuoka 29 Nov; Machida vs Tokyo Verdy
  28/29 Nov). Next solar term 大雪 7 Dec (国立天文台 令和8年暦要項 —
  re-verified 16 Nov 2026). Dates verified with `date -d`
  (Asia/Tokyo): 23 Nov Mon, 29 Nov Sun, 1 Dec Tue, 4 Dec Fri.

## §4 Promises honoured (from W47 JA VOL.4, KIT §10)

1. Sumo Kyushu basho final result (closes Sun 22 Nov) — **HONESTY
   CAVEAT: the champion is unknowable at build time (16 Nov).**
   P4 covers days 1–3, 8, 9 (all verified) and states the champion
   is undecided, with 千秋楽 22 Nov. No exercise depends on the
   champion, so the fix is text-only in 3 spots (P4 para 5,
   record-box last line, closing strip). **No patch round: coordinator
   ruling 2026-11-16 — the champion is reported in VOL.6, not patched
   into VOL.5** (see §10.4).
2. Buzzword top 10 + grand prize, Tue 1 Dec 14:00 Tokyo Kaikan —
   announced AFTER the issue week entirely. VOL.5 covers the 30
   nominees + the 1 Dec 14:00 Tokyo Kaikan announcement as a dated
   upcoming event and promises results in VOL.6. It cannot report
   results.
3. Real readers' letters + best P8 writing (W47 topic
   『私の11月の1週間』): NO real letters or texts are known to have
   arrived (nothing in the task or files evidences any arrival; no
   email checked, per F-MAIL rule). No fabricated readers/letters/
   names/quotes. P7 prints a clearly labelled editor's example PLUS
   on-page disclosure in Japanese and Simplified Chinese stating no
   real letters had arrived by the deadline, promise carried forward
   to VOL.6. The writing topic 『私の11月の3連休』 is the new W48
   topic.
4. Foliage peak moving to Tokyo (~29 Nov) and Osaka (~4 Dec) — P1 +
   P5 + P6 (JMC 3rd forecast: Tokyo maple 30 Nov, ginkgo 29 Nov;
   Osaka maple 6 Dec, ginkgo 27 Nov).

## §5 Golden phrases (each exactly 2× in the whitespace-stripped text)

1. 「23日（月よう日）は、勤労感謝の日です。」(P1)
2. 「27日（金よう日）は、ブラックフライデーです。」(P1)
3. 「勤労感謝の日は、働く人にありがとうと言う日です。」(P2)
4. 「ブラックフライデーは、アメリカの感謝祭の次の日です。」(P3)
5. 「9日目まで、4人が8勝1敗です。」(P4)
6. 「『青切符』は、自転車の交通反則切符のことです。」(P5)
7. 「紅葉の見頃は、東京へ移っています。」(P1)
8. 「3連休は、21日（土よう日）から23日（月よう日）までです。」(P2)
Recount after final SVG build: 8× exactly 2 — bare-sentence recount
on the whitespace-stripped SVGs (`ja-core-checks.py` BARE lines).
Counting note: the bare sentence is what occurs twice (article +
P7 golden-phrases box). The `ja-core-checks.py` quote list includes
the 「」 brackets, so it counts 1× (P7 box only) — that is the same
counting convention as W46/W47, not a missing occurrence.
Near-duplicate traps avoided in source: P1 para 3 uses
「9日目まで、4人が8勝1敗で並んでいます。」 (different sentence)
for phrase 5; P1 para 1 reworded to 「…21日（土よう日）から始ま
ります。」 for phrase 8; P5 para 2 restructured to open with the
phrase-6 sentence; P7 B1 column uses the different form
「『青切符』は、自転車の交通反則切符です。」 (です, not のことです).

## §6 Images

Five images, all PD/CC0, verified against the Wikimedia Commons API
on 2026-11-16 (byte sizes match the downloaded originals; the
Kuniyoshi title re-verified title-exact the same day). Full credits
in `assets/CREDITS.md`. P1 hokusai-rice.jpg (Katsushika Hokusai,
"Poem by Emperor Tenchi", CC0, Cleveland Museum of Art); P3
shopping-kichijoji.jpg (Kichijoji Sun Road, やねまか, CC0, 2025);
P5 arashiyama7534.jpg (Togetsukyo + autumn mountains, lumoplank,
CC0); P7 sumo-kuniyoshi.jpg (Utagawa Kuniyoshi sumo triptych,
public domain, Google Art Project); P8 arashiyama7553.jpg (red maple
close-up, lumoplank, CC0). P2 carries no photo. P4 carries no photo
(the sumo triptych is on P7). P6 carries no photo (it carries the
labelled real-forecast chart). No CC-BY/CC-BY-SA image was used.
Rejected after visual check: Zenpukuji giant ginkgo (bare winter
tree, no leaves) and Komaba Campus ginkgo (green summer leaves,
portrait) — candidate thumbs remain in scratch-ja, not in assets/.

## §7 Proofread record

- Builder self-check: no FLOW OVERFLOW / HEAD TOO WIDE warnings
  (final run).
- Kinsoku line-aware hits: 0 (see §1 note — the element-based scan
  is noisy on the D5 build; W47's own delivered SVGs trip it 31×).
- P6 chart: labels end x≤241.3, bars start x=338 — clear.
  `ja-core-bandscan.py`: top strip no collisions; chart labels
  ink-end 220–241.3, all < bar start 338. Chart rects:
  (1544,160), (1594,240), (1644,280), (1694,520), (1744,840)
  = 4/6/7/13/21 days × 40.
- Full text dump proofread (1086 visual lines, P1–P8, grouped by
  baseline from the SVGs) in 2 rounds (see §11). All dates/weekdays,
  sumo facts vs sources, chart arithmetic (30−23=7, 27−23=4,
  29−23=6, 6 Dec−23 Nov=13, 14 Dec−23 Nov=21, 21−13=8), all 150
  keys vs stems re-verified against the printed P8 answers
  (numbering 1–150 continuous, page grouping correct), E section
  unified to JA→ZH.
- Inference question noted (not a defect): P6 ex 87 / P8 ex 126
  ("予想が会社によってちがうのは、どうしてですか" — key A
  「見頃の決め方がちがうから」) is an inference from "予想は会社に
  よってちがいます"; B and C are clearly wrong, A is the only
  plausible answer.
- Occlusion audit (`tools/occlusion_audit.py`, selftest 6/6 classes
  fired, clean controls silent): first run 4 TEXTX flags — P1 contents
  box titles 「ブラックフライデーと収穫」/「勤労感謝と流行語の
  ことば」 (12 chars each) ran into the end-anchored level badges
  by ~16 px, and the P2 words-strip term 「勤労感謝（きんろうかん
  しゃ）」 at 34 px (476 px ink) overflowed its 422.5 px column into
  the next word. Fixed: contents titles shortened to 「ブラックフライ
  デー」/「勤労感謝と流行語」 (W47 precedent: contents entries are
  summaries, e.g. 「ボジョレーと秋の味」); strip term size 34→28
  (ink now ~392 px, inside its box). Re-audit: **0 flags**.
  W47's own SVGs re-audited the same day for comparison: 0 flags
  (its tightest P1 contents gap is ~3.4 px).
- Card PNG visual check (2026-11-16, after render): all 8 cards
  viewed — no overflow, no overlap, footers correct
  (`Lucerna　日语周报 VOL.5　LUCERNA JAPANESE WEEKLY`, `第 N 版／共 8 版`),
  images correct with captions (P1 Hokusai rice harvest, P3 Kichijoji
  Sun Road, P5 Arashiyama Togetsukyo, P7 Kuniyoshi sumo triptych,
  P8 red maple close-up), P6 chart bars proportional with labels
  4/6/7/13/21 days. Feature-column whitespace on P2/P3/P4/P6 follows
  the W46 pattern (short feature columns); disclosed, not a defect.

## §8 Gates (all green; FIX ROUND 2026-11-16 15:36–15:42 UTC — render lock
`hidden_files/w48/render.lock.d`, ≥1.2 GB available; 1st attempt 15:32 got the lock
but only 695 MB available, released per protocol; 2nd attempt 15:36 acquired with
1824 MB; lock held 15:36–15:42, released immediately after webpdf.
Original build (14:37–14:42, 9 lock attempts over 94 min) superseded by the fix round;
its hashes are kept in §11 Round 5 for reference. New artifact hashes below.)

Text-level gates (all with `tools/venv/bin/python`):
- run.py: TOTAL 150, A2 48 / B1 73 / B2 29, pages
  10/18/18/18/18/18/12/38, model 172 chars, 0 FLOW OVERFLOW /
  0 HEAD TOO WIDE (final run; P6-ex ends y=2434, bottom 2580).
- ja-core-checks.py: 8 golden phrases BARE exactly 2× each;
  kinsoku visual-line-start hits 0; P6 chart rects verified.
- ja-core-bandscan.py: top strip no collisions; chart labels clear.
- Occlusion audit: `tools/occlusion_audit.py` — 0 flags
  (`occlusion-fix2.json` in scratch-ja-fix; selftest 6/6).
- P8 extract: `tools/p8.py extract --total 150` — noted set 150/150
  (`p8-extract-fix2.json` in scratch-ja-fix).
- Freeze baseline: `tools/freeze.py baseline` — 8/8 SVGs
  byte-identical on the fix-2 rebuild (p1 `bc7b66e8…`, p2 `9b65cc2b…`,
  p3 `12638d51…`, p4 `144c9427…`, p5 `df5864e5…`, p6 `479b9aa9…`,
  p7 `010eb90d…`, p8 `6a28ae73…`; `freeze-fix2.log` in scratch-ja-fix).
  p1–p3 unchanged vs the original build; p4–p8 changed only by the fix-2 edits
  (old→new SVG text diff: exactly the 6 intended edits, see §11 Round 5).
- Export: `2026-w48-ja-zh-cn.text.md` written from the final SVGs
  (4225 lines, 48,715 bytes).
  SHA-256 `66b7bd89d4b23fced75124fdc8d212ad3d4dbad78010487c7cefed2a372356f2`.
  Exercise numbering 1–150 verified programmatically against the
  SVGs: 150 found, 0 missing.

Render-level gates (lock held; available memory 1824 MB before
render.py, 965 MB before webpdf.py — the ≥1.2 GB gate applies to render.py;
oomKills 0):
- `render.py` → 8 card PNGs + print PDF `Lucerna-VOL5.pdf`,
  22,081,233 bytes, 8 pages, 1462.5×2025 pts.
  SHA-256 `0b70bd49da7ecaf041114e72aecc313dab5db014749d3b90d42cd99a3f909713`.
- `tools/webpdf.py` → web PDF `Lucerna-VOL5-web.pdf`, 3,458,271 bytes
  (< 7 MB), 8 pages, 46,167 text bytes.
  SHA-256 `bd44f1cf0175e4e0b540b744e1aa85dc061a22900adf67b9237de766c8fa5d68`.
- Text layers: print vs web pdftotext 46,167 raw bytes each,
  character-multiset diff +0/−0 IDENTICAL.
- P8 minimum font size: 9.975 pt (answers, 800 spans; next size
  10.35 pt = exercises) — above the 9.75 pt floor. Tm-matrix
  measurement of print PDF p.8 via PyMuPDF.
- `tools/p8.py compare` (core P8 vs itself, self-consistency):
  status CLEAN, missing=[] extra_count=0 uncertain=[] keydiff=[].
- All 8 card PNGs visually checked (see §7).

## §9 Reproduction

- Build: `tools/venv/bin/python run.py` in
  `production/2026-w48/core-ja/` (writes `svg/*.svg`, `cards/*.json`).
- Render: `tools/venv/bin/python render.py` (cards PNG + print PDF
  `Lucerna-VOL5.pdf`) — requires ≥ 2.5 GB available memory.
- Web PDF: `tools/webpdf.py` (see §8).
- Checks: `tools/venv/bin/python ja-core-checks.py`
  (golden phrases + kinsoku + chart rects; dumps
  `hidden_files/w48/scratch-ja/ja-core-text.txt`),
  `tools/venv/bin/python ja-core-bandscan.py`.
- Proofread dump: `hidden_files/w48/scratch-ja/lines.py` groups SVG
  `<text>` elements by baseline y into visual lines
  (`ja-core-lines.txt`, 1086 lines).
- Export: `python3 hidden_files/w48/scratch-ja/export-textmd-core.py
  <core-dir>` → `2026-w48-ja-zh-cn.text.md` (SVG `<text>` elements
  in document order — never from the PDF; W47 exporter pattern).
- ABSTRACT.txt: one line, Simplified Chinese (W47 precedent),
  no ASCII double quotes.
- Sources: `content12.py` (P1+P2), `content34.py` (P3+P4),
  `content56.py` (P5+P6), `content7.py` (P7), `content8.py` (P8);
  `bslib4.py`, `svglib.py`, `run.py`, `render.py` copied from W47
  core-ja (read-only source; W47 files untouched).

## §10 VOL.6 promises registered

1. Buzzword top 10 + grand prize results (announced 1 Dec 14:00,
   Tokyo Kaikan) — report in VOL.6.
2. Readers' letters + best P8 writing (W48 topic
   『私の11月の3連休』) — if any arrive; editor's example +
   disclosure again if none arrive.
3. Foliage peak moving to Osaka (~6 Dec) and Kyoto (~14 Dec).
4. Sumo final champion (22 Nov) — **reported in VOL.6** (coordinator
   ruling 2026-11-16: NO pre-insert patch round for VOL.5; VOL.5
   states the champion as undecided in all four places, and the
   VOL.6 teaser on P7 promises the champion report).

## §11 Fix record — proofread rounds (builder, 2026-11-16)

- Round 0 (build): first run.py TOTAL 150; one defect P6-ex FLOW
  OVERFLOW (ended y=2665, bottom 2580). Fixed by chy 1480→1440,
  bar step 54→50, bar height 32→30, exercises ey 1950→1900.
  Re-run: no OVERFLOW / HEAD TOO WIDE; P6-ex ends y=2434.
  P6 B ex key was 14, corrected to 8 (21−13=8).
- Golden-phrase fixes (before round 1): phrase 5 was 4× (P1 brief
  + P1 para 3 + P4 para 4 + P7 box) → P1 brief reworded to
  「…8勝1敗で並んでいます。」 and P1 para 3 to the same form;
  phrase 8 was 3× (P1 para 1 substring) → P1 para 1 reworded to
  「…21日（土よう日）から始まります。」; phrase 6 was 1× (P7
  box only) → P5 para 2 restructured to open with the phrase-6
  sentence. After fixes: 8× exactly 2 (BARE recount), kinsoku 0.
- Round 1 (full dump proofread, 1086 visual lines): ONE factual
  defect found — P6 para 1 said 「紅葉の見頃は、京都から東京へ、
  大阪へ移っています。」, backwards against the forecast dates
  (Tokyo 30 Nov → Osaka 6 Dec → Kyoto 14 Dec). Fixed to
  「東京から大阪へ、京都へ移っています。」 Two facts re-verified
  the same day: 大雪 2026 = 12月7日（月） (国立天文台 令和8年暦要項)
  and 豊昇龍 3場所連続休場明け (Sanspo 5 Nov, Sponichi, Hochi).
  All 150 keys vs stems, numbering 1–150, chart arithmetic
  re-verified; no other findings.
- Round 2 (re-run after the P6 fix): run.py TOTAL 150 unchanged;
  BARE 8× exactly 2; kinsoku 0; no overflow. P6 para 1 fix confirmed
  in the regenerated dump.
- Round 3 (occlusion audit, same day): first run 4 TEXTX flags (see
  §7); fixed by shortening two P1 contents titles and reducing the
  P2 strip term size 34→28; re-audit 0 flags; freeze baseline 8/8
  re-run on the changed SVGs (p1 `bc7b66e8…`, p2 `9b65cc2b…`,
  p3–p8 hashes unchanged); p8 extract 150/150; .text.md re-exported
  (4225 lines, 48,686 bytes). No exercise stem/key was touched by
  these layout fixes.
- Round 4 (render, same day): original 2.5 GB memory gate never met
  (available 391–1844 MB all day); coordinator revised the rule to
  render-lock + ≥1.2 GB. Lock acquired on the 9th attempt after
  94 min (13:03–14:37 UTC; every earlier attempt found it held by
  live other-line renders; lock mtimes showed active churn, never
  stale). render.py + webpdf.py run under the lock (available
  1338/1334 MB); lock released immediately after webpdf (14:42).
  All 8 cards visually checked; text layers identical; P8 min font
  9.975 pt; p8 compare CLEAN. See §8 for final artifact hashes.
- Kinsoku checker change (recorded, not a content fix): the
  element-based scan was replaced by the line-aware check in
  `ja-core-checks.py` — the element scan is provably noisy on the
  D5 build (W47's own delivered SVGs trip it 31×).

- Round 5 (fix-2, 2026-11-16, second fix agent; self-check
  `scratch-ja-fix/SELF-CHECK.md`): independent proof found 4 light defects
  (D1–D4) + 2 coordinator items. Correction to the handoff record: the
  first fix agent HAD already made all six source edits at 15:13–15:14
  (content34/56/7 + KIT §10.4) and was killed at 15:19 while waiting for
  the render lock — the "no source changes" claim was wrong (verified from
  file mtimes + reconstruction of the originals from the old SVGs/text.md).
  Fix-2 verified each edit from scratch against the old artifacts and
  adopted them unchanged; no further source edits were needed.
  D1 P5 gloss「季節」deleted (`上げる 上传。`); D2 Q98 stem +「ふつう」
  (key ○, P8 note synced to「一般」); D3 P4 strip →「優勝は、まだ決まっていません」,
  next line's repeated date deleted; D4 P8 Q99 note →「图表是根据日本气象株式会社
  11月4日预报制作的真实数据，不是练习数据」(key × unchanged); KIT §10.4 verified
  already consistent with the VOL.6 ruling (no "NOT a VOL.6 item" wording remains);
  P7 teaser +「相撲の優勝の結果もお知らせします。」(2 lines, inside the cloth box).
  Old→new SVG text diff: p1/p2/p3 identical; p4/p5/p6/p7/p8 differ ONLY by those
  6 edits. Rebuilt: run.py TOTAL 150 (A2 48/B1 73/B2 29, model 172), checks green
  (BARE 8×2, kinsoku 0, chart rects 4/6/7/13/21), render under lock 15:36–15:42
  (1824 MB before render.py), freeze 8/8, p8 extract 150/150, compare CLEAN,
  occlusion 0 flags, text layers identical (46,167 bytes), P8 min font 9.975pt,
  all 8 cards visually checked. New hashes: print `0b70bd49…`, web `bd44f1cf…`,
  text `66b7bd89…`. Original-build hashes (superseded): print `fdc553ff…` /
  22,081,032 bytes, web `0bc4e805…` / 3,458,686 bytes, text `fe287447…` /
  48,686 bytes; SVG p4 `5cdd782a…` p5 `9fd8286a…` p6 `524dc671…` p7 `503bfbf5…`
  p8 `1900aca0…`.
