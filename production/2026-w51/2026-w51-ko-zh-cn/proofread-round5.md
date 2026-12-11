**Verdict: FINAL — 0 issues.**

# Proofread Round 5 — 2026-w51-ko-zh-cn (KO core, ZH-CN reader)

**Date:** 2026-12-11 (UTC) · **Proofreader:** independent round 5 (fresh, full re-proof)
**Scope:** the corrected edition after the Method A CJK font fix (FIX3) and the
KDCA week-48 date fix (FIX4). Round 4 (`proofread-round4.md`) was NOT FINAL — 1
issue (the KDCA date error); this round verifies that issue is fixed and that
all round-4 findings still hold on the new render. No edition file was edited;
no commit/push/staging/`insert.py`/`index.json`/`weekly-direct` contact; no
`append_answers.py`. All gates were re-run from my own scratch build.

## Round-4 issue — FIXED (verified independently, not taken on trust)

- P2 now reads `48주(11월 22~28일)` in text.md:181, `content12.py:172`, the P2
  SVG text node, and both PDF text layers. The old string `11월 23~29일` occurs
  **0 times** in build sources, text.md, SVGs, and both PDF text layers; the new
  string occurs exactly once in each.
- `diff` installed text.md vs FIX4 pre-fix copy: **exactly one line changed,
  line 181** (`23~29일` → `22~28일`); 39,859 B both sides.
- KDCA week 48 2026 = Nov 22–28 (Sun–Sat), verified myself:
  - `date -d` (Asia/Seoul): 2026-11-22 Sunday, 2026-11-28 Saturday;
    2026-11-23 Monday, 2026-11-29 Sunday.
  - External: adrything surveillance table "48주차 11.22 ~ 11.28; 49주차
    11.29 ~ 12.5"; lifeedit/clridejean84/injoys, all citing the KDCA week-48
    newsletter (2026-12-03): "48주차(11월 22~28일)".
- Flu numbers unchanged and re-verified against the same KDCA newsletter via
  independent sources: 48.2 per 1,000 (6-week rise), threshold 12.9, 3.7×,
  admissions 1,356, prior-season peak 708, 7–12세 110.4.
- Installed P2 flu paragraph eye-checked at 200 dpi (installed print):
  reads "질병관리청 표본감시 기준 48주(11월 22~28일) 독감 의사환자 분율은
  외래환자 1,000명당 48.2명이에요." — clean, no overflow, no reflow.

## text.md — no Answers appendix (confirmed)

Installed `2026-w51-ko-zh-cn.text.md`: 39,859 B, 1,129 lines, **0 "Answers"
lines**, ends with the 「每题附一句中文简析 带 ✓ 的为范文题」 line. It matches
the published structure; the discarded appendix-bearing export was never
installed. No `TO-FILL`/`TODO`/`FIXME`/`VOL.7`/`2026-w50` hits; no `猝期`
anywhere; `延期` present once at line 737 (P6 gloss, the deliberate divergence).

## SHAs re-verified (all four match the brief exactly)

| file | SHA-256 | size |
|---|---|---|
| `2026-w51-ko-zh-cn.text.md` | `da1124ea51d8a50765cde264875e9ba8a3e4a9b59e37a871e11239667d4c3e9e` | 39,859 B |
| `Lucerna-VOL8.pdf` (print) | `920e2e7da66dfcd529079474b4fb3388127fb3872e04667b4c9c9733006d10e8` | 843,319 B |
| `Lucerna-VOL8-web.pdf` (web) | `564f3ae90339b155fc08469751c9f91acb5d120ffdbf7e916c6ee295ec5fb2d9` | 1,713,525 B |
| `ABSTRACT.txt` | `79900d17efca58b0603d502de1957e49d00ff613cebda4b33a9233fb767e718c` | 422 B |

## Fonts — per-layer verification (independent, both locales)

