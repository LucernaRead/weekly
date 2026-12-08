# Self-Proofread — Round 5 — 2026-w51-zh-tw-nl (build 8, dongzhi fix)

- **Edition:** 2026-w51-zh-tw-nl (Traditional Chinese target × Dutch reader explanations, VOL.8, issue week Mon 2026-12-14 – Sun 2026-12-20)
- **Round:** 5, self (SOP §8 rule 4, after the fix; fix agent, NOT independent)
- **Proofreader:** fix agent `fix-zh-tw-nl-dongzhi-dec08`, 2026-12-08
- **Scratch / logs:** `~/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-zh-tw-nl-dongzhi-dec08/`
- **Under review:** build 8 — the single-date fix `冬至12月21日 → 冬至12月22日` (P7 VOL.9 preview) on top of the round-4-FINAL cascade build.

## The fix and its verification

- **What changed (1 edit, `content7.py:148`):** `下週：冬至12月21日、平安夜8年最大滿月12月24日、…` → `下週：冬至12月22日、平安夜8年最大滿月12月24日、…`. Only the date token changed; no weekday is stated, so nothing else in the string moves.
- **Why 22nd, not 21st:** the solstice instant is 2026-12-21 20:50 UTC = 2026-12-22 04:50 Taiwan time. CWA monthly astronomy page: 「2026年臺灣時間12月22日4時50分為「冬至」」. The 21st was the UTC date — wrong for a Taiwan/Hong Kong readership. Verified by web search this round (CWA + Taipei Astronomical Museum via travel.taipei: 「24日（四）平安夜則有自2018年以來的最大滿月」).
- **Adjacent string NOT changed, verified correct:** 「平安夜8年最大滿月12月24日」 — full moon Dec 24, 09:28 Taiwan time, Earth–Moon distance ~356,738 km, largest full moon since 2018 (CWA: 「年度最大滿月2026-12-24 … 是今年度最大滿月」; Taipei Astronomical Museum: 「自2018年以來的最大滿月」). 2018→2026 is 8 years, so 「8年最大」 is right.
- **Grep of the whole edition (sources + SVGs + `.text.md` + both PDF text layers):** `12月21日` 0×; `冬至` 1× only, now `冬至12月22日`; `冬至12月21日` 0× everywhere. No other instance of the UTC-date error existed — the P7 preview was the only occurrence.
- **Target string matches the corrected core:** the string is inherited verbatim from core build 7; core build 8 (parallel fix) carries the same `冬至12月22日`. This edition's P7 text is the corrected string.

## No-regression verification (cascade-fix build, re-verified in build 8)

- `Zwarte lepelaars` / `zwarte lepelaars` / `zwartmaskerlepelaars` / `zwartkopplepelaars`: **0×** in all `content*.py` (only `zwarte thee` ×2 in `content12.py:128`, unrelated, as in round 4).
- P6 band header `Kleine lepelaars` present (`content56.py:138`) and visible on the P6 card.
- Dutch glosses correct: `content56.py:30` "vanaf 13 november", `:34` "sinds 9 december" — visible on the P5 card, with the Chinese paras (Bocchi 11月13日起, Leslie 展到2027年1月4日, Hi-Life 12月9日開賣) and file boxes.
- P5 dates, Monet caption (1906, Art Institute of Chicago) all still in place; P5/P6 cards viewed, no shift.
- Only p7 SVG changed vs the cascade build (`d464ce9cf82fa56a`); p1/p2/p3/p4/p5/p6/p8 byte-identical to the round-4-FINAL-verified build (hashes below).

## Full read

