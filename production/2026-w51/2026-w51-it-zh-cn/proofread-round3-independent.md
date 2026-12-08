# Independent proofread — round 3 — 2026-w51-it-zh-cn (build 3)

- Edition: `2026-w51-it-zh-cn` — Italian target, Simplified Chinese reader, built natively
- Build: 3 (final; build 2 = ko D2 fix, build 3 = D2 margin extension)
- Proofread: independent round 3, from scratch, 2026-12-08 (SOP §8). Nothing taken from the round-2 report or the fix agent's word: every claim below was re-verified independently in this round.
- Proofreader scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-it-zh-cn-r3-dec08` (all logs, scripts, dumps there)
- Scope: full text read of all 8 pages end-to-end, all 150 keys vs stems, all weekdays/dates vs calendar, all arithmetic, facts fresh-checked against 2026-12-08 web sources, all 8 cards viewed, all gates re-run, D2 junctions re-measured independently, P8 last baseline measured from the PDF, KIT swept whole for unsupported attestations.

## Verified SHAs (checked against disk; all match KIT §5, unchanged from build 3)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-it-zh-cn.pdf` (print) | 540,614 | `92600417598d069eec293e5490dcadb784d407f08fbcf96895b950bea530309b` |
| `Lucerna-VOL8-it-zh-cn.web.pdf` (web) | 1,267,346 | `d5c6abfad7888fc8e6fcd9d23294d64034a839962662d4b5bdaa0b3b863b535a` |
| `2026-w51-it-zh-cn.text.md` | 48,751 | `94ccfc4db4eea324233725cb4728a003629de01477b29fb8ef9ae065593db2a2` |
| `ABSTRACT.txt` | 264 | `7bad914f114b514b59d3ce54a1ec070b310092c96777e540c29eb956547f6e0c` |

- All 8 SVG first-16 hashes match KIT §5 (p1 `fdbe1cb116c7cff2`, p2 `daeb7f4cc09b5491`, p3 `ffb279dc3885054a`, p4 `512720e209a71015`, p5 `f412261e06a21669`, p6 `3dd4290634d8f195`, p7 `614317271a7af6de`, p8 `127acef689c0483d`); all 8 card PNG hashes match KIT.
- SVG hashes re-verified against KIT §5 again after every `run.py` invocation in this round (final re-hash in `shipped-svg-hashes.txt`): unchanged.
- Print vs web text layers: byte-identical (102,931 B layout, 46,753 B plain). Fat print (12,248,397 B, builder scratch) vs slim print: byte-identical (plain + layout).

## (1) The KIT correction is accurate — verified independently

**No edition-local `checks.py` exists for this edition.** `find` over the edition dir returns nothing; `find` over `tools/` returns nothing; `find` over `production/2026-w51` finds `checks.py` in 17 other editions (incl. it-en, it-ko, es-en, fr-en, zh-tw-*) but NOT in `2026-w51-it-zh-cn`. **I ran no `checks.py`, because none exists.**

- `tools/run_build.py` never invokes a `checks.py`: `grep -i checks` = 0 matches; `grep -i check` finds only `check_pillow` / `check_render_stack` interpreter checks plus a comment referencing core-ko `check_gloss.py`.
- `build3.log` (builder scratch `scratch-fanout-it-zh-cn-dec08/build3.log`) is 155 lines and contains 0 mentions of `checks` — no such run, no PASS line for it.
- The corrected KIT line (WEEKLY-KIT.md:53) now states exactly this and withdraws the earlier "PASS" line. The correction is accurate.

The corrected line's list of round-2-verified checks is also true — re-verified here with the sibling it-en `checks.py` method (quotes counted with guillemets, whitespace-stripped, across all 8 SVGs):

