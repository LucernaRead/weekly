# Independent proofread — round 6 (build 9) — 2026-w51-zh-tw-nl

Proofreader: independent (did not build or fix this edition). Date: 2026-12-08.
Edition: `production/2026-w51/2026-w51-zh-tw-nl`, build 9.
Scope: build 9 applies the two core build-9 fixes (Hi-Life on-sale date, spoonbill
fraction) to build 8. 冬至 was fixed in build 8 and is re-verified here as intact.
All gates below were re-run by me from scratch in
`hidden_files/w51/scratch-proof-zh-tw-nl-r6-dec08/` (never re-using the builder's logs
as evidence). Fix nothing; no commit/push/lint/Discord.

## (0) Verified SHAs (re-computed from disk 2026-12-08; all match the KIT claims exactly)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-zh-tw-nl.pdf` (print) | 11,703,776 | `989c37d68b719db4c37cea9d2cf0d537ec16811bfba1cb589061a7f18b0a6e46` |
| `Lucerna-VOL8-zh-tw-nl-web.pdf` (web) | 2,116,525 | `54b49e3cb1f78c76aad80f77af501c60fa3550dc2a5c9929ef55734fc9915c49` |
| `2026-w51-zh-tw-nl.text.md` | 55,824 | `be5d3813781275b6252d82338a27a832c7471dacfaef3ed39a7606e99f7e3bfe` |
| `ABSTRACT.txt` | 341 | `084c0e87b0305708a253895835fcaa331ae24e49ac65cb321619bbf261e7ef3f` (unchanged) |

SVG hashes vs KIT §5 (build 9, first 16) — all 8 match:
p1 `9ae9baa07f03149e…`, p2 `3c0c13744fdea872…`, p3 `020d8b8bdf0b6c73…`,
p4 `067ef868cf69d34d…`, p5 `4c076aee0b42701e…`, p6 `137ceca9b804e0b1…`,
p7 `d464ce9cf82fa56a…`, p8 `28ce6c484d7e7020…`.
Only p5/p6/p8 changed vs build 8: p1–p4/p7 are byte-identical to the build-8
hashes recorded in `proofread-round5-independent.md` and to the build-8 SVGs
preserved in `scratch-proof-zh-tw-nl-r5-dec08/scratch/svg/`
(p5 was `8531b374e7c40484…`, p6 `cfab0d2b4ec60677…`, p8 `be587f99260ae515…`).
Card PNG hashes: p1 `dbf02348…`, p2 `a35106ca…`, p3 `6bf1891b…`, p4 `9ecdaa63…`,
p5 `421ba02e…`, p6 `8e6497ce…`, p7 `b910d009…`, p8 `523b2e26…` — p1–p4/p7
identical to round 5, p5/p6/p8 changed as expected.

## (1) Fix 1 — Hi-Life on-sale date (12月1日, not 12月9日)

Verified in source + text.md + both PDF text layers (flat counts, `tr -d '\n'`):

- `content56.py:32` para: 「萊爾富2027羊年福袋12月1日開賣，一袋249元、限量10萬袋。」
- `content56.py:34` gloss: "De 2027-gelukszakjes van 萊爾富 zijn sinds 1 december te koop: 249 dollar per zakje, beperkt tot 100.000 stuks."
- `content56.py:123` fiche: 「開賣：12月1日，一袋249元」.
- `12月9日開賣`: 0× in sources, text.md, print PDF text, web PDF text.
- `12月1日開賣`: 1× in text.md and in each PDF text layer (the para; the fiche
  reads 「開賣：12月1日」).
- Registration and draw untouched: `content56.py:33` 「序號登錄12月9日到2027年2月17日，
  2027年2月19日開獎。」; gloss "de trekking is op 19 februari 2027";
  fiche 「開獎：2027年2月19日」; P8 key 76 "2月19日 — De trekking van de
  gelukszakjes is op 19 februari 2027." Print/web text: "12月9日到2027年2月17日" 1×,
  "19 februari 2027" 3× (gloss, fiche Dutch line, P8 key 76) in both PDFs.
