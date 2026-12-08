# Proofread Round 2 — Independent — 2026-w51-it-zh-tw (build 3)

- **Edition:** `2026-w51-it-zh-tw` — Italian target, Traditional Chinese reader-native
- **Build under review:** build 3 (SVGs 2026-12-08 09:09–09:11)
- **Proofreader:** independent round 2; did NOT build this edition
- **Date of review:** 2026-12-08
- **Method:** every gate re-run by me in a scratch copy (`scratch-proof-it-zh-tw-r2-dec08/`, under `~/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/`); the edition directory was never written to. All 8 cards viewed in full. All facts fresh-checked against 2026-12-08 sources. Round 1 (`proofread-round1.md`) was read only as a claim to verify, never as evidence.

## 1. SHA / size verification — ALL MATCH

| File | Size | sha256 | Claim |
|---|---|---|---|
| `La-Lucerna-VOL8-it-zh-tw.pdf` (print) | 644,963 B | `f05181818229b19676a3df8a6d009869546fa73f6deb143567d06f7fedbe0a12` | match |
| `La-Lucerna-VOL8-it-zh-tw.web.pdf` | 1,353,842 B | `64286554d9e8957269b5fef8185d534ba9bba0e99a3119c8b5ad9c2f13217272` | match |
| `2026-w51-it-zh-tw.text.md` | 48,920 B | `9e5398d18b58cb65a5820ab371badf834ba6ae23985124c62d8546f12db1d24c` | match |
| `ABSTRACT.txt` | 265 B | `36a1013bacadd92f24999e1edc2d6ab18c99a5d8f1006d83410ec4daefa69009` | match |

SVG hashes (first 16) — all 8 match WEEKLY-KIT.md §5/§6:

| Page | sha256 (first 16) |
|---|---|
| p1-prima | `c9bf8e36729a9513` |
| p2-vita | `b26f79e7015188dd` |
| p3-cultura | `e25cbd5846f9d275` |
| p4-sport | `b488b7bd73d40022` |
| p5-giovani | `c87f4878c8ea414b` |
| p6-approfondimento | `eb2cd09f6c00bda8` |
| p7-lingua | `7416a537098db459` |
| p8-valutazione | `02705c1d06a5e471` |

Card PNG hashes (first 8) — all 8 match KIT: `a6d85e58`, `c484abee`, `f5abf7e4`, `8a1830b4`, `3f5ed050`, `32c11cc2`, `d9ecdfce`, `d3cf6035`.

Final re-verification after all gate runs (`final-verify-r2.log`): all four file hashes, all 8 SVG hashes and all 8 card hashes unchanged; SVG mtimes still 09:09–09:11. Nothing moved.

## 2. Gates re-run by me — ALL GREEN

All runs in scratch copy `scratch-proof-it-zh-tw-r2-dec08/work/` (tools venv python). Builder's logs are cited only where my own log is byte-identical to them.

