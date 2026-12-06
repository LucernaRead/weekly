# Lucerna Weekly — VOL.7 Traditional Chinese × Japanese (W50 zh-tw-fanout-D)

## Edition identity

- **Pairing:** zh-tw × ja — Traditional Chinese text, explanations in Japanese.
- **Issue week:** Monday 2026-12-07 to Sunday 2026-12-13 (VOL.7; from `production/volumes.json`, already allocated).
- **Slug:** `2026-w50-zh-tw-ja`. Edition dir: `production/2026-w50/2026-w50-zh-tw-ja/`.
- **Masthead:** Lucerna (no article — Chinese is article-less), UnifrakturMaguntia 147pt.
- **Top strip (P1):** left `VOL.7　繁體中文版`, centre `台灣　香港　台湾と香港`, right `2026年12月7日至12月13日` (same as core).
- **Edition line (P1, 27pt bold, OLIVE):** `繁體中文週報　VOL.7　耶誕演唱會　聖誕市集　大雪` (same as core).
- **Badge line (P1, 16pt, GREY):** `繁體中文正文　日本語講解` — the reader-language name is the only new Chinese in this edition (see freeze adjudication below).
- **Format:** 8 pages (a multiple of 4), 1462.5×2025 pt (1950×2700 px), 4 columns, newsprint paper #fbfaf6. Same layout, images, charts and exercise registry as the zh-tw core.
- **Traditional Chinese is natively produced for the Taiwan/Hong Kong ecosystem.** It is not converted or transcoded from any Simplified edition; Simplified and Traditional are independent editions that are never translated into each other. No zh-cn text was copied or converted anywhere in this build.

## Fan-out method

- Sources were built 2026-11-30 by the zh-tw fanout-C wave from the then-current core (pre-fix core) via AST literal replacement (W49 reuse + native new writing for the gaps); this run synced them to core-zh-tw **build 10** with 13 line-anchored edits per edition (script `sync_to_build10.py` in `hidden_files/w50/scratch-zh-tw-fanout-d/`, every edit asserted on its exact line, residual sweep clean). Only the explanation layer differs from the core: glosses, exercise notes, box second lines, P8 key notes, badge, footers and section labels are rewritten in Japanese; all Traditional Chinese target text, exercise stems, numbers, dates and facts are byte-identical to core build 10.
- Content modules run only via the single one-process driver `run.py`, never standalone.
- `.text.md` is exported from this edition's own SVG text layer (source-side, never from PDF) and contains the full P8 answer keys (Page 8 — Test and keys, keys 1–150 + model answer).

## Sync to core build 10 (this run, 2026-12-05)

Core build 10 differs from the pre-fix core the sources were built from in exactly three fixes (FIX3/FIX4/FIX5 logs); all 13 spots applied, verified by AST literal alignment core-vs-edition (0 remaining target-language diffs):

1. Light show (fix3, build 8): P3 para 「每天晚上7點到11點」→「每天晚上6點到11點」; WinterFest file box 「燈光秀：19:00到23:00」→「燈光秀：18:00到23:00」.
2. TO-FILL cream-box heights (fix4, build 9): P2 「本週天氣（待補）」 box 300 → 370; P5 「現場與得獎（待補）」 box 300 → 350.
3. Golden Horse 63 《雙囍》 (fix5, build 10): competition awards 4 → 3, tied-most with 《功夫》. Target-language spots take the core wording verbatim (para, Q38 stem, match option, film file); keys re-derived (Q29 B→A, Q38 "4"→"3", Q119 C→A); reader-language notes/gloss freshly translated in the edition's existing phrasing — gloss, Q29/Q38/Q119 notes: 「《雙囍》が3冠で《功夫》と並び最多。」; match answer: 「雙囍 — 金馬奨63で3冠、《功夫》と並び最多。」
4. TO-FILL boxes (P2 weather, P4 results, P5 live reports) are the core's existing fill-in placeholders, kept verbatim; filling is the 2026-12-06 round, not this build.

## Fit fixes after the first render (this run, 2026-12-05)

