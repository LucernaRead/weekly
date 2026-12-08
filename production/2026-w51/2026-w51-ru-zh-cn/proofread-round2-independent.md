# Independent proofread round 2 — 2026-w51-ru-zh-cn (2026-12-07)

Fresh independent proofread. I did not build this edition. All checks re-run
from my own scratch copy
(`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ru-zh-cn-r2-dec07/`),
against the shipped files in
`production/2026-w51/2026-w51-ru-zh-cn/` and the FINAL core
`production/2026-w51/core-ru/`. No edition files modified except this report.
No commit, no push, no git touched.

## 0. Claimed SHAs — verified on disk first (all match)

| file | bytes | SHA-256 | match |
|---|---|---|---|
| print `Lucerna-VOL8-ru-zh-cn.pdf` | 20,861,150 | `36a90496…13e562` | ✓ |
| web `Lucerna-VOL8-ru-zh-cn.web.pdf` | 3,018,631 | `44d90a75…cb600c` | ✓ |
| text `2026-w51-ru-zh-cn.text.md` | 65,602 | `966a4f02…03d4c` | ✓ |
| `ABSTRACT.txt` | 383 | `7aff376c…38a72` | ✓ |

Core SHAs (for the do-not-chase item): core print
`357c922b…14f5`, core web `832283a1…44eeb`, built 18:57–18:58 Dec 7 —
identical to the coordinator's values. Not re-opened; my own fresh
measurements below agree with them (new palladium sentence 1× in the core
source `content56.py:130`, old wording 0×).

## 1. HEADLINE — P8 last-key baseline: 2561.26 px adjudicated

**Verdict on the flag: NOT a defect. Within tolerance. Does not block FINAL.**

The builder's figure 2561.26 px is **not the baseline**. Their
`measure_p8_d2.py` takes the PyMuPDF *line bbox bottom* (`bbox[3]`) and
labels it "baseline". For the last key line (key 82) the bbox bottom is
1920.94 pt, but the bbox bottom of a 9.75 pt font run sits ~2.85 pt below
the baseline (font descent box), whether or not any glyph descends there.

My own measurements, three independent sources, all on the shipped artifacts:

| quantity | value | source |
|---|---|---|
| True baseline of last key (key 82) | **2557.45 px** = 1918.09 pt | P8 SVG `<text y="2557.45">` |
| True baseline of last key (key 82) | **2557.45 px** = 1918.09 pt | print-PDF span `origin` (PyMuPDF), agrees exactly |
| Last-key line font-bbox bottom | 2561.26 px = 1920.94 pt | PDF line `bbox[3]` — this is the builder's number |
| True rendered ink bottom, P8 card | **row 2560** (13 descender px, x 593–771); rows 2561+ empty | pixel scan of shipped `cards/p8-test.png` |
| Footer rule line | **2596 px** | SVG `<line y1="2596">`; PDF draw rect y = 1947.0 pt = 2596 px |
| Footer text top / baseline | 2604.27 px / 2624 px | PDF footer span bbox top 1953.21 pt; origin 1968 pt |

So: the true baseline is **2.55 px INSIDE** the 2560 guide; the actual ink
touches the 2560 line exactly and does not cross it; clearance from last
ink to the footer rule is **35 px** (baseline→rule 38.55 px). On the
rendered P8 card the key-82 line sits visibly clear of the footer with a
clean gap. The other W51 editions' 2543–2559 figures were produced by the
same bbox-bottom script, so this edition reads "1.26 over" only under that
script's mislabelled metric — under the real quantities (baseline and ink)
it is at/inside the guide like the rest. The script's label is wrong, not
the page.

Same treatment for P5 (claimed last content bottom 2563.08 px): that is
again a bbox-bottom figure. True ink bottom on the rendered P5 card is
**row 2562** (15 px; rows 2563+ empty); footer rule 2595 px; clearance
33 px. No intrusion.

## 2. Gates re-run (fresh, tools/venv/bin/python only)

