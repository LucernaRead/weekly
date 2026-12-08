# Self-proofread round 1 — 2026-w51-ru-zh-tw

Builder: fan-out agent, 2026-12-07. Russian target text, Traditional Chinese
reader explanations. Proofread against the FINAL core-ru (round 3, 0 issues)
and the W50 ru-zh-tw conventions. Method: full read of the exported
`.text.md` (878 lines, 150 exercises, 288 blocks) + all SVG gates + visual
read of all 8 rendered cards.

## Text round (`.text.md`, before render)

Read the full text export top to bottom. Checks: weekday consistency,
dates, numbers, answer keys vs registry, gloss accuracy against the Russian
source, Traditional Chinese usage (no Simplified-only characters), furniture
(footer, kicker, bands, P8 header/legend).

### Issues found: 2 (both fixed, both explanation-layer only)

1. **Ex. 146 note** — `до 10 января` was first rendered `1 月 10 日之前`
   ("before 10 January"). `до` = "until / up to"; the festival runs
   through 10 January. Fixed to `到 1 月 10 日`. Cross-check: German
   sibling `bis zum 10. Januar`; ex. 120's `1 月 10 日` for the same date.
   (FIX-LOG.md Fix 1.)
2. **P3 gloss wrap** — `смотреть по телевизору：在家看電視。` wrapped so the
   final `。` sat alone on its own line. Fixed by shortening the gloss to
   `在家收看` (exact width check: 14.9 px spare). (FIX-LOG.md Fix 2.)

### Verified clean in the text round

- Palladium paragraph (`content56.py:130`) carries the FIXED wording:
  `О работе сообщили 2 декабря: она вышла в журнале Nature Communications
  11 сентября.` No "Known core error" section applies.
- Weekdays re-checked with `date -d` (Asia/Taipei): 14 Dec Mon, 17 Dec
  Thu, 20 Dec Sun, 30 Dec Wed, 11 Jan 2027 Mon; 11 Dec Fri, 18 Dec Fri,
  19 Dec Sat. All consistent with the content.
- TO-FILL ×10 carried over verbatim (content12 2 + content34 7 +
  content56 1). Model essay byte-identical to core (86 words).
- Ex. 71 key `трилогия` unchanged. F-MAIL: editor's example + disclosure
  carried over; no reader letter invented. P2 weather TO-FILL verbatim,
  no invented temperatures.
- No Simplified-only characters in new (translated) strings
  (`verify_diff.py` BAD 0).

## Geometry gates (SVG, re-run on final artifacts)

- `run.py`: TOTAL 150, A2 41 / B1 84 / B2 25, 0 FLOW OVERFLOW / HEAD TOO WIDE.
- Freeze baseline 8/8 byte-identical; freeze diff adjudicated
  bad_removed=0 bad_added=0.
- P8 extract 150/150, compare CLEAN, keydiff=[].
- `checks.py`: CHECKS PASS. `check_core.py`: RC=0, golden BAD 0, gloss
  fails 0, same-baseline collisions 0.
- Occlusion audit: 0 flags. Spill: 0 SPILL. Boxtitle: 1 DEFECT + 1 OBSERVE,
  both inherited core geometry (P5 `КТО` +40.3 px, P1 `2026 ` +16.7 px),
  byte-identical lines, observed not fixed.
- Orphans: 3 true line-start `：` wraps (P2/P3/P5 gloss notes) — documented
  non-blocking observations, same class as the zh-cn sibling's (FIX-LOG.md
  §5). The 4th (lone `。`) was fixed (Fix 2).

## Rendered-card round (20:17–20:20 UTC render; cards viewed in full)

- P8 last key baseline (measured on the P8 card): key 82, true baseline
  1918.09 pt = **2557.45 px**, inside the 2560 guide (bbox-bottom
  2561.26 px). Footer clearance: footer text starts 2604.3 px, ~43 px
  below the last key bbox-bottom.
- P8 min font: **9.75 pt** (spans=1234, max 34.50 pt).
- D2 Cyrillic↔CJK junctions: 2 adjacent pairs in the whole document
  (`「метель」源自`, P7), both 0.0 px bbox readings — viewed clean on 3×
  crops (bracket side bearings; glyphs do not touch). Cyrillic↔Latin:
  24 junctions, min space 2.64 pt, 0 defects; 4,144 space chars overall,
  min inter-ink gap 2.26 pt. `d2_scan_v2.py` (b) 1305 gap<1pt entries are
  span-boundary artifacts; representative boundaries viewed clean.
- P8 legend line `每道題都有簡短解析；✓ 表示作文題`: ✓-to-表 ink gap
  3.6 pt, viewed clean on a 3× crop (no `=` in this edition's legend).
- 8-card visual read (P1–P8, this render): **0 issues.** P1 masthead,
  kicker, banner, numbers box, quiz, Red Square image, weather TO-FILL;
  P2 word cards, 譯注 boxes, exercises 11–28 (the D-section header
  rendering below its matching exercise is byte-identical core geometry,
  same SVG coordinates as the core); P3 boxes and exercises 29–46 (the
  fixed gloss `在家收看` now sits on one line); P4 cup/KHL tables with
  consistent weekdays, exercises 47–64; P5 boxes, exercises 65–82 (the
  P5 box-title overflow is the inherited +40.3 px, observed not fixed);
  P6 palladium paragraph with the fixed wording, day cells 14–20 with
  19–20 yellow, practice-data chart with its disclosure, exercises
  83–100; P7 error clinic, reader-letter disclosure, phrases of the week,
  Pushkin image (band-cropped top of head — inherited from the core),
  exercises 101–112; P8 test sections A–H, all 150 keys present in the
  answers block, Morozko illustration + caption, model essay.
- Print vs web extracted text byte-identical (plain 59,260 B, layout
  106,867 B), TO-FILL 10.
- Three-way key check (b): printed keys parsed 150/150; the 137/138/139
  mismatches are the known parser artifact (full keys verified verbatim
  in `print.txt`); #150 printed as `✓ 範文見本版 H 節（86 詞）`.

## Verdict

**Verdict: FINAL — 0 issues.**
