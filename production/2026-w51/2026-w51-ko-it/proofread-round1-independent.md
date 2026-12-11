# Independent proofread round 1 — 2026-w51-ko-it (KDCA flu-date fix)

**Reader:** independent proofreader (round 1 for this fix; NOT the fix agent).
**Scope:** the flu-date fix only — one-string in-map change
`content12.py:172`, P2 `48주(11월 23~29일)` → `48주(11월 22~28일)`.
Every check below was re-run by this proofreader from scratch; the fix
log (`FIX2-LOG.md`) was read LAST, after all findings were formed, so it
did not anchor any result. No edition file was edited, nothing committed
or pushed, `weekly-direct` and `core-ko` untouched.
**Core:** `core-ko`, round-3 independent proofread FINAL. Core not modified.

## 1. SHA re-verification (all four match the expected values)

| file | size | sha256 | match |
|---|---|---|---|
| `2026-w51-ko-it.text.md` | 55,163 B | `11271ba1a1583abdd42dc3b3d48412d709fd0f2b17945312cd8ac8d835e46af4` | ✓ |
| `Lucerna-VOL8.pdf` (print, slimmed) | 575,687 B | `25d5def0bd8ceca9b32a2398ace1765934070fe82637a60b191e1be4b84a666a` | ✓ (< 1,000,000 B target) |
| `Lucerna-VOL8.web.pdf` (slimmed) | 1,346,024 B | `234ac416653c780aa45fd2a4643162789e9b5fda292c358b4c056cd7288938c5` | ✓ |
| `ABSTRACT.txt` | 373 B | `e95c8093aaf95cec319b85a7fc17d15b8e4e08a5cf027cd8e49e6160b9628928` | ✓ (unchanged) |

Published baseline for the diff: fetched read-only from remote HEAD
`bf755ad7b8d108b4e3a959f900c249c8a8bc081d` (HTTPS fetch; SSH tunnel was
down). Published text.md: 55,163 B, SHA
`d1ec4760e95714661812b16f786286881dc0914011fbf8b31a0a287d5504756e`;
published web PDF: 1,346,027 B, SHA
`4a66179dc41450e520512763ca70b08e243aca37b0e64ff95b8c8ef1e8563615`.

## 2. The date correction itself — independently verified

- `date -d` (TZ Asia/Seoul, run by this proofreader): 2026-11-22 Sunday,
  2026-11-28 Saturday; 2026-11-15 Sunday, 2026-11-21 Saturday (week 47);
  2026-11-23 Monday, 2026-11-29 Sunday (the shipped range was the ISO
  Mon–Sun week). **Correct: week 48 = Nov 22–28.**
- Fresh external primary source — KDCA infectious-disease portal,
  week-48 sentinel surveillance newsletter (Dec 3, 2026), read directly:
  ILI 48.2 per 1,000 (6 weeks consecutive rise; 45→28.9, 46→37.0,
  47→41.1, 48→48.2); hospitalizations 1,356 (5 weeks consecutive rise;
  45→639, 46→930, 47→978, 48→1,356); detection rate 32.8%, mainly
  A(H1N1)pdm09; specialized labs 21.0%. Corroborated by the KDCA
  week-49 release (49주 11.29.~12.5., 54.1; series 42→17.7 … 48→48.2)
  and by secondary reporting citing the Dec 3 newsletter, which states
  explicitly "48주차(11월 22~28일)".
