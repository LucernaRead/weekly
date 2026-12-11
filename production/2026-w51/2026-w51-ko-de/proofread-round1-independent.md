# Independent proofread, round 1 (for FIX3) — 2026-W51 ko-de (target=ko, native=de, VOL.8, 14–20 Dec 2026)

- **Proofreader:** independent (did not build or fix this edition; FIX3-LOG.md read LAST, after all findings below were formed)
- **Date:** 2026-12-11
- **Fix under review:** KDCA flu-date correction, one string in-map (`content12.py:172`, P2): `48주(11월 23~29일)` → `48주(11월 22~28일)` (KDCA weeks run Sunday–Saturday; KDCA week-48 report Dec 3)
- **Artifacts checked (FIX3 build):** print PDF `Lucerna-VOL8.pdf` (slimmed), web PDF `Lucerna-VOL8-web.pdf` (slimmed), `2026-w51-ko-de.text.md` (re-exported), `ABSTRACT.txt`, `svg/*.svg`, `cards/*.png` (via PDF renders). Core: `core-ko` (untouched, fixed last). Published baseline: remote HEAD `9e14e8e889825f7244978410d21af0b79cd2f397` (verified locally present; `dc32a182c` is its ancestor and its ko-de text is byte-identical to remote HEAD's).
- **Method:** every number below is my own run (venv python, `pdftotext`/`pdftoppm`/`pdffonts`, my own scripts in scratch). Nothing taken from the fix log until the cross-check at the end.

## SHA verification (re-verified at the end of this round — all match)

| File | SHA-256 | Size | Result |
|---|---|---|---|
| `2026-w51-ko-de.text.md` | `73a4bbfa68eb812700a02b6dc5f369d04886b4dc5f204628337b143a6a13d1b1` | 55,093 B | ✓ match |
| `Lucerna-VOL8.pdf` (print, slimmed) | `bb2e992702291311c648ec9ab6c13c65abcc706554637db4ff86a2382cc71a5f` | 585,111 B | ✓ match, under 1,000,000 B soft target |
| `Lucerna-VOL8-web.pdf` (slimmed) | `bf8facbe5dc340d0d64d25b2ca6c3043d14abc9bbf459dba878ff3486c571c8f` | 1,343,576 B | ✓ match |
| `ABSTRACT.txt` | `20f2ad6a78956bb18158dfa23cc2b431bde9fc34a4895698f6882cc810f1bb27` | 500 B | ✓ match (unchanged) |

## 1. The date correction — verified independently against fresh external sources

- `date -d` (Asia/Seoul, my own run): 2026-11-22 Sunday, 2026-11-28 Saturday; 2026-11-23 Monday, 2026-11-29 Sunday; week 47 = Nov 15 (Sun) – Nov 21 (Sat). The shipped `23~29일` is the ISO Mon–Sun week; the corrected `22~28일` is the KDCA Sun–Sat week 48.
- KDCA Infectious Disease Portal (dportal.kdca.go.kr, week-48 newsletter, published Dec 3): ILI 48.2 per 1,000 outpatients, 6 consecutive weeks of increase; 45주 28.9 → 46주 37.0 → 47주 41.1 → 48주 48.2; hospitalisations 1,356, 5 consecutive weeks up.
- KDCA press release (kdca.go.kr, week 49): 49주 = 11.29.~12.5., ILI 54.1 — so week 48 = Nov 22–28 by the same numbering; 8-week trend confirms 48주 48.2.
- Korea JoongAng Daily: "in the 49th week of this year, from Nov. 29 to Saturday" — same boundary.
- Independent Korean coverage of the Dec 3 report (120yearsold.com): "48주 차(11월 22~28일) … 48.2명 … 6주 연속".
- Epidemic threshold 12.9 confirmed (KDCA 2026-2027 guideline: ILI must exceed 12.9 per 1,000); 48.2 / 12.9 = 3.74 → printed "약 3.7배" ✓. Flu numbers 48.2 / 1,356 / 110.4 / 12.9 all corroborated by the same KDCA report.
- **The correction is right, and the old dates were wrong.** No exercise answer depends on the date string.

## 2. The fix itself — scope and one-line diff

- Old string `11월 23~29일`: **0 occurrences** in the installed edition (text.md 0, all `.py` 0). New string `11월 22~28일`: exactly **1** occurrence in `text.md:197` and **1** in `content12.py:172` (same sentence).
- `diff` installed text.md vs published text.md (remote HEAD): **exactly one line, line 197** — `48주(11월 23~29일)` → `48주(11월 22~28일)`. Both files 1,479 lines, 55,093 B.
- Core-ko still carries the old string (1 occurrence, `core-ko/content12.py:172`) — fixed last, separately, as instructed. I did not touch core-ko (its SVGs re-hashed unchanged: p1 `4e7d08a03c43`, p8 `383464e8d621`).
- Re-exported text.md: the diff being exactly one line proves the FIX2-fixed fan-out stub reproduces the installed file byte-for-byte. No fullwidth `（`, no `append_answers.py` damage; the installed text.md HAS its Answers appendix (150 keys) as designed for this edition.
- Prior fixes intact: `D　짝 맞추기` 3× at lines 341/467/617 (P2/P3/P4, matching core order).

## 3. Gates — all re-run by me

- `run.py` (fresh run in a scratch copy of the edition sources): rc=0, **TOTAL 150** (A2 50 / B1 73 / B2 27; by page 10/18/18/18/18/18/12/38; model chars 151), **0 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE**. Flow ends identical to build 4 (P8-keys 2351, P7 col3 1718.32, teaser 2460.32). Repro SVGs **8/8 byte-identical** to shipped SVGs (P8 `f12ff7ee…`, matching build 4).
- `freeze.py baseline` (core self-reproduction): **8/8 byte-identical**; core integrity intact (shipped core SVGs unchanged by the run).
- `freeze.py diff` core vs edition: **463 added Latin strings, 37 added CJK characters** — identical to round 3's numbers (13× U+3000 furniture separators + P7 `열`/`중` + 22 P8 chars). SVG-level change isolated: on P2 only, the single fragment `"23~29"` → `"22~28"`; no other date-range fragment changed on any page.
- `p8.py extract`: noted set **150/150**. `p8.py compare` vs core: **CLEAN, missing=[], extra_count=0, keydiff=[137, 138, 139]** (designed German translation keys).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired), **0 flags**.
- `boxtitle_check.py`: 109 titles, 1048 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal**.
- `spill_sweep.py`: 56 boxes, 411 candidates, **0 SPILL, 411 OBSERVE**. OBSERVE adjudicated by distance: smallest gap 12.0 px, all others larger — every candidate is a clear gap; none touches or crosses a box edge.
- `check_core.py`: rc=0. `check_gloss.py`: rc=0, 16 misses — the same 16 core-scoped misses as prior rounds (grammar-pattern glosses such as `-기 전에`, `-은 후에`, `-는 바람에`; core untouched), adjudicated false positives, not defects.
- Font minima (PyMuPDF, both PDFs): p1–p4 11.625, p5–p6 12.75, p7 11.625, p8 9.975 pt — whole-doc minimum **9.975 pt**, above the 9.75 pt floor. Print and web span counts identical per page.
- P8 true last-line baseline (print-PDF span origins): **1886.19 pt = 2514.9 SVG units** — last content span `115. B — Oscar-Shortlist am 15. Dezember`; footer rule ~2580 units → **65.1 units clearance**; identical to the core.
- `pdffonts`: print uses `NotoSansCJKkr`/`NotoSerifCJKkr` (Regular/Bold) + Newsreader + UnifrakturMaguntia; web uses `LucernaNotoSansCJKKR`/`LucernaNotoSerifCJKKR` + LucernaNewsreader + LucernaUnifrakturMaguntia. **KR faces only — no SC/JP/TC faces.**
- Memory gate: `available` 545 MB at the tightest point (before `run.py` it was higher; 1,429 MB by the time of the lock claim), always ≥ 500 MB on the `available` metric. No cache dropping. Render lock claimed in `tools/render.lock.d/` (`owner.txt`, mine only) and released by removing only my own `owner.txt`; both lock dirs left in place and empty. (Note: FIX3-LOG records the fix agent using `production/.render-lock/`; that dir was empty when I checked — two lock dirs exist, and mine did not collide with any live render. Worth aligning on one lock dir for the next fix; not a defect in this edition.)

