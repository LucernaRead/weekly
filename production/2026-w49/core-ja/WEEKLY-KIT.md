# WEEKLY-KIT — Lucerna 日本語版 VOL.6 (W49, 30 Nov–6 Dec 2026)

Slug: `2026-w49-ja-zh-cn`. Target language: Japanese. Reader language:
Simplified Chinese (the core edition IS the zh-cn edition, as in W47/W48:
no separate `weekly-report-w49-ja-zh-cn` build dir exists).

## §1 Specification — SOP §1.1 visual system (as W47/W48)

- 8 pages, 1950×2700, 4 columns. Paper `#fbfaf6`, ink `#302c28`,
  body `#3a3631`, caption `#6f675d`, fine line `#d8d2c4`, book-green
  cloth `#37402f`, olive `#46581f`, goose-yellow `#f6e08e`,
  on-cloth text `#f4efe1`. Level badges: A2 `#5c6e30`, B1 `#46581f`,
  B2 `#37402f`, white text. No gold, no brick-red, no near-black
  backgrounds; no double outer frame.
- Footer every page: `Lucerna　日语周报 VOL.6　LUCERNA JAPANESE WEEKLY`
  (full-width spaces), page line `第 N 版／共 8 版` (full-width ／).
  Top strip: `VOL.6　第6号` / `毎週、日本語で　每周一期　日本人が読んでいる日本語を読む` /
  `2026年11月30日（月）〜12月6日（日）`.
- Masthead `Lucerna` (tables.json: no article for Japanese).
  P1 masthead rule: olive line at y=420 with the tricolor moth
  (`assets/lucerna-moth.svg`, same as core-en) centred on the line;
  band below is cloth-green with cream title + goose-yellow subtitle.
- P1 badge (same geometry as W46/W47/W48): `日本語版　VOL.6　大の里　流行語　紅葉　イルミネーション`.
- Section bands are cloth-green with cream text; side boxes have a
  light fill (`#f0eee5`) and no stroke; captions in GREY; section
  rules olive.
- P1 lead headline (12 chars whitespace-stripped, cover.mjs LIMITS
  headline for CJK is 30): 「大の里、13勝2敗で優勝」.
- Explanation layer: Japanese articles (です・ます, full weekday forms,
  no ruby) + small grey Simplified Chinese glosses/notes/answer notes.
- Exercises: 150 total, continuous numbering 1–150, registry-generated
  P8 answers. Measured: A2 47 · B1 74 · B2 29. By page:
  10/18/18/18/18/18/12/38. By type: 完成句子 50 · 单选 51 ·
  完形单选 13 · 词汇配对 12 · 判断对错 11 · 造句 8 · 翻译 4 · 写作 1.
- P8 model text 160 characters (printed range 150–200). The model
  text's weekdays: 1日火 (流行語発表) / 2日水 (FNS) / 3日木 (M-1) /
  5日土 (J1) / 6日日 (家族と紅葉) — all verified with `date -d`
  (Asia/Tokyo): 30 Nov Mon, 1 Dec Tue, 2 Dec Wed, 3 Dec Thu,
  5 Dec Sat, 6 Dec Sun.
- Furniture: `tools/tables.py furniture zh-cn --target ja --week
  2026-W49` errors (`no established furniture column for native
  'zh-cn'`; established: de, es, fr, it, nl, pt) — the W46-established
  furniture strings were reused with VOL.6. No furniture string was
  invented. `tools/tables.py vol 2026-W49` returns vol 6.
- `svglib.py` is the W47 D5 template (JA port; `wrap()` has kinsoku
  NO_START/NO_END handling), copied unchanged except BASE paths.
- Kinsoku gate note: the element-based line-start scan is NOISY on
  the D5 build — per-glyph font routing splits one visual line into
  several `<text>` elements, so an element starting with ）」etc. is
  usually mid-line. W47's own delivered SVGs trip the element scan
  31×. The gate is the LINE-AWARE check in `ja-core-checks.py`
  (elements grouped by baseline y, first glyph of each visual line):
  0 hits for this build.
