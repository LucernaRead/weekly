# Independent proofread — round 3 — 2026-w51-en-zh-cn (2026-12-08)

- **Edition:** English target × Chinese (Simplified) reader, VOL.8, week 14–20 December 2026
- **Proofreader:** independent; did not build this edition, did not apply the E1–E4 cascade fix, did not do the builder's round 1 or the round-2 self-check
- **Scope:** full fresh round from scratch on the RENDERED product, per SOP §8 rule 4 — the round-1-independent FINAL predates the E1–E4 cascade fix, so this round re-proves the edition against LIVE core build 7. Builder claims (FIX-LOG.md, proofread-round2.md) were not taken on trust; every gate was re-run by me.
- **Method:** verified all four fixes verbatim in sources, text.md, ABSTRACT.txt and both PDF text layers; re-applied the builder's 162-entry translation map to core build-7 sources myself; adjudicated every freeze-diff string; re-ran freeze baseline/diff, p8 extract/compare, occlusion audit, boxtitle, spill, and a fresh three-way key check (registries re-dumped from current sources); measured the P8 baseline from the SVG; viewed all 8 rendered cards.

## Artifacts verified (SHAs measured by me on disk — authority is disk, not the KIT)

| File | Size | SHA-256 |
|---|---|---|
| `The-Lucerna-VOL8-en-zh-cn.pdf` (print, slim) | 601,904 B | `65add889b499d5ce1935cd5725804f428af44a286bf3e6b22436170d23dd4920` |
| `The-Lucerna-VOL8-en-zh-cn.web.pdf` (web) | 2,065,375 B | `1075035097f995e495f01bc981a34a4b38ada2bd1fbe597c4430a60400f6e965` |
| `2026-w51-en-zh-cn.text.md` | 50,455 B | `98eec0b02cc1cc82108261b95fcb86b8d2fa25d7e5f723f0aa93515cc6aef789` |
| `ABSTRACT.txt` | 331 B | `e24670b46cb34fb2e6cb12db5e1c8ebb182180f77c5144f372fd914a3b8dd566` |

