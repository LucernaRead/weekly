# Independent Proofread — Round 1 — 2026-w51-en-ja (target=en, native=ja)

**Proofreader:** independent (fresh agent, no part in building this edition).
**Date:** 2026-12-07 (17:00–18:10 UTC / 12:00–13:10 EST).
**Method:** full SOP §8 round on the rendered product. SHAs/sizes re-measured on disk;
all gates re-run in a scratch copy (never in the edition dir); every date/weekday
checked with `date -d` (Europe/London); every figure and name checked against live
web sources; all 8 cards viewed; P8 bottom measured at full scale; D2 Latin↔CJK
junctions measured on the rendered PNGs; three-way registry/core/P8 check run
independently. Builder's claims were treated as unverified until re-measured.

**Scratch / gate logs:**
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-en-ja-dec07/`
(`gates.log`, `gates2.log`, `copy/run.log`, `copy/dump_reg.log`,
`copy/freeze_baseline2.log`, `copy/freeze_diff2.log`, `copy/freeze_diff2.json`,
`copy/p8_extract2.log`, `copy/p8_extract_core.log`, `copy/p8_compare2.json`,
`copy/occlusion2.log`, `copy/occlusion2.json`, `copy/print.txt`, `copy/web.txt`,
`print_plain.txt`, `web_plain.txt`, `d2_scan.py`, `d2_scan.log`, `d2_scan2.py`,
`d2_scan2.log`, `d2_scan1_small.log`, `dump_both.py`, `reg_edition.json`,
`reg_core.json`, `p8_bottom_full.png`, `p8_bottom_right.png`)

## 1. SHA / size verification (re-measured on disk, 2026-12-07)

| File | Size (B) | sha256 | Builder claim | Result |
|---|---|---|---|---|
| `The-Lucerna-VOL8-en-ja.pdf` (print) | 23,335,535 | `4ef8a93fac30614eb3d5fb53c4606ddd4a6b14a34805f022d5b395323c596f2f` | match | ✓ |
| `The-Lucerna-VOL8-en-ja.web.pdf` | 2,139,700 | `9cf38c9304c0b7cdcb8048190b31abd3aa3a28695bc6bd9bea4c362d60ea39ac` | match | ✓ |
| `2026-w51-en-ja.text.md` | 53,145 (1,343 lines) | `ac4201c2c171408827f1acd864891677b58723e12025081fff372f710e0a9c4b` | match | ✓ |
| `ABSTRACT.txt` | 441 (1 line, 0 ASCII `"` ) | `52dc87d5f187f2b4e905821b0700099152e3ee1d6a85ea38869941713f11d1f1` | match | ✓ |