- P6 title wraps to 2 lines ("Jリーグ、カレンダーの / 革命"):
  same template behaviour as shipped W48 P3 ("黒い金よう日 — 日本の /
  セール") — title() wraps at one column width. Not a defect.

## §2 Lead and page contents

- P1 front, A2 — lead: 大の里九州場所優勝 (13勝2敗, 千秋楽 22 Nov,
  横綱初の連覇) + 流行語大賞発表 (1 Dec 14:00, 東京會舘, TO-FILL
  slot for the winner + top 10) + 紅葉見頃 (東京 30 Nov, 大阪 6 Dec).
  Numbers box 22/13/30/1; trend box (4 topics, dated sources);
  contents; word of the week 連覇; Hiroshige maple photo; buzzword
  mini-feature; briefs (sumo / 紅葉 / NHK杯 TO-FILL); lightning
  quiz ex 7–10. Lead fill-ins ex 1–6.
- P2 life, A2 — 冬ボーナス (公務員支給日 10 Dec, 民間 +3.0%予測,
  平均 vs 中央値) + 映画の日 (1 Dec) + 年賀状 (例年日程, 2026年は
  日本郵便の発表で確かめる注記つき). Words strip
  ボーナス/支給日/映画の日/年賀状. Ex. 11–28.
- P3 culture, A2→B1 — FNS歌謡祭第1夜 (2 Dec) + 紅白出演者発表
  (13 Nov, 41組, 初出場7組) + イルミネーション; Tokyo Tower
  illumination photo; culture calendar box (1火 / 2水 / 3木 /
  4金・5土・6日 / 6日 / 9水予告). Ex. 29–46.
- P4 sport, B1 — Sumo Kyushu basho final (千秋楽 22 Nov, 決定戦,
  豊昇龍 9勝6敗, 熱海富士 11勝4敗, 若元春 13勝2敗, 大の里来年目標
  14勝・全勝優勝) + NHK杯 TO-FILL strip + J1第18節 TO-FILL strip
  (秋春制, 最終節ではない). No photo (the sumo triptych is on P7,
  where the language focus is). Ex. 47–64.
- P5 youth, B1 — M-1準決勝 (3 Dec, 30組, 史上最多12,663組,
  決勝進出 TO-FILL) + 若者の流行語 + Best Artist 2026 回顧
  (28 Nov) + Arashiyama photo. Ex. 65–82.
- P6 deep read, B2 — Jリーグ秋春制 (2023年12月決定, 2026-27から,
  2027年6月7日閉幕, 天皇杯決勝 2027年1月1日) + labelled REAL-DATA
  chart (J1 15節後の勝ち点: FC東京 36 / サンフレッチェ広島 31 /
  柏レイソル 31 / 町田ゼルビア 30 / ヴィッセル神戸 27 /
  鹿島アントラーズ 24; bars at x=338, width points×22; source line
  cites the standings — real data, NOT practice data; ex 93 tests
  exactly this: 36−31=5) + 冬ボーナス深読み (大企業 5.2–5.4か月
  vs 全産業 年間 4.5–4.7か月). Ex. 83–100.
- P7 language focus, A2/B1/B2 — Language columns (冬のボーナスと
  紅葉のことば; 流行語のことば; 秋春制のことば), error clinic ×4,
  frame 『〜は、〜に発表されます』, readers' corner (editor's
  example + JA/ZH disclosure, see §4), 8 golden phrases, VOL.7
  teaser. Kuniyoshi sumo triptych. Ex. 101–112.
- P8 assessment + writing + all keys — A chronicle cloze 8, B MC 8,
  C reading about ユウ 4 (火 1日流行語 / 水 2日FNS / 木 3日M-1 /
  日 6日大阪紅葉), D sentence building 4, E translation JA→ZH 4
  (unified direction), F matching 4, G FNS-dialogue cloze 5,
  H writing 『私の12月の楽しみ』 (150–200字). Ex. 113–150.

## §3 Trend sources (all facts sourced, 23 Nov 2026 research)

- **Sumo Kyushu basho champion** (Fukuoka Kokusai Center, 千秋楽
  22 Nov): Ōnosato 13–2, beat Hōshōryū by oshidashi in the final
  bout, tied with Wakamotoharu 13–2, beat Wakamotoharu by
  watashikomi in the playoff. 2nd straight basho, 7th title,
  first back-to-back as yokozuna, first Kyushu title (previous:
  Aki basho). Hōshōryū 9–6; Atami-fuji 11–4; Wakamotoharu 13–2.
  Ōnosato 23 Nov press: next-year goal 14 wins / undefeated title
  (reported as a stated goal, not a result).
  Sources: trend-ja.md §1.2 (Sports Hochi 22 Nov, Sanspo 23 Nov,
  Tokyo Sports).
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
  film July 2026; 好きすぎて滅！ = M!LK song; モナキ = vocal group,
  Kōhaku debut + FNS appearance. **Results UNKNOWN at build time
  (23 Nov) — P1 + P5 carry TO-FILL slots, see §10.**
- **Foliage**: Japan Meteorological Corporation 3rd (final)
  forecast (4 Nov 2026): maple Tokyo 30 Nov, Osaka 6 Dec, Kyoto
  14 Dec, Nagoya 4 Dec, Fukuoka 10 Dec; ginkgo Tokyo 29 Nov, Osaka
  27 Nov, Kyoto 30 Nov. Famous-spot forecast (JMC, 11 Nov):
  Arashiyama ~17 Nov, Rikugien ~1 Dec, Mt. Takao ~15 Nov.
  Wording kept as forecast (予報), never written as confirmed peak.
- **Winter bonus**: Dai-ichi Life Research Institute forecast
  (6 Nov 2026): private-sector winter bonus +3.0% YoY, 6th straight
  year of growth; 2025 winter actual average 424,889 yen (MHLW).
  National Personnel Authority recommendation 7 Aug 2026: civil
  servants' annual bonus 4.65 → 4.70 months; cabinet decision
  9 Oct 2026 to implement as recommended. JR East 12 Nov: winter
  bonus average 1,206,300 yen, 3.2 months, paid 3 Dec — company
  record. Median is in the 300,000-yen range (average ≠ everyone's
  amount — stated explicitly in the article and exercises).
  Large-firm vs all-industry annual bonus months (5.2–5.4 vs
  4.5–4.7) per trend-ja.md §2 P6-2.
