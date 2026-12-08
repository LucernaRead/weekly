# Independent Proofread — Round 3 — W51 2026-w51-zh-tw-fr (build 7)

- **Edition:** 2026-w51-zh-tw-fr — Traditional Chinese target × French reader-native
- **Build:** 7
- **Proofreader:** independent, round 3 (did not build or fix this edition)
- **Date:** Tue 2026-12-08 (America/Toronto)
- **Scope:** full SOP §8 independent proofread from scratch. Work done only in
  `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-tw-fr`
  (read-only) plus my own scratch dir
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-fr-r3-dec08/`.
  No git commands run, no edition sources/PDFs/SVGs/WEEKLY-KIT.md modified,
  nothing published. All gates re-run by me in a scratch copy, never in the
  edition directory. SHAs re-checked after all gates: unchanged.

## 1. SHA verification — all match the task spec and WEEKLY-KIT.md §5/§6

Verified with `sha256sum` at start and again after every gate run:

| File | Size | sha256 |
|---|---|---|
| `Lucerna-VOL8-zh-tw-fr.pdf` (print) | 12,058,774 B | `5d840d6a7ce766438a79f9ab5d231a6f9c6490ac3f387cb0634591bd4335b07f` |
| `Lucerna-VOL8-zh-tw-fr-web.pdf` (web) | 2,170,860 B | `c71e7a5d3004837e66057d665286b83243babf1272a4ccc82fc0b145348fec91` |
| `2026-w51-zh-tw-fr.text.md` | 55,742 B, 7,395 lines | `5f4087cde190378c55f6c7b5da95ecdce3b0c8f1dddb7f75a1b49e14af847643` |
| `ABSTRACT.txt` | 307 B | `ddb30e443f369881ebd92092cdf7c26803c3a6de1e59b9edc2e15fd595529048` (unchanged) |

SVG hashes (final, after all gates — byte-identical to the before-gates
snapshot `sha-svg-before.txt` in scratch; **nothing moved**):

| SVG | sha256 |
|---|---|
| p1-front.svg | `f59c3d7dc61f795ce8e55ca9f1ad2dfa155b60b2d656c43f45fb1b5881fe06f5` |
| p2-life.svg | `9dfc701181a17254894367f008cd3427a5c689026c6032d732db4e222b7d3722` |
| p3-culture.svg | `ebd5a7b49aa03891917045033514b04ef57a1b47585f69cbc8639cbc851b3be7` |
| p4-sport.svg | `7ad3d1f1a8d186ae6253a5244a59dc1e1ff7dbea4e8092130353dc84a100b615` |
| p5-youth.svg | `244090e8e238fec7de043ebe4dad3773c73909fe0fa34a36a4a7f0478870bcd2` |
| p6-deep.svg | `ddec7c9cd68d6e50c707446414bbde28123c6506bed0d61642f59d9e5fb898c5` |
| p7-lang.svg | `5ca08cfb4cdb5491133e6f1bc645be3e75b88c71f5de671c0dfdb13abaee32d8` |
| p8-test.svg | `fccc53358ef147027b799675e4a767d42477d7a8f783299081a70d45b34de077` |

p5/p6/p8 match the KIT build-7 values exactly; p1–p4 and p7 are byte-identical
to build 6 (p7 `5ca08cfb…` unchanged — 冬至 already 12月22日). Only p5/p6/p8
changed vs build 6, as claimed.

## 2. The two build-7 fixes — verified in source + text.md + SVG + BOTH PDF layers

All CJK date greps in `.text.md` and PDF text use `tr -d '\n'` (dates wrap
across lines); every grep re-run by me (the overlay flickers — counts below
are from my own runs, not the builder's). PDF text is authoritative and
agrees everywhere.

### Fix 1 — Hi-Life on-sale date 12月9日 → 12月1日 — PASS

| Check | Source (`content*.py`) | `.text.md` (flat) | print PDF (flat) | web PDF (flat) |
|---|---|---|---|---|
| `12月1日開賣` | ×1 (`content56.py:32`) | ×1 | ×1 | ×1 |
| `12月9日開賣` | ×0 | ×0 | ×0 | ×0 |
| `開賣：12月1日` | ×1 (`content56.py:123`) | ×1 | ×1 | ×1 |
| `開賣：12月9日` | ×0 | ×0 | ×0 | ×0 |
| `en vente depuis le 1er déc.` | ×1 (`content56.py:34`) | ×1 | ×1 | ×1 |
| `en vente depuis le 9 déc.` | ×0 | ×0 | ×0 | ×0 |

- Remaining `12月9日` ×2, both correct and located: WTT finals
  `content34.py:160` (`WTT香港總決賽12月9日到13日`) and registration
  `content56.py:33` (`序號登錄12月9日到2027年2月17日`). Registration and
  the `2027年2月19日開獎` draw are untouched (each ×1 in source, text.md
  and both PDF layers).
- The two remaining `1er déc.` hits are the P2/P8 Health Coins lines
  (`depuis le 1er déc. : à partir de 1 000 pièces`) — unrelated, correct.
- Fresh fact-check (2026-12-08, my own search): applealmond.com table —
  羊年福袋 249元 開賣日期 12/1, 限量 10萬袋; 羊年發財卡 100元 12/9;
  text `249 元羊年福袋已於 12 月 1 日率先開賣`; CTEE 2026-12-03
  `萊爾富2027羊年福袋即開賣，售價249元` (already on sale by 3 Dec);
  vocus unboxing 2026-12-03 (author already bought one); Dcard
  `買到記得 12/9 起要上網登錄序號` (9 Dec = registration start);
  draw 2027-02-19 confirmed. The round-2 blocking issue is fixed at all
  three locations, and the underlying date is now right.

### Fix 2 — Spoonbill fraction 三分之一 → 四分之一 — PASS

All six locations verified in source, `.text.md`, SVG text and both PDF
layers:

| # | Location | Source | Rendered |
|---|---|---|---|
| 1 | P6 article para `content56.py:147` | `全球約四分之一的黑面琵鷺選擇在台南過冬。` | p6 card + both PDFs ✓ |
| 2 | P6 French gloss `content56.py:149` | `Environ un quart des spatules à face noire du monde passent l'hiver à Tainan` | p6 card + both PDFs ✓ |
| 3 | P6 B2 單選 ex. 90 `content56.py:190` | key B→**C**, note `Un quart des spatules du monde hivernent à Tainan.`; options unchanged (A. 二分之一, B. 三分之一 distractor, C. 四分之一) | p6 card: options A/B/C as stated ✓ |
| 4 | P6 B2 完成句子 ex. 97 `content56.py:210` | key `四分之一`, note `Un quart…`; stem `全球約___的黑面琵鷺在台南過冬。` unchanged | p6 card ✓ |
| 5 | 數字一覽 Fiche `content56.py:231` | `黑琵：全球約四分之一在台南過冬` | p6 card + both PDFs ✓ |
| 6 | P8 B2 單選 ex. 128 `content8.py:49` | key B→**C**, note `Un quart…`; stem/options unchanged (B. 三分之一 distractor) | p8 card: `128. 全球約幾分之一… A. 二分之一 · B. 三分之一 · C. 四分之一` ✓ |

