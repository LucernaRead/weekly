# Lucerna Weekly — VOL.8 Traditional Chinese × English (W51 zh-tw-en fan-out)

## Edition identity

- **Pairing:** zh-tw × en — Traditional Chinese text, explanations in English.
- **Issue week:** Monday 2026-12-14 to Sunday 2026-12-20 (VOL.8; from
  `production/volumes.json`, already allocated).
- **Slug:** `2026-w51-zh-tw-en`. Edition dir:
  `production/2026-w51/2026-w51-zh-tw-en/`.
- **Masthead:** Lucerna (no article — Chinese is article-less),
  UnifrakturMaguntia 147pt.
- **Top strip (P1):** left `VOL.8　繁體中文版`, centre
  `台灣　香港　TAIWAN AND HONG KONG`, right `2026年12月14日至12月20日`
  (same as core).
- **Edition line (P1, 36pt bold, OLIVE):**
  `繁體中文週報　VOL.8　流星雨　雙片對決　馬拉松` (same as core).
- **Badge line (P1, 16pt, GREY):**
  `繁體中文正文　英語講解 — Traditional Chinese text with explanations in English, for English-speaking readers`.
  Footer on all pages:
  `Lucerna　繁體中文週報 VOL.8　繁體中文正文　英語講解`.
- **Format:** 8 pages (a multiple of 4), 1462.5×2025 pt (1950×2700 px),
  4 columns, newsprint paper #fbfaf6. Same layout, images, charts and
  exercise registry as the zh-tw core.
- **Traditional Chinese is natively produced for the Taiwan/Hong Kong
  ecosystem.** It is not converted or transcoded from any Simplified
  edition; Simplified and Traditional are independent editions that are
  never translated into each other. No zh-cn text was copied or converted
  anywhere in this build.

## Fan-out method

- Core `production/2026-w51/core-zh-tw/` is FINAL (independent proofread
  round 3: **Verdict: FINAL — 0 issues**, build 5; print 12,309,881 B SHA
  `3af8b7bd90d57f927babdb5073c878782e3280d2bd8de578d91b94e08f42ca84`,
  web 2,414,336 B SHA
  `8f38234f08621c0e9e1141aa05fb554be0639f2be3787a10820d042ea1544507`).
  This edition changes **only the explanation layer**: glosses, bylines,
  exercise notes, match-set notes, grey prompts, chart captions, P7
  language columns, P8 writing note and keys footer, badge and footers
  are rewritten in English; all Traditional Chinese target text, exercise
  stems, options, numbers, dates and facts are byte-identical to the core
  (verified by SVG multiset diff — every removed string is an old Chinese
  explanation string; every added string is an English explanation string
  or a wrap fragment of an inline Chinese term).
- Sources were rewritten with `apply_fanout_en.py` (scratch
  `apply-en.log`), then fixed in three fix rounds (see "Fix record" below).
  Content modules run only via the single one-process driver `run.py`,
  never standalone. Python build sources were never edited with a text
  editor — all edits are exact-string replacements via exec Python.
- `.text.md` is exported from this edition's own SVG text layer
  (source-side, never from PDF).

## Lead + topics (unchanged from core)

- **Lead:** Geminids peak Mon Dec 14 22:00, ZHR up to 150, moon sets
  ~21:33, best until 02:00 Dec 15, parent asteroid 3200 Phaethon.
  Second story: Dune 3 (Dec 15, Taiwan) vs Avengers: Doomsday (Dec 16,
  Taiwan; US both Dec 18; IMAX to Dune, Avengers first non-IMAX with
  Disney "INFINITY VISION"; Villeneuve disappointed).
- **P2 Life:** warm winter late (Dec highs 31–32°C, no first cold air mass
  yet as of Dec 7; Taipei ≤14°C definition; 30-yr average first arrival
  Dec 8; cooling signal ~Dec 14); LINE FB-only accounts must bind a phone
  by Dec 31 23:59 or deletion; 健康幣 redeemable from Dec 1 (1,000+
  coins, 15,000+ outlets, ~960k participants, ~299k at threshold as of
  Nov 27); 北區50嵐 price rise Dec 30 (+5, pearl black tea medium now
  40). Weather box: TO-FILL (see below).
- **P3 Culture:** Dune vs Avengers duel; Monet to Matisse exhibition
  (Fubon Art Museum Dec 12–2027-04-13, Toledo Museum 57 works / 53
  artists, Monet Water Lilies, Van Gogh, Picasso; presale 400, full 500,
  culture coins); HK concert season (Andy Lau 20 shows from Dec 18 at
  Hong Kong Coliseum; MIRROR 14 shows Dec 11–26 AsiaWorld-Expo; 張杰
  Dec 20 Kai Tak; Eason Chan 26 shows from Dec 12); Taichung Christmas
  Carnival Dec 14–Jan 3; German Christmas Market Taoyuan Dec 18–20
  (Taoyuan Arts Plaza, 中正路1188號, 73 booths incl. 15 local vendors,
  Fri/Sat 11:00–20:00, Sun 11:00–19:00, free entry).
