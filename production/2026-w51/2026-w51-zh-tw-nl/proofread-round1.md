# Proofread round 1 — 2026-w51-zh-tw-nl (self-proofread, 2026-12-07)

Edition: Traditional Chinese text × Dutch explanations, VOL.8, week Mon 2026-12-14 to Sun 2026-12-20.
Source: `production/2026-w51/core-zh-tw/` (FINAL; core round-3 proofread 0 issues).
Method: full read of all 8 rendered pages (SVG text extraction + all 8 `cards/*.png` viewed),
all 150 printed keys checked against the registry and against the stems/article text,
facts, TO-FILL markers, reader-facing rules, and all gates re-run on the final build.

## Verdict: PASS — 0 issues remaining

Two wording fixes were found and applied during this round (see "Fixes applied");
both were verified in a rebuild with all gates re-run green. Nothing is left open.

## What was checked

- **Target content byte-identical to the core.** Source diff core → edition:
  removed lines are only the explanation layer (glosses, `ex()` notes, section/box
  heads, band titles, grey paras, footer, chart titles). No article, headline,
  stem, option, key, number or date line was changed. `freeze.py diff --strict-cjk`:
  the only CJK added by the edition is 荷/蘭/語 — the footer furniture `荷蘭語講解`
  (23 chars across 8 pages); the 590 added Latin strings are the Dutch translation.
- **All 150 keys.** `p8.py extract` 150/150; `p8.py compare` vs core P8 CLEAN
  (`keydiff=[]`, no missing/extra/uncertain). Every one of the 150 key values parsed
  from the final P8 SVG was also found in the extracted text of BOTH PDFs
  (print and web). Keys verified by hand against stems/articles, including the
  arithmetic (23: 32−17=15; 24: 40+5=45; 42: 500−400=100; 77: 249+249=498;
  78: 10×5=50), the day counts (41: 1; 60: 4; 84: 1; 86/126: 6), the A-section
  true/false values (113 A, 114 A, 115 B, 116 A, 117 A, 118 B), and the writing
  model (140 chars, key 150 ✓).
- **Facts.** Dates, times, prices and counts match the articles: Geminiden maximum
  14 Dec 22.00, up to 150/hr, moonset 21.33; 《沙丘》 15 Dec / 《復聯5》 16 Dec,
  North America both 18 Dec; marathon 20 Dec 06.30, 9,000 + 19,000 ≈ 28,000;
  HBL boys 14–20 Dec Hsinchu; WTT final 9–13 Dec Kai Tak, final day 13 Dec;
  Monet 57 works / 53 artists, full ticket 500, presale 400; 劉德華 20 shows from
  18 Dec; Taichung carnival 14 Dec–3 Jan 2027, main lantern 17 m; lucky bags
  249, 100,000, draw 19 Feb 2027; LINE deadline 31 Dec 23.59; 健康幣 1,000;
  spoonbills ~1/3 overwinter in Tainan (七股/學甲).
- **Ex. 71 key unchanged:** `周杰倫` (the 周杰倫 vs MrBeast ambiguity noted in core
  round 3 is not a defect; key 71 reads `周杰倫 — 周杰倫 staat bovenaan de lokale lijst.`).
- **F-MAIL carried over:** P7 readers' corner keeps the editor's example letter
  (as `lt3`, verbatim Chinese) + the VOL.7 disclosure + the Dutch `lcn`
  (`Voorbeeld van de redactie, geen echte brief. De belofte schuift door naar VOL.9.`).
- **TO-FILL carried over (1 reader-facing marker):** P2 weather box —
  `Dagtemperaturen 14–20 december: TO-FILL nadat het weekbericht van het CWA is verschenen.`
  (CWA 1-week forecast not out until ~Dec 13; no temperatures invented).
  Box title keeps `Weer　Weather（待補）`. Same marker count as the core.
- **Reader-facing rules:** no internal labels, codes, week numbers, `cover`, or
  language-country kickers on any page; title contains no masthead name;
  explanations fully in Dutch; all box/section heads keep their English second half.
