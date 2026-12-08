# FIX-LOG — 2026-w51-ja-de (fan-out build, 2026-12-07)

Fixes made during the fan-out build (round 1, before self-proofread).
Japanese target content is byte-identical to core-ja in all cases; only the
German explanation layer was changed. Build 1 was the first full build
(TOTAL 150, 0 warnings, all SVG gates green); build 2 applies the fixes
below. Only p7-kotoba.svg and p8-tesuto.svg changed vs build 1 (verified
by byte comparison; the changed strings render only on P7/P8).

## Fix 1 — “in der Nacht zum 14.” meant the wrong night (build 1)

- Found in self-proofread round 1 (text read of the exported .text.md):
  three German strings used “in der Nacht zum 14. (Dezember)” for the
  Japanese “14日（月よう日）の夜” — the night OF 14 December. In German,
  “die Nacht zum 14.” is the night leading INTO the 14th (13→14), a day
  early. The core article is explicit: 極大 on the night of the 14th,
  peak around 23:00 — which is also the astronomy: IMO maximum
  14 December 14:00 UTC = 23:00 JST on the 14th, Moon setting ~21:00
  that evening. Fresh sources re-checked 2026-12-07 (AMS, timeanddate,
  IMO via littleastronomy): maximum 14 Dec 14:00 UTC, best night for
  Asia the night of 14→15.
- Fix (all length-neutral, wrap counts unchanged, verified with
  `svglib.wrap()`):
  - note “Die Geminiden erreichen in der Nacht zum 14. Dezember ihr
    Maximum” → “Die Geminiden erreichen in der Nacht des 14. Dezember
    ihr Maximum” (P8 answers 6 and 9; the line already wrapped to 2
    lines in build 1, unchanged).
  - phrase “Die Geminiden erreichen in der Nacht zum Montag,
    14. Dezember, ihr Maximum.” → “Die Geminiden erreichen am Montag,
    14. Dezember, nachts ihr Maximum.” (P7 golden phrase 2; shorter).
  - note “Kein Mondlicht in der Nacht zum 14.” → “Kein Mondlicht in
    der Nacht des 14.” (P8 answers 103 and 147).
- “bis zum” constructions (“bis zum 25. Dezember”, “bis zum
  31. Dezember”, “Bis 27. Dezember posten”) were checked and are correct
  (“until”, not “night of”) — untouched.

## Fix 2 — Mashle notes: wrong verb frame (build 1)

- Found in self-proofread round 1: “Mashle spielt Mackenyu Maeda in der
  Hauptrolle” has the film as the subject of “spielen” (the film does
  not play the actor); “Im Realfilm zu Mashle spielt Mackenyu Maeda”
  is an elliptical fragment.
- Fix (wrap-verified at 13.3 pt serif in 422.5 px, both 1 line):
  - “Mashle spielt Mackenyu Maeda in der Hauptrolle” → “In Mashle
    spielt Mackenyu Maeda die Hauptrolle” (P8 answer 109).
  - “Im Realfilm zu Mashle spielt Mackenyu Maeda” → “Der Realfilm zu
    Mashle: Mackenyu Maeda in der Hauptrolle” (P8 answer 128; the
    full-sentence variant wrapped to 2 lines and was rejected).
- Verified (build 2): run.py TOTAL 150, 0 warnings; P8-keys ends y=2519
  (bottom 2540); last baseline on the P8 SVG y=2532.0 (guide 2560);
  all SVG gates re-run green (see WEEKLY-KIT.md §3).

## Not a defect — P1-geminids 8 px over nominal bottom

- `flow[P1-geminids]` ends y=2298 vs bottom 2290 in BOTH the edition
  and the core (verified by running core run.py in a scratch copy).
  Japanese content is byte-identical to the core; the quiz hline at
  2346 leaves 48 px clearance. No action taken.

## Not a defect — P8 “5000” split in the .text.md export

- The exported .text.md shows answer 22 as “5000 — Unterstützung: …”.
  The key is “2万5000”; the “2万” half is a separate SVG `<text>`
  element on the previous export line. p8.py compare is CLEAN and the
  key renders whole on the card. Export artefact only.

