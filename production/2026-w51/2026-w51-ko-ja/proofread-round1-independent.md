# Proofread — Round 1 (independent, this fix) — 2026-w51-ko-ja (KO core, JA reader)

**Verdict: FINAL — 0 issues.**

- Round: 1 for the KDCA flu-date fix (FIX3). Date: 2026-12-11.
- Edition: `2026-w51-ko-ja` — KO core, JA reader; Method A font correction (commit 5ac11faa) already installed; this fix is a separate one-string correction.
- Proofreader: independent round-1 agent for this fix. All gates re-run from scratch by this round; FIX3-LOG.md read LAST, after all findings were formed. No edition file was edited. This report is the only file added. Scratch (logs, FAT PDFs, renders): `hidden_files/w51/proof-scratch-ko-ja-r1/`.
- Remote HEAD cited by the brief: `cb56bc2230107cbec2fc6a6c7978835412b109a0` (found on local branch `w50-direct`; published text/PDF extracted from that commit with `git show`).

## 1. SHA re-verification (re-computed by this round)

| File | SHA-256 | Size |
|---|---|---|
| `2026-w51-ko-ja.text.md` | `5f2a85fb3100e3843932e9eb546d11aec3a846624272da27b605e76a1718db43` | 53,073 B |
| Print `Lucerna-VOL8.pdf` (slimmed) | `08c36e708aa9275b9f8df4f2480c4067f515f043f501983ec460acbe8e4460d4` | 901,857 B (< 1,000,000 B soft target) |
| Web `Lucerna-VOL8-web.pdf` (slimmed) | `63047d698e792bab85362ec5f06fa7891cd6c4ba8190fc85c2884a50e170be8b` | 1,807,024 B |
| `ABSTRACT.txt` | `79694d28b8fb5f5ae981820f2960c6364414532cabce9ab9c24fa55a6113306a` | 397 B (unchanged) |

All four match the brief exactly.

## 2. The date correction — independently verified against fresh external sources

- `date -d` (TZ Asia/Seoul), run by this round: 2026-11-22 Sunday, 2026-11-28 Saturday, 2026-11-15 Sunday, 2026-11-21 Saturday; old dates 2026-11-23 Monday, 2026-11-29 Sunday. Week 47 = Nov 15–21, week 48 = Nov 22–28, week 49 starts Nov 29 (Sunday). KDCA weeks run Sunday–Saturday, so the shipped `11월 23~29일` was the ISO Mon–Sun week and was wrong.
- Fresh external confirmation: KDCA official release (kdca.go.kr) — 49주(11.29.~12.5.), 48주 48.2명, 47주 41.1명; independent Korean coverage of the KDCA week-48 bulletin (Dec 3): "48주차(11월 22~28일) 표본감시", 48.2명, 6주 연속 증가, 유행 기준 12.9명의 3.7배, 입원 1,356명, 7~12세 110.4명, A(H1N1)pdm09. The corrected string `48주(11월 22~28일)` is right; every flu number in the sentence is corroborated.
- Old string `11월 23~29일`: 0 occurrences in the installed edition (text.md, content12.py, all edition .py/.md). New string `11월 22~28일`: exactly 1 occurrence, text.md:181 and content12.py:172 (the same sentence). Core-ko still carries the old string at `core-ko/content12.py:172` — untouched, as instructed (fixed last, separately).

## 3. Text diff vs published — exactly one line

`diff` of installed text.md against the published text.md (from commit cb56bc22): exactly **one line changed, line 181** — `48주(11월 23~29일)` → `48주(11월 22~28일)`. 53,073 B both sides. No other difference.
Answers appendix preserved byte-for-byte: SHA-256 of the region from the `## Answers` heading to EOF is identical pre/post fix (`f657c32e722b52ce558d9c1c3878c555f23d01219da2dfc900f3723ddd54841d` both sides). 150 items, numbering continuous 1–150. `append_answers.py` was not run by this round.