- `pdffonts` on both installed PDFs: print SC 3 faces
  (`NotoSansCJKsc-Regular/Bold`, `NotoSerifCJKsc-Regular`), KR 4 faces; web SC
  17, KR 31. 0 JP / 0 TC CJK faces on either. (Two apparent JP hits are false
  positives inside random subset prefixes on Newsreader, e.g. `DJPEIQ+`,
  `VGRMJP+`.) No `NotoSerifCJKsc-Bold` — 0 bold serif Han, as expected.
- Own span-font census on the installed print PDF (PyMuPDF, per-span font tags):
  **all 2,439 Han in SC spans, 0 in KR spans, 0 in other fonts** (per page SC:
  81/184/145/104/162/109/228/1426). Decisive chars all SC: 空 43/43, 版 35, 写 8,
  确 7, 与 7, 号 12, 翻 4, 述 2, 判 4, 冬 13.
- Own pixel word check (same method as round 4): the word 「填空」 cut from the
  installed print PDF (exact span bbox, p2) vs PIL renders from the SC TTC
  (index 2) and KR TTC (index 1), ink-bbox normalised: **IoU vs SC 0.783, vs KR
  0.537** (control SC-vs-KR reference IoU 0.619). Reproduces round 4 exactly.
  Reader-layer Han renders in SC forms.
- Eye-visible SC forms in the 200-dpi crops: 「译注」 (SC 译), 「如果 · 条件 ·
  预防」, 「因为……(出乎意料) · 原因 · 预计」, 「大战」, 「开张 开始营业」.
- Hangul: no regression — Korean text identical to the pre-fix render (line scan
  below; body text read cleanly on all 8 cards).

## Gates re-run (own scratch build, fresh rebuild)

- `run.py`: rc=0, **TOTAL 150** (A2 50 / B1 73 / B2 27; by page 10/18/18/18/18/
  18/12/38; model chars 151), 0 overflow. Fresh rebuild reproduces all 8 edition
  SVGs byte-identically (SHA match 8/8). My FAT print PDF is byte-identical to
  the fix agent's (`04a55b6f…`, 55,126,243 B).
- Freeze diff (core-ko → edition): TOTAL added CJK 1 = {延: 1} on P6 only — the
  deliberate round-3 divergence; all other pages added CJK 0, added Latin 0.
- P8: extract noted set 150/150; compare CLEAN, missing=[], extra_count=0,
  keydiff=[].
- Three-way check (own scripts, fresh registry dump): (a) registry vs core
  150/150; (b) registry vs printed keys 150/150; (c) noted set edition 150/150,
  core 150/150. Q150 printed key `✓`.
- Occlusion audit: **real audit run (not `--selftest` alone — that flag runs
  only the synthetic selftest and audits nothing)**; selftest OK (all 6 planted
  classes fired, clean controls silent); **0 flags**.
- Boxtitle: 111 titles, 1181 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal.
- `check_core.py`: rc=0, gloss fails 0, P7 phrases 8/8 verbatim, orphan issues 0,
  dates verified.
- `check_gloss.py`: 16 misses — same 16 as rounds 3/4, list byte-identical to
  round 4, each already adjudicated a false positive.
- Key grounding (own script): 84 non-letter keys checked against the text.md
  corpus; 13 "missing" are the same 13 as round 4, all legitimate constructed
  answers verified manually (past-tense transforms Q57/59/60, word-order
  sentences Q79/81/82/133–136, translations Q137/138/140). All 65 letter keys
  (A/B/C) note-verified by reading `all-150-keys-r5.txt` against the articles —
  **all 150 answers verified**.
- Dates/weekdays re-verified with `date -d` (Asia/Seoul): Dec 14 Mon, 15 Tue,
  16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 22 Tue, Dec 6 Sun, Dec 7 Mon, Dec 2
  Wed, Dec 4 Fri, Dec 9 Wed, Dec 12 Sat, Nov 28 Sat, Dec 3 Thu, Nov 29 Sun,
  Nov 22 Sun, Dec 8 Tue, Dec 11 Fri, Jan 31 2027 Sun, Dec 24 Thu, Dec 25 Fri,
  Dec 31 Thu — all match the paper. Arithmetic re-checked: 22승 8무 8패 = 74 pts;
  48.2/12.9 ≈ 3.7×; 1,356 vs 708 ≈ 1.9× ("2배에 가까워요"); 15 = 7+8;
  Dec 11–Jan 31 = 52 days inclusive.