| Gate | My log | Result |
|---|---|---|
| `run.py` repro | `run-r2.log` | rc=0, TOTAL **150** (A2 46 / B1 71 / B2 33; P1 10, P2–P6 18 each, P7 12, P8 38; 完成句子 62 / 單選 61 / 詞彙配對 12 / 造句 7 / 判斷對錯 3 / 找錯誤 4 / 寫作 1; model words 87), **0 FLOW OVERFLOW / 0 HEAD TOO WIDE / 0 NOSPACE**. Log byte-identical to builder `build3.log`. Repro SVGs byte-identical 8/8 to edition SVGs. Col ends identical to build 2 (P2 1329.75, P3 1319.9, P4 1112.95, P5 1294.9, P6 1096.5, P7 1530.5, P8 flow ended y=2484) — x-shifts only, no reflow, as claimed. |
| `checks.py` | `checks-r2.log` | **PASS** — see §3 adjudication |
| freeze baseline | `freeze-baseline-r2.log` | 8/8 OK, core hashes reproduced, core untouched |
| freeze diff | `freeze-diff-r2.log` / `.json` | identical to builder `freeze-diff3.log`: added CJK 2562, added Latin 272 (p1 143/9, p2 208/5, p3 173/3, p4 133/3, p5 160/5, p6 146/4, p7 352/28, p8 1247/215) |
| freeze adjudication | `adjudicate-r2.log` | **PASS**: UNEXPLAINED ADDED 0, UNEXPLAINED REMOVED 0, added CJK chars not in any map new side [] |
| p8 extract | `p8-extract-r2.log` | 150/150 noted |
| p8 compare | `p8-compare-r2.log` | **CLEAN**: missing=[], extra_count=0, uncertain=[], keydiff=[] |
| occlusion | `occlusion-r2.log` / `.json` | selftest OK (all 6 planted classes fired, clean controls silent); 0 flags, core 0, NEW vs core 0 |
| spill | `spill-r2.log` | 29 boxes, 109 candidates, **0 SPILL**, 109 OBSERVE |
| boxtitle | `boxtitle-r2.log` | 24 titles, 242 body lines, **0 DEFECT**, 0 OBSERVE, 0 marginal |
| head check | `headcheck-r2.log` | **HEAD CHECK PASS**, 0 defects |
| print==web text identity | `print-r2.txt` / `web-r2.txt` (+ layout) | print == web, plain AND layout, byte-identical |
| key 150 | `content8.py:106` | `== "寫作"` confirmed; model text 87 words verified by Python split in both ED and core `content8.py`; MODELO strings byte-identical between ED and core |

## 3. checks.py adjudication — REAL SCRIPT, REAL RUN, KIT CITATION LOCATION IMPRECISE

This was the key attestation question. Findings:

- **Locations.** No `checks.py` and no `checks3.log` exist in the edition directory, and none in `tools/`. Both live only in the builder's scratch dir `hidden_files/w51/scratch-fanout-it-zh-tw-dec08/` (`checks.py`, `checks3.log`). Sibling `it-en` does have an edition-local `checks.py`; `it-zh-cn` has none anywhere. So KIT:52's line "`checks.py`: PASS (`checks3.log`)" is imprecise as a file-location citation — it reads as if the files are edition-local, as in it-en.
- **The script is real and edition-specific.** I read `checks.py` in full: it hardcodes the `ED`/`CORE` paths to THIS edition and core-it, and checks 8 FRASI quotes verbatim vs core, badge counts (8 each), forbidden strings (`2026-w51`/`W51`/`TODO` = 0), `TO-FILL` count = core (8), and page lines 1–8 each once.
- **The run is real and reproduces.** I copied it to my scratch as `checks-r2.py` and re-ran it with the tools venv python: rc=0, output **byte-identical** to the builder's `checks3.log` (`CHECKS PASS`). Timestamps corroborate a real build-3 run: build-3 SVGs 09:09–09:11, `build3.log` 09:11, `checks3.log` 09:13 on 2026-12-08.
- **Conclusion.** This is NOT the it-es / it-zh-cn / it-ru false pattern (a PASS line copied from the it-en pattern without the file or the run behind it). A real script and a real run exist and reproduce. The PASS itself is verified by my own re-run. The KIT line's imprecision is a documentation-precision observation (see §13, observation 1), not a content defect and not a blocking issue. I do not repeat a bare "checks.py: PASS" line without this qualification.

## 4. Print-PDF compression chain — VERIFIED BY MY OWN RE-RUNS

- Builder intermediates exist: `fat3.pdf` 12,303,405 B and `pre-dedup3.pdf` 1,657,370 B (09:49).
- My own `pdftotext` (plain + layout) on the edition print PDF, web PDF, `fat3.pdf`, and `pre-dedup3.pdf`: **print == fat == pre-dedup == web**, plain AND layout, all byte-identical. My extracts equal the builder's `print3-dedup.txt` / `web3.txt`.
- My re-run of the chain: `tools/jpeg_passthrough.py` on `fat3.pdf` → my `slim-r2.pdf` = **1,657,370 B exactly** (sha differs from builder's `pre-dedup3.pdf` — expected PDF-writer nondeterminism; size identical). `tools/font_dedup.py` on my slim copy → `dedup-r2.pdf` = **644,963 B exactly**, same merge details as claimed (4 families: NotoSansCJKtc-Bold 8→1, 81 glyphs, tag EBFJIJ; NotoSansCJKtc-Regular 8→1, 269 glyphs, CRLECU; NotoSerifCJKtc-Bold 1→1, 6 glyphs, RNOWXV; NotoSerifCJKtc-Regular 4→1, 334 glyphs, EXNJFR; 8/8 pages remapped), text/layout byte-identical to the edition print PDF. (My `dedup-r2.pdf` sha `9835c48e…` differs from the edition's `f0518181…` despite identical size and merge — PDF-level nondeterminism, not a problem.)
- Attestation gap: no build-3 font-dedup log exists in builder scratch (only `font-dedup.log` 09:07, build 2, output 645,005 B). My `font-dedup-r2.log` now supplies the build-3 dedup evidence. See §13, observation 2.

