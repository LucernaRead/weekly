# Independent proofread — round 7 (fresh, from scratch) — W51 zh-tw-pt build 7

- **Edition:** `2026-w51-zh-tw-pt`, build 7 (correction build; build 6 is published, 56th, commit `1f79aef6`).
- **Proofreader:** independent round-7 agent (did not build this edition; builder's self-proofread `proofread-round6-self.md` was not trusted — everything below was re-verified from sources).
- **Date:** 2026-12-08.
- **Scratch dir:** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-pt-b7-r7-dec08/` (all logs/scripts cited below live there).
- **SOP:** `SOP-2026-w51.md` §8, read in full and followed. No commit, no push, no lint run, no other edition or the core touched. No Discord. No re-render (none needed — see Issue 1, which needs no rebuild).

## 1. SHA verification (all verified with `sha256sum`, not copied)

| File | Bytes | SHA-256 | Result |
|---|---|---|---|
| `Lucerna-VOL8-zh-tw-pt.pdf` (print) | 11,691,777 | `d5c432063d9340f724728eba4237ea56f21b175399d9895f8940742b33a4ae3d` | MATCH |
| `Lucerna-VOL8-zh-tw-pt-web.pdf` (web) | 2,100,963 | `880e53711e7100331285c781933ad033ecb18a9d3b215720d35e5965660c2305` | MATCH |
| `2026-w51-zh-tw-pt.text.md` | 57,115 | `7b008b5ee5550d6d85ed8d8b0cf63addee84ed374b562eb05db75c3d4d007e0a` | MATCH |
| `ABSTRACT.txt` | 299 | `80f9b41c18422cc0d7062147ac0fc0139bd6cbdc8f7bff09bb1b0273b9de4cc1` | MATCH (unchanged) |

8 SVG hashes also verified against the KIT build-7 table — all 8 match (`p5-youth.svg` `6e046e31…`, all others identical to build 6). `svglib.py` SHA `af4ba6c13197c6f03023222ec6a0b8e0470ec88fc4c3fad203eb52a43572b7c1` — D2 + D3 fixes intact.

## 2. Gates (all re-run by me, real outputs)

- **`run.py`:** rc=0, **TOTAL 150** (A2 44 / B1 74 / B2 32; by page P1 10 · P2 18 · P3 18 · P4 18 · P5 18 · P6 18 · P7 12 · P8 38; by type 單選 67 · 完成句子 54 · 配對 16 · 完形單選 12 · 寫作 1), **0 FLOW OVERFLOW / HEAD TOO WIDE**. Flow ends: P5-main 2507/2560 (was 2259 — the longer para/gloss), P8-keys 2487/2560. Re-running `run.py` reproduced all 8 SVGs byte-identical (`run-r7.log`, `svg-sha-after-run-r7.txt`).
- **`checks.py`:** **PASS**, rc=0 (`checks-r7.log`): 8 quotes exactly 2× each, `SIMP_ONLY_HITS []`, P4 dots `[188.0, 483.88, 1075.62, 1371.5]`, P6 dots `[188.0, 385.25, 582.5, 977.0, 1371.5]` — both exact.
- **`freeze.py baseline`:** rc=0, **8/8 SVGs byte-identical** (`freeze-baseline-r7.log`).
- **`freeze.py diff` core build 10 vs edition, `--strict-cjk`:** rc=1 — **only** the adjudicated furniture CJK: **29 total added CJK, exactly 葡/萄/牙/語** (per page: P1–P4, P6–P8 = 葡/萄/牙/語 1× each; P5 = 牙/語 only; P7 = 葡/萄/牙). Same as every prior round, same as W50. (First attempt pointed `--core-svg` at the core dir instead of `core-zh-tw/svg/` and returned core CJK 0 — caught, discarded, re-run correctly; the valid run is `freeze-diff-core-r7.log/.json`.)
- **`freeze.py diff` build 6 → build 7:** rc=0. p1–p4, p6–p8 **+0/−0**; **p5 +27/−8** — added/removed strings are exactly the split items (added: `現金獎：`, `登錄抽開獎：`, `獎；開卡立即抽台積電股票`, `名），當場揭曉。`, `萬元（`, `萬元）及現`, PT gloss fragments `000 dólares em dinheiro (20 prémios); o`, `sorteio é a 19 de fevereiro de 2027. Abrir o`, `cartão dá logo a hipótese de ganhar 10 ações`, `(300 prémios); o resultado sai na hora.`; removed: `登錄序號可以`, `及`, `開獎：`, `萬袋。登錄序號可以`, PT `ações (300 prémios); o sorteio é a 19 de` / `fevereiro de 2027.`). The 4 added Latin strings are the new PT gloss fragments — expected for a content fix, adjudicated as in build 6.
- **`p8.py extract`:** **150/150**, rc=0 (`p8-extract-r7.log/.json`).
- **`p8.py compare` core-vs-edition:** **CLEAN**, `missing=[] extra_count=0 keydiff=[]`, rc=0 (`p8-compare-r7.log/.json`).
- **`occlusion_audit.py`:** selftest OK (all 6 planted classes fired), **0 flags** (`occlusion-r7.log/.json`, `occlusion-selftest-r7.log`).
- **`boxtitle_check.py`:** **0 DEFECT** (49 titles, 818 body lines) (`boxtitle-r7.log`). (First invocation passed the svg dir by mistake and errored on a missing path — re-ran with the edition dir; the 0-DEFECT result is from the correct run.)
- **`spill_sweep.py`:** **0 SPILL** (42 boxes, 175 candidates, 175 OBSERVE) (`spill-r7.log`). The OBSERVE entries are the same known tool noise as build 6 (text ABOVE/BELOW/SIDE of boxes at fixed offsets, present on all pages including unchanged ones); the +4 vs build 6 are the same P5 entries shifted down by the reflow. No fiche-box candidates at all.
- **D2 eaten-space scan:** space-run sets **byte-identical build 6 vs build 7** (314 leading / 586 trailing in each) (`d2-scan-b6-r7.log`, `d2-scan-b7-r7.log`).
- **Print vs web PDF:** `pdftotext -layout` output **byte-identical** (116,474 bytes each) (`print-r7.txt`, `web-r7.txt`).
- **Font minima (PyMuPDF, print and web identical):** [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt; 0 spans below 9.75 pt (`fontmin_r7.py` output in `gap-r7.log` run).

## 3. P8 last baseline — measured by me from PDF span origins / SVG text y (never the flow cursor)

- SVG max non-footer text y = **2557.3** (key 112 `金標籤` line, y=2557.3; next is key-112 tail `Kok.` at 2543.8).
- PDF page-8 max non-footer span origin y = **1918.0 pt** (same key-112 line; 2557.3 × 0.75 = 1918.0).
- Footer baseline = **1968.0 pt**. Clearance = **50.0 pt**.
- **Identical to build 6, as claimed.** Keys end 50 pt above the footer, inside the 2560 flow bottom. (`p8-baseline-r7b.log`, script `p8_baseline_r7b.py`. Note: a first pass that included the footer itself returned 2624.0/1968.0 — excluded the footer and re-measured; the numbers above are the corrected ones.)

## 4. Full print-text read (SOP §8.1–8.2) + card viewing (SOP §8.3)

- Read the full extracted print text, all 8 pages, 911 lines (`print-r7.txt`): target-language spelling, tones, agreement, punctuation, truncated sentences; explanation layer checked against the text it glosses; all 150 answers re-checked against stems, source paragraphs and charts (arithmetic re-done: 32−17=15, 40+5=45, 500−400=100, 249+249=498, 10×5=50, Dec 14→15 = 1 day, Dec 14→20 = 6 days, Dec 16→20 = 4 days, Dec 15→16 = 1 day); numbering contiguous 1–150 (verified from the registry); all stated weekdays verified with `date -d` (Asia/Taipei): Dec 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 12 Sat, 13 Sun, 30 Wed, 31 Thu; Feb 19, 2027 Fri; Feb 17, 2027 Wed; Dec 9, 2026 Wed. **No content issue found.**
- Viewed all 8 cards myself (`cards/p1-front.png` … `p8-test.png`): no overflow, overlap, clipping, footer intrusion, or missing credit on any page. Timeline dots align on P4/P6. P8 keys end well above the footer; model answer present, exactly **140 characters** (counted independently).
- **P5 split rendering (viewed + SVG-extracted):** para :32 reads in full — 「登錄序號抽台積電股票1張（2名，約231萬元）及現金1萬元（20名），2027年2月19日開獎；開卡立即抽台積電股票10股（300名），當場揭曉。」 PT gloss :34 reads in full — 「Com o código sorteia-se 1 ação da TSMC (2 prémios) e 10 000 dólares em dinheiro (20 prémios); o sorteio é a 19 de fevereiro de 2027. Abrir o cartão dá logo a hipótese de ganhar 10 ações (300 prémios); o resultado sai na hora.」 Fiche box (570, `content56.py:119`): 開賣 12月1日 / 限量 10萬袋 / 頭獎 1張 2名 / **現金獎：1萬元，20名** / 二獎 10股 300名，開卡立即抽 (wraps to a second line, inside the box) / 登錄抽開獎：2027年2月19日 — all inside the taller cream box with clean bottom padding. The PT grey fiche line is unchanged («Grande prémio: 1 ação da TSMC. Sorteio: 19 de fevereiro de 2027.») — it names only the top prize and its draw date, which stays true; it does not claim the draw covers only that prize. Not a defect.
- **Junction re-measure on rendered cards** (484 spaced junctions, `gap-r7.log`): min 3 px, below-4px count exactly 1 — the marginal key 79 (`de dezembro; → 周杰倫`, 3 px, unchanged, previously adjudicated as a visible gap). P5 gloss `A feira 工展會` 8 px; key 103 `muitas vezes 火流星` 7 px; key 56 `defrontam os 領航猿` 6 px; key 141 `de dezembro, 小美` 5 px. No regression.

## 5. Fresh fact checks (verified by me against sources, not trusted from the builder)

- **(a) The 10-share split — CONFIRMED.** applealmond.com/posts/334947 (re-fetched in search, 2026-12-08): 「抽獎分為『序號登錄抽大獎』及『開卡立即抽』兩種方式」; 第一重：台積電股票1張 (2名) + 現金10,000元 (20名), registration Dec 9–Feb 17, 2027, drawn Feb 19, 2027 15:00; 第二重：開卡立即抽，台積電10股 (300名), 「與登錄序號抽出的整張台積電股票是不同獎項」. Corroborated by CTEE 2026-12-03 (「第一重…台積電股票1張，共2名，以及現金10,000元，共20名；第二重『開卡立即抽大獎』…台積電股票10股共300名」; 「每張市值逾231萬元」) and vocus unboxing (「第一重是序號登錄抽大獎…1張…共2名，另外還有萬元現金獎20名。第二重是立即抽獎…10股，共300名」). The 249元福袋 shares both mechanisms (its 抽獎券; marketersgo: 「福袋另附一組抽獎券，同樣能參加登錄序號與開卡雙重抽獎」).
- **(b) 冬至 Dec 22, 2026 — CONFIRMED.** Solstice instant 2026-12-21 20:50 UTC = 2026-12-22 04:50 Taiwan time (CWA astronomical data; multiple Taiwan sources: 「2026年的冬至落在12月22日星期二，交節時間是台灣時間凌晨4點50分」). Edition prints 冬至12月22日; 「12月21日」 0× anywhere in sources or print text.
- **(c) Hi-Life 249元福袋 on sale Dec 1 — CONFIRMED.** applealmond table: 羊年福袋 249元, 12/1, 10萬袋; 「249元羊年福袋已於12月1日率先開賣」. (The Dec 9 date is the 100元發財卡, not the 福袋 — the edition keeps them distinct.)
- **(d) Spoonbill 四分之一 — CONFIRMED.** HKBWS 2026 International Black-faced Spoonbill Census, released Mar 20, 2026: global 7,746, Taiwan 4,719 (60.9%), Tainan 2,034. 2,034 ÷ 7,746 = 26.3% ≈ 四分之一. Edition carries 四分之一 in all 5 locations (para, PT gloss 「um quarto」, P6 B2 單選 key C, P6 B2 完成句子 key, fiche); 「三分之一」 appears exactly 2× — the two MCQ distractor options only.
- **(e) 平安夜滿月 Dec 24 — CONFIRMED.** Taipei Astronomical Museum via travel.taipei: 「24日（四）平安夜則有自2018年以來的最大滿月」; 「月球於9時28分達『望』，地月距離僅約356,738公里，為2018年以來最大滿月」. 2018→2026 is 8 years, matching 「8年最大滿月」; Dec 24, 2026 is a Thursday.
- **Unchanged items re-verified:** para :33 (registration Dec 9–Feb 17, 2027, Feb 19 draw — correct); ex. 70 registry key **C** (「福袋頭獎是什麼？」→ 台積電股票1張; distractors stay valid: 10股 is a real instant-draw prize, cash is 1萬元 not 10萬元); ex. 76 fill-in key **2月19日** (registration draw date — correct). P8 keys 90. C / 97. 四分之一 / 114. A / 128. C all re-verified in print text and registry.
- **Stale-wording sweeps (print text + sources):** 0× 「及10股」, 0× 「登錄序號可以」, 0× 「12月21日」, 0× 「12月9日開賣」, 0× 「全球約三分之一」, 0× 「Um terço」/「um terço」. (「9 de dezembro」 hits are all 「19 de dezembro」 basketball dates — substring false positives, verified.)
- **Ex. 71 key** (周杰倫): unchanged per standing adjudication — the 周杰倫 vs MrBeast ambiguity noted in core round 3 is NOT a defect. Carried over.

## 6. KIT checks

- **(a) MCQ key balance — RECOUNTED by me from the registry** (`mcq-r7.log`, script `mcq_balance_r7.py`, runpy over all 5 content files): **79 MCQs (單選 67 + 完形單選 12), A 27 / B 25 / C 27. Matches the KIT exactly.** (ex. 90 + ex. 128 B→C from build 6, ex. 114 B→A from core build 5 — all reflected.)
- **(b) KIT "Promises" line — VERIFIED FIXED.** KIT line 107 now reads 「冬至 Dec 22, 平安夜 8-year largest full moon Dec 24」. (The publish agent's fix had landed in the core KIT, not this edition's; the build-7 KIT update corrected it here.)
- **(c) KIT §17 core reference — STALE. See Issue 1.** The KIT's Fan-out method line still cites the core as "FINAL build 9" with build-9 SHAs. The core is build 10. This is documentation-only staleness (the edition files themselves are correct and were verified against core build 10), but it is a false statement in a delivered file — see the issue below.

## 7. Adjudications (settled, not re-litigated)

- **`.text.md` export header:** the header is the export script's output (this edition's `export_zhtw_textmd.py`; sibling `en-pt` uses the shared `export_text.py` template with the "production source manuscript (build-dir sources)" line). It is a systemic template observation, NOT a defect for this edition. Not rewritten, not blocking. The split wording IS present in the `.text.md` body (現金獎 / 登錄抽開獎 / 開卡立即抽台積電股票 lines verified).
- **Freeze diff rc=1:** only the 29 furniture CJK (葡/萄/牙/語), adjudicated as in all prior rounds and W50.
- **Spill 175 OBSERVE / marginal junction 3 px:** known tool noise / previously adjudicated marginal, unchanged. Not defects.
- **TO-FILL (P2 weather box):** the core's single TO-FILL, carried over unchanged (Dec 14–20 daily temperatures pending the CWA 1-week forecast; box carries （待補）; nothing invented). Count matches the core (1 = 1).

## 8. Issues

### Issue 1 — KIT provenance line cites the wrong core build (documentation-only; no rebuild needed)

- **File:** `WEEKLY-KIT.md:17` (Fan-out method line).
- **Evidence:** the line reads: Core `production/2026-w51/core-zh-tw/` (**FINAL build 9**; print 12,312,748 B SHA `342d2ec75cdae854e5adb105bc5d2382da3b16f2e97ca4967602711556460ae5`, web 2,417,625 B SHA `8f5967aca8a47376e22525fe6fae22db0dd0bfd4b076eeb784c014d6954c4df8`).
- **Source proving it wrong:** the core is **build 10**, not build 9. Core KIT build-10 section (lines 200–231): print PDF **12,315,130 bytes**, SHA-256 `ebc735e36c97225c12de5697d9c2795d76f9f72e6e6ced42ee7d888c6fa43f6c`; web PDF **2,421,652 bytes**, SHA-256 `ffb21ae664c6ad0f96b5275ee293f37047b905e34fb3301e2b62768872af15ea` — both confirmed by my own `sha256sum` of the on-disk core PDFs. The core build-10 independent proofread (`proofread-round8-independent.md`) is FINAL, 0 issues. This edition's build 7 was cascaded from core build 10 (the KIT's own "Delivered files (build 7)" section says so, and my freeze diff + p8 compare in §2 were run against core build-10 SVGs and pass) — so the edition's target text is byte-identical to core **build 10**, not build 9 (build 9's para :32 still said 「登錄序號可以抽台積電股票1張…及10股（300名）」, which build 7 no longer says). The KIT is internally inconsistent: line 17 says build 9 while lines 33 and 77 say build 10.
- **Adjudication:** documentation-only staleness, NOT an edition defect — no reader-facing file is affected (print PDF, web PDF, `.text.md`, ABSTRACT all verified correct against build 10). But `WEEKLY-KIT.md` is a §1 deliverable and the edition's provenance record: a wrong build number + wrong SHAs in it would mislead any provenance check. It must be corrected before the record is treated as final.
- **Fix (one line, no rebuild):** update `WEEKLY-KIT.md:17` to "FINAL build 10; print 12,315,130 B SHA `ebc735e36c97225c12de5697d9c2795d76f9f72e6e6ced42ee7d888c6fa43f6c`, web 2,421,652 B SHA `ffb21ae664c6ad0f96b5275ee293f37047b905e34fb3301e2b62768872af15ea`". No content file, SVG, card, PDF, or `.text.md` changes; no re-render; no new build. After the line is corrected, only that line needs re-verification — the content verification in this round stands as-is.

## 9. Summary

One issue found in this full round from scratch, and it is documentation-only: the KIT's Fan-out method line (line 17) still cites core build 9 with build-9 SHAs when the core is build 10. Everything else verified clean: SHAs match, all gates green (run.py TOTAL 150, checks.py PASS, freeze baseline 8/8, p8 150/150 + CLEAN + keydiff=[], occlusion 0 flags, boxtitle 0 DEFECT, spill 0 SPILL, D2 byte-identical, print==web text, P8 baseline 1918.0 pt / 50.0 pt clearance identical to build 6), the 10-share split renders correctly in para, gloss and fiche with the 現金獎 line, all five facts fresh-verified against primary sources, MCQ balance A 27 / B 25 / C 27 recounted, all 8 cards viewed with no layout defect.

**Verdict: NOT FINAL — 1 issue.**