---

# FIX-LOG — W51 ja-de, cascade fix round (2026-12-07, build 3)

Fix agent: independent of the builder and of proofread round 1.
Trigger: coordinator-verified on disk (2026-12-07 23:05 UTC) that the
edition was built from pre-fix core and carries BOTH core-ja round-5
defects. The builder's round-1 FINAL was a self-proofread of the
defective build; no proofread was done in this round — a fresh
independent round-2 proofreader follows.

## Fix 3 — P1 cinema photo caption misdescribed the image (core Fix 3)

**Location:** P1 row B, `content12.py` line 122 (caption) and
`assets/CREDITS.md` line 6. Same defect as core-ja Fix 3.

**The defect:** `assets/cinema-opera.jpg` is the EXTERIOR facade of the
Opéra cinema in Reims (ornate pink facade, arched windows, balconies).
The caption called it auditorium seats: `客席` 1× in `content12.py`,
`svg/p1-hyoushi.svg`, and `2026-w51-ja-de.text.md:336`; `外観` 0×.

- Before: 「映画館の客席。『VIVANT』は、全国443館で公開されました。（1面）」
- After: 「映画館の外観。『VIVANT』は、全国443館で公開されました。（1面）」

Character-count neutral (客席 → 外観, 2 chars each); credit line
「写真：Renhour48 — CC0（Wikimedia Commons）」 unchanged.
**CREDITS.md:** `Cinema auditorium, Reims, France` →
`Cinema facade (exterior), Reims, France` (only that phrase changed).
The edition CREDITS.md SHA-256 is now
`8c36e46ad8bcc3e5bca6092a419c914d01a1fabe2bb6ce00971e3025bac47b2b`,
identical to core-ja's post-Fix-3 CREDITS.md.

**Effect on layout:** none. Only `svg/p1-hyoushi.svg` differs from build 2
(verified: 482 text elements, exactly one token changed; normalized
length unchanged). All other 6 SVGs byte-identical to the scratch
rebuild (p3 excepted, see Fix 4).

## Fix 4 — Kiyomizu photo carries a phone watermark (core Fix 4)

**Location:** P3, col 3 photo (`assets/kiyomizu-red-house.jpg`).
Same defect as core-ja Fix 4.

**The defect:** the placed asset was the PRE-FIX file — 960×720,
191,098 B, SHA-256
`651cb3de7ee8dedbf8540521de092b2af7c1ec03111f106bf14b3f55c1836e2e`.
Core r5 fixed this by cropping the bottom 52 px at y=668.

**Fix (copy, no new crop):** the pre-fix asset was backed up
byte-identical BEFORE replacing to
`hidden_files/w51/scratch-fix-ja-de-dec07/kiyomizu-red-house-PREFIX-960x720.jpg`
(SHA-256 verified equal to the pre-fix asset). The core r5 cropped
asset was copied in verbatim from `core-ja/assets/kiyomizu-red-house.jpg`:
**960×668, 189,926 B, SHA-256
`4c0b0aced0fc008934e85a0247b26436d5964127341d8da27adcbc0d7266b7e6`** —
identical to core r5.

**Effect on layout:** none. Only `svg/p3-bunka.svg` differs from build 2
(verified: embedded image bytes only; placement x=1439.5 y=200 w=422.5
h=290 unchanged; all non-image content byte-identical).

## Rebuild + re-render (build 3, 2026-12-07 23:06–23:19 UTC)

- Scratch rebuild in `hidden_files/w51/scratch-fix-ja-de-dec07/build/build-copy`
  (run_build.py copy+repoint+verify; the wrapper itself aborted on the
  interpreter check — `resolve()` realpaths the venv `python` symlink to
  `/usr/bin/python3.12` (Pillow 10.2.0) — so `run.py` was run directly in
  the already-verified-clean copy with `tools/venv/bin/python`, the same
  manual-copy path the ja-pt cascade fix used): TOTAL 150, levels
  A2 48 / B1 75 / B2 27, per-page 10/18/18/18/18/18/12/38,
  0 FLOW OVERFLOW / HEAD TOO WIDE / OPTION TOO WIDE / MATCH RIGHT
  warnings. Only `p1-hyoushi.svg` and `p3-bunka.svg` changed; copied in
  alone (see Fixes 3–4 for the per-file verification).
