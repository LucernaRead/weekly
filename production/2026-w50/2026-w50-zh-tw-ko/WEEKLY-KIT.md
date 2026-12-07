# Lucerna Weekly — VOL.7 Traditional Chinese × Korean (W50 zh-tw-fanout-D)

## Edition identity

- **Pairing:** zh-tw × ko — Traditional Chinese text, explanations in Korean.
- **Issue week:** Monday 2026-12-07 to Sunday 2026-12-13 (VOL.7; from `production/volumes.json`, already allocated).
- **Slug:** `2026-w50-zh-tw-ko`. Edition dir: `production/2026-w50/2026-w50-zh-tw-ko/`.
- **Masthead:** Lucerna (no article — Chinese is article-less), UnifrakturMaguntia 147pt.
- **Top strip (P1):** left `VOL.7　繁體中文版`, centre `台灣　香港　타이완과 홍콩`, right `2026年12月7日至12月13日` (same as core).
- **Edition line (P1, 27pt bold, OLIVE):** `繁體中文週報　VOL.7　耶誕演唱會　聖誕市集　大雪` (same as core).
- **Badge line (P1, 16pt, GREY):** `繁體中文正文　한국어 설명` — the reader-language name is the only new Chinese in this edition (see freeze adjudication below).
- **Format:** 8 pages (a multiple of 4), 1462.5×2025 pt (1950×2700 px), 4 columns, newsprint paper #fbfaf6. Same layout, images, charts and exercise registry as the zh-tw core.
- **Traditional Chinese is natively produced for the Taiwan/Hong Kong ecosystem.** It is not converted or transcoded from any Simplified edition; Simplified and Traditional are independent editions that are never translated into each other. No zh-cn text was copied or converted anywhere in this build.

## Fan-out method

- Sources were built 2026-11-30 by the zh-tw fanout-C wave from the then-current core (pre-fix core) via AST literal replacement (W49 reuse + native new writing for the gaps); this run synced them to core-zh-tw **build 10** with 13 line-anchored edits per edition (script `sync_to_build10.py` in `hidden_files/w50/scratch-zh-tw-fanout-d/`, every edit asserted on its exact line, residual sweep clean). Only the explanation layer differs from the core: glosses, exercise notes, box second lines, P8 key notes, badge, footers and section labels are rewritten in Korean; all Traditional Chinese target text, exercise stems, numbers, dates and facts are byte-identical to core build 10.
- Content modules run only via the single one-process driver `run.py`, never standalone.
- `.text.md` is exported from this edition's own SVG text layer (source-side, never from PDF) and contains the full P8 answer keys (Page 8 — Test and keys, keys 1–150 + model answer).

## Sync to core build 10 (this run, 2026-12-05)

Core build 10 differs from the pre-fix core the sources were built from in exactly three fixes (FIX3/FIX4/FIX5 logs); all 13 spots applied, verified by AST literal alignment core-vs-edition (0 remaining target-language diffs):

1. Light show (fix3, build 8): P3 para 「每天晚上7點到11點」→「每天晚上6點到11點」; WinterFest file box 「燈光秀：19:00到23:00」→「燈光秀：18:00到23:00」.
2. TO-FILL cream-box heights (fix4, build 9): P2 「本週天氣（待補）」 box 300 → 370; P5 「現場與得獎（待補）」 box 300 → 350.
3. Golden Horse 63 《雙囍》 (fix5, build 10): competition awards 4 → 3, tied-most with 《功夫》. Target-language spots take the core wording verbatim (para, Q38 stem, match option, film file); keys re-derived (Q29 B→A, Q38 "4"→"3", Q119 C→A); reader-language notes/gloss freshly translated in the edition's existing phrasing — gloss, Q29/Q38/Q119 notes: 「《雙囍》는 3관왕으로 《功夫》와 공동 최다 수상작이다.」; match answer: 「雙囍 — 금마장 63회에서 3관왕, 《功夫》와 공동 최다.」
4. TO-FILL boxes (P2 weather, P4 results, P5 live reports) are the core's existing fill-in placeholders, kept verbatim; filling is the 2026-12-06 round, not this build.

