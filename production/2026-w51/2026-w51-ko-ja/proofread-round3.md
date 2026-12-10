# Proofread — Round 3 — 2026-w51-ko-ja (KO core, JA reader)

**Verdict: FINAL — 0 issues.**

- Round: 3 (fresh, full, independent). Date: 2026-12-10.
- Edition: `2026-w51-ko-ja` — KO core, JA reader; per-layer fonts (core KR, reader JP), Method A correction (~35 lines in `svglib.py`, Han→JP routing).
- Proofreader: independent round-3 agent. Scope: full `.text.md` read (1,448 lines), all 150 answers, all 8 print + 8 web cards viewed, facts verified externally, all gates re-run, fonts re-verified (pdffonts + glyph-level pixel check), dedup render diff eye-checked independently on p1/p5/p7.
- No edition file was edited. This report is the only file added.

## 1. SHA re-verification (post-fix, re-computed by this round)

| File | SHA-256 | Size |
|---|---|---|
| `2026-w51-ko-ja.text.md` | `7f2115482e9940ee804e1992182a92dfec9ccab24f9419105318aeae45e95033` | 53,073 B |
| Print `Lucerna-VOL8.pdf` | `c973dec77d98362df53784ad2621b8c838d7f3dff43d9970dcb1ce06748b2692` | 901,858 B |
| Web `Lucerna-VOL8-web.pdf` | `d17841a9684a7ddca2fe09e27aec99783d864e20be4467adef6edb7bfd7a3ed6` | 1,807,021 B |
| `ABSTRACT.txt` | `79694d28b8fb5f5ae981820f2960c6364414532cabce9ab9c24fa55a6113306a` | 397 B |

All four match the brief exactly.

## 2. Fonts — per-layer routing independently verified

### 2.1 `pdffonts` (both PDFs, 0 Simplified-Chinese faces)
- **Print:** JP 3 faces (`NotoSansCJKjp-Regular`, `NotoSansCJKjp-Bold`, `NotoSerifCJKjp-Regular`); KR 4 faces (`NotoSansCJKkr-Regular/Bold`, `NotoSerifCJKkr-Regular/Bold`); 0 non-JP/KR CJK faces. All embedded + subset.
- **Web:** JP 17 / KR 31 distinct face entries (`LucernaNotoSansCJKJP`, `LucernaNotoSerifCJKJP` + KR equivalents); 0 non-JP/KR CJK faces. All embedded + subset.
- No `NotoSerifCJKjp-Bold`: 0 bold serif Han glyphs exist in this edition — not a defect (same as the proof).
- Span-level check on P8 keys (PyMuPDF): Han renders in `NotoSerifCJKjp-Regular` (e.g. 攻撃, 確認, 冬至, 放送, 第, 話); Korean in KR face — per-layer routing working.

### 2.2 Glyph-level pixel check (proof's authoritative script, re-run by this round)
PUB = fix-scratch `published-print.pdf` (pre-fix), PROOF = edition `Lucerna-VOL8.pdf`. All 13 rows vote JP in the fixed print and KR in the published print; my numbers are identical to the proof's `METHOD.md` §7 table.

| Char / family | Fixed print | Published print |
|---|---|---|
| 翻 sans | JP 4/4 | KR (1/4) |
| 送 sans | JP 3/3 | KR (0/3) |
| 送 serif | JP 4/4 | KR (0/4) |
| 全 sans | JP 9/9 | KR (0/9) |
| 分 sans | JP 2/2 | KR (0/2) |
| 習 sansB | JP 6/6 | KR (0/6) |
| 冬 sans | JP 4/4 | KR (0/4) |
| 曜 serif | JP 8/8 | KR (1/8) |
| 欄 sans | JP 42/42 | KR (0/42) |
| 週 sans | JP 16/16 | KR (0/16) |
| 週 serif | JP 2/2 | KR (0/2) |
| 文 serif | JP 1/1 | KR (0/1) |
| 化 sansB | JP 1/1 | KR (0/1) |

**PROOF all JP: True | PUBLISHED all KR: True.** The correction is real at the glyph level: the same characters that rendered as Korean glyphs in the published file now render as Japanese glyphs.

## 3. Text and answers (all 150)