- **P7 read in full from the print PDF** (`proof-p7.txt` in the scratch dir): A2/B1/B2 language columns, error clinic (3 items), sentence frame, readers' corner, phrases of the week (8 quotes, all present with correct page refs), VOL.9 preview — all identical to the round-4 text except the single date token. No spelling, punctuation, truncation, or layout issue. The teaser fits its dark band on one line.
- **P1/P2/P3/P4/P5/P6/P8:** SVG hashes byte-identical to the round-4-FINAL build (see table), so their content is the round-4-verified content; cards P5/P6 re-viewed, P7 viewed (fix visible: 「下週：冬至12月22日、平安夜8年最大滿月12月24日、HBL複賽後續…」).
- **P8 keys:** all 150 key numbers present in the print PDF text (none missing); keys 91/98 read `Wetlands 七股/學甲: dé plek voor kleine lepelaars.`; P8 last key baseline MEASURED at PDF span origin y=1907.0 pt, footer 1968.0 pt — 61 pt gap.
- **Print/web text:** `pdftotext -layout` 109,645 B each, whitespace-normalised identical (raw diff is only the known masthead spacing artifact, same as rounds 1–4); plain `pdftotext` 51,089 / 51,090 B, identical after blank-line normalisation; all 150 key values found in both.
- **Font minima (PyMuPDF, print and web identical):** [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt; 0 spans below 9.75 pt.

## Gates (build 8, all re-run after the fix)

| Gate | Result |
|---|---|
| `run.py` | rc=0, TOTAL 150 (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1); 0 `FLOW OVERFLOW` / `HEAD TOO WIDE`; P3-main ends y=2357, P5-main 2259, P7-b1 1543 (≤1560), P8-keys 2301 (≤2560) |
| `checks.py` | PASS (8 quotes exactly 2×, SIMP_ONLY_HITS [], chart dots exact) |
| `freeze.py baseline` | 8/8 SVGs byte-identical (build 8) |
| `freeze.py diff --strict-cjk` | only furniture CJK added (荷/蘭/語); 589 added Latin strings = the Dutch translation (identical to cascade build) |
| `p8.py extract` | 150/150 |
| `p8.py compare` (vs core P8) | CLEAN, `missing=[] extra_count=0 uncertain=[] keydiff=[]` |
| `occlusion_audit.py` | 0 flags |
| `boxtitle_check.py` | 49 titles, 828 body lines, 0 DEFECT, 0 OBSERVE |
| `spill_sweep.py` | 0 SPILL, 168 OBSERVE (same 168 as cascade build, adjudicated non-spill) |
| D2 scan v2 | print 1,357 / web 1,357 junctions, identical sets; 797 NOSPACE / 560 UNMATCHED; **0 SPACE verdicts** (identical to cascade build) |

## Verified SHAs (build 8, re-computed from disk 2026-12-08)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-zh-tw-nl.pdf` (print) | 11,703,781 | `f2ffc9111090150432f928a5958e34b9b32c3771a0014b5fe3fee32733566a61` |
| `Lucerna-VOL8-zh-tw-nl-web.pdf` (web) | 2,116,525 | `16a13218f7900663a2f11f9754b82b6093da2ee66cb5d421fe3d10613030c958` |
| `2026-w51-zh-tw-nl.text.md` | 55,824 | `0b8460167b4328940e44bc91c036013c96faf39593590106652e3bc9a2b274fa` |
| `ABSTRACT.txt` (unchanged) | 341 | `084c0e87b0305708a253895835fcaa331ae24e49ac65cb321619bbf261e7ef3f` |

SVG hashes (first 16, build 8): p1 `9ae9baa07f03149e`, p2 `3c0c13744fdea872`, p3 `020d8b8bdf0b6c73`, p4 `067ef868cf69d34d`, p5 `8531b374e7c40484`, p6 `cfab0d2b4ec60677`, p7 `d464ce9cf82fa56a` (changed — the fix), p8 `be587f99260ae515`.

## Verdict: PASS, 0 issues.

One open item unchanged: P2 weather-box TO-FILL (CWA forecast ~Dec 13), carried by the core's fill round. A fresh independent proofread still follows per SOP §8 rule 4 before FINAL.