- **Visual QA (all 8 cards viewed):** no overlaps, no text outside boxes, no missing
  content, no clipped lines; P2 `En jij?` grey para and P4 `En jij?` grey para sit
  inside their boxes; P7 readers' corner, sentence frame and error clinic all fit;
  P8 keys end well above the footer (y=2301 of 2560); footers read
  `Lucerna　繁體中文週報 VOL.8　繁體中文正文　荷蘭語講解　Pagina N van 8` on all pages.

## Fixes applied in this round

1. `hoofdlamp` → `hoofdlantaarn` (3 occurrences): P3 Taichung gloss, key 39 note,
   key 127 note. `hoofdlamp` is a headlamp; the festival main lantern is a
   `hoofdlantaarn`. Key 39 note also dropped `in Taichung` (the stem already says it).
2. `zwartkopplepelaars` → `zwartmaskerlepelaars` (P6 spoonbill gloss, 1 occurrence):
   the standard Dutch name for 黑面琵鷺 (Platalea minor) is `zwartmaskerlepelaar`.

Both fixes were rebuilt (run build 6) and all gates re-run green afterwards.

## Fit fixes made before this round (for the record)

- P3 glosses shortened to terse forms (P3-main ends y=2357, exactly the core's end).
- P7 heads `A2　Meteoren`, `B2　Marathon` (were too wide); B1 para tail trimmed (P7-b1 1543 ≤ 1560).
- P8 key notes shortened (27 two-line keys compressed, facts unchanged); keys flow
  ends y=2301 (simulator predicted 2300.7).
- P2 `En jij?` grey para shortened (was covering the weather box; occlusion 0 after).
- P4 `En jij?` grey para shortened (was spilling 14.8 px past the box bottom; spill 0 after).

## Gates (final build, 2026-12-07)

| Gate | Result |
|---|---|
| `run.py` | rc=0, TOTAL 150 (A2 44 / B1 74 / B2 32; pages 10/18/18/18/18/18/12/38; 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1); 0 overflow / head-too-wide warnings |
| `checks.py` | PASS (8 quotes exactly 2×, SIMP_ONLY_HITS [], chart dots P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`) |
| `freeze.py baseline` | 8/8 SVGs byte-identical (final build) |
| `p8.py extract` | 150/150 |
| `p8.py compare` (vs core P8) | CLEAN, keydiff=[] |
| `occlusion_audit.py` | 0 flags |
| `boxtitle_check.py` | 49 titles, 829 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal |
| `spill_sweep.py` | 0 SPILL, 170 OBSERVE (adjudicated non-spill; the `zin te maken.` ABOVE candidate sits inside its own sentence-frame box, which ends at 1198.1) |
| `freeze.py diff --strict-cjk` | only furniture CJK added (荷/蘭/語); 590 added Latin strings = the Dutch translation |

## Delivered files

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-zh-tw-nl.pdf` (print) | 11701299 | `7002e8aa6fb76bea07b07dedda7349cfc7b249a0195201eff2950f0a974d4a10` |
| `Lucerna-VOL8-zh-tw-nl-web.pdf` (web, text layer) | 2113353 | `8372dbf2d7f0de002d29c2d4ceab882d2ab367fc56956358f5faf07d1028f355` |
| `2026-w51-zh-tw-nl.text.md` | 55780 | `7c0754c46f62c4e1c4f614d21bb5dbc0f8054c2c81482c3241b0628b7c55c835` |

Both PDFs: 8 pages, 1462.5×2025 pt. Web PDF text layer 51,036 bytes (pdftotext
extracts 51,036 chars; print PDF 51,035). Font minima per page (both PDFs):
[12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt; 0 spans below 9.75 pt.
SVG hashes (sha256, first 16): p1 `9ae9baa07f03149e`, p2 `3c0c13744fdea872`,
p3 `3d59c9705d775ba3`, p4 `067ef868cf69d34d`, p5 `820840bb3ab9f4ee`,
p6 `ce45e6f01a6b1dc4`, p7 `5fe620df67658835`, p8 `45bf7322a54d56fc`.

## Open items

- P2 weather-box TO-FILL (daily temperatures 14–20 Dec) — to be filled when the CWA
  1-week forecast is published (~Dec 13), per the core's fill round; not a defect.
- Nothing else open. No commit, no push made by this agent.
