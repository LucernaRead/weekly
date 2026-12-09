# Proofread — round 2 (independent), W51 Korean / Traditional-Chinese reader (VOL.8)

Date: 2026-12-08. Proofreader: independent round-2 (fresh eyes, per brief).
Scope: full `.text.md` (1,129 lines, read in full), all 8 rendered cards (read in
full), all gates re-run from scratch — nothing taken from the builder's logs at
face value. The Korean core layer is core-certified FINAL (round 3, 2026-12-07);
this round re-judged the translated explanation layer, the s2t conversion, the
core-typo fix, and every mechanical gate.

## 1. SHA verification (all four match the coordinator's values)

| file | sha256 | match |
|---|---|---|
| `Lucerna-VOL8.pdf` (55,119,113 B) | `5ea418cb3aa0a6af6b4fc5b3c3f9c3aeb33632808e20d0d4aab066057b4b9265` | yes |
| `Lucerna-VOL8-web.pdf` (2,695,507 B) | `0c8b0c939782b2d8f1280ce43299db0a961eb75729c7bc9e2cb0c6f3cf85b0c5` | yes |
| `2026-w51-ko-zh-tw.text.md` (39,859 B) | `7dacb6823b56b0af593e55c9b1e55d33bb9a90395d3f8d110d0fae916397ec17` | yes |
| `ABSTRACT.txt` (377 B) | `abd5ea3285fe8a3b5452a92ceb3298f22d73173a0139512a695d15cafffae69e` | yes |

## 2. s2t correctness (highest-risk item — re-judged independently)

- **OpenCC cross-check:** `s2t(core text.md)` vs edition `text.md` (1,129 lines
  each) differs in exactly the documented places: slug line; `版`→`頁` in all
  page senses (7 lines); `峯`→`峰` (1 line); `爲`→`為` (3 lines); and the typo
  fix `猝期`→`延期` (1 line). No other differences.
- **Direct Simplified-only scan** (script, text.md + print text layer +
  ABSTRACT): 0 real Simplified characters. Two heuristic flags adjudicated as
  false positives: `峰` (shared character; Taiwan-standard form — OpenCC's
  `s2t` maps it to the variant `峯`, which is exactly why the builder corrected
  it) and `后` ×1 in `青龍影后` (Q32 key note — correct Traditional `后`
  "queen/best actress", not Simplified `後` "after"). Variant forms
  `峯/裏/爲/喫/祕` — 0 occurrences anywhere.
- **`版` in page senses: 0 occurrences** in the edition text.md and in the
  print text layer. Every page reference is `頁` (`第2頁練習`, `答案見第8頁`,
  `第1頁／共8頁`, …).
- **Taiwan forms throughout:** 頭條, 重新開工, 數字看本週, 即學即練, 本期目錄,
  本週詞語, 快訊, 閃電問答, 流感與年末結算, 燈光節與兩部電影, 足球，十年首冠,
  演唱會與新歌, 電池停了，什麼會停？, 三個級別，三個主題, 易錯診所, 本週句式,
  讀者園地, 本週金句, 下期預告, 測驗與答案, 參考答案, 裡 / 平台 / 為 / 吃 /
  秘 / 峰 — all correct.
- **ABSTRACT.txt:** 377 B, single line, no ASCII double quotes, Traditional
  Chinese, real topics (LG cyberattack, flu 48.2, Signal eps 4–5, two films
  Dec 16, FC Seoul title, concerts/new songs), masthead + A2–B2 + 150 exercises.

## 3. Core typo fix (content56.py:144)

- Edition renders the corrected form: `通過 · 유예 延期、暫緩 · 전년 동월
  去年同月。` — verified in `content56.py:144`, `text.md:737`, the freeze diff
  (removed `猝期、暂缓` / added `延期、暫緩` on P6), and visually on the P6
  card gloss box.
- **Core NOT touched:** `core-ko/content56.py:144` and
  `core-ko/2026-w51-ko-zh-cn.text.md:737` still carry `猝期` (mtimes 2026-12-07,
  unchanged). Flagged for the coordinator (see Observations): any other ko
  fan-out built from this core without the fix reproduces the typo.

## 4. P8 compare keydiff=[138, 139] — verified legitimate

`tools/p8.py compare` (re-run): **CLEAN**, missing=[], extra_count=0,
uncertain=[], keydiff=[138, 139]. Both are pure s2t translations of the same
sentences — Q138 `流感疑似患者比例为48.2人。` → `…為48.2人。`, Q139
`两部电影同一天上映。` → `兩部電影同一天上映。`. Q137 identical, Q140
identical, Q150 `✓` in both. `extract` noted set **150 of 150**.

