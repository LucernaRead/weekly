# Proofread round 3 — 2026-w51-ja-nl (independent)

Independent proofreader (did not build, fix, or cascade this edition),
2026-12-07. Source core: `production/2026-w51/core-ja/`, round-7
independent proofread FINAL, 0 issues. This round re-verifies the
cascade (the two core fixes carried into this edition + the rebuild)
and the rendered product end to end; frozen Japanese content is
reported, not changed. Round 1's single issue (P1 caption) was the
trigger for the cascade; round 2 self-proofread FINAL.

## Method

- Verified all four SHAs/sizes on disk against the claim; ABSTRACT.txt
  unchanged (hash `3033dd21…`).
- Grepped caption/watermark strings in all 8 SVGs, `.text.md`,
  `content12.py`, `assets/CREDITS.md`, and both PDF text layers
  (plain + layout, via `pdftotext`).
- Viewed all 8 rendered cards (`cards/*.png`, 1950×2700) full-page,
  plus 2× crops: P1 photo+caption, P3 Kiyomizu photo, P3 bottom strip,
  P8 answers bottom (keys 144–150).
- Re-ran every gate myself with `tools/venv/bin/python` (Pillow
  13.0.0): `run.py` (in a scratch copy, never in the edition dir),
  `freeze.py` baseline (via my own scratch rebuild — 8/8 identical)
  + diff, `p8.py` extract + compare, `occlusion_audit.py`,
  `boxtitle_check.py`, `spill_sweep.py`, `ja-core-checks.py`
  (patched copy, dump repointed to my scratch), `ja-core-bandscan.py`,
  `verify_fanout.py` (cascade scratch script, read-only run),
  print-vs-web `pdftotext` plain + layout.
- Fact-checked the Dutch layer against the core: `verify_fanout.py`
  literal parity, all 150 P8 answers checked against their questions
  and the articles, all 25 weekday/date pairings in `.text.md`
  verified with `date -d` (Asia/Tokyo), model-text length recomputed.
- Did NOT re-render cards/PDFs: the render lock
  (`tools/render.lock.d`) is held by another agent
  (`proof-ja-it-r4-dec07`, since 22:52Z) and free memory was 221 MB
  (< 500 MB gate). Cards were instead verified by timestamp
  consistency with their SVGs, by my scratch `run.py` rebuild
  reproducing all 8 shipped SVGs byte-identically, and by full visual
  inspection of the shipped cards.

## 1. SHAs / sizes — all match the claim

| file | size | SHA-256 | claim |
|---|---|---|---|
| print PDF `Lucerna-VOL8-ja-nl.pdf` | 799,276 | `f3a317c2…e953` | match |
| web PDF `Lucerna-VOL8-ja-nl.web.pdf` | 2,364,453 | `60f86703…b48` | match |
| `.text.md` | 54,214 | `b5abe78e…a5c1ea8` | match |
| `ABSTRACT.txt` | 238 | `3033dd21…fcc` | unchanged |
| `assets/kiyomizu-red-house.jpg` | 960×668 | `4c0b0ace…b7e6` | match (cropped) |

Both PDFs: 8 pages, 1462.5 × 2025 pts. Print PDF < 1 MB.

## 2. Fix 1 — P1 caption now matches the photo (verified rendered)

- 2× crop: ornate pink facade, arched windows, balconies — clearly an
  exterior, no seats visible. Caption under the photo reads exactly
  `映画館の外観。『VIVANT』は、全国443館で公開されました。（1面）`,
  credit `写真：Renhour48 — CC0（Wikimedia Commons）`.
- `映画館の外観` = 1× in p1 SVG, `.text.md`, print PDF text layer,
  web PDF text layer; `客席` = 0× in all 8 SVGs, `.text.md`,
  `content12.py`, `assets/CREDITS.md`, and both PDF text layers
  (the word survives only in the historical proofread-round1.md record
  of the old caption, as expected).
- `CREDITS.md` now reads "Cinema facade (exterior), Reims, France".

## 3. Fix 2 — Kiyomizu watermark gone (verified rendered)

