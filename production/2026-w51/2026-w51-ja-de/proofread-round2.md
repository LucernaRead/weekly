# Proofread round 2 — 2026-w51-ja-de (independent, 2026-12-07)

Independent proofread of the rendered product (build 3, after the Fix 3 +
Fix 4 cascade fix). I did not build this edition or its fix. Every claim
below was verified on disk / on the rendered cards myself; the fix agent's
report and FIX-LOG were read first but not trusted.

## Method

- SHA-256 + sizes of print/web/`.text.md`/ABSTRACT.txt checked against the
  fix agent's claims (all match, see below).
- All 8 rendered cards read visually at full page, plus 2× crops of: P1
  caption, P3 Kiyomizu photo (card crop + bottom strip of the embedded
  asset), P7 golden phrase 1, P4 延期分2試合 junction, P6 『VIVANT』
  junctions, P8 answer-zone bottom.
- Independent rebuild: copied the edition dir to scratch and ran `run.py`
  with `tools/venv/bin/python` — all 8 SVGs reproduced byte-identically,
  TOTAL 150.
- Gates re-run myself with `tools/venv/bin/python`: p8 extract/compare,
  freeze diff, occlusion, spill, boxtitle, ja-core-checks, bandscan,
  D2 junction scan (fix agent's script, copied to my scratch).
- German layer: all 969 Latin-bearing lines of the exported `.text.md`
  read in full.
- Dates verified with `TZ='Asia/Tokyo' date -d`; VIVANT, ITTF Mixed Team
  World Cup 2026, and M-1 re-checked against fresh web sources
  (2026-12-07); Geminids/BoJ per round-1 fresh checks, re-verified in
  the German wording.

## Verified SHAs (all match the fix agent's claims)

| file | bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-ja-de.pdf` (print) | 805,668 | `1d73d08348e4dca943d12c4c1c28cc12a3190f0eeecd0e63396f0368485fa3d7` |
| `Lucerna-VOL8-ja-de.web.pdf` (web) | 2,371,953 | `22a859b3e80a8ed0aa2f083688ca9a65d1be338e642a5de378fb64c3ae3ad03a` |
| `2026-w51-ja-de.text.md` | 54,312 | `ee1a529747a07fe35f992b1b3faf86cf764c6c47dfb5b5011b39138b64fe648b` |
| `ABSTRACT.txt` | 344 | `105a3eda7e9b3a85989c7497b263b7d0d56aa53bb86882227f8f1898d7052681` |

## The two fixes — verified on the rendered product

**Fix 3 (P1 caption).** `客席` 0× in all 8 SVGs, both PDF text layers,
`.text.md`, `content12.py`, `CREDITS.md`, `ABSTRACT.txt`; `外観` 1× (P1
SVG / `.text.md` / both PDFs). 2× crop of the card: caption reads
「映画館の外観。『VIVANT』は、全国443館で公開されました。（1面）」 under
the Opéra facade photo (exterior: arched windows, balconies, pink
facade). `content12.py:122` carries the fixed string. Credit line
unchanged.

**Fix 4 (P3 Kiyomizu photo).** Placed asset `assets/kiyomizu-red-house.jpg`
is 960×668, SHA
`4c0b0aced0fc008934e85a0247b26436d5964127341d8da27adcbc0d7266b7e6`
— identical to core-ja r5. The image embedded in `svg/p3-bunka.svg`
decodes to 189,926 B with the same SHA; placement x=1439.5 y=200
w=422.5 h=290 unchanged. 2× visual (full photo on the card + bottom
strip of the embedded asset): NO "REDMI NOTE 13 PRO", NO
"2026.06.18 06:49", no remnant; vermilion gate, pillars, lantern,
lattice intact; temple composition intact. The pre-fix asset backup in
the fix scratch dir is SHA
`651cb3de7ee8dedbf8540521de092b2af7c1ec03111f106bf14b3f55c1836e2e`
(960×720), as claimed.

## Only p1 + p3 changed

- Edition `svg/` is byte-identical to the fix scratch `build-copy/svg/`;
  the only other source diff vs build-copy is `ja-core-bandscan.py`
  (scratch path repoint, expected).
- My independent rebuild from the current sources reproduces all 8 SVGs
  byte-identically, TOTAL 150. Only `content12.py` (one caption string)
  and the Kiyomizu asset differ from build 2, and `run.py` is
  deterministic — so p2/p4–p8 SVGs are necessarily unchanged from
  build 2. No other page changed.

## Visual inspection (all 8 cards)

- P1: clean. Masthead, banner, Topmeldung, Anm. gloss box, Woche in
  Zahlen, Jetzt üben, trend list, Wort der Woche, facade photo +
  fixed caption, Kurzmeldungen, Blitzquiz 7–10. No overflow/overlap.
- P2: clean. Year-end money/lottery article, Anm. boxes, Wörter im
  Dezember cards, Jetzt du, exercises 11–28.
- P3: clean (see Fix 4 above). Culture calendar, Jetzt du, 2 TO-FILL
  boxes, exercises 29–46.
- P4: clean. Ekiden + J1, table-tennis box, 20日 band, 1 TO-FILL,
  exercises 47–64.
- P5: clean. M-1 + youth words, mic photo, M-1 numbers, 1 TO-FILL,
  exercises 65–82.
- P6: clean. BoJ + film records, chart labels 『VIVANT』 58億円 /
  『鬼滅の刃』無限城編 55.2億円 clear of the bars, 1 TO-FILL,
  exercises 83–100.
- P7: clean. Three language columns, Fehlerklinik, Satzmuster,
  Leserecke, Sätze der Woche (all 8 phrases, correct (S. N) refs),
  VOL.9 teaser clear of the footer. Golden phrase 1 verified at 2×:
  「『VIVANT』は、公開3日で58億円を超えました。」 — quote marks sit
  cleanly, no ink collision.
- P8: clean. Sections A–H, Zuordnen 141–144, Tokyo Tower photo,
  answers complete through key 150. Last key "37. タッチ — Hiroshi
  Inaba singt „Touch"" sits well clear of the footer rule (2× crop).

## Facts (checked against core-ja + fresh sources)

- Dates (`date -d`, Asia/Tokyo): 2026-12-14 Mon, 15 Tue, 16 Wed,
  17 Thu, 18 Fri, 19 Sat, 20 Sun, 23 Wed, 24 Thu, 25 Fri, 27 Sun,
  31 Thu — all match the edition (17日木・18日金, 20日日, 23日水,
  24日木, 25日金, 31日木).
- VIVANT (fresh web, 2026-12-07): opened Dec 4, 443 screens (65 IMAX),
  3-day ¥5.8 bn, 3.58 m admissions, day-one ¥1.9 bn / 1.18 m; Demon
  Slayer 3-day ¥5.52 bn, so "beat it by ¥280 m" is exact. All match.
- ITTF Mixed Team World Cup 2026 (fresh web): Chengdu Nov 29–Dec 6,
  final Dec 6, China beat Japan 8-1, fourth straight title, Japan
  runners-up for the second straight year. Matches P4 exactly.
- M-1 Grand Prix 2026 (fresh web): final Sun Dec 20, 18:30, ABC/TV
  Asahi; revival round same day 15:00; record 12,663 entries; the 9
  finalists exactly as listed (真空ジェシカ, ヤーレンズ, 豪快キャプテン,
  しんみ, ダンビラムーチョ, ミキ, ジョックロック, 空前メテオ,
  アインシュタイン); first-time finalists しんみ / 空前メテオ /
  アインシュタイン; ¥10 m prize; semifinal Dec 3. All match.
- Geminids: "in der Nacht des 14. Dezember" is the correct German for
  the night OF the 14th (peak ~23:00 JST on the 14th); "in der Nacht
  zum 14." occurs 0×. P7 phrase "am Montag, 14. Dezember, nachts"
  is correct.
- Mashle verb frames: "In Mashle spielt Mackenyu Maeda die
  Hauptrolle" (answer 81/109) and "Der Realfilm zu Mashle: Mackenyu
  Maeda in der Hauptrolle" (answer 128) are correct German; the wrong
  forms ("Mashle spielt Mackenyu Maeda…", "Im Realfilm zu Mashle
  spielt…") occur 0×. "bis zum" constructions ("bis zum 25. Dezember",
  "bis zum 31. Dezember", "Bis 27. Dezember posten") are correct
  "until" usage, untouched.
- BoJ: meeting Dec 17–18, 1.25% → 1.5%, third hike of the year,
  ~31 years since 1995 — per round-1 fresh checks; German notes state
  it correctly ("Der erste solche Stand seit etwa 31 Jahren",
  "Die dritte Zinserhöhung in diesem Jahr").

## German layer

Read in full (969 Latin-bearing lines). Correct, idiomatic German
throughout; no English leaks (Latin tokens are proper names, brands,
credits, or the German exercise labels); no untranslated Japanese
fragments in German text beyond quoted exercise stems / explained
terms, which is by design. All 150 answer notes check out against the
Japanese questions, including weekday notes 113–120 (all match
`date -d`) and the E-section translation keys 137–140 (identical to
the P7 golden phrases). Key distribution 64 single-letter keys,
A24/B23/C17, matches core.

## P8 geometry

- Last baseline: true SVG `<text y>` 2531.976 (2532.0), footer excluded
  (footer at y=2624); PDF span origin 1899.0 pt = 2532.0 px — inside
  the 2560 guide. Min answer-zone font 9.98 pt (PDF spans confirm).
- Level chips A2 9 / B1 24 / B2 2 = core.

## Abstract / reader-facing hygiene

- ABSTRACT.txt present, in German, practice framing ("Japanisch lernen
  auf A2–B2 mit 150 Übungen — mit den Themen dieser Woche als
  Material"), never news framing; same established pattern as W50
  ja-de and W51 ja-en/ja-fr. The Japanese excerpt is core-ja's
  ABSTRACT.txt (target language), as per the system.
- Title/headline contains no masthead name. No internal labels, codes,
  week numbers, "cover", or language·country kickers anywhere
  reader-facing: the only "W51"/"w51"/"GaZa" hits in the SVGs are
  random substrings inside base64 image data, not text. "TO-FILL" is
  the product's fill-in mechanism, identical in core.
- Red line: no international politics. Japanese domestic politics on
  P2 (cash handout, LDP–Ishin coalition agreement, PM statement) is
  allowed.

## .text.md vs PDF text layer

`pdftotext` print vs web: byte-identical, 52,194 B each. Print/web
position-sorted token diff 0 on all 8 pages (fix gate log, consistent
with my pdftotext check).

## Gates re-run by me (all PASS)

- `run.py`: TOTAL 150, 0 warnings; my rebuild's 8 SVGs byte-identical
  to the edition's (freeze repro 8/8).
- `p8.py` extract 150/150; compare CLEAN, missing=[] extra=0
  uncertain=[], keydiff=[137, 138, 139, 140] (P8 E-section translation
  keys, expected).
- Freeze diff vs core: my JSON is byte-identical to the fix agent's
  (`freeze-diff-r2.json`): CJK added 21, Latin added 432. I verified
  the CJK additions char-by-char: every added string is re-segmented
  Japanese from the same slot — no new wording. (One nuance: the fix
  agent's sentence "every added CJK char occurs in the removed core
  strings" is literally imprecise for 価/振 — core P8 used the Chinese
  paraphrase 物价上行风险 for answer 111, while the edition correctly
  restores the taught Japanese term 物価の上振れリスク, which occurs
  in core P6 and P7. Substance holds; not an edition defect.)
- Spill sweep: 0 SPILL (111 OBSERVE, none near either fix region).
- Boxtitle: 0 DEFECT (41 titles, 481 body lines).
- Occlusion audit: 0 flags, 0 NEW vs core (selftest OK).
- ja-core-checks: 8 golden phrases PHRASE 1 each; KINSOKU [].
- ja-core-bandscan: top strip collisions ok ok; chart labels clear
  (『VIVANT』 ink end 221 < bar 338; 『鬼滅の刃』無限城編 308 < 338).
- D2 junction scan: my run reproduces the fix agent's log exactly
  (sorted diff empty): 61 TOUCHING, 0 COLLAPSED-risk. All AT-RISK /
  TOUCHING junctions are frozen-core junctions (also in
  `junction-core.log`, incl. P4 '延期分' → '2' and P6 'ます。『' →
  'VIVANT') or U+3000-leading German gloss runs (true gap ≈ +18 px:
  the full-width space itself is blank) or the 5 new P7 junctions
  (4 `___` blanks + the verbatim `VIVANT』` quote). The three
  tightest junctions were visually verified at 2× with no ink
  collision (P7 「『VIVANT』, P4 延期分2試合, P6 『VIVANT』).
- §1.1 SVG audit: 0 off-palette, VOL.8=10 (core 10), 0 stroked rects
  (fix gate log; consistent with my other re-runs).

## Stale-build check (run_build.py interpreter abort)

The fix agent reports `run_build.py` aborted on its interpreter check
(venv `python` symlink realpaths to `/usr/bin/python3.12`, Pillow
10.2.0) and ran `run.py` directly with `tools/venv/bin/python`. I
confirmed the artifacts are nonetheless correct: my own rebuild with
`tools/venv/bin/python` reproduces all 8 SVGs byte-identically, the
PDF text layers match the SVGs and `.text.md`, and the rendered cards
show both fixes. No sign of a stale build.

## Not defects (checked, no action)

- P1-geminids flow ends y=2298 vs bottom 2290 — identical in core;
  quiz hline at 2346 leaves 48 px clearance. Pre-existing.
- `.text.md` shows answer 22 as "5000 — …": the key "2万5000" is split
  across two SVG `<text>` elements; it renders whole on the P8 card
  (verified in the card image). Export artefact only.
- Answer 74 "Lawsons Glücksbeutel-Ankündigung: 1 Million Aufrufe"
  for 100万インプレッション: "Aufrufe" is within acceptable latitude
  for an X post's impression count (X's German UI calls them Aufrufe);
  the number is correct. Not flagged.

## Issue list

None.

**Verdict: FINAL — 0 issues.**
