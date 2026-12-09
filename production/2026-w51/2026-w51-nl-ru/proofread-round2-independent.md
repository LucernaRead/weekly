# Independent proofread — 2026-w51-nl-ru, round 2 (R2)

- **Edition:** 2026-w51-nl-ru (target nl, reader ru) — VOL.8
- **Proofreader:** independent R2 (not the builder)
- **Date:** 2026-12-09 ~02:20–02:45 UTC
- **Brief:** `hidden_files/w51/brief-proofreader.md` + SOP §8 + repo `AGENTS.md`
- **Adjudication record read and independently re-verified:** `coordinator-adjudication-round1.md` (2026-12-09 ~02:16 UTC)
- **Scratch (all logs/scripts/crops):** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-ru-r2-dec08/`
- **Kinsoku sweep:** NOT applicable (ru-reader, no Japanese text).

## 1. SHA verification — all 4 match exactly

Verified 2026-12-09 ~02:18 UTC, before any gate re-run:

| File | SHA-256 | Size | Match |
|---|---|---|---|
| `2026-w51-nl-ru.text.md` | `88a211392af119be6acc464ef7f5a1104fcc4c3ed500003cb7762279790385f2` | 45,564 B | ✓ |
| print PDF `Lucerna-VOL8.pdf` | `ae9c6ac5c8c5aab29228fae717fa0e68756919e14ff1c50593729f9a9a3a4c23` | 20,908,345 B (fat — NOT in the commit; slimming not required) | ✓ |
| web PDF `Lucerna-VOL8.web.pdf` | `7e0e3567e433eb5069cf0d198796e0bc23960df3e053afba2baaed749d4254df` | 1,718,309 B | ✓ |
| `ABSTRACT.txt` | `9823c544375cbb1967243730cfa7c307d68609ced3ccd320b56d45d7b5b85495` | 495 B | ✓ |

## 2. Gates re-run from scratch — all match builder claims

Tools run with `tools/venv/bin/python` from the repo clone. Logs in my scratch dir.

| Gate | Result | Log |
|---|---|---|
| **run.py** (re-run in scratch build-copy, NOT in the edition dir) | **TOTAL 150, 0 overflow** (`!!` count 0, rc=0). By page 10/18/18/18/18/18/12/38; by level A2 47 / B1 71 / B2 32 — identical distribution to builder run5. **All 8 rebuilt SVGs byte-identical to the shipped ones** (sha256 compare) — the build is fully deterministic and reproducible. | `run-r2.log` |
| **freeze.py diff --strict-cjk** | Baseline 8/8; added CJK 0 on every page (p1–p8); TOTAL added Latin 145 (expected — translation). rc=0. | `freeze-diff.log`, `freeze-diff.json` |
| **p8.py extract** | Core 150/150, edition 150/150. | `p8-compare.log`, `p8-compare.json` |
| **p8.py compare** | CLEAN, missing=[], extra_count=0, uncertain=[], keydiff=[137, 138] (reader-language keys, inherited, as adjudicated). | `p8-compare.log` |
| **occlusion_audit.py** (real run, not --selftest) | Selftest OK (all 6 planted classes fired, clean controls silent); edition 0 flags; core 0 flags; NEW vs core 0. | `occlusion.log` |
| **boxtitle_check.py** | 32 titles, 476 body lines, 0 DEFECT, 1 OBSERVE (P4 inherited `SPEELRONDE 16: NOG ONBEKEND` +40.5 px, same as core). | `boxtitle.log` |
| **spill_sweep.py** | 26 boxes, 137 candidates, **1 SPILL**, 136 OBSERVE. The 1 SPILL is the inherited P2 `lijnnummers IC, ICD en S.` +7.77 px — verified on a 2× crop (`p2-spill-2x.png`) and on the full P2 card: it lands on plain white paper, overlapping nothing. | `spill.log` |
| **style_check.py** (print PDF + svg) | P1–P7 min font 11.62 pt, P8 10.12 pt; paper #fbfaf6 present; VOL.4/VOL.5 count 0; CJK visible text 5 chars (`荷兰语周报` — masthead furniture, also in core); badges 144 total (A2 44 / B1 71 / B2 29), per-page 10/15/18/18/18/18/12/35 — **identical to core-nl** (ran style_check on core for comparison). Badge mismatches none; badge non-ASCII none. | `style_check.log`, `style_check-core.log` |
| **pdf_edge_scan.py** | 8 pages, 0 TOUCH, 0 NEAR (min distances ≥35.3 pt). | `edge_scan.log` |
| **p8_baseline.py** (copy in scratch) | Last content baseline y_svg 2535.64 ≤ 2560; footer gap 88.36 px; answer font min 10.125 pt = 13.50 px; last keys span `38. stembus — stembus =`. | `p8-baseline.log` |
| **eaten_space_scan.py** (copy in scratch; D2 re-measurement) | print 0 / web 0, sets identical, align ratio 1.0000, 8 intended Latin-CJK spaces. D2 fix present in edition `svglib.py` (1 occurrence, line 304, `# D2 fix (2026-12-07)`). | `eaten-space.log` |
| **pdftotext print vs web** | Byte-identical including blank lines (both 118,578 B with `-layout`; non-empty-line md5 `fca6ee61a046747d7ac602f3144dc448` for both; 777 non-empty lines). | `print.txt`, `web.txt` |