- **P4 Sport:** Taipei Marathon Sun Dec 20 06:30 (Taipei City Hall plaza
  start, full 9,000 / half 19,000, ~28,000 total, World Athletics gold
  label; Dec 19 Christmas breakfast run ~12,000; bib pickup Dec 17–19
  Huabo); basketball week (Fubon Braves home triple Dec 16/19/20, 4–0
  start #1; TPBL Dec 17/19/20); HBL playoffs Hsinchu Dec 14–27; WTT HK
  finals Dec 9–13 preview (results to VOL.9).
- **P5 Youth:** Spotify Wrapped / YouTube Recap Dec 2–3 (Jay Chou /
  MrBeast top local charts); Threads blueberry post (60k+ likes, ETtoday
  #1, 7 cheap alternatives); HK anime exhibitions (Frieren Nov 24–Jan 3
  Mong Kok, DoReMi 25th from Dec 4, Bocchi from Nov 13 Kai Tak) + 60th
  工展會 Dec 12–Jan 4 (900+ stalls, $10); 萊爾富 lucky bag (249/bag,
  100,000 bags, top prize 1 TSMC share, draw Feb 19 2027).
- **P6 Deep read:** Warm winter by the numbers (31–32°C, 14°C threshold,
  Dec 8 average) + black-faced spoonbills in Tainan (global ~1/3
  overwinter, Qigu/Xuejia wetlands) + Dec 14–20 timeline chart.
- **P7 Language focus:** A2 meteor words （流星雨／極大期／輻射點／
  火流星）, B1 price words （漲價／福袋／兌換／刪帳號）, B2 marathon words
  （封路／起跑／限額／金標籤）; error clinic (3 real mistakes: meteor
  daytime, 50嵐 north-only rise, marathon Dec 19 vs 20); sentence frame
  「越……越……」; readers' corner = editor's example letter (future tense,
  meteor + marathon) + deferral disclosure; 8 quotes of the week verbatim
  from this issue's articles; VOL.9 preview （冬至 Dec 21, 平安夜
  8-year biggest full moon Dec 24, HBL follow-up, letters + best P8
  writing).
- **P8 Test & keys:** A true/false 6, B big quiz 10, C fill-in 10,
  D read-and-answer 5 (Xiaomei Dec 14 meteor plan + Dec 20 marathon
  cheering, future tense), E say-it-in-context 6, F writing 1 (《今晚看流星
  雨》, 120–180 chars; model 140 chars). All 150 keys in page order with
  a short note each.

## Measured totals (registry, reproduced across reruns)

- **Total exercises: 150.**
- **By level:** A2 44 · B1 74 · B2 32 (registry).
- **By page:** P1 10 · P2 18 · P3 18 · P4 18 · P5 18 · P6 18 · P7 12 · P8 38.
- **By type:** 單選 67 · 完成句子 54 · 配對 16 · 完形單選 12 · 寫作 1 (registry).
- **Images per page:** P1 0, P2 1, P3 1, P4 1, P5 1, P6 0, P7 1, P8 1 — 6 photos total, same verified files as the core.
- **Charts (same as core):** P4 timeline dots cx 188.0, 483.88, 1075.62, 1371.5; P6 timeline dots cx 188.0, 385.25, 582.5, 977.0, 1371.5 (`checks.py` PASS).
- **MCQ key balance (registry, 79 MCQs):** A 27 / B 27 / C 25 — same as core.

