# Independent proofread, round 2 — 2026-w51-ja-en

Fresh independent proofread (round 2) of the Japanese-target, English-reader
edition. Read on the rendered product (cards + PDFs + SVGs), from a scratch
copy; the builder's claims were re-verified, not assumed. Work done
2026-12-07 ~21:00–22:30 UTC. Scratch:
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ja-en-r2-dec07/`.
No git commands run; no edition files modified except this report.

## 0. Claimed SHAs — verified on disk first: 4/4 match

| File | Bytes | SHA-256 | Claim |
|---|---|---|---|
| print `Lucerna-VOL8-JA-EN.pdf` | 14,897,098 | `caa392b6…08bb3` | match |
| web `Lucerna-VOL8-JA-EN-web.pdf` | 2,376,638 | `a4dc0154…eb28b5` | match |
| text `2026-w51-ja-en.text.md` | 53,449 | `f3d0e491…19ef9` | match |
| `ABSTRACT.txt` | 274 | `dcf07402…b4e68` | match |

Full hashes in the KIT §3 table; all four reproduced byte-for-byte above.

## 1. Recovery verification (20:29 UTC wipe) — holds

- Re-ran `run.py` in my scratch copy (one process): **TOTAL 150**
  (A2 48 / B1 75 / B2 27; per page 10/18/18/18/18/18/12/38),
  **0 `FLOW OVERFLOW`, 0 `HEAD TOO WIDE`, 0 `BOX TITLE TOO WIDE`**.
- All 8 regenerated SVGs are **byte-identical to `svg-hashes-build4.txt`
  AND to the shipped SVGs** (same 8 hashes) — the on-disk SVGs are the
  build-4 products. A second re-run (registry dump) reproduced the same
  8 hashes again: the build is deterministic.
- Print PDF SHA matches the build-4 value exactly (`caa392b6…`).
- Web PDF is 19 B smaller than the wiped build-4 file
  (`e4ce63b3…`, 2,376,657 B) as claimed; its text layer re-verified
  byte-identical to print: `pdftotext` plain **and** `-layout` outputs
  both byte-identical, **51,331 B each**. Web PDF 2,376,638 B < 7 MB.
  Both PDFs: 8 pages, 1462.5×2025 pt.
- Core integrity: core print PDF on disk matches KIT §0
  (`c7eda452…`, 15,070,745 B); core web PDF matches (`0c9ccfb5…`).
  `freeze.py baseline` on core-ja: **8/8 SVGs byte-identical**, core
  untouched afterwards.
- Wipe vector neutralized (confirmed, not re-run): ja-de copy gone;
  ja-it copy renamed to
  `apply_fanout_ja_en.py.DISABLED-WIPES-JA-EN-DO-NOT-RUN`. No
  `apply_fanout_ja_en.py` copy was executed in this round.

## 2. Builder's 4 fixes — each verified on the rendered product

1. **P8 answer notes (Fix 1):** `flow[P8-keys]` ends **2444/2540** in my
   re-run (was 2569). All 12 shortened notes present in the P8 answers
   (#21, #22, #59, #87, #93, #98, #111, #114, #115, #116, #118, #119),
   each one line. Zero overflow warnings.
2. **P7 teaser (Fix 2):** P7 col 3 ends **1793.94**, teaser ends
   **2553.94** — exactly the core values. Visually confirmed on the P7
   card: the VOL.9 teaser band ends well clear of the footer line.
3. **P1 word-of-week para (Fix 3):** one line at **y=1870.4**
   ("興行収入 = box-office takings, ticket sales."), clean gap above
   the section rule. Occlusion audit: 0 flags (see §4).
4. **P7 golden phrases 7–8 (Fix 4):** both read **"(p. 7)"** in the SVG
   and on the P7 card ("The Bank of Japan meets on 17 and 18 December.
   (p. 7)", "Meteors stream from the direction of Gemini. (p. 7)");
   **zero `第7面` / zero `第N面` left on P7**. Phrases 1–6 read
   "(p. 1)"–"(p. 5)" as before. (Phrase 7's "(p. 7)" is correct: the
   sentence is quoted from the P7 B2 vocabulary section, not the P6
   article.)
- P8 band subtitle "第8面　週の大きなテスト + 全ての答え" stays in
  Japanese — agreed, not a defect: Japanese target-language furniture,
  same as W50 ja-en.
- P1-geminids ends 2298 vs bottom 2290 (8 px over) and P6-ex ends
  2574/2580 — both **identical in the core** (verified in my re-run
  logs); inherited, not defects. Quiz hline at 2346 leaves 48 px
  clearance.

## 3. P8 last key baseline — TRUE value 2514.9 (KIT figure corrected)

Measured two independent ways, agreeing to 0.1 px:

- SVG `<text y>`: last non-footer texts at **y=2514.9** (#38 "1326 —
  13.26 million people saw the Chiikawa film" and #115 "Bank of Japan
  meeting starts 17 December (Thursday)"); footer at y=2624.0.
- Print-PDF span origins (×4/3 to card px): last answer spans at
  **card-y 2514.9**, footer at 2624.0.

**2514.9 < 2560 guide, 45.1 px margin. Pass.** Correction to the KIT:
the KIT's "2518.4" is the line-bbox bottom (baseline + ~3.5 px
descender depth), not the baseline — the exact measure this task
warned against. The conclusion (inside 2560) is unchanged; the number
in the KIT should read 2514.9. P8 answer-zone min font size 9.98 pt
(≥9.75 pt gate).

## 4. D2/D3 junction scan — re-run, corrected numbers, visually cleared

Re-ran the builder's `junction_scan.py` on the shipped SVGs:

- Junctions found: **1914** (KIT says 1922 — small count difference,
  script-version wording; immaterial).
- **trail=True (D2 class): 192 — exact match with the claim.**
- Tightest D2 junction: P8 y=1841.2, "he state is called" → "給付金":
  **raqm 4.3 px, mid 2.8 px**. The KIT's "minimum predicted mid-gap
  4.3 px" mislabels the raqm value as the mid; the mid (mean of the
  two models) is 2.8 px. Either way it is a clearly visible word space
  on the card (crop-verified, §4 below).
- **0 COLLAPSED** — the claimed "zero collapsed" holds.
- Correction to the KIT's "zero AT-RISK": under the script's own
  threshold (mid < 3.0), **18 of the 192 trail=True junctions** and
  558 junctions overall flag AT-RISK, and 57 flag TOUCHING (mid < 0,
  all trail=False). These are **model artifacts, not real collisions**:
  in every case the raqm prediction is positive (≥0.1 px) while the
  BASIC-layout model diverges sharply (e.g. raqm 0.8 vs mid −5.7) —
  the BASIC model mis-measures advances the raqm-anchored typesetter
  placed. The canonical true-ink audit (`occlusion_audit.py`,
  TEXTX class) finds **0 flags**, and the six tightest junctions were
  all visually verified clean on the rendered cards:
  - P8 y=1841.2 "called 給付金" — clear space.
  - P8 y=1302.0 "with every answer ✓" — clear space before ✓.
  - P7 y=1292.5 "（8面の作文）" — clear gap; the "8" is the frozen
    "8面の作文" page reference.
  - P1 y=1166.6 "viewers　上" — full ideographic space visible.
  - P5 y=1771.5 "___ 時に始まります" — blank with clear gap.
  - P1 y=1012.4 "ドラマ『VIVANT』" — clear spacing.
- No port needed: the W51 core-ja svglib has no D2 fix, and no
  junction on any page shows touching ink on the rendered cards.

## 5. Full gate re-run (SOP §8, all fresh, this round)

| Gate | Result |
|---|---|
| run.py TOTAL 150, 0 warnings | PASS (see §1) |
| freeze baseline (core) | 8/8 byte-identical, core untouched |
| freeze diff vs core, `--strict-cjk` | exit 1 as expected; **adjudicated**: net added CJK = 22, all citations/spaces (see below) |
| p8.py extract | **150/150** |
| p8.py compare vs core (`--total 150`) | **CLEAN, keydiff [137, 138, 139, 140]** — the expected E-section baseline |
| single-letter key distribution | 64 (A24 / B23 / C17) |
| occlusion_audit.py (+ `--core`) | core 0 flags; **NEW vs core 0** |
| spill_sweep.py | **0 SPILL** (35 boxes, 112 candidates) |
| boxtitle_check.py | **0 DEFECT** (41 titles, 477 body lines) |
| ja-core-checks.py | PASS (8 golden phrases ×1 each, kinsoku []) |
| ja-core-bandscan.py | PASS (collisions ok ok; chart labels 『VIVANT』 ink end 221.08 / 『鬼滅の刃』無限城編 308.0 vs bar start 338) |
| style_check.py (§1.1) | 141 badges, 0 mismatches; P8 min font 9.98 pt; off-palette fills identical to core (chart colours) |
| print vs web pdftotext | plain + layout byte-identical, 51,331 B each |
| ABSTRACT.txt | English, 1 line, practice framing, 0 ASCII double quotes, 274 B |

Freeze-diff adjudication (recomputed independently at character level
from both SVG trees — same 22 chars): P1 U+3000×1 + 興×1 + 収×1
("興行収入" quoted in the English word-of-week para; core had
simplified 兴行收入); P2–P6 U+3000×1–2 each (ideographic spaces in
furniture); P7 U+3000×1 + 週×1 (「来週」 quoted in an English note);
P8 11 chars (物価の上振れリスク / 給付金 / 減税 / 言語化 quoted
inside English P8 notes + U+3000). **No new target-language content.**
Latin added 422 = the English explanation layer (expected).

## 6. Three-way key check — all 150 verified

- **Registry vs core:** page/level identical for all 150; keys differ
  only at 137–140 (E-section translation stems, expected) and #150
  (open-task marker "(open task — model text below)" vs core
  "（开放题，范文如下）" — explanation-layer translation, expected).
- **Registry vs printed P8 keys:** identical except #150, where the
  printed key is "✓" in **both** core and edition (the open-task
  marker is printed as ✓ by the core's own format — inherited, not a
  defect).
- **Key-in-article:** all 81 word/number keys found in their article
  pages; 64 single-letter option keys by construction (distribution
  A24/B23/C17); E-keys 137–140 match the P7 quote translations; #150
  model text is **166 characters** (counted from the P8 SVG text —
  matches the "166 characters" label and the run-log "model chars:
  166"). **0 missing.**
- Matching-note trailing letters ("25. c — 給付金 = money from the
  state c") are the core's own format — the core registry notes end
  with the same echoed letter ("給付金＝从国家领取的钱 c"); the
  edition translates the meaning faithfully.

## 7. Content read — full .text.md (3833 lines) + all 8 cards

Read every page's text and viewed every card at full-page scale, plus
zoomed crops of the tight spots (§4). Findings: none. Spot-checks:

- **P1:** masthead VOL.8 第8号, 14–20 December 2026; lead VIVANT
  ¥5.8B; Geminids; word-of-week one-line para; quiz 7–10 with keys
  matching the article (7:A 4 Dec, 8:B ¥5.8B, 9:C 14th night, 10:A
  14 Dec). Photo caption + CC0 credit present.
- **P2:** year-end money/lottery; exercises 11–28 keys consistent
  with the article. Japanese domestic politics (LDP–Ishin coalition
  agreement, cash-payment debate) is target-country domestic politics
  — allowed by the editorial red line.
- **P3:** kanji/Kōhaku; calendar 14 Mon / 17 Thu / 18 Fri / 19 Sat /
  20 Sun / 23 Wed; both TO-FILL bridges boxed; exercises 29–46
  consistent (31: 42 acts incl. special — see §8).
- **P4:** ekiden/J1/table tennis; TO-FILL boxed; exercises 47–64
  consistent (61:× 19th, 62:○ 5 legs, 63:○ 4 straight, 64:× lost).
- **P5:** M-1; TO-FILL boxed; exercises 65–82 consistent; ex. 71 key
  "18" unchanged.
- **P6:** BOJ/film records; chart bars proportional (58 vs 55.2),
  labels clear; TO-FILL boxed; exercises 83–100 consistent
  (90: 2.8 = 58−55.2 ✓; 98:× rate rise undecided ✓).
- **P7:** error clinic pedagogy correct (future tense with 来週,
  て-form joins, い-adjective て-form, ので reason); frame; readers'
  corner with the shortened 3-line English note + disclosure; golden
  phrases 1–8 with correct "(p. N)" refs; teaser clear of footer.
- **P8:** all 150 answers with English notes; E-section keys match
  the P7 quotes; last keys end at 2514.9 (§3); Tokyo Tower photo +
  caption present.
- **English layer:** no spelling/grammar errors found; glosses match
  the Japanese they explain; every glossed word appears in the text.
- **TO-FILL: 5 slots** (P3×2 kanji winner + Kōhaku songs, P4 ekiden
  winners, P5 M-1 winner, P6 BOJ decision) — all boxed, none filled,
  none invented.
- **No international politics** (no Ukraine/geopolitics/election
  content); **no internal labels** on reader-facing pages (no
  "2026-w51", "ja-en", week numbers, or Chinese explanation strings
  in SVGs or text; "VOL.8"/"VOL.9" are printed masthead/next-issue
  furniture).

## 8. Facts re-checked against new sources

- **Dates/weekdays** (`date -d`, Asia/Tokyo): 14 Mon, 16 Wed, 17 Thu,
  18 Fri, 19 Sat, 20 Sun, 23 Wed, 24 Thu, 31 Thu, 4 Dec Fri, 9 Dec
  Wed, 12 Dec Sat, 1 Dec Tue, 3 Dec Thu, 13 Dec Sun, 30 Nov Mon,
  6 Dec Sun, 24 Jul 2026 Fri, 19 Mar 2027 Fri, 9 Jan 2027 Sat —
  **all as printed**.
- **VIVANT** (Kyodo/Toho via search, 7 Dec 2026): opened 4 Dec, 443
  screens (65 IMAX), ¥1.9B day one (1.18M admissions), **¥5.8B /
  3.58M in 3 days**, all-time records, beat Demon Slayer's ¥5.52B
  3-day — matches the paper exactly.
- **Geminids** (NAOJ 2026 guide): peak ~23:00 JST Mon 14 Dec,
  moonset ~21:00, 35–40/hr after moonset, ~60/hr 00:00–02:00 on the
  15th — matches the paper exactly.
- **BOJ** (Kyodo, 6 Dec): BOJ told the government it plans to raise
  1.25%→1.5% at the 17–18 Dec meeting; third hike of 2026; ~31-year
  high; first year with three hikes in 37 years; Ueda Nagoya speech
  30 Nov; oil + weak yen behind it; decision **not yet final** —
  matches the paper, including ex. 98 (×, undecided).
- **Chiikawa** (Oricon, 7 Dec): opened 24 Jul, **¥19.36B / 13.26M in
  136 days**, 4th in weekend attendance 4–6 Dec, 12th all-time,
  "nearly five months" — matches the paper exactly.
- **M-1** (ORICON/TV Asahi via search): record **12,663 entries**,
  semi-final 3 Dec, final Sun 20 Dec 18:30, revival round 15:00,
  9 finalists (same nine names as printed), first-timers Einstein /
  Kuzen Meteo / Shinmi, ¥10M prize — all match.
- **Kōhaku** (NHK, 13 Nov): 77th, 31 Dec 19:20–23:45, hosts Ashida /
  Sakai / Ninomiya / Suzuki, **41 acts (20 red + 21 white) + 1
  Special Project (Inaba, "Touch") = 42** — matches the paper and
  ex. 31's key (A, 42). Seven first-timers as printed.
- **りくりゅう** (AP/NBC, Feb 2026): Miura/Kihara won Japan's first
  Olympic pairs gold at Milan-Cortina — matches the P7 buzzword item.

## 9. Observations (non-blocking; NOT issues)

1. **KIT wording corrections** (product unaffected): P8 last baseline
   is 2514.9, not 2518.4 (§3); junction-scan "mid-gap 4.3 px" is the
   raqm value (mid is 2.8 px) and "zero AT-RISK" holds only for the
   COLLAPSED signature, not the script's mid<3.0 flag (§4). The
   substantive gates all pass; only the KIT's numbers need the
   corrected values.
2. **Chiikawa Kōhaku special stage (announced 4 Dec)** is not in the
   paper: NHK announced it after the core's 13 Nov lineup basis, as a
   separate special stage alongside Inaba's Special Project act. The
   printed "42 acts" count follows NHK's 13 Nov announcement and
   remains accurate as stated; adding the Dec 4 item would be a core
   editorial change, not a fan-out fix.
3. **P1 photo** is a grand theatre/opera-house auditorium captioned
   "映画館の客席" (cinema seats) — the core's image choice, carried
   over unchanged; acceptable as a generic theatre interior.
4. **P3** breaks "アナウンサー" across two columns ("アナ" /
   "ウンサーです。") — the core's flow behaviour, identical in the
   core; kinsoku scan is clean.

## 10. ABSTRACT.txt

"Lucerna Japanese Weekly VOL.8: learn Japanese at A2–B2 with 150
exercises — the VIVANT box-office record, the Geminids meteor shower,
the Bank of Japan rate decision, kanji of the year, the M-1 final, the
high-school ekiden, Kōhaku, and year-end money and the lottery."
English, single line, practice framing ("learn Japanese at A2–B2
with 150 exercises"), real topics named, no ASCII double quotes.

**Verdict: FINAL — 0 issues.**
