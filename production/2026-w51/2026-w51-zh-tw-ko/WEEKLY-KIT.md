# WEEKLY-KIT — W51 zh-tw-ko (VOL.8)

## 1. Edition identity

- **Pairing:** zh-tw × ko — Traditional Chinese text, explanations in Korean.
- **Issue week:** Mon 2026-12-14 to Sun 2026-12-20. VOL.8 (frontmatter vol = 8,
  `production/volumes.json` already allocates `2026-W51: 8`).
- **Slug:** `2026-w51-zh-tw-ko`. Edition dir:
  `production/2026-w51/2026-w51-zh-tw-ko/`.
- **Source:** `production/2026-w51/core-zh-tw/` (final build 10; print
  12,315,130 B SHA `ebc735e3…`, web 2,421,652 B SHA `ffb21ae6…`; independent
  round-8 proofread FINAL with 0 issues). The core is FINAL — do not modify it.
- **Reference (same pair, last week):**
  `production/2026-w50/2026-w50-zh-tw-ko/` (structure, masthead/badge,
  explanation style, Korean conventions).
- **Scratch/logs:**
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-zh-tw-ko-dec07/`
- **Built:** 2026-12-07 by the W51 fan-out builder (subagent, parent
  orchestrator). Do NOT commit/push from this build; insert/publish is the
  coordinator's step.
- **Masthead:** `Lucerna 繁體中文週報 VOL.8 流星雨 雙片對決 馬拉松` (same as
  core).
- **Top strip (P1):** left `VOL.8　繁體中文版`, centre `台灣　香港　타이완과 홍콩`,
  right `2026年12月14日至12月20日` (same as core).
- **Badge line (P1, 16pt, GREY):** `繁體中文正文　한국어 설명`.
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
  kept, English tail → Korean), `instr="Fill in"` → `"빈칸 채우기"`,
  `instr="Match"` → `"짝짓기"`, P7 `expl()` (Chinese word forms kept in
  parentheses), error-clinic 3rd elements, sentence-frame grey note,
  readers'-corner grey note, P7 quote glosses + `"p. N"` → `"N쪽"`, P8
  heads/keys header/`"— Page {pg} —"` → `"— 제{pg} —"`, F-strip `"Writing"`
  → `"작문"`, `"範文："` → `"모범 답안："`, reg_ex note → Korean f-string
  with `{NCHARS}자`. `bslib4.py`: footer
  `Lucerna　繁體中文週報 VOL.8　繁體中文正文　한국어 설명` +
  `제{n}면／전체 {total}면`; gloss prefix `Notes｜` → `참고｜`. `render.py`:
  print PDF renamed to `Lucerna-VOL8-zh-tw-ko.pdf`.
- Applied by `apply_ko.py` in the scratch dir: **271 replacements**, each
  count-asserted before applying (log `apply-ko.log`: `ALL 271 REPLACEMENTS
  VERIFIED / APPLIED`). Anchoring: ex-note strings end with `",` so
  stems/article paras sharing a prefix are never touched; three P7 notes
  that also end article paras were anchored with their full ex-call prefix;
  match-list 4th items end `"],`; error-clinic 3rd elements end `"),`.
- All Traditional Chinese target text, exercise stems, keys, numbers, dates
  and facts are byte-identical to core build 5 (source diff: only 7 files
  differ — bslib4, content12/34/56/7/8, render.py; CJK-sequence check: the
  ko edition adds 0 Chinese strings the core does not have).
- Korean-layer conventions (from W50 F1/F2 lessons): prices in Korean notes
  as `NT$` (never 원 for NT$; `HK$` for Hong Kong prices); Korean sentences
  end with ASCII period U+002E, not U+3002. Team transliterations:
  勇士→브레이브스, 領航猿→파일럿츠, 獵鷹→팔콘스, 洋基工程→양키 엔지니어링,
  特攻→디어헌터스, 戰神→마스, 國王→킹스, 海神→아쿠아스, 攻城獅→라이오니어스.
  People/places: 周杰倫→저우제룬, 劉德華→류더화, 張杰→장제, 陳奕迅→천이쉰,
  盧廣仲→노광중, 小美→샤오메이, 3200法厄同→3200 파에톤, 紅館→홍관,
  啟德→카이탁, 亞博→아시아월드엑스포, 新竹→신주, 台南→타이난, 七股→치구,
  學甲→쉐자, 旺角創興廣場→몽콕 충힝 광장, 啟德雙子匯→카이탁 쌍자타워,
  維園→빅토리아 공원, 萊爾富→라이프마트, 50嵐→50란.