- `run.py` in my scratch build-copy: rc=0, **TOTAL 150** (A2 41 / B1 84 /
  B2 25; by page 10/18/18/18/18/18/12/38; model essay 86 words),
  **0 FLOW OVERFLOW / 0 HEAD TOO WIDE**. Rebuilt SVGs **8/8
  byte-identical** to shipped SVGs (freeze-baseline substance).
- `check_core.py`: rc=0, golden **BAD 0**, gloss fails 0, orphans 28
  (P7 4, P8 24 — same CJK-wrap class as W50's 37; lines read fine),
  same-baseline collisions 0, P8 SVG text chars 8152.
- `checks.py`: **CHECKS PASS** — 8 golden quotes 2× each, top strip 1,
  footer 8, TO-FILL 10, forbidden strings (`2026-w51`, `W51`, `cover`,
  `TODO`) 0, page lines 1 each.
- `freeze.py diff` core vs edition: my JSON is **byte-identical** to the
  builder's `freeze-diff2.json` (distinct added 427 / removed 585;
  added CJK 1,918 chars, all Simplified explanation layer; added Latin
  37, all answer letters / `H` / `VOL.9` / footer language line /
  `(Wikimedia Commons)`). Adjudicated myself — see §3.
- `p8.py extract`: **150/150** noted. `p8.py compare` vs core: **CLEAN**,
  missing=[] extra_count=0 keydiff=[].
- `occlusion_audit.py`: selftest OK (6 planted classes fired, clean
  controls silent); **0 flags**; core 0 flags; NEW vs core 0.
  (Note: `--selftest` alone runs *only* the selftest and audits nothing;
  my first two runs did that by mistake — the real audit was re-run
  without it.)
- `boxtitle_check.py`: edition 1 DEFECT + 1 OBSERVE, 0 marginal — see §4.
- `spill_sweep.py`: **0 SPILL** (35 boxes, 205 candidates, 205 OBSERVE).
- Print/web text layers: 8 pages each, **59,184 B, byte-identical**
  (plain and layout), TO-FILL 10.
- P8 min font **9.75 pt** (1228 spans, max 34.50 pt); P8 max text y
  1971.67 pt (footer band clear).