- 8 golden P7 FRASI quotes verbatim, counts **[1,2,1,1,1,1,1,1]** exactly: «Mercoledì 16 dicembre: due film, un solo giorno!» 1; «Caro Natale!» 2 (P2 text + P7 quote); «la tregua di Natale» 1; «sono indiscrezioni, non l'elenco ufficiale» 1; «la Lazio resta l'unica squadra imbattuta» 1; «dieci anni di prove, poi il palco» 1; «il calendario è stretto» 1; «approvato dal governo non vuol dire già legge» 1. (Bare-string counts differ — e.g. `la tregua di Natale` and `il calendario è stretto` each occur once more without guillemets in exercise/article text — which is why the guillemet-quoted counting matters; the KIT numbers are the checks.py-style ones and are exact.)
- Footer `La Lucerna　意大利语周报　VOL.8　正文意大利语　讲解简体中文` on all 8 pages: whitespace-stripped count = 8. (Exact raw-string count is 0 only because the footer is split across runs with a space-only run between `意大利语周报` and `VOL.8` — the rendered footer is identical on every page; see `frasi2-footer2-r3.log`.)
- TO-FILL == 8 in text.md and 8 in SVGs.
- No `2026-w51` / `W51` / `TODO` / standalone `cover` in SVG text (0 each; `cover` as a whole word, case-insensitive).
- Page lines present on all 8 pages: `第N版／共8版` exactly once per page, N = 1..8.

## (2) Whole-KIT sweep for remaining unsupported attestations — NONE FOUND

- Grepped the entire KIT for every run/log/tool attestation (`checks.py`, `PASS`, `OK`, `CLEAN`, `.log`, `run via`, `see build`, `verified`). Every cited artifact exists in the builder scratch (`build3.log`, `headcheck3.log`, `freeze-diff3.log/json`, `p8-compare3.log`, `occlusion3.log`, `spill3.log`, `boxtitle3.log`), and every cited number was re-derived independently in this round (see Gates below) and matches.
- KIT:26 claim that `run_build.py` runs the font-dedup step: true — `tools/run_build.py` lines 616–645+ run jpeg_passthrough and font dedup.
- KIT:5 claim that source core-it is "round-3 independent proofread FINAL, 0 issues": true — `core-it/proofread-round3.md:9` reads `**Verdict: FINAL — 0 issues.**` (the core KIT line about "ready for a FRESH full independent proofread" predates that round-3 verdict).
- No other line in the KIT cites a run, log, or tool that does not exist. No unsupported attestation remains.

## Gates re-run by me (all green; logs in my scratch dir)