## 5. Q42 three-way (c) miss — confirmed check artifact

My own token-aware key-in-article check normalises commas
(`1,000` → `1000`): Q42 key `1000` **passes** — the article writes the fee as
`1,000원` ("이용료는 1,000원이에요", P3 prose). The naive-substring miss is an
artifact of the check, not a content defect. (The identical naive check on the
core gives the identical miss, as the builder reported.)

## 6. P8 true last-line baseline — re-measured

- SVG `<text y>` (excluding footer): max **y=2514.92** (key row `38. 22 — …
  奧斯卡短名單當地時間日公佈`); footer rule y=2580 → **65.08 px clear**.
- Print PDF (PyMuPDF, P8): max body span bottom 1889.04 pt, footer rule at
  1935 pt; min P8 font **9.975 pt** (matches KIT).

## 7. D2 — re-measured independently (SVG + PIL + visual 3×)

- P3 `보신각` x=265.4; preceding Latin run `, DDP, ` x=184.6, same baseline
  y=607.52; PIL-measured run width 76.22 → ends 260.82, **gap 4.58 px**
  (≈ one 25 pt space, 6.09 px with kerning).
- P5 `김지웅의` x=227.7; preceding Latin run `'Afterglow', ` x=88.0,
  y=876.38; run width 133.64 → ends 221.64, **gap 6.06 px** (≈ exactly one
  space).
- Both sites visually confirmed at 3× (`d2-p3.png`, `d2-p5.png` in my scratch):
  clear spaces after `DDP,` and after `'Afterglow',`. D2 fixed.

## 8. Gates re-run (all on the shipped artifacts)

- `tools/freeze.py diff` (core SVG vs edition SVG): per-page added/removed
  strings exactly symmetric (p1 +20/−20, p2 +29/−29, p3 +24/−24, p4 +23/−23,
  p5 +24/−24, p6 +22/−22, p7 +33/−33, p8 +224/−224); CJK totals identical per
  page (e.g. p1 1458→1458); **added CJK 838, added Latin strings 0**. My own
  adjudication against `map.json` (233 entries): **added CJK chars not in any
  map new side: none; removed CJK chars not in any map old side: none**.
- `tools/freeze.py baseline` (re-run by me, after the core SVG restore noted
  below): **8/8 SVGs byte-identical** to the shipped core SVGs; core integrity
  intact (8 files re-hashed, unchanged by the run).
- `tools/p8.py extract`: noted set **150 of 150**; `compare`: **CLEAN**,
  keydiff=[138, 139] (see §4).
