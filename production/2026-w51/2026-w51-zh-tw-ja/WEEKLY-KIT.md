# WEEKLY-KIT — W51 zh-tw-ja (VOL.8)

## 1. Edition identity

- **Pairing:** zh-tw × ja — Traditional Chinese text, explanations in Japanese.
- **Issue week:** Mon 2026-12-14 to Sun 2026-12-20. VOL.8 (frontmatter vol = 8,
  `production/volumes.json` already allocates `2026-W51: 8`).
- **Slug:** `2026-w51-zh-tw-ja`. Edition dir:
  `production/2026-w51/2026-w51-zh-tw-ja/`.
- **Source:** `production/2026-w51/core-zh-tw/` (final build 7; print
  12,312,613 B SHA `9694782cb4738265aba4571e09af2f17805a7b91a2e0c97bc4dd565be15155ba`,
  web 2,417,519 B SHA `ae6c287c8800d3093767c4e6f2b961e15b338d59bdfc02820a45e6cff97f8ead`;
  independent round-3 proofread with 0 issues). The core is FINAL — do not modify it.
- **Reference (same pair, last week):**
  `production/2026-w50/2026-w50-zh-tw-ja/` (structure, masthead/badge,
  explanation style, Japanese conventions).
- **Scratch/logs:**
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-zh-tw-ja-dec07/`
- **Built:** 2026-12-07 by the W51 fan-out builder (subagent, parent
  orchestrator); content complete and all gates green, but the builder's
  session errored during the final render. Render + final gates completed
  the same day by the render agent (this KIT's §6 records both). Do NOT
  commit/push from this build; insert/publish is the coordinator's step.
- **Fix build 6:** 2026-12-08 cascade fix by the cascade agent — core
  builds 6+7 P5 dates + Monet caption, round-1 D2 legend spacing, and the
  two P2/P3 widows (full detail in `FIX-LOG.md`). This edition is now
  build 6; §5/§6 record its SHAs and gates. A fresh independent proofread
  (round 2) is the coordinator's next dispatch.
- **Fix build 7 (冬至 date):** 2026-12-08 by the fix agent — a sibling
  edition's proofread caught a factual error also present here: the P7
  VOL.9 preview said 冬至12月21日 (the UTC date). The solstice instant
  is 2026-12-21 20:50 UTC = 2026-12-22 04:50 Taiwan time (CWA; Taipei
  Astronomical Museum 2026 almanac; Hong Kong Observatory likewise Dec
  22), so `content7.py:141` now reads 冬至12月22日 — byte-identical to
  the corrected core string (core build 8, verified in
  `core-zh-tw/content7.py:141`). This edition is now build 7; §5/§6
  record its SHAs and gates. The 平安夜 full moon Dec 24 was verified
  correct (full moon 01:28 UTC / 09:28 Taiwan time Dec 24, largest since
  2018) and NOT changed. Build-6 fixes (D2 legend U+3000, P2/P3 widows)
  re-verified intact in the new render. Full detail in `FIX-LOG.md`.
- **Fix build 8 (Hi-Life + spoonbill cascade):** 2026-12-08 by the
  cascade fix agent — two core-inherited defects from core build 9
  (independent round-6 proofread FINAL, 0 issues): (1) Hi-Life 福袋開賣
  12月9日 → **12月1日** (para, Japanese gloss, fiche; registration
  Dec 9–Feb 17 and Feb 19 draw unchanged); (2) black-faced spoonbill
  全球約三分之一 → **四分之一** (2026 census: global 7,746, Taiwan
  4,719, Tainan 2,034 = 26.3%; para, gloss, B2 單選 key B→C, B2 完成
  句子 key, fiche, P8 B2 單選 key B→C; option B 三分之一 stays as a
  distractor in both MCQs). 冬至12月22日 re-verified intact
  (12月21日 0×); build-6 D2 fixes re-verified intact. This edition is
  now build 8; §5/§6 record its SHAs and gates. Full detail in
  `FIX-LOG.md`.
- **Fix build 9 (Hi-Life 10-share mechanism + KIT MCQ balance):**
  2026-12-08 by the cascade fix agent — round 4 independent proofread
  (NOT FINAL, 2 issues) on build 8: (1) the 10-share prize was wrongly
  written as part of the serial-number registration draw (para, Japanese
  gloss, fiche) — now split into the two real mechanisms from core
  build 10 (independent round-8 proofread FINAL, 0 issues): 第一重
  登錄序號抽 = 台積電股票 1 張 (2 名) + 現金 1 萬元 (20 名), drawn
  Feb 19, 2027 15:00; 第二重 開卡立即抽 = 台積電股票 10 股 (300 名),
  revealed at card opening, no registration, unrelated to Feb 19
  (fiche box enlarged 470 → 570, as in the core; ex. 70 key C and
  ex. 76 key 2月19日 untouched); (2) KIT §5 MCQ key balance was the
  stale build-7 figure — recount gives **A 27 / B 25 / C 27**. 冬至
  12月22日, Hi-Life 12月1日開賣, spoonbill 四分之一, 平安夜 12月24日
  all re-verified intact. This edition is now build 9; §5/§6 record
  its SHAs and gates. Full detail in `FIX-LOG.md`.
- **Masthead:** `Lucerna 繁體中文週報 VOL.8 流星雨 雙片對決 馬拉松` (same as
  core).
- **Top strip (P1):** left `VOL.8　繁體中文版`, centre `台灣　香港　台湾と香港`,
  right `2026年12月14日至12月20日` (same as core).
- **Badge line (P1, 16pt, GREY):** `繁體中文正文　日本語講解`.
- **Format:** 8 pages (a multiple of 4), 1462.5×2025 pt (1950×2700 px),
  4 columns, newsprint paper #fbfaf6. Same layout, images, charts and
  exercise registry as the core.
- **Traditional Chinese is INDEPENDENT** — written natively for the
  Taiwan/Hong Kong ecosystem, never converted from zh-cn. No simplified-only
  characters (checks.py SIMP_ONLY_HITS []).

## 2. Fan-out method

- Only the explanation layer differs from the core: `f.gloss()` strings,
  exercise notes (4th arg of `q.ex`/`f.ex`/`e.ex`), match answer notes,
  box-title second lines, heads, `f.byline`, band subtitles (Chinese prefix
  kept, English tail → Japanese), `instr="Fill in"` → `"穴埋め"`,
  `instr="Match"` → `"組み合わせ"`, P7 `expl()` (Chinese word forms kept in
  parentheses), error-clinic 3rd elements, sentence-frame grey note,
  readers'-corner grey note, P7 quote glosses + `"p. N"` → `"(Nページ)"`,
  P8 heads/keys header/`"— Page {pg} —"` → `"— 第{pg} —"`, F-strip `"Writing"`
  → `"書いてみよう"`, `"範文："` → `"モデル解答："`, reg_ex note → Japanese
  f-string with `{NCHARS}字`. `bslib4.py`: footer
  `Lucerna　繁體中文週報 VOL.8　繁體中文正文　日本語講解` +
  `第{n}ページ／全{total}ページ`; gloss prefix `Notes｜` → `注釈｜`.
  `render.py`: print PDF renamed to `Lucerna-VOL8-zh-tw-ja.pdf`.
- Applied by `translate_ja.py` in the scratch dir: **288 replacements**
  (content12 54, content34 63, content56 61, content7 49, content8 50,
  bslib4 3, svglib 6, render.py 1, checks.py 1), each count-asserted before
  applying (log `translate.log`: `ALL TRANSLATIONS APPLIED`).
- All Traditional Chinese target text, exercise stems, keys, numbers, dates
  and facts are byte-identical to core build 5 (freeze diff §6: every
  removed/added string is explanation-layer or a wrap fragment of it).
- Japanese-layer conventions (from W50 precedent): Japanese sentences end
  with 。 (U+3002). 国/学 are standard Japanese shinjitai kanji (国際/国家/
  学ぶ), not simplified-only characters — removed from the checks.py set.
  Prices in Japanese notes as 元 with 当日券/当日 qualifier where the core
  says 全票 (advance 400 / day-of 500; the number 500 is correct and
  consistent between gloss and note). Team transliterations:
  勇士→ブレーブス, 領航猿→パイロッツ, 獵鷹→ファルコンズ, 戰神→マーズ,
  國王→キングス, 海神→アクアス, 攻城獅→ライオンズ; 洋基工程 and 特攻 kept
  in kanji. People/places: 周杰倫 kept as 周杰倫 (ex. 71 key unchanged),
  劉德華→劉徳華, venue 紅館 rendered 紅磡体育館 (formal name),
  3200法厄同→3200ファエトン, 紅館→紅館, 啟德→啓徳, 亞博→亞博.

## 3. Fit fixes after the first builds (Japanese layer only, never the layout)

1. **P3 FLOW OVERFLOW (build 1 → build 2):** Japanese glosses ran ~230 px
   long; P3-main spilled past the content bottom (`!! FLOW OVERFLOW
   [P3-main]`, ended y=2946 vs bottom 2560). Shortened the four P3 glosses
   (same facts, fewer lines). Build 2: P3-main ends y=2357, zero overflows.
2. **P2 spill (build 2 → build 3):** the P2 「你呢？」 Japanese grey para ran
   3 lines and spilled 14.8 px below its box, crowding the weather box
   below (spill_sweep 2 SPILL). Shortened to 2 lines
   (「暖かい冬はいい？悪い？LINEは電話番号を登録した？書いて送って。」).
   Build 3: 0 SPILL.
3. **Gloss mistranslation (round-1 read → build 5):** P1 gloss 1:
   "台北の河川公園でも見られ" — 河川 is wrong for 河濱公園 (riverside
   park; the article itself says 河濱公園). Fixed to
   "台北の河濱公園でも見られ". Build 5: only p1-front.svg changed
   (sha 8c521acd…); p2–p8 byte-identical to build 3/4.

## 4. Contents by page (same as core; Japanese layer only)

- **P1 — 頭條 The big story.** Lead: Geminids peak Mon Dec 14 22:00, ZHR up
  to 150, moon sets ~21:33, best until 02:00 Dec 15, parent asteroid 3200
  Phaethon. Second story: Dune 3 (Dec 15, Taiwan) vs Avengers: Doomsday
  (Dec 16, Taiwan; US both Dec 18; IMAX to Dune, Avengers first non-IMAX
  with Disney "INFINITY VISION"; Villeneuve disappointed). Rail: meteor
  file, this-week box, word of the week 「極大期」. 10 exercises (A2 1–10).
- **P2 — 生活 Life.** Warm winter late (Dec highs 31–32°C, no first cold air
  mass yet as of Dec 7; Taipei ≤14°C definition; 30-yr average first arrival
  Dec 8; cooling signal ~Dec 14); LINE FB-only accounts must bind a phone
  by Dec 31 23:59 or deletion; 健康幣 redeemable from Dec 1 (1,000+ coins,
  15,000+ outlets, ~960k participants, ~299k at threshold as of Nov 27);
  北區50嵐 price rise Dec 30 (+5, pearl black tea medium now 40). Rain
  photo (CC0). 18 exercises (A2 11–28). Weather box: see §6 TO-FILL.
- **P3 — 文化 Culture.** Dune vs Avengers duel; Monet to Matisse exhibition
  (Fubon Art Museum Dec 12–2027-04-13, Toledo Museum 57 works / 53 artists,
  Monet Water Lilies, Van Gogh, Picasso; presale 400, full 500, culture
  coins); HK concert season (Andy Lau 20 shows from Dec 18 at Hong Kong
  Coliseum; MIRROR 14 shows Dec 11–26 AsiaWorld-Expo; 張杰 Dec 20 Kai Tak;
  Eason Chan 26 shows from Dec 12); Taichung Christmas Carnival Dec 14–
  Jan 3; German Christmas Market Taoyuan Dec 18–20. Monet image (PD).
  18 exercises (A2 29–30, B1 31–46).
- **P4 — 體育 Sport.** Taipei Marathon Sun Dec 20 06:30 (Taipei City Hall
  plaza start, full 9,000 / half 19,000, ~28,000 total, World Athletics gold
  label; Dec 19 Christmas breakfast run ~12,000; bib pickup Dec 17–19
  Huabo); basketball week (Fubon Braves home triple Dec 16/19/20, 4–0 start
  #1; TPBL Dec 17/19/20); HBL playoffs Hsinchu Dec 14–27; WTT HK finals
  Dec 9–13 preview (results to VOL.9). Chart: Dec 16–20 timeline.
  Basketball photo (PD). 18 exercises (B1 47–64).
- **P5 — 青年 Youth.** Spotify Wrapped / YouTube Recap Dec 2–3 (Jay Chou /
  MrBeast top local charts); Threads blueberry post (60k+ likes, ETtoday #1,
  7 cheap alternatives); HK anime exhibitions (Frieren Nov 24–Jan 3 Mong Kok,
  DoReMi 25th from Dec 4, Bocchi from Dec 4 Kai Tak) + 60th 工展會 Dec 12–
  Jan 4 (900+ stalls, $10); 萊爾富 lucky bag (249/bag, 100,000 bags, top
  prize 1 TSMC share, draw Feb 19 2027). Harbour photo (PD). 18 exercises
  (B1 65–82).
- **P6 — 深讀 Deep read.** Warm winter by the numbers (31–32°C, 14°C
  threshold, Dec 8 average) + black-faced spoonbills in Tainan (global ~1/4
  overwinter, Qigu/Xuejia wetlands) + Dec 14–20 timeline chart. 18
  exercises (B2 83–100).
- **P7 — 語言 Language focus.** A2 meteor words （流星雨／極大期／輻射點／
  火流星）, B1 price words （漲價／福袋／兌換／刪帳號）, B2 marathon words
  （封路／起跑／限額／金標籤）; error clinic (3 real mistakes: meteor
  daytime, 50嵐 north-only rise, marathon Dec 19 vs 20); sentence frame
  「越……越……」; readers' corner = editor's example letter (future tense,
  meteor + marathon) + deferral disclosure (see §7); 8 quotes of the week
  verbatim from this issue's articles; VOL.9 preview （冬至 Dec 22, 平安夜
  8-year biggest full moon Dec 24, HBL follow-up, letters + best P8
  writing). Books photo (CC0). 12 exercises (A2 101–104, B1 105–108,
  B2 109–112).
- **P8 — 測驗與答案 Test & keys.** A true/false 6, B big quiz 10, C fill-in
  10, D read-and-answer 5 (Xiaomei Dec 14 meteor plan + Dec 20 marathon
  cheering, future tense), E say-it-in-context 6, F writing 1 (《今晚看流星
  雨》, 120–180 chars; model 140 chars). All 150 keys in page order with a
  short Japanese note each. Notes photo (CC0). 38 exercises (113–150).

## 5. Measured totals

- Exercises: **TOTAL 150** — by level A2 44 / B1 74 / B2 32; by page P1 10,
  P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38; by type 單選 67 /
  完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1.
- MCQ key balance (registry, 79 MCQs: 單選 67 + 完形單選 12): **A 27 /
  B 25 / C 27** — identical to the core (p8 compare CLEAN, keydiff=[]).
- Print PDF `Lucerna-VOL8-zh-tw-ja.pdf`: **14,841,656 bytes**,
  SHA-256 `5432e7ea527720975bc42bcb30966097b911745ad335fcd06fe254e4a1538dd1`.
- Web PDF `Lucerna-VOL8-zh-tw-ja-web.pdf`: **2,596,140 bytes**,
  SHA-256 `d16483d5c17cd9d9965100780666b36d51cdafdc65784a968089d89d50e79bb6`.
- Both PDFs: 8 pages, 1462.5 x 2025 pts. pdftotext `-layout` output
  byte-identical between print and web (98,120 bytes each).
- Text export `2026-w51-zh-tw-ja.text.md`: 61,302 bytes,
  SHA-256 `cf2ab1a11b8ba0c90afcd88d499df47bdb3faf950e90f350f9057c70408acad6`
  (exported from SVG source, never from PDF; re-exported under the render
  lock and verified byte-identical to the proofread copy).
  ABSTRACT.txt: 351 bytes (Japanese, single line),
  SHA-256 `3f0a41b7fc59a0070af9c8ed4e002a6c7c7252bce76e931a311d3d676d724267`
  (unchanged from build 7).
- Cards `cards/*.png` (1950×2700): p1 871,117; p2 1,524,735; p3 1,608,383;
  p4 1,181,970; p5 1,457,163; p6 917,629; p7 1,133,652; p8 1,657,264 bytes.
- SVG hashes (final build 9):
  p1 `8c521acd076c5070020d4f7e4242e06a0f0444b7f5eb0437c19eb01d7bebbc17`,
  p2 `0c1ea715d449598f9ea47eb3d313260687845d4a26b336b2c52be4c067f98a45`,
  p3 `9c738df0fac79773fd515ffcd565e437b47a212a3bac3ce3284e566ca9d7608e`,
  p4 `232cdf57034c52dd8168e8df8d560286f46a21b817b3e050aebf25fcc746740a`,
  p5 `cc2f4183ec9b95b511e586ec9515e2537b1464f20e931ab083770ab66acac144`,
  p6 `1f681cf479063b35646a1eebd0c2856f7a12078b663940acb9f6d77ec1772bad`,
  p7 `49a600459f296e93bf5c6fbeaf8639f76af2f1a6e2cef4f1cb13e5f74772a956`,
  p8 `d32144c6d5cfcfdeaac1b51d34800d030cc142201a5132b79e64ed0e03440865`.
  Only p5 changed vs build 8 (the 10-share fix); p1–p4/p6–p8
  byte-identical, cards p1–p4/p6–p8 byte-identical sizes to build 8.
- P8 last key baseline, MEASURED from PDF span origins (not flow cursor):
  **1918.0 pt** (SVG text y 2557.28 px × 0.75 = 1917.96 pt; re-measured
  on the build-7 print PDF: final `い。` span origin y 1917.96 pt;
  re-measured on the build-8 print PDF: identical 1917.96 pt;
  re-measured on the build-9 print PDF: identical 1917.96 pt);
  footer baseline 1968 pt. Keys fit with 50 pt to spare.
- Font minima (PyMuPDF, both PDFs): per-page [12.0, 11.62, 11.62, 11.62,
  11.62, 12.75, 11.62, 9.75] pt; 0 spans below 9.75 pt (W50 floor; identical
  to core).
- Chart dots: P4 `[188.0, 483.88, 1075.62, 1371.5]` (Dec 16/17/19/20);
  P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]` (Dec 14/15/16/18/20) — exact,
  same as core.

## 6. Gates (all pass)

- run.py final re-run (render agent, under the lock): TOTAL 150; zero FLOW
  OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE. All flows end above their
  bottoms (P8-keys 2387/2560). Post-run SVGs byte-identical to build 5
  (all 8 hashes above).
- checks.py final re-run: PASS — all 8 P7 quotes exactly 2×; SIMP_ONLY_HITS [];
  chart dots exact.
- freeze.py baseline (final re-run, copy): 8/8 SVGs byte-identical
  (reproduced from the sources); core SVGs unchanged by the run.
- freeze.py diff --strict-cjk vs core: rc=1, adjudicated PASS — 4,352 added
  "CJK" characters are kana-dominated (independent recount: 3,008 kana +
  1,129 kanji + 215 punctuation/misc; top: は 240, の 207, る 126, に 117,
  で 103); SIMP_ONLY delta none; 37 added Latin strings are all fragments
  inside Japanese sentences (LINE, Facebook, MIRROR, TPBL, SNS, TO-FILL,
  VOL.9, 14°C/32°C, 17m, Spotify Wrapped, arithmetic/key-line fragments).
  Note: the builder's scratch `freeze-diff.log` says 4,363 — that run
  predates the final P1/P2 fixes (P2 spill fix removed ~10 CJK chars);
  4,352 is the final-build number, verified twice.
- p8.py extract: 150/150. p8.py compare vs core: CLEAN, missing=[],
  keydiff=[].
- occlusion_audit.py: selftest OK, 0 flags.
- boxtitle_check.py: 24 titles, 1,091 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal.
- spill_sweep.py: 42 boxes, 158 candidates, 0 SPILL, 158 OBSERVE
  (adjacency candidates, same non-spill class as the core's 151 OBSERVE).
- render.py RC=0 (lock claimed 16:44:46Z, released 16:58:53Z; waited through
  w51-core-fr-fix-r3 / fanout-en-de-dec07 / w51-fix-zh-tw-pt-d2 /
  fanout-en-it-w51 holders, never touched another holder's lock); webpdf.py
  RC=0 (WROTE 2,588,221 bytes, 54,396 text bytes). The builder's first
  render driver (pid 55244, 15:54:26Z) died with its session before
  rendering; its webpdf.log ("no SVGs in svg", 15:32) was stale — the SVGs
  existed by build 5. No stale lock of mine remains (en-ko-w51 claimed the
  lock 12 s after my release).
- Self-proofread round 1: `proofread-round1.md` — **0 issues** on the final
  build (150 keys re-derived, 150/150 notes + 18/18 glosses read pairwise,
  TO-FILL verified, F-MAIL verified). Independent re-proof is the
  coordinator's separate dispatch (SOP §8).
- Visual card check (render agent, this KIT): all 8 cards viewed — no
  overflow, overlap, cut-off or footer intrusion on any page; P8 keys fit
  (keys end well above the footer); P2 「你呢？」 grey box holds 2 lines
  with the TO-FILL weather box clear below it; P1 gloss reads
  「台北の河濱公園でも見られ」.

### Build 6 gates (cascade fix, 2026-12-08)

- run.py: TOTAL 150; 0 FLOW OVERFLOW / HEAD TOO WIDE. Only p2, p3, p5,
  p8 SVGs changed vs build 5 (hashes in §5); p1/p4/p6/p7 byte-identical.
- checks.py: PASS. p8.py extract 150/150; compare CLEAN, missing=[],
  keydiff=[]. freeze.py baseline 8/8; freeze diff --strict-cjk rc=1,
  adjudicated PASS — 4,351 added CJK (build 5: 4,352; the delta is the
  two 2-char widow removals), kana-dominated; 37 added Latin strings;
  1 added string >40 CJK chars (P8 MODELO reflow fragment, same known
  artifact as build 5).
- occlusion_audit.py: selftest OK, 0 flags. boxtitle_check.py: 24 titles,
  1,091 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal. spill_sweep.py:
  42 boxes, 161 candidates, 0 SPILL, 161 OBSERVE (delta vs 158 is reflow
  shifts only; the two widows at y=232.0 are gone in the new run).
- render.py RC=0 (lock claimed 08:20:11Z, pid 5635); webpdf.py RC=0
  (WROTE 2,591,296 bytes, 54,420 text bytes). Print/web pdftotext
  `-layout` byte-identical (97,446 bytes each). Font minima per page
  unchanged [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75];
  0 spans below 9.75 pt. P8 last key baseline MEASURED from PDF span
  origins: 1918.0 pt; footer baseline 1968 pt.
- D2 legend pixel measurement (cards/p8-test.png, band y 1315–1345):
  ✓ ink ends x=1716, "=" ink starts x=1731 — ~15 px blank gap at
  thresholds 150/180/200 (was 0 px at all thresholds in build 5).
- Self-proofread round (cascade agent): full text export read P1–P8,
  **0 new issues**; diff vs build 5 shows only the intended changes.
- Visual card check (cascade agent): all 8 cards viewed — both widows
  gone (P2 50嵐 para ends 「都已經漲過了。」 in col 1; P3 concerts para
  ends 「年底最密集的一週。」 in col 1), new Monet caption present on
  P3, P5 dates + fiches correct, P8 legend spaced; no overflow, overlap,
  cut-off or footer intrusion on any page.
- Lock note: after render/webpdf/export finished (08:30Z), the lock
  dir's owner.txt was found overwritten by `cascade-zh-tw-nl-dec08`
  (pid 4027, 08:31:31Z) before my release step — my release correctly
  refused (owner no longer my pid 5635) and the dir was left untouched.
  My outputs were already complete and SHA-verified before the takeover;
  no work of mine was running when it changed hands.

### Build 7 gates (冬至 date fix, 2026-12-08)

- Fix: `content7.py:141` 冬至12月21日 → 冬至12月22日, verified
  byte-identical to the corrected core string
  (`core-zh-tw/content7.py:141`, core build 8). Whole-edition grep for
  `12月21日` / `冬至` in all `.py`/`.md`/`.txt` sources: the only
  occurrence of the error was that one line; remaining `冬至 Dec 21`
  mentions were in the old proofread records (history, not printed) and
  in this KIT (§4/§14, now updated to Dec 22). 平安夜 full moon Dec 24
  verified correct (Taipei Astronomical Museum via travel.taipei: full
  moon 09:28 Taiwan time Dec 24, largest since 2018) and unchanged.
- run.py: TOTAL 150 (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/
  12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 /
  寫作 1); 0 FLOW OVERFLOW / HEAD TOO WIDE. Only p7 SVG changed vs
  build 6 (hash in §5); p1–p6/p8 byte-identical. SVG hashes unchanged
  after render (`svg-hashes-after-render.txt`).
- checks.py: PASS. p8.py extract 150/150; compare CLEAN, missing=[],
  keydiff=[]. freeze.py baseline 8/8, core SVGs unchanged by the run;
  freeze diff --strict-cjk rc=1, adjudicated PASS — 4,351 added CJK,
  byte-identical per-page to build 6 (P1 202 / P2 436 / P3 232 / P4 347 /
  P5 426 / P6 262 / P7 664 / P8 1,782), kana-dominated; 37 added Latin
  strings; 1 added string >40 CJK chars (P8 MODELO reflow fragment,
  same known artifact as build 5/6). The only changed string is the
  21→22 digit, no new CJK.
- occlusion_audit.py: selftest OK, 0 flags. boxtitle_check.py: 24 titles,
  1,091 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal. spill_sweep.py:
  42 boxes, 161 candidates, 0 SPILL, 161 OBSERVE (OBSERVE list
  byte-identical to build 6).
- render.py RC=0 under the lock (claimed 09:48:56Z, holder pid 2027 —
  a live sleeper process, so no other agent's stale-check could steal
  it; released 09:53:31Z after verifying owner.txt still named my pid;
  available memory 1,591 MB ≥ 500 MB). webpdf.py RC=0 (WROTE 2,591,287
  bytes, 54,420 text bytes). Print/web pdftotext `-layout`
  byte-identical (97,446 bytes each). Font minima per page unchanged
  [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75]; 0 spans below
  9.75 pt. P8 last key baseline MEASURED from PDF span origins:
  1917.96 pt; footer baseline 1968 pt.
- D2 legend re-measured on the final card (d2_measure.py, band
  y 1315–1345): ✓ ink ends x=1716, "=" ink starts x=1731 — ~15 px
  blank gap at thresholds 150/180/200 (same as build 6).
- Widow re-check on the new SVGs (all y≈225–245, ≤3-char texts): no
  `了。` / `週。`; P2 50嵐 para ends 「都已經漲過了。」 (x=313.6,
  y=2528.4, col 1 bottom); P3 concerts para ends 「年底最密集的一週。」
  (x=88.0, y=2543.82, col 1 bottom). Remaining short elements are legit
  (date fragments, B1 badge, ex number).
- Self-proofread round (fix agent): full text export read P1–P8
  (9,427 lines), **0 new issues**; diff vs build-6 `.text.md` shows
  ONLY the intended change (line 6613: `21` → `22`). Spot-verified
  while reading: ex. 114 key A, ex. 134 key 20, ex. 71 周杰倫;
  arithmetic 32−17=15, 40+5=45, 249+249=498, 10×5=50, 500−400=100;
  weekday/date pairs 10/10; all 8 P7 quotes from this issue's own
  articles; F-MAIL editor sample + deferral disclosure; TO-FILL ×1
  (P2 weather box); no internal labels in reader text.
- Visual card check (fix agent): P7 viewed in full — 下期預告 band
  reads 「下週：冬至12月22日、平安夜8年最大滿月12月24日、HBL複賽
  後續，還有你們的來信和第8版最佳作文。下週見！」; P2/P3 widow
  crops + P8 legend crop viewed — widows gone, legend gap clear. No
  overflow, overlap, cut-off or footer intrusion.
- Lock note: the first claim (09:14:01Z, pid 46536) was taken over by
  `followup-fix-zh-tw-fr-dec08` at 09:21:07Z because the claim script
  had exited, leaving a dead pid in owner.txt — another agent's
  stale-check rightly removed it. The unlocked render.py run that
  followed (rc=0, print PDF SHA `96896f53…`, cards byte-identical to
  the later locked render) is NOT the shipped render: the edition was
  re-rendered from scratch under the properly held lock (see above)
  and all §5 SHAs are from the locked run. A later lock-driver script
  (pid 54817) was SIGTERMed by the runtime while waiting; the lock was
  re-claimed with the sleeper-pid pattern instead. Lesson for §13: the
  pid in owner.txt must belong to a process that stays alive for the
  whole hold — a claim script that exits immediately does not hold
  the lock.

### Build 8 gates (Hi-Life + spoonbill cascade fix, 2026-12-08)

- Fixes (edition files only; core untouched): `content56.py:32` para
  福袋12月9日開賣 → 12月1日開賣; `:34` Japanese gloss
  12月9日に発売 → 12月1日に発売; `:123` fiche 開賣：12月9日 →
  12月1日; `:147` para 全球約三分之一 → 四分之一; `:149` gloss
  約3分の1 → 約4分の1; `:190` B2 單選 key B→C + note 約3分の1 →
  約4分の1 (options unchanged, B. 三分之一 stays a distractor); `:210`
  B2 完成句子 key 三分之一 → 四分之一 + note 約3分の1 → 約4分の1;
  `:231` fiche 黑琵：全球約三分之一 → 四分之一; `content8.py:49`
  P8 B2 單選 key B→C + note 約3分の1 → 約4分の1 (options unchanged).
  Registration 序號登錄12月9日到2027年2月17日, Feb 19 draw, WTT
  12月9日, and 平安夜12月24日 verified unchanged. Chinese para/fiche
  strings byte-identical to the corrected core build 9
  (`core-zh-tw/content56.py:32,123,147,231`; P8 MCQ key C matches core
  build 9; the notes differ only by language — Japanese here, Chinese
  in the core).
- 冬至 re-verified: `content7.py:141` still 冬至12月22日; whole-edition
  grep for `12月21日` in all `.py`/`.md`/`.txt` sources: 0×.
- run.py: TOTAL 150 (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/
  12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 /
  寫作 1); 0 FLOW OVERFLOW / HEAD TOO WIDE. Only p5, p6, p8 SVGs
  changed vs build 7 (hashes in §5); p1–p4/p7 byte-identical.
- checks.py: PASS. p8.py extract 150/150; compare vs core build 9
  CLEAN, missing=[], keydiff=[]. freeze.py baseline 8/8, edition SVGs
  unchanged by the run; freeze diff vs build-7 SVGs shows ONLY the
  intended changes — p5 +3/−3 strings (three `9`→`1` digits), p6
  +3/−3 (para line, gloss digit `3`→`4`, fiche line), p8 +6/−6
  (`90. B —`→`90. C —`, `128. B —`→`128. C —`, three note digits
  `3`→`4`, fill-in key 三分之一→四分之一); p1–p4/p7 0 changes.
  The 2 "added Latin" strings are the two `C —` key-line fragments;
  the 3 added CJK chars are the three `四` substitutions.
- occlusion_audit.py: selftest OK, 0 flags. boxtitle_check.py: 24 titles,
  1,091 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal. spill_sweep.py:
  42 boxes, 161 candidates, 0 SPILL, 161 OBSERVE (OBSERVE list
  byte-identical to build 7).
- render.py RC=0 under the lock (claimed 11:54:48Z, holder pid 1987 —
  a live driver process; the first driver (pid 62913, claimed
  11:25:30Z) was killed by a service restart at ~11:54Z and its lock
  wait died with it; the holder at that moment (corr-zh-tw-en-dec08,
  pid 61822) was verified dead, so the stale lock was removed and the
  lock re-claimed by the restarted driver; available memory 1,230 MB
  ≥ 500 MB; released 12:00:16Z after verifying owner.txt still named
  pid 1987). webpdf.py RC=0 (WROTE 2,591,274 bytes, 54,420 text
  bytes). Print/web pdftotext `-layout` byte-identical (97,446 bytes
  each). Font minima per page unchanged
  [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75]; 0 spans below
  9.75 pt. P8 last key baseline MEASURED from PDF span origins:
  1917.96 pt (identical to build 7); footer baseline 1968 pt.
- D2 legend re-measured on the final card (d2_measure.py, band
  y 1315–1345): ✓ ink ends x=1716, "=" ink starts x=1731 — ~15 px
  blank gap at thresholds 150/180/200 (same as build 6/7).
- Widow re-check on the new SVGs (p2/p3 byte-identical to build 7):
  no standalone `了。` / `週。`; P2 50嵐 para ends 「都已經漲過了。」
  (x=313.6, y=2528.4, col 1 bottom); P3 concerts para ends
  「年底最密集的一週。」 (x=88.0, y=2543.82, col 1 bottom).
- Self-proofread (cascade agent): `.text.md` diff vs build 7 shows
  ONLY the 12 intended lines (3× `9`→`1`, para/gloss/fiche
  三分之一→四分之一, `90. B`→`90. C`, `128. B`→`128. C`, fill-in key
  三分之一→四分之一, 3× note digit `3`→`4`). No other text changed.
- Visual card check (cascade agent): P5 viewed in full — 福袋 para
  reads 「萊爾富2027羊年福袋12月1日開賣」, gloss 「12月1日に発売」,
  fiche 「開賣：12月1日」, registration 「序號登錄12月9日到2027年
  2月17日」 unchanged; P6 viewed in full — para/gloss/fiche read
  四分之一 / 約4分の1, ex. 90 options keep B. 三分之一 as distractor,
  timeline chart intact; P8 viewed in full — ex. 128 stem keeps
  B. 三分之一 as distractor, keys `90. C` / `128. C` / `97. 四分之一`
  read correctly (ex. 96 key verified `8` from the SVG, not `4`);
  keys fit above the footer. P2/P3 widow crops + P8 legend crop
  viewed — widows gone, legend gap clear. No overflow, overlap,
  cut-off or footer intrusion on any changed page.

### Build 9 gates (Hi-Life 10-share mechanism + KIT MCQ balance, 2026-12-08)

- Fixes (edition files only; core untouched): `content56.py:32` para
  split into the two mechanisms, byte-identical to core build 10
  (登錄序號抽 1 張 + 現金 1 萬元, 2027 年 2 月 19 日開獎；開卡立即抽
  10 股，當場揭曉); `:34` Japanese gloss split the same way
  (現金 1 万元 + カードを開くとすぐに 10 株）; `:121–129` fiche now 6
  lines, box 470 → 570 (same height as core build 10): 現金獎：1 萬元，
  20 名 added, 二獎 gains ，開卡立即抽, 開獎：→ 登錄抽開獎：2027 年
  2 月 19 日. Fiche grey line unchanged (names only the 登錄抽 top
  prize + Feb 19 draw, no error; core build 10 likewise left its grey
  line unchanged). Para `:33` (registration Dec 9–Feb 17, Feb 19 draw),
  ex. 70 key C, ex. 76 key 2月19日 verified untouched. KIT §5 MCQ key
  balance fixed to the recounted **A 27 / B 25 / C 27** (79 MCQs;
  recount from `ex()` call sites, per-file A/B/C in FIX-LOG).
- Source re-verified this round (not from the brief alone):
  applealmond.com/posts/334947 — 第一重登錄序號抽 1 張 (2 名) +
  現金 10,000 元 (20 名), 登錄 2026/12/9–2027/2/17, 2027/2/19 15:00
  統一抽出；第二重開卡立即抽 10 股 (300 名)，與登錄抽出的整張股票
  是不同獎項，開卡即揭曉、無須登錄、與 2 月 19 日無關；CTEE
  2026-12-03, blocktempo, marketersgo, vocus corroborate.
- P5 cascade lesson: all Japanese notes/gloss boxes grepped for the
  10-share mechanism, Hi-Life dates, 冬至, spoonbill — no other stale
  wording. Only carriers were the three fixed spots + ex. 70 option A
  (10 股台積電, valid distractor, kept) + P7 quote (title only, no
  mechanism claim). P8 福袋 keys (231 元錯 / 限量十萬袋 / 249) carry
  no mechanism claim.
- Earlier fixes re-verified intact: 冬至12月22日 (`content7.py:141`;
  `12月21日` 0× in all `.py`/`.md`/`.txt`); Hi-Life 12月1日開賣;
  spoonbill 四分之一 (text.md ×5; 三分之一 ×2, both distractors);
  平安夜12月24日 unchanged; D2 legend ✓ ends x=1716, `=` starts
  x=1731 (~15 px gap at thr 150, 14 px at 180/200); P2/P3 widows gone.
- run.py: TOTAL 150 (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/
  12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 /
  寫作 1); 0 FLOW OVERFLOW / HEAD TOO WIDE. P5-main ends y=2011
  (bottom 2560). Only p5 SVG changed vs build 8 (hash in §5);
  p1–p4/p6–p8 byte-identical.
- checks.py: this edition HAS a checks.py — it was run: PASS.
  p8.py extract 150/150; compare vs core build 10 CLEAN, missing=[],
  keydiff=[]. freeze.py baseline 8/8; freeze diff vs core build 10
  --strict-cjk rc=1, adjudicated PASS — 4,366 added CJK (build 8:
  4,352; +14 is the new Japanese gloss), kana-dominated; 37 added
  Latin strings (same as build 8). `.text.md` diff vs build 8 shows
  ONLY the intended P5 changes (para/gloss reflows, fiche +現金獎行/
  二獎後綴/登錄抽開獎改名).
- occlusion_audit.py: selftest OK, 0 flags. boxtitle_check.py: 24 titles,
  1,100 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal. spill_sweep.py:
  42 boxes, 157 candidates, 0 SPILL, 157 OBSERVE (was 161; delta is
  P5 reflow only — normalized OBSERVE sets compared vs round 4, other
  pages identical).
- D2 scan (round-4 script): 586 intended-space pairs, 12 flags (round 4:
  11). The 11 are identical to round 4 (4 gap-0 P8 + 7 NOINK, all
  adjudicated measurement artifacts). New: P5 y=1903.5 `A. ` +
  `啟德雙子匯` NOINK — adjudicated on the card: `A.` ink ends x=593,
  `啟` ink starts x=601, 7 px real gap at thr 150/180/200 (crop
  `crop-p5-d2-1903.png`); same artifact class, not a defect.
- render.py RC=0 under the lock (claimed 13:04:13Z, holder pid 37178 —
  a live sleeper; available memory 886 MB ≥ 500 MB; released 13:05:50Z
  after verifying owner.txt still named pid 37178; re-claimed 1 s later
  by fix-zh-tw-en-10share-dec08). webpdf.py RC=0 (WROTE 2,596,140
  bytes, 54,654 text bytes). Print/web pdftotext `-layout`
  byte-identical (98,120 bytes each). Font minima per page unchanged
  [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75]; 0 spans below
  9.75 pt. P8 last key baseline MEASURED from PDF span origins:
  1917.96 pt (identical to build 7/8); footer baseline 1968 pt.
- Self-proofread round 5 (cascade agent): `proofread-round5-self.md` —
  **SELF-PROOFREAD PASS, 0 issues** (diff round + full card check).
- Visual card check (cascade agent): all 8 cards viewed — P5 fix reads
  correctly in para, gloss and all 6 fiche lines (see FIX-LOG); enlarged
  fiche box fits with clear space below; ex. 67 `A. 啟德雙子匯` gap
  visible; P6 spoonbill 四分之一 intact; P7 冬至12月22日 / 平安夜
  12月24日 intact; P8 legend gap clear, keys `70. C` / `76. 2月19日` /
  `90. C` / `128. C` correct. No overflow, overlap, cut-off or footer
  intrusion on any page.

## 7. TO-FILL (printed in the issue)

1. **P2 weather box — Dec 14–20 daily temperatures, marked （待補）.**
   The CWA 1-week forecast for Dec 14–20 is not published until ~Dec 13.
   A fill agent must fill the daily temperatures after the forecast is out.
   The box otherwise carries verified facts (no cold air mass yet as of
   Dec 7; cooling signal ~Dec 14). Carried over verbatim from the core,
   unfilled, exactly once in the edition: 「12月7日現在、まだ寒気団は来て
   いない。12月14日ごろに気温が下がる見込み。12月14〜20日の毎日の気温は
   TO-FILL：中央氣象署の週間予報が出てから補う。」 Box title:
   「本週天氣　天気（待補）」. No temperatures invented. Nothing else in
   the issue is TO-FILL.
2. **Ex. 71 key unchanged:** 周杰倫 (round-3 note: the 周杰倫 vs MrBeast
   ambiguity is NOT a defect — do not "fix" it).

## 8. W50 promises honoured (inherited from the core)

Source: core KIT §6 (`hidden_files/w51/w50-promises.md` §12, zh-tw,
4 promises). All four are carried in the core and therefore in this
edition unchanged: German Christmas Market Taoyuan Dec 18–20 (P3 article);
HBL playoffs Hsinchu Dec 14–27 (P4); Taichung Christmas Carnival (P3);
readers' letters + best P8 writing (no real letter arrived; editor's
example + disclosure repeated on P7, promise carried to VOL.9, see §9).

## 9. Readers' corner disclosure (F-MAIL rule)

Only letters the user sends directly count — never invent a reader letter.
No real letter had arrived by press time. P7 prints the editor's example
letter (clearly labelled 「編輯範例」) plus the deferral disclosure:
VOL.7 promised real letters in this issue; none arrived, so this issue
repeats the editor's example and the promise rolls to VOL.9. Japanese grey
note: 「編集部の見本の手紙であり、本物の手紙ではない。約束はVOL.9に持ち越す。」

## 10. Red lines observed

- No international politics. No Chinese domestic politics (target is the
  Taiwan/Hong Kong Traditional-Chinese ecosystem — strictest red line).
- Explanations fully in Japanese; no internal labels/codes/week numbers/
  "cover"/language-country kickers on reader-facing pages; title does not
  contain the masthead name.
- No Simplified-only characters in the Japanese layer (freeze diff: 0
  SIMP_ONLY in added CJK).

## 11. Fact sources (inherited from the core)

Core KIT §9 (`hidden_files/w51/trend-zh-tw.md`, researched 2026-12-07):
Geminids (travel.taipei; tiandiren.tw); Dune 3 / Avengers
(managertoday; zh.wikipedia); Taipei Marathon (asiaruncalendar;
taiwanwhatson); HK concerts (moneyhero; wanderatlasguides); Monet to
Matisse (travel.taipei; shoppingdesign); HK anime + 工展會 (ulifestyle);
warm winter (kaohsiungtimes; hot.bigpocket.tw); LINE (bnext); Wrapped /
blueberry / 50嵐 / lucky bag (hot.bigpocket.tw; cubelv); 健康幣 /
black-faced spoonbill (taiwanese.pages.dev); WTT finals (brandhk.gov.hk);
冬至 / 平安夜 full moon (travel.taipei; news.immigration.gov.tw);
German Christmas Market Taoyuan + Taichung Christmas Carnival (fresh web
search 2026-12-07; GTO official page taiwan.ahk.de; 工商時報； WalkerLand).

## 12. Image licenses (PD/CC0 only, inherited from the core)

- `assets/monet.jpg` — Claude Monet, Water Lilies (1906). Public domain
  (Wikimedia Commons). Resized 1000×961, q82, 243,641 bytes.
- `assets/rain.jpg` — CorraleH, CC0 (Wikimedia Commons). Reused from W50.
- `assets/basketball.jpg` — Bain News Service, Public domain (Wikimedia
  Commons). Reused from W50.
- `assets/harbour.jpg` — unknown author, Public domain (Wikimedia Commons).
  Reused from W50.
- `assets/books.jpg` — CC0 (Wikimedia Commons). Reused from W50.
- `assets/notes.jpg` — CC0 (Unsplash). Reused from W50.
- `assets/lucerna-moth.svg` — masthead moth.

## 13. Reproducible build

Venv: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Work in the edition dir. Render lock: `tools/render.lock.d` under the repo
root (atomic `mkdir`), write agent id + PID + start time to `owner.txt`,
release only if you created it (trap); never touch another holder's lock;
only render with `free -m` available ≥ 500 MB. Long runs (>180 s) must be
backgrounded — `run.py` takes ~3–5 min under load.

```
cd /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-tw-ja
<venv>/python run.py                    # builds svg/*.svg, prints registry stats
<venv>/python checks.py                # quotes 2x, SIMP_ONLY_HITS, chart dots
<venv>/python /home/hatch/workspace/weekly-git/tools/freeze.py baseline --build . --core-svg svg --out <scratchdir>/freeze-baseline  # expect 8/8
<venv>/python /home/hatch/workspace/weekly-git/tools/freeze.py diff --strict-cjk --core-svg /home/hatch/workspace/weekly-git/production/2026-w51/core-zh-tw/svg --edition-svg svg --json <scratchdir>/freeze-diff.json  # rc=1, adjudicate: added CJK must be kana-dominated
<venv>/python /home/hatch/workspace/weekly-git/tools/p8.py extract --p8 svg/p8-test.svg --total 150  # expect 150/150
<venv>/python /home/hatch/workspace/weekly-git/tools/p8.py compare --core-p8 /home/hatch/workspace/weekly-git/production/2026-w51/core-zh-tw/svg/p8-test.svg --edition-p8 svg/p8-test.svg --total 150  # expect CLEAN, keydiff=[]
<venv>/python /home/hatch/workspace/weekly-git/tools/occlusion_audit.py svg
<venv>/python /home/hatch/workspace/weekly-git/tools/boxtitle_check.py .
<venv>/python /home/hatch/workspace/weekly-git/tools/spill_sweep.py .
# render (lock gated, see above):
<venv>/python render.py                # cards/*.png + Lucerna-VOL8-zh-tw-ja.pdf
TMPDIR=<scratchdir> <venv>/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL8-zh-tw-ja-web.pdf
<venv>/python export_zhtw_textmd.py svg 2026-w51-zh-tw-ja.text.md "VOL.8 · Traditional Chinese text · Japanese explanations"  # 3 args: the bare KIT §11 command raises IndexError
```

Gate outputs archived in the scratch dir (`run-build1..5.log`,
`checks-build5.log`, `freeze-baseline5/`, `freeze-diff.log`,
`p8-extract5.log`, `p8-compare5.log`, `occlusion5.log`, `boxtitle5.log`,
`spill5.log`, `translate.log`, `translate_ja.py`, `render-driver.log`,
`render_driver.sh`, plus the render agent's `gates-readonly-final.log`,
`freeze-diff-final.json`, `freeze-baseline-final/`,
`freeze-baseline-final.log`, `run-final.log`, `render-final.log`,
`webpdf-final.log`, `export-final.log`, `render-driver-final.log`,
`render_driver_final.sh`, `print-final.txt`, `web-final.txt`,
`textmd-final-check.md`; plus the cascade agent's build-6 logs in
`scratch-cascade-zh-tw-ja-dec08/` (`run-build6.log`, `checks-build6.log`,
`p8-extract6.log`, `p8-compare6.log`, `freeze-baseline6.log`,
`freeze-diff6.log`, `freeze-diff6.json`, `occlusion6.log`,
`boxtitle6.log`, `spill6.log`, `render-build6.log`, `webpdf-build6.log`,
`export-build6.log`, `d2-measure6.log`, `svg-hashes-build5.txt`,
`svg-hashes-build6.txt`, `svg-hashes-after-render.txt`, `textmd-build6.md`,
`print-final.txt`, `web-final.txt`, `diff-textmd-5-6.txt`,
`crop-p8-legend.png`, `crop-p2-col2top.png`, `crop-p3-col2top.png`);
plus the fix agent's build-7 logs in
`scratch-fix-zh-tw-ja-dongzhi-dec08/` (`run-build7.log`,
`checks-build7.log`, `p8-extract7.log`, `p8-compare7.log`,
`freeze-baseline7.log`, `freeze-diff7.log`, `freeze-diff7.json`,
`occlusion7.log`, `boxtitle7.log`, `spill7.log`, `render-build7.log`,
`webpdf-build7.log`, `export-build7.log`, `d2-measure7.log`,
`svg-hashes-build7.txt`, `svg-hashes-after-render.txt`,
`textmd-build7.md`, `print-final7.txt`, `web-final7.txt`,
`crop-p2-widow7.png`, `crop-p3-widow7.png`, `crop-p8-legend7.png`,
`wait_claim_lock.sh`, `locked_render_driver.sh`,
`claim_with_sleeper.sh`); plus the cascade agent's build-8 logs in
`scratch-cascade-zh-tw-ja-dec08/` (`run-build8.log`,
`checks-build8.log`, `p8-extract8.json/.log`, `p8-compare8.json/.log`,
`freeze-baseline8/`, `freeze-baseline8.log`, `freeze-diff8.json/.log`,
`occlusion8.log`, `boxtitle8.log`, `spill8.log`, `spill8-obs.txt`,
`render-build8.log`, `webpdf-build8.log`, `export-build8.log`,
`d2-measure8.log`, `d2_measure.py`, `p8_baseline.py`,
`p8-baseline8.log`, `svg-hashes-build7.txt`, `svg-hashes-build8.txt`,
`svg-hashes-after-render.txt`, `svg-hashes-after-freeze.txt`,
`textmd-build8.md`, `print-final8.txt`, `web-final8.txt`,
`print8.txt`, `web8.txt`, `diff-textmd-7-8.txt`,
`crop-p2-widow8.png`, `crop-p3-widow8.png`, `crop-p8-legend8.png`,
`locked_render_driver.sh`, `render-driver8.log`, `svg-build7/`); plus
the cascade agent's build-9 logs in
`scratch-fix-zh-tw-ja-10share-dec08/` (`run-build9.log`,
`checks-build9.log`, `p8-extract9.log`, `p8-compare9.log`,
`freeze-baseline9/`, `freeze-baseline9.log`, `freeze-diff9.json/.log`,
`occlusion9.log`, `boxtitle9.log`, `spill9.log`, `spill9-obs.txt`,
`spill9-obs-norm.txt`, `spill-r4-obs-norm.txt`, `d2-scan9.log`,
`d2_scan_r4.py`, `d2-measure9.log`, `p8-baseline9.log`,
`render-build9.log`, `webpdf-build9.log`, `export-build9.log`,
`render-driver9.log`, `wait_claim_lock.sh`, `wait_claim_lock.log`,
`locked_render_driver.sh`, `svg-hashes-build8.txt`,
`svg-hashes-build9.txt`, `svg-hashes-after-render.txt`,
`shas-build9.txt`, `textmd-build9.md`, `diff-textmd-8-9.txt`,
`print9.txt`, `web9.txt`, `crop-p5-d2-1903.png`, `d2_measure.py`,
`p8_baseline.py`).

## 14. Open items for the coordinator

- P2 weather box TO-FILL needs a fill agent after ~Dec 13 (CWA weekly
  forecast). See §7.
- Independent proofread (SOP §8) is the coordinator's separate dispatch —
  the round-1 independent read (2026-12-07, 3 issues) was fixed in
  build 6 (FIX-LOG.md); the round-2 independent read on build 6 was
  FINAL (0 issues). Build 8's round-4 independent read was NOT FINAL
  (2 issues), both fixed in build 9; build 9 has had a full
  self-proofread round (round 5, 0 issues). A fresh independent
  proofread on build 9 is the coordinator's next dispatch before insert.
- VOL.9 preview (printed P7): 冬至 Dec 22, 平安夜 8-year biggest full moon
  Dec 24, HBL follow-up, readers' letters + best P8 writing.
- Not committed, not pushed, no `lint --write`, no Discord — per the
  fan-out task. Insert/commit is the coordinator's step.