## 5. P8 last baseline — MEASURED

Measured from PDF span origins (PyMuPDF) and cross-checked against SVG text y:

- Key 150 span origin y = **1851.6289 pt = 1851.63 pt**; ×(2700/2025) = **2468.84 SVG units**; inside the 2560 guide, margin 91.16 units. SVG agrees: key-150 runs at y=2468.84 (`150. ` + `✓` + ` ` + `H ` + `區範文（` + `87 ` + `詞）`). Core's key 150 is at y=2515.62 (long form `Testo modello nel riquadro H (87 parole)`).
- **Lowest answer baseline on the page differs from key 150:** key 37's note line at y=1902.3 pt = **2536.4 SVG units** (SVG: `37. indiscrezioni — indiscrezioni = ` + `關於名單的非官方消息` at y=2536.4). Still inside the 2560 guide (margin 23.6 units). Same y in core (core's key-37 note is Italian at the same y), so this is inherited core layout, not a fan-out regression.
- Footer: `— 第8版 —` at 1900.32 pt; `La Lucerna 義大利語週報 VOL.8 …` at 1968 pt = 2624 SVG units. No intrusion; clearance from lowest answer line to footer baseline ≈ 65.7 pt.
- P8 min font size = **9.75 pt** (matches KIT floor).

## 6. D2 junction scan — MY OWN SCRIPT, VERIFIED

Fresh script `d2_scan_r2.py` (true ink-gap method, tight cap-height band, threshold <180, on edition cards):

- Space-boundary junctions: 150 total; 52 are U+3000-head rows; excluding them = **98, min gap 3 px, 0 at ≤1 px** — exactly matching the builder's claim.
- Gap distribution: 0:20, 3:2, 4:9, 5:39, 6:34, 7:5, 8:2, 11:3, 12:4, 18:16, 20:1, 23:1.
- All 20 gap-0 rows are U+3000 heads (band/masthead heads at y=142/168/616/814.3/1022.5/1140/1201.7/1352/2448). Crop-verified 4 as scan artifacts with clear full-width gaps visible: p1 y=616 `LA NOTIZIA　頭條`, p4 y=1140 `IL PROGRAMMA DELLA 15ª GIORNATA　第15輪賽程（12月11–14日）`, p7 y=1022.5 `LA PAROLA　本週生詞` (right column x≈1461.5; first crop missed it, second crop `r2-d2-p7-parola1022b.png` confirmed), p2 y=142 `VITA　生活`. Crops saved as `r2-d2-*.png` in my scratch.
- **Key 44 adjudicated myself:** gap 3 px, left `…dal 16 al 20 febbraio. — ` right `主語` (bx 842.8, y=1590.9); crop `r2-d2-p8-key44.png` shows `44. Sanremo 2027 si tiene dal 16 al 20 febbraio. — 主語 + 動詞` properly spaced. (Build-2 defect was 0–1 px; fixed in build 3.)
- No-space abutments: 119, min 0, 39 at gap≤0 — by design (no space in source, e.g. `Avengers同日上映`, `（passato prossimo）`); same strings/rendering as sibling it-zh-cn FINAL; not gated, not fixed.

## 7. Keys 1–150 vs stems — ALL VERIFIED