## Fit fixes after the first render (this run, 2026-12-05)

The fanout-C Korean sources fit the P8 keys and all heads out of the box (0 HEAD/FLOW overflow in round 1; heads max 403.3px at 25pt vs the 422.5px budget; note totals 3,398 chars). Two gate failures remained after round 1, both in the Korean gloss layer, fixed by one script (`fix_ko_fit1.py`, 2 replacements, counts asserted, residual sweep clean):

- **P2 grey para (content12.py:202):** the Korean gloss of the 「你呢？」 box ran 3 lines at 20pt/378.5px and spilled 14.8px below its 250-tall cream box into the TO-FILL box below (spill_sweep 2 SPILLs). Shortened to 「추워졌네. 어떻게 따뜻하게 지내? 새 제도, 시도해 보고 싶어? 적어서 보내 줘.」 — 2 lines, keeping all three parts (cold/how to stay warm / new rules / write and send). The Chinese question itself was kept verbatim.
- **P5 box title (content56.py:115):** 「現場與得獎（待補）　현장 리포트와 수상자」 468.7px at 25pt, over the 400.5px budget — the trailing 「수상자」 wrapped past the box edge by 68.2px (boxtitle 1 DEFECT). Shortened to 「現場與得獎（待補）　현장 리포트」 370.8px.
- P7 col3_end 1768.92, teaser ends 2506.92 — the strip is clear of the footer; no P7 fix needed.
- **Full-stop detail:** Korean sentences in this edition end with an ASCII period (U+002E), not the ideographic full stop (U+3002). The first fix attempt failed its count assertion on that one character (0 matches); corrected and re-applied clean.

## `checks.py` — no adaptation needed

Round 1 `checks.py` passed unmodified. Korean glosses are Hangul, outside the CJK range the `SIMP_ONLY` check scans, and no hanja in the Korean strings triggers it (unlike the ja edition, which needed 国/学 removed from the set).

## Measured totals (registry, reproduced across reruns)

- **Total exercises: 150.**
- **By level:** A2 44 · B1 74 · B2 32 (registry).
- **By page:** P1 10 · P2 18 · P3 18 · P4 18 · P5 18 · P6 18 · P7 12 · P8 38.
- **By type:** 單選 67 · 完成句子 54 · 配對 16 · 完形單選 12 · 寫作 1 (registry).
- **Images per page:** P1 0, P2 1, P3 1, P4 1, P5 1, P6 0, P7 1, P8 1 — 6 photos total, same verified files as the core.
- **Charts (same as core):** P4 timeline dots cx 779.75, 1371.5; P6 timeline dots cx 188.0, 385.25, 977.0, 1174.25, 1371.5 (`checks.py` PASS).
- **Per-page minimum font (PyMuPDF, print and web PDFs identical):** P1 12.0 · P2 11.62 · P3 11.62 · P4 11.62 · P5 11.62 · P6 12.75 · P7 11.62 · P8 9.75. Overall minimum 9.75pt (P8 answer keys at 9.75pt, SOP §1.1 floor); 0 spans below 9.75pt on either PDF.

## Delivered files (core build-12 sync, 2026-12-07 — supersedes the build-11 values below)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL7-zh-tw-ko.pdf` (print) | 10570797 | `edb3fb7892dff6237c3bdc7570dd56f6a2e35a13cae0eba52870aa69af5fa4f0` |
| `Lucerna-VOL7-zh-tw-ko-web.pdf` (web, text layer) | 2018186 | `451d7c7d3e8bf1820726b3fa9e92de17b17ced47842c5423e898d5c732c69e20` |
| `2026-w50-zh-tw-ko.text.md` | 61616 | `3df8fb28a4298573f227bc477728d09c42ef848e7698ff2e0abddd9bc198fa06` |