- Rendered P5 card viewed: para, gloss, and Lucky-bag file all read 12月1日 /
  1 december; registration/draw lines read as above. No layout shift.

Fresh check (2026-12-08 sources, not taken on trust):
applealmond (updated 11h ago) and 工商時報 agree: 249元羊年福袋 12月1日開賣,
限量10萬袋; 百元發財卡/3C福袋 12月9日登場; 序號登錄 2026/12/9 00:00–2027/2/17 23:59;
大獎開獎 2027/2/19 15:00; 頭獎台積電股票1張 (1,000股) 2名, 約231萬元;
台積電10股 300名. Edition matches every token. The build-8 "12月9日開賣" was
the 發財卡 date conflated onto the 福袋; build 9 is correct.

## (2) Fix 2 — Spoonbill fraction (四分之一, not 三分之一)

All 6 locations verified in source + text.md + registry + rendered cards + both
PDF text layers:

1. `content56.py:147` para: 「全球約四分之一的黑面琵鷺選擇在台南過冬。」
2. `content56.py:149` gloss: "Ongeveer een kwart van alle kleine lepelaars ter wereld overwintert in Tainan; …"
3. `content56.py:190` P6 B2 單選 (ex. 90): key `"B"` → `"C"`, note
   "Een kwart overwintert in Tainan." Options unchanged
   (A. 二分之一 / B. 三分之一 / C. 四分之一).
4. `content56.py:210` P6 B2 完成句子 (ex. 97): key `"四分之一"`, note
   "Een kwart overwintert in Tainan."
5. `content56.py:231` fiche: 「黑琵：全球約四分之一在台南過冬」.
6. `content8.py:49` P8 B2 單選 (ex. 128): key `"B"` → `"C"`, note
   "Een kwart overwintert in Tainan." Options unchanged.

Counts (flat, `tr -d '\n'`): text.md — 「四分之一」 5×, 「三分之一」 exactly 2×
(the two MCQ distractor options, `content56.py:191` and `content8.py:50`);
print PDF text — 5× / 2×; web PDF text — 5× / 2×. "Een kwart" 3× in each PDF
(keys 90/97/128) + "een kwart" 1× (gloss); "een derde" 0× everywhere.
P8 card viewed: key 90 "90. C — Een kwart overwintert in Tainan.",
key 97 "97. 四分之一 — Een kwart overwintert in Tainan.",
key 128 "128. C — Een kwart overwintert in Tainan."
P6 card viewed: para, gloss, fiche, and ex. 90 stem all read 四分之一 / een kwart.
"Kleine lepelaars" wording kept: band header `content56.py:138`
("Pagina 6 … Kleine lepelaars …"), gloss "kleine lepelaars", keys 91/98 notes
"dé plek voor kleine lepelaars". "Zwarte lepelaars" / "zwarte lepelaars" /
"zwartmaskerlepelaars" / "zwartkopplepelaars": 0× in all sources, SVGs, text.md,
and both PDF text layers (the only "zwarte" in the edition is "zwarte thee",
black tea, in the bubble-tea note — correct Dutch, unrelated).

