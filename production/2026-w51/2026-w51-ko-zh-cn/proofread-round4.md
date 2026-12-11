# Proofread Round 4 — 2026-w51-ko-zh-cn (KO core, ZH-CN reader)

**Date:** 2026-12-10/11 (UTC) · **Proofreader:** independent round 4 (fresh, full re-proof)
**Scope:** the corrected edition after the Method A CJK font fix (Han→SC, TTC index 2).
Round 3 (`proofread-round3.md`, 2026-12-08) was FINAL — 0 issues on the pre-fix render;
this round verifies the fix introduced no regressions and that round-3 findings still hold.
No edition file was edited; no commit/push/staging/`insert.py`/`index.json`/`weekly-direct`
contact; no `append_answers.py`. All gates were re-run from my own scratch build.

**Verdict: NOT FINAL — 1 issue(s).**

## Issue 1 (factual) — P2 gives the wrong date range for KDCA surveillance week 48

- Location: `2026-w51-ko-zh-cn.text.md` line 181; `content12.py:172`; printed P2 article
  and P2 text layer (`pdftotext`: "23~29일) 독감 의사환자 분율은").
- Paper says: "질병관리청 표본감시 기준 48주(11월 23~29일)".
- Fact: KDCA surveillance week 48 of 2026 is **11월 22~28일** (Sunday–Saturday), not
  11월 23~29일. Confirmed by multiple independent sources:
  - Busan Metropolitan City Institute of Health & Environment:
    "2026년 48주차(2026.11.22. ~ 2026.11.28.)"
  - Osan city official notice: "2026년 48주차(26.11.22.~11.28.)"
  - kormedi: "11월 넷째 주(22~28일)"
  - adrything surveillance table: 48주차 11.22~11.28; 49주차 11.29~12.5
  - two tistory surveillance summaries and injoys ("2026-11-28 기준").
- The paper's Nov 23–29 is the ISO Mon–Sun week, not KDCA's Sun–Sat week.
- The wrong range appears exactly once in the edition; no exercise answer depends on it
  (Q11–Q28 ask for 48.2명 / 1,356명 / 110.4명 / dates, never the week range).
- Fix direction: change `48주(11월 23~29일)` → `48주(11월 22~28일)` in `content12.py`,
  re-render, re-proof. Per the standing rule (real errors in finalized/published editions
  get fixed via correction commits), this is a genuine issue, not an observation.

## SHAs re-verified (all four match the brief exactly)

| file | SHA-256 | size |
|---|---|---|
| `2026-w51-ko-zh-cn.text.md` | `3d65551010eeb50023a1b309199c05da96d749703f4d09d952503fdbb4239a73` | 39,859 B |
| `Lucerna-VOL8.pdf` (print) | `c034db6cda30dcac4be086f7974afa66e8284b0b8136699944c403d73aed6d77` | 843,322 B |
| `Lucerna-VOL8-web.pdf` (web) | `3d9fa616e1460f372b572b4ff68794c4caa610fac9f3ffe6a311da4b09990b25` | 1,713,524 B |
| `ABSTRACT.txt` | `79900d17efca58b0603d502de1957e49d00ff613cebda4b33a9233fb767e718c` | 422 B |

## Fonts — per-layer verification (independent, both locales)

- `pdffonts` on both installed PDFs: print SC 3 faces
  (`NotoSansCJKsc-Regular/Bold`, `NotoSerifCJKsc-Regular`), KR 4 faces; web SC 17, KR 31.
  0 JP / 0 TC CJK faces. (Two apparent JP/TC grep hits were false positives inside random
  subset prefixes, e.g. `DJPEIQ+`, `VFJPYA+`.) No `NotoSerifCJKsc-Bold` — 0 bold serif
  Han, as expected.
- Own span-font census on the installed print PDF (PyMuPDF, per-span font tags):
  **all 2,439 Han in SC spans, 0 in KR spans, 0 in other fonts** (per page SC:
  81/184/145/104/162/109/228/1426). Decisive chars all SC: 空 43/43, 版 35, 写 8,
  确 7, 与 7, 号 12, 翻 4, 述 2, 判 4, 冬 13.
