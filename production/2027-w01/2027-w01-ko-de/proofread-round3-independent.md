FINAL — zero findings in this full round; all 7 round-2 German-layer defects verified fixed.

# Independent proofread round 3 — 2027-w01-ko-de (VOL.11), 2026-12-28

Scope: full read of rendered text (text.md + P8 answer layer from PDF),
all 150 stems/keys recomputed against articles/chart, 8 cards viewed,
facts re-checked against fresh web sources, weekdays via
`TZ='Asia/Seoul' date -d`, TO-FILL vs KIT, mechanical gates re-run by me
(scratch copy with OUT redirected; see incident note). Q137–139 German
keys and Q140 DE→KO treated as adjudicated-legitimate per coordinator,
not defects. Nothing published, no git.

## Round-2 seven fixes — verified item by item (printed text + P8 layer)

1. 절기 gloss now `Solarterm (einer der 24 Sonnenabschnitte)` (P2);
   Q25/Q142 notes `소한=Solarterm am 5. Jan. abends`. Old
   `Sonnenzeitpunkt`: 0 hits in text.md and pdftotext.
2. 전망 gloss now `Wettervorhersage / Prognose` (P2). Old `Aussicht`: 0.
3. P5 preview now `der vereinfachte Steuerjahresausgleich-Dienst`;
   Q78/Q90 `Vereinfachter Steuerjahresausgleich ab 15. Jan.`, Q95
   `… 15. Jan.` — unified with P6 `연말정산 Steuerjahresausgleich`.
   Old `Steuerdienst`/`Vereinfachter Dienst`: 0.
4. Q75 note now `Ergebnisbekanntgabe bis 5. Feb.` Old `Zusagen`: 0.
5. Q80 note now `Subjekt + je nach Person + Verb`. Old `Bereich`: 0.
6. P7 note now `Muster: -기 전에 heißt „bevor“; die Haupthandlung
   geschieht zuerst.` — complete and correct vs examples.
7. P7 disclosure now `…; die Zusage gilt weiter für VOL.12.` — subject
   is the promise, matching Korean core.

No other findings: Korean core text, headlines, stems, captions/credits,
TO-FILL wording unchanged from FINAL core; German furniture, band/box
glosses, And-you prompts, P7 quote translations (8/8 verbatim Korean,
German faithful), remaining glosses and answer notes correct; ABSTRACT
single-line German, no ASCII double quotes, facts match issue.

## 150 answers

All 150 keys recomputed from stems/articles/chart and correct, numbering
1–150 continuous (P1 10, P2–P6 18 each, P7 12, P8 38; A2 50/B1 73/B2 27;
model 154 chars excl. spaces, within printed 150–200). Arithmetic:
weather 40+40+20=100; 22 = 11+11; car-tax Jan 5%×334/365 ≈ 4.58%,
chart 3.77/2.50/1.25, Jan−Mar 0.81 points, 519,740−495,950 = 23,790.

## Facts / dates (fresh check, not KIT)

Weekdays `date -d` Asia/Seoul: Jan 3 Sun, 4 Mon, 5 Tue, 6 Wed, 7 Thu,
8 Fri, 9 Sat, 10 Sun, 15 Fri, 16 Sat, 19 Tue, 20 Wed, 24 Sun, 31 Sun,
Feb 1 Mon, 5 Fri, 6 Sat, 7 Sun, 9 Tue — all as printed. Fresh web checks
agree with print: 41st Golden Disc Jan 9–10 Hanoi VEC outdoor stage,
20:00 KST/18:00 Hanoi, hosts Sung Si-kyung/Moon Ga-young, 22 acts
11+11 (ZEROBASEONE/CORTIS day 1; IVE/Hwasa/Jay Park day 2), popularity
vote closed Jan 3 23:30; Sohan Jan 5 23:10, Daehan Jan 20 (KASI
calendar data); Hongcheon Jan 8–24 / Pyeongchang Jan 8–Feb 9 (moved
from Jan 1, river not frozen) / Hwacheon Jan 9–31, Hwacheon ice fishing
25,000 won with 15,000 voucher, Hongcheon 20,000; Samsung First Look
Jan 4 19:00 PT = Jan 5 12:00 KST at Wynn, LG World Premiere Jan 5
08:00 PT = Jan 6 01:00 KST with bipedal CLOiD announced, CES Jan 6–9
local. W53 promise (reader letter / best P8) disclosed on P3+P7 and
carried to VOL.12 as required.