Rendered 2026-12-07 04:04–04:13 UTC (build-12 sync; see "Core build-12 sync" below).
Build-11 (superseded): print 10563945 `9fcfd8509a2471c9b22dece6c4c15a1ed7ebe34e0557dad697fec9cdec1bfbd9`;
web 2005375 `14af4da66c35c5988d39b551f09058a95a95ae8e5740d5eca4ccf3a4a6635f40`;
text.md 61559 `d81d8ad8ad84a7e2cee53b76c742a1bbdb67921b28ee0c4aa23d5a188b6530d2`.

- 8 SVGs in `svg/`, 8 full-page PNGs in `cards/` (`p1-front.png` … `p8-test.png`, 1950×2700). Web PDF < 7 MB.
- ABSTRACT.txt (reader-language abstract, single line): see file in this directory.

## Core build-11 sync (2026-12-06)

Synced to core-zh-tw build 11 (filled 2026-12-06 08:57 UTC; core print
9,679,312 B SHA `73b69c5f…160946f`, web 2,023,427 B SHA `303485af…55f4415c`).
Three TO-FILL boxes filled verbatim from the core (27 source edits,
`apply_sync.py`, all counts asserted; log:
`hidden_files/w50/scratch-zh-tw-sync-dec06/SYNC-LOG.md`):

- P2 weather box (370 → 466): CWA Dec 7–12 forecast + Dec 13 outlook; box
  title drops （待補）; Korean gloss rewritten.
- P4 results box (300 → 870): TPBL Dec 2/4/5 results + squash finalists
  (11 items); 「你呢？」 box + HBL note shifted +570px (offsets 318 → 870 —
  the yy line too; the first en run missed it and was caught in diff review).
  Dec 6 games + squash finals stay as pending lines for the evening sync.
- P5 live box (350 → 731): Dec 5 concert-night live reports + AAA Day 1
  (5 items); orphan fix 首度擴大為雙日 → 首度雙日. Ashin Dec 6 + AAA Day 2
  stay as pending lines for the evening sync.

Gates (rendered 2026-12-06 12:21–12:28 UTC; logs in
`hidden_files/w50/scratch-zh-tw-sync-dec06/`): lock acquired 12:21:38
instantly; memory gate waited to 12:27:09 (spike to 619MB); run.py TOTAL 150
RC=0; checks.py PASS; freeze diff --strict-cjk rc=1, adjudicated PASS (added
CJK set EMPTY after 韓國語 allowance — the added characters are Hangul
syllables of the Korean reader layer, e.g. 다 236, 이 231, 일 207, 은 144;
latin_added_total 67); p8 extract 150/150, compare CLEAN (keydiff=[]);
occlusion 0 flags (selftest OK); boxtitle 63 titles / 1526 body lines /
0 DEFECT / 0 OBSERVE; spill 0 SPILL / 214 OBSERVE; render.py + webpdf.py +
export rc=0; PDF checks PASS (8 pages, min font 9.75pt both PDFs, pdftotext
102951 B = 102951 B, text multiset identical); SVG check vs true pre-sync
baseline: only p2/p4/p5 changed, p1/p3/p6/p7/p8 byte-identical. Visual QA:
P2/P4/P5 cards read at full resolution — weather/results/live boxes filled
with Korean glosses, no overflow or clipping; 「你呢？」 box correctly below
the results box.


## Core build-12 sync (2026-12-07)

Synced to core-zh-tw build 12 (filled 2026-12-07 00:41 UTC; core print
9,685,731 B SHA `dcf10a21…932c5b`, web 2,034,907 B SHA `144bd1a2…87e494`).
Dec 6 evening fills, verbatim from the core (source edits,
`apply_sync12.py`, all counts asserted; log:
`hidden_files/w50/scratch-zh-tw-sync12-dec06/SYNC-LOG.md`):