- D2: re-measured with `measure_p8_d2.py` — 24 Cyrillic↔CJK junctions,
  min inter-script space **2.64 pt, BAD 0, MARGINAL 0**; space chars
  4135, min inter-ink gap across a space 2.26 pt. `d2_scan_v2.py`
  reproduced exactly: 1324 DIFFERENT-FONT gap<1pt, all 40 listed entries
  on page 1, **0 with CJK context** (Russian font-run boundaries only,
  same class as ru-de's 1082). **0 D2 defects.** P8 legend has no `=`.
- Three-way key check (my own registries dumped from my build-copy and
  core-copy, my own `r2-print.txt`): (a) registry vs core **149/150** —
  only #150, the writing label, legitimately translated
  (`（开放式习题，范文见下）` vs `(открытое задание, образец ниже)`);
  ex. 71 key `трилогия` unchanged; ex. 15 note in my fresh registry dump
  is `11 天` (the builder's scratch `registry.json` still shows the
  pre-fix `11 дней` — a stale dump, not the shipped artifact).
  (b) printed keys parsed **150/150**, missing=[]; registry vs printed
  **146/149** — the 3 mismatches (137/138/139) are the E-section
  paraphrase keys whose registry key itself contains ` — `, so the
  parser truncates at the first dash; I verified the full printed
  sentences in the print text layer, 1× each
  (`Корнев — чемпион в трёх дисциплинах.`,
  `В финале Гран-при только одна россиянка — Трусова.`,
  `20 декабря — не рабочий день.`) — parser artifact, not a content
  error. (c) key-in-article (first word): **150 checked, missing=[]**.
- Model essay: line 706 of the text export byte-identical to core,
  **86 words**.

## 3. Freeze diff adjudicated myself (bad_added=2)

The 2 bad_added candidates are wrap fragments of translated P7 notes
(`метель` etymology, `чемпионат` error-clinic note), not body text. I
checked every removed string longer than 10 chars: all are single Russian
glossary headwords (`Соревнование`, `заказывайте`, `наследственная`,
`Перефразируйте`, …) or P8 key-line fragments re-laid by the Chinese
notes. The odd-looking fragments are all same-value localisations,
verified on the printed lines: key 12 `11 декабря` → `12 月 11 日`
(same date); keys 49/126 `44,66 секунды` → `44.66 秒` (decimal separator
in the Chinese note, same value); key 68 `2,46 миллиарда` → `24.6 亿卢布`
(2.46 billion = 24.6 × 10⁸, same value); key 51 `1600-й матч` →
`第 1600 场比赛`. **No real content added or removed. bad_removed=0,
bad_added=2 (both wrap fragments) stands.**

## 4. Boxtitle — verified byte-identical to core myself

- P5 `[TITLE] DEFECT over=+40.3 px 'КТО'` and P1 `[BODY] OBSERVE
  over=+16.7 px '2026 '`: core-only run reports the **identical**
  +40.3 px and +16.7 px. I compared SVG coordinates directly: P5 `КТО`
  text elements at x=1735.0/1853.3, y=738.5 in **both** core and edition;
  P1 `2026 ` at x=1757.8 y=92 and x=1829.7 y=1224 in **both**. Inherited
  core geometry, not a fan-out regression. (The edition run's
  `core=-78.0` comparison column is a matching quirk of the tool — the
  core-only run and the raw coordinates settle it.) Visible on the P5
  card: the title ink runs past its cream box edge, exactly as in the
  core. 0 new defects.

## 5. Palladium P6 — re-checked against fresh sources

New sentence prints 1× (P6 SVG wrapped across two lines: `…в журнале
Nature` / `Communications 11 сентября.`; 1× in both PDF text layers
after column-interleave normalisation). Old wording 0× in source +
text.md + both PDF text layers. Fresh sources confirm the dates:
Nature Communications paper "Automatic recognition of Pd ions…"
**published 11 September 2026**, DOI 10.1038/s41467-026-77431-1
(nature.com); Skoltech press announcement **2 December 2026**
(skoltech.ru / phys.org, 2026-12-02). The sentence
«О работе сообщили 2 декабря: она вышла в журнале Nature Communications
11 сентября.» is correct.

## 6. Ex. 15 fix verified on the rendered card

P8 answers col 1 reads `15. B — 11 天` (print text layer line 2416; also
visible on the card). `11 дней` occurs **1×** in the text export and
**1×** in each PDF text layer — only in the P2 article paragraph as body
text (`…каникулы — с 31 декабря по 10 января, 11 дней.`). `11 天`
occurs 1× in each PDF text layer (the P8 answer). Correct.

## 7. ABSTRACT.txt

Single line, 383 B, Simplified Chinese, practice framing
(`面向俄语学习者：A2、B1、B2 级别，150 道练习题，附答案与简体中文讲解`),
no ASCII double quotes, no Traditional-only characters in the edition
text at all, contains VOL.8 / 150 / A2 and real issue topics
(Chelyabinsk skating, 17 Dec premieres + Nutcracker, Kornev's three
golds, Ovechkin's Calgary goal, Skoltech palladium). ✓

## 8. Full text read (text.md, 878 lines, P1–P8) + facts re-checked

Read end to end against the core: 379 changed edition lines, only 1
without CJK — the English title line
`# VOL.8 · Russian text · Simplified Chinese explanations`. Russian body
byte-identical to the core. Chinese glosses/notes read correctly
throughout (verb-form notes, dates, matching answers, P7 error-clinic
notes, P7 phrases with correct page numbers). Chart 34+27+21+18 = 100,
labelled practice data in Russian + Chinese. Weekdays re-checked with
`date -d` (Asia/Shanghai): 14 Dec Mon, 10 Dec Thu, 11 Dec Fri, 12 Dec
Sat, 13 Dec Sun, 17 Dec Thu, 18 Dec Fri, 20 Dec Sun, 30 Dec Wed,
11 Jan 2027 Mon — all consistent. TO-FILL ×10, all present and
unfilled (P1 weather, P1 GP-final note, P3 ice-show note, P4 tables ×4
+ tournament note + derby note, P5 Yolki note).

Facts re-checked against new sources (not the core's word for it):
Kornev 3 golds — 50 m fly 21.31 (championship record), 100 m free
44.66 (CR + ER, 3 Dec), 100 m medley 49.96 (CR, beat Dressel 50.07);
Russia 3-9-4 = 16 medals, 4th place; Kornev 7 medals total; Ministry
named him Athlete of the Year; anthem first time since 2019 (Wikipedia
2026 World Aquatics Championships (25 m); TASS via globalmap.io /
pulsewire / swikblog). Ovechkin: goal 5 Dec in Calgary, Washington
10–3, 1600th NHL game, 21-game drought ended (2nd goal of the season,
41 years old, final season), 931st career goal (nhl.com / TSN / AP).
Gretzky's longest drought 21 games, 31 Dec 1996–19 Feb 1997 (NHL stats
pack; SIHR) — ex. 60 key correct. Russian Figure Skating Championships
Chelyabinsk 16–21 Dec, competition days 17–20; 18 women incl.
Petrosyan + Trusova (Ignatova), 18 men incl. Gumennik, Kondratyuk,
Semenenko; Valieva absent; Trusova the only Russian woman in the GP
final (ex. 125) — all confirmed. No international politics anywhere in
the issue. No week codes / internal labels on reader-facing pages
(`2026-w51`, `W51`, `cover`, `TODO`, `SOP`, `proofread` all 0 in SVG
text and text export; `VOL.8` 1× is the masthead number).

## 9. Visual inspection — all 8 cards (1950×2700 PNGs)

- P1: masthead, banner, headline, 3 columns, numbers box, quiz Q7–10,
  Red Square photo + CC0 caption, weather TO-FILL box, footer. Clean.
- P2: gloss boxes, dates box, «А ВЫ?» box, Bolotnaya rink photo +
  caption, 4 word cards, ex. 11–28. Clean.
- P3: gloss boxes, side boxes, ex. 29–46, no poster/still as in core.
  Clean.
- P4: stat boxes, gloss box, First Channel Cup + KHL tables with
  TO-FILL scores, ex. 47–64. Clean.
- P5: side boxes, ex. 65–82; last line (ex. 82) clear of the footer
  (true ink bottom row 2562, footer rule 2595). The КТО title overhang
  is visible and identical to core (§4). Clean otherwise.
- P6: palladium paragraph with correct dates (§5), DNA paragraph, day
  cells 14–20 (14–18 pale, 19–20 yellow), practice-data chart with
  disclaimer, ex. 83–100. Clean.
- P7: A2/B1/B2 columns, error clinic, «метель» word box, letters box
  with editor's-examples disclosure, Pushkin portrait (band-crop at top
  of head — inherited from W50, unchanged from core), 8 phrases of the
  week verbatim with correct pages, VOL.9 preview band, ex. 101–112.
  Clean.
- P8: sections A–H (113–150), 86-word model essay, answers appendix
  1–150 in 3 columns, Morozko image bottom-right with Russian caption,
  legend `每道题都有简短解析；✓ 表示作文题`, footer clear (§1). Clean.

## 10. Inherited items (observed, not fixed — same as round 1)

- P5 boxtitle +40.3 px / P1 +16.7 px — inherited core geometry (§4).
- check_core orphans 28 — CJK wrap line-starts, read fine.
- P7 Pushkin portrait band-crop — inherited from W50/core.
- P5 flow cursor y=2594 is the cursor, not ink; last ink row 2562.

## Issues found in this round

None.

**Verdict: FINAL — 0 issues.**