Note: the lock dir `tools/render.lock.d/` was held by other agents during this round (`fix-nl-ja-r4-dec08`, then `fanout-de-it-dec08`). I did **not** claim the lock — my run.py re-run was done in a scratch build-copy, which needs no lock (same pattern as the freeze-baseline runs; a live `run.py` pid 5423 for nl-de R3 was running in its own scratch copy while the lock dir sat empty, which is not a lock violation). I left the empty lock dir untouched, per protocol (release = delete ONLY owner.txt; never remove the directory).

## 3. My own independent 150-key token-aware check — reproduces builder exactly

Scripts: `my_keycheck.py` (loose, whole text.md) and `my_keycheck2.py` (strict article-only pool: P1–P6 text before OEFENINGEN minus gap/option lines; P7 minus gap/option lines; P8 only the Lisa reading passage; Answers excluded). Logs: `my_keycheck.log`, `my_keycheck2.log`.

- Answers section vs `registry.json`: **150 entries, numbered 1–150, zero mismatches** (Q150 is the translated-note form, as specified).
- Strict result: **137 PASS / 2 COMPUTED / 10 ADJUDICATED / 1 EXEMPT / 0 MISS / 0 UNCERTAIN** — identical counts to the builder's `check_ru5.log`, and the 10 adjudicated items are the identical set: Q31, Q39, Q40, Q41, Q42, Q59, Q76, Q79, Q97, Q122.
- Adjudication evidence verified independently by me (all OK):
  - Q31/Q122 COMPOUND (`19 kunstwerken` option vs article `19 lichtkunstwerken`, P3).
  - Q39–Q42 INFLECTION (`schreef`/`werkte`/`stond`/`zingen` in P3 article + `(schrijven)`/`(werken)`/`(staan)`/`(zingen)` in stems).
  - Q59 SUPPLIED (`doelpunten` P4 + `(scoren)`); Q76 SUPPLIED (`(winnen)` in stem); Q79 SUPPLIED (`(delen)` in stem); Q97 SUPPLIED-WORDS (`besluit` P6 + words supplied `het kabinet / besloot / op 4 december`; fact grounded: P6 `Vrijdag 4 december hakte het kabinet de knoop door`).
