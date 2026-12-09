# Independent proofread, round 2 — 2026-w51-zh-cn-de

**Status: round complete. Independent round-2 proofread, from scratch (SOP §8).**

## SHAs verified (all 4 match the dispatch)

| file | sha256 | bytes |
|---|---|---|
| `2026-w51-zh-cn-de.text.md` | `9ca9f72ac08ea87e2e2396c6c9e56138f45a7336a49057fe351a1f0674ccdf99` | 49,171 |
| `Lucerna-VOL8.pdf` (print) | `614fcd144123be7724870c51680ca99d3b648185005fe030086773562b83fe85` | 21,621,049 |
| `Lucerna-VOL8.web.pdf` | `a4cbd39ce3a393b713856ee9bc2dfe00f9874c3e359f415c5063d097caa19c64` | 2,707,607 |
| `ABSTRACT.txt` | `08aff7e33c3e32353991a628416acf4bdab0e956be9f8e597f798d8d86a1c9f7` | 427 |

All four `sha256sum` outputs match the dispatched values exactly.

## What was read

- Full `.text.md` (49,171 B) read end to end, all 8 pages: Chinese core prose, German
  explanation layer, all 150 exercises, all 150 P8 keys + notes, TO-FILL ×3, quotes,
  readers' corner, VOL.9 preview.
- All 8 rendered cards (`cards/p1–p8.png`) looked at in full: overflow, overlap,
  footer intrusion, image/caption placement, CJK↔Latin junctions, P7 column attribution.