- Render lock: contended (ja-pt fix held it until ~23:09). 5 s tight
  poll; claimed at 23:17:57Z with 517 MB available (≥500 MB gate).
  `render.py` rc=0 (8 cards), `webpdf.py` rc=0. Lock released cleanly
  (verified absent afterwards).
- Print PDF slimming (JPEG passthrough + font dedup, A4 × 150 PPI q80):
  raw render 14,771,561 B → passthrough 9,594,958 B → dedup **805,668 B
  (<1 MB)**. Text byte-identical raw vs dedup (plain mode, 52,194 B)
  and dedup print vs web PDF (plain + layout modes).
- Print PDF: `Lucerna-VOL8-ja-de.pdf`, 805,668 bytes, 8 pages,
  1462.5 × 2025 pts,
  SHA-256 `1d73d08348e4dca943d12c4c1c28cc12a3190f0eeecd0e63396f0368485fa3d7`.
- Web PDF: `Lucerna-VOL8-ja-de.web.pdf`, 2,371,953 bytes, 8 pages,
  SHA-256 `22a859b3e80a8ed0aa2f083688ca9a65d1be338e642a5de378fb64c3ae3ad03a`,
  52,194 text bytes (real text layer).
- `.text.md` re-exported from the rebuilt SVGs: 54,312 bytes,
  SHA-256 `ee1a529747a07fe35f992b1b3faf86cf764c6c47dfb5b5011b39138b64fe648b`.
- ABSTRACT.txt unchanged (344 B, SHA-256
  `105a3eda7e9b3a85989c7497b263b7d0d56aa53bb86882227f8f1898d7052681`,
  mtime Dec 7 20:52 — the fixes touch nothing it contains).

## Verification (all on the build-3 artifacts)

**The fixes, in print:**
- `pdftotext` of both PDFs, P1: 「映画館の外観。『VIVANT』は、全国443館で公開されました。（1面）」.
  `客席` occurs 0 times in all 8 SVGs, both PDFs, `.text.md`, `content12.py`,
  `CREDITS.md`, and `ABSTRACT.txt`; `外観` 1× in the P1 SVG / `.text.md` / source.
- P1 card read visually at 2×: caption 「映画館の外観。」 under the
  facade photo (exterior, arched windows, balconies); credit line unchanged.
- P3 card read visually at 2× (full photo + bottom strip + both bottom
  corners): no "REDMI NOTE 13 PRO", no "2026.06.18 06:49", no watermark
  remnant; vermilion temple gate, pillars, lantern, and lattice intact.
- P7 golden phrase 1 read visually at 2×: 「『VIVANT』は、公開3日で58億円を
  超えました。」 — the 『/』 quote marks sit cleanly against VIVANT, no
  ink collision (see D2 adjudication below).

**Gates (all green, re-run after the build-3 render;
`gates/gates-ja-de.json`, log `gates/gates-run-fix.log`):**
- `run.py`: **TOTAL 150**, 0 FLOW OVERFLOW / HEAD TOO WIDE.
- `freeze.py baseline` (repro): **8/8 SVGs byte-identical**.
- `freeze.py diff` vs core: adjudicated (see below).
- `p8.py extract`: **150 of 150 noted**; `p8.py compare`: **CLEAN**,
  missing=[] extra=0 uncertain=[] keydiff=[137, 138, 139, 140] (P8
  E-section translation keys, expected, same as W50 ja-de / W51 ja-en).
- Single-choice key distribution: 64, A24/B23/C17.
- `print/web text`: 8/8 pages, posdiff=0 msdiff=0; `pdftotext` plain
  print = web (52,194 B each, byte-identical).
- P8 answer-zone min font 9.98 pt; P8 last baseline **y=2532.0** (true
  SVG `<text y>`, footer at y=2624 excluded; last key "37. タッチ —
  Hiroshi Inaba singt „Touch""), inside the 2560 guide. (PDF bbox-bottom
  measure 2535.7, same as round 1.)