## 4. Fonts — Method A JP+KR layering intact on both PDFs

- `pdffonts` installed print: JP faces `NotoSansCJKjp-Regular/Bold`, `NotoSerifCJKjp-Regular`; KR faces `NotoSansCJKkr-Regular/Bold`, `NotoSerifCJKkr-Regular/Bold`; + Newsreader + UnifrakturMaguntia. All embedded + subset. No `NotoSerifCJKjp-Bold` (0 bold serif Han glyphs in this edition, same as the FIX2 proof).
- `pdffonts` installed web: `LucernaNotoSansCJKJP` / `LucernaNotoSansCJKKR` (Regular/Bold) + `LucernaNotoSerifCJKJP` / `LucernaNotoSerifCJKKR` + LucernaNewsreader + LucernaUnifrakturMaguntia. No non-JP/KR CJK face on either PDF.
- Span-level (PyMuPDF, P2): kanji glosses render in JP face (`生活` → NotoSansCJKjp-Bold, `年末調整`/`予防` → JP-Regular); Korean in KR face. Kana-only strings ride in KR-face runs (`インフルエンザと`, `がる`) — kana has no KR/JP variant forms in Noto CJK, so no visible difference. P2 JP-face spans 77, KR-face spans 306, identical on print and web.
- CJK totals identical installed vs published: 13,261 chars each (Hangul 9,669 / Kanji 1,784 / Kana 1,808), multisets identical — the fix changed digits only.

## 5. Gates — all re-run independently in this round's scratch

