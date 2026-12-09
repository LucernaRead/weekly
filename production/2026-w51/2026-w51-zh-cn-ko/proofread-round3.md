# Independent proofread, round 3 — 2026-w51-zh-cn-ko (NOT FINAL)

Date: 2026-12-08. Reader: independent round-3 proofreader (fresh eyes,
full SOP §8 round). Build 3. This report is the independent verdict; the
builder's round-1 self-proofread (`proofread-round1-self.md`), round-2
report (`proofread-round2.md`) and the fix agent's `FIX2-LOG.md` were used
only as checklists to re-verify, not as evidence.

Edition: target zh-cn, native ko, VOL.8, 2026-12-14–2026-12-20.
Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-cn-ko/`
Core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-zh-cn/`
Scratch (logs/scripts/crops):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-cn-ko-r3-dec08/`

## 1. SHA re-verification (coordinator's build-3 values)

All four match exactly (byte counts included):

| file | bytes | sha256 | match |
|---|---|---|---|
| `2026-w51-zh-cn-ko.text.md` | 50,661 | `88686a6b6fd812828e4c40685e266289f8a29b9b1626a5faff236cd1feb4a128` | YES |
| `Lucerna-VOL8-zh-cn-ko.pdf` (print) | 26,436,519 | `7ded0df305d89c2a73f2e055a0f781bd2872374172613f11da03cf38bd42b98a` | YES |
| `Lucerna-VOL8-zh-cn-ko-web.pdf` (web) | 3,137,166 | `13ce6ac79194377d1fd771f881347be2cb8027e1ab4c21ee91d4a50ef3492cbc` | YES |
| `ABSTRACT.txt` | 328 | `ea67f0fe78c0118eb8e0c18779e6ac41aafcfde72dae3c86f98a2623c12d5460` | YES |

## 2. Round-2 fix verified in every layer (词元가 → 词元이)

- `content7.py:17` reads `… 12월 1일에 열 개의 유행어가 나왔고, 词元이 정상을 차지했다 — Token이 1위다.` ✓
- `2026-w51-zh-cn-ko.text.md`: joined (line-break-removed) text contains
  `词元이` 1×, `词元가` 0×. Raw token-per-line export splits it as
  `词 / 元이` across two lines — expected, not a defect. ✓
- `svg/p7-ciyu.svg`: tag-stripped run sequence contains `词元이` 1×,
  `词元가` 0×. ✓
- Both PDF text layers: `元이 정상을 차지했다 — Token이 1위다.` 1× each
  (`词` ends the preceding extracted line; joined it reads `词元이 …`),
  `词元가` 0× in print and web, raw and layout extraction. ✓
- Rendered P7 card inspected at full resolution (crop `p7-a2-fix-r3.png`):
  the sentence renders cleanly, no overflow or overlap. ✓
- Repo-wide scan: `词元가` occurs nowhere in sources, SVG, text.md or
  either PDF (only in `proofread-round2.md` / `FIX2-LOG.md` themselves,
  describing the old defect). ✓
- Systematic particle scan of all CJK-term + particle attachments in the
  edition: only `词元이`, `句를`, `座를`, `不烧心은`, `大结果는` — all
  correct. ✓

## 3. Gates re-run (all by this proofreader, on build 3)

- **freeze baseline** (`tools/freeze.py baseline`, build-copy run):
  **8/8 SVGs byte-identical**. P7 is the build-3 hash `907af42a…`
  (FIX2-LOG), the other seven match the KIT build-2 hashes. Shipped
  SVGs unchanged by the run. PASS.
- **freeze diff** (`tools/freeze.py diff`, no `--strict-cjk`): rc=0.
  Added CJK 3,464 chars, all Hangul (0 non-Hangul, 373 distinct).
  Added Latin strings 171 — byte-identical set to the one round 2
  inspected and cleared. Diff vs the round-2 freeze JSON is exactly
  the fix and nothing else: P7 `元가` → `元이`, counter `이` 103→104,
  `가` 46→45. PASS.
- **p8 compare**: CLEAN. Core 150 noted, edition 150 noted,
  missing=[], extra_count=0, keydiff=[]. PASS.
- **occlusion audit**: selftest OK (all 6 planted classes fired,
  clean controls silent); **0 flags**. PASS.
- **boxtitle check**: 56 titles, 876 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal. PASS.
- **spill sweep**: 36 boxes, 157 candidates, 0 SPILL, 157 OBSERVE
  (same counts as round 2; observes adjudicated non-spill). PASS.
- **Text layer**: print vs web `pdftotext -layout` byte-identical
  (84,808 B layout; 46,199 B raw). 8 pages, 1462.5×2025 pt, both
  PDFs. PASS.
- **P8 baseline** (print PDF, PyMuPDF span origins, footer excluded):
  max content baseline **1892.8 pt = 2523.7 px**, 36.3 px above the
  2560 px bottom; min font 9.975 pt (P8 and all pages), identical to
  build 2. PASS.
- **D2 junctions** (fresh independent measurement, corrected ink-to-ink
  definition, 221 junctions): gap distribution 0×1, 4×2, 5×38, 6×90,
  7×59, 8×26, 9×4, 10×1 — identical to round 2. The single 0 px
  junction is p2 y=168 `AI → 휴대폰`, visually re-verified on a fresh
  build-3 crop (`p2-168-r3.png`): a clear space is visible — the 0 px
  reading is a measurement artifact (the dark green band background,
  value ~59, reads as ink under the <180 threshold). All other gaps
  4–10 px. D2 PASS, no D2b needed.
- **Registry** (fresh `dump_reg_r3.py` run in the freeze-baseline
  build-copy only — never in the real edition dir, never in a process
  that loaded another edition's modules): TOTAL 150; by page
  10/18/18/18/18/18/12/38; levels A2 60 / B1 64 / B2 26; types
  完成句子 69 / 单选 49 / 词汇配对 20 / 完形单选 11 / 写作 1;
  MCQ keys A 23 / B 23 / C 14; model Q150 = 132 chars. All match
  FIX2-LOG / KIT. PASS.
- **Three-way key check** (fresh implementation, `three_way_r3.py`):
  (a) edition registry vs fresh core registry (dumped in a separate
  process from a core copy): **150/150** page/level/type/key match;
  notes differ on 149/150 (the 150th is the digits-only note
  `474 − 347 = 127.`, correctly unchanged). 83 digit-bearing note
  diffs, all re-verified as correct unit/format conversions
  (1.25M m² → 125만; ¥100M → 1억; ¥4.406B → 44.06억; 400,000 m³ →
  40만; 12M → 1,200만; $3M → 300만 달러; $1.5M → 150만 달러;
  3.47M → 347만; 190,500 → 19만 500명; 4.74M → 474만; 4.38M →
  438만; 3.88M → 388만; 1.31M → 131만; 3.43M → 343만;
  3.15–3.35M → 315만~335만; 120,000 → 12만; 40,000 → 4만;
  ¥300M → 3억; 21:06 → 21시 06분; Dec 16 etc.). No value changed.
  (b) printed keys in the PDF answers block: **150/150**
  (Q150 as `150. ✓`). (c) key-in-article, established plain-substring
  method: **68/69** — the single missing key is Q112 `中式DNA觉醒`
  (adjudicated non-blocking, see §5). (d) sentence-level core-identity:
  165 pure-Chinese core sentences (≥6 chars), 1 absent —
  `大结果是说把小快乐、小收获也叫“大结果”，反着说。` — explained:
  it belongs to a translated P7 mixed paragraph
  (`content7.py:43`); the Chinese terms survive inline in the Korean
  text. Same single absence round 2 found. PASS.

## 4. Full read (all 406 Korean string literals + all 150 notes)

- Read all 406 Korean string literals extracted fresh from the edition
  sources (`korean-strings-r3.txt`). Diff vs round 2's extraction is
  exactly the fix plus extraction-splitting differences (multi-line
  strings) and 3 bslib4 furniture strings R2 included; content is
  otherwise identical. Korean is clean throughout: no particle errors,
  no spelling errors, consistent imperatives (`채우라`, `고르라`,
  `맞추라`), consistent `p. N` refs and `TO-FILL:` labels.
- **Facts/dates re-checked against fresh sources** (`date -d` +
  web, 2026-12-08): Dec 16 Wed, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun,
  Dec 13 Sun, Dec 14 Mon, Dec 1 Tue, Dec 2 Wed, Dec 5 Sat, Dec 6 Sun,
  Dec 7 Mon, Dec 11 Fri, Dec 22 Tue, Jan 5 2027 Tue — all correct.
  咬文嚼字 2026十大流行语 (published Dec 1, 2026, IT之家/广州日报/
  快科技): exactly the issue's 10 terms in order, five AI-related
  (词元、手搓、××友好型、新大众××、一人公司), 词元 #1,
  `中式DNA觉醒` #10 — key factually correct. 考研: 教育部 Nov 13,
  2026 — 2027报名 347万, 2026年 343万 (+4万), 2023年 474万 peak,
  2024年 438万, 2025年 388万, 三年合计减少 131万; exam Dec 19–20;
  timetable (Dec 19上午 思想政治理论/管理类综合能力) matches P5.
  中餐申遗: Dec 1, Xiamen, 21st session of the Intergovernmental
  Committee, 46th project, 82 sub-items in the dossier, 41/3/2 split
  — all match P3. Chart arithmetic: 474−343=131, 347−343=4,
  474−347=127, 4/343≈1.2%, 347−335=12 — all correct. 复联5:
  Dec 16 mainland premiere, 2 days before North America (Dec 18);
  presales passed ¥100M by Dec 5, 21:06; presales opened Dec 4
  (12 days early); 《复联4》 44.06亿; 《沙丘3》 Dec 31 — all match P1.
- **P7 本周金句**: all 8 quotes verified verbatim in their cited
  pages (p. 1/2/3/4/5/6/6/7), all from this issue's own articles.
- **P7 attribution lines** in-column, tight to their quotes
  (error clinic, sentence frame, readers' garden + editor's example
  letter with disclosure; no real letter arrived, promise carried to
  VOL.9 — matches KIT §3).
- **TO-FILL ×3** present in Korean, unfilled (P3 Star Awards,
  P4 PMGC/PGC, P5 post-exam reactions); Harbin opening date still
  TBC as in the core. **ABSTRACT.txt**: Korean, 1 line, 328 B, no
  ASCII double quotes, contains 刊名/VOL.8/日期/150题/A2~B2 — format
  PASS, wording issue in §6.
- **8 cards viewed** (p1–p8, downscaled + full-res crops where
  needed): no overflow, overlap, truncation, orphan, wrong image,
  or footer intrusion. P4 luge photo re-verified against the source
  asset (`assets/luge.jpg`): genuine Vancouver 2010 luge photo
  (Olympic rings, luger, "van…" track-wall lettering is part of the
  source photo, not a layout defect); caption
  `2010年温哥华冬奥会` as claimed. P6 chart title
  `(만 명)` renders correctly; bars 474/438/388/343/347 correctly
  labelled with the 教育部 Nov 13 source line. P8 answers block
  ends 36.3 px above the footer.

## 5. Observations (checked, NOT defects)

- **Q39 / Q111 / Q112 — adjudicated non-blocking** (coordinator
  adjudication, per task brief): key not in the article prose, but
  present in the P8 answer notes. Not re-litigated. Key-in-article
  (established method) single missing key remains Q112 only.
  Note for the record: a stricter token-aware re-measurement of
  key-in-article additionally shows Q39's key `21` has no genuine
  standalone occurrence in the prose — its plain-substring hits are
  only `21:06` times and question numbers (A21, A210…); the P3
  article never states the session number (no 委员会/政府间/
  第二十一/第21届 anywhere in the prose), although the fact itself
  is real (21st session, verified above). This is the same
  adjudicated Q39 observation, measured more strictly — it does not
  change the adjudication and is not a new defect.
- P2 `편지 환영, 진짜 편지를 싣는다` — terse but grammatical and
  idiomatic. Accepted as-is (as in round 2).
- P1 gloss `贺岁档 — 설날 영화 시즌` — faithful rendering of the
  core's English gloss `the New Year film season`. Accepted as-is.
- Core P6 chart-title English gloss `(millions)` is wrong (values
  are in 万人 units; 474 = 474만) — core-side observation only;
  this edition's Korean title `(만 명)` is correct and consistent
  with the Chinese （万人）. Not an edition defect.
- TO-FILL items (§3 of KIT) and the Harbin opening date remain
  open, as in the core.

## 6. Defect (1)

### Defect 1 — ABSTRACT.txt uses the non-standard word `중찬` for 中餐

- **Location**: `ABSTRACT.txt:1` (only occurrence in the edition;
  `중찬` appears 1× in `ABSTRACT.txt` and nowhere else in sources,
  SVG, text.md or PDFs; it appears in no other W51 edition's
  ABSTRACT.txt).
- **Text**: `… 빙설대세계 개장 임박, 중찬의 유네스코 등재, 설상 월드컵과 CBA, …`
- **Problem**: `중찬` is not the standard Korean word for Chinese
  food. It has no entry in the 국립국어원 표준국어대사전 or
  한국어기초사전 (a search for `중찬 뜻 국어사전` returns only
  neighbouring entries — 찬, 공찬, 제찬, 진찬, 중식점 — and no
  `중찬` entry). The standard Korean word is **중식** (中食;
  dictionary-attested: 중식점 = 중국요리를 파는 식당) or the plain
  **중국 음식** — which is exactly how this very issue glosses 中餐
  elsewhere (`content34.py:22` and the P3 article use 중국 음식).
  The only attestation of `중찬` found is as a phonetic rendering of
  the Chinese pinyin zhōngcān on the Korean Wikipedia 중국 요리
  article (`중식(中食, 중국어: 中餐, 병음: zhōngcān 중찬)`), i.e. how
  the Chinese word sounds — not a Korean lexical item in use. A
  Korean reader will most naturally read it as a typo for 중식.
  The abstract is reader-facing (it becomes the md frontmatter
  `abstract` and the site/SEO description at insert time), so a
  non-standard word there is a real edition-layer language error,
  not a formatting quibble. Rounds 1–2 and the fix agent checked
  only the abstract's format (1 line, no ASCII quotes) and missed
  the wording.
- **Fix**: in `ABSTRACT.txt`, change `중찬의 유네스코 등재` to
  `중식의 유네스코 등재` (or `중국 음식의 유네스코 등재`). One word,
  ABSTRACT.txt only — no rebuild of SVGs/PDFs/text.md is needed,
  but the ABSTRACT.txt SHA will change and must be re-pinned at
  insert time. After the fix, this edition needs one more full
  proofread round per SOP §8 rule 4 (the fix is outside the built
  artifacts, but the loop rule is the loop rule).

## 7. Verdict

**Verdict: NOT FINAL — 1 issue.**