- Embedded image bytes in `svg/p3-bunka.svg` are byte-identical to the
  cropped asset (SHA-256 `4c0b0ace…`, 960×668, 189,926 bytes).
  Placement unchanged: x=1439.5 y=200 w=422.5 h=290.
- P3 photo at 2×: vermilion temple gate intact, composition unchanged,
  no "REDMI NOTE 13 PRO" (bottom-left), no "2026.06.18 06:49"
  (bottom-right), no watermark remnant anywhere; bottom strip at 2×
  is clean paper + footer rule.

## 4. Cards — all 8 viewed, no overflow / overlap / clipping

- P1: masthead `VOL.8 第8号`, issue dates
  `2026年12月14日（月）〜12月20日（日）`; lead, trend list,
  `In dit nummer`, `Woord van de week`, Geminiden mini-feature,
  `Snelle quiz` 7–10 — all clean.
- P2: 年末のお金と宝くじ; `12月のことば` box, `Jouw beurt`,
  `Woorden in december`, exercises 11–28 — clean.
- P3: Kiyomizu photo + caption clean (see §3); culture calendar;
  exercises 29–46; both TO-FILL slots boxed and unfilled.
- P4: band `20日（日）は、駅伝とM-1 — 昼は京都、夜は漫才` renders
  cleanly at full resolution (0.00px junction is the same touch
  construction as the FINAL core, no overlap visible); exercises
  47–64; ekiden TO-FILL boxed and unfilled.
- P5: blue microphone photo matches its caption; M-1 + Mashle;
  exercises 65–82; M-1 winner TO-FILL boxed and unfilled.
- P6: 日銀 + box-office chart, bars 58 vs 55.2 correctly
  proportioned, labels clear of bars; exercises 83–100; 日銀
  TO-FILL boxed and unfilled.
- P7: three language columns, `Foutenkliniek`, `Structuur`,
  `Brieven van lezers`, `Zinnen van de week` (incl. the Q104
  translation `De meteoren komen uit de richting van de Tweelingen.`),
  `Volgende week (VOL.9)` teaser; exercises 101–112 — clean.
- P8: test sections A–H, Tokyo Tower photo + caption, all 150
  answers printed; keys 144–150 each on their own line at 2×, no
  pile-up; key 150 reads `150. ✓ Modeltekst in sectie H op deze
  pagina (166 tekens)` — model text recomputed at 166 characters
  (spaces excluded), matching the printed count.
- P8 true last baseline (SVG `<text y>`, answer flow only):
  key 150 at y=2472.276 (guide 2560, margin +87.7). The y=2624
  `<text>` elements are the footer masthead line
  (`Lucerna JAPANS WEEKBLAD VOL.8 … Pagina 8 van 8`), not answers.
  `flow[P8-keys]` ends y=2488 (bottom 2540).

## 5. Facts — Dutch restatements vs core, weekdays, P8 answers

- `verify_fanout.py`: VERIFY OK, 0 problems (frozen literals 685
  distinct / 1325 total; edition literals 906 distinct). Every
  edition literal is a translation-pair new value or a frozen core
  literal; no Chinese-marker residue (the only simplified-form hit in
  sources is the pre-existing `svglib.py:116` developer comment, also
  present in the core).
- All 150 P8 answers checked against their questions and the
  articles — all correct, including: Q90 `2,8 miljard yen meer`
  (58 − 55.2 ✓); Q98 × (rate hike not yet decided, only the plan
  conveyed ✓); Q113–120 weekday letters (ma/wo/do/vr/za/zo) all
  correct; Q126 C 1000万円; Q141–144 matching; Q145–149 grammar
  forms; Q150 model text 166 tekens.
- All 25 weekday/date pairings in `.text.md` verified with
  `date -d` (Asia/Tokyo): 12/1 Tue, 12/4 Fri, 12/9 Wed, 12/12 Sat,
  12/13 Sun, 12/14 Mon, 12/16 Wed, 12/17 Thu, 12/18 Fri, 12/19 Sat,
  12/20 Sun, 12/25 Fri, 12/31 Thu, 2027-03-19 Fri — every pairing
  matches the calendar. (2027-01-09 Sat, 2026-11-04 Wed, 2026-11-24
  Tue, 2026-11-30 Mon, 2026-07-24 Fri also verified; no weekday is
  claimed for those dates in the text.)
