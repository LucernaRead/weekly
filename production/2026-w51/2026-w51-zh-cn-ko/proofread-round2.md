# Independent proofread, round 2 — 2026-w51-zh-cn-ko (NOT FINAL)

Date: 2026-12-08. Reader: independent round-2 proofreader (fresh eyes,
full SOP §8 round). Build 2. This report is the independent verdict; the
builder's round-1 self-proofread (`proofread-round1-self.md`) was used
only as a checklist to re-verify, not as evidence.

Edition: target zh-cn, native ko, VOL.8, 2026-12-14–2026-12-20.
Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-cn-ko/`
Core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-zh-cn/`
(note: the task message's core path `2026-w51-zh-cn-zh-cn/` does not
exist; the actual core directory is `core-zh-cn/`, per the KIT).
Reference edition `2026-w51-en-ko` verified to exist (FINAL, 0 issues);
it is a different target (en), so it is not comparable for the Q112
question below. Scratch (logs/scripts/crops):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-cn-ko-r2-dec08/`

## 1. SHA re-verification (coordinator's build-2 values)

All four match exactly:

| file | bytes | sha256 | match |
|---|---|---|---|
| `Lucerna-VOL8-zh-cn-ko.pdf` (print) | 26,436,516 | `42400f71d19f146130736473d19fa98208d059754ea9079d627f000675ad9809` | YES |
| `Lucerna-VOL8-zh-cn-ko-web.pdf` (web) | 3,137,158 | `fa41338e4a40c314a025813e88905e5f89c8d93e4b7f025b49512ef4b302a412` | YES |
| `2026-w51-zh-cn-ko.text.md` | 50,661 | `8d7506830d99286121efc4c5e04bc528dfca3bc965b1b078a2ead9ef870472c5` | YES |
| `ABSTRACT.txt` | 328 | `ea67f0fe78c0118eb8e0c18779e6ac41aafcfde72dae3c86f98a2623c12d5460` | YES |

## 2. Gates re-run (all by this proofreader, on build 2)

- **freeze diff** (`tools/freeze.py diff`, no `--strict-cjk`): rc=0.
  Added CJK 3,464 chars, all Hangul (0 non-Hangul). Added Latin
  strings 171 — inspected every one in `freeze-diff.json`: all are
  fragments (pinyin re-segmentation, acronyms CBA/PMGC/PGC/AI/DNA,
  brand Lucerna/LUCERNA, level tags, `p. N` refs, P8 key prefixes
  `N. X — `, `TO-FILL:`, `VOL.9`, `Token`, `China Haul`). No
  untranslated English sentence remains. Adjudicated PASS.
- **p8 compare**: CLEAN. Core 150 noted, edition 150 noted,
  missing=[], extra_count=0, keydiff=[]. PASS.
- **occlusion audit**: selftest OK (all 6 planted classes fired,
  clean controls silent); **0 flags**. PASS.
- **boxtitle check**: 56 titles, 876 body lines, 0 DEFECT,
  0 OBSERVE. PASS.
- **spill sweep**: 36 boxes, 157 candidates, 0 SPILL, 157 OBSERVE
  (adjudicated non-spill). PASS.
- **Text layer**: print vs web `pdftotext -layout` byte-identical
  (84,808 B layout; 46,199 B raw). 8 pages, 1462.5×2025 pt, both
  PDFs. PASS.
- **P8 baseline** (PDF span origins, footer excluded): max content
  baseline **1892.8 pt = 2523.7 px**, 36.3 px above the 2560 px
  bottom. Min font 9.98 pt (P8 9.975 pt), identical to the core.
  PASS.
- **D2 junctions** (fresh independent measurement, 221 junctions):
  naive boundary-column definition gives 22 zero-gaps; with the
  corrected ink-to-ink definition (tight band y−0.75·size…y+0.3·size,
  gap = first ink right of the boundary − last ink left − 1) only
  **1** zero-gap remains: p2 y=168 `AI → 휴대폰`. Visually verified
  in the card crop (`p2-168-r2.png`): a clear space is visible —
  the 0 px reading is a measurement artifact (the dark green band
  background, value ~59, reads as ink under the <180 threshold).
  All other gaps 4–10 px. D2 PASS, no D2b needed.
- **Registry** (fresh `dump_reg.py` run): TOTAL 150; by page
  10/18/18/18/18/18/12/38; levels A2 60 / B1 64 / B2 26; types
  完成句子 69 / 单选 49 / 词汇配对 20 / 完形单选 11 / 写作 1;
  MCQ keys A 23 / B 23 / C 14; model Q150 = 132 chars (recounted
  from the `MODELO` literal in `content8.py:96-98`: 132). PASS.

## 3. Full read (all 409 Korean string literals + all 150 notes)

- Read all 409 Korean string literals extracted from the edition
  sources (`korean-strings-r2.txt` in scratch) and all 8 cards.
- **150 notes vs core, digit-by-digit**: key/page/level/type
  identical 150/150. Notes differ on 149/150 (the 150th is the
  digits-only note `474 − 347 = 127.`, correctly unchanged). All 76
  digit-bearing differences are correct unit/format conversions,
  arithmetically re-verified: 1.25M m² → 125만; ¥100M → 1억;
  ¥4.406B → 44.06억; 400,000 m³ → 40만; 12M → 1,200만;
  $3M → 300만 달러; $1.5M → 150만 달러; 3.47M → 347만;
  190,500 → 19만 500명; 4.74M → 474만; 4.38M → 438만;
  3.88M → 388만; 1.31M → 131만; 3.43M → 343만;
  3.15–3.35M → 315만~335만; 120,000 → 12만; 40,000 → 4만;
  ¥300M → 3억; 21:06 → 21시 06분; Dec 16 etc. No value changed.
- **Key-in-article**: 68/69. The single missing key is Q112 (see
  defect 2 below). All other 68 fill-in keys occur in the article
  prose.
- **Core sentences**: 156 pure-Chinese core sentences checked
  against the edition `.text.md`; 1 absent —
  `大结果是说把小快乐、小收获也叫“大结果”，反着说。` — explained:
  it belongs to one of the four translated P7 mixed paragraphs
  (content7.py:43); the Chinese terms survive inline in the Korean
  text. Not a defect.
- **Round-1 fixes re-verified independently in the rendered PDF**:
  P6 chart title `(만 명)` ✓ (renders
  `考研报名人数（万人）　대학원 입시 지원자 (만 명)`); Q74/Q76
  `전공 과목 (I)/(II)` ✓; Q18 `표준 티켓 328위안` ✓. No remnants
  of `백만 명` / `업무 과목` / `표준권` anywhere in the PDF.
- **8 cards viewed** (p1–p8): no overflow, overlap, truncation,
  orphan, wrong image, or footer intrusion. P7 attribution lines
  in-column, tight to their quotes. P7 本周金句: all 8 quotes are
  from this issue's own articles with correct page refs
  (p. 1/2/3/4/5/6/6/7). P4 luge caption `2010年温哥华冬奥会`
  as claimed. P8 story Q141–146 weekdays all correct
  (Dec 14 Mon, Dec 16 Wed, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun).
- **Facts/dates re-checked against fresh sources** (`date -d` +
  web): Dec 16 Wed, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 13 Sun,
  Dec 1 Tue, Dec 22 Tue, Jan 5 2027 Tue — all correct. 咬文嚼字
  2026十大流行语 (published Dec 1, 2026): exactly the issue's 10
  terms, five AI-related (词元、手搓、××友好型、新大众××、一人公司),
  `中式DNA觉醒` is #10 — key factually correct. 考研: 教育部
  Nov 13, 2026 — 2027报名 347万, 2026年 343万 (+4万), 2023年 474万
  peak, 2024年 438万, 2025年 388万, 三年合计减少 131万; exam
  Dec 19–20; timetable (Dec 19上午 思想政治理论/管理类综合能力)
  matches P5. 中餐申遗: Dec 1, Xiamen, 21st session, 46th project,
  82 sub-items — all match P3. Chart arithmetic: 474−343=131,
  347−343=4, 474−347=127, 4/343≈1.2%, 347−335=12 — all correct.
- **TO-FILL ×3** present in Korean, unfilled (P3 Star Awards,
  P4 PMGC/PGC, P5 post-exam reactions); Harbin opening date still
  TBC as in the core. **ABSTRACT.txt**: Korean, 1 line, no ASCII
  double quotes. PASS.

## 4. Defects (2)

### Defect 1 — Korean particle error: `词元가` → `词元이` (edition layer)

- **Location**: `content7.py:17`, P7 A2 column, rendered in the
  print PDF (SVG `p7-ciyu.svg`, line y=402.2:
  `… 12월 1일에 열 개의 유행어가 나왔고, 词元가 정상을 차지했다 —
  Token이 1위다.`).
- **Problem**: 词元 ends in 받침 ㄴ (원), so the subject particle
  must be 이, not 가. `词元가` is ungrammatical Korean. The same
  sentence correctly uses `Token이` for the identical -n ending,
  which makes the error plain. Systematic particle scan of all
  CJK-term + particle attachments in the edition found this as the
  only error (cf. correct `句를`, `座를`, `不烧心은`, `大结果는`).
- **Fix**: in `content7.py:17`, change `词元가 정상을 차지했다`
  to `词元이 정상을 차지했다`. Rebuild P7 (SVG + cards + both PDFs
  + `.text.md`) and re-gate. One-character fix, edition-layer only.

### Defect 2 — Q112 key `中式DNA觉醒` is not derivable from the issue (core-inherited)

- **Location**: `content7.py:57` (exercise
  `十大流行语的第十个是___。`, key `中式DNA觉醒`, Korean note
  `열 번째 유행어: 중국 DNA의 각성。`), printed in the P8 answer
  key as `112. 中式DNA觉醒 — 열 번째 유행어: 중국 DNA의 각성。`.
- **Problem**: the key occurs 0× in the core article prose
  (verified: 1 occurrence in `content7.py`, the exercise itself;
  key-in-article 68/69, this is the one missing). The P7 articles
  name only 9 of the 10 buzzwords; the 10th is named nowhere in the
  issue. A reader cannot solve Q112 from the printed issue — the
  answer comes only from the P8 key itself (and the Korean note
  gives the meaning, from which a learner would more likely write
  中国DNA觉醒, not the key's 中式DNA觉醒). The key itself is
  factually correct (verified against the real Dec 1, 2026
  咬文嚼字 list, where it is #10), and the Korean note faithfully
  translates the core note — the defect is exercise design, not
  translation and not fact.
- **Fix**: core-side only — add the 10th term to a P7 paragraph.
  This edition cannot fix it alone (core layer must stay
  byte-identical). **Coordinator adjudication required**, as the KIT
  §8 already flags. Listed here as a defect because the printed
  issue as-is contains an exercise whose key cannot be derived from
  the issue; the coordinator decides whether it blocks publication
  of this edition or is accepted as a core property (core round-3
  FINAL stands).

## 5. Observations (checked, NOT defects)

- P2 `편지 환영, 진짜 편지를 싣는다` — terse but grammatical and
  idiomatic (`독자 편지 환영` is in use). Accepted as-is.
- P1 gloss `贺岁档 — 설날 영화 시즌` — faithful rendering of the
  core's English gloss `the New Year film season`. Accepted as-is.
- Core P6 chart-title English gloss `(millions)` is wrong (values
  are in 万人 units; 474 = 474만) — core-side observation only;
  this edition's Korean title `(만 명)` is correct and consistent
  with the Chinese （万人）. Not an edition defect.
- TO-FILL items (§3 of KIT) and the Harbin opening date remain
  open, as in the core.

## 6. Verdict

**Verdict: NOT FINAL — 2 issues.**
