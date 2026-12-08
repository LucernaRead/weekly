# Independent proofread — round 2 — 2026-w51-it-zh-cn (build 3)

- Edition: `2026-w51-it-zh-cn` — Italian target, Simplified Chinese reader, built natively (it-zh-tw never opened)
- Build: 3 (final; build 2 = ko D2 fix, build 3 = D2 margin extension)
- Proofread: independent round 2, from scratch, 2026-12-08 (SOP §8)
- Proofreader scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-it-zh-cn-r2-dec08` (all logs, scripts, dumps there)
- Scope: full text read of all 8 pages end-to-end, all 150 keys vs stems, all weekdays/dates vs calendar, all arithmetic, facts fresh-checked against 2026-12-08 web sources, all 8 cards viewed, all gates re-run, D2 junctions re-measured independently, P8 last baseline measured from the PDF, font_dedup chain re-derived.

## Verified SHAs (checked against disk; all match KIT §5)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-it-zh-cn.pdf` (print) | 540,614 | `92600417598d069eec293e5490dcadb784d407f08fbcf96895b950bea530309b` |
| `Lucerna-VOL8-it-zh-cn.web.pdf` (web) | 1,267,346 | `d5c6abfad7888fc8e6fcd9d23294d64034a839962662d4b5bdaa0b3b863b535a` |
| `2026-w51-it-zh-cn.text.md` | 48,751 | `94ccfc4db4eea324233725cb4728a003629de01477b29fb8ef9ae065593db2a2` |
| `ABSTRACT.txt` | 264 | `7bad914f114b514b59d3ce54a1ec070b310092c96777e540c29eb956547f6e0c` |

- All 8 SVG first-16 hashes match KIT §5 (p1 `fdbe1cb116c7cff2`, p2 `daeb7f4cc09b5491`, p3 `ffb279dc3885054a`, p4 `512720e209a71015`, p5 `f412261e06a21669`, p6 `3dd4290634d8f195`, p7 `614317271a7af6de`, p8 `127acef689c0483d`); all 8 card PNG hashes match KIT.
- Print chain re-derived from the fat PDF in my scratch (`dedup/`): `jpeg_passthrough.py` → 1,602,362 B exactly; `font_dedup.py` → 540,614 B exactly. Text layers (plain + layout) of my re-derived slim and deduped PDFs are byte-identical to the shipped print PDF and to each other. (Re-derived deduped hash differs — `8e509999c63c…` vs shipped `92600417…` — font subset tags/timestamps vary per run; text identical, expected, not a defect.)
- Print vs web text layers: byte-identical (45,588 B each, plain + layout).

## Gates re-run by me (all green; logs in my scratch dir)

