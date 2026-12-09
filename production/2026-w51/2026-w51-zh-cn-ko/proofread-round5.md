# Independent proofread, round 5 — 2026-w51-zh-cn-ko (FINAL)

Date: 2026-12-08. Reader: independent round-5 proofreader (fresh eyes,
full SOP §8 round). Build 3 + FIX4 (ABSTRACT one-word fix). This report
is the independent verdict; the builder's round-1 self-proofread
(`proofread-round1-self.md`), round-2/3/4 reports, and the fix agents'
`FIX2-LOG.md` / `FIX3-LOG.md` / `FIX4-LOG.md` were used only as
checklists to re-verify, not as evidence.

Edition: target zh-cn, native ko, VOL.8, 2026-12-14–2026-12-20.
Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-cn-ko/`
Core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-zh-cn/`
Scratch (logs/scripts/crops):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-cn-ko-r5-dec08/`

## 1. SHA re-verification (coordinator's build-3 + FIX4 values)

All four match exactly (byte counts included), re-verified at the end
of this round — no file changed during the proofread:

| file | bytes | sha256 | match |
|---|---|---|---|
| `2026-w51-zh-cn-ko.text.md` | 50,661 | `88686a6b6fd812828e4c40685e266289f8a29b9b1626a5faff236cd1feb4a128` | YES |
| `Lucerna-VOL8-zh-cn-ko.pdf` (print) | 26,436,519 | `7ded0df305d89c2a73f2e055a0f781bd2872374172613f11da03cf38bd42b98a` | YES |
| `Lucerna-VOL8-zh-cn-ko-web.pdf` (web) | 3,137,166 | `13ce6ac79194377d1fd771f881347be2cb8027e1ab4c21ee91d4a50ef3492cbc` | YES |
| `ABSTRACT.txt` | 328 | `dfee8aee83c3cd9d104474dfc9b426781f71c393c3a18f73ca28457e3d9627cd` | YES |

## 2. Round-4 fix verified (설상 → 루지)

- `ABSTRACT.txt:1` reads `… 빙설대세계 개장 임박, 중식의 유네스코 등재, 루지 월드컵과 CBA, 대학원 입시와 지원자 수 — …` ✓
- `루지 월드컵` in `ABSTRACT.txt`: 1×, in place. ✓
- `설상` in the edition's build content (sources, SVG, text.md, both
  PDFs, ABSTRACT.txt): **0×**. ✓
- `ABSTRACT.txt` still a single line, 328 B, no ASCII double quotes;
  still contains 刊名 / VOL.8 / 日期 / 150개 / A2~B2. ✓
- Round-3 fix still in place: `중찬` 0× in build content (only remaining
  occurrences are inside `proofread-round3.md` / `proofread-round4.md` /
  `FIX3-LOG.md` / `FIX4-LOG.md` themselves, describing the old defect —
  not build content). ✓
- Round-2 fix still in place: joined text contains `词元이` 1×,
  `词元가` 0×. ✓
- Unchanged files re-verified: text.md / print PDF / web PDF SHAs
  match the FIX4-LOG.md §5 table (identical to round-3/4 pins). ✓

## 3. ABSTRACT word-by-word check (fresh, full read — not only the fixed word)

`『Lucerna』 간체 중국어 주간지 VOL.8, 2026년 12월 14일~20일, 한국어 해설판: 어벤져스 5 개봉, 빙설대세계 개장 임박, 중식의 유네스코 등재, 루지 월드컵과 CBA, 대학원 입시와 지원자 수 — 이번 주 화제를 소재로 한 연습문제 150개와 전 답안, 수준 A2~B2.`

- 『Lucerna』 ✓ brand; 간체 중국어 주간지 ✓ (Simplified Chinese weekly);
  VOL.8 ✓; 2026년 12월 14일~20일 ✓ (issue week); 한국어 해설판 ✓.
- 어벤져스 5 개봉 ✓ (Avengers 5 opening, P1 Dec 16).
- 빙설대세계 개장 임박 ✓ (Ice and Snow World opening imminent, P2).
- 중식의 유네스코 등재 ✓ (Chinese cuisine UNESCO listing, P3 Dec 1).
- 루지 월드컵과 CBA ✓ (luge world cup — P4, Yanqing — and CBA;
  루지 is the issue's own term throughout: P4 band `루지와 CBA`,
  gloss `雪橇 — 루지`, `루지를 타 본 적 있니?`, key `雪橇 = 루지`).
- 대학원 입시와 지원자 수 ✓ (postgraduate exam + applicant numbers, P5/P6).
- 연습문제 150개와 전 답안 ✓ (150 questions, all answers); 수준 A2~B2 ✓.
- No other sport/food/exam term error in the abstract. No 설상, no 중찬,
  no other miscategorisation.

## 4. Gates re-run (all by this proofreader, on build 3 + FIX4)

- **freeze baseline** (`tools/freeze.py baseline`, build-copy run):
  **8/8 SVGs byte-identical**. P7 is the build-3 hash `907af42a…`,
  the other seven match the KIT build-2 hashes. Shipped SVGs unchanged
  by the run (core SVGs re-hashed, unchanged). PASS.
- **freeze diff** (`tools/freeze.py diff`, no `--strict-cjk`): rc=0.
  Added CJK 3,464 chars, **0 non-Hangul**. Added Latin strings 171 —
  content-identical to the set rounds 2–4 inspected and cleared
  (JSON differs from round 4's only in the relative-vs-absolute path
  strings). PASS.
- **p8 compare**: CLEAN. Core 150 noted, edition 150 noted,
  missing=[], extra_count=0, keydiff=[]. PASS.
- **occlusion audit** (real audit, not `--selftest`): selftest OK (all
  6 planted classes fired, clean controls silent); **0 flags**. PASS.
- **boxtitle check**: 56 titles, 876 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal. PASS.
- **spill sweep**: 36 boxes, 157 candidates, 0 SPILL, 157 OBSERVE
  (JSON content-identical to round 4's; observes adjudicated non-spill).
  PASS.
- **Text layer**: print vs web `pdftotext -layout` byte-identical
  (84,808 B layout; 46,199 B raw). 8 pages, 1462.5×2025 pt, both
  PDFs. PASS.
- **P8 baseline** (print PDF, PyMuPDF span origins, footer excluded):
  max content baseline **1892.77 pt = 2523.7 px**, 36.3 px above the
  2560 px bottom; min font 9.975 pt (P8 and all pages), identical to
  build 2 / rounds 3–4. PASS.
- **D2 junctions** (fresh independent measurement, corrected ink-to-ink
  definition, 221 junctions): gap distribution 0×1, 4×2, 5×38, 6×90,
  7×59, 8×26, 9×4, 10×1 — byte-identical to rounds 3–4. The single 0 px
  junction is p2 y=168 `AI → 휴대폰`, visually re-verified on a fresh
  build-3 crop (`p2-168-r5b.png`): a clear space is visible — the 0 px
  reading is a measurement artifact (the dark green band background
  reads as ink under the <180 threshold). All other gaps 4–10 px.
  D2 PASS, no D2b needed.
- **Registry** (fresh dump in the freeze-baseline build-copy only —
  never in the real edition dir, never in a process that loaded another
  edition's modules): TOTAL 150; by page 10/18/18/18/18/18/12/38;
  levels A2 60 / B1 64 / B2 26; types 完成句子 69 / 单选 49 /
  词汇配对 20 / 完形单选 11 / 写作 1; MCQ keys A 23 / B 23 / C 14;
  numbering `n` = 1..150 sequential; model Q150 = 132 chars.
  Registry JSON byte-identical to round 4's. (Note: the reused dump
  script's final print uses key `num` while entries use `n`, so it
  exits 1 after writing the JSON — same pre-existing quirk as round 4;
  numbering was verified directly from the JSON instead.) PASS.
- **Three-way key check** (fresh run, `three_way_r5.py`): (a) edition
  registry vs fresh core registry (dumped in a separate process from a
  core copy): **150/150** page/level/type/key match; notes differ on
  149/150 (the 150th is the digits-only note `474 − 347 = 127.`,
  correctly unchanged). 83 digit-bearing note diffs, all re-verified
  as correct unit/format conversions (same list as rounds 3–4; no value
  changed). (b) printed keys in the PDF answers block: **150/150**
  (Q150 as `150. ✓`). (c) key-in-article, token-aware: **67/69** —
  the two missing keys are Q39 `21` and Q112 `中式DNA觉醒`
  (adjudicated non-blocking, see §6); Q39's key has no genuine
  standalone occurrence in the prose under the token-aware test.
  (d) text.md line diff vs core: gained 3217 / lost 688, all
  token-per-line furniture artifacts. Three-way log byte-identical to
  round 4's. PASS.

## 5. Full read (all 407 Korean string literals + all 150 notes + full text.md)

- Read all 407 Korean string literals extracted fresh from the edition
  sources (`korean-strings-r5.txt`). Content set identical to round 4's
  extraction (286 unique strings; the only diff is my file's
  `file :: string` line format vs round 4's bare strings). Korean is
  clean throughout: no particle errors, no spelling errors, consistent
  imperatives (`채우라`, `고르라`, `맞추라`), consistent `p. N` refs
  and `TO-FILL:` labels. No U+FFFD anywhere in sources, text.md or SVGs.
- **Facts/dates re-checked** (`date -d`, 2026-12-08): Dec 16 Wed,
  Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 13 Sun, Dec 14 Mon, Dec 1
  Tue, Dec 2 Wed, Dec 5 Sat, Dec 6 Sun, Dec 7 Mon, Dec 11 Fri, Dec 22
  Tue, Dec 31 Thu, Dec 12 Sat, Dec 4 Fri, Jan 5 2027 Tue — all correct.
  Chart arithmetic: 474−343=131, 347−343=4, 474−347=127, 4/343≈1.2%,
  347−335=12 — all correct. CBA schedule cross-checked: Dec 14 six
  games (广州–北控，吉林–广厦，广东–四川，北京–福建，辽宁–天津，
  江苏–浙江稠州) ✓ Q58=6; Beijing four games (14/16/18/20) ✓ Q59=4;
  Dec 16 辽宁–北京 ✓ Q53; Dec 18 江苏–辽宁 ✓ Q54; Dec 19 广东–北控
  ✓ Q55; Dec 20 北京–辽宁 ✓ Q50; WCBA Dec 20 ✓ Q60. P1 calendar,
  快讯 and P4/P5/P6 agree on every date. All 150 answers re-read
  against their stems/articles; every key is correct against the
  issue's own text (see §4 three-way check). Model essay 132 chars,
  within the 120–180 requirement.
- **P7 本周金句**: all 8 quotes verified verbatim in the edition's
  flat text and in the core's flat text, all from this issue's own
  articles: 预售破亿 (p.1), 去之前，先看公告 (p.2), 三餐四季 (p.3),
  先看出发，再看过弯 (p.4), 先考这一轮 (p.5), 曲线第一次拐了头
  (p.6), 词元登顶 (p.7), 先看数字，再看说法 (p.6).
- **P7 attribution lines** in-column, tight to their quotes
  (error clinic, sentence frame, readers' garden + editor's example
  letter with disclosure; no real letter arrived, promise carried to
  VOL.9 — matches KIT §3).
- **TO-FILL ×3** present in Korean, unfilled (P3 Star Awards,
  P4 PMGC/PGC, P5 post-exam reactions; 6 occurrences in text.md =
  3 items × Chinese + Korean); Harbin opening date still TBC as in
  the core.
- **Furniture (F1 class)**: section titles keep Chinese + Korean gloss
  (头条　톱 기사, 生活　생활, 文化　문화, 体育　스포츠, 青年　청년,
  深读　심층 읽기, 词语　언어 포인트, 测验与答案　시험과 정답);
  footer left keeps Chinese (`Lucerna　简体中文周报 VOL.8　LUCERNA —
  간체 중국어 주간지`); gloss prefix `참고｜` kept in Chinese;
  exercise headers keep Chinese + Korean gloss. The P1 badge is fully
  Korean (`중국어 간체 텍스트　한국어 해설 — 한국어 독자를 위한 판`) —
  see §6 observation (settled pair convention since W43, not an
  edition defect).
- **8 cards viewed** (p1–p8, full resolution): no overflow, overlap,
  truncation, orphan, wrong image, or footer intrusion. P4 luge photo
  re-confirmed against the source asset `assets/luge.jpg`: the
  "van…" track-wall lettering cut at the right edge is in the source
  photo itself (Vancouver wall), not a layout crop; caption
  `2010年温哥华冬奥会` as claimed. P6 chart title `(만 명)` renders
  correctly; bars 474/438/388/343/347 correctly labelled with the
  教育部 Nov 13 source line. P7 `词元이` sentence renders cleanly.
  P8 answers block ends 36.3 px above the footer.

## 6. Observations (checked, NOT defects)

- **Q39 / Q111 / Q112 — adjudicated non-blocking** (coordinator
  adjudication, per task brief): keys not derivable from article prose,
  but present in the P8 answer notes. Not re-litigated. Key-in-article
  (token-aware) missing keys remain Q39 and Q112 only.
- **P1 badge is fully Korean** (no Chinese retained), unlike sibling
  editions zh-cn-ja (`简体中文正文　日本語解説`) and zh-cn-de
  (`简体中文正文　德语讲解 — …`), which retain the Chinese label.
  Recorded as an observation, not a defect: this exact badge string
  is the zh-cn-ko pair convention since W43 (identical in W43, W45,
  W46, W47, W48, W49, W50), documented in this edition's KIT §1 as
  the pair convention, and passed by rounds 1–4. Changing it would be
  a family-convention decision for the coordinator, not an edition
  fix. (For reference: the core badge is
  `简体中文正文　英语讲解 — SIMPLIFIED CHINESE TEXT　EXPLANATIONS IN ENGLISH`;
  the ko badge translates the English-gloss half into Korean.)
- P2 `편지 환영, 진짜 편지를 싣는다` — terse but grammatical and
  idiomatic. Accepted as-is (as in rounds 2–4).
- P1 gloss `贺岁档 — 설날 영화 시즌` — faithful rendering of the
  core's English gloss `the New Year film season`. Accepted as-is.
- Core P6 chart-title English gloss `(millions)` is wrong (values
  are in 万人 units; 474 = 474만) — core-side observation only;
  this edition's Korean title `(만 명)` is correct and consistent
  with the Chinese （万人）. Not an edition defect.
- Q55 note `베이징 BG` (北控) mirrors the core's English note
  `Beijing BG` exactly. Not a defect.
- TO-FILL items (§3 of KIT) and the Harbin opening date remain
  open, as in the core.
- `WEEKLY-KIT.md` §6 still pins the build-2 SHAs (build-3 record is
  `FIX2-LOG.md`, per that log; KIT unmoved by design) — not a defect
  per the task brief.

## 7. Defects

None. 0 issues in this full round.

## 8. Verdict

**Verdict: FINAL — 0 issues.**