The fanout-C Japanese sources fit the P8 keys and all heads out of the box (0 HEAD/FLOW overflow in round 6; heads max 409.5px at 25pt vs the 422.5px budget; note totals 2,788 chars vs the it edition's post-fix 6,462). Three gate failures remained after round 6, all in the Japanese gloss layer, fixed by one script (`fix_ja_fit1.py`, 3 replacements, counts asserted, residual sweep clean):

- **P2 grey para (content12.py:202):** the Japanese gloss of the 「你呢？」 box ran 3 lines at 20pt/378.5px and spilled 14.8px below its 250-tall cream box into the TO-FILL box below (spill_sweep 2 SPILLs). Shortened to 「寒いね。どうやって暖かくしている？新しい制度、試してみたい？書いて送って。」 — 2 lines, keeping all three parts (cold/how to stay warm / new rules / write and send). The Chinese question itself was kept verbatim (unlike the it edition, fanout-C did not translate the primary questions).
- **P3 box title (content34.py:91):** 「冬日巡禮小表　ウィンターフェスト一覧」 448.5px at 25pt, over the 400.5px budget by 48.5px (boxtitle 1 DEFECT). Dropped 「一覧」 → 「冬日巡禮小表　ウィンターフェスト」 398.5px.
- **P5 box title (content56.py:115):** 「現場與得獎（待補）　現場レポートと受賞者」 500.0px at 25pt, over by 99.5px, ink crossing the page edge (boxtitle 1 DEFECT + occlusion 1 EDGE). Shortened to 「現場與得獎（待補）　現場速報」 350.0px.
- P7 col3_end 1768.92, teaser ends 2506.92 — the strip is clear of the footer; no P7 fix needed.

## `checks.py` adaptation (this run, 2026-12-05)

Round 1 failed `checks.py` with `SIMP_ONLY_HITS ['国', '学']`. Both are standard Japanese shinjitai kanji (国際, 国家, 学ぶ), not Simplified Chinese leaks; all 6 occurrences verified inside Japanese strings (content34.py:146 gloss 「香港国際ボートショー」, content56.py:28 gloss 「高雄国家体育場」, content56.py:42 note 「AAAは高雄国家体育場で開かれる。」, content56.py:188 / content7.py:67 / content8.py:66 note 「取捨を学ぼう」). 国 and 学 were removed from the `simp_only` set in this edition's `checks.py` only, with an explanatory comment; the remaining 30 characters still guard the Chinese text (which is core-identical and contains neither character). Changing the Japanese wording instead would corrupt it (国家体育場 is the venue's correct name; 学ぶ is the natural verb).

## Measured totals (registry, reproduced across reruns)

- **Total exercises: 150.**
- **By level:** A2 44 · B1 74 · B2 32 (registry).
- **By page:** P1 10 · P2 18 · P3 18 · P4 18 · P5 18 · P6 18 · P7 12 · P8 38.
- **By type:** 單選 67 · 完成句子 54 · 配對 16 · 完形單選 12 · 寫作 1 (registry).
- **Images per page:** P1 0, P2 1, P3 1, P4 1, P5 1, P6 0, P7 1, P8 1 — 6 photos total, same verified files as the core.
- **Charts (same as core):** P4 timeline dots cx 779.75, 1371.5; P6 timeline dots cx 188.0, 385.25, 977.0, 1174.25, 1371.5 (`checks.py` PASS).
- **Per-page minimum font (PyMuPDF, print and web PDFs identical):** P1 12.0 · P2 11.62 · P3 11.62 · P4 11.62 · P5 11.62 · P6 12.75 · P7 11.62 · P8 9.75. Overall minimum 9.75pt (P8 answer keys at 9.75pt, SOP §1.1 floor); 0 spans below 9.75pt on either PDF.

## Delivered files (this run, 2026-12-05; final render round 8, 21:13:35Z)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL7-zh-tw-ja.pdf` (print) | 13,411,129 | `b8943a1e39927cffc8ef980e73944ef90a0b3ccb8d29f26a8537bceb69cf73fe` |
| `Lucerna-VOL7-zh-tw-ja-web.pdf` (web, text layer) | 2,254,990 | `e59d62056354e908391a872f8948fa98856e55f038470ad1d096b8ab583d713b` |
| `2026-w50-zh-tw-ja.text.md` | 57,935 | `b383a3badf0bb9bdbcba9dd542c5608f2cf17de87d1da3bf0774b4227dee7ed6` |