- Text.md full read (1,129 lines): covered above.

## Slim render diffs (own measurements, pdftoppm 100 dpi, mean |diff|/255)

- Web FAT → slimmed web: pg-1 0.000275, pg-2 0.000090, pg-3 0.000067, pg-4
  0.000117, pg-5 0.000000, pg-6 0.000000, pg-7 0.000328, pg-8 0.000063 —
  **worst 0.000328 ≤ 0.0005** ✓ (reproduces FIX3/R4 exactly).
- Print FAT → slim1 (JPEG step): pg-1 0.002154, pg-2 0.000568, pg-3 0.000396,
  pg-4 0.000647, pg-5/6 0.000000, pg-7 0.000241, pg-8 0.000292. Pg-1 is the
  prescribed A4 × 150 PPI downscale of the lead photo ✓.
- Print slim1 → slim2 (dedup step, FLAGGED): pg-1 0.004918, pg-2 0.004848,
  pg-3 0.005782, pg-4 0.004089, pg-5 0.005145, pg-6 0.005085, pg-7 0.004585,
  pg-8 0.000737 — **reproduced exactly to 6 decimals** (above the 0.0005 gate,
  as flagged). Ink conserved: mean-gray deltas 0.0000–0.0037; 1.8–2.5% pixels
  differ >10; max 155.

## Dedup eye check (CRITICAL — independent, not taken on trust)

Rendered `print-slim1.pdf` vs the installed slimmed print at 200 dpi for **p2
(dense text, the fixed page) and p3 (worst-diff page)**, built side-by-side
comparisons, and viewed them myself — two 1:1 dense-text crops plus full-page
views of p2 and p3.

**Judgment: no visible degradation.** Left (slim1) and right (slim2) are identical
to the eye in every crop and at page scale: same glyphs, same weight, same
positions, no thinner or broken glyphs, no missing strokes, no layout shift, no
changed weight. The antialiasing-only adjudication is **confirmed by my own eye
check**: the 0.0041–0.0058 diff is sub-pixel antialiasing redistribution (ink
conserved, ~2% of pixels differ, max single-pixel delta 155 on isolated edge
pixels), with no visible effect at 200 dpi. The dedup step is NOT a defect and
does not change the verdict. This closes the FIX3/FIX4 open item.

## Print vs web text identity / line breaks / P8

- Print vs web text layer: per-page non-whitespace char multisets **identical on
  all 8 pages**, per-page counts [2030, 2032, 2105, 1785, 2194, 1935, 1911, 5048]
  — exactly the published baseline.
- Line-break scan (FIX4's own script, my rebuilt SVGs vs pre-fix SVGs):
  **1,202 lines both sides, 1 text diff (the date string at p2 y=537), 0 y diffs,
  0 x diffs** — the fix changed no line break, no position. (My own grouping
  script gives 1,176 lines both sides with the same 1/0/0 diffs; the line count
  differs only by grouping method.)
- P8: last body span origin y 1886.19 pt, **48.81 pt clear** of the footer hline
  at 1935 pt; min answer font 9.975 pt (floor 9.75 pt). Q150 model text (151
  chars, verbatim from `content8.py` MODELO) present verbatim in both print and
  web P8 text layers (whitespace-normalised match).
- P6 gloss box reads 「유예 延期、暂缓」 in the render ✓.

## All 8 cards viewed (installed print PDF renders, 150 dpi; web P2 at 150 dpi)

- P1: clean (the giant "1" is the drop cap of "12월 6일"). P2: clean; flu
  paragraph reads `48주(11월 22~28일)`, SC 译注 boxes visible. P3: clean
  (mid-page whitespace is a round-3 observation, not a defect). P4: clean.
  P5: clean. P6: clean, table reads correctly. P7: clean. P8: clean — answers
  section complete, Q150 `✓`, model text present, ski photo + caption, footer
  clear. No occlusion, no overlap, no clipped text on any page.
- Web P2: clean, same fix visible, no reflow. Web text layer identical to print
  on all 8 pages (multiset check above).

## External fact verification (fresh searches this round + unchanged content)

Content other than the one date line is byte-identical to the round-4 render,
whose facts were verified externally on 2026-12-10/11. Fresh checks this round:
- KDCA week 48 = Nov 22–28 (adrything table; KDCA newsletter 2026-12-03 via
  lifeedit/clridejean84/injoys) — the fix is correct.
- Flu 48.2 / 12.9 / 3.7× / 1,356 / 708 / 110.4 — confirmed against the KDCA
  week-48 newsletter via multiple independent sources.
- LG cyberattack: detected early Dec 6, all 15 plants halted, 7 resumed 3 p.m.
  Dec 7 (Korea JoongAng Daily, MoneyToday, Seoul Economic Daily) — matches the
  paper's Dec-7-afternoon snapshot exactly. (Later reporting has all 15 back by
  Dec 9; the paper states its Dec 7 basis explicitly.)