- Own pixel word check (independent method): the word 「填空」 cut from the installed
  print PDF (exact span bbox, p2) vs PIL renders of the same word from the SC TTC
  (index 2) and KR TTC (index 1), ink-bbox normalised: **IoU vs SC 0.783, vs KR 0.537**
  (control SC-vs-KR reference IoU 0.619 — the test discriminates). The printed glyph
  is far closer to SC than to KR. Reader-layer Han renders in SC forms.
  (An earlier per-char IoU attempt was discarded as method noise: proportional span
  slicing mis-aligned the glyphs, IoU ~0.15 both sides; the word-level test with the
  exact span bbox is the reliable one.)
- Eye-visible SC forms in the 200-dpi crops: 「译注」 (SC 译, not TC 譯 / JP 訳),
  「如果 · 条件 · 预防」, 「因为……(出乎意料) · 原因 · 预计」, 「大战」.
- Hangul: no regression — Korean text identical to the pre-fix render (see line scan
  below; body text read cleanly on all 8 cards).

## Gates re-run (own scratch build, fresh rebuild)

- `run.py`: rc=0, **TOTAL 150** (A2 50 / B1 73 / B2 27; by page 10/18/18/18/18/18/12/38;
  types 单选 52 / 完成句子 48 / 词汇配对 16 / 完形单选 13 / 造句 8 / 句型转换 4 /
  判断 4 / 翻译 4 / 写作 1; model chars 151), 0 overflow. Fresh rebuild reproduces all
  8 edition SVGs byte-identically (SHA match 8/8).
- Freeze diff (core-ko → edition): TOTAL added CJK 1 = {延: 1} on P6 only — the deliberate
  round-3 divergence; all other pages added CJK 0, added Latin 0.
- P8: extract noted set 150/150; compare CLEAN, missing=[], extra_count=0, keydiff=[].
- Three-way check (own scripts, fresh registry dump): (a) registry vs core 150/150;
  (b) registry vs printed keys 150/150; (c) noted set 150/150; Q150 printed key `✓`.
  Registry byte-identical to the fix agent's dump.
- Occlusion audit: selftest OK (all 6 planted classes fired, clean controls silent); **0 flags**.
- Boxtitle: 111 titles, 1181 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal.
- `check_core.py`: rc=0, gloss fails 0, P7 phrases 8/8 verbatim, orphan issues 0, dates verified.
- `check_gloss.py`: 16 misses — same 16 as round 3, each re-adjudicated as a false positive
  (8 exercise-instruction lines, 1 dictionary-form `배출하다` vs prose `배출했어요`,
  7 wrap-split terms each verified present as contiguous strings in the page SVGs).
- Key grounding (own script): 84 non-letter keys checked against the text.md corpus
  (before the P8 answer header); 13 "missing" are all legitimate constructed answers
  verified manually (past-tense transforms Q57/59/60, word-order sentences
  Q79/81/82/133–136, translations Q137/138/140). All 65 letter keys (A/B/C) note-verified
  by reading `all-150-keys.txt` against the articles — **all 150 answers verified**.
- Dates/weekdays re-verified with `date -d` (Asia/Seoul): Dec 14 Mon, 15 Tue, 16 Wed,
  17 Thu, 18 Fri, 19 Sat, 20 Sun, 22 Tue, Dec 6 Sun, Dec 7 Mon, Dec 2 Wed, Dec 4 Fri,
  Dec 9 Wed, Dec 12 Sat, Nov 28 Sat, Dec 3 Thu, Nov 29 Sun, Nov 22 Sun, Dec 8 Tue,
  Dec 11 Fri, Jan 31 2027 Sun, Dec 24 Thu, Dec 25 Fri, Dec 31 Thu — all match the paper.
  Arithmetic re-checked: 22승 8무 8패 = 74 pts; 48.2/12.9 ≈ 3.7×; 1,356 vs 708 ≈ 1.9×
  ("2배에 가까워요"); 15 = 7+8; Dec 11–Jan 31 = 52 days inclusive.
- Text.md full read (1,129 lines): no `TO-FILL`/`TODO`/`FIXME`/`VOL.7`/`2026-w50` hits;
  no `猝期` anywhere (round-2 fix intact); `延期` present once at line 737 (P6 gloss).

## Slim render diffs (own measurements, pdftoppm 100 dpi, mean |diff|/255)

- Web FAT → slimmed web: pg-1 0.000275, pg-2 0.000090, pg-3 0.000067, pg-4 0.000117,
  pg-5 0.000000, pg-6 0.000000, pg-7 0.000328, pg-8 0.000063 — **worst 0.000328 ≤ 0.0005** ✓.