- P2 weather box (440 → 480): CWA Dec 6 23:00 forecast — Dec 13 daytime, Taipei lows 19–20°C
  (build 11's 17–20°C corrected); gloss rewritten.
- P4 results box (870 → 932): TPBL Dec 6 scores (海神 109–107 夢想家, 攻城獅 87–78 特攻)
  + Hong Kong squash champions (艾舒比妮 3–2, 阿薩爾 3–0 勝柯爾 — 高爾
  corrected); 「你呢？」 box + HBL note shifted +62px (offsets 888 → 950).
- P5 live box (705 unchanged): AAA Day 2 winners (TXT, CORTIS, NMIXX, 朴志訓, 邊佑錫,
  金裕貞) + Ashin solo concert (33 songs, two encores); Stray Kids ticket
  status corrected to 門票還在賣 (P1 title/paras, P5 file + numbers boxes,
  fill-in + MCQ + cloze re-pointed to AAA, keys unchanged B).
Gates (rendered 2026-12-07 04:04–04:13 UTC; logs in
`hidden_files/w50/scratch-zh-tw-sync12-dec06/`): run.py TOTAL 150 RC=0;
checks.py PASS; freeze diff --strict-cjk rc=1, adjudicated PASS (added CJK 354 {'타': 4, '이': 16, '완': 1, '과': 3, '홍': 1, '콩': 1, '한': 6, '국': 3, '어': 5, '설': 2});
p8 extract 150/150, compare CLEAN (keydiff=[]);
occlusion 0 flags (selftest OK); boxtitle 63 titles /
1548 body lines / 0 DEFECT / 0 OBSERVE; spill 0 SPILL /
215 OBSERVE; render.py + webpdf.py + export rc=0; PDF checks
PASS (8 pages, min font 9.75pt both PDFs, pdftotext 103071 B =
103071 B, text multiset identical). SVG check vs true
pre-sync baseline (recon from pre-sync sources): changed p1-front, p2-life, p4-sport, p5-youth, p6-deep, p7-lang, p8-test;
p3-culture byte-identical. p6-deep changes because
the P6 「數字一覽」 box carries the Stray Kids ticket line (門票還在賣 wraps to
2 lines there; identical wrap in core build-12). Memory gate: free column
peaked 567MB during the wait; pipeline ran in ~1 min. This sync only —
NOT final; independent re-proof is the coordinator's separate dispatch.
## SVG sources (sha256, for freeze reproduction — build 12, 2026-12-07)

- `p1-front.svg` `c253faf9fe37d404b6471da94c6923796fadf5a3c8e2e4f8f540e37faa91f949`
- `p2-life.svg` `0dd040aa78a4bf822de0ab1d8872dbd8c20d316260ef38612172eb67263d619c` (build-12 sync)
- `p3-culture.svg` `5515bc0f105ad07cebba5334e75c84add61650ef0142e81d05b3e51a59b20236`
- `p4-sport.svg` `501e7416eb31c17e5559d7e91a2f035383584a1f83eaf2e10ef5e6137431ddb5` (build-12 sync)
- `p5-youth.svg` `1055beae3580209de9b00c4ce28f12139e6b9d0c1e6cfef9785f56fc56d00d7f` (build-12 sync)
- `p6-deep.svg` `51b3937e53931533059b8805d21c325bfe8ddefb93e3542d53dcb199ddc67783`
- `p7-lang.svg` `15b870eb64c6dac902be4c8dac5313497feba55adf9ea2ad1937980d14345549`
- `p8-test.svg` `35a1629f1d5a7bcf0b33e625f57049b69f16191f655b7f5df1db0253223607fe`

(Build-11 values (2026-12-06 sync): p1-front `a27e5edd357b…`, p2-life `ebb601deb910…`, p3-culture `41a7300043e1…`, p4-sport `ba55cda65c0a…`, p5-youth `891953ed5529…`, p6-deep `ce98e18d9f01…`, p7-lang `2f44ac3ec151…`, p8-test `dd0ed7cf9d10…`.)

## Gates (post-render, this run; logs in `hidden_files/w50/scratch-zh-tw-fanout-d/`)

| Gate | Result |
|---|---|
| `run.py` registry | PASS — TOTAL 150, HEAD TOO WIDE 0, FLOW OVERFLOW 0, BOX TITLE TOO WIDE 0 |
| `checks.py` | PASS — CHECKS PASS |
| `freeze.py baseline` | PASS — 8/8 SVGs reproduce; core SVGs unchanged by the run |
| `freeze.py diff --strict-cjk` | RECORDED — added CJK 5370, added Latin 52; adjudicated, see below |
| `p8.py extract --total 150` | PASS — noted 150/150 |
| `p8.py compare` vs core | PASS — CLEAN, keydiff=[] |
| `p8.py key distribution` | PASS — single-letter 79: A 28 / B 26 / C 25, identical to core |
| `occlusion_audit.py` | PASS — core 0 flags, NEW vs core 0 |
| `boxtitle_check.py` | PASS — 0 defects, 0 observe |
| `spill_sweep.py` | PASS — 0 SPILLs |
| print/web text (PyMuPDF + pdftotext) | PASS — 8/8 pages posdiff=0 msdiff=0 (P1 162/162 · P2 261/261 · P3 244/244 · P4 271/271 · P5 306/306 · P6 236/236 · P7 264/264 · P8 964/964); pdftotext print 52,737 B / web 52,738 B (web +1 trailing newline, byte-identical False — same as core precedent) |
| P8 answer-zone min font | PASS — min 9.75pt, median 9.75pt, 1059 spans |
| TO-FILL occurrences in SVG | PASS — 3 (core 3) |

- **Freeze `--strict-cjk` adjudication:** the 5,370 added "CJK" characters are the Hangul explanation layer — the freeze tool counts Hangul syllables (U+AC00–U+D7A3) in its CJK range. Top added characters are all Hangul (다 229, 이 224, 일 201, 은 142, 에 134, 스 132, 기 129, 는 117) — unambiguously Korean text (notes, glosses, heads, box second lines, badge 「한국어 설명」). No Simplified-only characters are present in the added set (0 hits). The 52 added Latin strings are small Latin fragments inside Korean text. PASS.
- **Spill adjudication:** round 3 `spill_sweep` reports 0 SPILLs — nothing to adjudicate. The round-1 2 SPILLs (P2 grey para, 3 lines spilling into the TO-FILL box) were fixed by fit1 (grey para to 2 lines).

## Render history (this run, 2026-12-05)

- Round 1 (21:18:24Z): lock acquired at once, render OK 21:24:07Z; gates 15 PASS / 2 FAIL (spill 2, boxtitle 1) — fixed by fit1.
- Round 2 (21:26:34Z): the first attempt was killed by its own `pkill -f "render_one.sh ko"` — the pattern matched the invoking shell and SIGTERMed it (lesson: `pkill -f` with a pattern that appears in your own command line kills yourself; use the `[.]` bracket trick). Its `take_lock_40min.sh` child survived, acquired the lock at 21:33:07 with a dead owner, and left a stale `owner.txt`. The second attempt (21:26:52Z) waited on it; the stale lock was verified dead (owner pid 104485 gone, no ko render running — my own abandoned lock, not another holder's) and removed at 21:37:17; the lock was immediately taken by `ru-fanout-A-fix2`. The second attempt died in the runtime restart ~21:55 (log stopped at attempt 337; uptime 3 min at 21:58:27).
- Round 3 (21:58:35Z): lock acquired ~22:21Z, render OK 22:30:37Z; gates ALL PASS (exit 0). The first foreground gates run timed out at the 180s tool limit (machine load ~14–20); re-ran detached and completed in ~5.5 min.

## Visual QA (this run)

- 8 cards inspected one by one, all clean (cards `p1-front.png` … `p8-test.png`, 1950×2700):
  - **P1:** masthead badge 「繁體中文正文　한국어 설명」, kicker 「台灣　香港　타이완과 홍콩」, titles 「耶誕演唱會小表　콘서트 파일」「本週大事　이번 주 소식」「本週一詞　이번 주 단어」, heads 「快速測驗　빠른 퀴즈」「標題填空　헤드라인 단어」 — all inside their boxes; footer 「제1면／전체 8면」.
  - **P2:** Chinese 「你呢？」 question + shortened 2-line Korean grey gloss inside the cream box; TO-FILL weather box contains its (English, core-verbatim) TO-FILL para; 「練習例子　연습 예시」「讀懂了嗎？　이해했나요?」「填一填　빈칸 채우기」「算一算　계산해 보기」「事實框　이번 주 사실」 fit.
  - **P3:** light show 18:00–23:00, 「《雙囍》得了3項，與《功夫》並列本屆最多」, A2 29 key A, match d. 「金馬63得了3項，與《功夫》並列最多」, film file 2-line wrap, 「冬日巡禮小表　윈터페스트 파일」「菊展小檔　국화전 파일」「電影小檔　영화 파일」 fit.
  - **P4:** Chinese 「你呢？」 question + HBL note in Chinese below the box; TO-FILL results box; timeline chart; 「籃球詞卡　Basketball words」 wraps to 2 lines inside its box; 「TPBL本週賽程　이번 주 경기」「本週賽果（待補）　이번 주 결과」 fit.
  - **P5:** Chinese 「你呢？」 question + 2-line Korean grey gloss inside the cream box; TO-FILL live box contains its (English, core-verbatim) TO-FILL para; 「Stray Kids小檔　Stray Kids파일」「12月5日開唱夜一覽　콘서트의 밤」「現場與得獎（待補）　현장 리포트」 fit.
  - **P6:** timeline chart; 「看圖答題　타임라인을 읽고 답하기」「深讀測驗　심층 읽기 퀴즈」「數字一覽　숫자로 보기」「看活動三問　세 가지 질문」 fit; Korean Note inside its cream box.
  - **P7:** strip 「다음 주 예고　Next week (VOL.8)」 with its body line clear of the footer; error-clinic Korean notes inside their box; sentence-frame grey note 「구문: 不但……而且……. 직접 문장을 만들어 보자.」; readers'-corner grey note 「편집부 예시로, 실제 편지가 아니다. 약속은 VOL.8로 이어진다.」; 「本週金句　이번 주 문장 – 이번 호 기사에서 그대로 가져온 문장」 head fits.
  - **P8:** keys flow fills 4 columns without overflow; heads 「A　判斷對錯　맞거나 틀리거나」「B　本週大測驗　이번 주 큰 퀴즈」「C　完成句子　문장 완성하기」「D　讀一讀，答一答　읽고 답하기」「E　情景說話　상황 속에서 말하기」「F　寫一寫　써 보기」 fit; Q29 A / Q38 3 / Q119 A with 「《雙囍》는 3관왕으로 《功夫》와 공동 최다 수상작이다.」; writing note 「150. ✓ 개방형 과제 · 모범 답안은 위 F란에 실려 있으며 (147자)」.

## Reproducible build

Build code lives in `production/2026-w50/2026-w50-zh-tw-ko/` (bslib4.py, svglib.py, run.py, render.py, content12/34/56/7/8.py, checks.py, export_zhtw_textmd.py, assets/). Run with the toolkit venv, holding the w50 render lock (owner.txt/noclobber protocol, 5s poll, 40min cap; release only after verifying the owner is yours):

```
cd ~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-ko
~/workspace/weekly-git/tools/venv/bin/python run.py
~/workspace/weekly-git/tools/venv/bin/python checks.py
~/workspace/weekly-git/tools/venv/bin/python render.py
TMPDIR=<scratch> ~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL7-zh-tw-ko-web.pdf
~/workspace/weekly-git/tools/venv/bin/python export_zhtw_textmd.py svg 2026-w50-zh-tw-ko.text.md "VOL.7 · Traditional Chinese text · Korean explanations"
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/gates_zh_tw.py ko
```

Outputs: 8 SVGs in `svg/`, 8 full-page PNGs in `cards/`, print PDF `Lucerna-VOL7-zh-tw-ko.pdf`, web PDF `Lucerna-VOL7-zh-tw-ko-web.pdf` (text layer via webpdf.py only), `2026-w50-zh-tw-ko.text.md`.

## Delivery note

- **Not committed, not pushed, no `lint --write`, no Discord** — per the fanout-D task. Insert/commit is the coordinator's step.
- **Fix1 (2026-12-05 23:37Z, re-render after round1's 2 blockers; full log in `FIX1-LOG.md`):** F1 — P7 A2 生詞欄三行（`content7.py:18–20`）補回中文詞形（`성탄(聖誕), 마켓(市集), 조명(燈飾), 핫 와인(熱紅酒)`），Q101 燈飾／Q103 熱紅酒可從正文推出；F2 — 6 處韓語層 원 → NT$（`content56.py:21, 28, 40, 44, 194`、`content8.py:47`），其餘 10 處 원（공원／응원／원정）核實合法保留。重渲染後三產物 SHA 全部更新（見上表）；僅 p5/p7/p8 三個 SVG 變了，其餘五個逐字節相同。門禁獨立重跑 ALL PASS（freeze 8/8、p8 150/150 CLEAN vs core、spill 0、occlusion 0、boxtitle 0、print==web 文字層一致、P8 最小 9.75pt）；P5/P7/P8 卡面目檢乾淨。未 commit、未 push、未跑 `lint --write`。定稿須另派 round2 整輪全量校對（SOP §8）。
- **Independent proofread round 1** (2026-12-05, separate dispatch; full report in `proofread-round1.md`): **未定稿 — 2 blockers**. F1: Q101/Q103 answer words （燈飾、熱紅酒） never occur in Chinese anywhere in P1–P7 (0×; only in P8 key notes); the P7 A2 word list gives Korean forms only (성탄, 마켓, 조명, 핫 와인）, and the 조명 gloss points to 燈光， not 燈飾. F2: the Korean layer renders NT$ ticket prices as 원 (won) in 6 places — P5 glosses (Stray Kids 2,880–6,880원; Ashin 800–4,500원） and P8 key notes Q68 (1,980원）, Q70 (4,500원）, Q98 (2,880원）, Q127 (6,880원）; the questions themselves use NT$, and the ja sibling preserves NT$ in its key notes. All other checks green (150/150 re-derived except F1; gates re-run: checks PASS, p8 150/150 CLEAN vs core, freeze 8/8, spill 0, occlusion 0, boxtitle 0; 8 cards visually clean; no Simplified Chinese in the Korean layer). Fix source → full re-render → fresh full proofread round required (SOP §8). Verified products (SHA-256 re-measured 2026-12-05 22:58 UTC): print `Lucerna-VOL7-zh-tw-ko.pdf` 10,552,507 B `017301f48fc12465512ef5f950a9d3f4436893da34d2b1098523723d8c4426f3`; web `Lucerna-VOL7-zh-tw-ko-web.pdf` 1,987,484 B `bccfad27ab5c01e0edf662bf2a2c5d04bd9a57cd1f4c1671b14d232f70dff6e3`; `2026-w50-zh-tw-ko.text.md` 60,259 B `2ef6c1e8d8a9a91beb596db9b001266a20b793e6c1332923b3e803bb4b09cf67`.
- **Independent proofread round 2** (2026-12-05 23:47 UTC, separate dispatch; full report in `proofread-round2.md`): **定稿 — 零 blocker**. F1 已修好（P7 生词栏现含 燈飾／熱紅酒，Q101/Q103 可逐题推出，键未动，P3 燈光未误改）；F2 已修好（6 处均为 NT$，SVG 无「数字+원」，freeze diff 差值恰为 −8 원／+8 NT$；仅 p5/p7/p8 变化）。门禁独立重跑 17/17 全过；150 题逐题重推全对（含算术、日期星期、Q150 范文 147 字）；八页逐张目检干净；全部事实以 2026-12-05 新鲜来源重验通过；TO-FILL 3 处 = core；红线扫描干净；韩语层无中文残留（新增汉字 0）；.text.md 与 SVG 的 CJK+Hangul 多重集完全一致。观察项 O1–O4 非阻挡（O1 Stray Kids 售完状态冲突，按 round1 既定安排于 12/6 填补轮复核；O2 燈光秀 18:00（HKTB）维持；O3 菊展「13 萬盆」vs 来源「13 萬株」，数字无误仅单位口径；O4 P7「燈飾」断行可读）。三产物 SHA（校对首末两次实测一致）：print `0398ad52…` / 10,556,691、web `92dece0a…` / 1,991,901、text `cf6dcf79…` / 60,434。
