# Proofread round 3 — independent — 2026-w51-zh-tw-it (build 7)

- Proofreader: independent round-3 agent (fresh, skeptical; the fix agent's
  claims were re-verified from disk, not taken on trust).
- Date: 2026-12-08. Build: 7 (correction build; sources fixed 2026-12-07
  19:11 UTC, re-rendered 2026-12-08 08:01–08:12 UTC).
- Method: SOP §8 full proofread from scratch — read all 8 pages end-to-end
  from the build-7 print-PDF text layer (verified byte-identical to the web
  PDF layer) and the `.text.md` export; re-verified all 150 keys vs stems,
  all weekdays/dates vs the calendar (`date -d`, Asia/Taipei), all
  arithmetic; re-ran every gate myself in a scratch copy; D2 junction scan
  (adapted `d2-scan2`); P8 last baseline measured from the PDF; facts
  fresh-checked against 2026-12-08 sources. Scratch logs:
  `hidden_files/w51/scratch-proof-zh-tw-it-r3-dec08/`.

## 1. SHA verification (claimed vs disk)

| File | Bytes | SHA-256 | Match |
|---|---|---|---|
| `Lucerna-VOL8-zh-tw-it.pdf` (print) | 12,095,758 | `72078dce05ef0f793d91c48d93df161890caf82d30a484460b835756de9fd0e8` | yes |
| `Lucerna-VOL8-zh-tw-it-web.pdf` (web) | 2,202,349 | `5778f91acb10595084b033e9c404f2e3e8ed11a12e4acee484a8a3f32bba60e9` | yes |
| `2026-w51-zh-tw-it.text.md` | 55,543 | `4ac48beef651e62e98e22bec1d0e746468add145932d27d61f9957685509d3ec` | yes |
| `ABSTRACT.txt` | 342 | `052d3699844296b4c2891dd284c2ca5f38ac52c4db269d6feb7dd1ce2e125638` | yes |