- `ABSTRACT.txt` (German, single line, 0 ASCII double quotes) read in full.
- `WEEKLY-KIT.md`, `FIX-LOG.md`, `proofread-round1-self.md` read; `coordinator-adjudication-round2.md`
  from sibling `2026-w51-zh-cn-it` read (same Q39/Q111/Q112 class; no adjudication file exists
  in this edition's own directory).

## Gates re-run independently (all in scratch `scratch-proof-zh-cn-de-r2-dec08`)

| gate | result |
|---|---|
| `p8.py compare` (core vs edition, total 150) | **CLEAN**, 150 noted / 150 noted, `keydiff=[]`, rc=0 |
| `freeze.py baseline` (core rebuild) | **8/8 byte-identical**, core SVGs unchanged by the run, rc=0 |
| `freeze.py diff --strict-cjk` | rc=1, but verified string-by-string: net added CJK per page is exactly the furniture string `简体中文正文　德语讲解` (11 chars; P1 12 = badge + footer, two occurrences); all other added/removed CJK strings are re-segmentations of identical core text across tspan boundaries (e.g. P3 `遗`/`非` vs removed `非遗`; P7 fragments of identical sentences). Removed CJK is only the replaced footer `第N版／共8版` → `Seite N von 8`, badge `英语讲解` → `德语讲解`, and note-119 `万` (`347万` → `3,47 Mio.`). Core layer intact. |
| `occlusion_audit.py` (real run, selftest first) | selftest OK (all 6 planted classes fired, clean controls silent); **0 flags** |
| `boxtitle_check.py` | 56 titles, 581 body lines, **0 DEFECT / 0 OBSERVE / 0 marginal** |
| `spill_sweep.py` | **0 SPILL**, 98 OBSERVE (all above-box notes, expected) |
| `pdftotext` print vs web | **byte-identical**, 95,577 B each |
| P8 true last line (PDF span origins, not flow cursor) | last keys baseline y=2523.7 px (key 37, col 1); lowest ink 2527.5 px; footer rule y=2596; **clearance 68.5 px**. P8 keys font 9.98 pt print. |
| D2 trailing-space check (`d2_check.py`, re-run) | 258 trailing-space CJK↔Latin junctions, **0 under-advanced** |
| Registry (`registry-edition.json`, read-only copy) | 150 questions, numbers 1–150 continuous; by page 10/18/18/18/18/18/12/38; A2 60 / B1 64 / B2 26; types 完成句子 69 / 单选 49 / 词汇配对 20 / 完形单选 11 / 写作 1 — all match KIT |
| Token-aware key-in-article (scripted, prose only, P8 answer area excluded; numeric keys NOT skipped) | 69 fill-in keys checked against P1–P7 prose (+ P8 passage for Q141–146): only Q39 + Q112 not literally in prose — both already adjudicated (see O-1/O-3). All other fill-in keys literally present. Letter-key questions (MC / matching / cloze) verified manually during the full read — all derivable except Q111 (adjudicated, O-2). Count/arithmetic keys verified as derivable: Q58 = 6 games listed Dec 14; Q59 = 4 Beijing games; Q91 = 474−343 = 131; Q92 = 474−347 = 127; Q96 = 347−335 = 12. |
| Model answer Q150 | **132 characters** (recounted), within the 120–180 requirement |
| P7 quotes vs own articles | All 8 quotes verbatim from this issue's articles, page refs correct: 预售破亿 (S.1), 去之前，先看公告 (S.2), 三餐四季 (S.3), 先看出发，再看过弯 (S.4), 先考这一轮 (S.5), 曲线第一次拐了头 (S.6), 词元登顶 (S.7), 先看数字，再看说法 (S.6) |
| P7 attribution | Error clinic ×4 each corrects its own article's misconception (开园/开幕式 P2; 预售/票房 P1; 报名/录取 P5–P6; 拐头/又热了 P6); sentence frame `不是…而是…` is the P3 sentence; readers' corner letter dates (Dec 16/19/20) match P1/P5/P2; disclosure + German editor's note present |
| Dates/weekdays (`date -d`, Asia/Shanghai) | Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 1 Tue, Dec 5 Sat, Dec 13 Sun — all match the printed weekdays |
| Arithmetic | 474−343=131; 474−347=127; 347−343=4; 4/343≈1.2%; 347−335=12; 41+3+2=46; Dec 4 → Dec 16 = 12 days; 2008 → 2026 = 18 years (`快20年`) |
| TO-FILL ×3 | P3, P4, P5 present in Chinese + German, verbatim; P4 correctly omits `Nicht erfinden.` (core's P4 line omits `Do not invent.`); Harbin opening still TBC in P1 note, P2 text, P8 key 148 (`Voraussichtlich Mitte Dezember.`) |
| Furniture labels (F1-class spot check) | `十个词，一张快照` in place **1×** in P7 SVG with German gloss `Ein Bild`; all P7 headings keep Chinese + German gloss (A2 `流行语里的新词 Neue Wörter`, B1 `流行语的句式 Muster`, B2 `十个词，一张快照 Ein Bild`, `易错诊所 Fehlerklinik`, `本周句式 Satzmuster`, `读者园地 Leserecke`, `本周金句 Sätze der Woche`, `下期预告 Nächste Woche (VOL.9)`). The one-word gloss matches the sibling pattern (en `Snapshot`, fr `Instantané`, nl `Een beeld`, it `Istantanea`). No translated-away Chinese label. |
| Leftover-English scan (402 added Latin strings) | No leftover English furniture. Only the kept `TO-FILL` marker, core loanword label `Level` (bylines use `Lesestufe`), and proper nouns (`Avengers`, `Token`, `China Haul`, `Disney-Frozen-Zone`, `PMGC`/`PGC`, `CBA`, `Harbin`). Flagged `in`/`A` hits are German prepositions / answer letters. |
| W50 promises (zh-cn family) | All four covered: 考研初试 P5; 冰雪大世界开园 P2; 冬至 teaser in VOL.9 preview P7; readers' corner + best composition carried to VOL.9 with disclosure |
| Cross-references / contents | P1 contents 2–8 all match the pages; 快讯 page refs (第3版 / 第5、6版 / 第2版) correct; `siehe Seiten 2, 3 und 5` correct; exercise headers `答案见第8版` correct |
| 8-card visual check | P1–P8 all clean: no overflow, overlap, truncation, orphan lines, or footer intrusion. P1 press-time note fixed (see below). P4 luge photo crops the source image's `Vancouver` banner at the frame edge — a photo crop, not a text defect. P6 chart bars proportional (474 > 438 > 388 > 343 < 347, 2027 bar green). |

## FIX-1 re-verified (P1 press-time spill, builder's fix)

- Before: German paragraph wrapped to 5 lines, last baseline y=1364.3, 6.3 px below the
  tinted panel bottom (y=1358.0).
- Now (measured in `svg/p1-touiban.svg`): **4 lines**, baselines 1264.4 / 1289.4 / 1314.35 /
  **1339.325**; panel `(1439.5, 588, 422.5, 770)` bottom = 1358.0; **clearance 18.7 px**.
  Text on the card reads `Drucklegung: 7. Dez. E-Sport-Finals enden 13. Dez.;
  Eiswelt-Eröffnung noch offen — Ergebnisse vor Drucklegung einzutragen. Alle Zeiten
  Pekinger Zeit.` — all five facts kept (press time Dec 7; E-Sport-Finals end Dec 13;
  ice-world opening still open; results to be filled before press time; all times Beijing
  time). `spill_sweep` confirms **0 SPILL**. Fix verified, not just re-reported.

## Non-blocking observations (not defects)

- **O-1 — Q39** (`中餐申遗在第___届常会上通过评审。`, key `21`): `二十一` occurs 0× in
  P3 prose; answer is in the P8 note (`39. 21 — Die 21. Sitzung des Komitees.`).
  Already adjudicated non-blocking by the coordinator (standing adjudication set
  2026-12-08 20:10 UTC; zh-cn-it adjudication 2026-12-08 20:13 UTC); answer factually
  correct per the coordinator's external verification (新华社, Dec 1, 第21届常会).
  Recorded here as an observation only; not re-litigated.
- **O-2 — Q111** (`「画地为牢」落选了，说明什么？`, key `A`): `画地为牢` occurs 1× in the
  whole edition = the Q111 stem itself; the debate fact is only in the P8 note
  (`111. A — Sein Fehlen sorgte für Debatten.`). Already adjudicated non-blocking;
  answer factually correct per the coordinator's verification
  (《咬文嚼字》主编黄安靖, Dec 2). Observation only.
- **O-3 — Q112** (`十大流行语的第十个是___。`, key `中式DNA觉醒`): the term occurs 1× =
  the Q112 key itself; the B2 paragraph names 9 of the 10 buzzwords. Answer is in the
  P8 note (`112. 中式DNA觉醒 — Nr. 10: Erwachen der chinesischen DNA.`). Already
  adjudicated non-blocking; answer factually correct per the coordinator's verification
  (Dec 1 list, #10 中式DNA觉醒). Observation only.
- **O-4 — P1, `44.06亿元票房…第3名` (new observation, same class: core-inherited,
  both components sourced-correct, loose time attribution)**: `七年前，《复仇者联盟4》
  在内地拿下44.06亿元票房，冲上内地票房总榜第3名。` The figure 44.06亿 is the
  **cumulative total as of Nov 2026** (猫眼 data page: `44.06亿，累计票房`, 2026-11-10,
  including the Sept 2026 `加码臻享版` re-release), while the #3 ranking was the
  **2019 position** (2019-05-30 analyst report citing 猫眼: `总票房 42.38 亿，中国影史第三`,
  after 战狼2 56.8亿 and 流浪地球 46.54亿; likewise `豪取42.5亿元票房，攀升到中国影史票房第三`).
  The sentence merges the 2026 cumulative with the 2019 ranking under `七年前` — off by
  ~1.7亿 (≈4%) on the 2019 take. The sentence's point (a huge hit, #3 at the time) is
  substantially right, the content is core-inherited and identical in all 11 zh-cn
  editions, and the core passed 3 rounds FINAL — so this is filed as a non-blocking
  observation for the coordinator's record, not a defect and not a reason to reopen the core.

## Defects

None. 0 issues found in this round.

**Verdict: FINAL — 0 issues.**