ABSTRACT.txt is Japanese, practice-framed ("今週の話題を素材にした150問の英語練習、
A2からB2レベル、日本語解説付き、答えは8ページ"), week dates 2026年12月14日～20日 correct.

## 2. Gates re-run (scratch copy, `copy/`)

| Gate | Result (re-measured) | Builder claim |
|---|---|---|
| `run.py` | rc=0, `MODEL words: 99`, `P8 saved, TOTAL exercises: 150` | match |
| `dump_reg.py` | registry 150; by level A2 58 / B1 68 / B2 24; by page 10/17/18/18/18/18/12/39 | match |
| `freeze.py baseline` | rc=0, **8/8 SVGs byte-identical**; core SVGs re-hashed unchanged after the run | match |
| `freeze.py diff` (core-en vs edition) | rc=0; TOTAL added CJK **2095**, added Latin **142**; per-page added CJK 182/258/183/182/192/197/458/443 | match |
| `p8.py extract` (edition) | rc=0, noted set **76/150** | match |
| `p8.py extract` (core) | rc=0, noted set 74/150 | — |
| `p8.py compare` | rc=0, **EXTRA_ONLY**, `missing=[]`, `extra=[38, 41]`, `keydiff=[]`, `uncertain=[]` | match |
| `occlusion_audit.py --selftest` | rc=0, all 6 planted classes fired, clean controls silent | — |
| `occlusion_audit.py svg/` | rc=0, **0 flags** | match |
| print vs web `pdftotext` | byte-identical, **47,730 B** each (`cmp` clean; plain `pdftotext`, no `-layout`) | match |

Note: my first gate script used wrong CLI flags for freeze/p8/occlusion (argparse
usage errors in `gates.log`); the corrected run (`run_gates2.sh`, `gates2.log`)
produced all results above. No tool was modified.

## 3. Three-way check (independent, run by me)

- **(a) Registry keys vs core-en:** 150/150 numbers identical; keys 150/150 identical;
  page and level 150/150 identical. Only differences: `type` (150/150, translated
  into Japanese, e.g. "Complete the sentence" → "文を完成させる") and `note`
  (120/150, Japanese notes) — explanation layer only, as designed.
- **(b) Key-in-P8 (SVG text, joined runs):** **150/150 present** in the edition P8 SVG
  and 150/150 in the core P8 SVG. The "149/150" figure is the `p8.py` parser's
  `detect_note` truncation of Q150's em-dash ("open question — see the writing box…");
  the full key text is printed verbatim in the SVG across two runs (see §5), and the
  core parses identically — confirmed, not a defect. The W50 `p8 SHORT missing=[150]`
  did not recur.
- **(c) Key-in-print-text:** 150/150 keys present in the rendered print-PDF text, 0 missing.

## 4. Fact-check (live sources, 2026-12-07)

All dates/weekdays verified with `date -d` (Europe/London): Dec 6 Sun, Dec 7 Mon,
Dec 13 Sun, Dec 18 Fri, Dec 19 Sat, Dec 21 Mon, Dec 25 Fri, Dec 17 Thu, Dec 16 Wed,
Dec 15 Tue, Dec 12 Sat, Dec 10 Thu, Dec 4 Fri, Dec 1 Tue, Dec 5 Sat, Nov 19 Thu,
Dec 11 Fri, Dec 20 Sun, Jan 4 2027 Mon, Jan 5 Tue, Jan 6 Wed, Jan 1 Fri, Jan 3 Sun —
all match the edition, including the P8 cloze chain (Dec 7 Mon → Dec 8 Tue → Dec 9 Wed
→ Dec 11 Fri → Dec 12 Sat → Dec 13 Sun).

Verified against live sources: Man City 114/115 guilty, 958 pp, published Sun Dec 6,
£830.69m disguised sponsorship 2009–2018, Mansour not knowing, Al Mubarak sanctioned,
Soriano/Pearce misled commission, appeal Oct 1, decision expected 2027, no punishment
yet; SPOTY shortlist (Hunt, Kane, Kerr, Littler, McIlroy, Weston), announced Dec 7,
winner Sun Dec 13 live from Salford; I'm a Celebrity final Mon Dec 7 9 p.m. ITV1,
final three Rooney/Burrows/Francis, Rooney 1/10, no cash prize; Strictly final Sat
Dec 19 6:30 p.m. BBC One, semi Dec 12, hosts Willis/Widdicombe/Radebe, judges
Ballas/Revel Horwood/Mabuse/Du Beke, Christmas special Fri Dec 25 5:20 p.m.;
Avengers: Doomsday UK Wed Dec 16, Dune: Part Three Fri Dec 18, previews Tue Dec 15,
Villeneuve adapts Dune Messiah, RDJ as Doctor Doom; Christmas No.1 75th, counting
week Fri Dec 18 – Thu Dec 24 11:59 p.m., announced Christmas Day on BBC Radio 1
1–3 p.m., first Christmas Day reveal since 2020, Wham! No.1 2023 and 2024, Kylie
Minogue last year's winner; Ashes 3rd Test Thu Dec 17 Adelaide, Australia lead 2–0;
Ireland women beat Poland 2–0 Sat Dec 5, 3–0 agg, qualified for 2027 World Cup in
Brazil; Euro 2028 draw Sun Dec 6, Group B = Spain/France loser + Ireland + North
Macedonia + Armenia; Alex Dunne first Irish F2 champion, Abu Dhabi Dec 6, rival
Tsolov out on first lap; Ciara Mageean European 1500m champion, died Nov 1 aged 34;
Australia under-16 ban anniversary Thu Dec 10 (ban from Dec 10 2025), Meta 1,536,000
accounts (1,059,000 IG + 477,000 FB), 750,000+ at end June, 81% still using ≥1
platform in March 2026 vs 86% before, fine proposal doubled A$49.5m → A$99m; GTA VI
launched Thu Nov 19, 32.5m pre-release units, $3.79bn day-one, Metacritic 99, and
"Alinea Analytics estimated about 53 million copies and $4.7 billion in the first
week" (Nov 27 report, correctly attributed as an estimate); darts started Fri
Dec 11, Alexandra Palace Great Hall first time, ~180,000 fans, £1m winner / £5m fund,
Littler vs Christian Kist opener, final Sun Jan 3; Woolworths ~14m records, disclosed
Dec 4, no cards/passwords/bank/ID, NZ unaffected, app/website offline, dark-web
seller claims 10.3m, sample published Dec 7 unverified; Bank of England 4%, raised
from 3.75% Nov 5, 8–1 vote, first rise in 3+ years, next decision Thu Dec 17 at noon,
Nov inflation figures Dec 16, Reuters poll 64/65 expect hold until February, market
pricing ~75% hike as of Nov 20; energy cap 26% rise Jan 1 2027, £1,723 → £2,166
(+£443), £100 one-off payment from Jan 4, ~20m households; Buffett died peacefully
Tue Dec 1 aged 96, chairman emeritus, Abel CEO from Jan 1 2026, chairman Sept 2026,
Abel from Edmonton, fortune ~$150–160bn to foundations; PL table after 14 games
Arsenal 31 / Man City 27 / Liverpool 25; fixtures Liverpool–Tottenham Sat Dec 19
17:30, Arsenal–Man Utd Sun Dec 20 16:30; Harry Potter HBO series premieres Christmas
Day Dec 25 (first two episodes); "THREE FINALS, TWELVE DAYS" (Dec 7 Mon → Dec 19 Sat
= 12 days) correct; core round-2 fixes F1 ("THREE FINALS, TWELVE DAYS") and F2
(Q80 key "Young people are going online.", no "still") present.

Not flagged (soft/attributed claims, no contradicting evidence): "Citizens Advice
says £100 covers less than two weeks of winter energy use"; "Fifty thousand fans
expected at Adelaide Oval"; James Blunt "Another Year" as a Christmas No.1 contender
(not seen in the partial contender lists searched — absence is not proof of error);
Buffett fortune wording ("will go to charitable foundations — not to his children":
children are trustees distributing to foundations; accepted as simplification).

Target content is byte-identical to core-en except the Japanese explanation layer
(freeze diff, §2; `svglib.py` identical; `bslib4.py` differs only in the footer
string; `content*.py` diffs are gloss/instruction/footer translation only).

## 5. P8 keys — measured, not trusted

From the edition's `svg/p8-test.svg` (read directly) and the full-scale bottom crop
(`scratch-proof-en-ja-dec07/p8_bottom_full.png`):

- Last key: "150. open question — see the writing box; model text in" (y=2407.0) +
  "the box (" (y=2426.5) + note "内容点で採点" + ")". **Last baseline y=2426.5 —
  builder's claim confirmed.** Footer hline y=2596, footer text y=2624.
  Clearance 2426.5 → 2596 = **169.5 px**, visually clean on the card.
- Ex. 71 key "accounts" present and unchanged (SVG y=2338.02; print text and P8 card).
- Keys 64–149 spot-checked in order with correct values in the SVG.
- **(a) Thin Newsreader parens around short P8 notes — verified visually at full
  scale:** parens are present and legible, e.g. "150. … (内容点で採点)",
  "137. The commission decided City did it. (自分の言葉で)",
  "138. We learn the SPOTY winner on Sunday. (自分の言葉で)". Thin but clearly
  visible; not a defect.
- **(b) p8 extras [38, 41] — verified as adjudicated acceptance:** the edition prints
  "38. b (大ヒット作 b)" and "41. c (決めぜりふ c)"; the core's noted set lacks 38
  and 41 (core 74 noted vs edition 76). Both are ≤12-char Japanese match-set lefts,
  the W50 pattern; `p8.py compare` returns EXTRA_ONLY, `missing=[]`, `keydiff=[]`.
  Accepted on my own measurement, not on the builder's word.

## 6. Visual review — all 8 cards viewed (`cards/*.png`, 1950×2700)

P1 front: masthead/kicker clean, no overflow; TO-FILL T1/T2 boxes boxed and unfilled;
LIGHTNING QUIZ fits above the footer. P2 life: no overflow; "AND YOU?" VOL.9 prompt
is reader-facing content, not an internal label. P3 culture: TO-FILL T3 boxed and
unfilled; no overflow. P4 sport: TO-FILL T4 and T5 (both on one line in the SVG)
boxed and unfilled; no overflow. P5 youth: no overflow. P6 deep: TO-FILL T6 boxed
and unfilled; "six results above will be filled in before printing" is consistent
with T1–T6. P7 lang: F-MAIL present — VOL.7→VOL.8 promise, rollover to VOL.9,
editor's example letter, and the disclosure ("この手紙は、形を示すためだけに編集部が
書いたものです。読者からの手紙ではありません。") — **no invented reader letter**.
P8 test: answers block fits with clean footer clearance (see §5); MODEL text (99 words)
fits its box; no overflow, overlap, cut-off, footer intrusion, or stray fragments on
any page. No flow fragments on wrong columns seen.

## 7. D2 scan (Latin↔CJK space eaten at render) — measured on rendered PNGs

- Space-present Latin↔CJK junctions (source has an ASCII space at the run boundary):
  **16 found, all with a clear ink gap of 5–7 px (3.8–5.3 pt)** — e.g. "— 4 ページ",
  "1 / 8 ページ" (footers). Zero touching, zero 1 px.
- All other ≤2 px junctions (73 rows) are by-design no-space joins with visible
  separation: U+3000 ideographic space (blank by design, e.g. "CITY　The verdict",
  "LEVEL A2　Schools break up"), the closing bracket in "TO-FILL T1】", digits
  directly after CJK ("答えは8ページ", "英語で3文"), "。" after Latin
  ("would / were。"), and "VOL.8"/"VOL.9" after "は" (2 px = 1.5 pt, clear visible
  gap — renderer characteristic, not a defect). No glyph-touching / 0-gap junction
  with an eaten space exists in this edition.

## 8. Content checks

- **TO-FILL ×6 verbatim, boxed, unfilled:** T1 jungle winner (P1), T2 SPOTY winner
  (P1), T3 Strictly winner (P3), T4 Ashes 3rd Test result (P4), T5 PL Matchweek 16
  results (P4), T6 Bank of England decision (P6). All present in SVG and on cards,
  all unfilled, no winner/result/decision invented. (The tags are printed inside the
  boxes as part of the box label, identical in core-en — the expected mechanism.)
- **Ex. 71 key unchanged:** "accounts" (see §5).
- **No international politics:** grep of the full text finds only "Warren" false
  positives; all stories are UK/Australia domestic, sport, culture, finance.
  US news avoided (per SOP §2).
- **No internal labels/codes/week numbers/"cover" on reader-facing pages:** print-text
  scan clean ("cover" only as the ordinary word "covers" in the Citizens Advice
  sentence); no "2026-w51", "en-ja", "W51", "proofread" in the print text.
- **ABSTRACT.txt:** verified in §1.

## 9. Notes (not issues)

- My first gate script used wrong `freeze.py`/`p8.py`/`occlusion_audit.py` CLI flags;
  corrected and re-run — see §2. No tool was modified; `p8.py` was not touched.
- `dump_reg.py` in the scratch copy writes its registry JSON to the fanout agent's
  hardcoded scratch path (`scratch-fanout-en-ja-dec07/registry.json`); my run
  re-wrote that file with identical content for the same edition. Harmless, noted
  for the record.

**Verdict: FINAL — 0 issues.**