All four match the claimed build-4 SHAs exactly. Live core build 7 on disk (verified against core FIX-LOG.md build-7 records): print 16,610,833 B sha256 `645b5fea1d0cd4eb00c561d55620e7798c8d6a0e8c8c4161a23402fc33927e5f`, web 1,837,355 B sha256 `a1b0a28cef727f529a6cd8bfd74ca8843c983eb2fc7668b5bddeb06ab7fd6382`. (The edition KIT's "Source" section still cites core build-4 SHAs `70037e1d…` / `9884573b…` — stale, known recurring pattern; not an issue, authority is the SHAs above.)

## 1. The four fixes — verified verbatim, byte-identical to core build 7 and to en-de

- **E1** — content34.py:17 lede `open two days apart` and closing `Two films, two days — and one very busy cinema.`; content7.py:52 golden sentence `Two films, two days — and one very busy cinema.`; content7.py:69 Q102 stem `“Two ___, two days — and one very busy cinema.”` (key `films` unchanged); ABSTRACT.txt `两部大片两天内上映`. All five sites read the new wording. Fixed lines byte-identical to core build 7 and to `2026-w51-en-de` (content7.py:69 differs only in the legitimate `instr`: `填空` vs `Fill in`/`Einsetzen`).
- **E2** — content34.py:106 reads in full: `England have made one change: Josh Tongue comes in for Gus Atkinson. Mark Wood is already out of the rest of the series with a knee injury.` Byte-identical to core build-7 line 106 and to en-de line 106. In the PDF text layers the sentence spans a column break (verified by fragments + SVG reading order + the single-line.text.md sentence at line 451); it reads in full on the P4 card.
- **E3** — content34.py:117 reads in full: `The third Test is played in daylight, with a red ball — and the first session, in the Adelaide heat, is the hardest time to bat.` Byte-identical to core build-7 line 117 and to en-de line 117. In the PDF text layers it wraps across lines 931–933 (raw) — `played in daylight, with a / red ball — and the first session, in the / Adelaide heat, is the hardest time to / bat.` — and reads in full in the WHY ADELAIDE? box on the P4 card.
- **E4** — content56.py:17 reads: `That is more than double the 750,000 it reported at the end of June.` Byte-identical to core build-7 line 17 and to en-de line 17. Reads in full on the P5 card.

New wording in both PDF text layers (raw and -layout): `two days apart` 1×, `Two films, two days` 2×, `Two ___, two days` 1×, `comes in for Gus` / `Atkinson` / `already out` 1× each, `played in daylight` 1× with `red ball` / `first session` / `Adelaide heat` 1× each (line-split), `more than double the 750,000` 1×.

## 2. Old wording sweep — 0× everywhere

`three days`, `under lights`, `evening session`, `That is double the 750,000`, `comes in, and Mark Wood`, `三天内上映`, `三天`: 0 occurrences in all content*.py + ABSTRACT.txt +.text.md + both PDF text layers (raw and -layout). No other content changed: the.text.md diff pre-fix → build 4 is exactly the 6 fix lines (verified from the fix scratch snapshots), and the freeze diff pre-fix → build 4 shows only p3/p4/p5/p7 changed with exactly the fix fragments + re-wraps.

## 3. Target identity — re-proven mechanically against LIVE core build 7

- **Map re-application (strongest check):** I applied the builder's 162-entry `map.json` to the LIVE core build-7 sources myself. All 162 entries applied with their exact expected counts — 0 count mismatches. The result reproduces the edition files byte for byte except for exactly the three documented hand fixes: F1 gloss prefix `Note: ` → `译注｜` (bslib4.py:197), F2 footer `Page {n} of {total}` → `第{n}版／共{total}版` (bslib4.py:68), F3 kicker spacing 18.3 → 19.8 (content12.py:18); dump_reg.py differs only in the scratch output path. No article, headline, stem, key, caption, box-body, TO-FILL, model-text, or P7 language-column string differs.
- **Freeze diff (core build 7 vs edition, my run):** total added CJK 1701 chars — identical to the round-1-independent count. I read all 244 removed strings: every one is an explanation-layer fragment (glosses, bridges, type names, `instr` values, furniture, Readers' Corner disclosure), a re-wrapped fragment of an unchanged sentence (e.g. P1 headline `A verdict ends the argument — or starts the appeal.` — same words in the edition, wrapped at a different point), or a re-wrapped P8 key line whose key is unchanged. No E-fix string (`three days`, `under lights`, `two days`, `daylight`, `Gus Atkinson`, `more than double`) appears in the diff at all — the fixed passages are now identical to core. The three apparently-missing strings I chased individually are all legitimate translations: `Three ways to say the date` → `说日期的三种方式` (P2 grey side label), the etvous writing prompt → Chinese (content12.py:201), the darts `Note:` bridge → `提示：…` (content56.py:84).
- **Aligned.text.md diff (core build 7 vs edition):** 203 removed / 205 added lines (the +2 are the export header lines), same counts as round 1. I scanned every removed line: the 12 lines over 100 chars are glosses, the etvous prompt, the Readers' Corner disclosure paras, and registry-note lines (Q111/134/136/150) whose keys are unchanged; all other removed lines are registry answer lines (keys + English notes), glosses, bridges, or furniture. Zero article paragraphs differ.
- **CJK containment:** all added CJK sits in changed (explanation) lines only; no Chinese inside target content.

## 4. Gates — all re-run by me with `tools/venv/bin/python`

- **freeze.py baseline** (edition sources reproduce shipped SVGs): **8/8 SVGs byte-identical** (p3 `77747ca8…`, p4 `dc922f6d…`, p5 `0a0b009e…`, p7 `c1e0012b…` — the four fix-changed SVGs; p1/p2/p6/p8 unchanged from pre-fix).
- **freeze.py diff** (core build 7 vs edition): adjudicated PASS — see §3.
- **p8.py extract** (edition): noted set **100/150**. **compare: EXTRA_ONLY, missing=[], extra 26, keydiff=[150]** — identical to the pre-fix baseline. The 26 extra noted items are the translated Chinese notes that fit the ≤12-char print rule (adjudicated acceptance per DECISION.md, same as W50).
- **occlusion_audit.py**: selftest OK (all 6 planted classes fired), **0 flags** — including the FOOTER rule and the fine-line-through-text check.
- **boxtitle_check.py**: 22 titles, 236 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal**.
- **spill_sweep.py**: 36 boxes, 161 candidates, **0 SPILL**, 161 OBSERVE.
- **pdftotext print vs web: byte-identical** (46,512 B raw; 100,250 B -layout). Web PDF carries a real text layer. Print PDF 601,904 B (< 7 MB); web PDF 2,065,375 B (< 7 MB).
- **run.py flow ends** (from my fresh registry re-dump in a scratch copy): identical to build 3 — P8-keys 2571/2560; TOTAL 150; MODEL 99 words; zero FLOW OVERFLOW / HEAD TOO WIDE warnings.
- **No fresh render was needed or performed:** freeze baseline 8/8 proves the shipped SVGs reproduce from the edited sources, and the 8 cards were re-rendered from those SVGs at 06:35–06:36 UTC (timestamps verified newer than the SVGs). I did not touch the render lock at any point.
- **Notes on brief items:** `tools/gates.py` is hardcoded to the W47 nl edition (paths, slug, VOL.4) and is not applicable to this edition — the gates above are the ones this edition's builders and proofreaders run. No tool named for "D2/D3 placement checks" exists in the W51 tooling; placement is covered by the occlusion audit + boxtitle + spill + P8 baseline measurement + card views in this report.

## 5. Keys — 150/150 exact (fresh three-way check, registries re-dumped from current sources)

- Registries re-dumped by me from the current edition sources and current core sources (scratch copies only): both 150 entries; by page 10/17/18/18/18/18/12/39; A2 58 / B1 68 / B2 24.
- (a) Registry vs core keys: **149/150** — only Q150, the translated `开放题——见写作框；范文在框内` label (same as W50; legitimate).
- (b) Registry vs P8-SVG printed keys (`p8.py compare`): **150/150 except Q150** (keydiff=[150]). The print-PDF text parser reports 142/150 — the known page-boundary gluing artifact: all 8 boundary keys (1, 11, 28, 46, 64, 82, 100, 112) verified present verbatim by direct check in the fresh print text; the other apparent mismatches are the same artifact (page separators / footer text interleaved in raw pdftotext order). Q42's key `Wham! were Number One in 2023 and 2024.` is present verbatim in the SVG joined text and reads correctly on the P8 card.
- (c) Key-in-article (all 完成句子 keys): **0 missing**. No registry entry contains any fixed string.
- **Hand re-derivation sample** (from articles, not the registry): Q49 `beat Poland 2–0` → C ✓; Q84 `Markets: about 75% chance of a rise` → C ✓; Q1/Q7 `On Sunday, December 6, the Premier League published the full verdict` → Sunday / C ✓; Q80 `Young people are going online.` (no "still") ✓. Q102 key `films` unchanged ✓.

## 6. P8 true baseline — 37.2 px clear (measured from the SVG, not the flow cursor)

Last answer-key baseline y=**2558.78** (Q150's wrapped note tail, `口头禅` / `第三人称单数`); footer hline y=**2596** — **37.22 px clear**. The `flow ends y=2571` figure is the flow-box bottom, 11 over the 2560 guideline but 25 above the footer line; the lowest answer ink ends ~2563. By eye on the P8 card the last key line `150. 开放题——见写作框；范文在框内 (按内容要点评分）` is fully visible with a clean gap to the footer rule. Identical to the round-1-independent measurement (2558.8). Not a defect — same judgment as round 1.

## 7. P7 — clean, en-family orphan defect ABSENT

8th golden sentence `“The race is open — and the songs are already playing.”` whole in the middle column (x=538.5, lines y=2349.30 / 2382.67), attribution `—— From page 3 of this issue.` directly below (y=2437.04), `THE DRILLS` below that (y=2493.64) — identical pre/post fix. Golden sentence `“Two films, two days — and one very busy cinema.”` and Q102 `“Two ___, two days — and one very busy cinema.”` both read in full on the P7 card. No orphan, no spacing fix needed or applied.

## 8. Cards viewed — all 8

- **P1:** masthead, kicker spans correctly (F3 spacing verified by eye), pairing line `英语正文　简体中文讲解 — 为中文读者编写的版本`, TO-FILL T1/T2 intact, Wembley photo + caption correct, Word of the Week `A verdict ends the argument — or starts the appeal.` reads in full. No overflow, footer clean.
- **P2:** Mill Stream postcard + caption, `说日期的三种方式` label, AND YOU? box in Chinese, exercises clean. No overflow, footer clean.
- **P3:** `open two days apart` in the lede; closing `Two films, two days — and one very busy cinema.` intact; TO-FILL T3 intact; Rialto Theatre photo + caption correct. No overflow, footer clean.
- **P4:** E2 sentence reads in full (`…Josh Tongue comes in for Gus Atkinson. Mark Wood is already out of the rest of the series with a knee injury.`); WHY ADELAIDE? box reads in full and fits inside the box; TO-FILL T4/T5 intact; Ashes urn photo + caption correct. No overflow, footer clean.
- **P5:** `That is more than double the 750,000 it reported at the end of June.` reads in full, fits in the column; Q80 reads correctly. No overflow, footer clean.
- **P6:** TO-FILL T6 intact; chart `Markets: about 75% chance of a rise` present; Q84 reads correctly. No overflow, footer clean.
- **P7:** see §7; Readers' Corner in Chinese; example letter body English; Samuel Johnson portrait + caption correct. No overflow, footer clean.
- **P8:** see §6; cloze, dialogue, reading, writing, model text, ANSWERS all read clean; Q42 reads correctly on the card.

## 9. Reader-facing surface

- 8 pages, both PDFs; 150 exercises; pairing badge visible on every page footer (`The Lucerna 英语周报 VOL.8 正文英语 讲解简体中文`, `第N版／共8版` ×8).
- No internal labels in the print text: SOP 0, w51 0, 2026-w51 0, proofread 0, registry 0, lint 0. `TO-FILL` 6× are the `` box labels — core design, 6× in the core print text too. `cover` only as the verb `covers` (Q97 key sentence) — legitimate, identical to core.
- No English residue in the explanation layer: `Fill in` 0, `Read the page` 0, `Answers on page 8` 0, `Complete the sentence` 0, `Multiple choice` 0, `Match the words` 0, `Options:` 0, `Correct it` 0, `Rewrite with` 0, `Fill in the gaps` 0, `Note: ` 0, `Page N of 8` 0. Explanations fully in Simplified Chinese (`译注｜` ×11).
- **ABSTRACT.txt:** Simplified Chinese (no Traditional-only characters), one line, no ASCII double quotes, practice-framed (`150道以本周话题为素材的练习`), real topics named, VOL.8, A2–B2, 150 exercises. 331 B.
- **TO-FILL T1–T6:** all present once each, boxed, unfilled, in print text and on the cards; no winner/result/decision stated as fact anywhere.

## 10. KIT:81 deletion — verified; KIT:108 dangling phrase — ISSUE 1 (KIT wording only)

- The deleted line (`("获奖者将于付印前补填"), P7 glosses/bridges/drills/clinic notes,`) is gone from WEEKLY-KIT.md; the string `获奖者将于付印前补填` now occurs 0× in the KIT, 0× in all sources, 0× in.text.md and ABSTRACT.txt (its only remaining occurrences in the edition dir are in FIX-LOG.md and proofread-round2.md, which quote the deleted line as a record). TO-FILL box bodies remain byte-identical English to the core. The deletion itself is correct.
- **Issue 1 (KIT wording only — not the product):** deleting only that line left the preceding line dangling. WEEKLY-KIT.md:108 now reads `label lists, quiz instructions, the TO-FILL-adjacent furniture line` followed immediately on the next line by `Readers' Corner promise + disclosure paras (VOL.7→VOL.8 / VOL.8→VOL.9 rollover), …`. The phrase `the TO-FILL-adjacent furniture line` has lost the quoted line it introduced and now jams against `Readers' Corner promise` with no separator or referent — the list item is ungrammatical. Fix: trim the dangling phrase from KIT line 108 (delete `the TO-FILL-adjacent furniture line ` so the item reads `… quiz instructions, Readers' Corner promise + disclosure paras …`). No reader-facing file is affected; no rebuild or re-render is needed for this trim.

## Non-defect observations (recorded separately, not issues)

1. **P8 keys flow ends 11 px over the 2560 flow bottom** (2571; last baseline 2558.78, footer hline 2596). Judged acceptable — see §6. No action.
2. **P5 Ally Pally photo's two-letter sliver (`CE.`)** at its bottom-left edge — part of the PD source photo, present identically in the FINAL core (round-1-independent noted it). Not a fix defect. No action.
3. **KIT "Source" section cites core build-4 SHAs** (`70037e1d…` / `9884573b…`); live core is build 7 (SHAs in the table above). Known staleness pattern; authority is disk. No action for this correction commit beyond this record.
4. **`dump_reg.py` hardcodes its output path** to the fan-out scratch `registry.json`; my re-dumps ran in scratch copies only and did not overwrite any edition file. The fix agent's overwrite of that scratch registry is recorded in FIX-LOG.md; counts/keys verified identical. No action.

## Issues

1. **KIT wording only — WEEKLY-KIT.md:108 dangling phrase:** the "Translation decisions" list item reads `… quiz instructions, the TO-FILL-adjacent furniture line` followed by `Readers' Corner promise + disclosure paras (VOL.7→VOL.8 / VOL.8→VOL.9 rollover), …` — the phrase `the TO-FILL-adjacent furniture line` lost its referent when KIT line 81 was deleted and now sits ungrammatically against the next item. Evidence: `sed -n '108p' WEEKLY-KIT.md` → `label lists, quiz instructions, the TO-FILL-adjacent furniture line`. Fix: delete that dangling phrase from line 108. KIT-only; no product file, rebuild, or re-render involved.

## Scratch

Logs and intermediates for this round: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof3-en-zh-cn-dec08/` (print/web text layers, freeze baseline + diff, p8 extract/compare, occlusion, boxtitle, spill, map re-application, fresh edition + core registries, text.md core-vs-edition diff). No commit, no push, no render lock touched, nothing written outside the edition dir + this scratch dir.

**Verdict: NOT FINAL — 1 issue.**