- Print FAT → slim1 (JPEG step): pg-1 0.002154, pg-2 0.000568, pg-3 0.000396,
  pg-4 0.000647, pg-5/6 0.000000, pg-7 0.000241, pg-8 0.000292. Pg-1 quadrant
  breakdown: bottom-left 0.008615, all other quadrants 0.000000 — the diff is entirely
  in the lead-photo quadrant, as prescribed (A4×150 PPI downscale 1280×960 → 554×416) ✓.
- Print slim1 → slim2 (dedup step, FLAGGED): pg-1 0.004918, pg-2 0.004848,
  pg-3 0.005782, pg-4 0.004089, pg-5 0.005145, pg-6 0.005085, pg-7 0.004585,
  pg-8 0.000737 — **reproduced exactly** (above the 0.0005 gate, as flagged).
  Ink conserved: mean-gray deltas 0.0000–0.0037; 2.1–2.5% pixels differ >10; max 155.

## Dedup eye check (CRITICAL — independent, not taken on trust)

Rendered `print-slim1.pdf` vs `print-slim2.pdf` at 200 dpi for **p1, p5, p7** (the
worst-diff pages), built side-by-side comparisons, and viewed them myself — six 1:1
crops of dense text (p1 body-top, p1 mid-cols, p5 article, p5 exercises, p7 A2 column,
p7 B2 column) plus full-page views of p1, p5, p7.

**Judgment: no visible degradation.** Left (slim1) and right (slim2) are identical to
the eye in every crop and at page scale: same glyphs, same weight, same positions, no
thinner or broken glyphs, no missing strokes, no layout shift, no changed weight.
The fix agent's antialiasing-only adjudication is **confirmed by my own eye check**:
the 0.0041–0.0058 diff is sub-pixel antialiasing redistribution (ink conserved,
~2–3% of pixels differ, max single-pixel delta 155 on isolated edge pixels), with no
visible effect at 200 dpi. The dedup step is NOT a defect and does not change the verdict.

## Print vs web text identity / line breaks / P8

- Print vs web text layer: per-page non-whitespace char multisets **identical on all
  8 pages**, per-page counts [2030, 2032, 2105, 1785, 2194, 1935, 1911, 5048] — exactly
  the published baseline.
- Line-break scan (edition SVGs vs published SVGs): **1,202 lines both sides,
  0 text diffs, 0 y diffs, 0 x diffs** — the fix changed no line break, no position.
- P8: last body span origin y 1886.19 pt, **48.81 pt clear** of the footer hline at
  1935 pt; min answer font 9.975 pt (floor 9.75 pt). Q150 model text (151 chars,
  verbatim from `content8.py` MODELO) present verbatim in both print and web P8 text
  layers (whitespace/quote-normalised match).
- P6 gloss box reads 「유예 延期、暂缓」 in the render ✓.

## All 8 cards viewed (installed print PDF renders)

- P1: clean. P2: clean layout; shows Issue 1 in the article text.
  P3: clean (mid-page whitespace is a round-3 observation, not a defect).
  P4: clean. P5: clean. P6: clean, table reads correctly.
  P7: clean. P8: clean — answers section complete, Q150 `✓`, model text present,
  ski photo + caption, footer clear. No occlusion, no overlap, no clipped text on any page.

## External fact verification (browser.search + KDCA/OSAN/Busan pages, 2026-12-10/11)

