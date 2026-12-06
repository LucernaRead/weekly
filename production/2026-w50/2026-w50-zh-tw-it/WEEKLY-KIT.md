# Lucerna Weekly — VOL.7 Traditional Chinese × Italian (W50 zh-tw-fanout-D)

## Edition identity

- **Pairing:** zh-tw × it — Traditional Chinese text, explanations in Italian.
- **Issue week:** Monday 2026-12-07 to Sunday 2026-12-13 (VOL.7; from `production/volumes.json`, already allocated).
- **Slug:** `2026-w50-zh-tw-it`. Edition dir: `production/2026-w50/2026-w50-zh-tw-it/`.
- **Masthead:** Lucerna (no article — Chinese is article-less), UnifrakturMaguntia 147pt.
- **Top strip (P1):** left `VOL.7　繁體中文版`, centre `台灣　香港　Taiwan e Hong Kong`, right `2026年12月7日至12月13日` (same as core).
- **Edition line (P1, 27pt bold, OLIVE):** `繁體中文週報　VOL.7　耶誕演唱會　聖誕市集　大雪` (same as core).
- **Badge line (P1, 16pt, GREY):** `繁體中文正文　義大利語講解` — the reader-language name is the only new Chinese in this edition (see freeze adjudication below).
- **Format:** 8 pages (a multiple of 4), 1462.5×2025 pt (1950×2700 px), 4 columns, newsprint paper #fbfaf6. Same layout, images, charts and exercise registry as the zh-tw core.
- **Traditional Chinese is natively produced for the Taiwan/Hong Kong ecosystem.** It is not converted or transcoded from any Simplified edition; Simplified and Traditional are independent editions that are never translated into each other. No zh-cn text was copied or converted anywhere in this build.

## Fan-out method

- Sources were built 2026-11-30 by the zh-tw fanout-B wave from the then-current core (pre-fix core) via AST literal replacement (W49 reuse + native new writing for the gaps); this run synced them to core-zh-tw **build 10** with 13 line-anchored edits per edition (script `sync_to_build10.py` in `hidden_files/w50/scratch-zh-tw-fanout-d/`, every edit asserted on its exact line, residual sweep clean). Only the explanation layer differs from the core: glosses, exercise notes, box second lines, P8 key notes, badge, footers and section labels are rewritten in Italian; all Traditional Chinese target text, exercise stems, numbers, dates and facts are byte-identical to core build 10.
- Content modules run only via the single one-process driver `run.py`, never standalone.
- `.text.md` is exported from this edition's own SVG text layer (source-side, never from PDF) and contains the full P8 answer keys (Page 8 — Test and keys, keys 1–150 + model answer).

## Sync to core build 10 (this run, 2026-12-05)

Core build 10 differs from the pre-fix core the sources were built from in exactly three fixes (FIX3/FIX4/FIX5 logs); all 13 spots applied, verified by AST literal alignment core-vs-edition (0 remaining target-language diffs):

1. Light show (fix3, build 8): P3 para 「每天晚上7點到11點」→「每天晚上6點到11點」; WinterFest file box 「燈光秀：19:00到23:00」→「燈光秀：18:00到23:00」.
2. TO-FILL cream-box heights (fix4, build 9): P2 「本週天氣（待補）」 box 300 → 370; P5 「現場與得獎（待補）」 box 300 → 350.
3. Golden Horse 63 《雙囍》 (fix5, build 10): competition awards 4 → 3, tied-most with 《功夫》. Target-language spots take the core wording verbatim (para, Q38 stem, match option, film file); keys re-derived (Q29 B→A, Q38 "4"→"3", Q119 C→A); reader-language notes/gloss freshly translated in the edition's existing phrasing — gloss, Q29/Q38/Q119 notes: 「《雙囍》 ha vinto 3 premi, a pari merito con 《功夫》: il numero più alto di quest'edizione.」; match answer: 「雙囍 — 3 premi ai Golden Horse 63, a pari merito con 《功夫》.」
4. TO-FILL boxes (P2 weather, P4 results, P5 live reports) are the core's existing fill-in placeholders, kept verbatim; filling is the 2026-12-06 round, not this build.

## Fit fixes after the first render (this run, 2026-12-05)

Fanout-B had translated the CJK furniture prefixes to Italian and kept the English suffixes, overflowing every box title; it had also replaced the Chinese "Over to you" primary questions with Italian, duplicating the grey gloss. Fixed in the ja-fanout-C pattern (CJK prefix + Italian gloss suffix, no English):