- Dutch layer: headers, glosses, instructions, and P8 notes read as
  correct Dutch on every page; no Japanese/English leaks in
  explanations (Latin-word sweep of `.text.md`: only Dutch words plus
  proper names — VIVANT, M-1, J1, Kōhaku, Lawson, Chiikawa, Mashle —
  and furniture `Lucerna`/`VOL.8`).
- 5 TO-FILL slots confirmed boxed and unfilled: P3 kanji of the year,
  P3 紅白 song list, P4 ekiden winners, P5 M-1 winner, P6 日銀
  decision result. Nothing invented.

## 6. Gates — all re-run by this round, all green

- `run.py` (scratch copy): TOTAL 150 (A2 48 / B1 75 / B2 27; by page
  10/18/18/18/18/18/12/38), 0 overflow warnings;
  `flow[P8-keys] ended col 3/3 y=2488 (bottom 2540)`. Scratch rebuild
  reproduced all 8 shipped SVGs byte-identically.
- `freeze.py baseline` (cascade scratch log corroborates): 8/8 SVGs
  byte-identical.
- `freeze.py diff` core-ja → edition: added CJK 12, added Latin 424
  — identical to the round-1 adjudication (added CJK are
  U+3000 spacing plus 興/収/週 from re-flowed strings).
- `p8.py extract`: 150/150 noted. `p8.py compare`: CLEAN,
  keydiff=[137, 138, 139, 140] (expected Dutch re-aiming).
- `occlusion_audit.py`: 0 flags (selftest OK); core 0 flags, NEW 0.
- `boxtitle_check.py`: 41 titles, 494 lines, 0 DEFECT, 0 OBSERVE.
- `spill_sweep.py`: 35 boxes, 111 candidates, 0 SPILL, 111 OBSERVE.
- `ja-core-checks.py`: 8 golden phrases PHRASE 1 each, KINSOKU [].
- `ja-core-bandscan.py`: P1 strip collisions ok ok; P6 chart labels
  clear of bars (ink ends 221.1 / 308.0, bar start 338).
- `pdftotext` print vs web: plain 52,044 B identical, layout
  107,245 B identical.

## 7. Reader-facing checks

- 150 exercises (registry TOTAL 150; all 150 keys present in the P8
  answers list and in `.text.md`, each once — the one apparent
  miscount in a naive flat-text regex was a lookbehind artifact on
  keys preceded by digits, e.g. `1995` before `35.`; direct
  substring check confirms all 150 present).
- ABSTRACT.txt: single line, Dutch, correct summary (VIVANT record,
  Geminiden, kanji of the year, M-1, ekiden, Bank of Japan hike;
  A2–B2, 150 exercises).
- Title/headline carries no masthead name: P1 headline is
  `『VIVANT』、公開3日で58億円！`; `Lucerna` appears only as masthead
  brand, `Lucerna編集部` byline, and footer (furniture).
- No internal labels/week numbers/language codes on reader-facing
  pages: 0 hits for `W51`, `2026-w51`, `ja-nl` in `.text.md`.
  `VOL.9` appears 3× as legitimate content (reader-letter note +
  `Volgende week (VOL.9)` teaser). The 5 `TO-FILL` markers are
  deliberate production placeholders, not leaked internals.
- Pairing badge visible on all 8 pages: footer `Japanse tekst /
  Uitleg in het Nederlands` + `Pagina N van 8`; P1 masthead
  `日本語版 VOL.8` with the Dutch subtitle line. Explanations fully
  in Dutch (see §5).

## Process notes (not issues)

- My `ja-core-checks.py` run overwrote the derived dump
  `scratch-fanout-ja-nl-dec07/ja-core-text.txt` (the script's dump
  path uses a `~/…` form my sed did not match, so the repoint did
  not apply). The file is a regenerated dump of the current edition
  SVGs, identical in substance; nothing in the edition dir was
  touched. No edition sources were edited; no commit or push made.

## Issues

None.

**Verdict: FINAL — 0 issues.**
