# Independent proofread — round 5 (fresh, from scratch) — 2026-w51-zh-tw-fr, build 8

Proofreader: independent (did not build this edition). Round per SOP §8 rule 4.
Scratch: `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-fr-b8-r5-dec08/`
(all gate logs, hashes, scans and measurements there; file names suffixed `5`).

## 1. SHA verification (all verified with `sha256sum`, not copied)

| File | Bytes | SHA-256 | Claimed | Result |
|---|---|---|---|---|
| `Lucerna-VOL8-zh-tw-fr.pdf` | 12,060,436 | `9ccc6662f7b4e76b26c19dcac38769f5f76270646af2198886809a4bbb1ea691` | same | MATCH |
| `Lucerna-VOL8-zh-tw-fr-web.pdf` | 2,174,261 | `b8641c6e50a0fb866691cdd3d17b1b3c478898552458bedcd6d8e13e67711151` | same | MATCH |
| `2026-w51-zh-tw-fr.text.md` | 55,995 | `6430f79c0de0ca1ad9143ab97c1f3193addc28084a2e6e7f519c1f2462aeef4f` | same | MATCH |
| `ABSTRACT.txt` | 307 | `ddb30e443f369881ebd92092cdf7c26803c3a6de1e59b9edc2e15fd595529048` | same | MATCH |
| `svg/p5-youth.svg` | — | `a2c8bb0569b5225eb4090726989ed74c7a1a50f77125e4cbfa49db78b761b45e` | KIT | MATCH |

## 2. Gates (all re-run by me, `tools/venv/bin/python`)

- **`run.py`** (scratch copy, OUT repointed to the scratch `svg/` dir — the
  edition SVGs were never written through): RC=0, zero warnings, no
  `FLOW OVERFLOW` / `HEAD TOO WIDE`. TOTAL 150; by level A2 44 / B1 74 /
  B2 32; by page P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38;
  by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1.
  P5-main ends col 2/2 y=2507 (bottom 2560); all other flows at build-7
  values (P3-main 2357, P4-main 826, P7-b1 1383, P8-keys 2272).
  **Freeze vs build 7:** the re-run reproduces all 8 shipped SVGs
  byte-identically (hashes match the shipped files exactly); vs the
  build-7 hashes only `p5-youth.svg` changed
  (`244090e8…` → `a2c8bb05…`). Log: `run5.log`.
- **`checks.py`**: I ran a copy repointed at the re-run SVGs (byte-identical
  to shipped, so the same result): **CHECKS PASS** — 8 quotes exactly 2×,
  `SIMP_ONLY_HITS []`, P4 dots `[188.0, 483.88, 1075.62, 1371.5]`,
  P6 dots `[188.0, 385.25, 582.5, 977.0, 1371.5]`, both exact.
  Log: `checks5.log`.
- **`freeze.py baseline`** vs core-zh-tw: **8/8 SVGs byte-identical**;
  core p5 `db78c2ecc31f9375` reproduced; core SVGs re-hashed unchanged.
  Log: `freeze-baseline5.log`.
- **`freeze.py diff --strict-cjk`** vs core build 10: RC=1,
  **adjudicated PASS** — added CJK = 16, all 法/語 (per page: P1 法1語2,
  P2–P7 法1語1 each, P8 語1 — the `法語講解` badge + footer, same as
  builds 4–7); added Latin 495 (+1 vs build 7, the gloss rewrap). No
  Chinese target text changed beyond the intended split: para `:32` and
  fiche lines `:123–128` are byte-identical to core build 10 (checked
  line by line, see §4). Log: `freeze-diff5.log` / `freeze-diff5.json`.
- **`p8.py extract --total 150`**: 150/150 noted. **`p8.py compare`**
  vs core build 10: **CLEAN, missing=[] extra_count=0 uncertain=[]
  keydiff=[]** — all 150 printed keys identical to the core.
  Logs: `p8-extract5.log`, `p8-compare5.log`.
- **`occlusion_audit.py`**: selftest OK, **0 flags**.
  Log: `occlusion5.log` / `occlusion5.json`.
- **`boxtitle_check.py`**: 49 titles, 755 body lines, **0 DEFECT,
  0 OBSERVE**, 0 marginal. Log: `boxtitle5.log`.
- **`spill_sweep.py`**: 42 boxes, 161 candidates, **0 SPILL, 161 OBSERVE**.
  Diff vs the build-7 spill log shows only P5 reflow y-shifts of the same
  SIDE/ABOVE candidates on the same boxes (the longer para/gloss) — the
  same adjudicated non-spill class (next-section headers, side neighbours,
  photo credits); no new class, no SPILL. My spill log is identical to
  the builder's build-8 log except for the path prefix. Log: `spill5.log`.