- **fit1 (29 replacements):** 4 over-wide exercise heads shortened (measured < 422.5px at 25pt); 13 longest P8 key notes compressed fact-identically (~320 chars saved).
- **fit2 (17 replacements):** 11 more P8 key notes shortened, each re-measured ≤ 422.5px at 13pt; P8-keys flow then fit (simulator: 0 overflow, col ends 2558.8/2558.8/2545.4/2500.6 vs bottom 2560).
- **fit3/fit3b/fit4 (23 titles + 5 line restorations + 43 pattern conversions):** all box titles, heads, bands, masthead kicker/badge and the P7 strip title restored to CJK prefix + Italian gloss; the 4 Chinese "Over to you" questions and the P4 HBL note restored to core Chinese verbatim; P2/P4/P5 grey glosses shortened to 2 lines; P7 sentence-frame and readers'-corner grey notes shortened to 1 line each (P7 col3_end 1974.61 → 1917.21).
- **fit5 (3 replacements):** the 3 error-clinic Italian notes shortened by 1 line each (eh formula: 26.52px/line), P7 col3_end 1917.21 → 1837.65; the P7 strip body now clears the footer by ~63px.
- Scripts: `fix_it_fit.py`, `fix_it_fit2.py`, `fix_it_fit3.py`, `fix_it_fit3b.py`, `fix_it_fit4.py`, `fix_it_fit5.py`, `sim_keys.py` in `hidden_files/w50/scratch-zh-tw-fanout-d/`.

## Measured totals (registry, reproduced across reruns)

- **Total exercises: 150.**
- **By level:** A2 44 · B1 74 · B2 32 (registry).
- **By page:** P1 10 · P2 18 · P3 18 · P4 18 · P5 18 · P6 18 · P7 12 · P8 38.
- **By type:** 單選 67 · 完成句子 54 · 配對 16 · 完形單選 12 · 寫作 1 (registry).
- **Images per page:** P1 0, P2 1, P3 1, P4 1, P5 1, P6 0, P7 1, P8 1 — 6 photos total, same verified files as the core.
- **Charts (same as core):** P4 timeline dots cx 779.75, 1371.5; P6 timeline dots cx 188.0, 385.25, 977.0, 1174.25, 1371.5 (`checks.py` PASS).
- **Per-page minimum font (PyMuPDF, print and web PDFs identical):** P1 12.0 · P2 11.62 · P3 11.62 · P4 11.62 · P5 11.62 · P6 12.75 · P7 11.62 · P8 9.75. Overall minimum 9.75pt (P8 answer keys at 9.75pt, SOP §1.1 floor); 0 spans below 9.75pt on either PDF.

## Delivered files (this run, 2026-12-05; final render round 10, 19:17:27Z)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL7-zh-tw-it.pdf` (print) | 9,484,064 | `d386f5777b2870090e51db8e7b5199b6b086bed4f5f10bf666404f9c1fe0712a` |
| `Lucerna-VOL7-zh-tw-it-web.pdf` (web, text layer) | 1,826,011 | `31a15daf157c343f020df791dbd5f1bbf461e1cf5c93f15c67703225b61bc8dd` |
| `2026-w50-zh-tw-it.text.md` | 55,036 | `4be6a882b75a3ab90b006cac1fbeaa3d3ba8e7c22adf07e959229564b620e196` |

- 8 SVGs in `svg/`, 8 full-page PNGs in `cards/` (`p1-front.png` … `p8-test.png`, 1950×2700). Web PDF < 7 MB.
- ABSTRACT.txt (reader-language abstract, single line): see file in this directory.

## SVG sources (sha256, for freeze reproduction — this run, 2026-12-05)

- `p1-front.svg` `05d1c61d9fdd60b7cbfbf4ef06b81e914d9faaef26cd41cad0a306e30bb48bf0`
- `p2-life.svg` `1cf3487049de65e3185fca95dfdcb030891efc4b00e2e6ae2126666c7b10d95b`
- `p3-culture.svg` `94768d9de5c3c6a911fc3184ef2ecf01d37bbab19408083f567168ff02e399f9`
- `p4-sport.svg` `2d90d3253eaa46734e33eb76db9b4e2c34286f35b8012b2da1e0fe3ca04cf27e`
- `p5-youth.svg` `d9347594a3583259e011ea391c4192aef9ff98d8cfd388abb5028fd399225ebc`
- `p6-deep.svg` `642f1b111e17389332646ee6fbed14ad6517fab1e483091833b223cd0e77fabf`
- `p7-lang.svg` `33d04498781771a46c5593cfacc540d8847a4baad713d8bf63faee05a021b443`
- `p8-test.svg` `8af7b7a6f5b3cdfdeda612a244c3101e0a39c7ffb677abd11a951dfa310a8f10`