All other checked facts verified (see summary): LG cyberattack (Dec 6 early morning,
all 15 plants halted, 7 resumed by Dec 7 3pm, LG CNS cloud-intrusion suspicion);
flu 48.2/12.9/1,356/708/6-week/5-week/110.4 (7–12세)/65.4% 65+ (paper: "65% 이상")/75%
vaccination/A(H1N1)pdm09/free vaccination to 2027-04-30; Dongji Dec 22 Tue 05:50 KST,
lunar 11/14, 중동지 (KASI); FC Seoul 74 pts 22-8-8, Daejeon 59, Kim Ki-dong manager
award, Lee Dong-gyeong MVP 13 goals/13 assists, Son Jung-beom Young Player, Best 11 ×7,
Nov 28 4–1 Daejeon, crowd 27,477, Yago 17 goals, playoff 1st leg Dec 9 Seoul E-Land–
Gwangju 1–1, 2nd leg Dec 12 Gwangju, Seoul E-Land lost 0–2 to Daegu Dec 5; Second
Signal (tvN Dec 7 Mon 10pm, 8 eps, Kim Eun-hee, Kim Hye-soo/Lee Je-hoon return,
Ahn Jae-hong joins, eps 4/5 Dec 14/15); films both Dec 16 (Dune 150 min, 12세;
Avengers ~150 min, 12세; Endgame 2019 → 7 years); Jeon Do-yeon (Blue Dragon Nov 25,
NYFCC Dec 1 first Asian actor, 99th Academy Korean entry, shortlist 15 on Dec 15);
Yoon/Kim Yong-hyun drone appeal Dec 4, 23 years each, 1st instance 30 years, 일반이적
upheld; 2027 budget 825조원 passed Dec 2 night, +4.1조원; 주가누르기 방지법 (Dec 2,
PBR 0.8배 미만, 2028-01-01 이후 적용); Nov exports $121.6B monthly record; 2026 CPI
2.7%; Seoul Winter Festival Dec 11–Jan 31, 52 days, 판타지아 서울, rink Dec 18,
1,000원, DDP main Dec 17–31; Jungkook "Love Is Blind" Dec 3 6pm, Code Kunst Prankstar,
~6 hrs standing recording; Hanyang cheating Nov 29, warrant Dec 2, SKKU Nov 22,
Gachon Nov 29; tax preview Oct 28–Dec 18 Hometax; SBS Gayo Dec 24–25, 30th, 44 teams
(SBS count), 방청 ended Dec 2; KIA Kim Tae-gun 37, 3 yrs 25억원 Dec 7, Jeon Sang-hyeon
4 yrs 56억원, quote verified verbatim (MK Sports / KIA official).

## Observations (not issues, carried from round 3)

- **이동경 3관왕 vs 4관왕 (P4): NOT an issue.** Both counts circulate in contemporaneous
  Dec 7 reporting. OSEN (16:41 Dec 7), FourFourTwo, Xportsnews, MK Sports, 이슈데이 say
  3관왕 (MVP + 최다도움상 + 베스트11); Yonhap-based/MT/Scoreman/JKN say 4관왕, additionally
  counting the 아디다스 포인트 대상. The paper follows the 3관왕 sources — a defensible
  editorial choice.
- Q22 key note renders 지난 절기 as 「季度」 (loose wording, number/referent correct).
- P8 F 「컴백」 gloss "새 노래가 나오는 일" is approximate (word occurs only in the P8
  exercise itself).
- P6 table 「국내외」 under 상태 is odd wording, factually harmless.
- P4 「승강 플레이오프 결과는 인쇄 시점에 채워요」 is the sanctioned TO-FILL line.
- P8 C passage has 하은 watching 「두번째 시그널」 on Sunday — fictional reading text,
  not a factual claim.
- P3 layout whitespace mid-page (not a defect).

## Fix-3 open item — closed

The FIX3-LOG open item (dedup render diff above gate) is adjudicated by this round:
numbers reproduced exactly, and my own 200-dpi eye check on p1/p5/p7 (6 crops + 3 full
pages) finds no visible degradation. Adjudication: antialiasing-only, no action needed.

## Scratch (this round)

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ko-zh-cn-r4-dec10/`
— `build-r4/`, `run-r4.log`, `freeze-diff-r4.json/.log`, `p8-extract-r4.json/.log`,
`p8-compare-r4.json/.log`, `occlusion-r4.log`, `boxtitle-r4.log`, `check_core-r4.log`,
`check_gloss-r4.log`, `registry-r4.json`, `three_way_r4.py`, `three-way-r4.log`,
`key_grounding_r4.py`, `all-150-keys.txt`, `multiset_span_r4.py`, `span-census-r4.json`,
`render_diff_r4.py`, `rd/`, `eye/` (200-dpi slim1-vs-slim2 comparisons),
`eye_build_r4.py`, `line-scan-r4.log`, `p8_glyph_r4.py`, `word_glyph_r4.py`,
`cards/` (installed print renders p2/p3/p4/p6/p8).

## Note

The edition's `WEEKLY-KIT.md` still lists pre-fix PDF/text.md sizes + SHAs (known stale
measurement per round 3, not a defect). The core (`core-ko/`) still carries the original
「猝期」 typo — correctly untouched.