- Dates/weekdays and arithmetic re-verified with `date -d` (see above).

## Observations (not issues, carried from rounds 3/4)

- **이동경 3관왕 vs 4관왕 (P4): NOT an issue.** Both counts circulate in
  contemporaneous Dec 7 reporting. The paper follows the 3관왕 sources — a
  defensible editorial choice.
- Q22 key note renders 지난 절기 as 「季度」 (loose wording, number/referent
  correct).
- P8 F 「컴백」 gloss "새 노래가 나오는 일" is approximate (word occurs only in
  the P8 exercise itself).
- P6 table 「국내외」 under 상태 is odd wording, factually harmless.
- P4 「승강 플레이오프 결과는 인쇄 시점에 채워요」 is the sanctioned TO-FILL line.
- P8 C passage has 하은 watching 「두번째 시그널」 on Sunday — fictional reading
  text, not a factual claim.
- P3 layout whitespace mid-page (not a defect).
- The edition's `WEEKLY-KIT.md` still lists pre-fix PDF/text.md sizes + SHAs
  (known stale measurement per rounds 3/4, not a defect).
- Web FAT rebuild note: my fresh `webpdf.py` rebuild differs from the fix
  agent's FAT web in 17 embedded font-stream objects (byte-level only), but the
  text layers are byte-identical, per-page char multisets are identical, and the
  two FAT webs render **pixel-identically (0.000000 on all 8 pages)** — font
  subset nondeterminism, zero rendering effect. The installed slimmed web PDF
  (whose SHA matches the brief) is unaffected. Not a defect.
- The per-char IoU spot check in `p8_glyph_r5.py` (2 of 4 near-ties) is the
  method round 4 already discarded as noise; the decisive evidence (span font
  tags, 2,439/0 census, word-level IoU 0.783 vs 0.537) all say SC.

## Scratch (this round)

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ko-zh-cn-r5-dec10/`
— `build-r5/`, `run-r5.log`, `render-r5.log`, `webpdf-r5.log`, `web-fat.pdf`,
`freeze-diff-r5.json/.log`, `p8-extract-r5.json/.log`, `p8-compare-r5.json/.log`,
`occlusion-r5.json/.log`, `boxtitle-r5.log`, `check_core-r5.log`,
`check_gloss-r5.log`, `registry-r5.json`, `three_way_r5.py`, `three-way-r5.log`,
`key_grounding_r5.py`, `key-grounding-r5.log`, `all-150-keys-r5.txt`,
`multiset_span_r5.py`, `multiset-span-r5.log`, `span-census-r5.json`,
`line_scan_r5.py`, `line-scan-r5.log`, `line_scan_r5b.py`, `line-scan-r5b.log`,
`word_glyph_r5.py`, `word-glyph-r5.log`, `p8_glyph_r5.py`, `p8-glyph-r5.log`,
`dump_reg_r5.py`, `rd-web/`, `rd-jpeg/`, `rd-dedup/`, `rd-webfat/`,
`eye/` (200-dpi slim1-vs-slim2 comparisons, installed print/web cards).