Counts (identical in source, `.text.md` flat, print flat, web flat):
`四分之一` ×5 / `三分之一` ×2 (exactly the two MCQ distractors, ex. 90
and ex. 128); `un quart` ×1 / `Un quart` ×3 / `un tiers` ×0 / `Un tiers` ×0.
SVG text: p6 `四分之一` ×3 (para, ex. 90 C option, ex. 97 key),
`三分之一` ×1 (distractor), `un quart` ×1; p8 `四分之一` ×2 (ex. 128 C
option, key 97), `三分之一` ×1 (distractor), `Un quart` ×3 (keys 90, 128
+ question-128 note).
- Byte-identity vs core build 9: `content56.py:32`, `:123`, `:147`, `:231`
  are byte-identical to the core files (line-by-line `sed` compare). The
  ex. 90/97/128 keys are C / 四分之一 / C in the core too; only the French
  notes differ (core note is Chinese, edition note is the French
  translation — the translation layer, as designed).
- Fresh fact-check (2026-12-08, my own search): HKBWS, 20 Mar 2026 —
  2026 International Black-faced Spoonbill Census: global 7,746, Taiwan
  4,719 (60.9%, record high), Tainan 2,034; 2,034 ÷ 7,746 ≈ 26.3% ≈
  四分之一. The 1/3 figure is the superseded 2025 census (global 7,081).
  Correct.

