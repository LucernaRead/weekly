# proofread-round2.md — W51 ja-ko (Korean reader edition)

Independent round-2 proofread, done from scratch on the rendered product.
I did NOT build this edition. I read `WEEKLY-KIT.md`, `FIX-LOG.md` and
`proofread-round1.md` first, then verified every claim myself against the
rendered cards, SVGs, PDFs and fresh sources — I did not trust them.
Date: 2026-12-07. Scratch:
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proofread-ja-ko-r2-dec07/`.

## 1. Issues found (1)

### Issue 1 (KNOWN-PENDING, independently confirmed) — P1 photo caption contradicts the photo

- **Page:** P1 (表紙), photo caption under the lead photo.
- **Exact text on the rendered card:** `映画館の客席。『VIVANT』は、全国443館で公開されました。（1面）`
- **Evidence (my own viewing):**
  - I viewed `assets/cinema-opera.jpg` directly: it is the ornate
    pink-stone EXTERIOR facade of the Opéra cinema in Reims, shot from
    the street — arched windows, balconies, sky. No seats, no auditorium
    interior anywhere in the frame.
  - The same photo on the rendered P1 card shows the same facade; the
    caption `映画館の客席` ("cinema auditorium seats") sits directly
    beneath it and is plainly wrong.
  - Wikimedia Commons file page for the source file
    (`File:Reims_-_Le_cinéma_Opéra_A.jpg`, read 2026-12-07) describes
    it only as "Reims - Le cinéma Opéra", author Renhour48, CC0 — nothing
    about an auditorium. The error's origin is visible in the edition's
    own `assets/CREDITS.md`, which misdescribes the file as
    "Cinema auditorium, Reims, France" — the caption was written from
    that wrong description, not from the photo.
  - The core already carries the fix: `core-ja/svg/p1-hyoushi.svg`
    at the same coordinates (x=88.0, y=2252) reads `映画館の外観。『`,
    while this edition reads `映画館の客席。『`. Freeze diff confirms
    this is the ONLY frozen-Japanese divergence from current core
    (added `映画館の客席。『` vs removed `映画館の外観。『`, §5).
- **Status:** known-pending, NOT a new discovery. A core-ja fix
  (caption → `映画館の外観`) has already landed in core-ja; this
  edition is to be re-fanned-out after the core fix. The CREDITS.md
  "Cinema auditorium" line is an internal file, not reader-facing,
  and should be corrected with the same cascade — I do not count it
  as a separate issue.
- **Fix required:** caption → `映画館の外観` via the core-fix cascade,
  then a fresh full round (this round's other findings are nil).

## 2. SHA / size verification (all four match the task exactly)

| file | SHA-256 | bytes |
|---|---|---|
| `Lucerna-VOL8-JA-KO.pdf` (print) | `7ab0a0ba42527519e6a7d429d35e79c8145cbe1f6c6b2efc4d30e0ca6ec99707` | 872,561 (< 1 MB ✓) |
| `Lucerna-VOL8-JA-KO-web.pdf` (web) | `4993d43679e41e417840801622306a7e8720f4fba398f5b294b5ce73d9d1b973` | 2,559,738 (< 7 MB ✓) |
| `2026-w51-ja-ko.text.md` | `71c0a22ade4fba460756525461aaf857bbd15737d72c7cd5597683e10d4bbe22` | 57,030 |
| `ABSTRACT.txt` | `4227d40a002bf4cd63afba0fc14067d03a68c8a30d2b9fb7e88e54f934509e9d` | 241 |

## 3. text.md / ABSTRACT.txt recovery verification (extra care — PASSED)

The builder reported both files missing before the render and recreated.
I verified the recovery independently:

- **text.md re-export:** re-running the builder's `export_textmd.py`
  against the final build-3 SVGs reproduces the edition file
  byte-for-byte (SHA-256 unchanged at `71c0a22a…`, 57,030 B, 6101 lines).
  The recovered file is therefore exactly what the shipped SVGs contain.
- **P8 answers 1–150:** all present in the text.md P8 section (no gaps;
  the 113–150 duplicates are the exercise stems, also present as
  questions — expected).
- **Chinese residue:** zero Simplified-only characters in text.md (the
  only hits from a Simplified scan, `道` ×4, are Japanese contexts:
  `都道府県`, `報道`). Zero Simplified-only characters in any SVG either.
- **Print vs web text:** `pdftotext` on each PDF separately (no glob):
  byte-identical, 90,874 B each. (The builder's 52,602 B figure is the
  raw-extraction count; my `-layout` extraction is larger but identical
  across the two PDFs, which is what the gate requires.) Web PDF has a
  real text layer.
- **text.md vs rendered PDFs:** the re-export match above plus the
  print/web identity means text.md matches the rendered product. No
  mismatch found.
- **ABSTRACT.txt:** exactly 241 B, single line, no trailing newline, no
  ASCII double quotes, Korean, practice framing
  ("…150문제로 배우는 한 주 — …"), no week code, no news framing.
- **Frontmatter comparison:** `issues/2026-w51/` does not exist yet in
  this clone (W51 has not been inserted), so there is no frontmatter
  abstract/excerpt/title to compare against — ABSTRACT was verified
  standalone on its own properties. This is a limitation of the check,
  not a defect.

## 4. P8 last baseline — my own measurement: 2514.9 (guide 2560 — PASSES)

- SVG `<text y>`, all 2415 elements in `svg/p8-tesuto.svg`: maximum
  content baseline is **y = 2514.92** (answer line
  `115. A — 일본은행 회의는 12월 17일(목요일) 시작`, x=989.0).
  The only larger y is the footer at y=2624 (excluded, as it is furniture).
  No `y` attribute exists between 2514.92 and 2624.
- PDF span origins, print PDF p.8 (1462.5 × 2025 pt): maximum content
  origin is **1886.19 pt** (same 115. A line) = 1886.19 × 4/3 =
  **2514.92 card px**. Footer spans at 1968.00 pt. The two methods agree
  exactly.
- The builder claims 2518.7. That is 3.8 px higher than both true-baseline
  measurements — consistent with a PyMuPDF line-bbox-bottom reading
  (which overstates by ~3–4 px, per the P8 rule). The gate passes either
  way (2514.9 < 2560, and 2518.7 < 2560), so this is a **measurement
  correction, not a product defect and not an issue**. The correct
  recorded value is **2514.9**.

## 5. Gates re-run by me (tools/venv/bin/python only)

| gate | my result |
|---|---|
| `run.py` totals (scratch copy of the build sources, not the edition dir) | TOTAL 150 (A2 48 / B1 75 / B2 27; pages 10/18/18/18/18/18/12/38; types 빈칸 채우기 50 / 객관식 51 / 연결하기 12 / 문장 만들기 8 / 참/거짓 11 / 빈칸 객관식 13 / 번역 4 / 작문 1; model chars 166). 0 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE. |
| freeze repro (rebuilt SVGs vs shipped SVGs) | **8/8 SHA match** |
| `p8.py extract` (P8 SVG) | **150/150** |
| `p8.py compare` vs core-ja P8 | **CLEAN**, keydiff [137, 138, 139, 140] (E-section translation stems, expected) |
| `occlusion_audit.py` (selftest first) | selftest OK; edition **0 flags**; core 0 flags; NEW vs core 0 |
| `boxtitle_check.py` | 51 titles, 587 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal** |
| `freeze.py diff` core vs edition | added CJK **3228** (builder claimed 3226 — see note), added Latin strings 25 |
| D2 `junction_scan.py` re-run | log **byte-identical** to the builder's build-3 log: 2572 junctions, 283 spaced, min spaced ink gap **2.4 px** (`___` blank → Japanese, P5), 0 COLLAPSED, 45 TOUCHING (all unspaced, no space intended) |

**Freeze-diff note (not an issue):** my total 3228 vs the builder's 3226
differs by exactly 2 — the caption characters `客` + `席`, which now
count as added because core-ja has since been fixed to `外観`. Every
other added kanji string is a Japanese gloss/quote or a ±1 reflow
fragment (`興行収入`, `流星群`, `利上げ`, `給付金`, `減税`, `敗者復活`,
`紅白歌合戦`, …); the removed side is the Chinese explanation layer
(`语`, `周报`, `的`, …). No Simplified Chinese in the added side, no
unexplained Japanese addition. The ONLY frozen-content divergence from
current core is the caption (Issue 1).

**D2 spot checks (my own eyes):** P8 `VIVANT는` answer lines (1, 2, 7,
121, 137) at 2× zoom — the particle attaches directly to VIVANT with
no collision and no missing space (no space is intended there; the
junction model's mid ≈ −0.1 to +0.2 px on those lines is sub-pixel).
P7 frozen `（8面の作文）` at 8× zoom — no overlap, no collision; the
`8` is clean and the closing `）` is clear. The opening `（` renders
very thin (a full-width-paren font artifact); the character IS present
in the SVG text and in the PDF text layer, and the layout is
byte-identical to core-ja at the same coordinates — a shared core
property, not an edition defect.

## 6. Facts re-checked against fresh sources (2026-12-07)

- **VIVANT** (Mynavi, Cinema Today, eiga.com, Real Sound, Natalie —
  all 2026-12-07): opened Dec 4, 443 cinemas incl. 65 IMAX; day-1
  1.18M admissions / ¥1.9B; 3-day 3.58M / ¥5.8B; all-time No.1 for a
  film released in Japan, beating Demon Slayer 2025 3-day ¥5.52B
  (Natalie: "約55億円"). Korean notes (58억, 443개, 358만, 19억,
  55.2억) match. ✓
- **Geminids** (WeatherNews 2026-12-07, NAOJ via WeatherNews): peak
  Dec 14 ~23:00; moon sets ~21:00 on the 14th; 35–40/hr at 21:00,
  ~60/hr 00:00–02:00 on the 15th. Korean notes match. ✓
- **BOJ** (Kyodo via OANDA, Jiji, Reuters — Dec 6–7): meeting Dec 17–18;
  policy rate 1.25% → 1.5% (direction reported Dec 6, not yet decided —
  the edition correctly frames it as 方針 and leaves the result
  TO-FILL); ~31 years since 1995 (April 1995); 3rd rise this year, first
  3-in-a-year in 37 years (1989); Ueda Nagoya speech Nov 30; oil/yen
  background. Korean notes match. ✓
- **M-1** (Natalie, official schedule): final Dec 20 (Sun) 18:30–22:10;
  revival 15:00–18:30; 9 finalists + 1 revival = 10 acts; prize ¥10M;
  record 12,663 entries; semi-final Dec 3 (Thu), 31 acts (30 + wildcard
  Evers); Einstein / Kūzen Meteo / Shinmi first-timers; Shinmi formed
  ~4 months ago ("結成約4カ月" is consistent with "結成0年" reports).
  Korean notes match. ✓
- **Dates** (`date -d`, Asia/Tokyo): 12-14 Mon, 12-16 Wed, 12-17 Thu,
  12-18 Fri, 12-19 Sat, 12-20 Sun, 12-23 Wed, 12-24 Thu, 12-25 Fri,
  12-31 Thu, 12-03 Thu, 12-04 Fri, 12-06 Sun, 12-07 Mon, 12-01 Tue,
  11-30 Mon. All match the weekday claims in the Korean notes. ✓
- No international politics anywhere in the edition. ✓

## 7. Keys 1–150 — independently re-derived (spot-checked across all sections)

I re-derived keys from the Japanese stems/options/articles rather than
copying the key list, and checked the Korean answer notes against them:

- A (Q1–Q60): Q1–Q10 VIVANT/Geminids/kanji numbers; Q11–Q15
  (12月から / 減ります / 決まっていません / 300円 / 12月31日);
  Q16–Q20 (給付金/減税/宝くじ/値引き glosses); Q21–Q24 (3万〜6万 /
  2万5000 / 1.5倍 / 31日); Q25–Q28 matching (c/b/a/d); Q29–Q34
  (12月14日 / 清水寺 / 42組 / 12月31日 / 193.6億円 / 1995年);
  Q35–Q38 (12月14日ごろ / 7組 / 「タッチ」 / 1326万人); Q39–Q42
  sentence building; Q43–Q46 matching (c/b/a/d); Q47–Q60 incl. Q51
  (10試合 — the 2延期分 are Dec 16, not part of the 10), Q53/Q54
  (21.0975km / 42.195km), Q56 (16日), Q60 B (神戸対横浜FM — the
  article lists it as a 注目カード; "鹿島対柏" is not listed: the
  article has 鹿島対町田 and ガンバ対柏, so B is uniquely correct;
  Fix 2's `J1` is present in the answer note). ✓
- B (Q61–Q96): Q61 × (19日→20日), Q62 ○ (女子5区間), Q63 ○ (中国4連覇),
  Q64 × (日本は中国に勝ちました→負けました), Q65–Q70 (12月20日 /
  12,663組 / 10組 / 2027年3月19日 / 2160円 / 12月3日), Q71–Q74
  (18時30分 / 15時 / 16名 / 100万), Q75 ○, Q76 ×, Q77 ○ (しんみ
  結成約4カ月), Q78 × (2026年→2027年), Q79–Q82 (1000万円 / 初めて /
  前田真剣佑 / 12月1日), Q83–Q87 (12月17日・18日 / 1.5% / 約31年ぶり /
  3回目 / 原油高と円安による物価の上振れリスク), Q88–Q93 numbers
  (58 / 55.2 / 2.8 / 193.6 / 136日 / 4位), Q94 (6日 — 共同通信12月6日
  の報道), Q95 (30日 — 植田総裁名古屋講演), Q96 (1.25%), Q97–Q100
  (7月24日 / × / ○ / ○). ✓
- C (Q101–Q112): 101 A, 102 極大, 103 A, 104 ふたご座, 105 C
  (りくりゅう = フィギュアスケートのペアの2人), 106 言語化, 107 A,
  108 ちいかわ, 109 B, 110 政策金利, 111 C, 112 31. ✓
- D (Q113–Q136): weekday chronicle 113 A(月) / 114 B(水) / 115 A(木) /
  116 B(金) / 117 A(土) / 118 B(日) / 119 A(水) / 120 B(木) — all
  match `date -d`; 121–132 (58 / 23時ごろ / 19時20分 / 300円 / 4連覇 /
  1000万円 / 1.5% / 前田真剣佑 / C/A/B/C from the P8 reading passage);
  133–136 sentence building (主語+時間+目的語+動詞 etc. all match the
  Japanese sentences). ✓
- E (Q137–Q140, translation): re-derived from the Japanese sentences —
  137 VIVANT 3-day ¥5.8B exceeded; 138 kanji announced Dec 14; 139 ekiden
  Dec 20 in Kyoto; 140 BOJ meets Dec 17–18. Korean translations are
  correct and natural; all four notes now read `N면 참조` (Fix 1
  verified in the render). ✓
- F (Q141–Q144, matching): 流星群 c, 利上げ a, 興行収入 b, 敗者復活 d. ✓
- G/H (Q145–Q150): 145 A (見に行く), 146 B (ます形), 147 B (月明かりなし),
  148 A (ます形), 149 A (どういたしまして = 천만에요), 150 model essay
  — I counted it myself: **166 characters exactly** (excluding the `例：`
  prefix, matching the "166字" claim). ✓
- Single-choice key distribution: 64 single-letter keys A24/B23/C17
  (3-choice A17/B17/C17 + 2-choice A7/B6). No fallback. ✓
- Korean layer spot checks: P1 glosses (興行収入 = 영화 흥행 수입,
  動員 = 영화를 본 사람 수, 上回る = 넘다, 歴代 = 지금까지 중에서),
  P2 word cards (給付金/減税/宝くじ/イルミネーション), P7 clinic
  notes (来週→미래형, て-form connections, ので reason) — all correct,
  natural Korean; no wrong-language strings; `해설 — ` prefixes and
  `N면` page refs consistent.

## 8. Visual inspection of all 8 rendered cards (1950×2700)

- **P1:** masthead, band, lead, 3 columns, quiz Q7–Q10, footer all clean.
  The ONLY defect is Issue 1 (caption vs photo). Photo credit reads
  `Renhour48` in the SVG — I first misread it as "Renhou48" off the
  small render and then verified the SVG text: it is `Renhour48`,
  matching the Commons author name. No defect.
- **P2:** article, right rail, 12月のことば cards with Korean glosses,
  exercises Q11–28, footer. No overflow/overlap.
- **P3:** Kiyomizu-dera photo with correct caption, TO-FILL ×2 boxed and
  unfilled, culture calendar, Q29–46. The `アナ / ウンサーです` split
  across columns is the core's own flow (byte-identical Japanese), not
  an edition defect.
- **P4:** ekiden/WTT/J1 article, TO-FILL ×1 boxed and unfilled, right
  rail, "20日は駅伝とM-1" band, Q47–64. Clean.
- **P5:** M-1/マッシュル/福袋 article, microphone photo with correct
  caption (`マイク。M-1の決勝は、12月20日です。`), TO-FILL ×1 boxed
  and unfilled, Q65–82. Clean.
- **P6:** BOJ/film-records article, TO-FILL ×1 boxed and unfilled, chart
  (VIVANT 58億 vs 鬼滅 55.2億 — labels clear of bars), Q83–100. Clean.
- **P7:** three language columns (Q101–112), まちがい診療所 with Korean
  notes, 今年の漢字 band, 今週のフレーズ 8 pairs with Korean
  translations, 来週 (VOL.9) teaser band. Clean; `（8` stem verified
  at 8× (§5).
- **P8:** sections A–H (Q113–150), Tokyo Tower photo with correct
  caption, Answers appendix 1–150 in 4 columns. Last line
  "150. ✓ 이 면 H 부분의 모범 글(166자)" ends well above the footer;
  last baseline 2514.9 (§4). Clean.

## 9. Reader-facing hygiene

- No Simplified Chinese anywhere in the SVGs or text.md (§3, §5).
- No internal labels in reader text: `2026-w51` 0, `cover` 0, `SOP` 0,
  `proofread` 0 in text elements. The `W51`/`w51`/`SOP` hits from a raw
  grep are all inside base64 JPEG data, not text. `TO-FILL` ×5 is the
  designed pending-fill placeholder mechanism (all 5 boxed and unfilled,
  §8) — not a hygiene violation.
- Title (P1 headline `『VIVANT』、公開3日で58億円！`) contains no
  masthead name. Excerpt/abstract: the abstract is practice-framed
  (§3); no frontmatter exists yet to check the excerpt against (§3).
- Print PDF 872,561 B < 1 MB; web PDF has a real text layer (§3).

## 10. TO-FILL (5, all boxed and unfilled — confirmed on the cards)

P3 ×2 (今年の漢字 / 紅白曲目), P4 ×1 (日銀決定結果), P5 ×1 (M-1優勝者),
P6 ×1 (駅伝優勝校). None invented, none filled.

## 11. Non-issues recorded (for the record, not counted)

- P8 last baseline 2514.9 vs builder's claimed 2518.7 (§4) — measurement
  difference, gate passes either way.
- Freeze-diff total 3228 vs builder's 3226 (§5) — fully explained by
  the caption fix having landed in core after the builder's count.
- P7 `（8` open paren renders very thin (§5) — identical to FINAL
  core-ja at the same coordinates; no overlap; character present in
  SVG text and PDF text layer.
- `assets/CREDITS.md` calls the cinema photo "Cinema auditorium"
  (§1) — internal file, to be fixed with the caption cascade.

## 12. Conclusion

Everything else verified from scratch: facts, dates, all 150 keys,
Korean layer, geometry, gates, text.md recovery, P8 baseline, TO-FILL,
hygiene. Apart from the known P1 caption, I found **zero** additional
issues. The caption is the sole blocker; the edition goes FINAL after
the core-fix cascade (caption → `映画館の外観`) plus a fresh full round.

**Verdict: NOT FINAL — 1 issue.**