- Entire `.text.md` (1,448 lines) read. Numbering continuous 1–150, no gaps/duplicates.
- All 150 answers verified against the articles. Matching-section letters cross-checked against option order: P2 D → b/d/a/c; P3 D → b/d/c/a; P4 D → b/d/c/a; P8 F → b/d/a/c — all correct.
- Q137/138/139 are KO→JA translation keys (legitimate). Q140 JP→KO translation correct. Q130 option A `AAA를 봐요` is the deliberate distractor inherited from the FINAL core (AAA = Asia Artist Awards, W50 P5 topic). Q57–60 past tenses, Q79–82/Q133–136 word order, Q101–112 grammar (`-(으)면`, `-기 전에`/`-은 후에`, `-는 바람에`) all correct.
- Model text (P8 H): 151 chars whitespace-insensitive — independently counted (194 incl. spaces), matches the "151字" claim.
- P4 box carries the honest Korean placeholder `승강 플레이오프 결과는 인쇄 시점에 채워요` (relegation playoff Dec 9/Dec 12 not yet played at print time) — inherited from core, not a defect.
- No internal labels, no Simplified-Chinese residue in printed text (round 2's old-side sweep was 0; text.md unchanged since, same SHA).

## 4. Gates — all re-run independently in round-3 scratch

- `run.py`: rc=0, TOTAL **150** (A2 50 / B1 73 / B2 27; by page 10/18/18/18/18/18/12/38; 0 FLOW OVERFLOW, 0 HEAD TOO WIDE), model chars 151. Regenerated SVGs are **byte-identical** to the edition SVGs and to the proof build SVGs.
- `tools/freeze.py diff` (core-ko → my SVGs): added CJK **2,953**; unexpected Latin **15**, set identical to the proof's (`SBS`, `LG`, `FC`, `H`, `KSPO`, `=KIA`, `PBR0.8`, `74 b`, `8. B — 12`, `47. A — FC`, `49. A — FC`, `52. 74 — FC`, `53. 7 — FC`, `84. A — 12`, `123. A — FC` — single tokens + P8 key fragments, same adjudication as round 2/FIX-LOG). Per-page dicts equal to the proof's on all 8 pages.
- `tools/p8.py extract`: noted set **150/150**. `compare`: **CLEAN**, missing=[] extra_count=0, keydiff=[137, 138, 139] (legitimate translation keys).
- `tools/occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean controls silent); **0 flags** on my SVGs; core 0 flags; NEW vs core 0.
- `tools/boxtitle_check.py` on the edition dir (read-only): **131 titles, 1244 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal**. (Round 2 reported 101 titles/1,088 lines; the proof's build run also gave 131/1244 — count difference between runs only; defect count is 0 in all runs. See §9.)
- Three-way check: (a) registry vs core **146/150**, diff=[137, 138, 139, 150] (legitimate translation/open-question diffs); (b) registry vs printed keys **150/150**; Q150 printed as `✓` by design; (c) noted set **150/150** both.
- Text identity via PyMuPDF per-page non-whitespace character multisets: all 5 pairs identical on all 8 pages, 20,262 chars total, per-page [2054, 2145, 2189, 1848, 2291, 1988, 2087, 5660] — edition print vs edition web; edition print vs published print; edition web vs published web; edition print vs fix FAT print; edition web vs fix FAT web.
- `pdftotext` raw print==web byte-identical (54,684 B each); `-layout` print==web byte-identical (97,874 B each).
- P8 geometry (PyMuPDF, print PDF, page 1462.5×2025 pt): last answer-zone baseline **1887.4 pt**, footer hline at **1935.0 pt** (47.6 pt clear), footer text at 1968.0 pt; P8 min font **9.975 pt**.

## 5. Render diffs — recomputed by this round (100 dpi, fix-scratch PDFs)

| Step | p1 | p2 | p3 | p4 | p5 | p6 | p7 | p8 | Worst |
|---|---|---|---|---|---|---|---|---|---|
| Web slim (fat→slim) | 0.000275 | 0.000090 | 0.000067 | 0.000117 | 0.000000 | 0.000000 | 0.000328 | 0.000063 | **0.000328 ≤ 0.0005 PASS** |
| Print jpeg (fat→slim1) | 0.002154 | 0.000568 | 0.000396 | 0.000647 | 0.000000 | 0.000000 | 0.000241 | 0.000292 | 0.002154 |
| Print dedup (slim1→slim2) | 0.004867 | 0.004930 | 0.005833 | 0.004147 | 0.005255 | 0.005143 | 0.004930 | 0.000757 | 0.005833 |

All values identical to FIX2-LOG. Print jpeg p1 quadrant check: TL 0.000000, TR 0.000000, **BL 0.008615**, BR 0.000000 — the p1 jpeg diff is confined to the bottom-left quadrant, i.e. the lead battery photo (downscale), 0.0000 everywhere else.

## 6. Dedup eye check — the deciding item (independent, not taken on trust)

The fix agent adjudicated the print dedup diff (0.0041–0.0058 on p1–p7, above the 0.0005 gate) as antialiasing-only. I did **not** take that on trust. I rendered fresh 200-dpi comparisons of `print-slim1.pdf` vs `print-slim2.pdf` (fix scratch) and judged by eye.

**Pages checked:** p1, p5, p7 (the worst-diff pages: p7 0.005833, p5 0.005255, p1 0.004867).
**Material:** 9 side-by-side band crops (top/mid/bottom of each page, slim1 left / slim2 right) + 3 native 1:1 (200 dpi, no downscale) zoom crops of dense small text — p1 serif body + gloss 攻撃, p5 sans body + headline, p7 grammar gloss columns (条件, 予防, 順序, 空欄に入れる) + A2/B1 badges.
**Measured (200 dpi):** p1 mean|diff|/255 = 0.001200, frac>10 = 0.56%, frac>50 = 0.24%, max 155; p5 = 0.001145 / 0.55% / 0.23% / 155; p7 = 0.002472 / 1.13% / 0.50% / 156.

**Judgment: NO visible degradation.** In every crop, at both band scale and 1:1 native zoom, slim1 and slim2 are visually indistinguishable: identical glyph weight, no thinner or broken strokes, no missing strokes, no layout shift, no moved text, no changed photo content. The diff is confined to glyph-edge antialiasing pixels, exactly as the fix agent claimed — but this is my own eye judgment, not theirs. The dedup step is **accepted**.

## 7. Card viewing — all 8 print + 8 web pages viewed by eye

Print rendered at 150 dpi, web at 100 dpi, all 16 pages read.

- **P1:** masthead VOL.8, headline, lead, numbers box, calendar, contents, word of the week, battery photo + caption, quiz 7–10. Clean.
- **P2:** flu article, gloss boxes in JP forms, numbers, calendar, prevention box, flu virus photo, "알고 있나요" and "당신은?" boxes, 12월의 날짜 strip, exercises 11–28. Clean.
- **P3:** festival, Signal, films, Jeon Do-yeon, Dongji, Christmas-tree photo, calendar, "당신은?" box, exercises 29–46. Clean.
- **P4:** FC Seoul, standings boxes, fixtures diagram (12월 5일/6일/9일/12일), coronation, KBO, honest relegation-playoff placeholder, exercises 47–64. Clean.
- **P5:** Jungkook/Seventeen/Chuu, concerts, AI cheating, fortune box, numbers, calendar, "당신은?" box, next-week preview, exercises 65–82. Clean.
- **P6:** battery deep read, stock-price bill + 825조 budget, drone sentencing, table renders correctly, gloss reads "통과 通過 · 유예 猶予・延期 · 전년 동월 前年同月。" (the fixed gloss, no 猝期), numbers box, "사이버 뉴스 읽는 법", "이번 주의 날짜", exercises 83–100. Clean.
- **P7:** A2/B1/B2 grammar columns end at 1145 (clear above rink photo), Q106 C option "12월 11일에 가요" on one line, 8 quotes verbatim with page attributions, clinic, reader letter + disclosure, next-week preview. Clean.
- **P8:** A–H sections, 38 exercises, all 150 answer keys with Japanese notes (137/138/139 in Japanese, Q150 `✓ モデル文は本ページH区 (151字)`), model text, ski photo + caption; last key row clear of the footer (see §4 geometry). Clean.
- **Web p1–p8:** layout identical to print on every page; text multisets identical (§4). Clean.

## 8. Fact verification (externally, 2026-12-10)

- **Winter solstice:** Dec 21 20:50 UTC = **Dec 22 05:50 KST** — edition's "12월 22일 화요일 오전 5시 50분" exactly right.
- **LG Energy Solution cyberattack:** detected early Dec 6; all global plants preemptively shut; **7 of 15 facilities resumed by 3 p.m. Dec 7**; LG CNS cloud-PC intrusion confirmed. Edition matches exactly. (A later 10 p.m. Dec 7 update said 10/15 resumed; the edition pins its claim to "12월 7일 오후 기준", so it is consistent.)
- **KDCA flu week 48:** 48.2 per 1,000 outpatients, 6 consecutive weekly rises, epidemic baseline 12.9 (≈3.7×), 1,356 hospital admissions (5-week rise, ~2× prior-season peak 708), dominant strain A(H1N1)pdm09 — all match.
- **Seoul Winter Festival:** Dec 11 Fri–Jan 31 Sun, 52 days, theme "Fantasia Seoul", venues 광화문/청계천/서울광장/DDP/보신각/뚝섬한강공원, Seoul Light DDP main Dec 17–31, rink opens Dec 18 — all match official Seoul City releases.
- **`두번째 시그널` (Signal 2):** premiered Dec 7 Mon, Mon–Tue 10 p.m., 8 episodes, Kim Eun-hee, Kim Hye-soo/Lee Je-hoon return, Ahn Jae-hong joins, Jo Jin-woong AI replacement considered but not applied, eps 1–2 Dec 7, ep 3 Dec 8, eps 4–5 Dec 14–15 — all match.
- **Films:** Avengers: Doomsday and Dune: Part Three both open **Dec 16 Wed in Korea, world-first**; Dune Part 3 runtime 150 min, 12+ — all match.
- **FC Seoul:** 74 pts, 22-8-8, 7th title, first since 2016 (10 years), clinched Oct 24 vs Gangwon 1-1, coronation Nov 28 vs Daejeon 4-1, crowd 27,477, Kim Ki-dong manager of the year, Son Jung-beom Young Player, Lee Dong-gyeong MVP (13 goals, 13 assists), Yago top scorer (17), Daejeon 2nd on 59 pts — all match.
- **Jeon Do-yeon:** Blue Dragon Best Actress Nov 25 (47th ceremony, 3rd trophy), NYFCC Best Actress Dec 1 local time (first Asian actor), `가능한 사랑` Korea's 99th Academy international-feature submission — all match.
- **SBS Gayo Daejeon:** Dec 24 Thu + Dec 25 Fri, KINTEX, 30th anniversary, first-ever two-day, 44 teams — all match.
- **2027 budget:** 825조 passed Dec 2 plenary, +4.1조 vs government proposal; Nov exports $1,216억 (monthly record), CPI +2.7% YoY — all match.
- **Drone appeal:** Dec 4 Seoul High Court, Yoon Suk-yeol and Kim Yong-hyun each 23 years (1st instance 30), general-treason (일반이적) upheld, martial-law pretext — matches.
- **Code Kunst "Love Is Blind" feat. Jungkook:** Dec 3 18:00 KST, album Prankstar (6th), double title track — matches. Jeonghan & Yamada Ryosuke "Afterglow": Dec 14 — matches.
- **Dates/weekdays:** verified with `date -d` (TZ Asia/Seoul) — Dec 6 Sun, Dec 7 Mon, Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 22 Tue, Dec 24 Thu, Dec 25 Fri, Dec 11 Fri, Dec 3 Thu, Dec 2 Wed, Dec 4 Fri, Dec 9 Wed, Dec 12 Sat, Nov 28 Sat, Nov 29 Sun, Nov 25 Wed, Dec 1 Tue, Dec 8 Tue, Dec 31 Thu — all match the edition.
- Not individually re-verified externally (inherited from the FINAL core, internally consistent): flu age-band 110.4 (7–12세) / 65% 65세 이상; 김지웅 "NOISE IN BLUE"; 츄 "Christmas Tree" Dec 8; DAY6/자우림/웨이브투어스 concerts Dec 18–20; 한양대 AI-cheating case details; 주가누르기 방지법 PBR 0.8 specifics; 김태군/전상현 contracts.

## 9. Non-blocking observations (not issues)

1. **Flu week boundary:** edition gives week 48 as 11월 23~29일 (ISO week 48); some Korean sources give 11월 22~28일 (Sun–Sat KDCA week). Week-boundary definition ambiguity, not a content error.
2. **이동경 "3관왕":** edition says 3관왕 (MVP+도움상+베스트11, per Anewsa); one outlet counts 4관왕 including the 아디다스 포인트 대상 — a framing difference, not an error.
3. **Boxtitle counts:** this round's run gave 131 titles / 1,244 body lines vs round 2's 101 / 1,088; defect count is 0 in both runs (and in the proof's build run, also 131/1244). Count difference between runs only.
4. **FAT web 4-byte diff:** FAT web differs from proof web by 4 bytes inside one compressed font stream (content-identical, text multisets identical) — no action; byte-identity was not required.

## 10. FIX2-LOG open items — disposition

1. **Dedup render diff 0.0041–0.0058 (above 0.0005 gate):** CLOSED by §6 — my own eye check on p1/p5/p7 (9 band crops + 3 native 1:1 zooms) finds no visible degradation; antialiasing-only, accepted.
2. **FAT web 4-byte font-stream diff:** content-identical; no action (see §9.4).
3. **No `NotoSerifCJKjp-Bold`:** not a defect — 0 bold serif Han glyphs exist in this edition.