- **映画の日**: 1 Dec every year (Tue in 2026); commemorates the
  first public film screening in Japan 25–29 Nov 1896; established
  1956 by the Japan Film Federation; most cinemas discount that day
  (no uniform price written).
- **年賀状**: dates written as 例年 (usual-year practice): on sale
  ~1 Nov, special New-Year-delivery acceptance from ~15 Dec,
  post by ~25 Dec for 1 Jan delivery. 2026 official schedule NOT
  yet verified — article says to check Japan Post's announcement;
  listed in §10 as to-verify. KFC Christmas 2026 not written at
  all (official schedule unpublished as of 2 Nov).
- **FNS歌謡祭 2026**: Night 1 Wed 2 Dec 18:30–23:18 live, 55th
  edition; hosts Aiba Masaki + Inoue Seika; Night 1 acts incl.
  Snow Man, Number_i, M!LK, Nogizaka46, JO1, Stray Kids, Yuzu,
  Ryokuōshoku Shakai (first batch 36 groups); Night 2 Wed 9 Dec
  18:30–21:54 (preview only). 18:30–19:00 Kanto-local, national
  from 19:00.
- **第77回 NHK 紅白歌合戦**: acts announced 13 Nov 2026: 41 groups,
  7 debuts (=LOVE, CUTIE STREET, Ayumu Imazu, Aぇ! group, EBiDAN,
  マカロニえんぴつ, モナキ); theme 「こえていこう、歌とともに。」;
  hosts Sakai Masato, Ninomiya Kazunari, Ashida Mana, Suzuki Naoko;
  broadcast 31 Dec 19:20–23:45.