| Tool | Result |
|---|---|
| `run.py` (in scratch copy `run-copy/`, `run-r2.log`) | exit 0, TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE; A2 46 / B1 71 / B2 33; by page 1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38; 完成句子 62, 单选 61, 词汇配对 12, 造句 7, 判断对错 3, 找错误 4, 写作 1; model words 87. Re-run SVGs byte-identical to shipped. SVG hashes re-verified against KIT §5 after the run. |
| `freeze.py baseline` (`freeze-baseline-r2.log`) | exit 0, 8/8 SVGs byte-identical; core SVGs unchanged by the run. |
| `freeze.py diff` (`freeze-diff-r2.log/json`) | exit 0; added CJK 2546, added Latin strings 259 — exactly the KIT numbers; adjudication matches (added strings are Chinese explanations; removed are Italian explanations). `--strict-latin` correctly not used on a core-vs-edition diff. |
| `p8.py extract` / `p8.py compare` vs core (`p8-extract-r2.log`, `p8-compare-r2.log`) | 150/150 noted; compare CLEAN — missing=[], extra_count=0, uncertain=[], keydiff=[]. |
| `occlusion_audit.py --selftest` (`occlusion-r2.log`) | selftest OK (all 6 planted classes fired, clean controls silent); 0 flags; core 0; NEW vs core 0. |
| `spill_sweep.py` (`spill-r2.log`) | 0 SPILL (29 boxes, 107 candidates, 107 OBSERVE). |
| `boxtitle_check.py` (`boxtitle-r2.log`) | 0 DEFECT, 0 OBSERVE, 0 marginal (24 titles, 240 body lines). |
| `head_check.py` on my run log (`headcheck-r2.log`) | HEAD CHECK PASS, 0 defects. |
| Registry three-way check (my `dump_reg_r2.py`, `reg-core-r2.json` / `reg-ed-r2.json`) | 150 entries each; 0 mismatches on n/page/level/key/type with the true rename map (Completa→完成句子, Scegli→单选, Riordina→造句, Vero o falso→判断对错, Trova l'errore→找错误, Abbina→词汇配对, Scrittura→写作). Notes: same 4, changed 146 — matches KIT. Key 150 identical in core and edition: `(tema aperto, testo modello sotto)`. |

## Checks actually run — and the one that was not

**No edition-local `checks.py` exists for this edition.** `find` across the repo finds `checks.py` in many other editions (incl. W51 it-en, it-ko, zh-tw-*, fr-en, fr-es, ru-it, es-nl, es-en; W50 zh-tw-*; W46–W49) but NOT in `2026-w51-it-zh-cn`. There is no `checks.py` in `tools/` either. `run_build.py` never invokes a `checks.py` (grep: only `check_pillow` / `check_render_stack` interpreter checks, plus a comment referencing core-ko `check_gloss.py`). `build3.log` (155 lines) contains no `checks.py` run and no PASS line for it. **I did not run any `checks.py`, because none exists for this edition.**

The substance of what a `checks.py` checks (per the sibling it-en `checks.py`, read-only) was verified independently in this round instead: 8 golden P7 FRASI quotes verbatim with counts [1,2,1,1,1,1,1,1] (`«Caro Natale!»` 2× = P2 text + P7 quote); footer `La Lucerna　意大利语周报　VOL.8　正文意大利语　讲解简体中文` on all 8 pages (runs use U+3000 separators); TO-FILL == 8 in text.md and 8 in SVGs; `2026-w51` / `W51` / `TODO` / standalone `cover` all 0 in SVG text; page lines present on all 8 pages. All pass.

## D2 junction fix — re-measured independently (confirmed)

- My own script `measure_junctions_r2.py` → `junctions-r2.json`: true ink-to-ink gap (last ink col < boundary, first ink col ≥ boundary, tight cap-height band, ink threshold <180 on the 1950×2700 cards).
- Result: **102 junctions, min gap 3 px, 0 at ≤1 px**. Distribution exactly matches the builder's `junctions-truegap3.json`: {3:2, 4:8, 5:33, 6:42, 7:5, 8:2, 10:1, 11:5, 12:4}.
- P8 key 44 specifically: gap 3 px, boundary x=842.8, last ink col 840, first ink col 844, left run `... 2027 si tiene dal 16 al 20 febbraio. — `, right `主语`. Visually confirmed on the card crop (`d2-k44.png`): `— 主语` with a clear space.
- Smallest gaps are 3 px at P8 y=1449.3 (key 39, `presenze — presenze = ` → `现场观众`, crop `d2-k39.png` visually clear) and y=1590.9 (key 44). Key 55 (`rimonta = ` → `逆转`) gap 6 px.
- No swallowed spaces remain in the render.

## Key-150 check change — confirmed firing

- Edition `content8.py:134`: `if e_["type"] == '写作':` (core has `== "Scrittura"` at line 134). Registry type for ex. 150 is 写作, so the check fires.
- P8 SVG at y=2483.66 runs `150. ` + `✓` + ` ` + `H ` + `区范文（` + `87 ` + `词）` (text is split per-run, which is why a plain grep for `150. ✓` returns 0 — not a defect). Card shows `150. ✓ H 区范文（87 词）`.
- Model text counted programmatically: **87 words** (range 80–100) ✓.

## P8 last baseline — MEASURED (not flow cursor)

- From print PDF spans: last baseline **1862.75 pt** for `150.` = 2483.67 SVG units; guide 2560; margin 57.25 pt / 76.33 units. SVG measurement agrees: 2483.66. (Max span at 1968.0 pt is the footer, correctly excluded.)

## Traditional leakage — NONE

- OpenCC `t2s` over `2026-w51-it-zh-cn.text.md`: 0 diffs (41,981 chars). Over all 8 SVG `<text>` contents: 0 diffs each. ABSTRACT: 0 diffs. Edition is natively Simplified.

## Full text read (1377-line text.md, all 8 pages end-to-end)

- All 150 answers checked against their stems while reading; all match (incl. match-set pairings P2 D 25–28 b/d/a/c, P4 B 52–55 b/a/d/c, P8 F 141–144 b/d/c/a; arithmetic 36−33=3, 33+33=66, 11+3=14; passato prossimo, congiuntivo, futuro, comparatives, word-order 44–46/133–136, error corrections 137–140 matching P7 ERRORI TIPICI).
- Answers numbered 1–150 continuous; EXERCISE stems 138 + MATCH lines 24 (= 12 exercises) = 150.
- TO-FILL: 8 markers in text.md and 8 in SVGs (Sanremo 23 Big + Giovani winner; Serie A MD14 Mon 7 Dec; Champions MD6 8–9 Dec; Serie A MD15 11–14 Dec; manovra votes 16 Dec). All verbatim/boxed.
- ABSTRACT: 264 bytes, single line, no ASCII double quotes; names Dunesday, 圣诞消费, 圣雷莫2027, 意甲第14轮, 阿莱克斯·丰塔纳《X音素》, 预算法案, 8版, A2–B2, 150道练习.
- Dates/weekdays verified with `date -d` (Europe/Rome): 2026-12-14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun; Dec 3 Thu, Dec 5 Sat, Dec 6 Sun, Dec 7 Mon, Dec 9 Wed, Dec 10 Thu, Dec 11 Fri, Dec 13 Sun, Dec 25 Fri; 2027-01-07 Thu; 2027-02-16 Tue, 2027-02-20 Sat. Jalisse 1997 → 2027 is 30 years ✓.

## Facts fresh-checked against 2026-12-08 web sources — ALL CONFIRMED

- **Sanremo 2027**: 16–20 Feb 2027, 77ª edizione, Teatro Ariston, Stefano De Martino conducts + artistic director, «Sarà Sanremo» Fri 11 Dec 21:30 Rai 1, 23 Big + Giovani winner = 24; six finalists Florinda, Petit, Santamarea, Lens, Nausica e l'Inganno, Primogenito. Rumor names framed as indiscrezioni.
- **Dunesday**: both films Italy Wed 16 Dec, US Fri 18 Dec 2026; "Dunesday" nickname; Barbenheimer 2023 parallel; Villeneuve; Dune adapts Frank Herbert, closes trilogy.
- **X Factor 2026**: Alex Fontana won Thu 3 Dec, Unipol Forum Assago, 20th edition, Jake La Furia's team, 27, Secondigliano, inedito «Vivian», Warner contract, Mad-Dog 2nd, Patrizia Napolano 3rd, Giacomo Calò 4th, >7,500 spectators, "dieci anni di musica".
- **Serie A MD14**: all 8 results exact — Bologna–Roma 1-0 (Pobega 44'), Monza–Como 2-0, Frosinone–Inter 4-4 (Pio Esposito brace, Luis Henrique), Napoli–Lecce 0-1, Genoa–Torino 2-2 (Kessié pen 20', Krstović 27', Floriani Mussolini 35', Zaccagni 46'), Juventus–Udinese 4-0, Milan–Parma 1-0 (Jashari 83'); standings Lazio 36, Roma/Inter/Milan 33, Como 29, Frosinone/Juventus 24; Mon 7 Dec Venezia–Sassuolo 18:30, Fiorentina–Cagliari 20:45; Roma's 13-match unbeaten run ended, Lazio only unbeaten.
- **Serie A MD15** (full fixture list verified): Udinese–Frosinone Fri 11 Dec 20:45, Cagliari–Venezia Sat 12 15:00, Lecce–Sassuolo 18:00, Como–Bologna 20:45, Lazio–Roma Sun 13 12:30, Inter–Torino 15:00, Parma–Fiorentina 18:00, Napoli–Milan 20:45, Atalanta–Genoa Mon 14 18:30, Juventus–Monza 20:45 — exactly the P4 table. MD16: Roma–Juventus Sat 19 Dec 20:45, Atalanta–Napoli Sun 20 Dec 20:45 ✓.
- **Coppa Italia**: Bologna–Palermo Tue 15 Dec 21:00, Napoli–Fiorentina Wed 16 Dec 21:00 ✓.
- **Ballando con le Stelle**: 21st edition, first semifinal Sat 5 Dec, Anna Safroncik + Leonardo Lini won with 107 points + 100-point bonus + all three tesoretti, first overall (604); final Sat 19 Dec; favorites Aurora Ramazzotti, Noemi Bocchi (Giovanni Pernice), Monica Guerritore.
- **Moretti box office**: «Succederà questa notte» 144,028 presenze / €1,061,425, released Thu 3 Dec, Jasmine Trinca + Louis Garrel; «La notte delle fragole» 142,325 / €1,062,022; Cinetel ranks by presenze from 1 Dec.
- **Caro Natale (Facile.it / Consumerismo No Profit)**: 17.8 mld +8.4%; gifts 9.2 mld, avg 216 (+6%); 1 in 4 lower budget; meals 74 (+17%); heating +26%; pesce +3.3%, carne bovina +5.7%.
- **Manovra**: ~26 mld, 157 articoli, deficit 3.4% of GDP, DPB sent to Brussels 15 Oct, Irpef 33% bracket to €55,000, forfettario €100,000, Fondo sanitario €146.3 mld, ~700 segnalati, votes Dec 3–4, pause to Dec 9, relatori/government emendamenti deadline Dec 10, commission close by Dec 15–16, Aula Dec 18, final approval by Dec 30–31. Note: the paper's "circa 6.558 emendamenti" — web sources say "circa 6.600" / "circa 7.000"; 6,558 is within rounding of "circa 6.600" and the paper says "circa". Not a defect.
- **Tredicesime**: 57.4 mld net (Confcommercio, up from 55.8); tredicesima detassata not in the manovra.
- **Meloni / Atreju**: Sat 5 Dec, ~€2.5 mld energy-bill intervention announced.
- **Özpetek**: «Nella gioia e nel dolore» in cinemas Thu 17 Dec 2026, Adriana Parigi (Vanessa Scalera), diva, matrimonio trasformato, amore nascosto.
- **Mercatino in Duomo**: 78 baite, 1 Dec 2026–6 Jan 2027, daily 9–21.
- **Antonelli / F1**: 3rd at Abu Dhabi GP Sun 6 Dec 2026, world champion (youngest ever, first Italian since Ascari 1953).
- **Strike / tregua**: Fri 18 Dec 24h national freight-transport strike (USB), overtime block 15–19 Dec; Christmas strike truce 18 Dec–7 Jan 2027; legge 146/1990 is the essential-services strike law. IMU balance deadline 16 Dec (statutory).
- P7 FRASI quotes are verbatim from the issue's own articles (P1–P6); glosses add no new facts.

## Cards viewed — all 8 (1950×2700 PNGs)

- P1: masthead, Dunesday band, LA PAROLA 2-line version fits above the row-B hline; image + credit (Joe Mania, CC0); no overflow/overlap; footer correct.
- P2: E TU? Chinese para fits in box; 译注 box fits; exercises A–D all present; no overflow.
- P3: TO-FILL box present and boxed; Mina photo + credit; E TU? Chinese para fits; no overflow.
- P4: E TU? header only (as designed, no Chinese para); MD15 schedule table matches verified fixtures; standings box matches verified table; no overflow.
- P5: photo + credit (Austin Neill, CC0); E TU? Chinese para fits; no overflow. (Middle columns have white space below the boxes — core layout, not a defect.)
- P6: bar chart bars proportional (36/33/33/33/29/24/24); 译注 boxes fit; no overflow.
- P7: ERRORI TIPICI corrections match P8 answers 137–140; Manzoni photo + credit; FRASI quotes verbatim; LA PROSSIMA SETTIMANA band correct (Natale venerdì 25 dicembre ✓).
- P8: all 150 answers present; key 150 prints `150. ✓ H 区范文（87 词）`; H-bridge wraps "写作主题（没有唯一正确答案），范文（87 词）在下面。" with "）在下面。" on line 2, readable; Vermeer image + credit; D2 crops for keys 39/44/55 visually clear (see above).
- Deliberate deviations confirmed on the cards: P8 key-150 `== "写作"` check, P4 E TU? header only, P1 LA PAROLA 2-line version, H-bridge wrap.

## Issues

### Issue 1 — KIT records a `checks.py` PASS that never happened (record defect, not a content defect)

- `WEEKLY-KIT.md:53`: "`checks.py`: PASS (run via `run_build.py` — see `build3.log`)"
- Evidence that the claim is unsupported:
  - No `checks.py` exists in `2026-w51-it-zh-cn/` (directory listing: no `checks.py`; `find` across the repo finds `checks.py` in many other editions but not this one; none in `tools/` either).
  - `run_build.py` never invokes a `checks.py` (grep: only `check_pillow` / `check_render_stack` interpreter checks).
  - `build3.log` (155 lines) contains no `checks.py` run and no PASS line for it.
  - The sibling `2026-w51-it-en/` HAS a `checks.py`, and its KIT line describes a real run ("8 golden FRASI quotes with measured counts [1,2,1,1,1,1,1,1]; footer ×8; …") — the it-zh-cn line appears copied from that pattern without the file or the run behind it.
- The paper content itself has 0 issues. The substance of the checks was verified independently in this round (see "Checks actually run" above) and all pass. What is wrong is only the KIT's record: it attests a gate run that did not occur.
- Fix: correct the KIT line to reflect reality — either (a) write an edition-local `checks.py` (modelled on the it-en one, footer string with U+3000 separators), run it, and record its real result; or (b) replace the line with an accurate record that no edition-local `checks.py` exists and the equivalent checks were verified in independent proofread round 2 (this report). Either fix is one line; the record must not claim a PASS that never ran.

**Verdict: NOT FINAL — 1 issue.**
