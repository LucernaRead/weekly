# Independent proofread — round 2 — 2026-w51-en-zh-tw

- **Edition:** 2026-w51-en-zh-tw (English target text, Traditional Chinese reader explanations), Lucerna Weekly VOL.8, issue 14–20 December 2026.
- **Proofreader:** independent (fresh agent, round 2 per SOP §8 rule 4). I did NOT build or fix this edition. The builder's self-proofread (`proofread-round1.md`), the round-1-independent FINAL, and the cascade fix agent's self-check (`proofread-cascade-selfcheck.md`) were read but **not trusted** — every item below was re-verified independently on the rendered product (sources, SVGs, cards, both PDFs, text export), not just on sources.
- **Date of proofread:** 2026-12-08.
- **Scope:** full SOP §8 round + the cascade scope (E1–E4 fixes verbatim, nothing else changed) + the nine task items (P8 true baseline; keydiff=[150]; D2 watch; Traditional leakage; checks.py literals; full gates re-run; fresh date checks; all 8 cards viewed; reader-facing surface).
- **Scratch:** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-r2-en-zh-tw/` (run logs, freeze diffs, p8 extracts/compares, D2 crops, occlusion/checks/boxtitle/spill logs, card views and crops).
- **Comparison baselines:** core-en build 7 (LIVE core, regenerated from current sources) and sibling 2026-w51-en-zh-cn.

## 1. Product identity — SHAs measured on disk (not trusted from the KIT)

| Product | Size | SHA-256 (measured) | Matches KIT/FIX-LOG claim |
|---|---|---|---|
| `The-Lucerna-VOL8-en-zh-tw.pdf` (print, fat per W51 pattern — see §10) | 17,518,496 B | `fa7cfe3cbbfc77da16fbf42063283d941e7b8f3e3171df8a6a7fc2b12ae4d1be` | yes |
| `The-Lucerna-VOL8-en-zh-tw.web.pdf` (web) | 2,127,148 B | `22dad1fb10c6a3278bf39b137b3705262233dd22405232aebea83b275e1e9467` | yes |
| `2026-w51-en-zh-tw.text.md` | 50,457 B | `4f2a3c74f53064347761eb4126a3178a77e88911d21ade407b75f95b84dd90e6` | yes |
| `ABSTRACT.txt` | 338 B | `8c929b66769c69647c30b563e157fe1a89b777d251d26d27d147948d993d0ef9` | yes (unchanged by cascade) |

Both PDFs are 8 pages. ABSTRACT.txt is a single line (0 newlines), contains 0 ASCII `"`, uses practice framing ("150 道以本週話題為素材的練習"), names the real topics (曼城 114 項指控裁決、叢林決賽、SPOTY 年度體壇人物、舞動奇蹟決賽、灰燼杯第三場測試賽、英國央行利率決議、聖誕冠軍單曲 75 週年), and contains `150` and `VOL.8`. It carries no film dates and no "three days" wording — the no-change claim is verified (see §2).

## 2. The four fixes E1–E4 — verified in sources, text export, SVG nodes, and both PDF layers

Each fixed line was checked byte-identical (`cmp`) against core build 7. All six changed source lines match, except content7.py:69, which differs from core ONLY in the explanation-layer `instr="填空"` (core: `instr="Fill in"`); the Q102 stem itself is byte-identical.

| Fix | .py source | .text.md | Print layer | Web layer | SVG nodes | Card |
|---|---|---|---|---|---|---|
| E1 lede "open two days apart" | content34.py:17 ✓ | :335 ✓ | ✓ fragment | ✓ | p3 ✓ | P3 ✓ |
| E1 closing "Two films, two days" | content34.py:17 ✓ | :335 ✓ | ✓ | ✓ | p3 ✓ | P3 ✓ |
| E1 golden sentence | content7.py:52 ✓ | :845 ✓ | ✓ | ✓ | p7 ✓ | P7 ✓ |
| E1 Q102 stem | content7.py:69 ✓ | :877 ✓ | ✓ | ✓ | p7 ✓ | P7 ✓ |
| E2 full sentence (incl. "already") | content34.py:106 ✓ | :451 ✓ | ✓ fragments (column interleave) | ✓ | p4 ✓ whole sentence in nodes | P4 ✓ |
| E3 daylight / red ball | content34.py:117 ✓ | :469 ✓ | ✓ | ✓ | p4 ✓ | P4 ✓ |
| E4 "more than double" | content56.py:17 ✓ | :563 ✓ | ✓ | ✓ | p5 ✓ | P5 ✓ |

Old wordings are **0×** in all `.py` + `.text.md` + print/web raw AND `-layout` text layers + all 8 SVGs: "three days", "under lights", "evening session", "That is double the", "comes in, and Mark Wood".

