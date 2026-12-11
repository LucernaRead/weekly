**Verdict: FINAL — 0 issues.**

# proofread-round5.md — W51 ja-ko correction (Method A, core-layer JP fonts)

Independent proofread (round 5), fresh and full, on the corrected render.
I did NOT build, fix, or cascade this edition. Every claim below was
verified by me against the rendered product, the SVGs, the PDFs, and
external sources — I did not trust the FIX2-LOG, the round-4 report, or
the coordinator's SHA table. Date: 2026-12-11 (UTC).
Scratch:
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ja-ko-r5-dec10/`.

## 1. Post-fix SHA / size verification (on disk, measured by me)

| file | SHA-256 | bytes | claim |
|---|---|---|---|
| `2026-w51-ja-ko.text.md` | `6a44fcb001a088ece9f21d379f27352896c918f4992948cb20f99b556502d979` | 57,030 | match |
| `Lucerna-VOL8-JA-KO.pdf` (print) | `3575f788912a4dd7d878933b593c926aaac64725bbacb3b2bc2939a35647ee4b` | 879,594 (< 1 MB) | match |
| `Lucerna-VOL8-JA-KO-web.pdf` (web) | `04dd39b94a08dac1e00ed6744b6013bf0f06ffe2285adfbf7635ceb819e8a75b` | 1,563,932 (< 7 MB) | match |
| `ABSTRACT.txt` | `4227d40a002bf4cd63afba0fc14067d03a68c8a30d2b9fb7e88e54f934509e9d` | 241 | match |

Installed `text.md` is unchanged from publication (same SHA/size as
round 4) and has no Answers appendix it never had (no `Answers`/`답안`
section; only the P8 key's own `정답이` note inside Q150). I did NOT run
`append_answers.py`. No edition file was edited by me.

## 2. Fonts — independently re-verified (both locales, both PDFs)

`pdffonts` run by me on both installed PDFs (full listings saved in
scratch as `pdffonts-print-r5.txt` / `pdffonts-web-r5.txt`):

- Print: `NotoSansCJKjp-Regular/Bold`, `NotoSerifCJKjp-Regular/Bold`
  AND `NotoSansCJKkr-Regular/Bold`, `NotoSerifCJKkr-Regular/Bold`
  (all embedded + subset), plus Newsreader and UnifrakturMaguntia.
- Web: `LucernaNotoSansCJKJP` / `LucernaNotoSerifCJKJP` (Regular+Bold)
  AND `LucernaNotoSansCJKKR` / `LucernaNotoSerifCJKKR` (Regular+Bold).
- 0 SC faces, 0 TC faces on either PDF (checked for `CJKsc`/`CJKtc`).

Per-layer glyph spot-check: I re-read the fix scratch's
`pixel_check.json` myself — 13/13 rows vote JP in the fixed print
(勝 serif 43/43, 漢 31/31, 週 sans 12/12, 習 sans bold 6/6, etc.) and
13/13 vote KR in the published print. Core-layer Han now renders in JP
forms. Hangul: viewed on all 8 rendered cards — Korean explanations
render identically, no Hangul regression by eye (Hangul is identical in
JP vs KR faces, as expected; nothing in the Korean text looked wrong,
missing, or re-shaped).

## 3. Census adjudication — confirmed by me from census.json

Read `scratch-correction-ja-ko-dec10/census.json` and
`layer_split.json` myself:

- Rendered Han: 4,458 occurrences / 498 distinct; JP–KR differing set
  472 occ / 60 distinct — reproduces the sweep exactly.
- Sweep content-based split: reader-layer Han = 2 occurrences
  (収 ×1, 語 ×1), 0 in the differing set; core-layer Han = 4,456 occ /
  498 distinct, differing 472 / 60.
- `reader_han_strings` (32 strings): every one is a Japanese
  vocabulary term, name, or sentence quoted/glossed inside a Korean
  explanation — 興行収入, 減税, 給付金, 風物詩, 発着点, 政策金利,
  来週, 紅白歌合戦, 初出場, 前田真剣佑, 流星群, 言語化, 酷暑日,
  敗者復活, plus bilingual headers and P8 keys. I read the full list:
  **zero Korean Hanja** — Korean words are all Hangul. The two
  sweep-split reader chars (収, 語) are inside Japanese words with
  JP/KR-identical glyphs.
- Adjudication confirmed: every Han char in this edition is Japanese
  and correctly routes to JP faces. Method A misroutes nothing; this is
  not Method C territory. METHOD.md §9's classification of ja-ko as
  Method A stands.

## 4. Full text read + answers (all 150, checked against the articles)

Read the entire `.text.md` (6,101 lines) end to end. All 150 exercises
present with their keys in the P8 key; I checked each key against its
article (not just the key list). Spot-checked in detail, all correct:

- Q1–Q10 (VIVANT / Geminids): 58 / 443 / 19 / 358 / 55.2 / 14 / A / B /
  C / A — all match the P1 articles.
- Q11–Q28 (P2 money): B / C / A / B / C, 給付金 / 減税 / 25 / 10 /
  27, 3万〜6万 / 2万5000 / 1.5 / 31, matching c / b / a / d.
- Q29–Q46 (P3 kanji / Kōhaku): B / C / A (42組 = 20+21+1) / B / C,
  1995 / 14 / 7 / タッチ / 1326, sentence builds 39–42, matching
  c / b / a / d.
- Q47–Q64 (P4 ekiden / J1 / table tennis): C / A / B / C / A, 58 /
  21.0975 / 42.195 / 29 / 16, B (タスキ) / C (2年ぶりの王座奪還) /
  A (2028 LA) / B (神戸対横浜FM), ×○○×.
- Q65–Q82 (P5 M-1 / Mashle): C / A / B / C / A, 3 / 18 / 15 / 16 /
  100, ○××○, 1000 / 初めて / 前田真剣佑 / 1.
- Q83–Q100 (P6 BOJ / chart): B / C / A / B / C, 58 / 55.2 / 2.8
  (58−55.2) / 193.6 / 136 / 4, 6 / 30 / 1.25 / 7, ×○○.
- Q101–Q112 (P7 words): A / 極大 / A / ふたご座 / C / 言語化 / A /
  ちいかわ / B / 政策金利 / C / 31.
- Q113–Q120 (week chronicle): A / B / A / B / A / B / A / B — all
  weekdays verified with `date -d` (Asia/Tokyo) below.
- Q121–Q132: A / B / B / A / B / C / A / B / C / A / B / C.
- Q133–Q136 sentence builds, Q137–Q140 E-translations (see §7),
  Q141–Q144 matching c / a / b / d, Q145–Q149 dialogue A / B / B /
  A / A, Q150 model essay counted by me: **166 chars** excluding the
  `例：` label, as claimed.
- Two first-glance traps re-checked and correct: Q97 asks the MONTH
  (7月, the Chiikawa film's July 24 opening); Q127 asks the POST-hike
  rate (1.5%, key A, not the current 1.25%). Q98 is × — the hike is a
  reported方針, not yet decided — consistent with the P6 article.

## 5. External fact check (Japanese target news, week 2026-12-14–20)

Verified against live sources, not just core-ja:

- **Geminids** (NAOJ, nao.ac.jp/astro/sky/2026/12-topics02.html):
  peak Dec 14 ~23:00, moon sets ~21:00, 35–40/hr at ~21:00,
  ~60/hr 00:00–02:00 Dec 15 — edition matches exactly.
- **VIVANT** (Movie Walker / Nikkan Sports, Dec 7–8): opened Dec 4 in
  443 theatres (IMAX 65), 3-day 3.58M admissions / ¥5.8B, opening day
  1.18M / ¥1.9B, beat Demon Slayer's ¥5.52B, S2 finale rating 21.8%,
  Kogyo Tsushin figures — edition matches exactly.
- **M-1 2026** (Dec 8–10 reporting): final Dec 20 18:30, loser
  revival same day 15:00, record 12,663 entries, 9 finalists
  (真空ジェシカ, ヤーレンズ, 豪快キャプテン, しんみ, ダンビラムーチョ,
  ミキ, ジョックロック, 空前メテオ, アインシュタイン), first-timers
  空前メテオ / しんみ / アインシュタイン, +1 revival winner = 10,
  prize ¥10M — edition matches exactly.
- **BOJ** (Kyodo, Dec 6): Dec 17–18 meeting, 1.25% → 1.5% policy
  communicated to the government, ~31-year high since 1995, 3rd hike
  of the year / first 3-in-a-year in 37 years, Ueda's Nov 30 Nagoya
  speech, oil-price / yen-weakness upside risk — edition matches
  exactly.
- **Ekiden** (Resemom / prefectural releases, Nov 22): Dec 20,
  men's 77th / women's 38th, 58 schools each (47 + 11), women 10:20 /
  men 12:30, 21.0975 km / 42.195 km, Takebishi Stadium Kyoto —
  edition matches exactly. 佐久長聖: 29 straight appearances, last
  year 10th, aiming for a title return after 2 years (SBC/TVer,
  Dec 1–2) — edition matches.
- **Weekdays** — every date+weekday in the edition checked with
  `date -d` (Asia/Tokyo): 12/14 Mon, 12/16 Wed, 12/17 Thu, 12/18 Fri,
  12/19 Sat, 12/20 Sun, 12/23 Wed, 12/24 Thu, 12/25 Fri, 12/31 Thu,
  12/4 Fri, 12/9 Wed, 12/12 Sat, 12/3 Thu, 12/7 Mon, 11/30 Mon,
  12/6 Sun, 12/1 Tue, 11/29 Sun, 11/3 Tue, 11/4 Wed, 11/24 Tue,
  12/27 Sun, 2027-03-19 Fri, 2027-01-09 Sat. All correct.

## 6. All 8 cards viewed (installed print PDF, 150 dpi renders)

- **P1 表紙**: masthead, VIVANT lead, Geminids box, trend list,
  "数字で見る今週", quiz Q7–Q10, footer badge — clean.
- **P2 くらし**: money/lottery article, 12月のことば boxes, Q11–Q28
  — clean.
- **P3 ぶんか**: kanji + Kōhaku, calendar, Q29–Q46 — clean; Kiyomizu
  photo intact, no watermark remnant anywhere (0 "REDMI" /
  "2026.06.18" hits in the PDF text layer); `pdfimages -list`
  matches round 4's record (P1 553×369 57.5K, P3 269×187 13.5K,
  P5 278×184 6063B, P8 268×202 13.9K).
- **P4 スポーツ**: ekiden + J1 + table tennis, Q47–Q64 — clean.
- **P5 若者・エンタメ**: M-1 final, Mashle, mic photo, Q65–Q82 —
  clean.
- **P6 深読み**: BOJ, chart bars (58億円 / 55.2億円) with labels clear
  of the bars, Q83–Q100 — clean.
- **P7 ことば**: A2/B1/B2 columns, Q101–Q112, まちがい診療所,
  今週のフレーム + 今週のフレーズ (both also in core-ja — two
  different intentional sections, not a typo), 来週 (VOL.9) — clean.
- **P8 テストと答え**: Q113–Q150, all 150 answers present, model
  essay, Tokyo Tower photo — clean. P8 SVG true last baseline
  y=2514.92 (footer 2624 excluded), inside the 2560 guide — matches
  round 4 exactly.

Round-4 fixes re-verified on the new render: P1 caption reads
`映画館の外観。『VIVANT』は、全国443館で公開されました。（1面）`;
`外観` 1× / `客席` 0× in text.md and in all 8 SVGs; Kiyomizu
watermark gone (§6 P3).

## 7. Gates (re-run by me; logs in scratch)

- **run.py repro (scratch copy, never the edition dir)**: rc=0,
  TOTAL 150 (A2 48 / B1 75 / B2 27; by page 10/18/18/18/18/18/12/38),
  0 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE. Repro SVGs
  8/8 byte-identical to the edition SVGs.
- **freeze baseline (core-ja)**: 8/8 SVGs byte-identical; core SVGs
  unchanged by the run.
- **freeze diff core vs edition**: CJK added 3226, Latin added 25 —
  identical to round 4. I adjudicated all 25 Latin additions myself
  from `freeze-diff.json`: every one is an expected proper noun/unit
  already in the Japanese content — J1, M-1, VOL.9, km (21.0975km /
  42.195km), FM, LA. The P1 CJK additions include 興/収 from the
  Korean 해설 quoting 興行収入 — expected reader glosses.
- **P8**: extract 150/150 noted; compare vs core-ja **CLEAN**,
  missing=[] extra_count=0, keydiff=[137, 138, 139, 140] — the four
  E-translation notes, whose Korean stems differ from core by design
  (uniform `N면 참조` page refs verified present: 137 → 1면,
  138 → 3면, 139 → 4면, 140 → 7면). Expected, as in round 4.
- **Occlusion**: 0 flags (selftest OK, all classes fired); core 0,
  NEW vs core 0.
- **Line-break scan** (published SVGs vs current SVGs, edition's own
  `text_w` grouping): 1,171 lines both sides, 0 text / 0 y / 0
  line-start-x differences. Element count 6,076 → 9,544 (run splits,
  expected).
- **Print/web text**: PyMuPDF per-page character multisets identical
  on all 8 pages (19,336 chars; per page 1972/1989/1877/2055/1790/
  1849/2302/5502) — print = web, and new print = published print.
  No text change from the font fix.
- **Web slim render diff** (FAT web → installed web, 100 dpi, re-run
  by me): pg-1 0.000311, pg-2 0.000000, pg-3 0.000106, pg-4 0.000000,
  pg-5 0.000048, pg-6 0.000000, pg-7 0.000000, pg-8 0.000124.
  **Worst 0.000311 ≤ 0.0005 — PASS.**
- **Golden phrases / kinsoku** (ja-core-checks logic, re-run read-only
  with the dump redirected to my scratch — the edition copy's
  hard-coded dump path points at a deleted scratch dir, so I ran an
  adapted copy): all 8 phrases 1×, KINSOKU visual-line-start hits [],
  bandscan collisions ok ok.
- **P8 answer zone**: min font 9.98 pt (median 9.98 pt); level chips
  core = edition {A2: 9, B1: 24, B2: 2}. §1.1 palette: paper #fbfaf6
  present, fills consistent with round 4.
- **Reader-facing**: ABSTRACT.txt is a single Korean line, 241 B, no
  week number or language code; no internal labels in either PDF text
  layer (`2026-w51` / `ja-ko` / `W51` / `SOP` / `lint` all 0×);
  zero Simplified-Chinese residue in text.md (这/发/为/说/读 all 0×;
  the 22 国 hits are normal Japanese 全国/中国/国会); pairing badge
  visible on P1 footer; explanations fully in Korean.

## 8. Dedup eye check — MY OWN, p1 / p5 / p7 (required)

I rendered the fix scratch's `print-slim1.pdf` (pre-dedup) and
`print-slim2.pdf` (installed) at 200 dpi and viewed both versions of
pages 1, 5, and 7 myself, full page each:

- **p1**: identical — masthead, headline, body columns, Opéra photo,
  caption, quiz. No visible change.
- **p5**: identical — M-1 article, mic photo, side boxes, exercises
  Q65–Q82. Same JP glyphs (優勝賞金, 決勝, 記録づくめ, 前田真剣佑,
  興収), no missing/blank glyphs, no visible change.
- **p7**: identical — three language columns, まちがい診療所,
  今週のフレーム/フレーズ, 来週 box. No visible change.

Judgment: **no visible degradation on any of the three pages.**
I also re-ran the dedup render diff myself (100 dpi): p1 0.005030,
p2 0.005229, p3 0.004932, p4 0.005470, p5 0.004422, p6 0.004902,
p7 0.005741, p8 0.000903 — exactly the fix agent's numbers. The
magnitude is above the 0.0005 gate, but with (a) text extraction
identical (multiset + `pdftotext` byte-identical FAT vs slim2),
(b) no positional shift (the fix log's ±1px shift tests all score
worse), (c) total ink conserved, and (d) my own 200-dpi eye check
showing no visible difference on p1/p5/p7, I adjudicate it as
antialiasing-only from merged CFF hinting loss, as in ko-ja FIX2.
Not a visible defect; not an issue.

## 9. Issues found (0)

None. The font fix is verified on the rendered product (JP faces on
the core layer, KR faces retained for the reader layer, 0 SC/TC),
the census adjudication holds with zero Korean Hanja, every round-4
finding still holds on the new render, all gates pass on my
independent re-run, all 150 answers check out against the articles
and against external sources, and my own dedup eye check on p1/p5/p7
shows no visible degradation.

## 10. Non-blocking observations (not issues)

1. **TO-FILL ×5** (pre-existing dated pending items, same as core-ja
   r5 and round 4): p3 kanji result + Kōhaku song list, p4 ekiden
   winner, p5 M-1 winner (Dec 20), p6 BOJ decision (Dec 18). Part of
   the known 609-TO-FILL campaign; not a proofread issue.
2. **P8 keydiff [137, 138, 139, 140]** — expected E-translation
   stems (see §7).
3. **Print dedup render diff 0.0044–0.0057** on pp. 1–7 exceeds the
   0.0005 numeric gate; adjudicated antialiasing-only with the
   evidence in §8, including my own eye check. Recorded here so the
   coordinator sees the adjudication, not hidden as an observation.
4. The edition's `ja-core-checks.py` hard-codes a dump path into
   `scratch-fanout-ja-ko-dec07/ja-core-text.txt`, a scratch dir that
   no longer exists — running it as-is fails with FileNotFoundError
   after the checks themselves pass. Cosmetic staleness in a check
   script, not an edition defect; I ran an adapted copy with the dump
   redirected to my scratch. (Not counted as an issue; flagging so the
   coordinator can have the path updated.)

**Verdict: FINAL — 0 issues.**
