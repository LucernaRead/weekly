**Verdict: FINAL — 0 issues.**

# Independent Proofread — Round 3 (correction proofread) — 2026-w51-en-ja (target=en, native=ja)

**Proofreader:** independent (fresh agent, no part in building this edition or in the FIX2/FIX3 corrections). **Date:** 2026-12-10. **Method:** full SOP §8 round on the rendered product after FIX2 (font SC→JP) and FIX3 (kinsoku pull-down). Nothing in the fix agents' logs was taken as evidence: SHAs re-measured on disk; kinsoku re-scanned with my own scanner written from JIS X 4051 classes; fonts re-checked with `pdffonts`; Simplified re-scanned with OpenCC; all gates re-run myself; the full 1,343-line `.text.md` read from scratch; all 150 answers re-verified against stems; dates/weekdays re-checked with `date -d` (Europe/London); load-bearing facts re-verified against fresh web sources; all 8 cards viewed, plus 2× zoomed crops of the 4 kinsoku spots.

**Scratch / gate logs:** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-en-ja-r3-dec09/` (`kinsoku_r3.py`, `kinsoku_r3.log`, `kinsoku_lines_r3.tsv`, `simplified_r3.log`, `answers_r3.log`, `answers_key_r3.log`, `freeze_diff_r3.log/json`, `freeze_audit_r3.log`, `textdiff_core_r3.txt`, `p8_extract_r3.log/json`, `p8_compare_r3.log/json`, `occlusion_selftest_r3.log`, `occlusion_r3.log/json`, `occlusion_core_r3.json`, `boxtitle_r3.log`, `spill_r3.log`, `style_r3.log`, `edge_r3.log`, `print.txt`, `web.txt`, `print_layout.txt`, `web_layout.txt`, `gloss_r3.log`, `p8_measure_r3.log`, `p8_measure2_r3.log`, `crop-spot{1,2,3,4}-*-2x.png`, `view-*.png`).

## 1. SHA / size verification (re-measured on disk)

| File | Size (B) | sha256 | Coordinator-verified value | Result |
|---|---|---|---|---|
| `2026-w51-en-ja.text.md` | 53,231 | `d0c7c25188ca13086ab3546f75d53db883c6a9aefcc28900e75227df5e47b86b` | match | ✓ |
| `The-Lucerna-VOL8-en-ja.pdf` (print, slimmed) | 597,454 | `c4b3c6b6471c6614b600782b9418c576daddab3e536e29a5ba95227806b78399` | match | ✓ |
| `The-Lucerna-VOL8-en-ja.web.pdf` (web, slimmed) | 812,687 | `0a12ae418b346e88a9adf483a47b200da5e367375dcaa1bace496d6abd2a4b13` | match | ✓ |
| `ABSTRACT.txt` | 441 | `e730b0d9a4159afade6792c60423dcba19fd324049ebecd0d03e476d67034b15` | match | ✓ |

SVG hashes re-measured: p1 `0e912dbb…`, p2 `87930d04…`, p3 `e6e9ba71…`, p4 `754d944e…`, p5 `60b3986e…`, p6 `fdc851ca…`, p7 `fc189e92…`, p8 `79cf0ce8…` — all match the FIX3 log; p2/p3/p4/p7/p8 unchanged from the pre-fix build, only p1/p5/p6 changed, and only at the 4 flagged lines.

## 2. FIX2 (font SC→JP) — verified independently

- `pdffonts` print PDF: 4 merged CJKjp subsets (NotoSansCJKjp Regular/Bold, NotoSerifCJKjp Regular/Bold), **0 CJKsc**.
- `pdffonts` web PDF: 19 CJKJP subsets, **0 CJKSC**.
- All 8 shipped SVGs: 50 `font-family="Noto Serif CJK JP"` + 376 `font-family="Noto Sans CJK JP"` refs, **0 SC**.
- `svglib.py`: `_jp_index` in use (`_IDX = {p: _jp_index(p) …}`), no `_sc_index` remaining.

## 3. FIX3 (kinsoku) — verified independently

**My own scanner** (`kinsoku_r3.py`, sets written from JIS X 4051, not copied from any fix script): reconstructs visual lines from SVG text runs (group by y, split on large x-gaps for separate columns/boxes). Result: **1,408 visual lines, 0 flags** — no line starts with a closing-class character, no line ends with an opening bracket/quote. A second all-lines pass (including Latin-only lines, ASCII apostrophe/quote excluded) also gives **0 flags**.

Adjudicated non-flags (all inspected, none are violations): em-dash line starts are English dialogue dashes ("— and the lights are on every evening.") and P8 answer-block separators ("— 1 ページ—92. B …"), not Japanese text; P3 "and the bookmakers'" ends with a Latin possessive apostrophe, not a Japanese closing quote.

**The 4 spots, confirmed textually (SVG runs) and visually (2× card crops):**

| # | Spot | New lines at the same coordinates | Visual |
|---|---|---|---|
| 1 | P1 y=1452.77 | `be filled in here before printing.` (ends `.`); y=1480.44 `` whole on its own line | ✓ crop-spot1: 【 pair intact, no stranded bracket |
| 2 | P5 y=1020.79 | y=991.06 `account = ウェブサイトのあなたのペー`; y=1020.79 `ジ；to comply = 規則に従うこと。` (starts with ジ, ； mid-line) | ✓ crop-spot2 |
| 3 | P6 y=675.62 | y=645.90 `6ページの記事を読んで、答えを選びましょ`; y=675.62 `う。` (。 closes う) | ✓ crop-spot3 |
| 4 | P6 y=880.63 | y=850.91 `注：名前は数字です——誰かに盗まれるまで`; y=880.63 `は。` (。 closes は) | ✓ crop-spot4 |

**No source strings rewritten:** `.text.md` is byte-identical to the pre-fix backup (`cmp` clean); `ABSTRACT.txt` byte-identical; `svglib.py` diff vs the pre-fix backup is exactly 3 hunks, all inside the kinsoku sets + `wrap()` pull-down (lines 201–278) — the only removed lines are the old docstring and the old `lines.append(cur.rstrip())`. All 4 spots kept the same line count, so no knock-on geometry (occlusion audit 0 flags corroborates).

## 4. Simplified-residue re-scan (my own, OpenCC)

Rendered layer (8 SVGs + `.text.md` + `ABSTRACT.txt`): characters that are s2t-changing AND not encodable in EUC-JP: **0 chars, 0 occurrences**. Build sources: 1 hit — `帯` U+5E26 in `svglib.py:96`'s code comment ("不用思源宋体自带的拉丁字形排西文"), never rendered, pre-existing template text (same disclosure as FIX2). Not a defect.

## 5. Gates re-run (myself, scratch)

| Gate | Result (re-measured) | Fix claim |
|---|---|---|
| `pdftotext` print vs web | **byte-identical, 47,816 B** each; `-layout` also byte-identical, 101,545 B each | match |
| `p8.py extract` | noted set **76/150** | match |
| `p8.py compare` vs core | rc=0, **EXTRA_ONLY**, `missing=[]`, `extra=[38, 41]`, `keydiff=[]` | match |
| `freeze.py diff` (core-en vs edition) | rc=0; TOTAL added CJK **2,095** (per-page 182/258/183/182/192/197/458/443), added Latin **142** | match |
| `occlusion_audit.py --selftest` | OK, all 6 planted classes fired, clean controls silent | match |
| `occlusion_audit.py svg/` (edition) | rc=0, **0 flags**; core also 0 flags | match |
| `boxtitle_check.py` | 22 titles, 240 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal** | match |
| `spill_sweep.py` | 36 boxes, 160 candidates, **0 SPILL**, 160 OBSERVE (candidates, not defects) | match |
| `style_check.py` | rc=0; min fonts 11.62/11.62/11.62/11.62/11.62/12.75/11.62/11.25 pt; **badges 121** (A2 40 / B1 57 / B2 24), **0 mismatches**, Latin-only; paper #fbfaf6 present; VOL.4/5 counts 0 | match |
| `pdf_edge_scan.py` | 8 pages, **0 TOUCH, 0 NEAR** | match |

**Freeze diff audited string by string** (my own review of `freeze_diff_r3.json` plus a full `diff` of edition vs core `.text.md`, 814 lines, read in full): every changed line is explanation layer only — furniture translations, gloss translations (headword unchanged, definition in Japanese), instruction translations, answer-note translations. **No article paragraph, stem, option, or key changed.** The only English-content differences vs core build 7 are the four cascade fixes (E1–E4), which match core build 7 verbatim.

## 6. Full-text read (1,343 lines) — facts, language, keys

- **Dates/weekdays** re-checked with `date -d` (Europe/London): Dec 1 Tue, Dec 4 Fri, Dec 5 Sat, Dec 6 Sun, Dec 7 Mon, Dec 10 Thu, Dec 11 Fri, Dec 12 Sat, Dec 13 Sun, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 21 Mon, Dec 24 Thu, Dec 25 Fri, Jan 1 2027 Fri, Jan 3 Sun, Jan 4 Mon, Jan 5 Tue, Jan 6 Wed — **all match**, including the P8 cloze chain (Dec 7 Mon → Dec 8 Tue → Dec 9 Wed → Dec 11 Fri → Dec 12 Sat → Dec 13 Sun) and "THREE FINALS, TWELVE DAYS" (Dec 7 → Dec 19 = 12 days). "Four days after the solstice" Dec 21 → Dec 25 correct; Strictly Christmas special "six days later" Dec 19 → Dec 25 correct.
- **Facts re-verified against fresh web sources (my own searches, not reliance on prior rounds):** City verdict 958 pages, published Sun Dec 6, guilty 114 of 115, nine seasons 2009–2018, £830.69m Abu Dhabi sponsorship, Khaldoon/Soriano/Pearce findings, Mansour cleared, appeal lodged Oct 1, "clear material errors"/"unsafe" quotes, decision expected 2027; Ireland women 2–0 Poland (3–0 agg), Sat Dec 5, Aviva, 2027 World Cup in Brazil; Euro 2028 draw Sun Dec 6 Belfast, Group B with Spain/France loser + North Macedonia + Armenia; Alex Dunne F2 champion Dec 6 Abu Dhabi, rival Tsolov crashed on lap 1 (Turn 1, Boya contact), first Irish F2 champion; Ciara Mageean died Nov 1, aged 34, European 1500m champion; Meta Dec 6 update — 1,536,000 accounts (1,059,000 Instagram + 477,000 Facebook), "more than 750,000" in the August update, accounts not children, ban anniversary Dec 10; Woolworths breach disclosed Fri Dec 4, ~14m records, fields as listed, no cards/bank/passwords/govt ID, NZ unaffected, app/website restricted, dark-web seller 10.3m records, sample published Dec 7 unverified; I'm a Celebrity final Mon Dec 7, Rooney winner, Burrows 2nd, Francis 3rd, no cash prize; Tongue in for Atkinson, third Test Dec 17 Adelaide, Wood already out (left knee); Adelaide third Test Dec 17–21, first ball 10am, daylight, red Kookaburra (only third time since 2015); Strictly final Sat Dec 19 6:30pm BBC One, semi-final Sat Dec 12, Christmas special Fri Dec 25 5:20pm, hosts Emma Willis/Josh Widdicombe/Johannes Radebe, judges Ballas/Revel Horwood/Mabuse/Du Beke; Avengers UK Wed Dec 16, Dune Fri Dec 18, Dune previews Tue Dec 15 ("two days apart" ✓); Christmas Number One 75th, counting week Dec 18–24 11:59pm, reveal Dec 25 1–3pm BBC Radio 1, first Christmas Day reveal since 2020, Wham! 2023+2024, Kylie Minogue won 2025 ("XMAS"), Olivia Rodrigo "take me home (4 christmas)".
- **Arithmetic re-checked:** 1,059,000 + 477,000 = 1,536,000 ✓; 1,536,000 / 750,000 = 2.048 ✓ ("more than double"); £2,166 − £1,723 = £443 ✓; £2,166/£1,723 = 25.7%, stated as 26% (rounding, consistent with the chart — see Notes); treble 20 = 60, 3 × 60 = 180 ✓; 64 of 65 ✓.
- **All 150 answers re-verified against stems** (my own parse of the answer appendix vs the exercises): keys identical to core-en 150/150, levels identical 150/150. Matching sets verified letter by letter (P2-D 24c/25d/26a/27b, P3-C 38b/39a/40d/41c, P4-C 56c/57a/58b/59d, P5-C 74c/75b/76d/77a, P8-F 141c/142a/143d/144b). All MC keys check against their articles; cloze 112–119 check against the weekday chain; dialogue 145–149 check (Wednesday opening day, start, 3D, popcorn, tonight); rewrites check (will-forms, past forms, present continuous, passive, conditional). Printed P8 answers block: all 150 numbers present, printed keys match the registry (the one apparent diff, Q147 "3D" vs my extractor's "3", is the extractor splitting "3D" — the printed key 3D is correct).
- **Golden sentences (P7):** all 8 match their article sentences verbatim; drills 100–107 match in order; error-clinic keys correct (verdict→is, City→were, records→were, If England won→would).
- **Japanese layer:** every gloss headword verified mechanically to appear in the English text (25 headwords, 0 missing); all Japanese notes/instructions/answer-notes read — correct Japanese, consistent with stems/articles; no wrong-language strings; no facts beyond the core (the Japanese layer translates, it does not add). Readers' Corner carries the editor's example plus the disclosure that no real letter arrived, with the VOL.9 promise — no invented reader letter.
- **No international politics;** EN avoids US news (all stories UK/Australia domestic, sport, culture, finance).
- **Reader-facing hygiene:** print-text scan clean — no `2026-w51`, `en-ja`, `W51`, `proofread`; `cover` only as the ordinary verb "covers" (Citizens Advice sentence, 2×). Title "City Guilty on 114 Charges" (27 chars ≤ 56) contains no masthead name. ABSTRACT is Japanese, practice-framed, week dates 2026-12-14–20 correct, carries the fixed E1 wording "2本の大作映画が2日間で公開".
- **TO-FILL ×6 verbatim, boxed, unfilled** (T1 jungle, T2 SPOTY, T3 Strictly, T4 Ashes result, T5 Matchweek 16, T6 Bank decision) — present in SVG, cards, and both PDF text layers, nothing filled in, no result invented.
- **P8 extras [38, 41]** — re-verified as adjudicated acceptance: edition prints "38. b (大ヒット作 b)" and "41. c (決めぜりふ c)"; both are ≤12-char Japanese match-set lefts, the W50 pattern; `p8.py compare` EXTRA_ONLY, `missing=[]`, `keydiff=[]`.
- **P8 measurements (my own):** max non-footer text baseline y=2558.78 (footer rule 2596, 37.2 px clear); P8 min font 11.25 pt; MODEL text 99 words (101 whitespace tokens − 2 standalone em-dashes), within the 80–100-word brief.

## 7. Visual review — all 8 cards viewed (`cards/*.png`, 1950×2700, plus 2× crops of the 4 kinsoku spots)

P1 front: masthead/kicker clean; T1/T2 boxes boxed and unfilled; LIGHTNING QUIZ fits above the footer. P2 life: no overflow; SAY IT strip and exercises clean. P3 culture: "two days" twice in the lede, visible; T3 boxed and unfilled; no overflow. P4 sport: E2 sentence with "already" and the daylight E3 box visible; T4/T5 boxed and unfilled; no overflow. P5 youth: "more than double the 750,000" visible; the FIX3 spot-2 gloss reflows cleanly; no overflow. P6 deep: T6 boxed and unfilled; spot-3/spot-4 reflows clean; no overflow. P7 lang: golden sentences + attributions in-column (all 8 attributions at x=538.5 in the middle column, each directly under its motto); drills, error clinic, toolbox, Readers' Corner, NEXT WEEK all clean. P8 test: battery, MODEL box (99 words), and answers block fit with a clean footer gap; no overflow, overlap, cut-off, footer intrusion, or stray fragments on any page. Occlusion audit 0 flags corroborates the visual check.

## 8. Notes (not issues)

- P8's last baseline (2558.78) sits only 1.22 px inside the 2560 guide. It passes, and the rendered card shows a clean gap above the footer rule (37.2 px), but there is almost no spare room — worth knowing if P8 is ever re-laid, not a defect now. (Same note as round 2; unchanged by FIX3.)
- Energy-bill "up 26%": the exact ratio is 25.7% (£2,166/£1,723); 26% is the rounded figure used consistently in the article, the chart, and Q139 — not an error.
- Spill sweep's 160 OBSERVE entries are candidates, not defects (all are near-box texts, e.g. glosses and exercise stems beside their boxes); the tool verdict is 0 SPILL and the occlusion audit is 0 flags.
- `svglib.py:96` still carries `帯` in a code comment (pre-existing, never rendered); `svglib.py:114`/`:295` SC mentions are a factual comment / pre-existing probe string, not rendered text.
- P3/P4/P5/P6 column bottoms carry ordinary layout whitespace below the last exercise block — normal, not a defect.

## 9. Unresolved items

None.

**Verdict: FINAL — 0 issues.**
