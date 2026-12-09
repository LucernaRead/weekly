# Independent proofread — 2026-w51-nl-ru, round 3 (R3)

- **Edition:** 2026-w51-nl-ru (target nl, reader ru) — VOL.8
- **Proofreader:** independent R3 (not the builder, not the fix agent)
- **Date:** 2026-12-09 ~03:00–03:35 UTC
- **Brief:** `hidden_files/w51/brief-proofreader.md` + SOP §8 + repo `AGENTS.md`
- **Build under review:** FIX2 (the Marquês → Marques fix + web slimming)
- **R2 report read:** `proofread-round2-independent.md` (R2 verdict NOT FINAL, single issue: P4 `José Marquês`)
- **FIX2 log read:** `FIX2-LOG.md` (claims re-verified from scratch; nothing taken on trust)
- **Scratch (all logs/scripts/crops):** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-ru-r3-dec08/`
- **Kinsoku sweep:** NOT applicable (ru-reader, no Japanese text).

## 1. SHA verification — all 4 match exactly

Verified 2026-12-09 ~03:00 UTC, before any gate re-run:

| File | SHA-256 | Size | Match |
|---|---|---|---|
| `2026-w51-nl-ru.text.md` | `40ceeed11dfdbc747c1dcb726d11a3afa3e42e6d7ad6052b1905c810b529691f` | 45,563 B | ✓ |
| print PDF `Lucerna-VOL8.pdf` | `ffcae66568c6589f15e5ac5c7c2c082cf91b007156b4a2348f5499f2e78150e3` | 20,908,292 B | ✓ |
| web PDF `Lucerna-VOL8.web.pdf` | `4f7a922ff8fdfeee528fb01bd61f398bcbfb189f96cf008597b1a4c6dd78a93a` | 591,677 B (slimmed) | ✓ |
| `ABSTRACT.txt` | `9823c544375cbb1967243730cfa7c307d68609ced3ccd320b56d45d7b5b85495` | 495 B (unchanged) | ✓ |

## 2. THE FIX — verified from scratch at every level

R2's single issue was the P4 darts paragraph spelling `José Marquês`; correct is `José Marques` (PDC official schedule). FIX2 claims an exact 1× in-map replacement. My own checks:

| Location | `Marquês` | `José Marques` | Notes |
|---|---|---|---|
| `2026-w51-nl-ru.text.md` | 0 | 1 (line 445) | ✓ |
| `content34.py` | 0 | 1 (line 126) | ✓ |
| all 8 SVGs | 0 | 1 (P4 only) | ✓ |
| print PDF text layer (`pdftotext`) | 0 | 1 (line 332) | ✓ |
| web PDF text layer (`pdftotext`, slimmed) | 0 | 1 (line 332) | ✓ |
| `core-nl/content34.py` (untouched) | 1 (line 126) | 0 | ✓ in-map fix, core untouched |

- **text.md diff vs the R2 build** (`textmd-before-fix.md` from the FIX2 scratch): exactly one line changed — line 445, the darts paragraph, `ê` → `e`. Nothing else.
- **SVG diff vs the R2 build** (R2's scratch build-copy SVGs, which R2 verified byte-identical to the R2 shipped ones): 7/8 byte-identical; only `p4-sport.svg` differs, and its char-level diff is exactly one character (`ê` → `e` at offset 13740, same file length 401,687).
- **Web slimming verified:** `pdfimages -list` on the shipped web PDF shows all 8 images `jpeg` (DCTDecode) at identical pixel dimensions; print PDF images remain raw (`image` enc), as expected. No other change to the web PDF.
- **P4 darts paragraph, 2× crop** (`p4-darts-2x.png` in my scratch): reads `... en Michael van Gerwen tegen José Marques (vrijdag 18 december, avondsessie).` — no circumflex, line breaks unchanged, no reflow.

## 3. THE P6 F9 REPAIR — survives the re-render

2× crop (`p6-clist-2x.png` in my scratch): the C-list `minimumleeftijd · identificatieplicht · helmplicht · leverancier` sits whole (2 lines) at the top of the col-3 flow, followed by Q93, Q94, Q95 — no orphan, no split list. (First crop attempt caught the wrong column; re-cropped to col 3, x 970–1440, y 1640–2050.)

## 4. Gates re-run from scratch — all match FIX2 claims

Tools run with `tools/venv/bin/python` from the repo clone. Logs in my scratch dir. The render lock dir was empty and no render process was running; my `run.py` re-run was in a scratch build-copy, which needs no lock, and I never claimed the lock.

| Gate | Result | Log |
|---|---|---|
| **run.py** (scratch build-copy) | **TOTAL 150, 0 overflow** (`!!` count 0, rc=0). By page 10/18/18/18/18/18/12/38; by level A2 47 / B1 71 / B2 32; model essay 98 words — identical distribution to R2/run5. **All 8 rebuilt SVGs byte-identical to the shipped ones** — the build is fully deterministic and reproducible. | `run-r3.log` |
| **freeze.py baseline** | **8/8 SVGs byte-identical** (rc=0); shipped core SVGs unchanged by the run. | `freeze-baseline.log` |
| **freeze.py diff --strict-cjk** | Baseline 8/8; added CJK 0 on every page (p1–p8); TOTAL added Latin **146** (was 145). rc=0. | `freeze-diff.log`, `freeze-diff.json` |
| **p8.py extract** | Core 150/150, edition 150/150. | `p8-extract-core.log`, `p8-extract-ed.log` |
| **p8.py compare** | CLEAN, missing=[], extra_count=0, uncertain=[], keydiff=[137, 138] (reader-language keys, inherited). | `p8-compare.log` |
| **occlusion_audit.py** (real run, not --selftest) | Selftest OK (all 6 planted classes fired, clean controls silent); edition 0 flags; core 0 flags; NEW vs core 0. | `occlusion.log` |
| **boxtitle_check.py** | 32 titles, 476 body lines, 0 DEFECT, 1 OBSERVE (P4 inherited `SPEELRONDE 16: NOG ONBEKEND` +40.5 px, same as core). | `boxtitle.log` |
| **spill_sweep.py** | 26 boxes, 137 candidates, **1 SPILL**, 136 OBSERVE. The 1 SPILL is the inherited P2 `lijnnummers IC, ICD en S.` +7.77 px — verified on a fresh 2× crop (`p2-spill-2x.png`): it lands on plain white paper between the WIST JE DAT box and the EN JIJ box, overlapping nothing. (Tool exits 1 when a SPILL exists; the SPILL itself is inherited, not new.) | `spill.log` |
| **style_check.py** (print PDF + svg) | P1–P7 min font 11.62 pt, P8 10.12 pt; paper #fbfaf6 present; VOL.4/VOL.5 count 0; CJK visible text 5 chars (`荷兰语周报` — masthead furniture); badges 144 total (A2 44 / B1 71 / B2 29), per-page 10/15/18/18/18/18/12/35 — **identical to core-nl** (ran style_check on core's `De-Lucerna-VOL8.pdf` for comparison; first attempt used the wrong filename, `Lucerna-VOL8.pdf`, which does not exist in core-nl — that rc=1 was my invocation error, not a defect). Badge mismatches none; badge non-ASCII none. | `style_check.log`, `style_check-core.log` |
| **pdf_edge_scan.py** | 8 pages, 0 TOUCH, 0 NEAR (min distances ≥35.3 pt). | `edge_scan.log` |
| **p8_baseline.py** (copy in scratch) | Last content baseline y_svg 2535.64 ≤ 2560; footer gap 88.36 px; answer font min 10.125 pt = 13.50 px; last keys span `38. stembus — stembus =`. | `p8-baseline.log` |
| **eaten_space_scan.py** (copy in scratch; D2 re-measurement) | print 0 / web 0, sets identical, align ratio 1.0000, 8 intended Latin-CJK spaces. D2 fix present in edition `svglib.py` (line 304, `# D2 fix (2026-12-07)`). | `eaten-space.log` |
| **pdftotext print vs web** | Byte-identical including blank lines (both **118,577 B** with `-layout`; 1 byte less than R2's 118,578 B — exactly the ê→e UTF-8 saving). | `print.txt`, `web.txt` |

### Freeze-diff adjudication (my own)

The +1 added Latin string vs R2 is exactly the fixed string: the p4 added list contains `tegen José Marques (vrijdag 18`, and the core-side (removed) list contains `tegen José Marquês (vrijdag 18`. Per-page added strings otherwise identical to R2 (p1 +146, p2 +196, p3 +101, p4 +135 vs +134, p5 +211, p6 +156, p7 +284, p8 +970). No other change.

## 5. My own independent 150-key token-aware check — reproduces builder and R2 exactly

- `check_ru.py` (builder's tool, run in my build copy): **CHECKS: PASS — 137 PASS / 2 COMPUTED (Q46, Q85) / 10 ADJUDICATED (Q31, Q39, Q40, Q41, Q42, Q59, Q76, Q79, Q97, Q122) / 1 EXEMPT (Q150) / 0 MISS / 0 UNCERTAIN.** Cross-page grounded [32, 33, 45, 77]. Log: `check_ru-r3.log`.
- Strict article-only pool check (`my_keycheck2.py`, same script R2 used, re-run by me): **137 PASS / 2 COMPUTED / 10 MISS (= the same 10 adjudicated keys) / 1 EXEMPT**, same cross-page [32, 33, 45, 77] for pp. 1–7 (plus P8 items, expected — P8 tests the whole issue by design). Log: `my_keycheck2-r3.log`.
- `compare_reg.py`: **REGISTRY COMPARE PASS**, keydiff [137, 138, 150] as expected. Log: `compare_reg-r3.log`.
- **Adjudication evidence verified independently by me via grep (all OK):**
  - Q31/Q122 COMPOUND: `19 lichtkunstwerken` in the P3 article (text.md lines 195, 341, 359).
  - Q39–Q42 INFLECTION: stems `(schrijven)`/`(werken)`/`(staan)`/`(zingen)` (lines 405–411); article has `schreef` (347), `werkte` (343), `stond` (337, Queen 22× No. 1), `zingen` (355).
  - Q59 SUPPLIED: `doelpunten` (435, Tolu two goals) + stem `(scoren)` (501). Q76 SUPPLIED: stem `(winnen)` (497). Q79 SUPPLIED: stem `(delen)` (607). Q97 SUPPLIED-WORDS: `het kabinet ... nam het besluit` + `Vrijdag 4 december` (627).
  - Q77 cross-page: `kijken` in the P3 article (339) and stem (603). Q138 PARAPHRASE: `Koploper PSV` (content34.py:120 / P4 article) + `PSV 35 punten` (439).
- COMPUTED verified: Q46 `2000−19=1981`; Q85 `41+29=70` (chart 41/29/18/12 — bars verified visually on the P6 card, widths in correct descending order).
- Answers section vs `registry.json`: **150 entries, numbered 1–150, zero mismatches**.
- **Q150:** text.md Answers renders `150. ✓ См. образец текста в части H (98 слов)`; printed P8 matches (pdftotext line 891; p8 extract key "✓").

## 6. Q105 — spaced camp, verified

`content7.py:37` reads `wij + zullen: zullen horen` (ASCII colon WITH a space). Fullwidth colon U+FF1A count = 0 in text.md; fullwidth range U+FF00–U+FFEF count = 0 in text.md.

## 7. Section heads — 34/34

41 total `.head()` calls in content*.py; 34 unique head strings; all 34 present in text.md (U+3000-normalized check). The is_prose U+3000 exporter bug did not strike this edition.

## 8. Full read of text.md + spot fact re-checks

Read the whole text.md (lines 1–1022) end to end. No new content issue found. Two items I noticed in my read and re-checked against fresh sources (both core-inherited, both confirmed correct):

- **P7 "na 21 jaar Sinterklaasjournaal":** Kramer joined in 2005 and stopped Fri 4 Dec 2026 after 21 years (dutchtimes.nl, desinterklaassite.nl, showbiz.headliner.nl all say 21 years); "ruim twintig jaar" elsewhere in the issue is consistent with 21.
- **P7 Words of the Year:** Cambridge `human` (announced 18 Nov 2026), Collins `mogging` (3 Nov 2026), Oxford `slopaganda` (announced Tue 1 Dec 2026) — all match the edition, including the Tuesday date (verified via `date -d`: 1 Dec 2026 is a Tuesday).
- All other facts/dates stand as verified by R2 on 2026-12-09 (Eredivisie R15, F1 Abu Dhabi, Buma/Belastingplan, fatbike, Intersolve, Top 2000, Thialf skating); the only content change since R2 is the one-character spelling fix, re-verified above.

## 9. Cards viewed — all 8

- **P1 — clean.** Masthead, headline, article, boxes, agenda, contents, word of week, Binnenhof photo + caption, IN HET KORT, quiz Q7–10. No overflow/overlap.
- **P2 — clean.** Spill line verified on white paper (2× crop, §4); exercises Q11–28 present; Westertoren photo + caption.
- **P3 — clean.** B word list `lijst · lichtkunstwerken · tijdslot · afscheid · stembus` wholly in col 1; `afscheid` spelled correctly (also grep-verified: `afsheid` 0× in text.md). Exercises Q29–46 present. Boat photo + caption.
- **P4 — clean visually.** Darts paragraph reads `José Marques` (2× crop, §2). `SPEELRONDE 16: NOG ONBEKEND` title extends into blank margin (boxtitle OBSERVE, inherited, non-blocking). Exercises Q47–64 present. 1912 team photo + caption.
- **P5 — clean.** Island photo + caption, ZO DOE JE MEE box, gloss box, exercises Q65–82 present. B list `dj's · line-up · streamen · reünie · doneren · overleven` whole in col 1.
- **P6 — clean.** Chart bars 41/29/18/12 with correct widths; cyclists photo + caption; `DE FATBIKE IN DRIE KENMERKEN` box; gloss box. F9 repair verified on a 2× crop (§3).
- **P7 — clean.** All 3 levels, PAS OP! clinic (3 items), HET WOORD, BRIEVEN VAN LEZERS (Joris letter + disclosure), book photo + caption, ZINNEN VAN DE WEEK (8 quotes with Russian translations and page refs, all tight), VOLGENDE WEEK box. Q101–112 present.
- **P8 — clean.** All sections A–H, Q113–150. Answers section: 150 entries, all key notes 1 line. Q150 `150. ✓ См. образец текста в части H (98 слов)` matches text.md and pdftotext. Pen/notebook photo above the ANTWOORDEN rule. Last content well above footer.

## 10. Issues

None. R2's single issue (P4 `José Marquês`) is fixed exactly as specified, in-map, with no other change anywhere in the edition: one line in text.md, one character in one SVG, one word in one source line, both PDFs re-rendered (web slimmed, text byte-identical to print).

## 11. Non-blocking inherited / adjudicated items (documented, not issues)

- P2 spill +7.77 px (inherited; lands on plain white paper, overlapping nothing — verified on a fresh 2× crop).
- P4 boxtitle OBSERVE +40.5 px (inherited).
- p8 keydiff [137, 138] (reader-language keys, inherited).
- 5 TO-FILL deferred to VOL.9 (Top 2000 top 10 preview; full Top 2000 list Mon 14 Dec; Belastingplan vote Tue 15 Dec; matchday 16 results; reader letters / best P8 texts) — per adjudication record.
- 10 adjudicated keys (Q31, Q39, Q40, Q41, Q42, Q59, Q76, Q79, Q97, Q122) — evidence independently re-verified, §5.
- Q77 cross-page, Q138 PARAPHRASE — evidence independently re-verified, §5.
- The typo `afsheid` remains only in the prose of `FIX-LOG.md` and the R1 self-proofread — log-file typos, left as they are per brief.

## 12. What I did NOT change

Nothing in the edition dir was modified except this report. No publish, commit, or push. My run.py re-run was in a scratch build-copy; the rebuilt SVGs were byte-identical to the shipped ones, so the edition is untouched. The render lock was never claimed (lock dir was empty, no render process running).

**Verdict: FINAL — 0 issues.**