- First attempt at reconstructing P8 key lines merged the 3 answer columns (wrong: 102 ED vs 115 core keys). Redid column-aware (4 x-bands, y-grouping, continuation lines attached): **150/150 in both, 0 missing/extra** (`keys-ed-r2.txt`, `keys-core-r2.txt`, `key-compare-r2.log`).
- Answer-token comparison vs core: exactly **1 mismatch — key 150** (the documented deliberate deviation, `150. ✓ H 區範文（87 詞）` vs core's long form). All other 149 answer tokens byte-match core.
- I read all 150 ED key lines against the stems/articles I viewed: all correct, including verb conjugations (16–20, 40–43, 60–64, 76–79, 93–96, 101–112), arithmetic (56 più 36>33; 57 meno 24<29; 85 C 36−33=3; 86 B 33+33=66; 87 B Como 29, 5th), match items (25–28, 52–55, 70–75, 141–144), error corrections (137–140), and dialogue (145–149). Spot examples: key 11 `17,8`, 12 `216`, 13 `74`, 14 `16`, 15 `18`, 24 A +26%, 29 B 11 dicembre venerdì, 30 A 23 Big, 31 B 24º Campione, 65 A 3 dicembre giovedì, 69 B 100 punti bonus, 80 Vero, 81 Falso (not Roma), 82 Falso (Anna in testa, not ultima), 90 A 6,558, 91 A 15 ottobre, 92 B 2.5 miliardi, 98 deficit 3.4% GDP, 100 scaglione art. 9, 129 B Giulia va a vedere Dune, 130 A Marco giovedì 17 → Özpetek.

## 8. Dates / weekdays — ALL VERIFIED (`date -d`, Europe/Rome)

2026-12-16 Wednesday (義大利12月16日週三), 2026-12-18 Friday (美國12月18日週五), 2026-12-17 Thursday (Özpetek), 2026-12-19 Saturday (Roma–Juventus 20:45), 2026-12-11 Friday (Sanremo Big reveal), 2026-12-03 Thursday (X Factor final), 2026-12-07 Monday (MD14 Monday games), issue 2026-12-14 Monday – 2026-12-20 Sunday, 2026-12-25 Friday (P7 "Natale venerdì 25 dicembre"). MD15 schedule weekdays match (11 Fri, 12 Sat, 13 Sun, 14 Mon); Coppa Italia 15 Tue / 16 Wed match.

## 9. Fresh fact-checks vs 2026-12-08 sources — ALL CONFIRMED

I checked every factual claim against live sources (not the builder's checks):

- **Dunesday:** both films in Italy Wed 16 Dec 2026, US Fri 18 Dec; "Dunesday" term from Villeneuve's TIME interview 27 Nov; Barbenheimer parallel; Dune previews 15 Dec, 3-week North-America IMAX exclusivity (cinefilos.it, ilcineocchio.it, culturera.com, wonderchannel.it, showblitz.it, universinet.it).
- **Serie A MD14:** every score confirmed — Lazio–Atalanta 2-2 (Kessié pen 20', Krstović 27', Floriani Mussolini 35', Zaccagni 46'), Frosinone–Inter 4-4 (Inter back from 4-1 down; Pio Esposito brace + Luis Henrique), Juventus–Udinese 4-0, Bologna–Roma 1-0 (Pobega 44'), Monza–Como 2-0, Napoli–Lecce 0-1, Genoa–Torino 2-2, Milan–Parma 1-0 (Jashari 83'); Lazio 36 pts top, Roma/Inter/Milan 33; Juventus 24 = Frosinone 24. Monday 7 Dec games (Venezia–Sassuolo, Fiorentina–Cagliari) correctly left TO-FILL (one source reports Venezia 2-1 Sassuolo, but the paper predates/does not claim it — not a discrepancy).
- **X Factor Italia 2026:** Alex Fontana won, 20th edition, final Thu 3 Dec at Unipol Forum Assago, 7,500+ spectators, Jake La Furia's team, inedito «Vivian», Warner contract, Mad-Dog 2nd, Patrizia Napolano 3rd, Giacomo Calò 4th, 27yo from Secondigliano, "dieci anni di musica" (ecampania.it, billboard.it, it.wikipedia.org, sisal.it, metrotoday.it, radioglobo.it).
- **Antonelli Abu Dhabi:** 3rd at Abu Dhabi GP Sun 6 Dec 2026, Verstappen won, Piastri 2nd; Antonelli world champion (youngest, first Italian since Ascari 1953; title secured earlier in Mexico). Paper's wording is consistent (formula1.com, oasport.it, f1grandprix.motorionline.com).
- **Sanremo 2027:** 16–20 Feb 2027, Teatro Ariston, 77th edition, De Martino conductor + artistic director, «Sarà Sanremo» Fri 11 Dec 21:30 Rai 1, 23 Big + Giovani winner = 24th spot, six Giovani finalists exactly as in the paper (Florinda, Santamarea, Petit, Primogenito, Nausica e l'Inganno, Lens); rumored names Annalisa/Tananai/Emma/Irama/Ghali/Angelina Mango/Jalisse (1997 winners) correctly framed as indiscrezioni (allmusicitalia.it, gazzettadipantelleria.it, culturera.com).
- **Ballando con le Stelle:** Anna Safroncik + Leonardo Lini won first semifinal Sat 5 Dec, all three tesoretti to the same couple (unprecedented), 100-point bonus, top of general ranking (604 pts), final Sat 19 Dec, second semifinal Sat 12 Dec, Milly Carlucci host (ilcorrieredibologna.it, fattitaliani.it, kisskiss.it).
- **Moretti box office:** «Succederà questa notte» 144,028 presenze / €1,061,425, weekend 3–6 Dec, with Trinca + Garrel, out 3 Dec; «La notte delle fragole» 142,325 / €1,062,022; Cinetel from 1 Dec ranks by presenze, not incassi — exact to the euro (corrierealpi.it/ANSA, cinecittanews.it, vivere.it, boxofficebiz.it).
- **Manovra 2027:** DPB, +0.8% growth 2027, deficit 3.4% GDP, ~€26bn, CdM approval 28 Oct, Irpef art. 9 33% to €55,000 (from €50,000), forfettario €100,000, Fondo sanitario €146.3bn, final approval deadline 31 Dec 2026 (senato.it dossier, treccani.it, admiralmarkets.com, tradingcenter.it). Emendamenti confirmed exactly: 6,558 deposited, 700 segnalati (161 FdI / 88 Lega / 82 FI / 33 NM), 1,700+ inammissibili, ~100 riammessi, votes 3–4 Dec resuming 9 Dec, commission close by 16 Dec, Aula 18 Dec (nuovatecnologie.it, businessonline.it, jamma.it, futureproofsociety.it, online-news.it).
- **Caro Natale Facile.it + Consumerismo No Profit:** €17.8bn total +8.4%, regali €9.2bn, avg €216/person +6%, cenoni €74/person +17%, riscaldamento +26% (€1,016 Oct–Mar), 1 in 4 (25%) budget lower than last year — all confirmed (facile.it, borsaitaliana.it/Radiocor, foodaffairs.it).
- **Sciopero / tregua natalizia:** autotrasporto merci 24h Fri 18 Dec (USB), overtime block 15–19 Dec, franchigia from 17 Dec (TPL) / 18 Dec (rail/air) to 7 Jan 2027, legge 146/1990 — all confirmed (informatrieste.eu, traveltourister.com, sindacato.it, napolike.com).
- **Not separately confirmed, no contradiction found:** "57,4 miliardi netti" tredicesime; "78 baite" Mercatino di Natale in Duomo Milano; panettone €5.49–13.99/kg; food-price rises patate +10.4% / carne +5.7% / pesce +3.3% / agrumi +2.4%; "157 articoli" manovra. These appear in the paper's own text; the searches above found no contradiction.

## 10. Traditional-Chinese-only claim — SUBSTANCE VERIFIED, TASK-BRIEF PHRASING CORRECTED

- OpenCC: no binary installed; python `opencc` exists in `tools/venv` (opencc_python_reimplemented).
- My t2s run (`opencc-r2.log`): t2s DOES change all 10 files (text.md 800 chars, ABSTRACT 27, SVGs 35–359 chars) — as expected for genuine Traditional text. **The task brief's phrasing "OpenCC t2s 0 diffs" is literally incorrect and must NOT be repeated as stated.** (Neither KIT nor round 1 mentions OpenCC; the phrasing comes from the task brief/coordinator summary, not from a KIT attestation line.)
- Correct test is s2t (`opencc-s2t-r2.log`): 0 replacements in ABSTRACT + all 8 SVGs; 1 replacement each in text.md and p8 SVG, both the character 里 inside "拿坡里" (Napoli) — correct Traditional transliteration usage, an s2t false positive (OpenCC maps 里→裏 by default). Conclusion: **ZERO genuine Simplified leakage.**
- Native-TC evidence (not converted from it-zh-cn): ED uses Taiwan transliterations (拿坡里, 艾力克斯·方塔納, 維倫紐瓦, 聖雷莫, 奧茲佩特克, 塞孔迪利亞諾, 薩弗隆奇克) vs zh-cn mainland ones (那不勒斯, 阿莱克斯·丰塔纳, 维伦纽瓦, 圣雷莫); grep confirms zero zh-cn transliteration strings in ED content/SVGs. ED keeps «Dune» where zh-cn uses 《沙丘》. Builder scratch contains no opencc log/script.
- Italian correctness: grammar columns on P7 verified correct (futuro semplice; congiuntivo after è bello che / spero che / penso che, indicativo after so che; periodo ipotetico se+congiuntivo imperfetto → condizionale; «Se avrei tempo» marked wrong). Article Italian read in full on all 8 cards — no errors found. (One correction to my own visual misread: I first read P5 as "Noemi Bochi" from the card image; source grep proves the text is "Noemi Bocchi" in both ED and core `content56.py:20`.)

## 11. TO-FILL / internal labels / ABSTRACT / text.md

- **TO-FILL:** 8 markers in SVG text (`tofill-labels-r2.log`), all in the 5 KIT items' locations (P3 Sanremo reveal ×3 contexts, P4 MD14 Monday games ×2, P4 MD15 results ×1, P4 UCL MD6 ×1, P6 Manovra 16 Dec votes ×1); all boxed/unfilled, no invented data. text.md also has 8 TO-FILL.
- **Internal labels in SVG text:** 0 for `2026-w51`, `W51`, `TODO`, `SOP`, `proofread`, `FIX-LOG`, `checks.py`, `lint`, `cover`, `XXX`, `Lorem`.
- **ABSTRACT.txt:** single line, 265 B, TC, practice-framed (`150道以本週話題為素材的練習與答案` — approved phrasing, not the banned "用新聞學" phrasing), content matches edition (Dunesday, 聖誕消費, 聖雷莫2027, 義甲第14輪, X Factor, 預算法案, 8版, A2–B2, 150道).
- **text.md export header (observation, not a blocking issue):** text.md contains `2026-w51` once — in the export header line 3 (`Edition \`2026-w51-it-zh-tw\` — Italian text with Chinese (Traditional) explanations. Exported from the production source manuscript (build-dir sources)…`), plus "Target: Italian. Reader language: Chinese (Traditional) (zh-tw)…" and "Source manuscript export…" lines. This header is the STANDARD export format from `export_text.py` (lines 137–144) and appears identically in siblings it-en, it-zh-cn, it-es, it-fr, it-de (it-en/it-fr omit the Target/Source-manuscript lines but keep the Edition line). The core's text.md has no such header. The header carries the week slug and production-process wording into a reader-facing site-body file; it is a shared-export-format property, not specific to this edition. See §13, observation 3.

## 12. Visual inspection — ALL 8 CARDS VIEWED IN FULL

- **P1:** masthead, headline, Dunesday article, word gloss 2 lines (`「il Dunesday」：Dune與Avengers同日上映。義大利12月16日週三，美國12月18日週五。`), no divider crossing; schedule, IN QUESTO NUMERO, IN BREVE, QUIZ LAMPO, dune image + caption. Clean. Build fix 1 confirmed visually.
- **P2:** Caro Natale feature, LA FRASE PER RICORDARE, LA SETTIMANA SCORSA, LO SAPEVI?, E TU? box WITH TC follow-up (build fix 2 confirmed visually: `聖誕禮物你花多少錢？寫兩句義大利語寄給編輯部，最好的將登載在第9期第7版（讀者來信）。`), mercatino image, LA TREGUA DI NATALE, ESERCIZI. Clean. E TU? cites VOL.9 p.7 — explains the `(VOL.9)` added-Latin string.
- **P3:** Sanremo, Özpetek, I 23 BIG (TO-FILL) boxed, IL CINEMA ITALIANO VINCE, IL PROGRAMMA, E TU?, Mina photo, ESERCIZI. Clean.
- **P4:** Serie A, MD15 schedule table, LA CLASSIFICA, E TU? head-only as designed (no TC paragraph — KIT deliberate deviation; col3 ends 1112.95, schedule table starts ty=1140), stadio image, ESERCIZI. Clean.
- **P5:** Alex Fontana feature, IL PIANO DELLA SETTIMANA, I GIOVANI IN NUMERI, E TU?, concerto photo, ESERCIZI. Clean. (Middle column has whitespace below the 譯註 box — column ends early, design, not a defect. Same on P3.)
- **P6:** Manovra feature, LA STRADA DELLA MANOVRA, LEGGERE I NUMERI, Serie A bar chart (bars match classifica 36/33/33/33/29/24/24), I NUMERI DELLA MANOVRA, ESERCIZI. Clean.
- **P7:** three grammar columns, ERRORI TIPICI, LA PAROLA, LETTERE DEI LETTORI, Manzoni portrait, FRASI DELLA SETTIMANA, LA PROSSIMA SETTIMANA (VOL.9). Clean.
- **P8:** VALUTAZIONE E RISPOSTE, sections A–H, model text (範文), Vermeer lettera image, RISPOSTE keys in 3 columns ending key 150. Clean.
- No overflow, overlap, footer intrusion, or truncated text on any card.

## 13. Whole-KIT attestation sweep + observations

Every cited number re-derives: file SHAs/sizes, SVG/card hashes, run totals, freeze totals, p8, occlusion, spill (29 boxes/109 candidates), boxtitle (24 titles/242 lines), head check, P8 baseline, D2 numbers, model words 87, TO-FILL counts, col ends (build 3 == build 2 exactly). Every cited log exists in builder scratch (`build3.log`, `headcheck3.log`, `checks3.log`, `freeze-diff3.log/.json`, `adjudicate-freeze3.log`, `export.log`, `p8-compare3.log`, `p8-extract3.log/.json`, `occlusion3.log/.json`, `spill3.log`, `boxtitle3.log`, `junctions-truegap3.log`, `svg-sha256-build3.txt`, `svg-sha256-after-render3.txt`, `render3.log`, `render3b.log`, `print3-dedup.txt`, `print3-fat.txt`, `print3-prededup.txt`, `web3.txt`, layout extracts, `freeze-baseline.log`). The misdirected P5-date scope note from round 1 was checked negative by the builder and its FIX-LOG entry removed per coordinator correction — nothing to re-check (the three items belong to the Chinese-target core's P5 and don't exist in this Italian-target edition).

Three documentation-precision observations — none is a content defect, none is counted as an issue:

1. **checks.py citation location (§3):** KIT:52 reads as if `checks.py`/`checks3.log` are edition-local (as in it-en); both live only in builder scratch. The PASS itself is verified by my own re-run.
2. **No build-3 font-dedup log:** only `font-dedup.log` 09:07 (build 2, output 645,005 B) exists in builder scratch. My `font-dedup-r2.log` now supplies the build-3 dedup evidence (644,963 B, same merge details).
3. **text.md export header (§11):** the standard `export_text.py` header carries the week slug (`2026-w51-it-zh-tw`) and production-process wording into a reader-facing site-body file. Shared across siblings, not specific to this edition; flagged for the parent/coordinator to adjudicate, not counted as a blocking issue.

No other unsupported attestation line found.

## 14. Issues

None. 0 issues found in content, gates, visuals, facts, or attestation substance.

**Verdict: FINAL — 0 issues.**
