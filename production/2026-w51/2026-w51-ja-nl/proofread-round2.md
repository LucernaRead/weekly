# Proofread round 2 — 2026-w51-ja-nl (cascade re-fan-out from FIXED core-ja)

Self-proofread, skeptical fresh eyes, on the rendered product (8 cards +
print/web PDFs + `.text.md`). Proofreader: cascade fix agent, 2026-12-07.
Source core: `production/2026-w51/core-ja/`, round-7 independent proofread
FINAL, 0 issues (print SHA `1c5d6e60…`, 930,374 B; web SHA `989f5da1…`,
2,626,490 B). This round checks the CASCADE (the two core fixes carried
into this edition + the rebuild) and re-verifies the rendered product end
to end; frozen Japanese content is reported, not changed. Round 1's
single issue (P1 caption) was the trigger for this cascade.

## Method

- Re-fan-out reproduced from the FIXED core by the original method
  (translations.py pass 1 + scoped P8 shortenings as pass 2, with count
  assertions): the staged result was byte-identical to the shipped
  edition except exactly the two fixes (content12.py:122 caption,
  CREDITS.md phrase, cropped kiyomizu asset). No hand-edited SVGs.
- All 8 cards (`cards/*.png`, 1950×2700) visually inspected full-page
  (P1 + P3 full-size; P2/P4–P8 half-size regression sweep — those six
  cards are byte-identical to the round-1-verified build).
- Zoom crops: P1 photo+caption at 2×, P3 Kiyomizu photo at 2× + bottom
  strip at 2×, P8 answers bottom (keys 144–150) at 2×.
- All 150 keys checked against the P8 answers list (`p8.py extract`
  150/150, `p8.py compare` CLEAN; E-section keys 137–140 verified
  unchanged vs the core, as expected).
- Full gate suite re-run on the rebuilt edition (see below).
- 5 TO-FILL slots confirmed boxed and unfilled in the rendered pages.
- Reader-facing text swept for internal labels/codes/week numbers
  (`.text.md`: 0 hits for `W51`, `2026-w51`, `ja-nl`).

## The two cascade fixes, verified in the rendered product

- **Fix 1 — P1 caption now matches the photo.** Caption reads
  `映画館の外観。『VIVANT』は、全国443館で公開されました。（1面）`
  (2× crop: ornate pink facade, arched windows, balconies — clearly an
  exterior, no seats visible). `映画館の外観` 1× / `客席` 0× in the
  print PDF text layer, the web PDF text layer, all 8 SVGs, and
  `.text.md`. Credit line unchanged
  (`写真：Renhour48 — CC0（Wikimedia Commons）`). CREDITS.md now reads
  "Cinema facade (exterior), Reims, France".
- **Fix 2 — Kiyomizu watermark gone.** The embedded image bytes in the
  rebuilt `svg/p3-bunka.svg` are byte-identical to the cropped asset
  (SHA-256 `4c0b0ace…`, 960×668). P3 card at 2×: vermilion temple gate
  intact, no "REDMI NOTE 13 PRO" (bottom-left), no "2026.06.18 06:49"
  (bottom-right), no watermark remnant anywhere; bottom strip at 2× is
  clean. Placement unchanged (x=1439.5 y=200 w=422.5 h=290).

## Checks that passed

- **Rebuild scope:** only `p1-hyoushi.svg` and `p3-bunka.svg` differ
  from the round-1 build (p1: caption text only; p3: embedded image
  bytes only); the other 6 SVGs and 6 cards are byte-identical.
  `run.py` TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE / OPTION TOO
  WIDE / MATCH RIGHT warnings; `flow[P8-keys] ended col 3/3 y=2488
  (bottom 2540)`, unchanged.
- **P8 answers:** last baseline y of key 150 = 2472.3 (guide 2560,
  margin +87.7; flow-bottom headroom +67.7); keys 144–150 each on their
  own line, no pile-up (zoom-verified); all 150 key starts present.
  The 14 shortened Dutch notes still read correctly on one line each;
  the P7 quote translation `De meteoren komen uit de richting van de
  Tweelingen.` is intact (the Q104 shortening stayed scoped).
- **Gates (all green, re-run after the cascade rebuild):**
  freeze baseline 8/8 SVGs byte-identical; freeze diff identical to the
  round-1 adjudication (added CJK 12, Latin 424); `p8.py extract`
  150/150, compare CLEAN (keydiff [137, 138, 139, 140], expected);
  occlusion audit 0 flags (selftest OK); boxtitle 0 DEFECT, 0 OBSERVE
  (41 titles, 494 lines); spill 0 SPILL (35 boxes, 111 OBSERVE);
  `ja-core-checks.py` PASS (8 golden phrases PHRASE 1 each, KINSOKU
  []); `ja-core-bandscan.py` PASS (collisions ok ok; chart labels
  clear of bars); `verify_fanout.py` OK, 0 problems (frozen literals
  685 distinct / 1325 total; edition literals 906 distinct);
  D2 spaced junctions −1.00px, 22 sub-zero of 243 — byte-identical to
  the pre-cascade run and better than the FINAL core (−1.40px, 40 of
  220); `pdftotext` print vs web byte-identical (plain 52,044 B,
  layout 107,245 B).
- **PDFs:** print 799,276 B (<1 MB), 8 pages, 1462.5 × 2025 pts;
  web 2,364,453 B, 52,044 text bytes, real text layer.
  `.text.md` 54,214 B, 3,848 lines. ABSTRACT.txt unchanged.
- **Photos/captions:** all four photos match their captions
  (cinema facade, Kiyomizu morning, blue microphone, Tokyo Tower
  illumination).
- **TO-FILL (5), all boxed and unfilled:** P3 kanji of the year; P3 紅白
  song list; P4 ekiden winners (men + women); P5 M-1 winner; P6 日銀
  decision result. Nothing invented.
- **Dutch layer:** spot-read on every page — headers, glosses, exercise
  instructions and P8 notes all correct Dutch; no Chinese explanation
  residue (`verify_fanout.py` marker-char check clean; the only
  simplified-form hits in the sources are legitimate Japanese
  `写真`/`実写`/`短い` and the pre-existing `svglib.py:116` developer
  comment, also present in the core).
- **Round-1 findings re-checked:** VIVANT/Geminiden/M-1 facts, all
  weekdays, P4 band `高校駅伝とJ1` (0.00px junction, identical
  construction in the FINAL core) — all still correct; nothing
  regressed.

## Issues

None.

**Verdict: FINAL — 0 issues.**