- SVG hashes vs KIT Gates section: p3-culture `c6bfb056…`, p5-youth
  `99440483…` — match disk; the other six SVGs byte-identical to the
  build-6 hashes claimed. Note: the brief's "KIT §5" does not map to SVG
  hashes in the current core KIT (`core-zh-tw/WEEKLY-KIT.md` §5 is TO-FILL;
  no SVG hashes are listed there — the ledger's "KIT §5 still build-5
  hashes" remark refers to an older KIT layout). Nothing further to verify
  there; this is a documentation ambiguity, not an edition defect.
- Core build-7 SHAs quoted in the edition KIT (print `9694782c…`,
  12,312,613 B; web `ae6c287c…`, 2,417,519 B) match the core KIT.
- ABSTRACT.txt: Italian, one line, 0 ASCII double quotes. `.text.md` H1
  "VOL.8 · Traditional Chinese text · Italian explanations", 8 pages.

## 2. Correction verification (the reason for build 7) — all PASS

- P5 dates in print + web text layers, `.text.md`, and SVGs:
  Bocchi `11月13日起` 2× (para + fiche); DoReMi `12月4日起` 2× (para +
  fiche, correctly kept — a different exhibition); Leslie `展到2027年1月4日`
  1×; Hi-Life `12月9日開賣` 1×, 登錄 `12月9日到2027年2月17日`,
  fiche `開賣：12月9日`, 開獎 `2027年2月19日`.
- Italian notes match the corrected Chinese dates: `dal 13 novembre`
  (Bocchi, content56.py:30 gloss), `dal 9 dicembre` (Hi-Life,
  content56.py:34 gloss), `dal 4 dicembre` (DoReMi only); Leslie appears
  in no Italian note (only the target-language para).
- Monet caption: `莫內《睡蓮》，1906年，美國芝加哥藝術學院藏。圖中這幅並非富邦美術館展出的版本。`
  / `Claude Monet, Water Lilies (1906), Art Institute of Chicago` — 1× in
  each artifact. Wrong string `真跡正在富邦美術館展出`: 0× in both PDF
  text layers, `.text.md`, and all 8 SVGs. Bocchi `12月4日起`: 0×
  everywhere (the 2× `12月4日起` in the edition are both DoReMi, verified
  in context).
- Monet signature verified against the image itself: my own crop of
  `assets/monet.jpg` (lower right, 3×) reads `Claude Monet 1906`
  (`scratch-…/monet-sig-r3.png`). The pictured work is the AIC 1906 canvas
  (89.9 × 94.1 cm, ref 1933.1157); the Fubon show exhibits the Toledo
  c. 1922 canvas (>2 m each side) — the "Toledo c. 1922" reading of the
  pictured work is disproved, as the brief states.

## 3. Page-by-page read (all 8 pages, print text layer)

- P1: Geminidi peak Dec 14 (Mon) 22:00, 150/hr, moonset 21:33, max ~02:00
  Dec 15; Dune Dec 15 (Tue), Avengers Dec 16 (Wed), North America Dec 18;
  ex. 1–10 keys verified.
- P2: warm winter 31–32 °C, cold-air-mass threshold Taipei min <14 °C,
  30-year average first wave Dec 8, no wave as of Dec 7; LINE deadline
  Dec 31 (Thu) 23:59; 健康幣 from Dec 1, 1,000 coins, 96萬/29.9萬;
  50嵐 north Dec 30 (Wed) +5元, 珍珠紅茶 40→45; ex. 11–28 verified
  (23 → 15 °C, 24 → 45元). Weather box TO-FILL still open (CWA ~Dec 13),
  exactly 1 TO-FILL in the edition.
- P3: Monet exhibition Dec 12 (Sat)–Apr 13, 2027, 57 works / 53 artists,
  400/500元, 文化幣; 劉德華 20 shows Dec 18 (Fri) + date blocks
  18–21/23–26/28–31, Jan 2–5/7–10 (= 20 ✓); MIRROR 14, 張杰 Dec 20,
  陳奕迅 26 from Dec 12; Taichung Dec 14 (Mon)–Jan 3, 2027, 17 m tree;
  German market Taoyuan Dec 18–20, 中正路1188號, 73 booths / 15 local,
  11:00–20:00 Fri/Sat, Sun to 19:00, free entry; ex. 29–46 verified
  (41 → 1 day, 42 → 100元).
- P4: marathon Dec 20 (Sun) 06:30, 9,000 + 19,000 ≈ 28,000, Gold Label;
  breakfast run Dec 19; 勇士 16/19/20, TPBL 17/19/20, 4–0 first; HBL men
  Dec 14–20 Hsinchu, women Dec 19–27; WTT Dec 9–13 Kai Tak, final Dec 13;
  timeline chart "cinque giorni, sei partite" (6 matches ✓);
  ex. 47–64 verified (59 → 3 events on Dec 19, 60 → 4 days).
- P5: Wrapped Dec 2–3, 周杰倫/MrBeast; blueberry post 60,000+ likes,
  7 substitutes; all fixed dates verified (see §2); ex. 65–82 verified
  (77 → 498, 78 → 50).
- P6: timeline 14/15/16/18/20; 31–32 °C / 14 °C / Dec 8; spoonbills ~1/3
  in Tainan, Qigu/Xuejia; ex. 83–100 verified (84 → 1 day, 86 → 6 days,
  99 → 18, 100 → 20).
- P7: three language columns, clinic (3 corrections, all correct),
  越……越…… pattern, readers' corner (editor example + deferral
  disclosure, promise to VOL.9), 8 quotes — all verbatim from this
  issue's articles (checks.py confirms each exactly 2×). Preview:
  冬至 Dec 21 (Mon), 平安夜滿月 Dec 24 (Thu) — fresh-checked (see §6).
  Ex. 101–112 verified (102 → 3200法厄同, 106 → 249, 111 → 9,000,
  112 → 金標籤).
- P8: sections A–F, ex. 113–150, all keys verified against stems/articles
  (114 → A, 134 → 20; 118 → B; 133 → 四; 142 → A; 149 → B; model 140
  chars — counted 140). All 150 keys present in the answers list.
- Weekdays verified with `date -d` (Asia/Taipei): Dec 14 Mon, 15 Tue,
  16 Wed, 18 Fri, 19 Sat, 20 Sun, 21 Mon, 24 Thu, 30 Wed, 31 Thu;
  Jan 4, 2027 Mon; Feb 19, 2027 Fri; Nov 13, 2026 Fri; Dec 9, 2026 Wed;
  Dec 13, 2026 Sun; Dec 1, 2026 Tue — all match the issue text.