- 8 SVGs in `svg/`, 8 full-page PNGs in `cards/` (`p1-front.png` … `p8-test.png`, 1950×2700). Web PDF < 7 MB.
- Print PDF is 13.4 MB (vs the it edition's 9.48 MB) because the Japanese notes/glosses embed many kanji glyphs in the font subset. Web PDF 2.25 MB < 7 MB. No commit in this task, so no size action is needed here.
- ABSTRACT.txt (reader-language abstract, single line): see file in this directory.

## SVG sources (sha256, for freeze reproduction — this run, 2026-12-05)

- `p1-front.svg` `e8743f7d56a2347c3d2f907e531f68bc56538bdc2f73db06fda798b8224f2e75`
- `p2-life.svg` `079bb6199d07b5e903199aa8f0c836590cfee563ca4bcf93c7d6ff2088071e9b`
- `p3-culture.svg` `2354d86de4dcf11de1f6bae6a4cf8f7c591782e99e4ef5f6dcc3a43a66ebe692`
- `p4-sport.svg` `2623f42439c60521e044676d9451a8c8813cc848b1b7a7bac4aae52ce6e7a983`
- `p5-youth.svg` `0b2c87119991d73c3b577dbe61a345d1deae07b9b4aaec888595f5112f41e262`
- `p6-deep.svg` `1951f70499285caf078681e5bca8486b7edd669a03030b71aaae5f87e78bdf73`
- `p7-lang.svg` `3dd45ecabab06aa407fb721618e92bc620f96c88d996cfa186819a46187b4f9c`
- `p8-test.svg` `70e6eac7c4b1881d03ed8b53b455c77a438de05957598289df0f2f89c4f07efd`

## Gates (post-render, this run; logs in `hidden_files/w50/scratch-zh-tw-fanout-d/`)

| Gate | Result |
|---|---|
| `run.py` registry | PASS — TOTAL 150, HEAD TOO WIDE 0, FLOW OVERFLOW 0, BOX TITLE TOO WIDE 0 |
| `checks.py` | PASS — CHECKS PASS |
| `freeze.py baseline` | PASS — 8/8 SVGs reproduce; core SVGs unchanged by the run |
| `freeze.py diff --strict-cjk` | RECORDED — added CJK 4210, added Latin 25; adjudicated, see below |
| `p8.py extract --total 150` | PASS — noted 150/150 |
| `p8.py compare` vs core | PASS — CLEAN, keydiff=[] |
| `p8.py key distribution` | PASS — single-letter 79: A 28 / B 26 / C 25, identical to core |
| `occlusion_audit.py` | PASS — core 0 flags, NEW vs core 0 |
| `boxtitle_check.py` | PASS — 0 defects, 0 observe |
| `spill_sweep.py` | PASS — 0 SPILLs |
| print/web text (PyMuPDF + pdftotext) | PASS — 8/8 pages posdiff=0 msdiff=0 (P1 150/150 · P2 244/244 · P3 225/225 · P4 247/247 · P5 287/287 · P6 219/219 · P7 206/206 · P8 912/912); pdftotext print 51,973 B / web 51,974 B (web +1 trailing newline, byte-identical False — same as core precedent) |
| P8 answer-zone min font | PASS — min 9.75pt, median 9.75pt, 879 spans |
| TO-FILL occurrences in SVG | PASS — 3 (core 3) |

- **Freeze `--strict-cjk` adjudication:** the 4,210 added CJK characters are the Japanese explanation layer: 3,072 kana + 953 kanji + 185 punctuation. Top added characters are hiragana/katakana particles and katakana (は 249, の 185, ー 168, で 124, 、 105, ス 98, ト 89, る 86, に 85) — unambiguously Japanese text (notes, glosses, heads, box second lines, badge 「日本語講解」). The only Simplified-only characters present are 国 and 学 — standard Japanese shinjitai, adjudicated above (6 occurrences, all in Japanese strings). The 25 added Latin strings are small Latin fragments inside Japanese text. PASS.
- **Spill adjudication:** round 8 `spill_sweep` reports 0 SPILLs — nothing to adjudicate. The round-6 2 SPILLs (P2 grey para, 3 lines spilling into the TO-FILL box) were fixed by fit1 (grey para to 2 lines).

## Render history (this run, 2026-12-05)

- Round 1: `checks.py` failed `SIMP_ONLY_HITS ['国', '学']` — adapted, see above. No products.
- Rounds 2–5: lock contention and silent wrapper deaths (the `tee` subprocess dying killed the wrapper via SIGPIPE on its next write); `render_one.sh` fixed to direct `exec >> "$LOG" 2>&1`.
- Round 6 (20:02Z): render OK 20:12:17Z; gates 14 PASS / 3 FAIL (spill 2, occlusion 1, boxtitle 2) — fixed by fit1.
- Round 7 (20:15:35Z): 40-min lock timeout, owner at timeout `zh-cn-sync-b-fix5-resume2-nl-20261205-pid19425`.
- Round 8 (20:56:05Z): lock acquired ~21:10Z, render OK 21:13:35Z; gates ALL PASS (exit 0).

## Visual QA (this run)

- 8 cards inspected one by one, all clean (cards `p1-front.png` … `p8-test.png`, 1950×2700):
  - **P1:** masthead badge 「繁體中文正文　日本語講解」, kicker 「台灣　香港　台湾と香港」, titles 「耶誕演唱會小表　コンサート一覧」「本週大事　今週の出来事」「本週一詞　今週のことば」, heads 「快速測驗　クイッククイズ」「標題填空　見出しのことば」 — all inside their boxes; footer 「第1ページ／全8ページ」.
  - **P2:** Chinese 「你呢？」 question + shortened 2-line Japanese grey gloss inside the cream box; TO-FILL weather box contains its (English, core-verbatim) TO-FILL para; 「練習例子　練習問題」「讀懂了嗎？　分かったかな？」「填一填　穴埋め」「算一算　計算してみよう」「事實框　今週の事実」 fit.
  - **P3:** light show 18:00–23:00, 「《雙囍》得了3項，與《功夫》並列本屆最多」, A2 29 key A, match d. 「金馬63得了3項，與《功夫》並列最多」, film file 2-line wrap, 「冬日巡禮小表　ウィンターフェスト」「菊展小檔　菊展一覧」「電影小檔　映画一覧」 fit.
  - **P4:** Chinese 「你呢？」 question + HBL note in Chinese below the box; TO-FILL results box; timeline chart; 「籃球詞卡　Basketball words」 wraps to 2 lines inside its box; 「TPBL本週賽程　今週の試合」「本週賽果（待補）　今週の結果」 fit.
  - **P5:** Chinese 「你呢？」 question + 2-line Japanese grey gloss inside the cream box; TO-FILL live box contains its (English, core-verbatim) TO-FILL para; 「Stray Kids小檔　Stray Kids一覧」「12月5日開唱夜一覽　コンサート」「現場與得獎（待補）　現場速報」 fit.
  - **P6:** timeline chart; 「看圖答題　タイムラインを読もう」「深讀測驗　深読みクイズ」「數字一覽　数字で見る」「看活動三問　三つの質問」 fit; Japanese Note inside its cream box.
  - **P7:** strip 「下期預告　来週（VOL.8）」 with its body line clear of the footer; error-clinic Japanese notes inside their box; sentence-frame grey note 「構文：不但……而且……. 自分で文を作ってみよう。」; readers'-corner grey note 「編集部の見本の手紙であり、本物の手紙ではない。約束はVOL.8に持ち越す。」; 「本週金句　今週の金句——今号の記事から一字一句そのまま」 head fits.
  - **P8:** keys flow fills 4 columns without overflow; heads 「A　判斷對錯　正しいか間違いか」「B　本週大測驗　今週の大クイズ」「C　完成句子　文を完成させよう」「D　讀一讀，答一答　読んで答えよう」「E　情景說話　場面で言ってみよう」「F　寫一寫　書いてみよう」 fit; Q29 A / Q38 3 / Q119 A with 「《雙囍》は3冠で、《功夫》と並んで今年最多。」; writing note 「150. ✓ 自由課題。模範解答は上のFセクションにある（147文字）」.

## Reproducible build

Build code lives in `production/2026-w50/2026-w50-zh-tw-ja/` (bslib4.py, svglib.py, run.py, render.py, content12/34/56/7/8.py, checks.py, export_zhtw_textmd.py, assets/). Run with the toolkit venv, holding the w50 render lock (owner.txt/noclobber protocol, 5s poll, 40min cap; release only after verifying the owner is yours):

```
cd ~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-ja
~/workspace/weekly-git/tools/venv/bin/python run.py
~/workspace/weekly-git/tools/venv/bin/python checks.py
~/workspace/weekly-git/tools/venv/bin/python render.py
TMPDIR=<scratch> ~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL7-zh-tw-ja-web.pdf
~/workspace/weekly-git/tools/venv/bin/python export_zhtw_textmd.py svg 2026-w50-zh-tw-ja.text.md "VOL.7 · Traditional Chinese text · Japanese explanations"
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/gates_zh_tw.py ja
```

Outputs: 8 SVGs in `svg/`, 8 full-page PNGs in `cards/`, print PDF `Lucerna-VOL7-zh-tw-ja.pdf`, web PDF `Lucerna-VOL7-zh-tw-ja-web.pdf` (text layer via webpdf.py only), `2026-w50-zh-tw-ja.text.md`.

## Delivery note

- **Not committed, not pushed, no `lint --write`, no Discord** — per the fanout-D task. Insert/commit is the coordinator's step.
- **Independent proofread round 1** for this edition is recorded below (section "Proofread round 1", 2026-12-05): conclusion 定稿（零問題）, zero blockers, 3 non-blocking observations. The builder's self-check + gates above are complete.

## Proofread round 1 (independent, 2026-12-05)

- **Conclusion: 定稿（零問題）** — zero blockers. Full report: `proofread-round1.md` in this directory.
- **Products verified (SHA-256 measured by the proofreader before starting, matching the task's stated values):**
  - Print PDF `Lucerna-VOL7-zh-tw-ja.pdf` — 13,411,129 B — `b8943a1e39927cffc8ef980e73944ef90a0b3ccb8d29f26a8537bceb69cf73fe`
  - Web PDF `Lucerna-VOL7-zh-tw-ja-web.pdf` — 2,254,990 B — `e59d62056354e908391a872f8948fa98856e55f038470ad1d096b8ab583d713b`
  - Text `2026-w50-zh-tw-ja.text.md` — 57,935 B — `b383a3badf0bb9bdbcba9dd542c5608f2cf17de87d1da3bf0774b4227dee7ed6`
- **Gates re-run independently: 17/17 PASS** (freeze repro 8/8, p8 150/150 CLEAN vs core, occlusion 0, boxtitle 0, spill 0, print/web text 8/8). Freeze diff recorded and adjudicated: +4,210 CJK = 3,072 kana + 953 kanji + 185 punctuation; SIMP_ONLY_HITS (excl. 国/学) = []; 国 ×3 / 学 ×3 all inside Japanese source strings; no Simplified Chinese string leaked into the Japanese explanation layer.
- **150 questions re-derived:** registry dump (150) + AST extraction (149 ex/match_set + Q150 writing) + cross-check vs P8 printed keys — 0 mismatches. Q29 key A, Q38 key 3, Q119 key A confirmed in source, registry and print.
- **Facts independently re-verified:** Golden Horse 63 (《雙囍》3 competitive awards tied-most with 《功夫》3), light show 18:00–23:00 (from Nov 27), 大雪 Dec 7 10:52 / 農曆十月廿九, Christmasland Nov 13–Dec 27 / 45 days, Stray Kids Dec 12 18:00 Taipei Dome / NT$2,880–6,880 / VIP 7,880, WinterFest Nov 18–Jan 5 2027 / 22m tree / 12m train, TPBL Dec 12–13 schedule, 菊展 11/27–12/13 / 菊映方圓 / 15 zones; all 14 weekday labels verified by `date -d` (Asia/Taipei); all arithmetic re-derived.
- **8 cards visually inspected one by one** (1950×2700 PNGs): all clean, no overflow/overlap/footer intrusion.
- **TO-FILL ×3 by design** (P2 weather, P4 results, P5 live reports) — to be filled in the 2026-12-06 round.
- **Observations (non-blocking, retained unchanged, reasons in the report):** Q63/Q64 note repeats the team name (inherited verbatim from core's note pattern); Stray Kids Dec 3 small ticket release nuance; Q149 is a language-pattern item following the P7 sentence frame.
- **Proofreader's scratch:** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-zh-tw-ja-round1/` (gate outputs in `gates/`).