- Q77 (`kijken`) and Q138 (Russian translation key `ПСВ лидирует с 35 очками.`) pass my whole-pool token check via cross-page tokens; builder adjudicated them (Q77 cross-page [77]; Q138 PARAPHRASE with evidence `koploper` + `35` on P4 — both verified present in P4 article). No key is ungrounded. Cross-page grounded per builder: [32, 33, 45, 77]; my run additionally lists P8 items (expected — P8 tests the whole issue by design; builder reports cross-page only for pp. 1–7).
- COMPUTED verified: Q46 `2000−19=1981`; Q85 `41+29=70` (chart 41/29/18/12 — bars verified visually on the P6 card; bar widths not re-measured — minor gap, immaterial).
- **Q150:** text.md Answers renders `150. ✓ См. образец текста в части H (98 слов)`; printed P8 matches (pdftotext line 891; p8 extract key "✓"). The exporter-branch class did NOT strike this edition.

## 4. Q105 — spaced camp, verified

`content7.py:37` reads `wij + zullen: zullen horen` (ASCII colon WITH a space). Fullwidth colon U+FF1A count = 0 in text.md; fullwidth range U+FF00–U+FFEF count = 0 in text.md. (SVGs also 0 per coordinator; I did not re-scan SVGs myself.)

## 5. Section heads — 34/34

41 total `.head()` calls in content*.py; 34 unique head strings; all 34 present in text.md (U+3000-normalized check). The is_prose U+3000 exporter bug did not strike this edition.

## 6. Furniture labels (F1 class) — verified, no defect

Builder map: `hidden_files/w51/scratch-fanout-nl-ru-dec08/map.json` (282 entries). Scanned all CJK-source entries: the only true furniture label with Chinese is the masthead `De Lucerna　荷兰语周报 VOL.8　LUCERNA DUTCH WEEKLY` → `... LUCERNA — ГОЛЛАНДСКИЙ ЕЖЕНЕДЕЛЬНИК` — Chinese label KEPT with Russian gloss. Verified in P1/P2/P8 SVGs: `荷兰语周报` and `ГОЛЛАНДСКИЙ` and `Страница` text nodes present. All other CJK sources are reader-language explanations, correctly translated to Russian (not furniture). No new CJK introduced (0 target-has-CJK-but-source-does-not entries). Footer `Страница {n} из {total}` correct.

## 7. Dates/weekdays — verified via `date -d` (Europe/Amsterdam)

Mon 2026-12-07, Tue 12-08, Sat 12-12, Sun 12-13, Mon 12-14, Tue 12-15, Wed 12-16, Thu 12-17, Fri 12-18, Sat 12-19, Sun 12-20, Thu 12-24, Thu 12-31, Sun 2027-01-03, Fri 2027-01-15, Sun 2027-02-28, Wed 2027-09-01 — all match the edition's claims. Additionally verified in this round: Fri 2026-11-20 (Jetten asked Buma), Mon 2026-11-23 (Buma started), Mon 2026-11-30 (stembus start), Tue 2026-12-01 (Oxford word-of-year announcement), Fri 2026-12-04 (fatbike decision + Kramer farewell), Mon 2027-01-04 (Winter Vol Liefde S4 start) — all match.

## 8. Facts verified via web search (2026-12-09)