## 4. PDF text layers — pre-fix vs new, and print vs web

- `pdftotext` published web (remote HEAD) vs new slimmed web: exactly **one line differs** (raw and `-layout` both): line 410, `23~29일)` → `22~28일)`, P2 only.
- Per-page character multisets (PyMuPDF, my own run): published vs new web — p1, p3–p8 identical; P2 total unchanged (2,662) with the ONLY delta `'3': 19→18, '9': 7→6, '2': 84→85, '8': 26→27` — exactly one '3'→'2' and one '9'→'8'. Per-page totals [2545, 2662, 2652, 2260, 2785, 2353, 2671, 9086].
- Print vs web text: **byte-identical** (`pdftotext -layout`, 100,146 B each) and per-page multiset-identical on all 8 pages.
- (Fix-log typo caught, not an edition defect: FIX3-LOG's multiset section writes "Total 25,714 chars" but its own per-page numbers sum to 27,014 — my independent count is 27,014.)

## 5. Three-way check (re-run by me, own scripts)

- **(a) Registry keys vs core: 146/150.** Diffs only the four designed keys, each verified by design:
  - Q137 `12月6日是星期日。` → `Der 6. Dezember ist ein Sonntag.` — Dec 6, 2026 is a Sunday (`date -d`, Asia/Seoul). ✓
  - Q138 `流感疑似患者比例为48.2人。` → `Die Grippe-Verdachtsrate beträgt 48,2.` — 48.2 confirmed by KDCA. ✓
  - Q139 `两部电影同一天上映。` → `Zwei Filme starten am selben Tag.` — two films, same day Dec 16 (P3 article). ✓
  - Q150 `(开放题，范文如下)` → `(Offene Aufgabe, Modelltext unten)`; note translated; model text 151 chars no-space / 194 with spaces, counted by me from the printed text — matches the core's 151 and the printed "151 Zeichen". ✓
- **(b) Registry vs printed P8 keys: 150/150** (Q150 printed key `✓` by design).
- **(c) Key-in-article (full, token-aware, all 150 keys — my own script, stems and Answers excluded): 148/150 pass outright; the 2 flags are both stem-supplied pronouns, adjudicated clean:**
  - Q134 `우리는 …` / Q136 `학생은 …`: the pronouns are words supplied by the exercise stems themselves (word-order exercises); all other content attested. (Same adjudication as round 3.)
  - Letter keys (65): notes spot-checked against the articles — all match (e.g. Q33 Dongji Dec 22 5:50, verified externally against KASI data: Dec 22 Tue 05:50 KST, lunar 11/14, 중동지; Q68 Hanyang cheating caught Nov 29; Q97–100 judgments re-verified by hand: Q97 `틀리다`, Q98 `맞다`, Q99 `맞다`, Q100 `틀리다`).
  - P8-F `컴백` (round-3 observation, carried): core-inherited vocab-list word, mapping and gloss correct and identical to the core. Not a defect.

## 6. Line scan + kinsoku (my own run)

- SVG grouped lines total **1,208** (p1 130, p2 149, p3 163, p4 140, p5 146, p6 145, p7 88, p8 247) — same total as the fix log's pre/post comparison.
- Flu paragraph wrap (P2 SVG): line 1 ends `…48주(11월` (y=499.4), line 2 begins `22~28일) 독감 의사환자 분율은` (y=537.4) — the break position is unchanged from the published PDF; only the two digits differ.
- Kinsoku scan (no line starts with a closing character, none ends with an opening character): **0 violations on all 8 pages**.

## 7. Web render diff (my own run, pdftoppm -r 100, mean |diff|/255)

- Published FAT web → new SLIM web: p1 0.000275, **p2 0.000110**, p3 0.000067, p4 0.000117, p5 0.000000, p6 0.000000, p7 0.000328, p8 0.000063. **Worst 0.000328 ≤ 0.0005 — PASS.**
- Localisation check: P2 strong diffs (px>60) are 173 pixels, ALL in the y-band 500–599 — exactly the flu-date line; max diff 205. P1 control (no content change): 371 weak pixels, ZERO px>60, max 22 — pure JPEG re-encode noise. The digit change is the only glyph-level change.
- Print slim vs web slim pixel diff 0.004–0.006 is image-resolution difference (print images downscaled to A4 150 PPI, web images at web resolution); text is byte-identical, so this is not a gate item. The fix log's open item 1 (print dedup-step pixel diff 0.0037–0.0052) is addressed end-to-end by my eye check below: the installed print PDF shows no visible degradation.

## 8. Eye check — dedup, 200 dpi, pdftoppm (not PyMuPDF)

Viewed side-by-side (published FAT left vs new SLIM right), plus print-slim vs web-slim:

- **P2 flu paragraph (1:1 crop):** left reads `23~29일)`, right reads `22~28일)` — crisp, same line breaks, same glyphs, same layout, no reflow damage. Clean.
- **P1 / P5 / P7 full pages:** identical glyphs, layout and line breaks between published and new; no visible degradation.
- **P2 full page:** identical except the corrected date line.
- **Dense-text 1:1 crops** (P1 body-top, P5 article/exercises, P7 A2/B2 columns): glyphs identical and crisp on both sides.
- **Print slim vs web slim:** P2 flu crop reads `22~28일)` in print, glyphs identical to web; P1 full page identical in layout, photo only slightly softer in print (the prescribed A4 150 PPI downscale). No thinner/broken glyphs, no missing strokes, no layout shift — the dedup step caused no visible degradation in the installed print PDF.

## 9. Content — full text.md re-read (all 1,479 lines)

- All printed weekdays re-checked with `date -d` (Asia/Seoul): Dec 1 Tue, 2 Wed, 3 Thu, 4 Fri, 5 Sat, 6 Sun, 7 Mon, 8 Tue, 9 Wed, 11 Fri, 12 Sat, 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 22 Tue, 24 Thu, 25 Fri, Nov 22 Sun, Nov 25 Wed, Nov 28 Sat, Nov 29 Sun, Jan 31 2027 Sun, Apr 30 2027 Fri — **all match the printed claims**.
- Dongji: Dec 22 Tue 05:50 KST, lunar 11/14, 중동지 — verified against KASI calendar data via fresh web sources. ✓
- Arithmetic spot checks: 48.2/12.9 = 3.74 → "약 3.7배" ✓; 22×3+8 = 74 ✓; 7+8 = 15 ✓; 1,356 vs 708×2 = 1,416, printed "2배에 가까워요" ✓; Dec 11 – Jan 31 = 52 days inclusive ✓.
- ABSTRACT (500 B, German, single line): every fact in it is in the issue. ✓
- TO-FILL T1 (relegation playoff result): placeholder line present verbatim on P4; no playoff result stated anywhere as fact. ✓
- German furniture matches the published `en-de` reference; no stale Chinese explanation text anywhere in the edition (only Han characters in print text are the 13 of the sanctioned Q140 stem).
- No regression from FIX3: the only changed content is the one date string; all prior fixes intact; all gates reproduce round-3 values exactly (freeze 463/37, p8 150/150 CLEAN, occlusion 0, boxtitle 0/0/0, spill 0/411, font minima, P8 baseline 2514.9, model 151).

## Defects

None.

## Observations (not defects)

1. P8-F left term `컴백` does not occur verbatim in the P5 article — core-inherited vocab-list word (carried from round 3); mapping and gloss correct and identical to the core. No action.
2. MCQ key distribution A27 / B22 / C3 (n=52) is inherited unchanged from the core; a fan-out must not alter answer keys. Noted, not a defect.
3. TO-FILL T1 (relegation playoff result) is open at press time, placeholder verbatim from the core.
4. FIX3-LOG multiset total typo: "Total 25,714 chars" should be 27,014 (its own per-page numbers sum to 27,014; my independent count confirms 27,014). Log typo only; the edition is unaffected.
5. Two render-lock dirs exist (`tools/render.lock.d/` and `production/.render-lock/`); the fix agent used the latter, I used the former. Both were empty and free; no collision occurred. Worth aligning on one dir for the next fix.
6. `WEEKLY-KIT.md` still lists pre-fix PDF/text.md sizes + SHAs and describes the print PDF as FAT 54 MB; it is now the slimmed 585,111 B file (known stale measurement per rounds 3/4, not a defect).
7. Sibling scope (for the coordinator): old dates still in core-ko and 6 sibling ko editions (ko-en, ko-es, ko-it, ko-ja, ko-nl, ko-pt); already fixed in ko-fr, ko-ru, ko-zh-cn, ko-zh-tw. This proofread touched none of them.

## Scratch / evidence files

- `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ko-de-fix3-dec11/`
  — `freeze-baseline-fix3.log`, `freeze-base-fix3/`, `freeze-diff-fix3.json` (+ `.log`), `run-fix3.log`, `repro-fix3/`, `registry-ed-fix3.json`, `registry-core-fix3.json`, `dump_reg_fix3.py`, `three_way_fix3.py`, `three-way-fix3.log`, `keyinarticle_fix3.py`, `keyinarticle-fix3.log`, `p8-extract-fix3.json` (+ `.log`), `p8-compare-fix3.json` (+ `.log`), `occlusion-fix3.json` (+ `.log`), `occlusion-selftest-fix3.log`, `boxtitle-fix3.log`, `spill-fix3.log` (+ `spill-fix3/`), `fontmin-fix3.log`, `p8baseline-fix3.log`, `multiset-fix3.log`, `modelcount-fix3.log`, `linescan-fix3.log`, `render-diff-fix3.log`, `rd/`, `eye/` (200-dpi renders + side-by-side comparisons), `published-web.pdf`, `published.text.md`, `check_core-fix3.log`, `check_gloss-fix3.log`, `line-scan`/`fontmin`/`p8base`/`multiset`/`render_diff`/`eye_build` scripts.

**Verdict: FINAL — 0 issues.**