- P8 chips A2 9 / B1 24 / B2 2 = core.
- §1.1 SVG audit: 0 off-palette, VOL.8=10 (core 10), 0 stroked rects.
- `spill_sweep.py`: **0 SPILL** (111 OBSERVE candidates, all
  non-spills; none at the P1 caption or P3 photo).
- `occlusion_audit.py --selftest`: OK; audit on edition svg dir:
  **0 flags**, 0 NEW vs core.
- `boxtitle_check.py`: **0 DEFECT** (41 titles, 481 body lines).
- `ja-core-checks.py`: 8 golden phrases PHRASE 1 each; KINSOKU [];
  P6 chart rects verified.
- `ja-core-bandscan.py`: P1 top strip collisions ok ok; chart labels
  『VIVANT』 ink end 221 < bar 338, 『鬼滅の刃』無限城編 ink end 308 <
  bar 338.
- D2 junction scan: **61 TOUCHING, 0 COLLAPSED-risk** (log
  `junction-fix.log`; core scan `junction-core.log` for comparison).
  Adjudication — 29 identical frozen-core junctions; 27 U+3000-leading
  German gloss runs (true gap ≈ +18 px: the full-width space itself is
  20.5 px of blank); 5 new P7 junctions, all with raqm ≥ +0.2 (no ink
  overlap in the accurate model): 4 fill-in-blank `___` constructions
  (`「` + blank + `」と言…`) and the verbatim golden-phrase quote
  `VIVANT』` (visually verified on the P7 card, see above). raqm<0 rows:
  9 — 5 U+3000 gloss runs + 4 frozen-core junctions. 4 rows at raqm
  exactly 0.0: 1 U+3000 gloss run, 1 verbatim-quote junction
  (`「『` → `VIVANT`), 2 frozen-core P8 level-chip junctions
  (`A`/`G` → U+3000 …); no visible collision in any of them.

**Freeze-diff adjudication (vs core-ja r5; `gates/freeze-diff-de.json`):**
- Added CJK characters total 21: all re-segmented Japanese, no new
  wording. P1 興/収: the word-of-the-week term 「興行収入」 appears whole
  in the edition (core split it across elements with the simplified-
  Chinese gloss 兴行收入＝); P7 週: 「今週のフレーズ/フレーム」 re-split;
  P8 ス/ク/れ/リ/給/減/語/価/の/振: whole answer-key terms
  （利上げ, 給付金, 減税, 流星群, 興行収入, 言語化, 酷暑日, 風物詩, 宝くじ,
  敗者復活, 紅白歌合戦, 今年の漢字, 値引き, 初出場, 物価の上振れリスク)
  that the core embeds inside longer Chinese-glossed answer strings;
  U+3000 (8): leading/trailing separator of German gloss runs. Every
  added CJK string's characters occur in the removed core strings for
  the same slot (Chinese gloss removed, Japanese kept, re-split).
- Added Latin strings 432, all "unexpected" only because freeze.py has
  no German allowlist for this fan-out: every one is the German
  explanation layer (headlines, glosses, P8 answer notes, footers
  "Seite N von 8", "JAPANISCHE WOCHENZEITUNG VOL.8", "Deutsche
  Erklärungen"); sampled in full — no new Japanese content, no
  non-German Latin.

## What was NOT done

- No proofread in this round (a fresh independent round-2 proofreader
  follows per the task). Nothing committed or pushed. Nothing under
  `production/2026-w50/`, `issues/`, `covers/`, or `index.json` touched.
  The ja-en edition dir was not touched at all (its
  `proofread-round1.md` exists on disk, 4,787 B, Dec 7 22:19 — the
  builder's "not recoverable" claim is wrong; no action taken).
- No content changed besides the P1 caption + CREDITS.md phrase (Fix 3)
  and the Kiyomizu asset swap (Fix 4). No Python source edited besides
  the one caption string in `content12.py` (via exec replacement).
- KIT: no §6 change needed (the edition KIT carries no auditorium /
  kiyomizu-dimension label to correct).

## Status

Both core r5 defects are fixed and verified in the printed output; all
gates are green; the edition is ready for the fresh independent round-2
proofread.