- Numbering: 150 exercises, continuous 1–150, no gaps/duplicates.
- All 8 cards viewed (cards/*.png): no overflow, overlap, truncation, or
  footer intrusion on any page. P2 widow "了。" fix holds (ends its
  paragraph at the bottom of column 1); P7 B1 expl is one line (no lone
  "."). P3 Monet caption sits under the image, 2 lines, no overflow.
- No international-politics content; no reader-facing internal labels;
  F-MAIL disclosure present and correct (no reader letter invented).

## 4. Gates re-run by me (scratch copy for run.py)

- `run.py` (scratch copy `scratch-…/copy/`, tools venv): RC=0, TOTAL 150
  (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/12/38; by type
  單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1), zero FLOW
  OVERFLOW / HEAD TOO WIDE. Note: the copy's run.py writes through to the
  edition's `svg/` dir (OUT is edition-relative); after the run I
  re-verified the edition SVG hashes — byte-identical to before the run
  (all 8 hashes unchanged), so the reproduction is exact and nothing was
  altered.
- `checks.py`: PASS (8 quotes exactly 2×, SIMP_ONLY_HITS [], chart dots
  exact: P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25,
  582.5, 977.0, 1371.5]`).
- `freeze.py baseline` (core build dir): 8/8 SVGs byte-identical. PASS.
- `freeze.py diff --strict-cjk` vs core: RC=1, TOTAL added CJK 32 — the
  SAME adjudicated set as build 6/7 (p1 義2利2語2; p2 義1利1語1;
  p3 大1義1利1語1; p4 勇1士1大1義1利1語1; p5 大1利1義1語1;
  p6 義1大1利1語1; p7 語1義1利1; p8 利1語1). Adjudication stands:
  利/語 = 「義大利語講解」 badges; 義 net +3; 勇/士 = P4 notes repeat
  勇士 3× vs core 2×; 大 per-page +1s net negative globally. No new CJK
  character introduced.
- `p8.py extract`: 150/150 noted. `p8.py compare` vs core p8: CLEAN,
  missing=[], extra_count=0, keydiff=[].
- `occlusion_audit.py svg`: selftest OK, 0 flags.
- `boxtitle_check.py .`: 49 titles, 818 body lines, 0 DEFECT, 0 OBSERVE.
- `spill_sweep.py .`: 42 boxes, 158 candidates, 0 SPILL, 158 OBSERVE
  (same adjudicated non-spill pattern as build 6).
- Print vs web PDF: `pdftotext -layout` byte-identical (111,587 bytes
  each). Font minima [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62,
  9.75]; 0 spans below 9.75 pt.
- P8 last baseline MEASURED (not flow cursor): SVG text y = 2328.24 px
  for the `150. ✓Tema aperto…` key line; PDF span origin y = 1746.18 pt
  (= 2328.24 × 0.75, exact match). Lowest key baseline overall is key 116
  at 1917.96 pt, 29.04 pt above the footer rule (SVG y=2596 px = 1947 pt).
  No footer intrusion.

## 5. D2 junction scan — 5 eaten spaces (see §8)

- Full-edition Latin↔CJK scan (adapted `d2-scan2`, fitz char bboxes on
  the print PDF): 1,379 small-gap (<2 pt) adjacencies; 813 NOSPACE
  (source has no space — Chinese text with embedded Latin brand names,
  e.g. `不在IMAX放映`, `Threads上`, `LINE帳號`, `台灣IMAX廳`,
  `小魔女DoReMi`, `ETtoday全站` — all verified against source), 566
  UNMATCHED, 0 SPACE-verdict (the intent matcher fails on P8 notes
  assembled across literals, so every letter-junction was hand-checked).
- Of the 24 letter-junctions, 19 are NOSPACE-intended; 5 have a space in
  the source that the render ate (gaps 0.23–1.39 pt, 4× crops show the
  glyphs touching, no visible space — controls at 2.32–2.40 pt on the
  same page show a clearly visible space, e.g. key 106 `Una busta 萊爾富`
  and key 15 `I 健康幣`). Root cause: this edition's `svglib.py` has the
  D1 leading-space fix but NOT the D2 trailing-space patch (the pt/ko
  editions carry it in `Page.text()`); a run ending in a trailing space
  (`"La Fiera "`, `"La busta "`, `"I "`, `"i "`, `"marchio "`) is emitted
  as one `<text>` and CairoSVG strips the trailing space. Same defect
  class as zh-tw-pt round 2 (3 P8 key-note junctions at 0–1 px → NOT
  FINAL). Full evidence in §8; crops in `scratch-…/d2-crops/`.

## 6. Facts fresh-checked against 2026-12-08 sources

- Bocchi: The Beat Asia / GNN — "BOCCHI THE ROCK! Animation Exhibition
  Hong Kong", Nov 13–Dec 13, 2026, SOGO Kai Tak, The Twins. ✓
  DoReMi Dec 4–Jan 3, 2027 (U Lifestyle table) ✓ — Dec 4 belongs to
  DoReMi only. ✓
- Leslie: HKDI official news 30.10.2026 — 'Leslie・Grace at 70' extended
  until 4 January 2027. ✓
- Hi-Life: WalkerLand 2026-12-04 — 羊年發財卡/福袋 on sale from Dec 9,
  2026; 249元福袋, 限量10萬袋; 序號登錄 to Feb 17, 2027; 1張台積電
  (2名, ~231萬元), 10股 (300名); 開獎 Feb 19, 2027. ✓
- Monet: AIC Water Lilies 1906, 89.9 × 94.1 cm, ref 1933.1157, signed
  "Claude Monet 1906" lower right; Fubon show Dec 12, 2026–Apr 13, 2027,
  57 works / 53 artists from Toledo, exhibited Monet is Water Lilies
  c. 1922, 200.7 × 213.4 cm. ✓
- Geminids: Taipei Astronomical Museum — peak Dec 14 (Mon) ~22:00, ZHR
  ~150, moonset ~21:33, radiant culmination ~02:00 Dec 15, parent 3200
  Phaethon, ~35 km/s, fireballs. ✓
- Dec 24 full moon: largest full moon of 2026, closest since Jan 2018
  (Starwalk; Taipei Astronomical Museum: "自2018年以來的最大滿月") —
  P7 preview "平安夜8年最大滿月12月24日" ✓. Dec 21 solstice ✓.
- Dune: Taiwan Dec 15 (Tue); Avengers: Taiwan Dec 16 (Wed); both
  Dec 18 North America. ✓
- Taipei Marathon: Sun Dec 20, 2026, 06:30, City Hall Plaza, 9,000 /
  19,000, ~28,000, Gold Label, finish Taipei Stadium / half Nanjing
  East Rd; expo collection Dec 17–19. ✓

## 7. Observations (not defects)

- Ex. 71 key `周杰倫`: the article names both 周杰倫 and MrBeast as
  topping the local charts, so the single-blank stem admits MrBeast as
  well. This is core-inherited and was already adjudicated NOT a defect
  by a prior round-3 proofreader (KIT); changing it would break the
  core-vs-edition p8 compare (CLEAN). Recorded, not counted.
- The P8 note strings that render correctly elsewhere (keys 15, 74, 106,
  107 — gaps 2.32–2.40 pt, visible space) render eaten in keys 56, 112,
  114, 148 (gaps 0.76–1.39 pt) — same source strings, different columns;
  the D2 patch (render path) is the fix, not a text change.

## 8. Issues (5)

1. **P5 gloss — eaten space `La Fiera工展會`.** Source
   `content56.py:30` reads `…a Kai Tak. La Fiera 工展會 va dal 12
   dicembre…` (space present). Rendered `svg/p5-youth.svg`
   (`<text x="596.9" y="348.4000000000001" …>dal 13 novembre a Kai Tak.
   La Fiera </text>` + next run `工展` at x=898.7): fitz gap 0.23 pt
   between `a` and `工`; 4× crop `scratch-…/d2-crops/p5-fiera-gong.png`
   shows `La Fiera工展` with no visible space (contrast the same line's
   `a Kai Tak. La` and the `Calcola` box's `alla Fiera 工展會`, both
   visibly spaced).
2. **P8 key 56 note — eaten space `i領航猿`.** Source
   `content34.py:208` ex. 56 note: `Il 19 dicembre i 勇士 affrontano i
   領航猿.` Rendered `svg/p8-test.svg` y=1885.28
   (`<text x="740.7" y="1885.2799999999988" …>affrontano i </text>`):
   fitz gap 1.36 pt; 4× crop `scratch-…/d2-crops/p8-k056-ling.png`
   shows `i領航猿` touching.
3. **P8 key 112 note — eaten space `marchio金標籤`.** Source
   `content7.py:67` ex. 112 note: `La Maratona di Taipei è una gara con
   il marchio 金標籤.` Rendered `svg/p8-test.svg` y=2414.48
   (`<text x="1060.6" y="2414.4799999999977" …>— La Maratona di Taipei è
   una gara con il marchio </text>`): fitz gap 0.76 pt; 4× crop
   `scratch-…/d2-crops/p8-k112-marchio.png` shows `marchio金標籤`
   touching.
4. **P8 key 114 note — eaten space `La busta萊爾富`.** Source
   `content8.py:20`: `La busta 萊爾富 costa 249 dollari, non 231.`
   Rendered `svg/p8-test.svg` y=2500.16 (`<text x="989.0"
   y="2500.1599999999976" …>114. A — La busta </text>`): fitz gap
   1.36 pt; 4× crop `scratch-…/d2-crops/p8-k114-busta.png` shows
   `La busta萊爾富` touching (contrast key 106 `Una busta 萊爾富`,
   gap 2.33 pt, clearly spaced).
5. **P8 key 148 note — eaten space `I健康幣`.** Source
   `content8.py:93`: `I 健康幣 si usano da 1.000 in su.` Rendered
   `svg/p8-test.svg` y=2271.12 (`<text x="1439.5"
   y="2271.119999999998" …>148. A — I </text>`): fitz gap 1.39 pt;
   4× crop `scratch-…/d2-crops/p8-k148-jian.png` shows `I健康幣`
   touching (contrast key 15 `I 健康幣`, gap 2.40 pt, clearly spaced).

Fix direction (for the coordinator, not a decision): the D2 render-path
patch already proven on zh-tw-pt / ko (trailing-space run advanced by
un-kerned width) applied to this edition's `svglib.py`, then re-render +
full re-gate + a fresh full proofread round per SOP §8 rule 4. No source
text needs to change — all five spaces exist in the sources.

**Verdict: NOT FINAL — 5 issues.**