- `tools/occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent); audit **0 flags**.
- `boxtitle_check.py`: 101 titles, 1073 body lines, **0 DEFECT, 0 OBSERVE,
  0 marginal**.
- `spill_sweep.py`: 56 boxes, 406 candidates, **0 SPILL, 406 OBSERVE**.
- Text layer: `pdftotext` print vs web **byte-identical**, raw 51,185 B and
  `-layout` 92,509 B (both > 0).
- Registry (my own AST extraction from `content*.py`, independent of the
  builder's `registry.json`): **150 entries**, numbering continuous 1–150;
  by page 1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38; by level A2 50 /
  B1 73 / B2 27; by type 完成句子 48, 單選 52, 詞彙配對 16, 句型轉換 4, 造句 8,
  判斷 4, 完形單選 13, 翻譯 4, 寫作 1 — all matching the KIT.
  - (a) registry keys vs core registry keys: **147/150**, diff=[138, 139, 150]
    (legitimate translations, see §4).
  - (b) printed keys vs registry keys: **149/149** (excl. Q150); Q150 prints
    `150. ✓ 範文見本頁 H 區（151字）`.
  - (c) token-aware key-in-article (article corpus only — exercise stems and
    the Answers section excluded; comma-normalised): **116 auto-pass, 11
    misses, 22 manual, 1 skip (Q150 writing)**. All 11 misses adjudicated as
    check artifacts (Korean particle variants — `대전을` vs article
    `대전하나시티즌을`, `우승을`/`동시에`/`콘서트는` particle forms,
    transliteration `Dome` vs article `돔`, given-word subjects `저는`/`우리는`/
    `학생은`, `드라마를` for the drama `'두번째 시그널'`, `가족과` from the
    Chinese stem, `컴백` as a vocabulary word). All 22 manual items verified
    correct by hand against the articles (incl. Q139 `兩部電影同一天上映。` ←
    `영화 두 편이 같은 날 개봉해요`). **Real count: 149/149, 0 real misses.**
- Gloss check (my own AST + SVG check, 73 headwords): apparent misses
  adjudicated — 5 instruction lines (`빈칸에 알맞은 말을 넣으세요` etc., not
  word glosses), dictionary form `배출하다` (prose has `배출했어요`), `확정`
  (present on P4 in the C-section stem), `순서` (present in the issue via the
  P1 contents entry `조건과 순서의 말` and as the B1 section topic). 0 real
  misses.
- P7 golden sentences: **8/8 verbatim** from this issue's own articles
  (verified against the full text), each with its page attribution in-column
  and tight to the quote on the card.
- Dates/weekdays re-verified with `date -d` (Asia/Seoul): 12/6 Sun, 12/7 Mon,
  12/14 Mon – 12/20 Sun, 12/22 Tue, 12/24 Thu, 12/25 Fri, 12/9 Wed, 12/12 Sat,
  12/11 Fri, 12/31 Thu, 12/2 Wed, 12/3 Thu, 12/4 Fri — all correct.
- Model text: 151 chars excluding spaces (verified by AST evaluation of
  `MODELO` in `content8.py`); printed as `150. ✓ 範文見本頁 H 區（151字）`.
- Q130 option A `AAA를 봐요` is the deliberate distractor documented in the
  core's round 2 (AAA = Asia Artist Awards, the W50 P5 topic). Not an issue.

## 9. Visual sweep (all 8 cards read in full)

- P1: masthead, headline, drop cap, calendar, contents, word of the week,
  photo + caption, quiz 7–10 — clean; footer `第1頁／共8頁`.
- P2: flu + year-end articles, date strip, exercises 11–28 — clean.
- P3: Christmas photo + calendar, exercises 29–46, D2 site clear — clean.
- P4: standings box, fixtures diagram (4 boxes), relegation-playoff
  placeholder line, exercises 47–64 — clean.
- P5: SBS preview box, exercises 65–82, D2 site clear — clean.
- P6: LG table, gloss with the fixed `延期、暫緩`, exercises 83–100 — clean.
- P7: three grammar columns end above the rink photo; error clinic 4 items;
  reader-letter disclosure in Korean + Traditional Chinese; 8 golden sentences
  with page attributions; VOL.9 preview — clean.
- P8: exercises 113–150, answers block 1–150, model text, ski photo; key
  block ends 65.08 px above the footer rule — clean.
- No overflow, no overlap, no truncation, no orphan, no wrong image, no
  footer intrusion on any page.

## Observations (not defects — inherited from the core, recorded for the coordinator)

1. **Spaced `12 月` in 5 translated sentences** (P5 `你呢？12 月最想聽哪首新歌？`,
   P5 SBS preview box, P7 golden-sentence translations ×3) — identical 5
   occurrences in the core's own text; the core's established rendering, not
   introduced by this fan-out. Left as is.
2. **Core typo `猝期` still in the core** (`core-ko/content56.py:144`,
   `core-ko/2026-w51-ko-zh-cn.text.md:737`). Fixed in this edition only. Other
   ko fan-outs built from this core without the fix will reproduce it.
3. **Core SVG dir was transiently clobbered during this proofread:**
   `core-ko/svg/p3–p8` were overwritten with Spanish-footed SVGs at
   2026-12-08 21:34–21:37 UTC (sizes/timestamps match a ko-es-flavoured
   rebuild; likely another fan-out's freeze baseline writing into the shared
   core dir), then restored page by page (p1–p7 by 21:40, p8 by ~21:43). All 8
   now match the core KIT hashes, and my freeze baseline re-run passed 8/8.
   This edition's own SVGs/PDFs were never touched; my freeze diff and
   baseline ran on the restored files. Worth a coordinator look at which build
   writes into `core-ko/svg/`.
4. **Gloss words `확정` (P4) / `順序` (P7) / `컴백` (P8 F-section)** appear on
   the page / in the issue but not in feature-article prose (`확정` in the P4
   C-section stem; `順序` in the P1 contents entry `조건과 순서의 말`;
   `컴백` only as an
   F-section vocabulary word). All inherited verbatim from the core; all
   correctly explained. Not defects.

## Findings

None. 0 findings.

**Verdict: FINAL — 0 issues.**