- **D2 eaten-space scan v2** (re-run from the build-8 script, repointed to
  my scratch): print/web **1362 small-gap adjacencies each, identical
  sets**; verdicts NOSPACE 788 / UNMATCHED 574 / **SPACE 0** — no
  space-intended junction eaten. Same verdict profile as the core
  (0 SPACE). Log: `d2-scan5.log`.
- **Print-vs-web `pdftotext`**: raw sorted-multiset diff is exactly
  **1 extra blank line in the web text** (1203 vs 1202 blank lines —
  masthead reading-order artifact, same as builds 4–7); `-layout`
  sorted multisets **byte-identical**. Logs: `print8.txt`, `web8.txt`.

## 3. P8 last baseline — measured, not flow cursor

From the print-PDF span origins (`fitz`, page 8) and the SVG text y:
last content span origin **1906.62 pt** (SVG 2542.16 px — three spans:
`39. 17 — …`, `79. a — …`, `118. B — …`); footer spans at
**1968.00 pt** (SVG 2624.0 px); **gap 61.38 pt**. No footer intrusion.
Identical to builds 5–7. Log: `p8-baseline5.log`, script `p8_baseline5.py`.

## 4. Build-8 change verification (source → SVG → both PDF layers)

- `content56.py:32` para and fiche lines `:123–128` are **byte-identical
  to core build 10** (compared line by line in Python).
- French gloss `:34`: 「Numéro enregistré : 1 action TSMC (2 gagnants)
  et 10 000 NT$ en espèces (20 gagnants), tirage le 19 fév. 2027 ;
  à l'ouverture, 10 actions TSMC (300 gagnants), tirage immédiat.」
  — the split is stated, the Feb 19 date attaches only to the registration
  draw, the card-opening draw is "tirage immédiat". Fiche French note:
  「Tirage d'enregistrement le 19 fév. 2027.」 Fiche box rect
  y=1841.6 h=570 (bottom 2411.6, footer line 2596) — enlarged as claimed.
- Old strings **0×** in source, all 8 SVGs, print and web text layers:
  `及10股（300名）。`, `12月9日開賣`, `冬至12月21日`, `Un tiers`,
  `un tiers`, `en vente depuis le 9 déc.`, capital-`Tirage le 19 fév.`
  (the lowercase `tirage le 19 fév. 2027` in the new gloss is the correct
  registration-draw date, not the old wording).
- New strings present in both PDF layers (SVG joined-text counts where
  `pdftotext` line-wraps split them): 現金獎 ×1, 登錄抽開獎 ×1,
  開卡立即抽 ×2, `Numéro enregistré` ×1, `tirage immédiat` ×1,
  `Tirage d'enregistrement` ×1, `10 000 NT$` ×1.
- **Unchanged items verified:** para `:33` registration window
  `12月9日到2027年2月17日` intact; ex. 70 key **C** (stem
  「福袋頭獎是什麼？」opts A. 10股台積電 / B. 10萬元 / C. 台積電股票1張
  — correctly distinguishes the 1張 registration prize from the 10股
  card-opening prize); ex. 76 key **2月19日** (stem 「福袋2027年___開獎。」
  — the registration draw; its French note names the registration draw,
  which IS Feb 19); remaining `12月9日` ×2 are the WTT finals Dec 9–13
  and the registration start (both correct); `三分之一` ×2 are the two
  MCQ distractors (ex. 90 / 128, key C each); Bocchi `11月13日` ×2,
  Leslie `2027年1月4日` ×3, DoReMi `12月4日起` intact.
- **French notes elsewhere checked for the same facts** (grep over all
  `content*.py` for TSMC / lucky bag / tirage / gros lot): ex. 106 note
  (price only, 249 NT$), P7 quote gloss 「Le gros lot du lucky bag,
  c'est une action.」 (1張 = une action, correct), ex. 114/123/137 notes
  (price/count only) — none stale, none changed. Correct.

## 5. Full text read (print text layer, all 8 pages, 2,836 lines)

Read end-to-end. Spot-verified every key against its stem/article in the
P8 keys list (1–150): arithmetic 32−17=15, 40+5=45, 500−400=100,
249+249=498, 10×5=50, 9,000+19,000≈28,000; day counts 15→16 = 1,
14→15 = 1, 14→20 = 6, 16→20 = 4; timeline counts (Dec 19 = 3 events:
2 matches + breakfast run, key 59 C; latest = marathon Dec 20, key 85 C;
earliest = meteor maximum Dec 14, key 83 A); true/false 113–118 all
consistent with the articles; model text counted **140 characters
exactly** (matches 「共140字」 and key 150 note). Weekdays re-checked
with `date` (Asia/Taipei): 12/12 Sat, 12/14 Mon, 12/15 Tue, 12/16 Wed,
12/17 Thu, 12/18 Fri, 12/19 Sat, 12/20 Sun, 12/30 Wed, 12/31 Thu —
all as printed. No spelling, accent, gender/number, punctuation,
truncation, or cross-reference defect found. The P2 weather box is still
TO-FILL — the known core open item, unchanged (not a defect of this
edition). The 8 P7 quotes are verbatim from this issue's articles
(checks.py phrase gate confirms each 2×).