## Gates (post-render, this run; logs in `hidden_files/w50/scratch-zh-tw-fanout-d/`)

| Gate | Result |
|---|---|
| `run.py` registry | PASS — TOTAL 150, HEAD TOO WIDE 0, FLOW OVERFLOW 0, BOX TITLE TOO WIDE 0 |
| `checks.py` | PASS — CHECKS PASS |
| `freeze.py baseline` | PASS — 8/8 SVGs reproduce; core SVGs unchanged by the run |
| `freeze.py diff --strict-cjk` | RECORDED — added CJK 30, added Latin 572; adjudicated, see below |
| `p8.py extract --total 150` | PASS — noted 150/150 |
| `p8.py compare` vs core | PASS — CLEAN, keydiff=[] |
| `p8.py key distribution` | PASS — single-letter 79: A 28 / B 26 / C 25, identical to core |
| `occlusion_audit.py` | PASS — core 0 flags, NEW vs core 0 |
| `boxtitle_check.py` | PASS — 0 defects, 0 observe |
| `spill_sweep.py` | PASS — 0 SPILLs |
| print/web text (PyMuPDF + pdftotext) | PASS — 8/8 pages posdiff=0 msdiff=0 (P1 282/282 · P2 412/412 · P3 384/384 · P4 337/337 · P5 450/450 · P6 323/323 · P7 558/558 · P8 2115/2115); pdftotext print 50,595 B / web 50,596 B (web +1 trailing newline, byte-identical False — same as core precedent) |
| P8 answer-zone min font | PASS — min 9.75pt, median 9.75pt, 427 spans |
| TO-FILL occurrences in SVG | PASS — 3 (core 3) |

