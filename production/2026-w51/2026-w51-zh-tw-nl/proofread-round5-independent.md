# Independent Proofread — Round 5 — 2026-w51-zh-tw-nl

- **Edition:** 2026-w51-zh-tw-nl (Traditional Chinese target × Dutch reader explanations, VOL.8, issue week Mon 2026-12-14 – Sun 2026-12-20)
- **Round:** 5, independent (SOP §8, from scratch; fix agent's claims not taken on trust)
- **Proofreader session:** d7528337-a7aa-426d-8005-f25f2d1e6bdb, 2026-12-08
- **Scratch / logs:** `~/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-nl-r5-dec08/`
- **Under review:** build 8 (冬至 fix: P7 VOL.9 preview `冬至12月21日` → `冬至12月22日`) + self-proofread round 5 (`proofread-round5.md`, fix agent, NOT independent)
- **Basis:** round-4 independent proofread FINAL of the cascade build (0 issues). This round re-ran every gate itself and re-read all 8 pages in full.

## (0) Verified SHAs (re-computed from disk 2026-12-08; all match the fix agent's claims exactly)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-zh-tw-nl.pdf` (print) | 11,703,781 | `f2ffc9111090150432f928a5958e34b9b32c3771a0014b5fe3fee32733566a61` |
| `Lucerna-VOL8-zh-tw-nl-web.pdf` (web) | 2,116,525 | `16a13218f7900663a2f11f9754b82b6093da2ee66cb5d421fe3d10613030c958` |
| `2026-w51-zh-tw-nl.text.md` | 55,824 | `0b8460167b4328940e44bc91c036013c96faf39593590106652e3bc9a2b274fa` |
| `ABSTRACT.txt` (unchanged) | 341 | `084c0e87b0305708a253895835fcaa331ae24e49ac65cb321619bbf261e7ef3f` |

SVG hashes verified against KIT §5 (first-16): p1 `9ae9baa07f03149e…`, p2 `3c0c13744fdea872…`, p3 `020d8b8bdf0b6c73…`, p4 `067ef868cf69d34d…`, p5 `8531b374e7c40484…`, p6 `cfab0d2b4ec60677…`, p7 `d464ce9cf82fa56a…`, p8 `be587f99260ae515…` — all match. Card PNG hashes (measured): p1 `dbf02348…`, p2 `a35106ca…`, p3 `6bf1891b…`, p4 `9ecdaa63…`, p5 `7d5bc2e5…`, p6 `084a415b…`, p7 `b910d009…`, p8 `4709d540…`.

**Only p7 changed vs the round-4-FINAL build:** p1/p2/p3/p4/p5/p6/p8 SVGs are byte-identical to the hashes recorded in `proofread-round4-independent.md` (p7 was `5fe620df67658835…` at round 4, now `d464ce9cf82fa56a…`). SVGs re-hashed after every gate run in this round — unchanged throughout (see `post-gate-svg-hashes.txt` in scratch).

## (1) The fix, verified on the RENDERED output (not just sources)

- Source: `content7.py:148` (the brief said 141; the string is at 148): `下週：冬至12月22日、平安夜8年最大滿月12月24日、HBL複賽後續，還有你們的來信和第8版最佳作文。下週見！`
- SVG text layer (joined text nodes): p7 `冬至12月22日` ×1, `冬至12月21日` 0×, `平安夜8年最大滿月12月24日` ×1. (Raw `grep` on the SVG returns 0 because the string is split across `<text>` nodes — CJK run / Latin run; the joined-text count is the correct check.)
- Both PDF text layers (`pdftotext -layout` and plain): `冬至12月22日` ×1, `冬至12月21日` 0×, `平安夜8年最大滿月12月24日` ×1 each.
- `.text.md` (newline-stripped with `tr -d '\n'`, since the export splits the string across lines): `冬至12月22日` ×1, `冬至12月21日` 0×, `平安夜8年最大滿月12月24日` ×1.
- Whole-edition sweep (`content*.py`, all 8 SVGs, `.text.md`, both PDF text layers): `12月21日` 0× everywhere; `冬至` exactly 1× in the whole edition.
- P7 card viewed: the preview box reads `下週：冬至12月22日、平安夜8年最大滿月12月24日、HBL複賽後續，還有你們的來信和第8版最佳作文。下週見！`
- Fresh web check 2026-12-08: 冬至 2026 is Tuesday 2026-12-22, 04:50 Taiwan time (CWA data via multiple sources; 2026-12-21 20:50 UTC). `date -d` (Asia/Taipei): 2026-12-22 = Tuesday. The fix is correct.
- Adjacent string intact: 平安夜 12月24日 is the year's largest full moon — fresh-checked 2026-12-08 (Taipei Astronomical Museum via travel.taipei / gov.taipei; CWA monthly astronomy page `年度最大滿月2026-12-24`): full at 09:28, ~356,738 km, largest since 2018, 34.09′. 2018→2026 = 8 years, so "8年最大滿月" is correct. `date -d`: 2026-12-24 = Thursday.

## (2) No-regression items (re-verified on the render, not just sources)

- `Zwarte lepelaars` / `zwarte lepelaars` / `zwartmaskerlepelaars` / `zwartkopplepelaars`: **0×** in all `content*.py`, all 8 SVGs (joined text), `.text.md`, and both PDF text layers. Only `zwarte` hits (×2) are "zwarte thee" (black tea, `content12.py:128`) — unrelated.
- `Kleine lepelaars` ×1 (P6 band header, `content56.py:138`, visible on the P6 card) + `kleine lepelaars` in the P6 gloss (`content56.py:149`, wraps across two lines — "…alle kleine / lepelaars ter wereld…", visually confirmed on the P6 card) and in keys 91 and 98 (`content56.py:192, 212`; both read `Wetlands 七股/學甲: dé plek voor kleine lepelaars.` on the P8 card and in both PDF text layers).
- P5 Dutch glosses correct: `content56.py:30` "de Bocchi-anime-expo vanaf 13 november"; `:34` "De 2027-gelukszakjes van 萊爾富 zijn sinds 9 december te koop" — visible on the P5 card.
- P5 dates intact in Chinese paras + glosses + file boxes, in both PDF text layers: `11月13日起` ×2, `2027年1月4日` ×3, `12月9日開賣` ×1, `12月4日起` ×2. (Round-4 note confirmed again: `12月13日` appears 0× as a contiguous substring in `pdftotext` output only because of column-interleave extraction; the WTT "決賽日是12月13日" is in source `content34.py:160` and visible on the P4 card.)
- Monet caption intact: 「莫內《睡蓮》，1906年，美國芝加哥藝術學院藏。圖中這幅並非富邦美術館展出的版本。」/ "Claude Monet, Water Lilies (1906), Art Institute of Chicago" — in source (`content34.py:96-97`), SVG, both PDFs, `.text.md`; visible under the Monet image on the P3 card.

## (3) Gates re-run by me (logs in scratch dir)

All gates were run by me in a scratch copy (`scratch-proof-zh-tw-nl-r5-dec08/scratch/`). Note: `content*.py` hardcode `OUT` to the edition `svg/` dir, so I repointed `OUT` in the **scratch copies only** (sed on scratch files) — my `run.py` repro therefore wrote only into `scratch/svg/` and never touched the edition dir. Post-gate SVG re-hash confirms the edition SVGs are unchanged.

- `run.py` (scratch, OUT repointed): rc=0, **TOTAL 150**; levels A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1; **0 `FLOW OVERFLOW` / `HEAD TOO WIDE`**; P3-main ends y=2357, P5-main 2259, P7-b1 1543 (≤1560), P8-keys 2301 (≤2560); MODEL chars: 140. Scratch SVGs byte-identical to edition SVGs (8/8). Log: `run-r5.log`.
- `checks.py`: **There is NO `tools/checks.py`** (verified: `ls /home/hatch/workspace/weekly-git/tools/checks.py` → No such file). The check that exists is the **edition-local** `production/2026-w51/2026-w51-zh-tw-nl/checks.py`. I ran the edition-local script myself in the scratch copy: rc=0, **CHECKS PASS** — 8 quotes exactly 2× each, SIMP_ONLY_HITS [], P4 dots `[188.0, 483.88, 1075.62, 1371.5]`, P6 dots `[188.0, 385.25, 582.5, 977.0, 1371.5]`. Log: `checks-r5.log`. (Any "checks.py: PASS" attestation in this report refers to this file and this run.)
- `freeze.py` baseline: rc=0, **8/8 SVGs byte-identical** (repointed files listed; "core integrity: shipped core SVGs unchanged by the run"). Log: `freeze-baseline-r5.log`.
- `freeze.py diff --strict-cjk` (core vs edition): rc=1, the known strict-CJK furniture outcome — added CJK only 荷/蘭/語 per page (p7 only 荷/蘭, since 語 already occurs in core p7); total added CJK 23; **589 added Latin strings = the Dutch translation** (identical to the cascade build). Adjudicated as expected. Log: `freeze-diff-r5.log`, JSON: `freeze-diff-r5.json`.
- `p8.py extract`: rc=0, **150/150**. `p8.py compare` vs core P8: rc=0, **CLEAN** (`missing=[] extra_count=0 uncertain=[] keydiff=[]`). Logs: `p8-extract-r5.log`, `p8-compare-r5.log`, JSON: `p8-extract-r5.json`.
- `occlusion_audit.py`: rc=0, selftest OK (planted classes fired BOXTITLE/COVER/EDGE/FOOTER/LINEX/TEXTX; clean controls silent), **0 flags**. Log: `occlusion-r5.log`.
- `boxtitle_check.py`: rc=0, **49 titles, 828 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal**. Log: `boxtitle-r5.log`.
- `spill_sweep.py`: rc=0, **42 boxes, 0 SPILL, 168 OBSERVE** (same 168 as cascade build). Log: `spill-r5.log`.
- Print/web PDF text: `pdftotext -layout` both **109,645 B**, whitespace-normalised identical; raw byte-diff only line 7, the known masthead spacing artifact. Plain `pdftotext`: 51,089 / 51,090 B, identical after blank-line normalisation. All 150 key values found in `.text.md` and in the print PDF plain text (checked programmatically from the p8 extract JSON; missing = []). Logs/texts: `print-layout.txt`, `web-layout.txt`, `print-plain.txt`, `web-plain.txt`, per-page `print-p1.txt` … `print-p8.txt`.

## (4) D2 junction scan (Latin–CJK, eaten-space check)

Ran the v2 scan (`d2-scan2-r5.py`, copied from the cascade scratch, scratch dir repointed) over print + web + core-print PDFs. Log: `d2-r5.log`; JSON: `d2v2-print.json`, `d2v2-web.json`, `d2v2-core-print.json`.

- Print: **1,357** small-gap (<2 pt) Latin–CJK adjacencies; web: **1,357**; sets identical (0 print-only, 0 web-only). Verdicts: **797 NOSPACE / 560 UNMATCHED / 0 SPACE**. Core-print: 2,182 junctions, 0 SPACE. Identical to the cascade build.
- Adjudication of the 560 UNMATCHED (every one classified by character class + source check, tight ones against card crops):
  - 536 are DIG↔CJK (302 digit→CJK, 234 CJK→digit): Chinese dates/numbers (`12月14日`, `150顆`, `1,000幣`, `50嵐`, `2月19日`) — no space is intended in the source; standard CJK typesetting. Not defects.
  - 15 Latin-involved junctions have no space in the source (brand names embedded in Chinese text: `不在IMAX`, `Threads上`, `LINE App裡`, `台灣IMAX廳`, `PTT電影板`, `2026和YouTube`, `MrBeast分別`, `Threads發文`, `上ETtoday`, `ETtoday全站/熱門`, `小魔女DoReMi`, `LINE刪帳號`). Not defects.
  - 9 junctions where the source intends a space and the render shows a tight gap (measured ink-to-ink, vs 3.29 pt for a normal rendered space glyph at the same 18 pt size — reference measured on the same P5 gloss line): the space exists in the SVG as a trailing space of a `<text>` node and CairoSVG strips it; the layout's x-positioning leaves only ~1.2–1.4 pt:
    - P5 gloss `content56.py:30` "van 小魔女DoReMi" — gap 1.35 pt (crop `d2-p5-van-xiaomonyu2.png`: visibly narrower than neighbouring word spaces, words distinct, legible).
    - P8 key 56 "tegen 領航猿" — gap 1.22 pt (crop `d2-p8-tegen.png`: tight, legible, no collision).
    - P8 keys 91/98 "Wetlands 七股" — gap 1.39 pt (crop `d2-p8-wetlands.png`: tight, legible).
    - P8 "van 萊爾富" — gap 1.37 pt; "Gelukszakje 萊爾富" — gap 1.24 pt; "voor de 工展會" — gap 1.17 pt (crop `d2-p8-gelukszakje.png` shows the same tight-but-legible pattern).
    - "50嵐 in het noorden" (P2 gloss `content12.py:128`, P7 note, P8 keys 16/28): the negative gaps (−0.51 / −1.27 / −0.27 pt) are **inside** "50嵐" (digit `0` abutting CJK `嵐`, no space intended); the space after 嵐 renders normally — crops `d2-p2-50lan.png` and `d2-p7-50lan.png` read "50嵐 in het noorden" with a clear gap. Not a defect.
  - The P6 gloss "kleine lepelaars" (`content56.py:149`) appears as "kleinelepelaars" in joined SVG text only because "kleine" ends one line and "lepelaars" starts the next — a correct line wrap, visually confirmed on the P6 card (crop `d2-p6-kleine.png`). Not a defect.
  - Conclusion: the tight Latin→CJK gaps are a real but minor rendering characteristic (trailing-space stripping at SVG text-node boundaries), identical in every respect to the round-4-FINAL build (p5/p8 SVGs byte-identical; D2 totals identical). Every instance is legible with no glyph collision and no misreading. Per the task instruction, no source text is changed for D2 issues; this is recorded here as an observation with file:line evidence, not a blocking issue.

## (5) P8 last baseline MEASURED (PyMuPDF, both PDFs — never the flow cursor)

Lowest key span origin y=**1907.04 pt** (key 38, `38. 20 — 劉德華geeft 20 concerten op rij in`); footer baseline y=**1968.0 pt** (`Pagina 8 van 8`); **61 pt gap**. Identical on print and web PDFs. 150 P8 key lines found. Per-page minimum font, identical on both PDFs: [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt; overall minimum 9.75 pt (P8 keys, SOP §1.1 floor); 0 spans below 9.75 pt. Log: `p8-measure.log`.

## (6) All 8 cards viewed

`cards/p1-front.png` … `cards/p8-test.png` all viewed in full: no overflow, overlap, cut-off, or footer intrusion. P1 masthead/edition line/week timeline clean; P2 weather box shows TO-FILL (known open item, see below) and the rain photo with credit; P3 Monet image + 1906 caption clean (lone "週。" at column-2 top is the pre-existing standard flow orphan, same class as round 4's "過。", identical to core); P4 timeline dots + 6-game schedule clean, horse-basketball photo with credit; P5 all fixed dates visible in para, gloss, and file boxes; P6 band header `Kleine lepelaars` + gloss + timeline clean; P7 error clinic / sentence frame / readers' corner all fit, preview box shows the fixed `冬至12月22日`; P8 all 150 keys present, keys 91/98 read `kleine lepelaars`, keys end well above the footer. Footers read `Lucerna　繁體中文週報 VOL.8　繁體中文正文　荷蘭語講解　Pagina N van 8` on all pages.

## (7) Full end-to-end read (all 8 pages, print PDF text) + keys + dates + arithmetic + facts

- P1–P8 read in full from `print-p*.txt`. All **150 keys re-verified against stems by reading** (1–150, including sections A–F on P8): every key matches its stem and the article facts. Model answer (ex. 150) counted **140 characters exactly** (matches `run.py` MODEL chars: 140).
- Arithmetic re-checked: 32−17=15 ✓; 40+5=45 ✓; 249+249=498 ✓; 10×5=50 ✓; 500−400=100 ✓; 9,000+19,000≈28,000 ✓; Dec 15→16 = 1 day ✓; Dec 14→15 = 1 day ✓; Dec 14→20 = 6 days ✓; Dec 16→20 = 4 days ✓; 劉德華 4+4+4+4+4 = 20 shows ✓; Q59 Dec 19 = 3 activities (2 basketball + breakfast run) ✓; timeline dots P4 Dec 16/17/19/20, P6 Dec 14/15/16/18/20 ✓.
- Weekdays verified with `date -d` (Asia/Taipei): Dec 12 Sat, Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 22 Tue, Dec 24 Thu, Dec 30 Wed, Dec 31 Thu, Jan 3 2027 Sun, Jan 4 2027 Mon, Feb 19 2027 Fri, Nov 13 2026 Fri, Nov 24 2026 Tue, Dec 1 2026 Tue, Dec 2 2026 Wed, Dec 4 2026 Fri, Dec 9 2026 Wed — all match the paper's weekday labels. P5 dates re-verified in Chinese text AND Dutch glosses (Bocchi 11月13日起 / "vanaf 13 november"; Leslie to 2027年1月4日; Hi-Life 12月9日開賣 / "sinds 9 december").
- Fresh web checks 2026-12-08 (this round): 冬至 Dec 22 04:50 Taiwan time ✓; Dec 24 largest full moon since 2018, 09:28, ~356,738 km, 34.09′ ✓; Geminids max Dec 14 ~22:00, ZHR ~150, moon sets ~21:33, radiant culmination ~02:00 Dec 15, parent 3200 Phaethon, 35 km/s ✓ (Taipei Astronomical Museum / CWA). All other facts were fresh-checked in round 4 on the same day (2026-12-08) and the text is byte-identical to that FINAL build except the single 冬至 token; I re-verified internal consistency of every date/number against the articles while reading, and found no discrepancy.
- P7 quotes: all 8 verbatim from this issue's articles (checks.py confirms 2× each) ✓. Error clinic corrections correct ✓. Readers' corner is the editor's example + disclosure, carried over, promise deferred to VOL.9 ✓.
- Key 71 (`周杰倫`) ambiguity (周杰倫 vs MrBeast) noted in core round 3, carried as not a defect — do not re-raise.
- No Simplified-only characters: SIMP_ONLY_HITS [] ✓. No spelling/grammar/date/weekday/arithmetic defects found in the full read.
- Traditional Chinese and Dutch both checked in article text and in the Dutch notes/gloss layer: glosses, box second lines, P8 key notes, badge, footers, and section labels are correct Dutch; no Dutch note contradicts its Chinese fact (P5 Dutch-date sweep re-done: only the two P5 glosses carry dates, both correct; no Dutch note mentions the Leslie end date).
- Carried-over wording note (not an issue): "比美國早兩天" (P1 + P3, Dutch "twee dagen eerder dan in de VS") — Dune Dec 15 is 3 days before the US Dec 18, Avengers Dec 16 is 2 days; the phrase attaches to the Avengers clause. This is core text, byte-identical to the core, which passed its own independent round; the fan-out cannot change it. Not raised as an issue.

## (8) TO-FILL spots, internal labels, ABSTRACT

- TO-FILL: exactly one reader-facing spot — the P2 weather box ("Dagtemperaturen 14–20 december: TO-FILL nadat het weekbericht van het CWA is verschenen."), plus the `content12.py:8` source comment. This is the known core open item (CWA 1-week forecast not out until ~Dec 13), carried by the core's fill round. Not a defect of this fix; not a blocker for this proofread (same standing as round 4).
- No other internal labels in reader-facing text: no SOP/proofread/TODO/FIXME markers in any text layer. ("待補" appears once, inside the same P2 weather box, as part of the known open item.)
- ABSTRACT.txt: 341 bytes, single line, no trailing newline, SHA `084c0e87…` (unchanged from round 4). Dutch; contents match the edition (Geminids maximum, Dune vs Avengers, Taipei marathon, warm winter, LINE deadline, 150 exercises A2–B2, Dutch explanations).

## Open item (not a blocker for this proofread)

- P2 weather-box TO-FILL (CWA 1-week forecast ~Dec 13; daily temperatures 14–20 Dec to be filled by the core's fill round). Appears once in SVG/text (P2).

## Issues

None. 0 issues found.

**Verdict: FINAL — 0 issues.**