### No regression from build 6 (P5 cascade lesson) — PASS

- `冬至12月22日` ×1 / `冬至12月21日` ×0 in source, `.text.md`, both PDF
  layers and p7 SVG. Teaser (`content7.py:141`) reads
  `下週：冬至12月22日、平安夜8年最大滿月12月24日、HBL複賽後續…` —
  平安夜12月24日 intact (as in build 6, the literal string
  `平安夜12月24日` does not occur because `8年最大滿月` sits between
  平安夜 and 12月24日; the date itself is intact and correct).
- Bocchi `11月13日` ×2 (`content56.py:28,114`), Leslie `2027年1月4日` ×3
  (`content56.py:29,115` + 工展會 range) — intact in source, `.text.md`,
  both PDF layers and p5 SVG.
- French NOTES boxes carry the corrected dates (P5 card viewed):
  Bocchi gloss `« Bocchi the Rock ! » à partir du 13 nov. à Kai Tak`
  beside DoReMi `à partir du 4 déc.` (correct, untouched, ×1 everywhere);
  Hi-Life gloss `en vente depuis le 1er déc., 249 NT$ le sac, 100 000 sacs
  seulement`. No stale French-note date found anywhere else (P7 B1 note
  `50嵐 nord +5 NT$ le 30 déc. ; Health Coins dès 1 000 ; LINE sans
  téléphone : avant le 31 déc.` agrees with the articles).
- Note on a grep artifact, not a defect: flat-text grep for
  `à partir du 13 nov` returns 0× because pdftotext breaks the gloss
  between `à` and `partir` (`… « Bocchi the Rock ! » à` / `partir du 13
  nov. à Kai Tak.` — print.txt lines 1253–1254, web lines 1254–1255, same
  break in `.text.md` line 3743). All words are present in order; the P5
  card shows the gloss intact.

### The "100 000 sacs" reflow — PASS

The builder's one pure reflow (Hi-Life gloss re-wrapped so `100 000 sacs`
starts a line) renders cleanly on the P5 card:
`Les lucky bags 2027 de Hi-Life sont en vente depuis le 1er déc., 249 NT$
le sac, / 100 000 sacs seulement. En enregistrant le numéro, …`.
Same words, no content change. `100 000 sacs` ×3 in text/PDFs is correct:
gloss ×1, P5 Fiche note `Lucky bags : 249 NT$, 100 000 sacs.` ×1, key 123
note ×1.

## 3. Gates — all re-run myself in a scratch copy