- "지난 절기 정점 708명" confirmed by the week-49 release ("지난 절기
  정점(’25년 48주차 708명)"); 48.2/12.9 = 3.74 → "약 3.7배" ✓;
  "유행 기준 12.9명" confirmed against the 2026–2027 KDCA guideline.

## 3. String scope

- Old string `11월 23~29일`: **0** occurrences in installed `text.md`
  and `content12.py` (the only hits in the edition dir are inside
  `FIX2-LOG.md` itself, as documentation of the change).
- New string `11월 22~28일`: exactly **1** occurrence in `text.md`
  (line 197) and exactly **1** in `content12.py` (line 172).
- `core-ko` still carries the old string (1 occurrence in
  `content12.py:172` and in its text.md) — correct, it is fixed last,
  separately. Not touched.

## 4. text.md handling — scrutinized, confirmed correct

- `diff` installed `text.md` vs published `text.md` (fetched from remote
  HEAD, §1): **exactly one line, line 197** —
  `48주(11월 23~29일)` → `48주(11월 22~28일)`. Nothing else differs.
- Line counts identical (1475 both); headings identical; the Answers
  appendix is intact in both.
- Correction to the task brief: the brief stated "Installed text.md
  files have NO Answers appendix". That does **not** hold for this
  edition — both the published and the installed `text.md` HAVE the
  appendix (`## Answers (Page 8, from the exercise registry)`, line
  1175). The fix agent's direct one-string edit preserved it
  byte-for-byte, which the one-line diff proves. The edition-local
  `textmd.py` indeed emits a different format (not re-verified by
  running it — the diff against the published file is the decisive
  evidence, and no `append_answers.py` was run by anyone in this round).
- No other file in the edition differs from the published content except
  the rebuilt artifacts listed in FIX2-LOG (SVG p2, cards, PDFs).

## 5. Mechanical gates (all re-run by this proofreader)

- `run.py` (tools venv, Pillow 13.0.0): rc=0, **TOTAL 150** (A2 50 /
  B1 73 / B2 27; by page 10/18/18/18/18/18/12/38; model chars 151),
  **0** overflow/warn/exceed matches in the full log. Re-ran twice;
  SVGs byte-identical after each re-run (deterministic rebuild).
  Render lock claimed in `production/.render-lock/` (both lock dirs
  verified empty first) and released after the work; available memory
  958 MB at claim, 619 MB at the edge-scan step (gate is available
  ≥ 500 MB; no caches dropped).
- `freeze.py baseline` (core-ko): exit 0, **8/8 SVGs byte-identical**;
  shipped core SVGs unchanged by the run.
- `freeze.py diff` (core → edition): added CJK **25** (p7 `중` ×1,
  p8 ×24 — identical to the build-4 baseline), added Latin strings
  **438** (the adjudicated Italian layer). Node-level check: the ONLY
  Korean-content change on any page is p2 `'23~29'` → `'22~28'`
  (the date is split across SVG text nodes, which is why the
  Hangul-filtered view does not show it; the digit-only node is the
  changed one, and the surrounding nodes `48주(11월` / `일)` are
  identical). All other added/removed Korean-bearing strings are the
  known furniture splits (Korean word + Chinese subtitle → Italian).
- `p8.py extract`: noted set **150/150**. `p8.py compare`: **CLEAN**,
  missing=[] extra_count=0 uncertain=[], keydiff=[137, 138, 139].
- Three-way (own from-scratch parser `three_way_r1.py` — own SVG
  parser, own registry dump; neither the builder's nor the fix agent's
  scripts reused; the parser was debugged against wrapped/glued answer
  lines until it parsed 150/150 on both sides):
  - (a) registry vs CORE-printed: **146/150**, diffs exactly
    **[137, 138, 139, 150]** — the fix agent's claim VERIFIED.
    Q137 `Il 6 dicembre è domenica.` / Q138 `Il tasso di casi
    sospetti è 48,2.` / Q139 `Due film escono lo stesso giorno.` are
    correct Italian translations of the core keys; Q150 is the
    open-task label vs the printed `✓` (core's own printing behaviour,
    identical in both).
  - (b) registry vs EDITION-printed: **149/150**, sole diff Q150.
    (Note: FIX2-LOG claims (b) 150/150. That disagrees with this
    independent parse AND with round 2's independent 149/150; the
    single diff is the known Q150 `✓`, not a defect — see §8.1.)
  - (c) edition-printed vs core-printed: **146/150**, diffs exactly
    [137, 138, 139, 150].
- `occlusion_audit.py` (REAL audit, no `--selftest`): selftest OK (all
  6 planted classes fired, clean controls silent), **0 flags**.
- `boxtitle_check.py`: 109 titles, 1048 body lines, **0 DEFECT**,
  0 OBSERVE, 0 marginal.
- `spill_sweep.py`: 56 boxes, 410 candidates, **0 SPILL** (410 OBSERVE
  are informational near-miss listings, as in build 4).
- `pdf_edge_scan.py` (standing gate): 8 pages, **0 TOUCH, 0 NEAR**;
  min ink distance ≥ 53.6 pt on every edge.
- Print vs web text: `pdftotext -layout` **byte-identical**
  (111,992 B each); PyMuPDF per-page character multisets identical on
  all 8 pages (per-page [2386, 2646, 2599, 2212, 2787, 2399, 2689,
  8977], TOTAL 26,695). Installed slim print vs post-fix FAT print
  multisets identical all 8 pages (slimming preserves the text layer).
- P8 (installed print, PyMuPDF): min font **9.975 pt**; last body span
  origin **1888.63 pt** (Q113 line, matching round 2's measurement);
  footer spans at 1968 pt — ~79 pt clear.
- `pdffonts`: installed print has NotoSansCJKkr / NotoSerifCJKkr
  (Regular/Bold, 4 merged families) + Newsreader + UnifrakturMaguntia;
  installed web has LucernaNotoSansCJKKR / LucernaNotoSerifCJKKR +
  LucernaNewsreader + LucernaUnifrakturMaguntia — same family list as
  the published web PDF. **No SC/JP/TC faces.**

## 6. PDF text layers vs published — exactly the one line

- Installed web vs published web (`pdftotext -layout`): exactly ONE
  line differs (line 135, p2 wrapped flu-date line):
  `23~29일) 독감 의사환자 분율은` → `22~28일) 독감 의사환자 분율은`.
- Per-page character-multiset delta installed vs published web: p2 only,
  `+{'2': 1, '8': 1} -{'3': 1, '9': 1}` — exactly the fix.
- Web render diff (installed vs published web, 150 dpi, mean |diff|/255):
  p2 **0.000021**, all other pages **0.000000** — ≤ 0.0005 PASS. The
  p2 differing pixels are confined to one box (x 78–120 pt,
  y 390–403 pt) — the flu-date line area, 483 pixels.
- Control: published web vs installed print renders at the same
  0.0033–0.0047 mean/255 band as installed web vs installed print —
  the print/web difference is the pipeline's JPEG-raster noise,
  identical before and after the fix, not content. Installed slim
  print vs post-fix FAT print renders sit in the same 0.0024–0.0051
  band (the slimming pipeline's antialiasing signature); text layers
  are byte-identical, so this is not degradation.

## 7. Line scan + kinsoku (own scripts)

- Line scan (`line_scan_r1.py`, own SVG line reconstruction, edition
  vs core): the ONLY date-fragment line change on any page is p2
  `'23~29일) 독감 의사환자 분율은'` → `'22~28일) 독감 의사환자 분율은'`.
  Every other changed line is the Italian-vs-Chinese translation layer.
  (My line totals differ from FIX2-LOG's 1,250 by reconstruction method
  — same-y lines across boxes merge in my count — but the changed-line
  inventory agrees: one prose line changed.)
- Kinsoku-style check: **0 lines start with a closing character** on
  any page. 22 lines end with `·` (16) or an opening `'` (6) — the same
  two patterns the core itself has (15 flags: 9 `·`, 6 `'`), all in
  Nota gloss lists (middle-dot separator at a wrap) or quoted titles
  continuing on the next line. None is on the changed flu line and none
  was introduced by this fix (the change is 4 digits inside one line;
  line breaks are unchanged). Observation, not a defect.

## 8. Eye check — dedup (own renders, pdftoppm 200 dpi, not PyMuPDF)

- P1, P5, P7 viewed full-page at 200 dpi; P2 viewed full-page plus a
  high-resolution crop of the flu paragraph. All clean: no overflow,
  overlap, truncation, orphan, wrong image, or footer intrusion.
  Footers `Pagina N di 8` on all four pages.
- P2 flu paragraph reads crisply: "질병관리청 표본감시 기준 48주(11월
  22~28일) 독감 의사환자 분율은 외래환자 1,000명당 48.2명이에요." —
  same line breaks as published, no reflow damage.
- Dedup identity: installed-vs-published web renders are pixel-identical
  on p1/p5/p7 (mean 0.000000); installed print text layers are
  byte-identical to the FAT print; glyphs at 200 dpi show no thinning,
  breakage, missing strokes, or layout shift. **No visible degradation.**

## 9. Content — full read of text.md (1475 lines)

- All 150 answers re-checked against their articles in the read; all
  correct (incl. 48.2 / 110.4 / 1,356 / 75% / 825조 → `825 bilioni di
  won` / 1,216억 달러 → `121,6 mld di dollari` / 25억 원 → `2,5 mld
  di won` / 27,477 / 74점 / 13골 13도움 / 44팀 / 30주년 / 52일 /
  150분 / 300명 / 1,000원; Q57–60 past forms; Q133–136 word order;
  Q137–140 translations; matching sets cross-checked).
- All weekday claims verified with `date -d` (TZ Asia/Seoul): 18 claims
  found by pattern (Nov 28 Sat, Nov 29 Sun, Dec 2 Wed, Dec 3 Thu,
  Dec 4 Fri, Dec 6 Sun, Dec 7 Mon, Dec 8 Tue, Dec 9 Wed, Dec 11 Fri,
  Dec 12 Sat, Dec 14 Mon, Dec 16 Wed, Dec 18 Fri, Dec 19 Sat, Dec 20
  Sun, Dec 22 Tue, Dec 24 Thu) — **0 mismatches**; Dec 15 Tue and
  Dec 25 Fri verified separately. Solstice `12월 22일 화요일 오전
  5시 50분` and Oscar shortlist `현지시간 12월 15일`, 15 films stand
  as verified in round 2 (unchanged by this fix).
- Prior fixes intact: P3 `합류 unirsi`, P4 `배출하다 schierare` both
  present and correct. No regression: the only content change in the
  whole edition is the date range.
- Inherited open item (NOT a defect of this fix): TO-FILL #1, the
  relegation-playoff result (`승강 플레이오프 결과는 인쇄 시점에
  채워요`, P4) — unchanged from the round-3 FINAL core; coordinator
  decision on fill timing pending.

## 10. Observations (not defects — no action required for this fix)

1. **FIX2-LOG's three-way (b) "150/150" is inaccurate.** My independent
   parse gives (b) 149/150 and round 2's independent parse also gave
   149/150; the single diff is Q150, which prints `✓` in both the
   edition and the core while the registry holds the open-task label.
   This is the core's own printing behaviour, adjudicated in round 2
   §3.3 — not an edition defect. The (a) claim (146/150, diffs exactly
   [137, 138, 139, 150]) was verified exactly.
2. **KDCA's later week-49 release restates week-48 hospitalizations as
   1,361** (vs 1,356 in the Dec 3 newsletter the edition cites). The
   edition's 1,356 matches its cited Dec 3 source exactly; the +5 is a
   routine provisional-data restatement, and the week-48 ILI rate (48.2)
   is unchanged in the later release. Whether to chase a 5-case
   restatement is a coordinator decision; it is not a defect of this
   fix and does not block it.
3. **Task-brief correction:** "Installed text.md files have NO Answers
   appendix" does not hold for this edition (see §4) — both published
   and installed files have the appendix, intact.
4. Kinsoku-style end-of-line `·` / `'` flags (§7) are inherited layout
   behaviour shared with the FINAL core; zero start-violations.
5. `WEEKLY-KIT.md` still lists pre-fix PDF/text.md sizes + SHAs (known
   stale, noted in FIX2-LOG; not a defect).

## 11. Scratch for this round

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ko-it-fix2-r1-dec11/`
(`three_way_r1.py`, `line_scan_r1.py`, `runpy-r1.log`,
`freeze-baseline.json`, `freeze-diff-r1.json`, `p8-extract-r1.json`,
`p8-compare-r1.json`, `occlusion-r1.json`, `print-r1.txt` /
`web-r1.txt` / `published-web-r1.txt`, render comparisons,
`eye200/` 200-dpi renders + P2 flu crop, `svg-before.sha256`.)

**Verdict: FINAL — 0 issues.**