## Delivered files

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-zh-tw-en.pdf` (print) | 12084559 | `58d17dbef3c5f09ca1699a661d95fe40f837326a6482faa1174d5c5454323d24` |
| `Lucerna-VOL8-zh-tw-en-web.pdf` (web, text layer) | 2194162 | `7e3ef1042284bf9894df609ae43f10883576db066ebed03d73a516c115e415c9` |
| `2026-w51-zh-tw-en.text.md` | 54859 | `093b3e395135c65c375297b5000fa64b8962c6cbbb97ea2e3d0ccdafecebfb1f` |

- 8 SVGs in `svg/` (cascade build, freeze baseline 8/8 byte-identical;
  only p3-culture.svg + p5-youth.svg changed vs build 4 — the cascade fix).
- ABSTRACT.txt (reader-language abstract, single line): 326 bytes, SHA-256
  `cf268d49a3f0b1bbb2181c96d990c56af9354ae97a55d6dad871fa7d50baf7d2`.
- SVG hashes (cascade build): p1 `868e1afe3fa7d0cc`, p2 `1c910397a8c9`,
  p3 `84bc443eea4fd5fb`, p4 `951b3dcfdd5fa899`, p5 `56991e1407c5d62d`,
  p6 `282aa50d26dff9aa`, p7 `f39528ea6dfe5a04`, p8 `33db951792f9e9d9`.

## Gates (cascade build; logs in `hidden_files/w51/scratch-cascade-zh-tw-en-dec07/`)

| Gate | Result |
|---|---|
| `run.py` registry | TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE (`run-cascade.log`) |
| `checks.py` | CHECKS PASS, SIMP_ONLY_HITS [] (`checks-cascade.log`) |
| `freeze.py baseline` | 8/8 SVGs byte-identical (`freeze-baseline-post.log`) |
| `freeze.py diff --strict-cjk` vs core | rc=1 — ADJUDICATED PASS: only added CJK is 英/語 (18 chars: 9+9, same as build 4 — cascade changed no CJK vs core) (`freeze-diff-cascade.json`) |
| `p8.py extract --total 150` | 150/150 (`p8-extract-cascade.log`) |
| `p8.py compare` vs core | CLEAN, missing [] extra 0 keydiff [] (`p8-compare-cascade.json`) |
| `occlusion_audit.py` | rc=0, 0 flags, NEW vs core: 0, self-test OK (`occlusion-cascade.log`) |
| `boxtitle_check.py` | 49 titles, 783 body lines, 0 DEFECT, 0 OBSERVE (`boxtitle-cascade.log`) |
| `spill_sweep.py` | 0 SPILL, 155 OBSERVE — same non-spill class as core's 154 (`spill-cascade.log`) |
| print/web PDFs | print 12,084,559 B / web 2,194,162 B, 8 pages each, 1462.5×2025 pt (`render-cascade.log`) |
| font minima (PyMuPDF, both PDFs) | per-page [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt — identical to the core; 0 spans below the 9.75 pt W50 floor |
| pdftotext print-vs-web | IDENTICAL, 114,193 bytes each |

## Fix record (build 1 → build 3)

- **Fix 1 (gloss overflow):** build 1 run.py showed P3-main FLOW OVERFLOW
  (match_set 21px over bottom) and P4-main spilling the 「馬拉松詞卡」
  title/para past the 1020 chart boundary — English glosses wrap to
  more lines than the Chinese core. Shortened the 4 P3 glosses, 3 P4
  glosses and the P4 byline to near-core line counts (all facts kept).
  Build 2: zero warnings; P3-main ends 2357 (exactly the core's end),
  P4-main ends 756 (core 826).
- **Fix 2 (spill + occlusion):** P2/P4 「你呢？」 grey paras wrapped to 3
  lines and spilled 14.8px below their 250px boxes — shortened each to 2
  lines. P4 chart caption line 1 ran 1546.9px wide and overlapped the
  「本週賽程」 box title (TEXTX 85.5×7.8px) — shortened with en-dashes,
  now ends at 1398.2px, 63px clear. Build 3: occlusion 0, spill 0.
- **Fix 3 (visual check, build 3 → build 4):** the rendered P2 card showed
  a stray 「了。」 floating after the headline
  ("12月還穿短袖，冬天去哪了　了。"). Cause: the last body paragraph of
  column 1 ends at y=2554.5, 5.5px short of CONTENT_BOTTOM 2560, so its
  final 2-char fragment wrapped to the next flow column and landed at
  (538.5, 232.0), on the headline's visual line. All SVG gates were
  green — the fragment is inside the page, overlaps nothing, spills no
  box, and adds no CJK, so only the visual card check caught it. Fix:
  shortened the two P2 column-1 English Notes glosses by 3 lines total
  (warm-winter 8→6 lines, LINE 7→6 lines; all facts kept, target text
  untouched) so the last paragraph ends at y=2476 and 「了。」 wraps to
  y=2512.68 inside column 1, as in the core. Only p2-life.svg changed.
  Build 4: all gates re-run green; P2 card re-checked visually, headline
  clean, paragraph ends 「…都已經漲過了。」 complete at the column foot.
- **Cascade fix (core build 6 + build 7 → this edition):** ported the two
  core fixes only — P5 dates (Bocchi 展 12月4日 → 11月13日, 張國榮展
  展到12月13日 → 展到2027年1月4日, 萊爾富福袋 12月1日 → 12月9日開賣;
  para + English gloss + timeline fiche each) and the P3 Monet caption
  (「真跡正在富邦美術館展出」 → 「美國芝加哥藝術學院藏。圖中這幅並非
  富邦美術館展出的版本。」 + Art Institute of Chicago credit). No
  exercise key/stem depends on the dates or the caption year; ex. 66 note
  stays true. Only p3 + p5 SVGs changed; all gates re-run green (see
  "Gates (cascade build)" above); all 8 cards re-checked visually.
  Full log: `FIX-LOG.md`.

## Translation decisions

- Follows W50 2026-w50-zh-tw-en exactly: glosses fully translated;
  exercise notes translated; P7 language columns translated with the
  Chinese words kept inline (the words being taught); error-clinic
  correction lines stay Chinese, only the note line is English; quotes
  stay Chinese verbatim, glosses translated; match-set answer lines
  translated with the Chinese headword kept; film/book titles, personal
  names and place names stay in Chinese inside English sentences.
- Team names: established English short names where W50 set the pattern
  (Braves, Pilots, GhostHawks, DEA, Mars, Kings, Aquas, Lioneers);
  洋基工程 has no established English name — kept in Chinese.
- Ex. 71 key kept as in the core (周杰倫) per task instruction; the
  round-3 ambiguity note is not a defect.
- P2 weather box grey line was already English in the core — carried over
  unchanged. P4 schedule-box grey line and P5 lucky-bag file grey line
  were already English in the core — unchanged.
- Readers' corner: the example letter and the deferral disclosure stay in
  Chinese (target-language text); only the grey note is English.

## TO-FILL (printed in the issue, carried over from the core)

- **P2 weather box — Dec 14–20 daily temperatures, marked （待補）.**
  The CWA 1-week forecast for Dec 14–20 is not published until ~Dec 13.
  A fill agent must fill the daily temperatures after the forecast is out.
  The box otherwise carries verified facts (no cold air mass yet as of
  Dec 7; cooling signal ~Dec 14). Nothing else in the issue is invented
  or pre-written.

## F-MAIL rule

- Only letters the user sends directly count — never invent a reader
  letter. No real letter had arrived by press time. P7 prints the
  editor's example letter (clearly labelled, note in English) plus the
  deferral disclosure; the promise rolls to VOL.9.

## Self-proofread round 1

- `proofread-round1.md` — text-level proofread complete: all 150 keys
  verified against stems, 0 defects in the English layer. **Visual
  8-card check COMPLETE (build 4): all 8 rendered cards inspected; one
  genuine defect found on P2 (stray 「了。」 after the headline) and fixed
  in Fix 3; P2 re-rendered and re-checked clean. PDF gates complete
  (8 pages each, font minima identical to core, print/web pdftotext
  identical).**

## Blocker — RESOLVED

- **RENDER DONE (build 4).** The stale lock (pid 71857, dead since
  ~14:00Z) was claimed at 14:30:29Z by fix-zh-cn-r2-dec07, so the
  removal path no longer applied; this edition's driver then queued on
  the mkdir protocol behind fix-zh-cn, fix-ko, core-nl, fanout-zh-tw-it,
  fix-pt, fanout-zh-tw-ko, en-zh-cn, fanout-zh-tw-de, fix-zh-tw-es and
  fanout-zh-tw-it, acquiring the lock at 15:32:37Z (pid 28392, 1575 MB
  available) and releasing it at 15:39:18Z after RENDER-CHAIN-OK.
  Build-3 PDFs were rendered first (14:40:52–14:45:25Z) for the visual
  check that found the P2 defect; build-4 PDFs above supersede them.
- **To finish:** independent proofread (separate dispatch); insert/commit
  is the coordinator's step. Everything else is done.

## Reproducible build

Build code lives in `production/2026-w51/2026-w51-zh-tw-en/` (bslib4.py,
svglib.py, run.py, render.py, content12/34/56/7/8.py, checks.py,
export_zhtw_textmd.py, assets/). Run with the toolkit venv, holding the
w51 render lock (mkdir protocol, 120s poll; release only after verifying
the owner is yours):

```
cd ~/workspace/weekly-git/production/2026-w51/2026-w51-zh-tw-en
~/workspace/weekly-git/tools/venv/bin/python run.py
~/workspace/weekly-git/tools/venv/bin/python checks.py
~/workspace/weekly-git/tools/venv/bin/python render.py
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL8-zh-tw-en-web.pdf
~/workspace/weekly-git/tools/venv/bin/python export_zhtw_textmd.py svg 2026-w51-zh-tw-en.text.md "VOL.8 · Traditional Chinese text · English explanations"
```

Outputs: 8 SVGs in `svg/`, 8 full-page PNGs in `cards/`, print PDF
`Lucerna-VOL8-zh-tw-en.pdf`, web PDF `Lucerna-VOL8-zh-tw-en-web.pdf`
(text layer via webpdf.py only), `2026-w51-zh-tw-en.text.md`.

## Delivery note

- **Not committed, not pushed, no `lint --write`, no Discord** — per the
  fan-out task. Insert/commit is the coordinator's step.
- **Independent proofread** for this edition is a separate dispatch (not
  done in this run); the builder's self-check (text level) + gates above
  are complete except the render-blocked items.