| Gate | Command / tool | Result |
|---|---|---|
| run.py repro | scratch copy, `run.py` | **RC=0, TOTAL 150** (A2 44 / B1 74 / B2 32; by page P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1; MCQ balance A 21 / B 19 / C 27), **0 FLOW OVERFLOW / 0 HEAD TOO WIDE / 0 warnings**. Scratch SVGs byte-identical to edition SVGs. |
| checks.py | edition-local script, run in scratch | **RC=0, `CHECKS PASS`** — 8 quotes exactly 2×, SIMP_ONLY_HITS [], P4 dots `[188.0, 483.88, 1075.62, 1371.5]`, P6 dots `[188.0, 385.25, 582.5, 977.0, 1371.5]`, both exact. |
| freeze baseline | `freeze.py baseline` vs `production/2026-w51/core-zh-tw/` | **RC=0, 8/8 byte-identical** (core hashes match the core build-9 KIT: p1 `eb64e7db…`, p2 `3d878fe2…`, p3 `d637c9ed…`, p4 `d42eceb2…`, p5 `a9b24b1e…`, p6 `25ece5f9…`, p7 `901d7fbd…`, p8 `f13e40b4…`). Core SVGs re-hashed unchanged afterwards. |
| freeze diff | `freeze.py diff --strict-cjk` vs core build 9 | **RC=1 as expected; adjudicated PASS** — added CJK 16 total, all 法/語 (badge + footer); added Latin 494. Diff log **byte-identical** to the build-7 builder log (`freeze-diff7.log`); JSON equal ignoring path strings. No Chinese target text changed beyond the two intended fixes (both sides moved together: core build 9 made the same Hi-Life/spoonbill changes). |
| p8 extract | `p8.py extract --total 150` | **150/150 noted, RC=0** |
| p8 compare | `p8.py compare` vs core | **CLEAN, missing=[] extra_count=0 uncertain=[] keydiff=[], RC=0** — all 150 printed keys identical to core build 9 (ex. 90/97/128 now agree: B→C, 三分之一→四分之一, B→C). |
| occlusion | `occlusion_audit.py` | Selftest OK (all planted classes fired), **0 flags** on edition |
| spill | `spill_sweep.py` | 42 boxes, 159 candidates, **0 SPILL**, 159 OBSERVE (same adjudicated class as builds 5–6: next-section headers, side neighbours, photo credits) |
| boxtitle | `boxtitle_check.py` | 49 titles, 748 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal, RC=0** |
| print vs web | `pdftotext` on both PDFs | Sorted multiset differs by exactly **1 extra blank line** in web (1193 vs 1192 — known masthead reading-order artifact, same as builds 4–6); with `-layout`: identical, 0 diff lines. |
| D2 scan | `d2_scan3.py` (builder's v2 script, re-run) | print/web **1,353 small-gap (<2 pt) Latin–CJK adjacencies each, identical sets**; 787 NOSPACE (source intends no space), 566 UNMATCHED, **0 SPACE** — no space-intended junction eaten. Same verdict profile as the core (0 SPACE). Clean. |
| P8 baseline | `p8_baseline3.py` (PDF span origins) | Last content span origin **1906.62 pt** (2542.2 px, ` 童話奇想曲`); footer spans at **1968.00 pt**; **gap 61.38 pt**. Matches the builder claim exactly. No footer intrusion. |

## 4. All 150 keys vs registry — 0 mismatches

- Registry dumped by running the five content files in one process
  (`dump_reg.py`, same order as `run.py`): TOTAL 150, levels/pages/types
  as in §3.
- Printed keys taken from `p8.py extract` (`p8-extract3.json`, `keys`
  dict) and compared 1-by-1 against the registry: **0 mismatches**.
  Ex. 90 = C, ex. 97 = 四分之一, ex. 128 = C. Ex. 150 prints `✓` against
  registry key `(開放題，範文如下)` — the standard writing-key rendering,
  same as the core (p8 compare keydiff=[] confirms).
- Methodology note: my first naive SVG-text parser reported 55 apparent
  mismatches because P8 key lines are split across multiple `<text>`
  elements (number, key and note are separate spans). Those were parser
  artifacts, not edition defects — the `p8.py` extract comparison above
  (which parses lines the way the tool does) gives 0 mismatches, and the
  keys list read end-to-end in `.text.md` (§5) agrees with the registry
  for all 150.

## 5. Full end-to-end read — .text.md read in full (all 7,395 lines)

All 150 keys re-verified against their stems and article text (keys 1–150
read in the keys list, stems read on their pages). No mismatches. Spot
detail:

- Ex. 59 key C (3場） stands: timeline strip shows 2 matches on 12/19,
  key note reads `deux matches + la course du matin` (breakfast run = 3rd
  event); the 本週賽程 box lists the breakfast run. Same adjudication as
  rounds 1–2.
- Ex. 71 key stays 周杰倫 (core round-3 ruling; MrBeast ambiguity NOT a
  defect).
- Ex. 113–118 mixed A/B option orders verified correct against keys
  (113.A=錯, 114.A=錯, 115.B=錯, 116.A=對, 117.A=錯, 118.B=對).
- Model essay for ex. 150 is exactly **140 chars** — verified in the
  source string, in the SVG text and against the `(140 car.)` claim;
  within the 120–180字 requirement.
- All 8 P7 quotes verbatim from articles with correct (p. N) refs
  (checks.py: 8 quotes exactly 2×).
- Arithmetic re-checked: 32−17=15, 40+5=45, 249+249=498, 10×5=50,
  500−400=100, 9,000+19,000≈28,000, Andy Lau 4+4+4+4+4=20, day gaps
  12/15→12/16 = 1, 12/16→12/20 = 4, 12/14→12/20 = 6, 12/14→12/15 = 1.
  All correct.
- Weekdays verified with `date -d` in Asia/Taipei: 12/12 Sat, 12/14 Mon,
  12/15 Tue, 12/16 Wed, 12/17 Thu, 12/18 Fri, 12/19 Sat, 12/20 Sun,
  12/22 Tue, 12/24 Thu, 12/30 Wed, 12/31 Thu, 2027-01-03 Sun,
  2027-01-04 Mon, 2027-02-17 Wed, 2027-02-19 Fri, 2027-04-13 Tue.
  Every stated weekday in the edition matches.
- TO-FILL ×1 in `.text.md` (French weather-box line
  `Températures quotidiennes du 14 au 20 déc.: TO-FILL…`); Chinese
  weather box says `待中央氣象署一週預報公布後補上`. Known core open
  item, not a defect of this fix.
- No internal labels (SOP/proofread/lint/TODO/W51/zh-tw/core markers —
  grep clean); `法語講解` ×9 (badge + 8 footers); `Page N sur 8` ×8;
  checks.py SIMP_ONLY_HITS [] (the crude sweep's `化` hits are 文化/變化,
  identical in both scripts — not simplified-only).
- ABSTRACT matches the edition (VOL.8, 14–20 Dec 2026, 150 exercices
  A2–B2, topics Géminides/Dune vs Avengers/marathon/hiver doux/LINE).

## 6. Fresh fact-checks against 2026-12-08 sources

Re-checked fresh by me today (not carried from memory):

- **Hi-Life:** §2 Fix 1 — 12月1日 confirmed (applealmond, CTEE 3 Dec,
  vocus, Dcard).
- **Spoonbill:** §2 Fix 2 — 四分之一 confirmed (HKBWS 20 Mar 2026 census).
- **Geminids:** Taipei Astronomical Museum — peak Mon 14 Dec ~22:00, ZHR
  ~150, moonset ~21:33 Taipei, radiant culmination ~02:00 15 Dec, parent
  3200 Phaethon, medium speed, fireballs, naked-eye. All match.
- **24 Dec full moon "8年最大":** biggest since 2018 (CNA, 3 Dec 2026).
  ✓
- **Winter solstice:** Tue 22 Dec 2026, 04:50 Taiwan time (CWA calendar
  tables; 20:50 UTC 21 Dec). ✓
- **Taipei Marathon:** Sun 20 Dec 2026, 06:30, 9,000 full / 19,000 half,
  Gold Label, start City Hall Plaza, full finish Taipei Stadium, expo
  Dec 17–19 Flower Expo. ✓
- All other facts are byte-identical to build 6 (p1–p4, p7 SVGs unchanged
  since build 6) and were fresh-checked by the round-2 independent
  proofread on the same day (2026-12-08): Dune 15 Dec / Avengers 16 Dec
  Taiwan vs 18 Dec US, IMAX Dune / INFINITY VISION Avengers, Monet
  Fubon 12 Dec–13 Apr 2027 (57 works, 53 artists, presale 400 / full 500,
  AIC 1906 Water Lilies), Andy Lau 20 shows 18 Dec–10 Jan, MIRROR 14
  shows 11–26 Dec, Eason Chan 26 shows from 12 Dec, Jason Zhang 20 Dec
  Kai Tak, Frieren 24 Nov–3 Jan 2027 / DoReMi 4 Dec–3 Jan 2027 /
  Bocchi 13 Nov–13 Dec 2026 Kai Tak, 工展會 12 Dec–4 Jan 2027 (900+
  stalls, HK$10), Leslie extended to 4 Jan 2027, LINE deadline 31 Dec
  2026 23:59 Taiwan time, Health Coins 1 Dec launch / 1,000-coin
  threshold / 15,000+ locations, 50嵐 north 30 Dec +5, Wrapped 2–3 Dec,
  blueberry post >60,000 likes / ETtoday #1 / 7 alternatives, WTT Finals
  Hong Kong 9–13 Dec Kai Tak, HBL boys 14–20 Dec / girls 19–27 Dec
  Hsinchu. No signal of error in any of them; nothing re-checked
  contradicts the edition.

## 7. All 8 cards viewed in full

`cards/*.png` read in full: p1-front, p2-life, p3-culture, p4-sport,
p5-youth, p6-deep, p7-lang, p8-test — **no overflow, overlap, footer
intrusion, or truncated text**.

- P5: Hi-Life para `12月1日開賣`, gloss `depuis le 1er déc.` with the
  `100 000 sacs` reflow rendering cleanly, Fiche `開賣：12月1日`,
  registration `12月9日到2027年2月17日` intact, Bocchi `11月13日起`,
  Leslie `2027年1月4日`; no overflow.
- P6: para/gloss/Fiche `四分之一`/`un quart`, ex. 90 options keep B
  `三分之一` as distractor, ex. 97 fill stem intact; timeline strip
  renders with dots at 12/14–12/20; no overflow.
- P7: teaser `冬至12月22日、平安夜8年最大滿月12月24日`; no overflow.
- P8: question 128 keeps B `三分之一` as distractor; keys list `90. C`,
  `97. 四分之一`, `128. C`, all `Un quart` notes; keys end well above
  the footer.
- Cosmetic flow artifacts noted (NOT defects, same class as rounds 1–2):
  P2 `得正9…` split across columns; P3 lone `週。` at top of middle
  column (tail of `年底最密集的一週`); P4 `到27日也在新竹。` column
  continuation; P6 `冷，氣溫可能突然下降。看數字，不看感覺。` column
  continuation.

## 8. Systemic observation (NOT a defect)

The `.text.md` export header (week slug, "production source manuscript"
style H1 `# VOL.8 · Traditional Chinese text · French explanations`,
`## Page P1` headings) is the SHARED export template: the sibling
zh-tw-de `.text.md` has the byte-identical shape with its own language
name. It does not block the verdict.

## 9. Notes and scope

- The P2 weather-box TO-FILL remains a known core open item, not a defect
  of this fix.
- Round 2's single blocking issue (Hi-Life on-sale date) is fixed at all
  three locations and the underlying date is now verified correct against
  fresh sources. The spoonbill fraction is fixed at all six locations and
  verified against the 2026 census.
- Scratch logs for every gate, the D2 scan, the P8 measurement, the
  print/web text dumps and diffs, the registry dump and key comparison,
  and the before/after SHA snapshots are in
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-fr-r3-dec08/`.

**Verdict: FINAL — 0 issues.**