## 6. Fresh fact checks (re-verified against sources, not the builder)

- **(a) 10-share split:** applealmond.com/posts/334947 (2026-12-08):
  「抽獎分為『序號登錄抽大獎』及『開卡立即抽』兩種方式」;
  第一重 頭獎 台積電股票1張 2名 + 神秘大獎 現金10,000元 20名,
  「這兩項大獎都必須在指定期限內完成抽獎序號登錄，並等到2027年2月
  19日統一抽出」; 第二重 台積電股票10股 300名, 「不必等到明年2月」,
  「與登錄序號抽出的整張台積電股票是不同獎項」. 登錄
  2026/12/9–2027/2/17, 大獎開獎 2027/2/19 下午3點. WalkerLand
  corroborates (第一重 1張×2名 + 現金10,000元×20名; 第二重
  10股×300名, 開卡立即揭曉). **Edition matches exactly.**
- **(b) 冬至:** 2026年冬至 is Dec 22, 2026 (Tuesday),交節 04:50 Taiwan
  time per CWA calendar data — **edition's 冬至12月22日 correct**
  (the UTC date Dec 21 is wrong for Taiwan).
- **(c) Hi-Life 249元福袋:** applealmond price table — 羊年福袋 249元,
  **12/1 開賣**, 10萬袋. **Edition's 12月1日開賣 correct**
  (12/9 is the 發財卡 / registration start, not the 福袋 on-sale).
- **(d) Spoonbill:** HKBWS 2026 International Black-faced Spoonbill
  Census (released Mar 20, 2026): global **7,746**, Taiwan **4,719**,
  Tainan **2,034**; 2,034 ÷ 7,746 = 26.3% ≈ **四分之一 correct**
  (the 1/3 figure is the superseded 2025 census).
- **(e) 平安夜滿月:** Taipei Astronomical Museum via travel.taipei —
  12月24日平安夜 「自2018年以來的最大滿月」, 月球9時28分達「望」;
  Star Walk: full moon Dec 24, 2026, the year's largest supermoon.
  **Edition's 「平安夜8年最大滿月12月24日」 correct.**
- Also corroborated in the same sources: Geminids maximum Dec 14 evening
  (Taipei Astronomical Museum) and the 249福袋 10萬袋 limit.

## 7. MCQ key balance — recounted from the live registry

Ran the content modules in order and counted `bslib4.REG`
(`count5.py`, log `count5.log`):

- **單選 only (n=67): A 21 / B 19 / C 27** — matches this edition's KIT
  Build section line ("MCQ key balance A 21 / B 19 / C 27 (單選 ex()
  calls…)").
- **單選 + 完形單選 (n=79): A 27 / B 25 / C 27** — matches the core
  KIT line 84 ("MCQ key balance (registry, 79 MCQs: 單選 67 + 完形單選
  12): A 27 / B 25 / C 27"). The brief's "A 27 / B 25 / C 27" is indeed
  the combined count, and this edition matches it too. No key moved in
  build 8. Keys spot-checked: 70 C, 76 2月19日, 90 C, 97 四分之一,
  128 C — all as claimed.

## 8. Cards viewed (all 8)

P1–P8 viewed: no overflow, overlap, or footer intrusion. P5: split para
renders correctly (two mechanisms, cash line present), French gloss
6 lines inside the Notes box, fiche box with 現金獎 / 二獎開卡立即抽 /
登錄抽開獎 lines + French `Tirage d'enregistrement` note, clean bottom
padding; ex. 70 stem + options and ex. 76 fill stem intact. P6: para /
gloss / fiche `四分之一` / `un quart`, ex. 90 keeps B `三分之一` as
distractor. P7: teaser `冬至12月22日、平安夜8年最大滿月12月24日`.
P8: keys list `70. C`, `76. 2月19日`, `90. C`, `97. 四分之一`,
`128. C`; keys end well above the footer (measured §3).

## 9. Adjudicated observation (NOT a defect)

The `.text.md` export header (`# VOL.8 · Traditional Chinese text ·
French explanations`, `## Page P1` headings, build source file names)
is the shared `export_text.py` template: I confirmed the identical
header shape in siblings zh-tw-de / zh-tw-es / zh-tw-it (only the
reader-language word differs). Per the settled adjudication it is a
systemic template observation, NOT a defect for this edition. Left as-is;
it does not block this verdict. The export does carry the split wording
(登錄序號抽 / 現金獎 / 開卡立即抽) and the corrected facts.

## Issues

None.

**Verdict: FINAL — 0 issues.**