- **Freeze `--strict-cjk` adjudication:** the 30 added CJK characters are exactly the multiset difference of the badge name 「義大利語講解」 — 義 9 / 利 9 / 語 9 (footer on 8 pages + masthead badge) and 大 net +3 after multiset cancellation (講解 already occurs in the core's footer 「繁體中文講解」). No other CJK was added: the restored Chinese questions, titles, bands and heads all match the core and cancel in the multiset diff. The 572 added Latin strings are the Italian explanation layer (glosses, notes, heads, bands, footers) — the expected fan-out content, same as the en edition's recorded 622. PASS.
- **Spill adjudication:** round 10 `spill_sweep` reports 0 SPILLs — nothing to adjudicate. The round-8 5 SPILLs (grey "Over to you" paras spilling into the TO-FILL boxes) were fixed by fit3/fit3b (grey paras to 2 lines, Chinese questions restored) and the P7 strip-vs-footer flags by fit3b/fit4/fit5 (P7 col3_end 1974.61 → 1837.65).

## Visual QA (this run)

- 8 cards inspected one by one, all clean (cards `p1-front.png` … `p8-test.png`, 1950×2700):
  - **P1:** masthead badge 「繁體中文正文　義大利語講解」, kicker 「台灣　香港　Taiwan e Hong Kong」, titles 「耶誕演唱會小表　Concerto」「本週大事　Fatti della settimana」「本週一詞　La parola」, heads 「快速測驗　Quiz veloce」「標題填空　Parole dei titoli」 — all inside their boxes; footer 「Pagina 1 di 8」.
  - **P2:** restored Chinese 「你呢？」 question + 2-line Italian grey gloss inside the cream box; TO-FILL weather box contains its grey para; 「練習例子　Esempio di esercizio」「讀懂了嗎？　Hai capito?」「填一填　Completare」「算一算　Calcola」「事實框　Riquadro dei fatti」 fit.
  - **P3:** light show 18:00–23:00, 「《雙囍》得了3項，與《功夫》並列本屆最多」, A2 29 key A, match d. 「金馬63得了3項，與《功夫》並列最多」, film file 2-line wrap, 「冬日巡禮小表　WinterFest」「菊展小檔　I crisantemi」「電影小檔　Scheda film」 fit.
  - **P4:** restored Chinese 「你呢？」 question + HBL note in Chinese below the box; TO-FILL results box; timeline chart; 「籃球詞卡　Basketball words」 wraps to 2 lines inside its box; 「TPBL本週賽程　Calendario」「本週賽果（待補）　Risultati」 fit.
  - **P5:** restored Chinese 「你呢？」 question + 2-line Italian grey gloss inside the cream box; TO-FILL live box contains its grey para; 「Stray Kids小檔　Stray Kids」「12月5日開唱夜一覽　Concerti」「現場與得獎（待補）　Dal vivo」 fit.
  - **P6:** timeline chart; 「看圖答題　Leggi la linea」「深讀測驗　Quiz di lettura」「數字一覽　I numeri in breve」「看活動三問　Tre domande」 fit; Italian Note inside its cream box.
  - **P7:** strip 「下期預告　Prossimo numero (VOL.8)」 with its body line clear of the footer (~63px); error-clinic shortened notes inside their box; sentence-frame grey note 「Struttura: 不但……而且……. Prova tu.」 1 line; readers'-corner grey note 「Esempio, non una vera lettera.」 1 line; 「本週金句」 head fits.
  - **P8:** keys flow fills 4 columns without overflow; heads 「A　判斷對錯　Vero o falso」「B　本週大測驗　Il grande quiz」「C　完成句子　Completare」「D　讀一讀，答一答　Leggi e rispondi」「E　情景說話　Dirlo nel contesto」「F　寫一寫　Scrivere」 fit; Q29 A / Q38 3 / Q119 A with 「《雙囍》 ha vinto 3 premi, a pari merito con 《功夫》」; writing note 「150. ✓ Tema aperto: il modello è stampato sopra, 147 caratteri.」

## Proofread round 1 (independent, 2026-12-05)

- **Conclusion: 定稿（零問題）** — full independent proofread, zero blockers. Full record: `proofread-round1.md` in this directory.
- **Products verified (SHA re-measured before proofreading, identical to the build's):** print `d386f5777b2870090e51db8e7b5199b6b086bed4f5f10bf666404f9c1fe0712a` (9,484,064 B); web `31a15daf157c343f020df791dbd5f1bbf461e1cf5c93f15c67703225b61bc8dd` (1,826,011 B); `.text.md` `4be6a882b75a3ab90b006cac1fbeaa3d3ba8e7c22adf07e959229564b620e196` (55,036 B).
- **Gates re-run independently:** checks PASS; freeze baseline 8/8; p8 extract 150/150, compare CLEAN (keydiff=[]), key distribution A 28 / B 26 / C 25; occlusion 0 flags (NEW vs core 0); boxtitle 0 defects; spill 0 SPILLs; print/web text byte-identical per page (PyMuPDF); min font 9.75pt.
- **Freeze `--strict-cjk` 30 re-adjudicated independently:** global net-added CJK = 義 9 / 利 9 / 語 9 only, all from the 9 badge occurrences of 「義大利語講解」 (8 footers + masthead); the per-page 「大」+3 is a per-page accounting artefact (globally 大 nets to 0). No new target-language Chinese.
- **150 questions re-derived one by one:** 150/150 match the printed keys (Q29 A, Q38 3, Q119 A); model essay counted at 147 characters as printed.
- **Facts independently verified:** 大雪 2026-12-07 10:52 Monday, lunar 十月廿九, 21st solar term; Golden Horse 63 — 《雙囍》 3 awards, tied-most with 《功夫》 (3); light show 18:00–23:00; all weekdays 12/7 Mon–12/13 Sun.
- **TO-FILL (by design, not problems):** 3 — P2 weather, P4 results, P5 live reports.

## Reproducible build

Build code lives in `production/2026-w50/2026-w50-zh-tw-it/` (bslib4.py, svglib.py, run.py, render.py, content12/34/56/7/8.py, checks.py, export_zhtw_textmd.py, assets/). Run with the toolkit venv, holding the w50 render lock (owner.txt/noclobber protocol, 5s poll, 40min cap; release only after verifying the owner is yours):

```
cd ~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-it
~/workspace/weekly-git/tools/venv/bin/python run.py
~/workspace/weekly-git/tools/venv/bin/python checks.py
~/workspace/weekly-git/tools/venv/bin/python render.py
TMPDIR=<scratch> ~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL7-zh-tw-it-web.pdf
~/workspace/weekly-git/tools/venv/bin/python export_zhtw_textmd.py svg 2026-w50-zh-tw-it.text.md "VOL.7 · Traditional Chinese text · Italian explanations"
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/gates_zh_tw.py it
```

Outputs: 8 SVGs in `svg/`, 8 full-page PNGs in `cards/`, print PDF `Lucerna-VOL7-zh-tw-it.pdf`, web PDF `Lucerna-VOL7-zh-tw-it-web.pdf` (text layer via webpdf.py only), `2026-w50-zh-tw-it.text.md`.

## Delivery note

- **Not committed, not pushed, no `lint --write`, no Discord** — per the fanout-D task. Insert/commit is the coordinator's step.
- **Independent proofread round 1** for this edition is done (2026-12-05): 定稿（零問題）, recorded in `proofread-round1.md` and in the "Proofread round 1 (independent)" section above. No round-1 findings exist to fix.