- `run.py` (tools venv): rc=0, TOTAL **150** (A2 50 / B1 73 / B2 27; by page 10/18/18/18/18/18/12/38; model chars 151), 0 FLOW OVERFLOW, 0 HEAD TOO WIDE. All 8 regenerated SVGs **byte-identical** to the installed SVGs (sha256sum -c, 8/8 OK). Log: `run.log`.
- `tools/freeze.py baseline` (core-ko re-render): rc=0, **8/8 SVGs byte-identical**; shipped core SVGs unchanged (8 files re-hashed). Log: `freeze-baseline.log`.
- `tools/freeze.py diff` (core-ko → edition SVGs): added CJK **2,953**; unexpected Latin **15**, set exactly the adjudicated one (`SBS`, `LG`, `FC`, `H`, `KSPO`, `=KIA`, `PBR0.8`, `74 b`, `8. B — 12`, `47. A — FC`, `49. A — FC`, `52. 74 — FC`, `53. 7 — FC`, `84. A — 12`, `123. A — FC` — single tokens + P8 key fragments). Per-page added CJK [103, 241, 188, 144, 219, 131, 361, 1566]. Log: `freeze-diff.json` / `freeze-diff.log`.
- `tools/p8.py extract`: noted set **150/150**. `compare` (core vs edition P8): **CLEAN**, missing=[] extra_count=0, keydiff=[137, 138, 139] (legitimate translation keys).
- Three-way check (registry dumped by this round from the edition build and from the freeze core copy): (a) registry vs core **146/150**, diffs exactly **[137, 138, 139, 150]** — 137/138/139 are KO→JA translation keys, 150 is the open composition question; (b) registry vs printed appendix keys **150/150**, no mismatches; (c) noted set **150/150** both.
- `tools/occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean controls silent); **real audit: 0 flags** on the edition SVGs; core 0 flags; NEW vs core 0. (This round ran the real audit, not `--selftest` alone.)
- `tools/boxtitle_check.py` (read-only): **131 titles, 1,244 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal**. The count difference vs build 4 (101/1,088) is the Dec-10 Method A run-splitting — verified directly by this round, not inherited: the SVGs split text into per-font-family runs (e.g. `생활　` in `Noto Sans CJK KR` immediately followed by `生活` in `Noto Sans CJK JP` as separate `<text>` elements; 9,752 `<text>` elements total), so run-counting tools count more lines; every CJK char total is identical to published (§4). Defect count is 0 in all runs.
- `tools/spill_sweep.py`: **0 SPILL**, 486 OBSERVE (proximity notes only), 56 boxes.
- Line scan (PyMuPDF, both installed PDFs): 0 lines out of bounds on any page; min font **9.975 pt**; page size 1462.5×2025 pt. P8 geometry (print): footer hline at 1935.0 pt; last answer-zone baseline 1887.4 pt (47.6 pt clear); footer text at ~1968 pt — matches the build-4 geometry.
- Kinsoku (PyMuPDF visual lines, both installed PDFs): strict-JIS set (、。,.）」』】》〉〕］｝・：；？！…) — **0 violations**. With em-dash included, 14 line-starts — all `—`, byte-identical to the published PDF (P5 headline wrap `— 정국부터 DAY6까지`; P8 G-section dialogue dashes; P8 `— 제N면—` attributions). Inherited layout, not a regression, not a violation under the standard set. Line-end violations: 0.
- Text identity (per-page multisets, `pdftotext -layout`): installed print vs installed web identical on all 8 pages; installed print vs published web identical except p2 tokens `22~28일)` / `23~29일)`; installed web vs published web: exactly one line differs (line 132, the wrapped flu-date line). PyMuPDF per-page non-whitespace char counts: [2054, 2145, 2189, 1848, 2291, 1988, 2087, 5660], total 20,262 — identical to the FIX2 baseline; p2 char delta vs published is exactly one `3`→`2` and one `9`→`8`. `pdftotext` raw FAT vs slimmed: byte-identical (54,684 B each, print and web).
- My own FAT rebuild (render.py + webpdf.py, tools venv): print FAT 55,956,138 B, SHA `d84e73e7a84a4cc6b019c9563fbe97babe05e6da339de36207c585fdc467b8b2` — **byte-identical to the fix agent's FAT print SHA**. Web FAT 2,724,369 B, 54,684 text bytes (fix agent's: 2,724,367 B — 2 B font-subset compression variance, same phenomenon as FIX2's 4-byte web difference; text byte-identical). Installed print PDF was backed up before render.py ran and restored afterwards; restored SHA re-verified `08c36e70…`.
- Web render diff (FAT web → slimmed web, pdftoppm -r 100, mean |diff| / 255): p1 0.000275, p2 0.000090, p3 0.000067, p4 0.000117, p5 0.000000, p6 0.000000, p7 0.000328, p8 0.000063. **Worst 0.000328 ≤ 0.0005 — PASS.** Per-page values identical to the FIX2 table.
- Print-vs-web pixel diff at 200 dpi (for the eye check, not a gate): p1 0.002522, p2 0.001939, p5 0.001507, p7 0.003407 — same band as the known print dedup/antialiasing difference; text layers identical.

## 6. Dedup eye check — independent, on the installed slimmed print at 200 dpi

Pages viewed by eye (pdftoppm, 200 dpi): p1, p2, p5, p7.

- **P1:** masthead VOL.8, headline, lead, numbers box, calendar, contents, word of the week, battery photo + caption, quiz 7–10. Clean.
- **P2 (flu paragraph):** reads "질병관리청 표본감시 기준 48주(11월 22~28일) 독감 의사환자 분율은 외래환자 1,000명당 48.2명이에요. 6주 연속 증가했어요. 유행 기준 12.9명의 약 3.7배예요." — clean, no overflow, no reflow damage; the wrap is the same as published with only the digits changed. JP glosses intact (`生活`, `インフルエンザと年末調整`, 訳注 boxes). Flu numbers box, calendar, prevention box, virus photo, "알고 있나요"/"당신은?" boxes, 12월의 날짜 strip, exercises 11–28 all present. Clean.
- **P5:** headline wraps `— 정국부터 DAY6까지` (the kinsoku-noted em-dash, inherited); concerts, AI-cheating case, fortune box, numbers, calendar, "당신은?" box, next-week preview, exercises 65–82. Clean.
- **P7:** A2/B1/B2 grammar columns end well above the rink photo; clinic box, reader letter + disclosure, 8 quotes with page attributions, next-week preview. JP glyphs intact (ことばの勉強, まちがいクリニック, 今週の文). Clean.

**Judgment: no visible degradation.** Identical glyphs, layout, and line breaks vs the text; JP glyphs in JP forms; no thinner/broken strokes, no missing strokes, no layout shift. The print dedup render-diff band (0.0041–0.0058, above the 0.0005 gate) is antialiasing-only on the evidence of this eye check plus byte-identical text layers — same adjudication as FIX2, reached independently.

## 7. Content — full text.md re-read (1,447 lines)

- All weekday claims verified with `date -d` (TZ Asia/Seoul): Dec 6 Sun, Dec 7 Mon, Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 22 Tue, Dec 24 Thu, Dec 25 Fri, Dec 11 Fri, Dec 3 Thu, Dec 2 Wed, Dec 4 Fri, Dec 9 Wed, Dec 12 Sat, Nov 28 Sat, Nov 29 Sun, Nov 25 Wed, Dec 1 Tue, Dec 8 Tue — all match the edition.
- Flu facts verified externally this round (§2): 48.2, 6-week rise, 12.9 baseline (~3.7×), 1,356 admissions, 110.4 (7–12세, highest band), 708 prior-season peak, A(H1N1)pdm09 — all match the KDCA week-48 bulletin. (110.4 was explicitly unverified in round 3; this round verified it against multiple reports of the week-48 bulletin.)
- All 150 answers re-checked against the articles in the course of the three-way check (§5b, 150/150); matching-section letters cross-checked against option order: P2 D → b/d/a/c; P3 D → b/d/c/a; P4 D → b/d/c/a; P8 F → b/d/a/c — all correct. Model text (P8 H) 151 chars, matches the "151字" claim.
- Prior fixes intact: Method A font layering (§4); P6 gloss reads "통과 通過 · 유예 猶予・延期 · 전년 동월 前年同月。" (no 猝期); P4 honest relegation-playoff placeholder inherited from core, not a defect. No regression found anywhere in the re-read.
- One inherited item, not an issue: the P4 box "승강 플레이오프 결과는 인쇄 시점에 채워요" — the Dec 9/Dec 12 playoff had not been played at print time; carried over from the FINAL core.

## 8. Process notes

- Memory gate (`available` ≥ 500 MB): observed 467 MB at start, 196–295 MB during a concurrent-render dip, 618/553/631 MB around `run.py`, 503 MB before `render.py`, 1,090 MB after. No step ran below the gate; no caches dropped. Waiting was by polling, not by dropping caches.
- Render lock `production/.render-lock/`: free at claim (both lock dirs empty); claimed 20:45:00 UTC (`owner.txt` = `proof-ko-ja-round1-fix3`); released after the report by removing only my own `owner.txt`. `tools/render.lock.d/` empty throughout.
- FIX3-LOG cross-check (read after findings formed): every claim I independently re-ran agrees — SHAs, one-line diff, FAT print SHA byte-identical to mine, web render-diff values identical page-for-page, three-way [137, 138, 139, 150], boxtitle 131/1,244, spill 0/486, occlusion 0, freeze 2,953/15. My FAT web differs by +2 B (font-subset compression nondeterminism; text byte-identical) — not a discrepancy of substance.
- Sibling scope (read-only): old string still present in core-ko and ko-nl, ko-pt (1 occurrence in `content12.py` each); already fixed in ko-de, ko-en, ko-es, ko-fr, ko-it, ko-ja, ko-ru, ko-zh-cn, ko-zh-tw. This round touched none of them.
