# Independent proofread, round 4 — 2026-w51-zh-cn-ko (NOT FINAL)

Date: 2026-12-08. Reader: independent round-4 proofreader (fresh eyes,
full SOP §8 round). Build 3 + ABSTRACT fix (FIX3). This report is the
independent verdict; the builder's round-1 self-proofread
(`proofread-round1-self.md`), round-2 report (`proofread-round2.md`),
round-3 report (`proofread-round3.md`), and the fix agents' `FIX2-LOG.md`
/ `FIX3-LOG.md` were used only as checklists to re-verify, not as
evidence.

Edition: target zh-cn, native ko, VOL.8, 2026-12-14–2026-12-20.
Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-cn-ko/`
Core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-zh-cn/`
Scratch (logs/scripts/crops):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-cn-ko-r4-dec08/`

## 1. SHA re-verification (coordinator's build-3 + FIX3 values)

All four match exactly (byte counts included):

| file | bytes | sha256 | match |
|---|---|---|---|
| `2026-w51-zh-cn-ko.text.md` | 50,661 | `88686a6b6fd812828e4c40685e266289f8a29b9b1626a5faff236cd1feb4a128` | YES |
| `Lucerna-VOL8-zh-cn-ko.pdf` (print) | 26,436,519 | `7ded0df305d89c2a73f2e055a0f781bd2872374172613f11da03cf38bd42b98a` | YES |
| `Lucerna-VOL8-zh-cn-ko-web.pdf` (web) | 3,137,166 | `13ce6ac79194377d1fd771f881347be2cb8027e1ab4c21ee91d4a50ef3492cbc` | YES |
| `ABSTRACT.txt` | 328 | `9b58b3e8b8055a826690bd98dbc92dc4cf88ee4ed1b6db91d5cccaba4b515823` | YES |

## 2. Round-3 fix verified in every layer (중찬 → 중식)

- `ABSTRACT.txt:1` reads `… 빙설대세계 개장 임박, 중식의 유네스코 등재, 설상 월드컵과 CBA, …` ✓
- `중식의 유네스코 등재` in `ABSTRACT.txt`: 1×, in place. ✓
- `중찬` in the edition's build content (sources, SVG, text.md, both
  PDFs, ABSTRACT.txt): **0×**. The only remaining occurrences in the
  edition dir are inside `proofread-round3.md` and `FIX3-LOG.md`
  themselves, describing the old defect — not build content. ✓
- `ABSTRACT.txt` still a single line (1 newline), 328 B, no ASCII
  double quotes; still contains 刊名 / VOL.8 / 日期 / 150题 / A2~B2. ✓
- Round-2 fix still in place: joined text contains `词元이` 1×,
  `词元가` 0× (raw token-per-line export splits it as `词 / 元이`
  across two lines — expected, not a defect); `词元가` occurs nowhere
  in sources, SVG, text.md or either PDF (only in `proofread-round2.md`
  / `FIX2-LOG.md` / `proofread-round3.md`, describing the old defect). ✓
- Unchanged files re-verified: text.md / print PDF / web PDF SHAs
  match the FIX3-LOG.md §5 table (identical to round-3 pins). ✓

## 3. Gates re-run (all by this proofreader, on build 3 + FIX3)

- **freeze baseline** (`tools/freeze.py baseline`, build-copy run):
  **8/8 SVGs byte-identical**. P7 is the build-3 hash `907af42a…`
  (FIX2-LOG), the other seven match the KIT build-2 hashes. Shipped
  SVGs unchanged by the run. PASS.
- **freeze diff** (`tools/freeze.py diff`, no `--strict-cjk`): rc=0.
  Added CJK 3,464 chars, all Hangul (0 non-Hangul). Added Latin
  strings 171 — byte-identical set to the one rounds 2–3 inspected and
  cleared. The freeze-diff JSON is byte-identical to round 3's. PASS.
- **p8 compare**: CLEAN. Core 150 noted, edition 150 noted,
  missing=[], extra_count=0, keydiff=[]. PASS.
- **occlusion audit**: selftest OK (all 6 planted classes fired,
  clean controls silent); **0 flags**. PASS.
- **boxtitle check**: 56 titles, 876 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal. PASS.
- **spill sweep**: 36 boxes, 157 candidates, 0 SPILL, 157 OBSERVE
  (same counts as rounds 2–3; observes adjudicated non-spill). PASS.
- **Text layer**: print vs web `pdftotext -layout` byte-identical
  (84,808 B layout; 46,199 B raw). 8 pages, 1462.5×2025 pt, both
  PDFs. PASS.
- **P8 baseline** (print PDF, PyMuPDF span origins, footer excluded):
  max content baseline **1892.8 pt = 2523.7 px**, 36.3 px above the
  2560 px bottom; min font 9.975 pt (P8 and all pages), identical to
  build 2 / round 3. PASS.
- **D2 junctions** (fresh independent measurement, corrected ink-to-ink
  definition, 221 junctions): gap distribution 0×1, 4×2, 5×38, 6×90,
  7×59, 8×26, 9×4, 10×1 — byte-identical to round 3. The single 0 px
  junction is p2 y=168 `AI → 휴대폰`, visually re-verified on a fresh
  build-3 crop (`p2-168-r4b.png`): a clear space is visible — the 0 px
  reading is a measurement artifact (the dark green band background
  reads as ink under the <180 threshold). All other gaps 4–10 px.
  D2 PASS, no D2b needed.
- **Registry** (fresh `dump_reg_r4.py` run in the freeze-baseline
  build-copy only — never in the real edition dir, never in a process
  that loaded another edition's modules): TOTAL 150; by page
  10/18/18/18/18/18/12/38; levels A2 60 / B1 64 / B2 26; types
  完成句子 69 / 单选 49 / 词汇配对 20 / 完形单选 11 / 写作 1;
  MCQ keys A 23 / B 23 / C 14; numbering `n` = 1..150 sequential;
  model Q150 = 132 chars. Registry JSON byte-identical to round 3's.
  PASS.
- **Three-way key check** (fresh implementation, `three_way_r4.py`):
  (a) edition registry vs fresh core registry (dumped in a separate
  process from a core copy): **150/150** page/level/type/key match;
  notes differ on 149/150 (the 150th is the digits-only note
  `474 − 347 = 127.`, correctly unchanged). 83 digit-bearing note
  diffs, all re-verified as correct unit/format conversions (same list
  as round 3; no value changed). (b) printed keys in the PDF answers
  block: **150/150** (Q150 as `150. ✓`). (c) key-in-article,
  established plain-substring method: **68/69** — the single missing
  key is Q112 `中式DNA觉醒` (adjudicated non-blocking, see §5);
  token-aware re-measurement additionally shows Q39's key `21` has no
  genuine standalone occurrence in the prose (same adjudicated Q39
  observation round 3 recorded). (d) text.md line diff vs core: same
  counts as round 3 (gained 3217 / lost 688, all token-per-line
  furniture artifacts). Three-way log byte-identical to round 3's.
  PASS.

## 4. Full read (all 407 Korean string literals + all 150 notes)

- Read all 407 Korean string literals extracted fresh from the edition
  sources (`korean-strings-r4.txt`). Normalised comparison vs round 3's
  extraction: the only differences are extraction-splitting artifacts
  (multi-line strings, `{NCHARS}`/`{pg}`/`{n}` template placeholders
  joined vs split, one bslib4 furniture string `참고｜`) — no content
  difference. Korean is clean throughout: no particle errors, no
  spelling errors, consistent imperatives (`채우라`, `고르라`,
  `맞추라`), consistent `p. N` refs and `TO-FILL:` labels. No U+FFFD
  anywhere in sources, text.md or SVGs.
- **Facts/dates re-checked** (`date -d`, 2026-12-08): Dec 16 Wed,
  Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 13 Sun, Dec 14 Mon, Dec 1
  Tue, Dec 2 Wed, Dec 5 Sat, Dec 6 Sun, Dec 7 Mon, Dec 11 Fri, Dec 22
  Tue, Jan 5 2027 Tue — all correct; additionally Dec 31 Thu
  ("12月31日星期四是跨年夜" ✓) and Dec 12 Sat / Dec 4 Fri (no weekday
  claimed for either). Chart arithmetic: 474−343=131, 347−343=4,
  474−347=127, 4/343≈1.2%, 347−335=12 — all correct. All 150 answers
  re-read against their stems/articles; every key is correct against
  the issue's own text (see §3 three-way check).
- **P7 本周金句**: all 8 quotes verified verbatim in the edition's
  flat text and in the core's flat text, all from this issue's own
  articles: 预售破亿 (p.1), 去之前，先看公告 (p.2), 三餐四季 (p.3),
  先看出发，再看过弯 (p.4), 先考这一轮 (p.5), 曲线第一次拐了头
  (p.6), 词元登顶 (p.7 — `词元登顶了` in the core P7 A2 paragraph,
  `「词元登顶」` in the core P7 金句), 先看数字，再看说法 (p.6).
- **P7 attribution lines** in-column, tight to their quotes
  (error clinic, sentence frame, readers' garden + editor's example
  letter with disclosure; no real letter arrived, promise carried to
  VOL.9 — matches KIT §3).
- **TO-FILL ×3** present in Korean, unfilled (P3 Star Awards,
  P4 PMGC/PGC, P5 post-exam reactions; 6 occurrences in text.md =
  3 items × Chinese + Korean); Harbin opening date still TBC as in
  the core.
- **8 cards viewed** (p1–p8, full resolution): no overflow, overlap,
  truncation, orphan, wrong image, or footer intrusion. P4 luge photo
  re-confirmed as the source asset (Olympic rings, luger, "van…"
  track-wall lettering is part of the source photo, not a layout
  defect); caption `2010年温哥华冬奥会` as claimed. P6 chart title
  `(만 명)` renders correctly; bars 474/438/388/343/347 correctly
  labelled with the 教育部 Nov 13 source line. P7 `词元이` sentence
  renders cleanly. P8 answers block ends 36.3 px above the footer.
- **ABSTRACT.txt wording**: all five topic items checked against the
  issue — 어벤져스 5 개봉 ✓, 빙설대세계 개장 임박 ✓, 중식의 유네스코
  등재 ✓ (round-3 fix), 대학원 입시와 지원자 수 ✓, 연습문제 150개 /
  A2~B2 ✓ — except `설상 월드컵`, the defect in §6.

## 5. Observations (checked, NOT defects)

- **Q39 / Q111 / Q112 — adjudicated non-blocking** (coordinator
  adjudication, per task brief): key not in the article prose, but
  present in the P8 answer notes. Not re-litigated. Key-in-article
  (established plain-substring method) single missing key remains
  Q112 only.
- P2 `편지 환영, 진짜 편지를 싣는다` — terse but grammatical and
  idiomatic. Accepted as-is (as in rounds 2–3).
- P1 gloss `贺岁档 — 설날 영화 시즌` — faithful rendering of the
  core's English gloss `the New Year film season`. Accepted as-is.
- Core P6 chart-title English gloss `(millions)` is wrong (values
  are in 万人 units; 474 = 474만) — core-side observation only;
  this edition's Korean title `(만 명)` is correct and consistent
  with the Chinese （万人）. Not an edition defect.
- TO-FILL items (§3 of KIT) and the Harbin opening date remain
  open, as in the core.
- `WEEKLY-KIT.md` §6 still pins the build-2 SHAs (build-3 record is
  `FIX2-LOG.md`, per that log; KIT unmoved by design) — not a defect
  per the task brief.

## 6. Defect (1)

### Defect 1 — ABSTRACT.txt calls the luge world cup `설상 월드컵`

- **Location**: `ABSTRACT.txt:1` (only occurrence in the edition;
  `설상` appears 1× in `ABSTRACT.txt` and nowhere else in sources,
  SVG, text.md or PDFs; it appears in no other W51 edition's
  ABSTRACT.txt).
- **Text**: `… 빙설대세계 개장 임박, 중식의 유네스코 등재, 설상 월드컵과 CBA, …`
- **Problem**: the event in this issue is the **luge world cup**
  (雪橇世界杯, P4, Dec 14–20, Yanqing). Luge is a sled event run on
  an ice track — in Korean sports terminology a 썰매/빙상 종목, not a
  설상 (snow) 종목. 설상 종목 means ski/snowboard events; the standard
  Korean term for this event is **루지 월드컵** — as Korean media use
  it (e.g. 문화체육관광부/korea.kr: "2017 루지월드컵 & 팀계주월드컵",
  "루지월드컵대회") and as this very issue uses it throughout its own
  body: P4 band `루지와 CBA`, gloss `xuěqiāo 雪橇 — 루지`, exercise
  `루지를 타 본 적 있니?`, matching key `雪橇 = 루지`. The abstract
  is the one place in the edition that says `설상`, and it both
  miscategorises the sport (snow vs ice track) and contradicts the
  issue's own terminology. A Korean reader searching `설상 월드컵`
  finds ski world cups, not luge. The abstract is reader-facing (it
  becomes the md frontmatter `abstract` and the site/SEO description
  at insert time), so a wrong sport term there is a real edition-layer
  language error, same class as the round-3 `중찬` defect. Rounds 1–3
  checked only the abstract's format and the `중찬` wording and did
  not catch this one.
- **Fix**: in `ABSTRACT.txt`, change `설상 월드컵과 CBA` to
  `루지 월드컵과 CBA`. One word, ABSTRACT.txt only — no rebuild of
  SVGs/PDFs/text.md is needed (ABSTRACT.txt does not enter rendering).
  Same-length swap (설상 → 루지, 2 syllables, 6 bytes each): the file
  stays 328 B, single line, no ASCII double quotes. The ABSTRACT.txt
  SHA will change and must be re-pinned at insert time. After the fix,
  this edition needs one more full proofread round per SOP §8 rule 4
  (the fix is outside the built artifacts, but the loop rule is the
  loop rule).

## 7. Verdict

**Verdict: NOT FINAL — 1 issue.**