- **Illumination**: Tokyo Midtown Hibiya "HIBIYA Magic Time
  Illumination 2026" 12 Nov–28 Feb 2027; Hibiya Park pond lighting
  12 Nov–20 Dec; Roppongi Keyakizaka 5 Nov–25 Dec; Marunouchi
  illumination 12 Nov 2026–14 Feb 2027 (the 25 Dec end applies
  only to the Christmas programmes, e.g. Gyōkō-dōri /
  Street Park / Bright Holiday — NOT to Marunouchi as a whole).
  Corrected per independent proofread D3 (was: "Marunouchi /
  Roppongi Keyakizaka until 25 Dec").
- **M-1グランプリ 2026**: semifinal Thu 3 Dec 16:00, NEW PIER HALL;
  live viewing at 98 AEON cinemas nationwide + streaming; final
  Sun 20 Dec (preview only). Record 12,663 entries; semifinal 30
  groups (Vacuum Jessica, Yarens, Oswald, Miki, Double Higashi,
  Gōkai Captain, Jūkyūnin, Champignons etc.); finalists 9 + 1
  wild card — UNKNOWN at build time, TO-FILL slot (§10).
  Last year's finalists Dondecolte (2nd) and Evers (3rd) both
  stopped before the semifinal — first time ever.
- **Best Artist 2026**: Sat 28 Nov 16:00–17:00 + 19:00–22:54,
  NTV live; theme 「音楽の旅」; host Sakurai Shō (18th straight
  year); 42 acts. Broadcast before the issue week; written as a
  review, no ratings or stage details invented.
- **J1 2026-27 (autumn-spring)**: decided Dec 2023 council;
  season opened 7 Aug 2026, winter break after MD20 (19 Dec),
  resumes 13 Feb 2027, ends 7 Jun 2027 — **December is mid-season,
  NOT the final round** (the "Jリーグ収官" framing in 2025-season
  articles is explicitly rejected in trend-ja.md §4.1). MD18
  (10 matches, 4–6 Dec — corrected per independent proofread D1;
  was: 8 matches, 5–6 Dec): 4 Dec FC Tokyo vs Kawasaki Frontale;
  5 Dec JEF Chiba vs Kashima, Tokyo Verdy vs Kyoto, Urawa vs
  Nagoya, Cerezo Osaka vs Mito, Nagasaki vs Shimizu; 6 Dec
  Sanfrecce Hiroshima vs Vissel Kobe, Gamba Osaka vs Yokohama
  F. Marinos, Kashiwa vs Fukuoka, Machida vs Okayama. Standings after MD15: FC Tokyo
  36, Sanfrecce Hiroshima 31, Kashiwa Reysol 31, Machida Zelvia
  30, Vissel Kobe 27, Kashima Antlers 24 (footalytics). **MD18
  results UNKNOWN — TO-FILL (§10).** Emperor's Cup 106th:
  opened 19 Aug 2026, R16 9 Dec, QF 23 Dec, SF 27 Dec, **final
  1 Jan 2027 (New Year's Day, National Stadium), first in 6 years**.
- **NHK杯 figure skating 2026**: 27–29 Nov, Tokyo (Chōfu, Keio
  Arena TOKYO); GP series final event. Japan: Satō Shun, Nakata
  Rio, Yoshioka Nozomu; Chiba Mone, Aoki Yuna, Yamashita Mako;
  Ilia Malinin also entered. **Results UNKNOWN — TO-FILL (§10).**
  Miura/Kihara (りくりゅう) are NOT on this event's entry list
  and are not written as competing.
- **大谷翔平**: NL MVP announced 13 Nov (Japan time): Ohtani 2nd,
  4th straight year without the NL MVP; 2026: pitcher 8–2, ERA
  1.79; batter .275, 30 HR, 81 RBI; Dodgers missed a World Series
  three-peat. Silver Slugger result NOT verified and NOT written.
  (NOT in this issue's articles: no Ohtani background note was
  printed on P4 — the P4 lead is sumo. Corrected per independent
  proofread D6; the earlier wording wrongly said this was
  "written as a P4 background note".)
- **Calendar**: dates verified with `date -d` (Asia/Tokyo):
  30 Nov Mon, 1 Dec Tue, 2 Dec Wed, 3 Dec Thu, 4 Dec Fri,
  5 Dec Sat, 6 Dec Sun.

## §4 Promises honoured (from W48 JA VOL.5, KIT §10)

1. Buzzword top 10 + grand prize results (announced 1 Dec 14:00,
   Tokyo Kaikan) — **PARTIALLY HONOURED: the announcement is
   covered (P1 + P5) with a dated TO-FILL slot for the winner and
   the 10 names; the result itself did not exist at build time
   (23 Nov) and must be filled on 1 Dec (§10.1).**
2. Readers' letters + best P8 writing (W48 topic
   『私の11月の3連休』): NO real letters or texts are known to have
   arrived (nothing in the task or files evidences any arrival; no
   email checked, per F-MAIL rule). No fabricated readers/letters/
   names/quotes. P7 prints a clearly labelled editor's example PLUS
   on-page disclosure in Japanese and Simplified Chinese stating no
   real letters had arrived by the deadline, promise carried forward
   to VOL.7. The writing topic 『私の12月の楽しみ』 is the new W49
   topic.
3. Foliage peak moving to Osaka (~6 Dec) and Kyoto (~14 Dec) — P1 +
   P3 + P7 + P8 (Osaka 6 Dec); Kyoto 14 Dec only in the P7 VOL.7
   preview (JMC 3rd forecast: Tokyo maple 30 Nov, ginkgo 29 Nov;
   Osaka maple 6 Dec, ginkgo 27 Nov; Kyoto maple 14 Dec).
4. Sumo final champion (22 Nov) — **HONOURED: Ōnosato 13–2,
   reported in full on P1 + P4** (coordinator ruling 2026-11-16:
   reported in VOL.6, not patched into VOL.5).

## §5 Golden phrases (each exactly 2× in the whitespace-stripped text)

1. 「1日（火よう日）は、流行語の発表の日です。」(P1)
2. 「大の里は、13勝2敗で優勝しました。」(P1)
3. 「冬のボーナスは、12月に支給されます。」(P2)
4. 「FNS歌謡祭は、2日（水よう日）です。」(P3)
5. 「M-1の準決勝は、3日（木よう日）です。」(P5)
6. 「Jリーグは、秋春制になりました。」(P6)
7. 「紅葉の見頃は、大阪へ移っています。」(P1)
8. 「12月は、イルミネーションの季節です。」(P3)
Recount after final SVG build: 8× exactly 2 — bare-sentence recount
on the whitespace-stripped SVGs (`ja-core-checks.py` BARE lines).
Counting note: the bare sentence is what occurs twice (article +
P7 golden-phrases box). The `ja-core-checks.py` quote list includes
the 「」 brackets, so it counts 1× (P7 box only) — that is the same
counting convention as W46/W47/W48, not a missing occurrence.
Near-duplicate traps avoided in source: P4 para 1 uses
「大の里が優勝しました。13勝2敗です。」 (different sentence)
for phrase 2; P7 A2 column uses 「12月になると、イルミネーションが
始まります。」 for phrase 8; P7 B1 column uses
「トップテンは、12月1日に発表されます。」 for phrase 1; P7 B2
column never uses phrase 6 verbatim; P8 D/E answers reword every
golden sentence (e.g. D key 「FNS歌謡祭は12月2日です。」,
E source 「公務員のボーナスは、12月10日に支給されます。」).

## §6 Images

Five images, all PD/CC0, verified against the Wikimedia Commons API
on 2026-11-23 (byte sizes match the downloaded originals; the two new
images were downscaled from 1280 px thumbnails to 1200 px wide).
Full credits in `assets/CREDITS.md`. P1 hiroshige-maple.jpg (Utagawa
Hiroshige, "People under maple trees by a stream", public domain);
P3 tokyo-tower-illumination.jpg (Tokyo Tower Christmas illumination,
Syced, CC0, 2024); P5 arashiyama7534.jpg (Togetsukyo + autumn
mountains, lumoplank, CC0 — reused W48 copy, byte-identical); P7
sumo-kuniyoshi.jpg (Utagawa Kuniyoshi sumo triptych, public domain,
Google Art Project — reused W48 copy, byte-identical); P8
arashiyama7553.jpg (red maple close-up, lumoplank, CC0 — reused W48
copy, byte-identical). P2 carries no photo. P4 carries no photo (the
sumo triptych is on P7). P6 carries no photo (it carries the
labelled real-data chart). No CC-BY/CC-BY-SA image was used.

## §7 Proofread record

- Builder self-check: no FLOW OVERFLOW / HEAD TOO WIDE warnings
  (final run, run3.log).
- Kinsoku line-aware hits: 0 (see §1 note — the element-based scan
  is noisy on the D5 build; W47's own delivered SVGs trip it 31×).
- P6 chart: labels end x≤283.2, bars start x=338 — clear.
  `ja-core-bandscan.py`: top strip no collisions; chart labels
  ink-end 161.8–283.2, all < bar start 338. Chart rects:
  (1540,792), (1584,682), (1628,682), (1672,660), (1716,594),
  (1760,528) = 36/31/31/30/27/24 points × 22.
- Full text dump proofread (1094 visual lines, P1–P8, grouped by
  baseline from the SVGs) in 2 rounds (see §11). All dates/weekdays
  (30 Nov Mon – 6 Dec Sun + 22/23/28/29 Nov + 1/9/13/19/20/31 Dec
  + 2027 dates), sumo facts vs sources, chart arithmetic
  (36−31=5, 31−24=7), all 150 keys vs stems re-verified against
  the printed P8 answers (numbering 1–150 continuous, page grouping
  correct), E section unified to JA→ZH.
- Round-1 defects fixed (3): (a) P8 ex 48 note inverted the final
  bout ("战胜大之里" → "输给大之里", Hōshōryū lost to Ōnosato);
  (b) P8 ex 89 note kept the old team name "广岛三箭" after the
  stem was renamed サンフレッチェ広島 (note now "广岛31分");
  (c) P1/P4 gloss "渡し込み 渡合" is not standard Chinese
  (now "渡し込み 相扑招式"). All three verified present in the
  rebuilt dump; no other findings in round 2.
- P7 layout fix (before round 1): first build's teaser box ended
  y=2645.2, crossing the footer line (2596). Fixed by shortening
  the readers'-corner texts and cutting golden-phrase row spacing
  132→124; teaser now ends 2553.7 (< 2560).
- Occlusion audit (`tools/occlusion_audit.py`, selftest 6/6 classes
  fired, clean controls silent): **0 flags** on the final SVGs
  (`occlusion.json` in scratch-ja).
- Card PNG visual check (after render): all 8 cards viewed one by
  one. First render (12:22–12:23): 2 factual defects found (see
  §11 Round 4) — fixed in source, SVGs rebuilt, re-rendered.
  Second render (12:44–12:46): the 3 changed cards (p4/p5/p8)
  re-viewed — P4 box item wraps cleanly with no collision, P5/P8
  captions read 17日; the other 5 cards are byte-identical to the
  first render and were already verified. No overflow/overlap,
  footers correct on all 8, images match captions, P6 chart bars
  proportional (36 > 31 = 31 > 30 > 27 > 24).

## §8 Gates (all green; render under the w49 lock — see note)

Text-level gates (all with `tools/venv/bin/python`):
- run.py: TOTAL 150, A2 47 / B1 74 / B2 29, pages
  10/18/18/18/18/18/12/38, model 160 chars, 0 FLOW OVERFLOW /
  0 HEAD TOO WIDE (final run; P7 teaser ends y=2553.7, bottom 2560).
  Re-verified after the D1–D6 fix (run5.log): same counts, 0 warnings.
- ja-core-checks.py: 8 golden phrases BARE exactly 2× each;
  kinsoku visual-line-start hits 0; P6 chart rects verified.
  Re-verified after the fix (checks5.log): same.
- ja-core-bandscan.py: top strip no collisions; chart labels clear.
  Re-verified after the fix (bandscan5.log): same.
- Occlusion audit: `tools/occlusion_audit.py` — 0 flags
  (`occlusion.json` in scratch-ja; selftest 6/6). Re-verified after
  the fix (occlusion5.log): selftest 6/6, 0 flags.
- P8 extract: `tools/p8.py extract --total 150` — noted set 150/150
  (`p8-extract.json` in scratch-ja; re-verified after the fix,
  p8-extract5.json).
- Freeze baseline: `tools/freeze.py baseline` — 8/8 SVGs
  byte-identical on rebuild (p1 `43fdeb87…`, p2 `1cd4c3ae…`,
  p3 `541882dc…`, p4 `39ba7d6f…`, p5 `0caf0961…`, p6 `2cd55caf…`,
  p7 `482b106a…`, p8 `5c307fd5…`; `tools/scratch/baseline-ja-w49`).
  (p3/p4/p6/p8 hashes changed at the D1–D6 fix; p1/p2/p5/p7
  unchanged from the proofread build; see §11 Round 6.)
- Export: `2026-w49-ja-zh-cn.text.md` re-exported from the fixed
  SVGs (4570 lines, 49,455 bytes).
  SHA-256 `71ba091d495ea8c7475dbf8b1fb433c1f19fbc656d6befb8780c01800da9d60b`.
  Exercise numbering 1–150 verified programmatically against the
  SVGs: 150 found, 0 missing.

Render-level gates (fix render, 2026-11-23 13:12–13:17 UTC, lock
acquired after core-it-w49-fix released; available memory at lock
time 1405 MB):
- `render.py` → 8 card PNGs + print PDF `Lucerna-VOL6.pdf`,
  19,267,433 bytes, 8 pages, 1462.5×2025 pts.
  SHA-256 `53f45aabf0204f076317d76a93d4841ee27a584a348da1aa8ceafd32b052396d`.
- `tools/webpdf.py` → web PDF `Lucerna-VOL6-web.pdf`, 3,444,827 bytes
  (< 7 MB), 8 pages, 46,582 text bytes (webpdf log).
  SHA-256 `c08d2d834a0c91acc1280c82cbe592a478f0d768a7bea2a08f64c069ccbe728e`.
- Text layers: print vs web pdftotext -raw 45,531 bytes each
  (20,345 chars each), byte-identical (print5.txt / web5.txt).
- P8 minimum font size: 9.975 pt — above the 9.75 pt floor.
  Tm-matrix measurement of print PDF p.8 via PyMuPDF
  (1353 spans, 0 below 9.75 pt).
- `tools/p8.py compare` (core P8 vs itself, self-consistency):
  status CLEAN, missing=[] extra_count=0 uncertain=[] keydiff=[].
- All 8 card PNGs visually checked (see §11 Round 6).
- Superseded render (before the D1–D6 fix): print PDF
  19,267,369 bytes, web PDF 3,444,802 bytes / 46,423 text bytes,
  SHA-256 print `d499ea00…` / web `b60d8d4e…` — do NOT use those
  hashes. Superseded first render (before the Round-4 fix): print PDF
  19,267,364 bytes, web PDF 3,444,800 bytes / 46,420 text bytes —
  do NOT use those hashes either.

Render-lock note: the w49 lock was held by core-zh-cn-w49 from
12:02:40 UTC while this build waited (5 s polling, per the 2026-11-17
tight-polling rule); core-ko and core-de rendered concurrently
WITHOUT the lock during the wait (observed in `ps`, not touched).
Wait round 1 (10 min, 120 tries) aborted at 12:21 without the lock;
round 2 acquired it after core-zh-tw-w49 released at ~12:21:40
(available memory at lock time 1213 MB, just above the 1.2 GB gate),
rendered (render exit=0, print PDF 19,267,364 bytes; web PDF
3,444,800 bytes, 46,420 text bytes) and released it at 12:25 —
core-pt-w49 took it immediately after. After the Round-4 fix the
SVGs changed, so a re-render was queued (round 3): waited behind
core-zh-tw-w49's second hold (12:37:03), then core-pt-w49
(12:40:11, held ~5 s) and core-en-w49 (12:40:16); acquired at
try 68 (~12:44, memory at lock 1327 MB), rendered (print PDF
19,267,369 bytes; web PDF 3,444,802 bytes, 46,423 text bytes),
released ~12:46. Note: several languages rendered their cards
WITHOUT the lock during these waits (ko, de, en, zh-tw re-render
observed in `ps`); this build always waited for the lock.
This build waited in queue and rendered only after acquiring the
lock — never touching another agent's lock.

## §9 Reproduction

- Build: `tools/venv/bin/python run.py` in
  `production/2026-w49/core-ja/` (writes `svg/*.svg`, `cards/*.json`).
- Render: `tools/venv/bin/python render.py` (cards PNG + print PDF
  `Lucerna-VOL6.pdf`) — requires the w49 render lock +
  ≥ 1.2 GB available memory.
- Web PDF: `tools/webpdf.py` (see §8).
- Checks: `tools/venv/bin/python ja-core-checks.py`
  (golden phrases + kinsoku + chart rects; dumps
  `hidden_files/w49/scratch-ja/ja-core-text.txt`),
  `tools/venv/bin/python ja-core-bandscan.py`.
- Proofread dump: `hidden_files/w49/scratch-ja/lines.py` groups SVG
  `<text>` elements by baseline y into visual lines
  (`ja-core-lines.txt`, 1094 lines).
- Export: `python3 hidden_files/w49/scratch-ja/export-textmd-core.py
  <core-dir>` → `2026-w49-ja-zh-cn.text.md` (SVG `<text>` elements
  in document order — never from the PDF; W47/W48 exporter pattern).
- ABSTRACT.txt: one line, Simplified Chinese (W47/W48 precedent),
  no ASCII double quotes.
- Sources: `content12.py` (P1+P2), `content34.py` (P3+P4),
  `content56.py` (P5+P6), `content7.py` (P7), `content8.py` (P8);
  `bslib4.py`, `svglib.py`, `run.py`, `render.py` copied from W48
  core-ja (read-only source; W48 files untouched).

## §10 TO-FILL slots (fill after the dated events — NEVER invent)

All slots are printed as visible `___` blanks + a `TO-FILL` note in
the issue, and are listed here for the coordinator's fill round.
No exercise depends on any slot (all keys are already fixed).

1. **流行語大賞の結果** (fill after 1 Dec 14:00 JST): P1 para 2 —
   大賞名 + トップテン10語. Sources: official announcement +
   NHK/共同速報. Do NOT write the prediction (りくりゅう本命) as
   the result. Official formal name to confirm (ユーキャン vs
   T&D保険グループ).
2. **NHK杯の結果** (fill after 29 Nov): P1 briefs + P4 closing
   strip — 各項目の名次. Sources: 日本滑聯/ISU official results.
   りくりゅう is NOT in this event — never write them as competing.
3. **J1第18節の結果** (fill after 4–6 Dec): P4 closing strip —
   10試合の結果. Sources: Jリーグ official. Reminder: 2026-27 is
   autumn-spring; MD18 is NOT the final round (season ends
   7 Jun 2027).
4. **M-1決勝進出者** (fill after 3 Dec): P5 para 3 — 決勝に進む
   9組 + 敗者復活1組. Sources: M-1 official / Oricon / Natalie.
5. **年賀状2026年公式日程** (verify on Japan Post's site):
   P2 writes only 例年 dates (発売 ~1 Nov, 特別受理 ~15 Dec,
   投函締切 ~25 Dec) with an explicit "2026年の日程は、日本郵便の
   発表で確かめましょう" note. If the official 2026 dates differ,
   correct the three dates in the fill round.
6. **GP花滑总决赛正式日期** (ISU official; 12月9–12日 vs
   12月10–13日两说): NOT in this issue except as a VOL.7 preview
   item — confirm before VOL.7, do not print either date as fact.

## §11 Fix record — proofread rounds (builder, 2026-11-23)

- Round 0 (build): first run.py TOTAL 150; one layout defect:
  P7 teaser box ended y=2645.2, crossing the footer line (2596).
  Fixed by shortening the readers'-corner texts (letter −1 sentence,
  disclosure + Chinese note tightened) and cutting golden-phrase row
  spacing 132→124; re-run: teaser ends 2553.7, no OVERFLOW /
  HEAD TOO WIDE; TOTAL 150 unchanged; BARE 8× exactly 2; kinsoku 0.
- Round 1 (full dump proofread, 1094 visual lines): 3 defects found
  — P8 ex 48 note inverted the final bout; P8 ex 89 note kept the
  old team name; P1/P4 gloss "渡合" is not standard Chinese.
  All three fixed in source (content34/56/12) and rebuilt (run3).
  All dates/weekdays, sumo facts vs sources, chart arithmetic
  (36−31=5), all 150 keys vs stems, numbering 1–150, E section
  JA→ZH re-verified; no other findings.
- Round 2 (re-run after the 3 fixes): run.py TOTAL 150 unchanged;
  BARE 8× exactly 2; kinsoku 0; chart rects 36/31/31/30/27/24;
  no overflow. The 3 fixed strings confirmed present in the
  regenerated dump; "渡合" / "最后一场战胜" 0 occurrences.
- Round 3 (mechanical gates, same day): freeze baseline 8/8
  byte-identical; p8 extract 150/150; p8 compare CLEAN; occlusion
  audit 0 flags (selftest 6/6). Render under the w49 lock: first
  render 12:25 (superseded — see §8 lock note); final render
  12:46, hashes in §8.
- Round 4 (visual card review AFTER the first render, 8 cards
  viewed one by one): 2 factual defects found, both fixed in source
  and rebuilt (run4) —
  (a) P4 「横綱の15日間」 box: 「初日●、その後13勝2敗で優勝」
  is arithmetically false (after a day-1 loss only 14 bouts remained;
  the post-day-1 record was 13–1, not 13–2). Fixed to
  「初日●、それでも13勝2敗で優勝」. Day-level facts re-verified
  against the Nikkan Sports star table: Ōnosato lost day 1 (vs
  Yoshinofuji) and day 10 (vs Atami-fuji); day 9 (16 Nov) Ōnosato ○,
  Hōshōryū ● (lost to Atami-fuji, 5th loss) — the record box
  (初日/9日目/千秋楽/決定戦) is correct as printed.
  (b) P5 + P8 Arashiyama peak "11月26日ごろ" was the Weathernews
  figure carried over from W48 (W48 P5, sourced to Weathernews
  8 Nov); the W49 trend pool records the JMC forecast (11 Nov):
  Arashiyama ~17 Nov (tenki.jp spot page: 見頃予想 11/17～;
  Weathernews itself later revised to ~24 Nov). Fixed to 17日 in
  all 3 places (P5 article, P5 caption, P8 caption); no exercise
  key depends on the date (verified: only those 3 occurrences).
  Re-gates after the fix: run4 TOTAL 150 unchanged, BARE 8×2,
  kinsoku 0, chart rects unchanged, freeze 8/8 (new p4/p5/p8
  hashes in §8), p8 extract 150/150, compare CLEAN, occlusion
  0 flags; lines dump re-verified (「それでも13勝2敗で優勝」、
  「11月17日ごろから見頃です」、captions present; 「その後13勝」/
  「26日ごろ」 0 occurrences). Note: the P4 box item now wraps
  to 2 lines ("…で" / "優勝") — re-check the re-rendered P4 card
  for the box height; text.md re-exported (49,282 bytes,
  SHA-256 `519a28ea…`).
- Round 5 (re-render + final visual check, same day): re-rendered
  under the w49 lock (round 3, see §8 lock note): print PDF
  19,267,369 bytes (SHA-256 `d499ea00…`), web PDF 3,444,802 bytes
  (SHA-256 `b60d8d4e…`), 46,423 text bytes, multiset diff +0/−0,
  P8 min font 9.975 pt. All 8 cards viewed; the 3 changed cards
  (p4/p5/p8) confirmed fixed with no new defect; the other 5 cards
  byte-identical to the first render. No further findings.
- Round 6 (independent proofread D1–D6 fix, 2026-11-23, builder
  self-check after the fix — NOT a final sign-off; second
  independent round still required per SOP §8): all 6 items fixed in source and
  re-verified item by item (see fix list below); full rebuild
  (run5) + full re-gates + full re-proofread of the rebuilt issue.
  - D1 (J1 MD18, 10 matches 4–6 Dec): verified against Nikkan
    Sports J1 schedule (MD18: 4 Dec FC Tokyo–Kawasaki F;
    5 Dec 5 matches; 6 Dec 4 matches incl. Machida–Okayama)
    and DAZN schedule (6 Dec Machida vs Okayama 16:00);
    weekdays verified `date -d` Asia/Tokyo (4 Fri / 5 Sat /
    6 Sun). Fixed in 5 places: P6 article para (now lists all
    10 matches by day), P6 chart caption ("12月4日から6日"),
    P4 closing strip ("12月4日（金よう日）から6日（日よう日）
    まで第18節", TO-FILL "12月4日・5日・6日以後"), P3
    calendar ("4日（金）・5日（土）・6日（日）J1第18節"),
    P8 ex 117 stem ("J1の第18節の5日は、12月5日（___）です",
    key A 土 still correct). KIT §3 (MD18 list) + §10.3
    ("8試合" → "10試合", fill after 4–6 Dec) updated.
  - D2 (P4 orphan head): deleted `f.head("千秋楽までの星取")`
    (content34.py); the record box keeps its own title
    「九州場所の記録 千秋楽まで」. Re-rendered P4 card viewed:
    box sits clean at the top of the middle column, left column
    ends with the gloss box, no orphan, no new blank gap.
  - D3 (Marunouchi illumination): verified (Marunouchi
    12 Nov 2026–14 Feb 2027; Keyakizaka 5 Nov–25 Dec 2026).
    P3 para now splits the two: Keyakizaka until 25 Dec,
    Marunouchi until 14 Feb 2027. KIT §3 corrected.
  - D4 (ex 139 note): "11月5日" occurs only on P1 (verified
    in the rebuilt dump); note changed "对照第5版" → "对照第1版".
  - D5 (bonus months): P6 para now reads "大企業は年間5.2か月
    から5.4か月、全産業は年間4.5か月から4.7か月です。"
    KIT §2 P6 line likewise marked 年間.
  - D6 (KIT Ohtani note): KIT §3 corrected — no Ohtani
    background note was printed on P4 ("大谷" 0 occurrences in
    the 8 SVGs, re-verified in the rebuilt dump); the earlier
    wording wrongly claimed it was written as a P4 note.
    No article text changed.
  - Old strings verified 0 occurrences in the rebuilt dump:
    「千秋楽までの星取」「丸之内や六本木」「对照第5版」
    「12月5日（土よう日）と6日」「8試合」.
  - Re-gates after the fix (scratch-ja run5/checks5/bandscan5/
    freeze5/p8-extract5/p8-compare5/occlusion5/render5/webpdf5/
    print5.txt/web5.txt): run TOTAL 150 unchanged, 0 overflow;
    BARE 8×2, kinsoku 0, chart rects unchanged; freeze 8/8
    (new p3/p4/p6/p8 hashes in §8); p8 extract 150/150,
    compare CLEAN; occlusion 0 flags (selftest 6/6); text
    layers print==web byte-identical (20,345 chars); P8 min
    font 9.975 pt.
  - Full re-proofread of the rebuilt issue: 1110-line visual-line
    dump read end to end; all 150 answers re-checked against
    stems (incl. chronicle weekday keys 113–120: 月/火/水/木/
    土/日/日/日 all correct); 8/8 cards viewed (changed p3/p4/
    p6/p8 confirmed fixed, unchanged p1/p2/p5/p7 byte-identical
    to the proofread build and clean). **No new defects found
    in this self-check.** Final sign-off still requires the second
    independent proofread round (coordinator to dispatch).