Fresh check (2026-12-08 sources): HKBWS, 2026 International Black-faced
Spoonbill Census, released 20 Mar 2026
(https://cms.hkbws.org.hk/cms/en/hkbws/work/endangered-species/bfs-en/bfs-census-en-2026):
global total 7,746 (record high, +9.4%), Taiwan 4,719 (60.9%), census Jan 9–11,
2026. Tainan 2,034 per the Wild Bird Federation Taiwan 2026 census, corroborated
by 3doorhotel and detouredit. Arithmetic: 2,034 ÷ 7,746 = 26.26% ≈ 四分之一.
The competing 三分之一 figure comes from the Tainan City Government Oct 2026
保育季 article, which cites the *2025* census (Tainan 2,439 / global 7,081 =
34.44%) — superseded 8+ months before this edition was built. Build 9 uses the
2026 census; it is correct. (Note for the record: the stale 2025 figure is still
what a casual search surfaces first, because the city article is recent; the
census year is what decides it.)

## (3) 冬至 intact (build-8 fix, re-verified)

- `content7.py:148` (P7 next-week box): 「下週：冬至12月22日、平安夜8年最大滿月12月24日、HBL複賽後續，還有你們的來信和第8版最佳作文。下週見！」
- Flat counts: 「冬至12月22日」 1× in text.md, 1× print PDF text, 1× web PDF
  text; 「12月21日」 0× everywhere; 「平安夜」 1× and 「12月24日」 1× in each
  PDF text layer.
- WTT (different correct fact) untouched: `content34.py:160`
  「WTT香港總決賽12月9日到13日在啟德體藝館，是賽季收官戰。決賽日是12月13日。」
  P8 key 52 "WTT-finale Hongkong: 9–13 dec, Kai Tak Arena." and key 58
  "De finale-dag van het WTT is 13 december." Both consistent with `content34.py:160`.
- Fresh check: 冬至 2026 is 12月22日 (Tuesday), solar term at 04:50 Taiwan time
  (Wikipedia 冬至; timejones December solstice Tue 22 Dec 2026 04:50 +08:00);
  平安夜 12月24日 is the biggest full moon since 2018 (Taipei Planetarium via
  青年日報/travel.taipei: moon at "望" 09:28, ~356,738 km). Edition matches.

## (4) Gates re-run by me from scratch (logs in scratch dir)

| Gate | Result (my run) |
|---|---|
| `run.py` | rc=0, TOTAL 150 (A2 44 / B1 74 / B2 32; by page 1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38; 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1); 0 `FLOW OVERFLOW` / `HEAD TOO WIDE`. Flow ends inside bottoms: P3-main y=2357, P7-b1 1543 (≤1560), P8-keys y=2301 (≤2560). |
| `checks.py` | PASS (8 quotes exactly 2× each; SIMP_ONLY_HITS []; p4 dots [188.0, 483.88, 1075.62, 1371.5]; p6 dots [188.0, 385.25, 582.5, 977.0, 1371.5]). |
| `freeze.py baseline` | 8/8 SVGs byte-identical (reproduction from sources). |
| `freeze.py diff` vs build-8 SVGs | p5 +3/−3, p6 +3/−3, p8 +4/−4, p1–p4/p7 +0/−0 — exactly as expected. Changed strings are only the two fixes: p5 `"9"`→`"1"` ×2 + gloss "9 december"→"1 december"; p6 gloss "een derde"→"een kwart" + para/fiche "三分之一"→"四分之一"; p8 keys 90/128 "Een derde…"→"Een kwart…". Note: the diff was run with `--strict-cjk`, which exits rc=1 solely because the intended core fix adds CJK 「四」 ×3 (p6 ×2, p8 ×1) — a target-language correction from the core, not a fan-out invention. Not a defect. |
| `p8.py extract` | 150/150 noted (parse: lines). |
| `p8.py compare` vs core P8 | CLEAN: `missing=[] extra_count=0 uncertain=[] keydiff=[]`. |
| `occlusion_audit.py` | 0 flags (selftest OK). |
| `boxtitle_check.py` | 49 titles, 828 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal. |
| `spill_sweep.py` | 42 boxes, 168 candidates, 0 SPILL, 168 OBSERVE. |
| D2 scan v2 (print + web) | 1,357 junctions each, 0 SPACE verdicts (NOSPACE 797 / UNMATCHED 560), print==web junction sets identical. Build-8 → build-9 D2 diff is exactly the Hi-Life date-token substitutions (11 junctions: "9"→"1" in the P5 para and fiche, same verdicts and gaps); the spoonbill change is Latin-only and produces no junction change. Junctions adjudicated by true ink gaps: every junction has gap 0.0–1.28 pt (normal CJK adjacency); the changed P5 strings were also visually confirmed on the card (normal spacing, no missing/extra space). |
| P8 last baseline (measured from PDF span origins, never the flow cursor) | Last key baseline y=1907.0 pt (key 38, "38. 20 — 劉德華…"); footer baseline y=1968.0 pt; gap 61.0 pt. Confirms the builder's measurement exactly. |
| Print vs web PDF text | `pdftotext -layout`: 109,645 B each; byte-differs on line 7 only (known masthead spacing artifact: `Lucerna   VOL.8` vs `Lucerna  VOL.8`); whitespace-normalised comparison identical. Plain text: 51,089 vs 51,090 B, differs by one blank line only. All fix counts identical in both layers (see §1–§3). Both PDFs: 8 pages, text layer on all pages. Web PDF 2,116,525 B < 7 MB. |

## (5) Full end-to-end read

- **150 keys vs registry**: registry dumped from a fresh one-process `run.py`
  run; P8 extract keys compared 1–150. Match on all 150 except #150's
  representation: registry key is `'(開放題，範文如下)'`, P8 prints `✓`
  ("150. ✓ Open taak — het model staat hierboven, 140 tekens") — the expected
  open-writing-task checkmark, not a mismatch. Key balance after the spoonbill
  fix: A 27 / B 25 / C 27 (balanced; core FIX-LOG's expected balance).
  Spot-verified keys against stems on the cards: 16=C (50嵐 12月30日起漲價),
  52=A (WTT 啟德體藝館), 59=C (12月19日 3場活動：2×籃球+早餐跑),
  71=周杰倫 (carried over from core round 3, not a defect per KIT),
  90=C, 97=四分之一, 128=C.
- **Arithmetic**: 249+249=498 ✓; 10×5=50 ✓; 全馬9,000+半馬19,000=28,000≈2.8萬 ✓;
  intervals 14→15=1, 15→16=1, 16→20=4, 14→20=6 ✓ (keys B/B/B/A resp.);
  劉德華 20場 = 4+4+4+4+4 (18–21, 23–26, 28–31 Dec; 2–5, 7–10 Jan) ✓;
  500−400=100 ✓ (Monet ticket keys); 32−17=15 ✓; MODEL answer 140 chars
  (run.log: "MODEL chars: 140").
- **Weekday pairs** (`date -d`, Asia/Taipei): 12/14 Mon ✓ (週一), 12/15 Tue ✓
  (週二), 12/16 Wed ✓ (週三), 12/17 Thu ✓ (週四), 12/18 Fri ✓ (週五),
  12/19 Sat ✓ (週六), 12/20 Sun ✓ (週日), 12/12 Sat ✓ (週六, Monet opening +
  工展會), 12/30 Wed ✓ (週三, 50嵐), 12/31 Thu ✓ (週四, LINE deadline),
  12/22 Tue (冬至, no weekday claimed in the edition), 12/24 Thu (平安夜, no
  weekday claimed). Every weekday claimed in the edition is correct.
- **Facts fresh-checked against 2026-12-08 sources** (beyond §1–§3):
  Geminids — Taipei Planetarium: Dec 14 (Mon) ~22:00 peak, ZHR ~150, moon sets
  ~21:33 (Taipei), parent 3200 Phaethon, ~35 km/s, annual三大流星雨, "今年最後
  一場大型流星雨" ✓; Dune Part Three Dec 15 Taiwan / Avengers: Doomsday Dec 16
  Taiwan, both US Dec 18 ✓; Taipei Marathon Dec 20 (Sun) 06:30, full 9,000 /
  half 19,000 / ~28,000 total, Gold Label, bib collection Dec 17–19 at 花博爭艷館
  (Expo Dome), finish 台北田徑場 ✓; Monet/Fubon Dec 12, 2026–Apr 13, 2027,
  57 works / 53 artists, Toledo, presale 400 / full 500 ✓, and the pictured 1906
  canvas is the Art Institute of Chicago's (caption correctly says it is not the
  exhibited version) ✓; Andy Lau About Life Hong Kong 20 shows, Dec 18, 2026–
  Jan 10, 2027, blocks 18–21 / 23–26 / 28–31 Dec and 2–5 / 7–10 Jan ✓;
  台中耶誕嘉年華 Dec 14 (Mon)–Jan 3, 2027 (Sun), 夢幻童話, 白兔先生,
  舊台中火車站/綠川/柳川, 17:30–22:00, 17 m 主燈「童話奇想曲」,
  週五–週日藝文表演, 柳川水舞平日每半小時 ✓. Remaining article facts
  (LINE Dec 31 23:59 deadline, 50嵐 Dec 30, 健康幣 Dec 1 / 1,000幣 / 1.5萬處,
  Spotify Wrapped Dec 2–3, 藍莓文 6萬讚, HBL/WTT dates, MIRROR/張杰/陳奕迅,
  德國市集桃園場 Dec 18–20) are byte-identical target text to the core FINAL
  (independently proofread, core round 6, 0 issues) and were spot-checked
  against the same sources in rounds 1–5; no new discrepancy found in this round.
- **All 8 rendered cards viewed in full** (1950×2700 PNGs): P1–P8 clean layouts,
  no overflow, no clipped text, no occlusion visible; the two fixes render
  correctly on P5, P6, and P8; P7 next-week box reads 冬至12月22日 /
  平安夜12月24日; P8 keys strip ends well above the footer (measured §4).
  P2 photo caption and P3/P5/P7 photo credits present with public-domain
  attributions. P4 timeline dots sit on Dec 16/17/19/20 as charted.
- **Dutch layer spot-check**: glosses and key notes read as correct Dutch
  ("sinds 1 december te koop", "Ongeveer een kwart van alle kleine lepelaars
  ter wereld overwintert in Tainan", "de trekking is op 19 februari 2027",
  "Wetlands 七股/學甲: dé plek voor kleine lepelaars"); no stale date or
  fraction remains in any Dutch string (whole-edition grep for "9 december"
  in Hi-Life context: only the correct 發財卡/registration contexts; "een derde"
  0×).
- **P8 key 37 note** ("Monets 《睡蓮》 is te zien in het Fubon Art Museum"):
  true of the exhibited Toledo Water Lilies per the core build-7 adjudication;
  the caption distinguishes the pictured Chicago canvas. Not an issue.

## (6) Open item carried over (not a defect for this round)

P2 weather box TO-FILL: 「12月14日到20日逐日氣溫，待中央氣象署一週預報公布後補上。」
/ Dutch "TO-FILL nadat het weekbericht van het CWA is verschenen." Present in
source, SVG, card, and text.md (`text.md:1456`). CWA 1-week forecast not out
until ~Dec 13; the core's fill round owns it. No temperatures invented.

## (7) Systemic observation (not a defect)

The `.text.md` export header — `# VOL.8 · Traditional Chinese text · Dutch
explanations` + `## Page 1 — Front` … `## Page 8 — …` (8 headings) — is the
shared fan-out export template: the de/fr/es siblings carry the byte-identical
header with only the language name changed (`German`/`French`/`Spanish
explanations`). It is not edition-specific and does not block the verdict.
(Line 1 is a single `#`; the core build-9 double-hash fix is intact, `grep -c
'^# #'` = 0.)

## (8) What was NOT done (per brief)

No fix, no commit, no push, no lint, no Discord. The edition directory remains
untracked in git (as found); nothing was modified in it — only the new report
file `proofread-round6-independent.md` was added.

**Verdict: FINAL — 0 issues.**