- **E2 in pdftotext:** the raw layer reads 0× for "Gus Atkinson" as a contiguous string because the sentence is split across two SVG text nodes ("change: Josh Tongue comes in for Gus" / "Atkinson. Mark Wood is already out") and pdftotext interleaves columns. Verified whole in the P4 SVG text nodes (joined-node match) and read in full on the P4 card — not a defect.
- **Nothing else changed:** `.text.md` diff vs pre-fix is exactly 6 lines (the four fixes). SVG `sha256sum -c` vs pre-fix: p1/p2/p6/p8 OK (byte-identical), only p3/p4/p5/p7 changed. Current SVGs are hash-identical to the cascade's `svg-post-final.sha` (all 8). Registry re-dumped by me: 150 entries, 0 differ vs the cascade registry and vs the builder registry; Q102 key `films` unchanged.
- **Date arithmetic (checked myself with `date -d`, Europe/London):** Dec 16 Wed, Dec 18 Fri, Dec 15 Tue — all match the paper; Dec 16 → Dec 18 is two days apart, so E1 is factually correct.

## 3. Gates re-run (all measured by me, 2026-12-08)

- **run.py** (scratch copy only, never in the edition dir): rc=0, zero warnings, TOTAL 150, MODEL 99 words. Flow ends identical to the build (P3-main 1665, P4-main 1345, P5-main 1345, P7-main 1787, P8-keys 2571/2560). Re-run SVGs are byte-identical to the edition SVGs (8/8). **No re-render was needed, so no render lock was taken.**
- **freeze.py baseline** (core build 7 self-reproduction): 8/8 byte-identical; core integrity intact (shipped core SVGs unchanged by the run).
- **freeze.py diff** core build 7 vs edition: TOTAL added CJK 1,701 (per page 138/164/129/118/122/132/310/588), added Latin strings 185. My own adjudication run (`adjudicate_r2.py`, same logic as the builder's adjudicator but pointed at MY freeze-diff.json and the map): **UNEXPLAINED ADDED: 0, UNEXPLAINED REMOVED: 0, added CJK chars not in any map new side: []**. The diff pages are also byte-equal (excluding paths/runtime) to the builder's build-2 freeze-diff.json — the cascade restored exactly the build-2 freeze state. Every difference is explanation-layer translation. (The `--strict-cjk` "added CJK must be empty" rule applies to zh/ja TARGET editions; here the target is English and the reader explanation layer is legitimately Chinese.)
- **p8.py** (with `--total 150`): extract noted set 100/150, byte-identical log to the cascade's; compare vs core **EXTRA_ONLY, missing=[], extra 26** `[1, 3, 4, 5, 7, 11, 12, 13, 14, 15, 19, 21, 31, 32, 33, 38, 41, 47, 49, 50, 52, 54, 64, 69, 89, 102]`, **keydiff=[150]** — identical to the pre-cascade baseline (see §4 for adjudication).
- **P8 true baseline (task item):** measured myself on the rendered P8 SVG `<text y>` (NOT the flow cursor): last answer-key baseline **y=2558.78**, last ink row 2561, footer rule y=2596, footer text baseline 2624 — **37.2 px clear**. Identical to the round-1-independent measurement and to the cascade claim. The flow cursor P8-keys 2571/2560 is the cursor, NOT the acceptance measure. No defect.
- **occlusion_audit.py:** 0 flags; selftest OK (all 6 planted classes fired). Log identical to the cascade's except a trailing slash in the path echo.
- **checks.py** (cascade scratch copy, read first — expectations verified sound, incl. the corrected "two days" golden sentence): **PASS** — 8 golden sentences 2× each, badge 1, footer 8, forbidden `2026-w51`/`W51`/`TODO` 0, TO-FILL 6 = core 6, `cover` 2 = core 2, page lines 1 each (PAGELINE 1–8).
- **boxtitle_check.py:** 22 titles, 236 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal. Log identical to the cascade's.
- **spill_sweep.py:** 36 boxes, 161 candidates, 0 SPILL, 161 OBSERVE. Log identical to the cascade's.
- **pdftotext print vs web:** byte-identical (46,512 B raw; 100,250 B `-layout`). Web PDF carries a real text layer.
- **Three-way key check (my own run, my own registry + print.txt):** (a) registry vs core 149/150 — only Q150 (translated writing label); (b) pdftotext parse 142/150 with missing `[1, 11, 28, 46, 64, 82, 100, 112]` — **proven a parse artifact by me**: the identical parse of the CORE print PDF gives the same 142/150 and the same missing list (page-separator and footer lines interleave in pdftotext reading order); the 9 apparent mismatches are all separator/footer interleavings plus Q150's translated label; (c) key-in-article: 150 checked, 0 missing. **SVG-level keys vs registry: 150/150 present in the P8 SVG (my own whitespace-insensitive check).**
- **D2 watch (task item):** my own re-scan with the v2 script: 330 Latin↔CJK junctions; 30 read 0px, 9 read 1px, 60 read 2px — identical distribution to round-1-independent and to the cascade re-run. I viewed **all 39 tight crops** in the contact sheet: every junction shows distinct, non-touching glyphs (dark-green level/kicker bands, TO-FILL brackets, P8 notes, NEXT WEEK). My own cluster-gap re-measurement flagged 8 junctions at 0px (2 band artifacts + 6 P8-note junctions); I re-cropped the 5 P8-note junctions at 6× and viewed each: "115項", "SPOTY獲獎者", "65位", "SPOTY入圍", "City用" — all show a clear visible gap between the Latin and CJK glyphs. The 0px readings are antialiasing-edge artifacts at 1× render scale, not touching glyphs. **0 defects.** Only differences vs the build's scan are the P4 re-wrap shifts (TO-FILL T4 junction y=1427.2 → 1463.7; "讀第|4" y=1138.4 → 1168.5; one extra gap=2 left-bracket row for the same T4 box) — same as the cascade reported.

## 4. keydiff=[150] adjudication — VERIFIED, not a defect

- Q150's registry "key" is the writing exercise's explanation-layer label, which MUST be translated: the translated label `開放題——見寫作框；範文在框內` is present and correct (`text.md:1343`), and the printed P8 key matches the translated registry key (`150. 開放題——見寫作框；範文在框內 (按內容要點評分)`).
- keydiff contains only 150; confirmed by my own p8 compare run.
- The p8 compare extra 26 (incl. [38, 41] match-set lefts) is the expected explanation-layer extra set, not a missing-key defect: missing=[].

## 5. Full text read — all 1,343 lines of `2026-w51-en-zh-tw.text.md`

Read in full by me (not delegated to round 1). All 150 answer keys re-checked against stems; match-set lefts verified (P2 break up c / market d / solstice a / frost b — confirmed against content12.py `match_set`, 4 terms × 4 definitions, keys c/d/a/b; P3 blockbuster b / preview a / race d / catchphrase c; P4 urn c / draw a / aggregate b / rival d; P5 ban c / account b / comply d / treble a; P8-F verdict c / breach a / draw d / urn b).

- Q71 key `accounts` unchanged; Q80 key `Young people are going online.` (no "still"); headline `THREE FINALS, TWELVE DAYS` (jungle Dec 7, SPOTY Dec 13, Strictly Dec 19 — 12-day span); TO-FILL T1–T6 present, boxed, unfilled, verbatim from core; P2 weather box verbatim; F-MAIL editor's example + disclosure carried over, no reader letter invented.
- Spot-checked facts already fresh-verified by round-1-independent (Dec 7 sources) and unchanged by the cascade: Man City verdict figures, film dates, Ashes team news (now fixed per E2), Meta 1,536,000 = 1,059,000 + 477,000, darts, Woolworths/BoE/energy figures, Buffett, NEXT WEEK Harry Potter Christmas Day. The cascade changed no facts beyond E1–E4, and E1–E4 are all verified correct above. No new fact-checking was needed beyond the date arithmetic in §2.
- No spelling, grammar, punctuation, truncation, or numbering defects found. Exercise numbering is continuous 1–150; by page 10/17/18/18/18/18/12/39; A2 58 / B1 68 / B2 24.

## 6. Traditional Chinese correctness — VERIFIED

- Scan of `text.md`, `ABSTRACT.txt` and all 8 SVGs against Simplified-only characters: CLEAN (0 hits).
- Taiwan standard forms verified present: 為 9, 裡 4, 想像 2, 洩露 4, 隱秘 1, 統計週 1, 平台 1, 拿著 1 in text.md; 裏/爲 0 everywhere.
- All explanations, glosses, instructions, notes, and answers notes are in Traditional Chinese; English target content is byte-identical to core except the explanation layer.

## 7. Card visual review — all 8 cards viewed at 50% + targeted 2× crops

No overflow, overlap, wrong image, watermark, caption mismatch, or orphan line on any card.

- **P1:** masthead/kicker/learners' line, badge `英語正文　繁體中文講解 — 為中文讀者編寫的版本`, TO-FILL T1/T2, gloss, TRY IT NOW, SEARCHES, IN THIS ISSUE, WORD OF THE WEEK, Wembley photo with correct caption, THREE FINALS TWELVE DAYS, IN BRIEF, LIGHTNING QUIZ, footer 第1頁.
- **P2:** gloss box 譯註｜, AND YOU?, SAY IT band, exercises A–D, Mill Stream photo with correct caption, footer 第2頁. Match set 24–27 complete with definitions a–d.
- **P3:** TO-FILL T3, COMING SOON, gloss, Rialto photo with correct caption, THE CINEMA, FIVE SENTENCES, footer 第3頁. Lede reads "open two days apart" and closing "Two films, two days — and one very busy cinema." in full (2× crop viewed).
- **P4:** TO-FILL T4/T5, Ashes urn collage with correct caption, MATCHWEEK 16, ONE SCREEN TWO SCREENS, footer 第4頁. E2 sentence reads in full ("Josh Tongue comes in for Gus Atkinson. Mark Wood is already out of the rest of the series with a knee injury."), WHY ADELAIDE? box reads in full ("played in daylight, with a red ball — and the first session, in the Adelaide heat, is the hardest time to bat."), both fit inside their columns (2× crop viewed).
- **P5:** Ally Pally photo with correct caption (the tiny `CE.` sliver at the photo's bottom-left edge is the known negligible core note — part of the PD source photo, unchanged), THE BAN IN NUMBERS, SPEAK UP, THE TREBLE, AFTER THE DARTS, footer 第5頁. "That is more than double the 750,000 it reported at the end of June." reads in full (2× crop viewed).
- **P6:** TO-FILL T6, READ THE CHART, side boxes, 提示 ×2, footer 第6頁.
- **P7:** six gloss boxes with 譯註｜, 8 golden sentences with attributions (all whole in the middle column), drills 100–107, error clinic 108–111, Johnson portrait with correct caption, TOOLBOX, READERS' CORNER (Traditional rollover wording), example letter + disclosure, NEXT WEEK VOL.9, footer 第7頁. **The 8th golden sentence "The race is open — and the songs are already playing." + attribution "—— From page 3 of this issue." are whole in the middle column (quote y=2349.30, attribution y=2437.04, x=538.5), followed by THE DRILLS — the en-family P7 orphan defect is ABSENT here (2× crop viewed).** Golden sentence "Two films, two days — and one very busy cinema." and Q102 "“Two ___, two days — and one very busy cinema.”" both read in full (2× crops viewed).
- **P8:** cloze A, MC B, reading C, sentences D, paraphrase E, words F, dialogue G, writing H, MODEL text, Reading Room photo with correct caption, ANSWERS block with `— 第N頁 —` separators, last key line 150 clear of footer, footer 第8頁. Q80 "Young people are going online." — no "still" (2× footer crop viewed).

## 8. Reader-facing surface

- No internal labels/codes/week numbers in the rendered pages: checks.py forbidden `2026-w51`/`W51`/`TODO` 0 in all SVGs. (The `.text.md` export header line 3 carries the slug `2026-w51-en-zh-tw` — the established export format, identical in the core and the en-zh-cn sibling; it is not rendered page content. The `cover` ×2 hits in text.md are core-inherited article/key words — "£100 covers" and "97. covers (cover → covers)" — not a cover-block reference.)
- Title: the insert-time frontmatter title template is `VOL.{VOL} · {TARGET_NAME} text · {NATIVE_NAME} explanations` (no masthead name); the excerpt is inherited from the en-target sibling at insert time (English, target language, shared across the target's natives) per `tools/insert.py`. Both are insert-time derivations, not production artifacts of this edition; the templates check out.
- Explanations fully in Traditional Chinese (reader native) — see §6.
- 8 pages; 150 exercises; pairing badge visible on P1 (checks.py badge 1, seen on the card).

## 9. KIT §3 staleness note

KIT §3 SHAs were refreshed post-cascade and match the SHAs I measured on disk (§1) — no staleness in this KIT. Authority for this verdict is my own disk measurements, not the KIT's recorded values.

## 10. Notes / non-defects

- **Fat print PDF (17,518,496 B) is NOT a defect.** Per the brief and the uniform W51 pattern, the print PDF ships the fat `render.py` output (core build 7 and every published en-* cascade ship fat); slimming is an insert-time step. Web PDF is 2,127,148 B (< 7 MB) with a real text layer.
- **Housekeeping:** my `dump_reg.py` run overwrote the builder's scratch registry (`scratch-fanout-en-zh-tw-dec07/registry.json` — hardcoded output path in that script) with a fresh dump from the same sources; I verified all three registries (mine, builder's, cascade's) are identical (0 differ), so no content was lost. Future runs should use my `dump_reg_r2.py` (writes to my own scratch).
- No render lock was taken (no re-render needed — re-run SVGs byte-identical to the edition SVGs). No commit, no push, no change to the core, no change to `index.json` or `issues/`, no other edition touched.

## Issues found

None. Zero issues.

**Verdict: FINAL — 0 issues.**