- **Eredivisie R15:** AZ 1–2 PSV (Mijnans 0–1, Meerdink 90+1 equaliser, winner 90+8 = 98th min), Willem II 1–0 Feyenoord (Devin Haen), Ajax 4–0 Utrecht (Tolu 2 goals), Telstar–Groningen 1–1, Sparta–NEC 0–3, Fortuna–PEC 0–0, Heerenveen–Cambuur 2–1, ADO–Excelsior postponed; table PSV 35, Ajax 32, Twente 30, Heerenveen 30, AZ 27, Feyenoord 26; Feyenoord 9 matches without a win. All match. **Note:** the R15 paragraph omits Go Ahead Eagles 3–2 Twente — I checked the core: `core-nl`'s R15 paragraph is word-identical (same omission), so this is inherited editorial choice from core, NOT a fan-out defect. Not an issue.
- **F1 Abu Dhabi, Sun 6 Dec 2026:** Verstappen won (5th win of season, 76th GP win), Piastri 2nd, Antonelli 3rd and champion with 442 pts, Verstappen 2nd with 341. Matches exactly.
- **Buma / Belastingplan:** Buma misses 17 Dec deadline, advice ~15 Jan, letter to PM Rob Jetten, vice-president Raad van State; VVD voted against own plan, D66/CDA supported; Tweede Kamer passed 76–74 on 12 Nov; Eerste Kamer vote planned Tue 15 Dec; VVD's 9 senators decided 17 Nov to vote yes; Senate can only accept/reject. All match.
- **Fatbike:** Karremans, min age 14, presented Fri 4 Dec, 2-of-3 test (tyre/weight/saddle), ID from 14, RUG research, municipalities may create fatbike-free zones, implementation 2.5–3 years; helmet rule under 18 targeted 1 Sep 2027; **759 road deaths in 2025** (CBS/SWOV, verified this round). All match.
- **Intersolve:** incident evening Wed 2 Dec, platform offline ~22:00, >80% of Dutch gift cards, 800+ brands, loyalty/savings down, balances safe, new isolated environment, no restart date (edition's "earliest after Mon 7 Dec" consistent with "ruled out until at least end of Monday"); personal data copied (later reporting). Matches.
- **Top 2000:** 28th edition; voting 5–35 songs until Mon 7 Dec 16:00; top 10 evening 7 Dec 17:00–18:00; full list Mon 14 Dec; broadcast from Thu 24 Dec 23:00; Bohemian Rhapsody 22× No. 1; ~10 million listeners. Matches.
- **Skating, Thialf World Cup 4–6 Dec (verified this round):** Jílek 10,000 m WR 12:23.47 (Sat 5 Dec), Grevelt 1,000 m win 1:14.51 (first individual World Cup victory), Conijn 5,000 m 6:49.92 (beat Wiklund by 0.02). All match.
- Not re-verified in depth (core-inherited; core FINAL round 3 with 0 issues): HEMA/Bazaarvoice leak (~500k), Formitable, Dickens Festijn 34th edition details, Amsterdam Light Festival 15th edition specifics, Serious Request/Spotify Wrapped/Robinson details, Oxford word of the year slopaganda, Jeroen Kramer farewell, Buma asked 20 Nov / began 23 Nov dates (weekdays verified above), R16/R17 fixtures and KNVB-beker times (cross-checked against the P1 agenda and livescore listings — consistent).

## 9. Cards viewed — all 8

- **P1 — clean.** Masthead, headline, article, boxes, agenda, contents, word of week, Binnenhof photo + caption, IN HET KORT, quiz Q7–10. No overflow/overlap.
- **P2 — clean.** F6 fixed (clear gap between `KERSTVAKANTIE IN VIER WOORDEN　Четыре слова` head and right question); F7 fixed (`ZO ONTHOUD JE HET　ПОМНИ` fits); spill line verified on white paper (2× crop); exercises Q11–28 present; Westertoren photo + caption.
- **P3 — clean.** B word list `lijst · lichtkunstwerken · tijdslot · afscheid · stembus` wholly in col 1 (F8 fixed). Exercises Q29–46 present. Boat photo + caption. **Cleared, not an issue:** I briefly suspected the B-list word was misspelled `afsheid` from the low-resolution card image, but grep of content34.py:76, text.md:391, registry, and the P3 SVG confirms `afscheid` everywhere (correct). The card image was misread at low resolution. (Note: the typo `afsheid` DOES appear in the prose of `FIX-LOG.md` line 45 and `proofread-round1-self.md` line 12 — log-file typos only, not in the edition; not an issue, no action needed.)
- **P4 — clean visually.** `SPEELRONDE 16: NOG ONBEKEND` title extends into blank margin (boxtitle OBSERVE, inherited, non-blocking). Exercises Q47–64 present. 1912 team photo + caption. Darts paragraph visible in print with the known defect (see Issue 1).
- **P5 — clean.** Island photo + caption, ZO DOE JE MEE box, gloss box, exercises Q65–82 present. B list `dj's · line-up · streamen · reünie · doneren · overleven` whole in col 1.
- **P6 — clean.** Chart bars 41/29/18/12 with correct widths; cyclists photo + caption; `DE FATBIKE IN DRIE KENMERKEN` box; gloss box 4 lines. **F9 repair verified on a 2× crop (`p6-clist-2x.png`) and the full card:** the C-list `minimumleeftijd · identificatieplicht · helmplicht · leverancier` sits whole (2 lines) at the top of col 3, followed by Q93–96 — no orphan, no split list.
- **P7 — clean.** All 3 levels, PAS OP! clinic (3 items), HET WOORD, BRIEVEN VAN LEZERS (Joris letter + disclosure), book photo + caption, ZINNEN VAN DE WEEK (8 quotes with Russian translations and page refs, all tight), VOLGENDE WEEK box. Q101–112 present.
- **P8 — clean.** All sections A–H, Q113–150. Answers section: 150 entries, all key notes 1 line. Q150 `150. ✓ См. образец текста в части H (98 слов)` matches text.md and pdftotext. Pen/notebook photo above the ANTWOORDEN rule. Last content well above footer.

## 10. Issues

### Issue 1 — P4 darts paragraph: `José Marquês` is the wrong spelling

- **Location:** `content34.py:126`, P4 darts paragraph; also in the text.md (line ~446) and in both print and web PDFs (print.txt line 332). `Marquês` occurs 1× in text.md, `Marques` 0×. Inherited from core-nl (core text.md also has `Marquês` 1×, `Marques` 0×).
- **Evidence:** The sentence reads (in print): "Michael van Gerwen tegen José Marquês (vrijdag 18 december, avondsessie)". PDC official (pdc.tv, 2026/27 Paddy Power World Darts Championship round-one schedule) lists `(6) Michael van Gerwen v Jose Marques`, Friday 18 December, Evening Session (1900 GMT), Alexandra Palace. Pairing, date (Friday 18 Dec 2026 — verified via `date -d`), and session are all correct; only the spelling is wrong. Correct form: `José Marques` (no circumflex; the player's name is Marques, Portugal).
- **Other darts facts verified:** Littler vs Christian Kist opener; van Barneveld vs Gemma Hayter Wed 16 Dec evening; 18 Dutch players; tournament 11 Dec–3 Jan; final Sun 3 Jan 2027. All correct.
- **Fix suggestion:** Change `José Marquês` → `José Marques` **in-map in this edition only** (`content34.py:126`); core untouched. Re-run run.py + re-render the PDFs after the fix. The fix agent fixes; I did not fix anything.

## 11. Non-blocking inherited / adjudicated items (documented, not issues)

- P2 spill +7.77 px (inherited; lands on plain white paper, overlapping nothing — verified on 2× crop).
- P4 boxtitle OBSERVE +40.5 px (inherited).
- p8 keydiff [137, 138] (reader-language keys, inherited).
- 5 TO-FILL deferred to VOL.9 (Top 2000 top 10 preview; full Top 2000 list Mon 14 Dec; Belastingplan vote Tue 15 Dec; matchday 16 results; reader letters / best P8 texts) — per adjudication record.
- 10 adjudicated keys (Q31, Q39, Q40, Q41, Q42, Q59, Q76, Q79, Q97, Q122) — evidence independently re-verified, §3.
- Q77 cross-page, Q138 PARAPHRASE — evidence independently re-verified, §3.

## 12. What I did NOT change

Nothing in the edition dir was modified except this report. No publish, commit, or push. My run.py re-run was in a scratch build-copy; the rebuilt SVGs were byte-identical to the shipped ones, so the edition is untouched.

**Verdict: NOT FINAL — 1 issue.**