## 3. Fit fixes after the first builds (Korean layer only, never the layout)

1. **P3 FLOW OVERFLOW (build 1 → build 2):** Korean glosses ran 5,5,5,5
   lines vs core 5,5,4,4; ex 32 was pushed wholesale to col 2 and P3-main
   ended y=2946 > bottom 2560. Shortened all four P3 glosses to 4 lines
   (measured with the layout's own `svglib.wrap` before applying) and the
   P5 glosses G2→5, G3→5, G4→4 lines + the P5 「算一算」 grey line to 2
   lines (`fix_fit1.py`, 8 replacements, counts asserted). P3G2 drops two
   work titles to 「모네 《수련》 등」 (both remain in the article text);
   P5G3 drops the 「홍콩 애니메이션 전시 3개:」 lead-in (all three
   exhibitions' facts kept). Build 2: 0 overflow, P3-main ends col 2
   y=2357 — exactly the core's value. Side effect: P3 ex 29–32 sit 107px
   higher than the core (column-break shift); ex 33+ match the core.
2. **P2 spill (build 2 → build 3):** the P2 「你呢？」 Korean grey para ran
   3 lines and spilled 14.8px below its 250-tall cream box into the
   TO-FILL box below (spill_sweep 2 SPILL). Shortened to 2 lines
   (「따뜻한 겨울이 좋나, 나쁘나? LINE 전화번호 연결했나? 적어서 보내 줘.」),
   keeping all three parts (cold/warm question / LINE phone / write and
   send). Build 3: 0 SPILL.
3. **P7 VOL.9 preview date (build 6 → build 7):** the P7 teaser said
   冬至 Dec 21; the correct date is Dec 22, 2026 — the solstice instant
   is 2026-12-21 20:50 UTC = 2026-12-22 04:50 Taiwan time (CWA:
   「2026年臺灣時間12月22日4時50分為「冬至」」; Taipei Astronomical
   Museum 2026 almanac and Hong Kong Observatory likewise Dec 22; the
   core's source, news.immigration.gov.tw, used the UTC/Americas date).
   One-line source fix, `content7.py:141`
   （冬至12月21日 → 冬至12月22日); 平安夜12月24日 untouched. Only the
   P7 SVG changed (p7 `fa6611d7…` → `17badd9b…`); all other SVGs
   byte-identical to build 6. Build 7 re-rendered + all gates re-run
   (see §6); self-proofread `proofread-fix7-dec08.md` — **0 issues**.
   The first fix agent was killed by a runtime restart drain at
   2026-12-08 09:45 UTC while waiting for the render lock; a
   completion agent resumed from the verified on-disk state (source
   fix + build-7 SVGs + SVG gates already done) and finished the
   render, PDF gates, proofread, and KIT/FIX-LOG updates. See FIX-LOG
   §"BUILD 7".
4. **Build 7 → build 8 (cascade, 2026-12-08):** two core-inherited
   defects ported from core build 9 (in-edition only; core untouched):
   (a) Hi-Life 福袋 on-sale date 12月9日 → **12月1日**
   (`content56.py:32` para, `:34` Korean gloss, `:123` fiche);
   registration Dec 9–Feb 17 and the Feb 19 draw untouched.
   (b) Spoonbill fraction 三分之一 → **四分之一** (2026 census:
   global 7,746, Taiwan 4,719, Tainan 2,034 → 26.3%): 6 locations
   (`content56.py:147` para, `:149` Korean gloss, `:190` ex. 90 key
   B→C, `:210` ex. 97 key 三分之一→四分之一, `:231` fiche,
   `content8.py:49` ex. 128 key B→C); the B. 三分之一 distractor
   stays in both MCQs. Only p5, p6, p8 SVGs changed; p1–p4, p7
   byte-identical to build 7. MCQ key balance now A 27 / B 25 / C 27.
   Build 8 re-rendered + all gates re-run (see §6); self-proofread
   `proofread-cascade-build8-dec08.md` — **0 issues**. Independent
   re-proof is the coordinator's separate dispatch (SOP §8).
5. **Build 8 → build 9 (cascade, 2026-12-08):** Hi-Life 10-share
   mechanism split, ported from core build 10 (in-edition only; core
   untouched): the serial-number registration draw covers the TSMC
   1張 (2名) + cash NT$10,000 (20名) prizes, drawn Feb 19, 2027; the
   TSMC 10股 (300名) prize is a separate instant draw at card opening,
   no registration, unrelated to Feb 19. Changes (`content56.py`):
   `:32` para (core build 10 verbatim), `:34` Korean gloss (same split;
   cash as NT$10,000 per §2 convention), fiche +「現金獎：1萬元，20名」,
   二獎 → 「二獎：台積電10股，300名，開卡立即抽」, 「開獎：2027年2月19日」
   → 「登錄抽開獎：2027年2月19日」; fiche box 470 → 570 (spill_sweep
   0 SPILL). `:33` registration para, ex. 70 (key C 1張), ex. 76 (key
   2月19日) untouched; NO key changed. Record correction (not an edition
   defect): P8 spoonbill MCQ is ex. **128**, not ex. 122 — the "122"
   label in FIX-LOG §BUILD 8, KIT §3.4/§5/§6, and the build-8
   self-proofread is fixed to 128 (ex. 122 is the Monet ticket-price
   MCQ, key C, unchanged). Only the p5 SVG changed vs build 8. Build 9
   re-rendered + all gates re-run (see §6); self-proofread
   `proofread-round4-self.md` — **0 issues**. Independent re-proof is
   the coordinator's separate dispatch (SOP §8).

## 4. Contents by page (same as core; Korean layer only)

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
  prize 1 TSMC share, on sale Dec 1, draw Feb 19 2027). Harbour photo (PD). 18 exercises
  (B1 65–82).
- **P6 — 深讀 Deep read.** Warm winter by the numbers (31–32°C, 14°C
  threshold, Dec 8 average) + black-faced spoonbills in Tainan (global ~1/4
  overwinter per the 2026 census, Qigu/Xuejia wetlands) + Dec 14–20 timeline chart. 18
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
  short Korean note each. Notes photo (CC0). 38 exercises (113–150).

## 5. Measured totals

- Exercises: **TOTAL 150** — by level A2 44 / B1 74 / B2 32; by page P1 10,
  P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38; by type 單選 67 /
  完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1.
- MCQ key balance (registry, 79 MCQs: 單選 67 + 完形單選 12): **A 27 /
  B 25 / C 27** — build 8 (ex. 90 + ex. 128 B→C; was A 27 / B 27 / C 25
  through build 7, identical to the core build 9).
- Print PDF `Lucerna-VOL8-zh-tw-ko.pdf`: **13,539,217 bytes**,
  SHA-256 `e4c738310ccb153dfa9028d0ade9cf433303d4b11a56b8ff9a5bea976a28ce91`
  (build 9; build 8 was 13,537,320 B, `498349ab…`).
- Web PDF `Lucerna-VOL8-zh-tw-ko-web.pdf`: **2,401,448 bytes**,
  SHA-256 `985bdbca6f45e8041099ec972ad5f8ebc9d1fe8e7bba3b3f4b2b434598ba399d`
  (build 9; build 8 was 2,397,567 B, `95635f81…`).
- Both PDFs: 8 pages. pdftotext `-layout` output byte-identical between
  print and web (99,156 bytes each).
- Text export `2026-w51-zh-tw-ko.text.md`: 62,203 bytes,
  SHA-256 `3d53924256e1562737a05c289dc27e36764204a4ec654ff9b5b0fd083ed0a1ca`
  (build 9; build 8 was `4b703edd…`, 61,943 B — diff is exactly the
  para/gloss rewrap + the new 現金獎 fiche line)
  (exported from SVG source, never from PDF). ABSTRACT.txt: 303 bytes,
  SHA-256 `963c73927dbd9820c4fc221eda273264ecb8bbaa9baca527091802dec7b17c08`
  (Korean, single line, practice framing; unchanged by the cascade and
  by build 7).
- SVG hashes (final build 9 — only p5 changed vs build 8):
  p1 `daa737b1bab475f9ec63acca80a97f3d8394aa7b69fb562f3bad7799e97971d7`,
  p2 `6e1f34d2628fc1428906f8ec0c2d658c4defcb4897f828aa31f4c211b4254119`,
  p3 `8e09223b35f7e7d792d201c2f82326d8e82c7da6800c439e8d70f2d85a7dfc76`,
  p4 `13a79f95463bd2d05c02de2f05ef9461682bff20fc80b3b4399712095411fd11`,
  p5 `c688b16651771bdeb0d3107dd7daff985119a1965db487e96785de62bc047ae6`,
  p6 `b40e5491da10e6edff94b80d52709d122b348aa7787ad03fe9b2d6d759f7164a`,
  p7 `17badd9be59b88826b358ddc4356434f345b38f8f98d64240492a70d1ce5fb26`,
  p8 `8514ca9128674848d54d9e52c04ff1ee1417f2b1f5abb88fe72f860e48e00818`.
- Font minima (PyMuPDF, both PDFs): per-page [12.0, 11.62, 11.62, 11.62,
  11.62, 12.75, 11.62, 9.75] pt; 0 spans below 9.75 pt (W50 floor; identical
  to core).
- Chart dots: P4 `[188.0, 483.88, 1075.62, 1371.5]` (Dec 16/17/19/20);
  P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]` (Dec 14/15/16/18/20) — exact,
  same as core.

## 6. Gates (all pass)

- run.py build 6 (cascade final): TOTAL 150; zero FLOW OVERFLOW /
  HEAD TOO WIDE; P3-main col 2 y=2357 (same as core). Build 5 (target
  text only, superseded same day by build 6 Korean-gloss fix): TOTAL
  150, zero warnings.
- checks.py build 6: PASS — all 8 P7 quotes exactly 2×; SIMP_ONLY_HITS [];
  chart dots exact.
- freeze.py baseline build 6: 8/8 SVGs byte-identical (re-verified after
  final run); core SVGs unchanged by the run.
- freeze.py diff --strict-cjk vs core (build 6): rc=1, adjudicated PASS —
  5,039 added "CJK" characters are all Hangul syllables of the Korean
  reader layer (408 distinct, 0 non-Hangul; top: 이 217, 다 185,
  일 182); 54 added Latin strings are fragments inside Korean notes
  (LINE, NT$, TSMC, MIRROR, TPBL, HBL, INFINITY VISION, VOL.9, P8
  key-note prefixes). W50 precedent. Identical counts to build 4 —
  the cascade changed dates/caption text already present in the core,
  so the Korean-layer delta is unchanged.
- p8.py extract build 6: 150/150. p8.py compare vs core: CLEAN,
  missing=[], keydiff=[].
- occlusion_audit.py build 6: selftest OK, 0 flags.
- boxtitle_check.py build 6: 57 titles, 1587 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal. (Build 4: 1588 lines; −1 line from the P5
  Korean-gloss reflow after the longer Bocchi date.)
- spill_sweep.py build 6: 42 boxes, 214 candidates, 0 SPILL, 214 OBSERVE
  (adjudicated non-spill).
- render.py RC=0 (build 6; lock claimed 08:38:57Z, memory available
  1,012 MB at claim, released ~08:45:19Z after render + webpdf; waited
  through cascade-zh-tw-nl / es-it-w51 holders, never touched another
  holder's lock); webpdf.py RC=0 (WROTE 2,397,619 bytes, 54,032 text
  bytes). Build 5 render:
  lock claimed 08:12:22Z, memory 1,933 MB, render.py RC=0, webpdf RC=0,
  released after render; superseded by build 6 before any delivery.
  Print/web pdftotext byte-identical (98,932 bytes each). Font minima
  (PyMuPDF, both PDFs): per-page [12.0, 11.62, 11.62, 11.62, 11.62,
  12.75, 11.62, 9.75] pt; 0 spans below 9.75 pt — identical to build 4
  and to the core. P8 last baseline MEASURED (PDF span origin): min
  106.5 pt, max 1968.0 pt; min font 9.75 pt.
- Cascade self-proofread: `proofread-cascade-dec08.md` — **0 issues**
  on the final build-6 rendered product (P3 + P5 read in full, P3/P5
  cards viewed, P8 key-52 gap re-verified 2.37 pt in both PDFs + 3×
  crop). Independent re-proof is the coordinator's separate dispatch
  (SOP §8); this cascade round does NOT self-certify FINAL.
- Self-proofread round 1: `proofread-round1.md` — **0 issues** on the final
  rendered product (150 keys re-derived, 8 cards visually inspected, facts
  spot-checked, TO-FILL verified). Independent re-proof is the
  coordinator's separate dispatch (SOP §8).
- Independent proofread round 1: `proofread-round1-independent.md` —
  **NOT FINAL, 1 issue** (P8 key 52 D2 eaten space). Fix round build 4:
  ported the ko-core D2 measurement fix to this edition's `svglib.py`
  (`Page.text()`, no source-note change); re-rendered, all gates re-run
  (see FIX-LOG in the fix scratch dir), glyph gap verified 2.37 pt in
  both PDFs, all 8 cards re-viewed. Fresh independent re-proof is the
  coordinator's separate dispatch (SOP §8) — this fix round does NOT
  self-certify FINAL.
- Independent proofread round 2: `proofread-round2-independent.md` —
  **NOT FINAL, 1 issue** (P7 VOL.9 preview: 冬至 Dec 21, correct Dec 22).
  Fix round build 7 (see §3 item 3, FIX-LOG §"BUILD 7"):
  `content7.py:141` one-line fix; SVGs regenerated (run.py TOTAL 150,
  A2 44 / B1 74 / B2 32); checks.py PASS (8 quotes exactly 2×,
  SIMP_ONLY_HITS [], chart dots exact); freeze baseline 8/8
  byte-identical; freeze diff rc=1 adjudicated PASS (5,039 added CJK
  all Hangul, 408 distinct; 54 added Latin strings, Korean-note
  fragments; every added ideograph also present in the core — the
  508 ideograph occurrences are re-segmentation artifacts, no new
  Chinese characters; p5 single-digit segmentation flips between runs
  — '1'×2 vs '9'×3 — with identical totals); p8 extract 150/150,
  compare CLEAN, keydiff=[]; occlusion selftest OK, 0 flags; boxtitle
  57 titles, 1587 body lines, 0 DEFECT, 0 OBSERVE; spill 42 boxes,
  214 candidates, 0 SPILL, 214 OBSERVE. run.py repro in a scratch copy
  regenerates byte-identical SVGs (deterministic). Render: lock claimed
  09:59:20Z (pid 4430), memory available 1,681 MB at claim, render.py
  RC=0, webpdf.py RC=0 (WROTE 2,397,629 bytes, 54,032 text bytes),
  export RC=0, released ~10:03Z; waited through fanout-it-zh-tw /
  w51-fix-zh-tw-ja / cascade-zh-tw-pt / fix-es-de-spill / fix-es-pt-r2
  holders, never touched another holder's lock. Print/web pdftotext
  byte-identical (98,932 bytes each); font minima per-page [12.0,
  11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt, 0 spans below
  9.75 pt — identical to build 6 and to the core. P8 last baseline
  MEASURED (PDF span origin): min 106.5 pt, max 1968.0 pt — identical
  to build 6. P8 key-52 gap re-verified 2.37 pt in both PDFs, space
  glyph present, `WTT홍콩` ×0. Self-proofread build 7:
  `proofread-fix7-dec08.md` — **0 issues** (all 8 cards viewed, P7
  teaser renders 冬至12月22日). Independent proofread round 3 is the
  coordinator's separate dispatch (SOP §8) — this fix round does NOT
  self-certify FINAL.
- Build 8 (cascade: Hi-Life 12/1 + spoonbill 1/4, 2026-12-08): run.py
  TOTAL 150 (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/12/38;
  by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1),
  zero FLOW OVERFLOW / HEAD TOO WIDE; MCQ key balance A 27 / B 25 /
  C 27 (registry; ex. 90 + ex. 128 B→C). checks.py PASS (8 quotes
  exactly 2×, SIMP_ONLY_HITS [], chart dots exact). freeze baseline
  8/8 byte-identical, core SVGs unchanged by the run; freeze diff
  rc=1 adjudicated PASS (5,039 added CJK, all Hangul, 408 distinct;
  54 added Latin strings — totals identical to build 7). p8 extract
  150/150, compare vs core build 9 CLEAN, keydiff=[]. occlusion
  selftest OK, 0 flags. boxtitle 57 titles, 1587 body lines, 0 DEFECT,
  0 OBSERVE. spill 42 boxes, 214 candidates, 0 SPILL, 214 OBSERVE.
  Render: lock claimed 11:36:38Z (sleeper pid 63440), memory available
  1,658 MB at claim, render.py RC=0, webpdf.py RC=0 (WROTE 2,397,567
  bytes, 54,032 text bytes), export RC=0, released ~11:39Z; waited
  through cascade-zh-tw-it / es-zh-tw-stranger-fix / cascade-zh-tw-pt-b6
  / es-ja-w51-fix7-stranger / cascade-zh-tw-nl / fix-es-pt-stranger2 /
  es-ru-fix-stranger / es-zh-tw-stranger-fix holders, never touched
  another holder's lock; stale-lock exception never needed. Print/web
  pdftotext byte-identical (98,932 bytes each); font minima per-page
  [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt, 0 spans
  below 9.75 pt — identical to build 7 and to the core. P8 last
  baseline MEASURED (PDF span origin): min 106.5 pt, max 1968.0 pt —
  identical to build 7. P8 key-52 gap re-verified 2.37 pt in both PDFs
  (T ink ends 463.2 pt, 홍 starts 465.6 pt, space glyph present),
  `WTT 홍콩` ×2, `WTT홍콩` ×0. Self-proofread build 8:
  `proofread-cascade-build8-dec08.md` — **0 issues**. Independent
  proofread is the coordinator's separate dispatch (SOP §8) — this
  fix round does NOT self-certify FINAL.
- Build 9 (cascade: Hi-Life 10-share split, 2026-12-08): run.py
  TOTAL 150 (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/12/38;
  by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1),
  zero FLOW OVERFLOW / HEAD TOO WIDE; MCQ key balance A 27 / B 25 /
  C 27 (registry recount, 79 MCQs — unchanged from build 8, no key
  moved). checks.py PASS (8 quotes exactly 2×, SIMP_ONLY_HITS [],
  chart dots exact). freeze baseline 8/8 byte-identical, core SVGs
  unchanged by the run; freeze diff rc=1 adjudicated PASS (TOTAL
  added CJK 5,052, all Hangul, 408 distinct, 0 non-Hangul; 56 added
  Latin strings — delta vs build 8 is exactly the new gloss words
  + NT$10,000 + one more TSMC). p8 extract 150/150, compare vs core
  build 10 CLEAN, keydiff=[]. occlusion selftest OK, 0 flags.
  boxtitle 57 titles, 1605 body lines, 0 DEFECT, 0 OBSERVE. spill
  42 boxes, 212 candidates, 0 SPILL, 212 OBSERVE. Render: lock
  claimed 12:56:08Z (sleeper pid 38534), memory available 1,293 MB
  at claim, render.py RC=0, webpdf.py RC=0 (WROTE 2,401,448 bytes,
  54,251 text bytes), export RC=0, released 12:58:12Z; waited through
  the fix-zh-tw-ru-10share holder (pid 36796 verified dead at
  12:56:07Z, lock removed only after re-reading owner.txt in the same
  command), never touched a live holder's lock. Print/web pdftotext
  byte-identical (99,156 bytes each); font minima per-page [12.0,
  11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt, 0 spans below
  9.75 pt — identical to build 8 and to the core. P8 last baseline
  MEASURED (PDF span origin): lowest key-content baseline 1917.5 pt
  (key 117's note) — identical to build 7/8 and to round-2/round-3
  independent measurements; 29.5 pt clear of the footer rule. P8
  key-52 gap re-verified 2.37 pt in both PDFs (T ink ends 463.2 pt,
  홍 starts 465.6 pt, space glyph present), `WTT 홍콩` ×2,
  `WTT홍콩` ×0. Self-proofread build 9: `proofread-round4-self.md` —
  **0 issues**. Independent proofread is the coordinator's separate
  dispatch (SOP §8) — this fix round does NOT self-certify FINAL.

## 7. TO-FILL (printed in the issue)

1. **P2 weather box — Dec 14–20 daily temperatures, marked （待補）.**
   The CWA 1-week forecast for Dec 14–20 is not published until ~Dec 13.
   A fill agent must fill the daily temperatures after the forecast is out.
   The box otherwise carries verified facts (no cold air mass yet as of
   Dec 7; cooling signal ~Dec 14). The English TO-FILL para is kept
   verbatim from the core. Nothing else in the issue is TO-FILL.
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
repeats the editor's example and the promise rolls to VOL.9. Korean grey
note: 「편집부 예시로, 실제 편지가 아니다. 약속은 VOL.9로 이어진다.」

## 10. Red lines observed

- No international politics. No Chinese domestic politics (target is the
  Taiwan/Hong Kong Traditional-Chinese ecosystem — strictest red line).
- Explanations fully in Korean; no internal labels/codes/week numbers/
  "cover"/language-country kickers on reader-facing pages; title does not
  contain the masthead name.
- No Simplified-only characters in the Korean layer (freeze diff: 0
  non-Hangul added CJK).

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
cd /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-tw-ko
<venv>/python run.py                    # builds svg/*.svg, prints registry stats
<venv>/python checks.py                # quotes 2x, SIMP_ONLY_HITS, chart dots
<venv>/python /home/hatch/workspace/weekly-git/tools/freeze.py baseline --build . --core-svg svg --out <scratchdir>/freeze-baseline  # expect 8/8
<venv>/python /home/hatch/workspace/weekly-git/tools/freeze.py diff --strict-cjk --core-svg /home/hatch/workspace/weekly-git/production/2026-w51/core-zh-tw/svg --edition-svg svg --json <scratchdir>/freeze-diff.json  # rc=1, adjudicate: added CJK must be all Hangul
<venv>/python /home/hatch/workspace/weekly-git/tools/p8.py extract --p8 svg/p8-test.svg --total 150  # expect 150/150
<venv>/python /home/hatch/workspace/weekly-git/tools/p8.py compare --core-p8 /home/hatch/workspace/weekly-git/production/2026-w51/core-zh-tw/svg/p8-test.svg --edition-p8 svg/p8-test.svg --total 150  # expect CLEAN, keydiff=[]
<venv>/python /home/hatch/workspace/weekly-git/tools/occlusion_audit.py svg
<venv>/python /home/hatch/workspace/weekly-git/tools/boxtitle_check.py .
<venv>/python /home/hatch/workspace/weekly-git/tools/spill_sweep.py .
# render (lock gated, see above):
<venv>/python render.py                # cards/*.png + Lucerna-VOL8-zh-tw-ko.pdf
TMPDIR=<scratchdir> <venv>/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL8-zh-tw-ko-web.pdf
<venv>/python export_zhtw_textmd.py svg 2026-w51-zh-tw-ko.text.md "VOL.8 · Traditional Chinese text · Korean explanations"  # 3 args: the bare KIT §11 command raises IndexError
```

Gate outputs archived in the scratch dir (`run-build1..3.log`,
`checks-build1..2.log`, `freeze-baseline/`, `freeze-diff.json`,
`p8-build2.log`, `p8-keys.json`, `occlusion-build2.log`,
`boxtitle-build2.log`, `spill-build2.log`, `render-build3.log`,
`export-build3.log`, `apply-ko.log`, `fix-fit1.log`).

## 14. Open items for the coordinator

- P2 weather box TO-FILL needs a fill agent after ~Dec 13 (CWA weekly
  forecast). See §7.
- Independent proofread (SOP §8) is the coordinator's separate dispatch —
  this edition has only the builder's self-proofread round 1 (0 issues).
- VOL.9 preview (printed P7): 冬至 Dec 22, 平安夜 8-year biggest full moon
  Dec 24, HBL follow-up, readers' letters + best P8 writing.
- Not committed, not pushed, no `lint --write`, no Discord — per the
  fan-out task. Insert/commit is the coordinator's step.