## TO-FILL

11 printed markers = 10 KIT items, dates/wording match KIT list exactly
(P2 Inje 01-04, P5 Samsung 01-05, P5 LG 01-06, P2 forecast 01-08,
P3 broadcast + stage order 01-09, P2+P6 Seollal tickets 01-10,
P3 winners 01-10, P4 KBL 01-10, P4 V-League 01-10).

## Visual (8 cards)

All 8 viewed: no overflow, overlap, truncation, footer intrusion, or
wrong image; 6 PD/CC0 images with Korean captions + credits matching
assets/CREDITS.md; chart bars/labels match printed rates (4.58/3.77/
2.5/1.25); TO-FILL markers sit in flow. D2 boundaries intact ((DDP)의,
KBL 경기, V리그, CES 2027, 25,000원).

## Mechanical gates (re-run by me)

- Scratch-copy `run.py` (OUT redirected to scratch svg-out): rc 0,
  TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / warnings; rebuilt
  P2–P8 SVGs byte-identical to shipped. P1 rebuild differs only in
  drop-cap metric (shipped font-size 183 vs rebuild 185, 31 elements
  x-shifted 1.3px; all 1,170 text nodes identical) — environment font
  metric, not a shipped-product defect; shipped P1 card/PDF clean.
- Incident disclosure: my first scratch run had not yet redirected the
  absolute OUT in content*.py and wrote rebuilt SVGs into the edition
  svg/ dir; I immediately restored all 8 shipped SVGs byte-identical
  from the pre-run scratch copy (cmp-verified) and re-ran with OUT
  redirected. Four SHA below re-verified after restoration; no other
  edition file touched.
- `occlusion_audit.py` (selftest fired): 0 flags, NEW vs core 0.
- `boxtitle_check.py`: 97 titles, 1076 body lines, 0 DEFECT/0 OBSERVE.
- `spill_sweep.py`: 53 boxes, 0 SPILL (400 OBSERVE, non-spill).
- `p8.py extract`: noted 150/150; `compare`: CLEAN, missing=[],
  extra=0, keydiff=[137,138,139] (adjudicated translation keys).
- `freeze.py diff`: added CJK = 5 (P7 날/에/기/팀/전 quoted in German
  notes, legitimate), added Latin strings 481 (German layer).
- `check_core.py` / `check_gloss.py` (scratch copy): gloss fails 0,
  P7 quotes 8/8 verbatim, orphan 0.
- pdftotext print = web byte-identical, 51,278 B (>0), both 8 pages
  1462.5×2025 pt. pdffonts print+web: Newsreader, Noto Serif/Sans
  CJK KR, UnifrakturMaguntia only — KR face, no SC.
- Text layer: 0 Han ideographs, 0 U+FFFD.

## Four SHA (recomputed, match dispatch/KIT)

- text 40,482 B `c6063ef428396032970b85b01bfeeeba5d120859b9ed267feb7606b9e3214c97`
- print 531,136 B `7abec8aa758862ec8b73555e32e02a905e401c4acb761eda19a6e1e60f250c39`
- web 1,210,901 B `2225b6aee275aeecafc7af6123a080fd6967cd0e32edbbc39d38fdd72d829f28`
- ABSTRACT 547 B `2268d9dc55e5ca9c5f23feaebd96af6cbee880d2c533c14a84901e504fedd129`

Verdict FINAL: one full independent round, zero findings (SOP §8).