| Tool | Result |
|---|---|
| `run.py` (in scratch copy `run-copy/`, `run-r3.log`) | exit 0, TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE; A2 46 / B1 71 / B2 33; by page 1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38; 完成句子 62, 单选 61, 词汇配对 12, 造句 7, 判断对错 3, 找错误 4, 写作 1; model words 87. Re-run SVGs byte-identical to shipped. SVG hashes re-verified against KIT §5 after the run. |
| `head_check.py` on my run log (`headcheck-r3.log`) | HEAD CHECK PASS, 0 defects. |
| `freeze.py baseline` (`freeze-baseline-r3.log`) | exit 0, 8/8 SVGs byte-identical; core SVGs unchanged by the run. |
| `freeze.py diff` (`freeze-diff-r3.log/json`) | exit 0; added CJK 2546, added Latin strings 259 — exactly the KIT numbers. Adjudicated (`freeze-adjudicate-r3.log`): added strings are Chinese explanations, Italian headwords/grammar terms inside Chinese explanations, kept-Latin furniture, and P8 answer-line fragments whose keys are identical; removed strings are Italian explanations and Italian P8 notes. No new target-language content. |
| `p8.py extract` / `p8.py compare` vs core (`p8-extract-r3.log`, `p8-compare-r3.log`) | 150/150 noted; compare CLEAN — missing=[], extra_count=0, uncertain=[], keydiff=[]. |
| `occlusion_audit.py` — real audit, not just selftest (`occlusion-r3.log/json`) | selftest OK (all 6 planted classes fired, clean controls silent); **0 flags** on the edition; core 0; NEW vs core 0. Note: `--selftest` alone runs only the synthetic selftest and does not audit the edition — I ran the full audit (`occlusion_audit.py <edition> --core <core>`) and it is 0 flags. |
| `spill_sweep.py` (`spill-r3.log`) | 0 SPILL (29 boxes, 107 candidates, 107 OBSERVE). |
| `boxtitle_check.py` (`boxtitle-r3.log`) | 0 DEFECT, 0 OBSERVE, 0 marginal (24 titles, 240 body lines). |
| Registry three-way check (my `reg_dump.py`, `reg-core-r3.json` / `reg-ed-r3.json`) | 150 entries each; 0 mismatches on n/page/level/key/type with the true rename map (Completa→完成句子, Scegli→单选, Riordina→造句, Vero o falso→判断对错, Trova l'errore→找错误, Abbina→词汇配对, Scrittura→写作). Notes: same 4 (ex. 85, 86 — the arithmetic 36−33=3, 33+33=66 — and ex. 109, 110 — grammar notes already in → form), changed 146 — matches KIT. Key 150 identical in core and edition: `(tema aperto, testo modello sotto)`. |

## Checks actually run — and the one that was not

**No edition-local `checks.py` exists for this edition** (see §(1) above). **I did not run any `checks.py`, because none exists.** Every check the corrected KIT line cites was instead verified independently in this round by the method above, and all pass. No "checks.py PASS" line is repeated anywhere in this report.

## (3) Traditional leakage — NONE

- OpenCC `t2s` over `2026-w51-it-zh-cn.text.md`: 0 diffs (41,981 chars). Over all 8 SVG `<text>` contents: 0 diffs each. ABSTRACT: 0 diffs. Edition is natively Simplified (`trad-r3.log`).

## (4) D2 fix still holds — re-measured independently (confirmed)

- My own script `measure_junctions_r3.py` (fresh code: 0.75/0.25 cap band, ink threshold <200) → `junctions-r3.json`: true ink-to-ink gap on the rendered cards.
- Result: **102 junctions, min gap 3 px, 0 at ≤1 px, 0 negative**. Distribution {3:4, 4:15, 5:51, 6:18, 7:4, 8:1, 9:1, 10:1, 11:6, 12:1} (differs slightly from round 2's because band/threshold differ; count 102 and min 3 agree exactly).
- P8 key 44 specifically: gap 3 px, boundary x=842.8, last ink col 840, first ink col 844, left run `... 2027 si tiene dal 16 al 20 febbraio. — `, right `主语`. Visually confirmed on the card crop (`d2-k44-r3.png`): `— 主语` with a clear space. Key 39 (`presenze — presenze = ` → `现场观众`, gap 3) and key 55 (`rimonta = ` → `逆转`, gap 6) also visually confirmed clear (`d2-k39-r3.png`, `d2-k55-r3.png`).
- No swallowed spaces remain in the render.

## (5) Key-150 check — confirmed firing

- Edition `content8.py:134`: `if e_["type"] == '写作':` (core has `== "Scrittura"` at line 134). Registry type for ex. 150 is 写作, so the check fires.
- P8 SVG at y=2483.66 runs `150. ` + `✓` + ` ` + `H ` + `区范文（` + `87 ` + `词）`. Card shows `150. ✓ H 区范文（87 词）`.
- Model text counted programmatically: **87 words** (range 80–100) ✓.

## (9) P8 last baseline — MEASURED (not flow cursor)

- From print PDF spans (span `origin` = baseline): key 150 `150.` baseline **1862.75 pt** = **2483.67 SVG units**; guide 2560. SVG measurement agrees: 2483.66. This confirms the KIT figure exactly.
- Observation (not an issue): 1862.75 pt is the baseline of key 150, the last-*numbered* key, which sits in column 4. The page's *lowest* answer baseline is key 37's note (`关于名单的非官方传闻`) at 1902.30 pt = 2536.40 SVG units — still inside the 2560 guide, margin 23.60 units (17.70 pt). The KIT line labels what it measured ("Last key: 150") and its "inside the 2560 guide" claim holds under either reading, so this changes no gate outcome.

## Full text read (1377-line text.md, all 8 pages end-to-end)

- All 150 answers checked against their stems while reading; all match (incl. match-set pairings P2 D 25–28 b/d/a/c, P4 B 52–55 b/a/d/c, P8 F 141–144 b/d/c/a; arithmetic 36−33=3, 33+33=66, 11+3=14; passato prossimo, congiuntivo, futuro, comparatives, word-order 44–46/133–136, error corrections 137–140 matching P7 ERRORI TIPICI; Lazio 11 wins + 3 draws = 36 points over 14 unbeaten games, consistent with the table).
- Answers numbered 1–150 continuous; EXERCISE stems 138 + MATCH lines 24 (= 12 match exercises) = 150.
- TO-FILL: 8 markers in text.md and 8 in SVGs (Sanremo 23 Big + Giovani winner; Serie A MD14 Mon 7 Dec; Champions MD6 8–9 Dec; Serie A MD15 11–14 Dec; manovra votes 16 Dec). All verbatim/boxed.
- ABSTRACT: 264 bytes, single line, no ASCII double quotes; names Dunesday, 圣诞消费, 圣雷莫2027, 意甲第14轮, 阿莱克斯·丰塔纳《X音素》, 预算法案, 8版, A2–B2, 150道练习.
- Dates/weekdays verified with `date -d` (Europe/Rome): 2026-12-14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun; Dec 3 Thu, Dec 5 Sat, Dec 6 Sun, Dec 7 Mon, Dec 9 Wed, Dec 10 Thu, Dec 11 Fri, Dec 13 Sun, Dec 25 Fri; 2027-01-07 Thu; 2027-02-16 Tue, 2027-02-20 Sat. Jalisse 1997 → 2027 is 30 years ✓.

## (10) Facts fresh-checked against 2026-12-08 web sources — ALL CONFIRMED

- **Dunesday**: both films US Fri 18 Dec 2026, international rollout from Wed 16 Dec (incl. Italy); "Dunesday" nickname; Barbenheimer 2023 parallel; Villeneuve; Dune adapts Frank Herbert, closes trilogy.
- **Sanremo 2027**: 16–20 Feb 2027, 77ª edizione, Teatro Ariston, Stefano De Martino conducts + artistic director, «Sarà Sanremo» Fri 11 Dec 21:30 Rai 1, 23 Big + Giovani winner = 24; six finalists Florinda, Petit, Santamarea, Lens, Nausica e l'Inganno, Primogenito. Rumor names framed as indiscrezioni.
- **X Factor 2026**: Alex Fontana won Thu 3 Dec, Unipol Forum Assago, 20th edition, Jake La Furia's team, 27, Secondigliano, inedito «Vivian», Warner contract, Mad-Dog 2nd, Patrizia Napolano 3rd, Giacomo Calò 4th, >7,500 spectators, "dieci anni di musica".
- **Serie A MD14**: all 8 results exact — Bologna–Roma 1-0 (Pobega 44'), Monza–Como 2-0, Frosinone–Inter 4-4 (Inter back from 4-1: Pio Esposito 73' and 90+1', Luis Henrique 90'), Napoli–Lecce 0-1, Genoa–Torino 2-2 (Kessié pen 20', Krstović 27', Floriani Mussolini 35', Zaccagni 46'), Juventus–Udinese 4-0, Milan–Parma 1-0 (Jashari 83'); standings Lazio 36, Roma/Inter/Milan 33, Como 29, Frosinone/Juventus 24; Roma's 13-match unbeaten run ended, Lazio only unbeaten.
- **Serie A MD15** (full fixture list verified, all 10 fixtures + kick-off times): Udinese–Frosinone Fri 11 Dec 20:45, Cagliari–Venezia Sat 12 15:00, Lecce–Sassuolo 18:00, Como–Bologna 20:45, Lazio–Roma Sun 13 12:30, Inter–Torino 15:00, Parma–Fiorentina 18:00, Napoli–Milan 20:45, Atalanta–Genoa Mon 14 18:30, Juventus–Monza 20:45 — exactly the P4 table. MD16: Roma–Juventus Sat 19 Dec 20:45, Atalanta–Napoli Sun 20 Dec 20:45, Lecce–Inter Fri 18 Dec 20:45 ✓.
- **Coppa Italia**: Bologna–Palermo Tue 15 Dec 21:00, Napoli–Fiorentina Wed 16 Dec 21:00, single-leg, straight to penalties on a draw ✓.
- **Ballando con le Stelle**: 21st edition, first semifinal Sat 5 Dec, Anna Safroncik + Leonardo Lini won with 107 points (47 jury + 60 tesoretti, all three tesoretti — a first) + 100-point bonus, first overall (604); final Sat 19 Dec; favorites Aurora Ramazzotti, Noemi Bocchi (Giovanni Pernice), Monica Guerritore.
- **Moretti box office**: «Succederà questa notte» 144,028 presenze / €1,061,425, released Thu 3 Dec, Jasmine Trinca + Louis Garrel; «La notte delle fragole» 142,325 / €1,062,022; Cinetel ranks by presenze from 1 Dec ✓.
- **Manovra**: ~26 mld, deficit 3.4% of GDP in 2027, growth +0.8%, DPB sent to Brussels 15 Oct, Irpef 33% bracket to €55,000 (art. 9), forfettario €100,000, Fondo sanitario €146.3 mld (+3.4 mld), CdM approved 28 Oct. The paper's "circa 6.558 emendamenti" is "circa"-qualified and within rounding of reported "circa 6.600".
- **P7 FRASI quotes** are verbatim from the issue's own articles (P1–P6); glosses add no new facts. «la Lazio resta l'unica squadra imbattuta» gloss "11胜3平" is arithmetically consistent with 36 points over 14 unbeaten games.

## (6) Cards viewed — all 8 (1950×2700 PNGs)

- P1: masthead, Dunesday band, LA PAROLA 2-line version fits above the row-B hline; image + credit (Joe Mania, CC0); no overflow/overlap; footer correct.
- P2: E TU? Chinese para fits in box; 译注 box fits; exercises A–D all present; no overflow.
- P3: TO-FILL box present and boxed; Mina photo + credit; E TU? Chinese para fits; no overflow.
- P4: E TU? header only (as designed, no Chinese para); MD15 schedule table matches verified fixtures; standings box matches verified table; no overflow.
- P5: photo + credit (Austin Neill, CC0); E TU? Chinese para fits; no overflow. (Middle columns have white space below the boxes — core layout, not a defect.)
- P6: bar chart bars proportional (36/33/33/33/29/24/24); 译注 boxes fit; no overflow.
- P7: ERRORI TIPICI corrections match P8 answers 137–140; Manzoni photo + credit; FRASI quotes verbatim; LA PROSSIMA SETTIMANA band correct (Natale venerdì 25 dicembre ✓).
- P8: all 150 answers present; key 150 prints `150. ✓ H 区范文（87 词）`; H-bridge wraps "写作主题（没有唯一正确答案），范文（87 词）在下面。" with "）在下面。" on line 2, readable; Vermeer image + credit; D2 crops for keys 39/44/55 visually clear (see §(4)).
- Deliberate deviations confirmed on the cards: P8 key-150 `== "写作"` check, P4 E TU? header only, P1 LA PAROLA 2-line version, H-bridge wrap.

## Issues

None. The round-2 issue (KIT `checks.py` record defect) is fixed and the fix is accurate; the whole-KIT sweep found no further unsupported attestation; the paper has 0 content issues; all gates re-run green.

**Verdict: FINAL — 0 issues.**
